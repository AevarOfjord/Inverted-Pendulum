// Reads the settings file that native_controller.py writes (runtime_config.json).
#pragma once

#include <algorithm>
#include <filesystem>
#include <fstream>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

#include "controller.hpp"
#include "nlohmann/json.hpp"

struct RuntimeConfig {
    int n_links = 0;
    chain::ProblemData problem = {};
    chain::ControllerSettings controller = {};
    chain::EstimatorSettings estimator = {};  // for a controller that reads encoders
    std::vector<double> lqr_factors, plan_states, plan_forces;  // the last two are empty without a plan
    std::vector<double> initial_state;
    double max_swingup_time_s = 0.0, balance_hold_time_s = 0.0, cart_position_limit = 0.0;
    double balance_angle_rad = 0.0, balance_rate_rad_s = 0.0, balance_cart_position_m = 0.0;
    std::string system_label, output_folder_name;

    int state_size() const { return 2 * n_links + 2; }
};

namespace runtime_config_detail {

template <std::size_t SIZE>
void read_array(const nlohmann::json& source, const char* name, double (&target)[SIZE]) {
    const auto values = source.at(name).get<std::vector<double>>();
    if (values.size() != SIZE) throw std::runtime_error(std::string("Runtime config: wrong length of ") + name);
    std::copy(values.begin(), values.end(), target);
}

inline void require_size(const std::vector<double>& values, std::size_t size, const char* name) {
    if (values.size() != size) throw std::runtime_error(std::string("Runtime config: wrong length of ") + name);
}

}  // namespace runtime_config_detail

inline RuntimeConfig load_runtime_config(const std::filesystem::path& path) {
    using namespace runtime_config_detail;
    std::ifstream input(path);
    if (!input) {
        throw std::runtime_error("Unable to open runtime config " + path.string() +
                                 ". Write it with: python main.py runtime-config N");
    }
    RuntimeConfig config;
    try {
        const nlohmann::json j = nlohmann::json::parse(input);
        config.n_links = j.at("n_links").get<int>();
        if (config.n_links < 1 || config.n_links > 8) throw std::runtime_error("Runtime config: n_links must be 1 to 8");

        const nlohmann::json& p = j.at("problem");
        chain::ProblemData& problem = config.problem;
        chain::ModelData& model = problem.model;
#define READ(target, name) p.at(#name).get_to(target.name)
        READ(model, cart_mass); READ(model, cart_damping); READ(model, gravity); READ(model, regularization);
        read_array(p, "masses", model.masses);
        read_array(p, "lengths", model.lengths);
        read_array(p, "com", model.com);
        read_array(p, "inertias", model.inertias);
        read_array(p, "damping", model.damping);
        READ(problem, horizon); READ(problem, substeps); READ(problem, dt); READ(problem, energy_scale);
        read_array(p, "stage_weights", problem.stage_weights);
        read_array(p, "terminal_weights", problem.terminal_weights);
        READ(problem, input_weight); READ(problem, terminal_lqr_scale); READ(problem, damping_term);
        READ(problem, force_limit); READ(problem, cart_position_bound); READ(problem, cart_velocity_bound);
        READ(problem, rate_bound); READ(problem, cart_slack_linear); READ(problem, cart_slack_quadratic);
        READ(problem, slack_linear); READ(problem, slack_quadratic); READ(problem, tolerance);
        READ(problem, max_qp_iterations);
#undef READ
        const nlohmann::json& c = j.at("controller");
        chain::ControllerSettings& s = config.controller;
#define READ(name) c.at(#name).get_to(s.name)
        READ(interval_s); READ(physics_step_s); READ(rollout_step_s); READ(deadline_s); READ(deadline_margin_s);
        READ(prior_std); READ(min_scale); READ(max_scale); READ(position_std); READ(rate_std);
        READ(plan_max_angle); READ(plan_max_rate); READ(max_iterations); READ(estimate_masses);
        READ(correction_max_angle); READ(correction_max_rate); READ(answer_delay_s); READ(compensate_friction);
#undef READ
        const nlohmann::json& e = j.at("estimator");
        chain::EstimatorSettings& f = config.estimator;
#define READ(name) e.at(#name).get_to(f.name)
        READ(tick_s); READ(reading_std); READ(cart_reading_std); READ(offset_std); READ(initial_rate_std); READ(cart_rate_drift);
        READ(link_rate_drift); READ(surprise_limit); READ(push_std); READ(cart_friction_curve_error);
        READ(relinearization_step); READ(belt_stiffness); READ(belt_length);
        READ(belt_to_motor); READ(rotor_mass); READ(ticks); READ(linearization_ticks); READ(relinearized_intervals);
        READ(max_linearizations);
#undef READ
        read_array(e, "prior", f.prior);
        read_array(e, "prior_std", f.prior_std);
        read_array(e, "lower", f.lower);
        read_array(e, "upper", f.upper);
        if (!j.at("lqr_factors").is_null()) j.at("lqr_factors").get_to(config.lqr_factors);
        if (!j.at("plan").is_null()) {
            j.at("plan").at("states").get_to(config.plan_states);
            j.at("plan").at("forces").get_to(config.plan_forces);
        }
        j.at("initial_state").get_to(config.initial_state);
        j.at("max_swingup_time_s").get_to(config.max_swingup_time_s);
        j.at("balance_hold_time_s").get_to(config.balance_hold_time_s);
        j.at("cart_position_limit").get_to(config.cart_position_limit);
        j.at("balance_angle_rad").get_to(config.balance_angle_rad);
        j.at("balance_rate_rad_s").get_to(config.balance_rate_rad_s);
        j.at("balance_cart_position_m").get_to(config.balance_cart_position_m);
        j.at("system_label").get_to(config.system_label);
        j.at("output_folder_name").get_to(config.output_folder_name);
    } catch (const nlohmann::json::exception& error) {
        throw std::runtime_error("Runtime config " + path.string() + " is not usable (" + error.what() +
                                 "). Write it again with: python main.py runtime-config N");
    }
    const std::size_t nx = config.state_size(), n = config.n_links;
    if (config.problem.horizon < 2 || config.problem.substeps < 1 || !(config.controller.interval_s > 0.0) ||
        !(config.controller.physics_step_s > 0.0) || config.controller.max_iterations < 1) {
        throw std::runtime_error("Runtime config: horizon, steps and intervals must be positive");
    }
    if (config.estimator.ticks < 1 || config.estimator.linearization_ticks < 1 ||
        !(config.estimator.tick_s > 0.0) || !(config.estimator.reading_std > 0.0)) {
        throw std::runtime_error("Runtime config: the estimator's ticks and reading_std must be positive");
    }
    require_size(config.initial_state, nx, "initial_state");
    if (!config.lqr_factors.empty()) require_size(config.lqr_factors, nx * nx * (n + 1), "lqr_factors");
    if (!config.plan_states.empty() || !config.plan_forces.empty()) {
        require_size(config.plan_states, nx * (config.problem.horizon + 1), "plan states");
        require_size(config.plan_forces, config.problem.horizon, "plan forces");
    }
    return config;
}

// The controller for a measured state, or with `from_readings` the one for encoder readings.
inline std::unique_ptr<chain::Controller> make_controller(const RuntimeConfig& config, bool from_readings = false) {
    const auto data = [](const std::vector<double>& values) { return values.empty() ? nullptr : values.data(); };
    return std::make_unique<chain::Controller>(config.n_links, config.problem, config.controller,
                                               data(config.lqr_factors), data(config.plan_states),
                                               data(config.plan_forces), from_readings ? &config.estimator : nullptr);
}
