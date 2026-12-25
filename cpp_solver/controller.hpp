// The complete swing-up and balance controller: link-mass estimate, prediction over the
// computing time, solve, recovery and deadline handling.
//
// It is the C++ counterpart of compute_control in simulation.py and does not need
// Python.  Use it from one real-time loop like this:
//
//     chain::Controller controller(n_links, problem, settings, lqr, plan_x, plan_u);
//     double force = 0.0;                    // the actuator starts at zero
//     every settings.interval_s:
//         apply(force);                      // held for the whole interval
//         read(state);                       // measured now
//         force = controller.compute(state, force).force;
//
// With encoders that read only positions, give the constructor EstimatorSettings and use
//
//     force = controller.begin(first_reading).force;     // chain at rest, cart force still zero
//     every settings.interval_s, with the readings of all ticks of the last interval:
//         controller.react(readings, applied, force, forces);  // fast: forces for this interval
//         apply(forces);                                       // one per tick
//         force = controller.plan().force;                     // the solve, for the next interval
//
// State: cart position, N absolute link angles (0 is upright, not wrapped), cart velocity,
// N link rates, in SI units.  A reading is the cart position and the angle of each joint
// relative to the link below, the first one from upright.  Nothing here throws or allocates
// memory after the constructor.
#pragma once

#include <chrono>
#include <memory>
#include <vector>

#include "chain_solver.h"
#include "state_estimator.hpp"

namespace chain {

// Must match _ControllerSettings in native_controller.py, which fills it.
struct ControllerSettings {
    double interval_s;       // control interval
    double physics_step_s;   // integration step of the prediction over one interval
    double rollout_step_s;   // integration step when a failed solve is restarted
    double deadline_s;       // computing time allowed per interval, 0 for no limit
    double deadline_margin_s;  // stop iterating this long before the deadline
    double prior_std, min_scale, max_scale, position_std, rate_std;  // see mass_estimator.py
    double plan_max_angle, plan_max_rate;  // how close to hanging the stored plan is used
    double correction_max_angle, correction_max_rate;  // how close to upright react() corrects the force
    double answer_delay_s;  // time from react() returning to its forces reaching the motor
    int max_iterations;
    int estimate_masses;
    int compensate_friction;  // react() adds the cart friction that the solver's model leaves out
};

struct Command {
    double force;    // N, to apply from the end of the current interval on
    double seconds;  // computing time
    int iterations;  // solver iterations
    int late;        // the solve missed the deadline, so `force` comes from the previous plan
    int recovered;   // the first solve failed and a restart was needed
    int failed;      // no usable solution: `force` comes from the previous plan, consider stopping
};

// Recursive least squares for one mass scale per link, from successive measured states.
// The same filter as mass_estimator.py, written with the inverse covariance.
class MassEstimator {
  public:
    MassEstimator(int n_links, const ControllerSettings& settings);
    void reset();
    // `predicted` is where the model puts the state for the current scales, `jacobian` its
    // derivative by the scales, row by row.
    void update(const double* measured, const double* predicted, const double* jacobian);
    const double* scale() const { return scale_.data(); }

  private:
    int n_, nx_;
    ControllerSettings settings_;
    std::vector<double> scale_, information_, factor_, step_;
};

class Controller {
  public:
    // `lqr` as for chain_set_lqr.  `plan_x` (horizon + 1 states) and `plan_u` (horizon forces)
    // are the first guess for a hanging start, or both null.  With `estimator`, the controller
    // works from encoder readings, otherwise (null) from the measured state.
    Controller(int n_links, const ProblemData& problem, const ControllerSettings& settings, const double* lqr,
               const double* plan_x, const double* plan_u, const EstimatorSettings* estimator = nullptr);
    ~Controller();
    Controller(const Controller&) = delete;
    Controller& operator=(const Controller&) = delete;

    // Forget the previous run, including the masses learned in it.
    void start_run();
    // `state` is measured now, `force` acts from now until the returned command takes over.
    Command compute(const double* state, double force);

    // The same from readings: begin a run, and return the command for the second interval.
    Command begin(const double* first_reading);
    // Use the readings after every tick of the interval that just ended (ticks x (1 + links)), in
    // which `applied` was commanded.  `planned` is the last command, which the motor gets until
    // the forces for the interval that starts now, one per tick, arrive.  A reading that is not
    // a number is ignored.  Returns false if the estimate broke down.
    bool react(const double* readings, const double* applied, double planned, double* forces);
    // Forces per tick that give the planned force in the next interval, with the friction that is
    // expected there.  They act until the next react() has better ones.  Call after plan().
    void forecast(double planned, double* forces);
    // Compute the command for the next interval.  Call after every react().
    Command plan();
    // Only update the estimate, for readings that are too old to answer.
    bool absorb(const double* readings, const double* applied);

    const double* mass_scale() const { return state_estimator_ ? state_estimator_->unknowns() : estimator_.scale(); }
    const StateEstimator* state_estimator() const { return state_estimator_.get(); }
    const double* expected_state() const { return expected_.data(); }  // at the end of the interval, after react()
    // The plan after the last command: state `stage` + 1 intervals after that command starts.
    const double* planned_states() const { return chain_states(solver_); }
    const double* planned_forces() const { return chain_inputs(solver_); }
    int state_size() const { return nx_; }

  private:
    typedef std::chrono::steady_clock::time_point Time;
    Command solve(const double* start, Time began);
    Command keep_plan();
    double corrected(double force, const double* state) const;
    void load_guess(const std::vector<double>& states, const std::vector<double>& inputs);
    void shift_plan();
    bool near_hanging(const double* state) const;
    int solve_until(const double* start, double budget_s, Command& command);
    bool recover(const double* start, double give_up_after_s, Command& command);
    bool solution_is_finite() const;

    int n_, nx_, horizon_;
    ControllerSettings settings_;
    void* solver_;
    MassEstimator estimator_;
    bool has_plan_, has_guess_ = false, has_last_ = false;
    std::vector<double> plan_x_, plan_u_, previous_x_, previous_u_, rollout_, fallback_x_, fallback_u_, zero_u_;
    std::vector<double> last_state_, prediction_, jacobian_;
    double last_force_ = 0.0;

    std::unique_ptr<StateEstimator> state_estimator_;
    int ticks_ = 0;
    double tick_s_ = 0.0, force_limit_, expected_acting_ = 0.0;
    Time reacted_;
    bool has_command_state_ = false;
    std::vector<double> expected_, command_state_, now_, planned_, uncorrected_;
};

}  // namespace chain
