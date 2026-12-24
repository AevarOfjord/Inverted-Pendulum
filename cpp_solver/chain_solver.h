// C interface of the chain solver, used by chain_solver.py and by controller.cpp.
#pragma once

namespace chain {

struct ModelData {
    double cart_mass, cart_damping, gravity, regularization;
    double masses[8], lengths[8], com[8], inertias[8], damping[8];
};

// Must match _ProblemData in chain_solver.py.
struct ProblemData {
    ModelData model;
    int horizon, substeps;
    double dt;
    double energy_scale;
    // Weights: energy, upright, link rate, cart position, cart velocity.
    double stage_weights[5], terminal_weights[5];
    double input_weight, terminal_lqr_scale, damping_term;
    double force_limit, cart_position_bound, cart_velocity_bound, rate_bound;
    double cart_slack_linear, cart_slack_quadratic, slack_linear, slack_quadratic;
    double tolerance;
    int max_qp_iterations;
};

enum Status { kConverged = 0, kNotFinite = 1, kMaxIterations = 2, kQpFailed = 4 };

// Must match SolveStats in chain_solver.py.
struct Stats {
    double cost, defect, step, seconds;
    int sqp_iterations, qp_iterations, riccati_sweeps, line_search_trials;
};

}  // namespace chain

extern "C" {
int chain_problem_size();
int chain_simd_width();
void* chain_create(int n_links, const chain::ProblemData* data);  // null for an unsupported link count
void chain_destroy(void* solver);
void chain_set_mass_scale(void* solver, const double* scale);
void chain_set_joint_friction(void* solver, const double* damping_scale, const double* dry, double speed);
void chain_set_lqr(void* solver, const double* factors);
double* chain_states(void* solver);
double* chain_inputs(void* solver);
const double* chain_feedback(void* solver);  // derivative of the first force by the start state
int chain_solve(void* solver, const double* x0, int max_iterations, double budget_s, chain::Stats* stats);
void chain_rollout(void* solver, const double* x0, const double* u, int intervals, double interval, int substeps,
                   double* out);
void chain_sensitivity(void* solver, const double* x0, double u, double interval, int substeps, double* out);
void chain_mass_sensitivity(void* solver, const double* x0, double u, double interval, int substeps, double* out);
}
