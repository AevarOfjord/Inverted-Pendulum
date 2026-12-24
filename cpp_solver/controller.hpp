// The complete swing-up and balance controller: link-mass estimate, prediction over the
// computing time, solve, recovery and deadline handling.
//
// It is the C++ counterpart of compute_control in simulation.py and needs neither Python
// nor acados.  Use it from one real-time loop like this:
//
//     chain::Controller controller(n_links, problem, settings, lqr, plan_x, plan_u);
//     double force = 0.0;                    // the actuator starts at zero
//     every settings.interval_s:
//         apply(force);                      // held for the whole interval
//         read(state);                       // measured now
//         force = controller.compute(state, force).force;
//
// State: cart position, N absolute link angles (0 is upright, not wrapped), cart velocity,
// N link rates, in SI units.  compute() does not throw or allocate memory.
#pragma once

#include <vector>

#include "chain_solver.h"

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
    int max_iterations;
    int estimate_masses;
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
    // are the first guess for a hanging start, or both null.
    Controller(int n_links, const ProblemData& problem, const ControllerSettings& settings, const double* lqr,
               const double* plan_x, const double* plan_u);
    ~Controller();
    Controller(const Controller&) = delete;
    Controller& operator=(const Controller&) = delete;

    // Forget the previous run, including the masses learned in it.
    void start_run();
    // `state` is measured now, `force` acts from now until the returned command takes over.
    Command compute(const double* state, double force);

    const double* mass_scale() const { return estimator_.scale(); }
    int state_size() const { return nx_; }

  private:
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
};

}  // namespace chain
