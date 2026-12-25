#include "controller.hpp"

#include <algorithm>
#include <chrono>
#include <cmath>
#include <limits>
#include <stdexcept>

namespace chain {
namespace {

constexpr double kPi = 3.14159265358979323846;

double seconds_since(std::chrono::steady_clock::time_point start) {
    return std::chrono::duration<double>(std::chrono::steady_clock::now() - start).count();
}

bool all_finite(const double* values, int count) {
    return std::all_of(values, values + count, [](double value) { return std::isfinite(value); });
}

int steps_for(double duration, double step) {
    return std::max(1, static_cast<int>(std::ceil(duration / step - 1.0e-9)));
}

}  // namespace

MassEstimator::MassEstimator(int n_links, const ControllerSettings& settings)
    : n_(n_links), nx_(2 * n_links + 2), settings_(settings), scale_(n_links), information_(n_links * n_links),
      factor_(n_links * n_links), step_(n_links) {
    reset();
}

void MassEstimator::reset() {
    std::fill(scale_.begin(), scale_.end(), 1.0);
    std::fill(information_.begin(), information_.end(), 0.0);
    for (int i = 0; i < n_; ++i) information_[i * n_ + i] = 1.0 / (settings_.prior_std * settings_.prior_std);
}

void MassEstimator::update(const double* measured, const double* predicted, const double* jacobian) {
    if (!all_finite(measured, nx_) || !all_finite(predicted, nx_) || !all_finite(jacobian, nx_ * n_)) return;
    std::fill(step_.begin(), step_.end(), 0.0);
    for (int row = 0; row < nx_; ++row) {
        const double std = row < nx_ / 2 ? settings_.position_std : settings_.rate_std;
        const double weight = 1.0 / (std * std);
        const double* j = jacobian + row * n_;
        for (int a = 0; a < n_; ++a) {
            step_[a] += weight * j[a] * (measured[row] - predicted[row]);
            for (int b = 0; b < n_; ++b) information_[a * n_ + b] += weight * j[a] * j[b];
        }
    }
    // Solve information * step = step in place by Cholesky.  The prior keeps it positive definite.
    for (int a = 0; a < n_; ++a) {
        for (int b = 0; b <= a; ++b) {
            double sum = information_[a * n_ + b];
            for (int k = 0; k < b; ++k) sum -= factor_[a * n_ + k] * factor_[b * n_ + k];
            factor_[a * n_ + b] = a == b ? std::sqrt(sum) : sum / factor_[b * n_ + b];
        }
        for (int k = 0; k < a; ++k) step_[a] -= factor_[a * n_ + k] * step_[k];
        step_[a] /= factor_[a * n_ + a];
    }
    for (int a = n_ - 1; a >= 0; --a) {
        for (int k = a + 1; k < n_; ++k) step_[a] -= factor_[k * n_ + a] * step_[k];
        step_[a] /= factor_[a * n_ + a];
    }
    if (!all_finite(step_.data(), n_)) return;
    for (int i = 0; i < n_; ++i)
        scale_[i] = std::min(settings_.max_scale, std::max(settings_.min_scale, scale_[i] + step_[i]));
}

Controller::Controller(int n_links, const ProblemData& problem, const ControllerSettings& settings, const double* lqr,
                       const double* plan_x, const double* plan_u, const EstimatorSettings* estimator)
    : n_(n_links), nx_(2 * n_links + 2), horizon_(problem.horizon), settings_(settings),
      solver_(chain_create(n_links, &problem)), estimator_(n_links, settings), has_plan_(plan_x && plan_u),
      plan_x_((horizon_ + 1) * nx_), plan_u_(horizon_), previous_x_(plan_x_), previous_u_(plan_u_), rollout_(plan_x_),
      fallback_x_(plan_x_), fallback_u_(plan_u_), zero_u_(plan_u_), last_state_(nx_), prediction_(2 * nx_),
      jacobian_(nx_ * n_links), force_limit_(problem.force_limit), expected_(nx_), command_state_(nx_), now_(nx_) {
    if (!solver_) throw std::invalid_argument("The chain solver supports 1 to 8 links.");
    if (estimator) {
        state_estimator_ = StateEstimator::create(n_links, problem.model, problem.force_limit, *estimator);
        ticks_ = estimator->ticks;
        tick_s_ = estimator->tick_s;
        planned_.resize(ticks_);
        uncorrected_.resize(ticks_);
    }
    if (has_plan_) {
        std::copy(plan_x, plan_x + plan_x_.size(), plan_x_.begin());
        std::copy(plan_u, plan_u + plan_u_.size(), plan_u_.begin());
    }
    if (lqr) chain_set_lqr(solver_, lqr);
    start_run();
}

Controller::~Controller() { chain_destroy(solver_); }

void Controller::start_run() {
    has_guess_ = has_last_ = has_command_state_ = false;
    estimator_.reset();
    chain_set_mass_scale(solver_, estimator_.scale());
}

void Controller::load_guess(const std::vector<double>& states, const std::vector<double>& inputs) {
    std::copy(states.begin(), states.end(), chain_states(solver_));
    std::copy(inputs.begin(), inputs.end(), chain_inputs(solver_));
}

// Move the plan one interval on, as the guess for the next solve.  The last two states
// stay, exactly as in simulation.py.
void Controller::shift_plan() {
    double* states = chain_states(solver_);
    double* inputs = chain_inputs(solver_);
    std::copy(states + nx_, states + horizon_ * nx_, states);
    std::copy(inputs + 1, inputs + horizon_, inputs);
}

bool Controller::near_hanging(const double* state) const {
    for (int i = 0; i < n_; ++i) {
        const double offset = std::remainder(state[1 + i] - kPi, 2.0 * kPi);
        if (std::fabs(offset) > settings_.plan_max_angle || std::fabs(state[2 + n_ + i]) > settings_.plan_max_rate)
            return false;
    }
    return true;
}

bool Controller::solution_is_finite() const {
    return all_finite(chain_states(solver_), (horizon_ + 1) * nx_) && all_finite(chain_inputs(solver_), horizon_);
}

// Iterate until converged, out of iterations or out of time.  Under a deadline every
// iteration is a solve of its own, so that the time is checked in between.
int Controller::solve_until(const double* start, double budget_s, Command& command) {
    const auto began = std::chrono::steady_clock::now();
    double elapsed = 0.0, longest = 0.0;
    int status = kMaxIterations;
    const int per_solve = settings_.deadline_s > 0.0 ? 1 : settings_.max_iterations;
    for (int done = 0; done < settings_.max_iterations; done += per_solve) {
        Stats stats;
        status = chain_solve(solver_, start, per_solve, std::numeric_limits<double>::infinity(), &stats);
        command.iterations += stats.sqp_iterations;
        const double previous = elapsed;
        elapsed = seconds_since(began);
        longest = std::max(longest, elapsed - previous);
        if (status != kMaxIterations || elapsed + longest > budget_s) break;
    }
    return status;
}

// Solve again from a simulated guess: the previous plan's forces, then no force.  Leaves
// the simulated previous plan in the solver when neither works.
bool Controller::recover(const double* start, double give_up_after_s, Command& command) {
    const auto began = std::chrono::steady_clock::now();
    const int substeps = steps_for(settings_.interval_s, settings_.rollout_step_s);
    bool has_fallback = false;
    for (const std::vector<double>* inputs : {&previous_u_, &zero_u_}) {
        if (has_fallback && seconds_since(began) > give_up_after_s) break;
        chain_rollout(solver_, start, inputs->data(), horizon_, settings_.interval_s, substeps, rollout_.data());
        if (!all_finite(rollout_.data(), static_cast<int>(rollout_.size()))) continue;
        if (!has_fallback) {
            fallback_x_ = rollout_;
            fallback_u_ = *inputs;
            has_fallback = true;
        }
        load_guess(rollout_, *inputs);
        Stats stats;
        // Under a deadline one iteration must do.  The next interval refines the result.
        const int iterations = settings_.deadline_s > 0.0 ? 1 : settings_.max_iterations;
        const int status = chain_solve(solver_, start, iterations, std::numeric_limits<double>::infinity(), &stats);
        command.iterations += stats.sqp_iterations;
        if ((status == kConverged || status == kMaxIterations) && solution_is_finite()) return true;
    }
    if (has_fallback) load_guess(fallback_x_, fallback_u_);
    return has_fallback;
}

Command Controller::compute(const double* state, double force) {
    const auto began = std::chrono::steady_clock::now();
    if (!all_finite(state, nx_) || !std::isfinite(force)) return keep_plan();

    const int physics_steps = std::max(1, static_cast<int>(std::lround(settings_.interval_s / settings_.physics_step_s)));
    if (settings_.estimate_masses && !state_estimator_) {
        if (has_last_) {
            chain_rollout(solver_, last_state_.data(), &last_force_, 1, settings_.interval_s, physics_steps, prediction_.data());
            chain_mass_sensitivity(solver_, last_state_.data(), last_force_, settings_.interval_s, 1, jacobian_.data());
            estimator_.update(state, prediction_.data() + nx_, jacobian_.data());
            chain_set_mass_scale(solver_, estimator_.scale());
        }
        std::copy(state, state + nx_, last_state_.begin());
        last_force_ = force;
        has_last_ = true;
    }
    // The command takes effect one interval from now, so solve for the state expected then.
    chain_rollout(solver_, state, &force, 1, settings_.interval_s, physics_steps, prediction_.data());
    return solve(prediction_.data() + nx_, began);
}

// Without a usable state there is only the previous plan.
Command Controller::keep_plan() {
    Command command = {};
    command.force = has_guess_ ? chain_inputs(solver_)[0] : 0.0;
    command.failed = 1;
    has_last_ = has_command_state_ = false;
    if (has_guess_) shift_plan();
    return command;
}

// Find the force for the interval that begins in the state `start`.
Command Controller::solve(const double* start, Time began) {
    Command command = {};
    double* states = chain_states(solver_);
    double* inputs = chain_inputs(solver_);
    if (!has_guess_) {
        if (has_plan_ && near_hanging(start)) {
            load_guess(plan_x_, plan_u_);
        } else {
            for (int k = 0; k <= horizon_; ++k) std::copy(start, start + nx_, states + k * nx_);
            std::fill(inputs, inputs + horizon_, 0.0);
        }
        has_guess_ = true;
    }
    // The guess is the previous plan, shifted by one interval.
    std::copy(states, states + previous_x_.size(), previous_x_.begin());
    std::copy(inputs, inputs + previous_u_.size(), previous_u_.begin());

    const bool limited = settings_.deadline_s > 0.0;
    const double budget = limited ? settings_.deadline_s - settings_.deadline_margin_s
                                  : std::numeric_limits<double>::infinity();
    const int status = solve_until(start, budget - seconds_since(began), command);
    if ((status != kConverged && status != kMaxIterations) || !solution_is_finite()) {
        command.recovered = 1;
        command.failed = !recover(start, budget - seconds_since(began), command);
    }
    command.late = limited && seconds_since(began) > settings_.deadline_s;
    // The cart gets the previous plan's force when the result cannot be used.  Keep that
    // plan as the next guess too: one that assumes a force the cart never received is far
    // enough off to make the next solve of a long chain fail.
    const bool unusable = command.late || command.failed;
    if (unusable) load_guess(previous_x_, previous_u_);
    // The state that the force is meant for.
    std::copy_n(unusable ? states : start, nx_, command_state_.begin());
    has_command_state_ = true;
    command.force = inputs[0];
    shift_plan();
    command.seconds = seconds_since(began);
    return command;
}

Command Controller::begin(const double* first_reading) {
    start_run();
    if (!state_estimator_ || !all_finite(first_reading, n_ + 1)) return keep_plan();
    state_estimator_->reset(first_reading);
    std::copy_n(state_estimator_->state(), nx_, expected_.begin());
    expected_acting_ = 0.0;
    return compute(state_estimator_->state(), 0.0);
}

// Adapt a planned force to what the readings showed since.  The solver knows how its first
// force changes with the start state, which is accurate enough near upright.
double Controller::corrected(double force, const double* state) const {
    if (!has_command_state_) return force;
    const double* feedback = chain_feedback(solver_);
    double result = force;
    for (int i = 0; i < n_; ++i) {
        if (std::fabs(std::remainder(state[1 + i], 2.0 * kPi)) > settings_.correction_max_angle ||
            std::fabs(state[2 + n_ + i]) > settings_.correction_max_rate)
            return force;
    }
    for (int i = 0; i < nx_; ++i) result += feedback[i] * (state[i] - command_state_[i]);
    return std::isfinite(result) ? std::max(-force_limit_, std::min(force_limit_, result)) : force;
}

bool Controller::react(const double* readings, const double* applied, double planned, double* forces) {
    reacted_ = std::chrono::steady_clock::now();
    StateEstimator& estimator = *state_estimator_;
    std::fill(planned_.begin(), planned_.end(), planned);
    // Until the new estimate is ready, the friction expected from the previous one must do.
    if (settings_.compensate_friction)
        estimator.compensate(expected_.data(), expected_acting_, planned_.data(), uncorrected_.data());
    else
        uncorrected_ = planned_;

    const bool usable = estimator.update(readings, applied);
    std::copy_n(estimator.state(), nx_, now_.begin());
    estimator.lead(now_.data(), estimator.acting_force());
    const double force = corrected(planned, now_.data());
    const double ready = (seconds_since(reacted_) + settings_.answer_delay_s) / tick_s_;
    const int ready_tick = ready < ticks_ ? static_cast<int>(std::ceil(ready)) : ticks_;
    std::fill(planned_.begin() + ready_tick, planned_.end(), force);

    std::copy_n(estimator.state(), nx_, expected_.begin());
    expected_acting_ = estimator.acting_force();
    if (settings_.compensate_friction) {
        estimator.compensate(expected_.data(), expected_acting_, planned_.data(), forces);
        std::copy_n(estimator.state(), nx_, expected_.begin());
        expected_acting_ = estimator.acting_force();
    } else {
        std::copy(planned_.begin(), planned_.end(), forces);
    }
    std::copy_n(uncorrected_.begin(), ready_tick, forces);
    for (int k = 0; k < ticks_; ++k)
        if (!std::isfinite(forces[k])) forces[k] = planned;
    estimator.predict(expected_.data(), expected_acting_, forces);
    return usable;
}

Command Controller::plan() {
    StateEstimator& estimator = *state_estimator_;
    std::copy_n(expected_.begin(), nx_, now_.begin());
    // The command takes effect a little after the interval starts.
    estimator.lead(now_.data(), expected_acting_);
    if (!all_finite(now_.data(), nx_)) return keep_plan();
    const double* unknowns = estimator.unknowns();
    chain_set_mass_scale(solver_, unknowns);
    chain_set_joint_friction(solver_, unknowns + n_ + 1, unknowns + 2 * n_ + 2, std::exp(unknowns[3 * n_ + 3]));
    return solve(now_.data(), reacted_);
}

void Controller::forecast(double planned, double* forces) {
    std::fill(planned_.begin(), planned_.end(), planned);
    std::copy(planned_.begin(), planned_.end(), forces);
    if (!settings_.compensate_friction) return;
    std::copy_n(expected_.begin(), nx_, now_.begin());
    double acting = expected_acting_;
    state_estimator_->compensate(now_.data(), acting, planned_.data(), forces);
    for (int k = 0; k < ticks_; ++k)
        if (!std::isfinite(forces[k])) forces[k] = planned;
}

bool Controller::absorb(const double* readings, const double* applied) {
    const bool usable = state_estimator_->update(readings, applied);
    std::copy_n(state_estimator_->state(), nx_, expected_.begin());
    expected_acting_ = state_estimator_->acting_force();
    return usable;
}

}  // namespace chain

// C interface for native_controller.py.
extern "C" {

int controller_settings_size() { return sizeof(chain::ControllerSettings); }
int controller_command_size() { return sizeof(chain::Command); }
void* controller_create(int n_links, const chain::ProblemData* problem, const chain::ControllerSettings* settings,
                        const double* lqr, const double* plan_x, const double* plan_u,
                        const chain::EstimatorSettings* estimator) {
    try {
        return new chain::Controller(n_links, *problem, *settings, lqr, plan_x, plan_u, estimator);
    } catch (const std::exception&) {
        return nullptr;
    }
}
void controller_destroy(void* controller) { delete static_cast<chain::Controller*>(controller); }
void controller_start_run(void* controller) { static_cast<chain::Controller*>(controller)->start_run(); }
void controller_compute(void* controller, const double* state, double force, chain::Command* command) {
    *command = static_cast<chain::Controller*>(controller)->compute(state, force);
}
const double* controller_mass_scale(void* controller) {
    return static_cast<chain::Controller*>(controller)->mass_scale();
}

// Only for controllers built with estimator settings.
int controller_estimator_settings_size() { return sizeof(chain::EstimatorSettings); }
void controller_begin(void* controller, const double* first_reading, chain::Command* command) {
    *command = static_cast<chain::Controller*>(controller)->begin(first_reading);
}
void controller_forecast(void* controller, double planned, double* forces) {
    static_cast<chain::Controller*>(controller)->forecast(planned, forces);
}
int controller_react(void* controller, const double* readings, const double* applied, double planned, double* forces) {
    return static_cast<chain::Controller*>(controller)->react(readings, applied, planned, forces);
}
void controller_plan(void* controller, chain::Command* command) {
    *command = static_cast<chain::Controller*>(controller)->plan();
}
int controller_absorb(void* controller, const double* readings, const double* applied) {
    return static_cast<chain::Controller*>(controller)->absorb(readings, applied);
}
// The estimated state, the unknowns and the encoder offsets, one after the other.  Returns
// whether the chain was pushed in the last interval.
int controller_estimate(void* controller, double* state, double* unknowns, double* offsets, double* acting_force) {
    const auto* owner = static_cast<chain::Controller*>(controller);
    const chain::StateEstimator* estimator = owner->state_estimator();
    const int n = owner->state_size() / 2 - 1;
    std::copy_n(estimator->state(), 2 * n + 2, state);
    std::copy_n(estimator->unknowns(), 3 * n + 5, unknowns);
    std::copy_n(estimator->offsets(), n, offsets);
    *acting_force = estimator->acting_force();
    return estimator->pushed();
}
const double* controller_expected_state(void* controller) {
    return static_cast<chain::Controller*>(controller)->expected_state();
}
const double* controller_planned_states(void* controller) {
    return static_cast<chain::Controller*>(controller)->planned_states();
}
const double* controller_planned_forces(void* controller) {
    return static_cast<chain::Controller*>(controller)->planned_forces();
}

}  // extern "C"
