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
                       const double* plan_x, const double* plan_u)
    : n_(n_links), nx_(2 * n_links + 2), horizon_(problem.horizon), settings_(settings),
      solver_(chain_create(n_links, &problem)), estimator_(n_links, settings), has_plan_(plan_x && plan_u),
      plan_x_((horizon_ + 1) * nx_), plan_u_(horizon_), previous_x_(plan_x_), previous_u_(plan_u_), rollout_(plan_x_),
      fallback_x_(plan_x_), fallback_u_(plan_u_), zero_u_(plan_u_), last_state_(nx_), prediction_(2 * nx_),
      jacobian_(nx_ * n_links) {
    if (!solver_) throw std::invalid_argument("The chain solver supports 1 to 8 links.");
    if (has_plan_) {
        std::copy(plan_x, plan_x + plan_x_.size(), plan_x_.begin());
        std::copy(plan_u, plan_u + plan_u_.size(), plan_u_.begin());
    }
    if (lqr) chain_set_lqr(solver_, lqr);
    start_run();
}

Controller::~Controller() { chain_destroy(solver_); }

void Controller::start_run() {
    has_guess_ = has_last_ = false;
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
    Command command = {};
    double* states = chain_states(solver_);
    double* inputs = chain_inputs(solver_);
    if (!all_finite(state, nx_) || !std::isfinite(force)) {
        command.force = has_guess_ ? inputs[0] : 0.0;
        command.failed = 1;
        has_last_ = false;
        if (has_guess_) shift_plan();
        return command;
    }

    const int physics_steps = std::max(1, static_cast<int>(std::lround(settings_.interval_s / settings_.physics_step_s)));
    if (settings_.estimate_masses) {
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
    const double* start = prediction_.data() + nx_;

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
    if (command.late || command.failed) load_guess(previous_x_, previous_u_);
    command.force = inputs[0];
    shift_plan();
    command.seconds = seconds_since(began);
    return command;
}

}  // namespace chain

// C interface for native_controller.py.
extern "C" {

int controller_settings_size() { return sizeof(chain::ControllerSettings); }
int controller_command_size() { return sizeof(chain::Command); }
void* controller_create(int n_links, const chain::ProblemData* problem, const chain::ControllerSettings* settings,
                        const double* lqr, const double* plan_x, const double* plan_u) {
    try {
        return new chain::Controller(n_links, *problem, *settings, lqr, plan_x, plan_u);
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

}  // extern "C"
