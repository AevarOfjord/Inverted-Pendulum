#include <algorithm>
#include <chrono>
#include <cmath>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <memory>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

#include "nlohmann/json.hpp"

#include "acados/utils/types.h"
#include "acados_c/ocp_nlp_interface.h"
#include "acados_c/sim_interface.h"

#ifdef HAS_PENDULUM_1LINK
#include "acados_solver_cart_pendulum_1link.h"
#include "acados_sim_solver_cart_pendulum_1link.h"
#endif

#ifdef HAS_PENDULUM_2LINK
#include "acados_solver_cart_pendulum_2link.h"
#include "acados_sim_solver_cart_pendulum_2link.h"
#endif

#ifdef HAS_PENDULUM_3LINK
#include "acados_solver_cart_pendulum_3link.h"
#include "acados_sim_solver_cart_pendulum_3link.h"
#endif

#ifdef HAS_PENDULUM_4LINK
#include "acados_solver_cart_pendulum_4link.h"
#include "acados_sim_solver_cart_pendulum_4link.h"
#endif

#ifdef HAS_PENDULUM_5LINK
#include "acados_solver_cart_pendulum_5link.h"
#include "acados_sim_solver_cart_pendulum_5link.h"
#endif

#ifdef HAS_PENDULUM_6LINK
#include "acados_solver_cart_pendulum_6link.h"
#include "acados_sim_solver_cart_pendulum_6link.h"
#endif

#ifdef HAS_PENDULUM_7LINK
#include "acados_solver_cart_pendulum_7link.h"
#include "acados_sim_solver_cart_pendulum_7link.h"
#endif

namespace {

struct RuntimeConfig {
    int n_links = 0;
    int state_size = 0;
    int input_size = 1;
    int n_horizon = 0;
    int max_simulation_steps = 0;
    double t_step = 0.05;
    double max_swingup_time_s = 20.0;
    double balance_hold_time_s = 10.0;
    double physics_dt = 0.001;
    double m_cart = 0.0;
    double cart_damping = 0.0;
    double cart_acceleration_limit = 0.0;
    double cart_position_limit = 0.0;
    double cart_velocity_limit = 0.0;
    double angular_velocity_limit = 0.0;
    std::vector<double> link_masses;
    std::vector<double> link_lengths;
    std::vector<double> joint_damping;
    std::vector<double> com_positions;
    std::vector<double> link_inertias;
    double gravity = 9.81;
    double mass_matrix_regularization = 0.0;
    std::string system_label;
    std::string gif_filename;
    std::string output_folder_name;
    std::vector<double> initial_state;
    bool reset_state_guess_each_step = false;
    bool reset_full_guess_on_failure = false;
    double convergence_angle_threshold_rad = 0.05;
    double convergence_rate_threshold_rad_s = 0.25;
    double convergence_cart_position_threshold_m = 0.10;
    struct SolverPhaseOptions {
        int max_iter = 0;
        int qp_iter_max = 0;
        double tol_stat = 0.0;
        double tol_eq = 0.0;
        double tol_ineq = 0.0;
        double tol_comp = 0.0;
    };
    struct RuntimePhaseSchedule {
        bool enabled = false;
        SolverPhaseOptions transient;
        SolverPhaseOptions tracking;
    };
    RuntimePhaseSchedule runtime_phase_schedule;
};

enum class RuntimePhase {
    unknown,
    transient,
    tracking,
};

struct RuntimeOptions {
    int links = 3;
    int steps_override = -1;
    int warmup = 0;
    bool quiet = false;
    bool no_csv = false;
    bool json_timing = false;
    std::filesystem::path output_dir;
};

struct StepRecord {
    int step = 0;
    double sim_time_s = 0.0;
    double wall_elapsed_s = 0.0;
    double solve_time_s = std::numeric_limits<double>::quiet_NaN();
    double cart_accel_m_s2 = std::numeric_limits<double>::quiet_NaN();
    double derived_force_N = std::numeric_limits<double>::quiet_NaN();
    std::vector<double> state;
};

RuntimeConfig load_runtime_config(const std::filesystem::path& config_path) {
    std::ifstream input(config_path);
    if (!input) {
        throw std::runtime_error("Unable to open runtime config: " + config_path.string());
    }
    nlohmann::json j;
    try {
        input >> j;
    } catch (const nlohmann::json::parse_error& e) {
        throw std::runtime_error(
            "Failed to parse runtime config " + config_path.string() + ": " + e.what());
    }

    RuntimeConfig config;
    config.n_links                             = j.at("n_links").get<int>();
    config.state_size                          = j.at("state_size").get<int>();
    config.input_size                          = j.at("input_size").get<int>();
    config.n_horizon                           = j.at("n_horizon").get<int>();
    config.max_simulation_steps                = j.at("max_simulation_steps").get<int>();
    config.t_step                              = j.at("t_step").get<double>();
    config.max_swingup_time_s                  = j.value("max_swingup_time_s", 20.0);
    config.balance_hold_time_s                 = j.at("balance_hold_time_s").get<double>();
    config.cart_acceleration_limit             = j.at("cart_acceleration_limit").get<double>();
    config.m_cart                              = j.at("m_cart").get<double>();
    config.cart_damping                        = j.at("cart_damping").get<double>();
    config.cart_position_limit                 = j.at("cart_position_limit").get<double>();
    config.cart_velocity_limit                 = j.at("cart_velocity_limit").get<double>();
    config.angular_velocity_limit              = j.at("angular_velocity_limit").get<double>();
    config.link_masses                         = j.at("link_masses").get<std::vector<double>>();
    config.link_lengths                        = j.at("link_lengths").get<std::vector<double>>();
    config.joint_damping                       = j.at("joint_damping").get<std::vector<double>>();
    config.com_positions                       = j.at("com_positions").get<std::vector<double>>();
    config.link_inertias                       = j.at("link_inertias").get<std::vector<double>>();
    config.gravity                             = j.at("g").get<double>();
    config.mass_matrix_regularization          = j.at("mass_matrix_regularization").get<double>();
    config.system_label                        = j.at("system_label").get<std::string>();
    config.gif_filename                        = j.at("gif_filename").get<std::string>();
    config.output_folder_name                  = j.at("output_folder_name").get<std::string>();
    config.initial_state                       = j.at("initial_state").get<std::vector<double>>();
    config.reset_state_guess_each_step         = j.at("reset_state_guess_each_step").get<bool>();
    config.reset_full_guess_on_failure         = j.at("reset_full_guess_on_failure").get<bool>();
    config.physics_dt                          = j.value("physics_dt", 0.001);
    config.convergence_angle_threshold_rad     = j.at("convergence_angle_threshold_rad").get<double>();
    config.convergence_rate_threshold_rad_s    = j.at("convergence_rate_threshold_rad_s").get<double>();
    config.convergence_cart_position_threshold_m = j.at("convergence_cart_position_threshold_m").get<double>();
    if (j.contains("runtime_phase_schedule") && j.at("runtime_phase_schedule").is_object()) {
        const auto& schedule = j.at("runtime_phase_schedule");
        auto parse_phase = [](const nlohmann::json& phase_json) {
            RuntimeConfig::SolverPhaseOptions phase;
            phase.max_iter = phase_json.at("max_iter").get<int>();
            phase.tol_stat = phase_json.at("tol_stat").get<double>();
            phase.tol_eq = phase_json.at("tol_eq").get<double>();
            phase.tol_ineq = phase_json.at("tol_ineq").get<double>();
            phase.tol_comp = phase_json.at("tol_comp").get<double>();
            if (phase_json.contains("qp_iter_max")) {
                phase.qp_iter_max = phase_json.at("qp_iter_max").get<int>();
            }
            return phase;
        };
        if (schedule.contains("transient") && schedule.contains("tracking")) {
            config.runtime_phase_schedule.transient = parse_phase(schedule.at("transient"));
            config.runtime_phase_schedule.tracking = parse_phase(schedule.at("tracking"));
            config.runtime_phase_schedule.enabled = true;
        }
    }
    return config;
}

void validate_runtime_config(const RuntimeConfig& config, int requested_links) {
    if (config.n_links != requested_links) {
        throw std::runtime_error(
            "Runtime config link count mismatch: requested " + std::to_string(requested_links) +
            " but runtime_config.json contains " + std::to_string(config.n_links));
    }
    if (config.n_links < 1 || config.n_links > 7) {
        throw std::runtime_error("Runtime config has invalid n_links=" + std::to_string(config.n_links));
    }
    if (config.state_size <= 0) {
        throw std::runtime_error("Runtime config has invalid state_size=" + std::to_string(config.state_size));
    }
    if (config.input_size <= 0) {
        throw std::runtime_error("Runtime config has invalid input_size=" + std::to_string(config.input_size));
    }
    if (config.n_horizon <= 0) {
        throw std::runtime_error("Runtime config has invalid n_horizon=" + std::to_string(config.n_horizon));
    }
    if (config.max_simulation_steps <= 0) {
        throw std::runtime_error(
            "Runtime config has invalid max_simulation_steps=" + std::to_string(config.max_simulation_steps));
    }
    if (!(config.t_step > 0.0)) {
        throw std::runtime_error("Runtime config must have positive t_step.");
    }
    if (!(config.balance_hold_time_s >= 0.0)) {
        throw std::runtime_error("Runtime config must have non-negative balance_hold_time_s.");
    }
    const auto expect_n_links = [&](const std::vector<double>& values, const char* field_name) {
        if (values.size() != static_cast<std::size_t>(config.n_links)) {
            throw std::runtime_error(
                std::string("Runtime config field ") + field_name + " length mismatch: expected " +
                std::to_string(config.n_links) + ", got " + std::to_string(values.size()));
        }
    };
    expect_n_links(config.link_masses, "link_masses");
    expect_n_links(config.link_lengths, "link_lengths");
    expect_n_links(config.joint_damping, "joint_damping");
    expect_n_links(config.com_positions, "com_positions");
    expect_n_links(config.link_inertias, "link_inertias");
    if (config.initial_state.size() != static_cast<std::size_t>(config.state_size)) {
        throw std::runtime_error(
            "Runtime config initial_state length mismatch: expected " + std::to_string(config.state_size) +
            ", got " + std::to_string(config.initial_state.size()));
    }
    if (config.runtime_phase_schedule.enabled) {
        const auto validate_phase = [](const RuntimeConfig::SolverPhaseOptions& phase, const char* phase_name) {
            if (phase.max_iter <= 0) {
                throw std::runtime_error(std::string("Runtime phase schedule has invalid max_iter for ") + phase_name);
            }
            if (!(phase.tol_stat > 0.0) || !(phase.tol_eq > 0.0) ||
                !(phase.tol_ineq > 0.0) || !(phase.tol_comp > 0.0)) {
                throw std::runtime_error(std::string("Runtime phase schedule has non-positive tolerance for ") + phase_name);
            }
        };
        validate_phase(config.runtime_phase_schedule.transient, "transient");
        validate_phase(config.runtime_phase_schedule.tracking, "tracking");
    }
}

RuntimeOptions parse_args(int argc, char** argv) {
    RuntimeOptions options;

    for (int index = 1; index < argc; ++index) {
        const std::string argument = argv[index];
        auto require_value = [&](const std::string& flag) -> std::string {
            if (index + 1 >= argc) {
                throw std::runtime_error("Missing value for " + flag);
            }
            return argv[++index];
        };

        if (argument == "--links") {
            options.links = std::stoi(require_value(argument));
        } else if (argument == "--steps") {
            options.steps_override = std::stoi(require_value(argument));
        } else if (argument == "--warmup") {
            options.warmup = std::stoi(require_value(argument));
        } else if (argument == "--quiet") {
            options.quiet = true;
        } else if (argument == "--no-csv") {
            options.no_csv = true;
        } else if (argument == "--json-timing") {
            options.json_timing = true;
        } else if (argument == "--output-dir") {
            options.output_dir = require_value(argument);
        } else {
            throw std::runtime_error("Unknown argument: " + argument);
        }
    }

    if (options.links < 1 || options.links > 7) {
        throw std::runtime_error("--links must be in [1, 7]");
    }
    if (options.warmup < 0) {
        throw std::runtime_error("--warmup must be >= 0");
    }
    return options;
}

struct TimingStats {
    std::size_t samples = 0;
    double avg_s = std::numeric_limits<double>::quiet_NaN();
    double median_s = std::numeric_limits<double>::quiet_NaN();
    double p95_s = std::numeric_limits<double>::quiet_NaN();
    double p99_s = std::numeric_limits<double>::quiet_NaN();
    double max_s = std::numeric_limits<double>::quiet_NaN();
    int missed_deadlines = 0;
    double deadline_s = 0.0;
    bool real_time_safe = false;
};

TimingStats compute_timing_stats(const std::vector<double>& times, double deadline) {
    TimingStats stats;
    stats.deadline_s = deadline;
    stats.samples = times.size();
    if (times.empty()) {
        return stats;
    }

    std::vector<double> sorted = times;
    std::sort(sorted.begin(), sorted.end());

    const auto percentile = [&](double p) {
        const double position = p * static_cast<double>(sorted.size() - 1);
        const auto lower = static_cast<std::size_t>(std::floor(position));
        const auto upper = static_cast<std::size_t>(std::ceil(position));
        const double fraction = position - static_cast<double>(lower);
        return sorted[lower] + fraction * (sorted[upper] - sorted[lower]);
    };

    stats.avg_s = std::accumulate(times.begin(), times.end(), 0.0) / static_cast<double>(times.size());
    stats.median_s = percentile(0.5);
    stats.p95_s = percentile(0.95);
    stats.p99_s = percentile(0.99);
    stats.max_s = sorted.back();
    stats.missed_deadlines = static_cast<int>(std::count_if(times.begin(), times.end(), [&](double value) {
        return value > deadline;
    }));
    stats.real_time_safe = stats.missed_deadlines == 0;
    return stats;
}

std::vector<double> wrapped_angles(const std::vector<double>& state, int n_links) {
    std::vector<double> wrapped;
    wrapped.reserve(static_cast<std::size_t>(n_links));
    for (int idx = 0; idx < n_links; ++idx) {
        const double theta = state[1 + idx];
        wrapped.push_back(std::atan2(std::sin(theta), std::cos(theta)));
    }
    return wrapped;
}

struct InverseDynamicsResult {
    std::vector<double> ddtheta;
    double derived_force_N = std::numeric_limits<double>::quiet_NaN();
};

std::vector<double> solve_linear_system(std::vector<double> matrix, std::vector<double> rhs, int size) {
    for (int pivot_index = 0; pivot_index < size; ++pivot_index) {
        int pivot_row = pivot_index;
        double pivot_abs = std::abs(matrix[static_cast<std::size_t>(pivot_index * size + pivot_index)]);
        for (int candidate = pivot_index + 1; candidate < size; ++candidate) {
            const double value_abs = std::abs(matrix[static_cast<std::size_t>(candidate * size + pivot_index)]);
            if (value_abs > pivot_abs) {
                pivot_abs = value_abs;
                pivot_row = candidate;
            }
        }
        if (!(pivot_abs > 0.0)) {
            throw std::runtime_error("Inverse-dynamics mass matrix became singular in native runtime.");
        }
        if (pivot_row != pivot_index) {
            for (int col = pivot_index; col < size; ++col) {
                std::swap(
                    matrix[static_cast<std::size_t>(pivot_index * size + col)],
                    matrix[static_cast<std::size_t>(pivot_row * size + col)]
                );
            }
            std::swap(rhs[static_cast<std::size_t>(pivot_index)], rhs[static_cast<std::size_t>(pivot_row)]);
        }

        const double pivot = matrix[static_cast<std::size_t>(pivot_index * size + pivot_index)];
        for (int row = pivot_index + 1; row < size; ++row) {
            const double factor = matrix[static_cast<std::size_t>(row * size + pivot_index)] / pivot;
            if (factor == 0.0) {
                continue;
            }
            matrix[static_cast<std::size_t>(row * size + pivot_index)] = 0.0;
            for (int col = pivot_index + 1; col < size; ++col) {
                matrix[static_cast<std::size_t>(row * size + col)] -=
                    factor * matrix[static_cast<std::size_t>(pivot_index * size + col)];
            }
            rhs[static_cast<std::size_t>(row)] -= factor * rhs[static_cast<std::size_t>(pivot_index)];
        }
    }

    std::vector<double> solution(static_cast<std::size_t>(size), 0.0);
    for (int row = size - 1; row >= 0; --row) {
        double value = rhs[static_cast<std::size_t>(row)];
        for (int col = row + 1; col < size; ++col) {
            value -= matrix[static_cast<std::size_t>(row * size + col)] * solution[static_cast<std::size_t>(col)];
        }
        solution[static_cast<std::size_t>(row)] = value / matrix[static_cast<std::size_t>(row * size + row)];
    }
    return solution;
}

InverseDynamicsResult evaluate_inverse_dynamics(
    const std::vector<double>& state,
    double cart_acceleration,
    const RuntimeConfig& config
) {
    const int n_links = config.n_links;
    const int nq = n_links + 1;
    std::vector<double> theta(static_cast<std::size_t>(n_links), 0.0);
    std::vector<double> dtheta(static_cast<std::size_t>(n_links), 0.0);
    for (int idx = 0; idx < n_links; ++idx) {
        theta[static_cast<std::size_t>(idx)] = state[static_cast<std::size_t>(1 + idx)];
        dtheta[static_cast<std::size_t>(idx)] = state[static_cast<std::size_t>(2 + n_links + idx)];
    }
    const double pos = state[0];
    const double dpos = state[static_cast<std::size_t>(1 + n_links)];

    std::vector<double> sin_theta(static_cast<std::size_t>(n_links), 0.0);
    std::vector<double> cos_theta(static_cast<std::size_t>(n_links), 0.0);
    for (int idx = 0; idx < n_links; ++idx) {
        sin_theta[static_cast<std::size_t>(idx)] = std::sin(theta[static_cast<std::size_t>(idx)]);
        cos_theta[static_cast<std::size_t>(idx)] = std::cos(theta[static_cast<std::size_t>(idx)]);
    }

    std::vector<double> mass_matrix(static_cast<std::size_t>(nq * nq), 0.0);
    auto mass_at = [&](int row, int col) -> double& {
        return mass_matrix[static_cast<std::size_t>(row * nq + col)];
    };
    std::vector<double> bias_forces(static_cast<std::size_t>(nq), 0.0);
    mass_at(0, 0) = config.m_cart;

    double current_joint_x = pos;
    double current_joint_y = 0.0;
    for (int idx = 0; idx < n_links; ++idx) {
        const double link_mass = config.link_masses[static_cast<std::size_t>(idx)];
        const double link_length = config.link_lengths[static_cast<std::size_t>(idx)];
        const double com_offset = config.com_positions[static_cast<std::size_t>(idx)];
        const double link_inertia = config.link_inertias[static_cast<std::size_t>(idx)];

        current_joint_x += link_length * sin_theta[static_cast<std::size_t>(idx)];
        current_joint_y += link_length * cos_theta[static_cast<std::size_t>(idx)];

        std::vector<double> jacobian_linear(static_cast<std::size_t>(2 * nq), 0.0);
        auto jac_at = [&](int row, int col) -> double& {
            return jacobian_linear[static_cast<std::size_t>(row * nq + col)];
        };
        jac_at(0, 0) = 1.0;

        double bias_ax = 0.0;
        double bias_ay = 0.0;
        for (int parent_idx = 0; parent_idx < idx; ++parent_idx) {
            const double parent_length = config.link_lengths[static_cast<std::size_t>(parent_idx)];
            const double parent_sin = sin_theta[static_cast<std::size_t>(parent_idx)];
            const double parent_cos = cos_theta[static_cast<std::size_t>(parent_idx)];
            const double parent_rate = dtheta[static_cast<std::size_t>(parent_idx)];
            jac_at(0, 1 + parent_idx) = parent_length * parent_cos;
            jac_at(1, 1 + parent_idx) = -parent_length * parent_sin;
            bias_ax += -parent_length * parent_sin * parent_rate * parent_rate;
            bias_ay += -parent_length * parent_cos * parent_rate * parent_rate;
        }

        const double link_sin = sin_theta[static_cast<std::size_t>(idx)];
        const double link_cos = cos_theta[static_cast<std::size_t>(idx)];
        const double link_rate = dtheta[static_cast<std::size_t>(idx)];
        jac_at(0, 1 + idx) = com_offset * link_cos;
        jac_at(1, 1 + idx) = -com_offset * link_sin;
        bias_ax += -com_offset * link_sin * link_rate * link_rate;
        bias_ay += -com_offset * link_cos * link_rate * link_rate;

        for (int row = 0; row < nq; ++row) {
            for (int col = 0; col < nq; ++col) {
                const double jtj = jac_at(0, row) * jac_at(0, col) + jac_at(1, row) * jac_at(1, col);
                mass_at(row, col) += link_mass * jtj;
            }
            bias_forces[static_cast<std::size_t>(row)] +=
                link_mass * (jac_at(0, row) * bias_ax + jac_at(1, row) * bias_ay);
        }
        mass_at(1 + idx, 1 + idx) += link_inertia;
    }

    for (int idx = 0; idx < n_links; ++idx) {
        double downstream_mass = 0.0;
        for (int tail = idx + 1; tail < n_links; ++tail) {
            downstream_mass += config.link_masses[static_cast<std::size_t>(tail)];
        }
        bias_forces[static_cast<std::size_t>(1 + idx)] +=
            -config.gravity * sin_theta[static_cast<std::size_t>(idx)] *
            (config.link_masses[static_cast<std::size_t>(idx)] * config.com_positions[static_cast<std::size_t>(idx)] +
             config.link_lengths[static_cast<std::size_t>(idx)] * downstream_mass);
    }

    std::vector<double> lower_mass(static_cast<std::size_t>(n_links * n_links), 0.0);
    std::vector<double> lower_rhs(static_cast<std::size_t>(n_links), 0.0);
    for (int row = 0; row < n_links; ++row) {
        lower_rhs[static_cast<std::size_t>(row)] =
            -config.joint_damping[static_cast<std::size_t>(row)] * dtheta[static_cast<std::size_t>(row)]
            - bias_forces[static_cast<std::size_t>(1 + row)]
            - mass_at(1 + row, 0) * cart_acceleration;
        for (int col = 0; col < n_links; ++col) {
            lower_mass[static_cast<std::size_t>(row * n_links + col)] = mass_at(1 + row, 1 + col);
        }
        lower_mass[static_cast<std::size_t>(row * n_links + row)] += config.mass_matrix_regularization;
    }

    const std::vector<double> ddtheta = solve_linear_system(lower_mass, lower_rhs, n_links);
    double derived_force = mass_at(0, 0) * cart_acceleration + bias_forces[0] + config.cart_damping * dpos;
    for (int idx = 0; idx < n_links; ++idx) {
        derived_force += mass_at(0, 1 + idx) * ddtheta[static_cast<std::size_t>(idx)];
    }

    return {ddtheta, derived_force};
}

std::string format_angles(const std::vector<double>& values) {
    std::ostringstream output;
    output << std::fixed << std::setprecision(3);
    for (std::size_t idx = 0; idx < values.size(); ++idx) {
        if (idx > 0) {
            output << ", ";
        }
        output << std::showpos << values[idx] << std::noshowpos;
    }
    return output.str();
}

void print_timing_summary(const std::vector<double>& solve_times, double deadline, int warmup, const std::string& label) {
    if (solve_times.empty()) {
        std::cout << label << ": no timing samples available.\n";
        return;
    }

    auto print_stats = [&](const std::vector<double>& times, const std::string& title) {
        const TimingStats stats = compute_timing_stats(times, deadline);

        std::cout << title << ":\n";
        std::cout << "  samples          = " << times.size() << "\n";
        std::cout << std::fixed << std::setprecision(3);
        std::cout << "  avg              = " << std::setw(8) << 1000.0 * stats.avg_s << " ms\n";
        std::cout << "  median           = " << std::setw(8) << 1000.0 * stats.median_s << " ms\n";
        std::cout << "  p95              = " << std::setw(8) << 1000.0 * stats.p95_s << " ms\n";
        std::cout << "  p99              = " << std::setw(8) << 1000.0 * stats.p99_s << " ms\n";
        std::cout << "  max              = " << std::setw(8) << 1000.0 * stats.max_s << " ms\n";
        std::cout << "  deadline         = " << std::setw(8) << 1000.0 * deadline << " ms\n";
        std::cout << "  missed deadlines = " << stats.missed_deadlines << "\n";
        std::cout << "  real-time safe   = " << (stats.real_time_safe ? "yes" : "no") << "\n";
    };

    std::cout << "\nCold-start solve time: " << std::fixed << std::setprecision(3) << 1000.0 * solve_times.front() << " ms\n";
    print_stats(solve_times, label);

    if (warmup < static_cast<int>(solve_times.size())) {
        std::vector<double> steady_state(solve_times.begin() + warmup, solve_times.end());
        std::cout << "\n";
        print_stats(steady_state, "Steady-state solves");
    }
}

void print_step_status(int step, double sim_time, double wall_elapsed, double solve_time, double cart_acceleration,
                       const std::vector<double>& state, int n_links) {
    const auto angles = wrapped_angles(state, n_links);
    const double pos = state[0];
    const double dpos = state[1 + n_links];

    std::cout << std::fixed << std::setprecision(2)
              << "step " << std::setw(3) << std::setfill('0') << step << std::setfill(' ')
              << " | sim=" << std::setw(6) << sim_time << "s"
              << " | wall=" << std::setw(7) << wall_elapsed << "s"
              << " | solve=" << std::setw(8) << 1000.0 * solve_time << "ms"
              << " | accel=" << std::showpos << std::setw(8) << std::setprecision(3) << cart_acceleration << std::noshowpos << "m/s^2"
              << " | pos=" << std::showpos << std::setw(7) << pos << std::noshowpos << "m"
              << " | dpos=" << std::showpos << std::setw(7) << dpos << std::noshowpos << "m/s"
              << " | theta_wrapped=[" << format_angles(angles) << "]\n";
}

void write_csv(const std::filesystem::path& csv_path, const std::vector<StepRecord>& records, int n_links, double deadline) {
    std::ofstream output(csv_path);
    if (!output) {
        throw std::runtime_error("Unable to open CSV for writing: " + csv_path.string());
    }

    output << "step,sim_time_s,wall_elapsed_s,solve_time_s,solve_time_ms,deadline_s,deadline_missed,cart_accel_m_s2,derived_force_N,pos_m,dpos_m_s";
    for (int idx = 0; idx < n_links; ++idx) {
        output << ",theta_" << (idx + 1) << "_rad"
               << ",theta_" << (idx + 1) << "_wrapped_rad"
               << ",dtheta_" << (idx + 1) << "_rad_s";
    }
    output << "\n";

    output << std::fixed << std::setprecision(16);
    for (const auto& record : records) {
        const auto angles = wrapped_angles(record.state, n_links);
        const bool valid_solve_time = std::isfinite(record.solve_time_s);
        output << record.step << ","
               << record.sim_time_s << ","
               << record.wall_elapsed_s << ",";
        if (valid_solve_time) {
            output << record.solve_time_s << "," << (1000.0 * record.solve_time_s);
        } else {
            output << "nan,nan";
        }
        output << "," << deadline << "," << (valid_solve_time && record.solve_time_s > deadline ? 1 : 0) << ","
               << record.cart_accel_m_s2 << ","
               << record.derived_force_N << ","
               << record.state[0] << ","
               << record.state[1 + n_links];

        for (int idx = 0; idx < n_links; ++idx) {
            output << "," << record.state[1 + idx]
                   << "," << angles[idx]
                   << "," << record.state[2 + n_links + idx];
        }
        output << "\n";
    }
}

void summarize_final_behavior(const std::vector<StepRecord>& records, int n_links, double t_step) {
    const int samples_in_final_second = std::max(1, static_cast<int>(std::llround(1.0 / t_step)));
    const int start = std::max(0, static_cast<int>(records.size()) - samples_in_final_second);

    double max_wrapped_theta = 0.0;
    double max_dtheta = 0.0;
    double max_pos = 0.0;

    for (int index = start; index < static_cast<int>(records.size()); ++index) {
        const auto angles = wrapped_angles(records[index].state, n_links);
        for (double value : angles) {
            max_wrapped_theta = std::max(max_wrapped_theta, std::abs(value));
        }
        max_pos = std::max(max_pos, std::abs(records[index].state[0]));
        for (int link_index = 0; link_index < n_links; ++link_index) {
            max_dtheta = std::max(max_dtheta, std::abs(records[index].state[2 + n_links + link_index]));
        }
    }

    std::cout << "\nClosed-loop summary over the final second:\n";
    std::cout << std::fixed << std::setprecision(4);
    std::cout << "  max wrapped |theta_i| = " << std::setw(8) << max_wrapped_theta << " rad\n";
    std::cout << "  max |dtheta_i|    = " << std::setw(8) << max_dtheta << " rad/s\n";
    std::cout << "  max |cart pos|    = " << std::setw(8) << max_pos << " m\n";
}

bool state_within_balance_thresholds(
    const std::vector<double>& state,
    int n_links,
    double angle_threshold,
    double rate_threshold,
    double /* cart_position_threshold */
) {
    const auto angles = wrapped_angles(state, n_links);
    for (double value : angles) {
        if (std::abs(value) > angle_threshold) {
            return false;
        }
    }
    for (int link_index = 0; link_index < n_links; ++link_index) {
        if (std::abs(state[2 + n_links + link_index]) > rate_threshold) {
            return false;
        }
    }
    return true;
}

bool state_near_upright_for_fast_phase(const std::vector<double>& state, const RuntimeConfig& config) {
    const auto angles = wrapped_angles(state, config.n_links);
    const double angle_threshold = std::max(4.0 * config.convergence_angle_threshold_rad, 0.20);
    const double rate_threshold = std::max(4.0 * config.convergence_rate_threshold_rad_s, 1.00);
    const double pos = state[0];
    const double dpos = state[1 + config.n_links];

    for (double value : angles) {
        if (std::abs(value) > angle_threshold) {
            return false;
        }
    }
    if (std::abs(pos) > config.cart_position_limit || std::abs(dpos) > 1.50) {
        return false;
    }
    for (int link_index = 0; link_index < config.n_links; ++link_index) {
        if (std::abs(state[2 + config.n_links + link_index]) > rate_threshold) {
            return false;
        }
    }
    return true;
}

class Backend {
public:
    virtual ~Backend() = default;

    virtual int create() = 0;
    virtual int solve() = 0;
    virtual int reset(int reset_qp_solver_mem) = 0;
    virtual int free_all() = 0;

    virtual int nx() const = 0;
    virtual int nu() const = 0;
    virtual int horizon() const = 0;

    virtual ocp_nlp_config* nlp_config() const = 0;
    virtual ocp_nlp_dims* nlp_dims() const = 0;
    virtual ocp_nlp_in* nlp_in() const = 0;
    virtual ocp_nlp_out* nlp_out() const = 0;
    virtual void* nlp_opts() const = 0;
    virtual sim_config* sim_config_ptr() const = 0;
    virtual void* sim_dims() const = 0;
    virtual sim_in* sim_in_ptr() const = 0;
    virtual sim_out* sim_out_ptr() const = 0;

    virtual int sim_solve() = 0;
};

#define DEFINE_BACKEND(LINK_ID)                                                                                          \
class Backend##LINK_ID final : public Backend {                                                                          \
public:                                                                                                                  \
    Backend##LINK_ID() = default;                                                                                        \
    ~Backend##LINK_ID() override { free_all(); }                                                                         \
                                                                                                                         \
    int create() override {                                                                                              \
        solver_capsule_ = cart_pendulum_##LINK_ID##link_acados_create_capsule();                                        \
        if (solver_capsule_ == nullptr) {                                                                                \
            return 1;                                                                                                    \
        }                                                                                                                \
        int status = cart_pendulum_##LINK_ID##link_acados_create(solver_capsule_);                                      \
        if (status != 0) {                                                                                               \
            return status;                                                                                               \
        }                                                                                                                \
        sim_capsule_ = cart_pendulum_##LINK_ID##link_acados_sim_solver_create_capsule();                                \
        if (sim_capsule_ == nullptr) {                                                                                   \
            return 1;                                                                                                    \
        }                                                                                                                \
        status = cart_pendulum_##LINK_ID##link_acados_sim_create(sim_capsule_);                                         \
        if (status != 0) {                                                                                               \
            return status;                                                                                               \
        }                                                                                                                \
        return 0;                                                                                                        \
    }                                                                                                                    \
                                                                                                                         \
    int solve() override { return cart_pendulum_##LINK_ID##link_acados_solve(solver_capsule_); }                       \
    int reset(int reset_qp_solver_mem) override { return cart_pendulum_##LINK_ID##link_acados_reset(solver_capsule_, reset_qp_solver_mem); } \
    int sim_solve() override { return cart_pendulum_##LINK_ID##link_acados_sim_solve(sim_capsule_); }                  \
                                                                                                                         \
    int free_all() override {                                                                                            \
        int status = 0;                                                                                                  \
        if (sim_capsule_ != nullptr) {                                                                                   \
            status = cart_pendulum_##LINK_ID##link_acados_sim_free(sim_capsule_);                                       \
            cart_pendulum_##LINK_ID##link_acados_sim_solver_free_capsule(sim_capsule_);                                 \
            sim_capsule_ = nullptr;                                                                                      \
        }                                                                                                                \
        if (solver_capsule_ != nullptr) {                                                                                \
            status = cart_pendulum_##LINK_ID##link_acados_free(solver_capsule_);                                        \
            cart_pendulum_##LINK_ID##link_acados_free_capsule(solver_capsule_);                                         \
            solver_capsule_ = nullptr;                                                                                   \
        }                                                                                                                \
        return status;                                                                                                   \
    }                                                                                                                    \
                                                                                                                         \
    int nx() const override { return CART_PENDULUM_##LINK_ID##LINK_NX; }                                                \
    int nu() const override { return CART_PENDULUM_##LINK_ID##LINK_NU; }                                                \
    int horizon() const override { return CART_PENDULUM_##LINK_ID##LINK_N; }                                            \
                                                                                                                         \
    ocp_nlp_config* nlp_config() const override { return cart_pendulum_##LINK_ID##link_acados_get_nlp_config(solver_capsule_); } \
    ocp_nlp_dims* nlp_dims() const override { return cart_pendulum_##LINK_ID##link_acados_get_nlp_dims(solver_capsule_); } \
    ocp_nlp_in* nlp_in() const override { return cart_pendulum_##LINK_ID##link_acados_get_nlp_in(solver_capsule_); }   \
    ocp_nlp_out* nlp_out() const override { return cart_pendulum_##LINK_ID##link_acados_get_nlp_out(solver_capsule_); } \
    void* nlp_opts() const override { return cart_pendulum_##LINK_ID##link_acados_get_nlp_opts(solver_capsule_); }      \
    sim_config* sim_config_ptr() const override { return cart_pendulum_##LINK_ID##link_acados_get_sim_config(sim_capsule_); } \
    void* sim_dims() const override { return cart_pendulum_##LINK_ID##link_acados_get_sim_dims(sim_capsule_); }        \
    sim_in* sim_in_ptr() const override { return cart_pendulum_##LINK_ID##link_acados_get_sim_in(sim_capsule_); }      \
    sim_out* sim_out_ptr() const override { return cart_pendulum_##LINK_ID##link_acados_get_sim_out(sim_capsule_); }   \
                                                                                                                         \
private:                                                                                                                 \
    cart_pendulum_##LINK_ID##link_solver_capsule* solver_capsule_ = nullptr;                                            \
    cart_pendulum_##LINK_ID##link_sim_solver_capsule* sim_capsule_ = nullptr;                                           \
}

#ifdef HAS_PENDULUM_1LINK
DEFINE_BACKEND(1);
#endif
#ifdef HAS_PENDULUM_2LINK
DEFINE_BACKEND(2);
#endif
#ifdef HAS_PENDULUM_3LINK
DEFINE_BACKEND(3);
#endif
#ifdef HAS_PENDULUM_4LINK
DEFINE_BACKEND(4);
#endif
#ifdef HAS_PENDULUM_5LINK
DEFINE_BACKEND(5);
#endif
#ifdef HAS_PENDULUM_6LINK
DEFINE_BACKEND(6);
#endif
#ifdef HAS_PENDULUM_7LINK
DEFINE_BACKEND(7);
#endif

#undef DEFINE_BACKEND

std::unique_ptr<Backend> make_backend(int links) {
    switch (links) {
#ifdef HAS_PENDULUM_1LINK
    case 1: return std::make_unique<Backend1>();
#endif
#ifdef HAS_PENDULUM_2LINK
    case 2: return std::make_unique<Backend2>();
#endif
#ifdef HAS_PENDULUM_3LINK
    case 3: return std::make_unique<Backend3>();
#endif
#ifdef HAS_PENDULUM_4LINK
    case 4: return std::make_unique<Backend4>();
#endif
#ifdef HAS_PENDULUM_5LINK
    case 5: return std::make_unique<Backend5>();
#endif
#ifdef HAS_PENDULUM_6LINK
    case 6: return std::make_unique<Backend6>();
#endif
#ifdef HAS_PENDULUM_7LINK
    case 7: return std::make_unique<Backend7>();
#endif
    default: throw std::runtime_error("Unsupported or uncompiled link count: " + std::to_string(links) + ". Did you generate the solver code?");
    }
}

void validate_backend_layout(const RuntimeConfig& config, const Backend& backend) {
    if (backend.nx() != config.state_size) {
        throw std::runtime_error(
            "Generated solver state size mismatch: backend nx=" + std::to_string(backend.nx()) +
            ", runtime config state_size=" + std::to_string(config.state_size));
    }
    if (backend.nu() != config.input_size) {
        throw std::runtime_error(
            "Generated solver input size mismatch: backend nu=" + std::to_string(backend.nu()) +
            ", runtime config input_size=" + std::to_string(config.input_size));
    }
    if (backend.horizon() != config.n_horizon) {
        throw std::runtime_error(
            "Generated solver horizon mismatch: backend N=" + std::to_string(backend.horizon()) +
            ", runtime config n_horizon=" + std::to_string(config.n_horizon));
    }
}

void get_stage_x(Backend& backend, int stage, std::vector<double>& out) {
    ocp_nlp_out_get(backend.nlp_config(), backend.nlp_dims(), backend.nlp_out(), stage, "x", out.data());
}

void get_stage_u(Backend& backend, int stage, std::vector<double>& out) {
    ocp_nlp_out_get(backend.nlp_config(), backend.nlp_dims(), backend.nlp_out(), stage, "u", out.data());
}

void set_state_bounds(Backend& backend, const std::vector<double>& x) {
    ocp_nlp_constraints_model_set(backend.nlp_config(), backend.nlp_dims(), backend.nlp_in(), 0, "lbx",
                                  const_cast<double*>(x.data()));
    ocp_nlp_constraints_model_set(backend.nlp_config(), backend.nlp_dims(), backend.nlp_in(), 0, "ubx",
                                  const_cast<double*>(x.data()));
}

void set_stage_x(Backend& backend, int stage, const std::vector<double>& x) {
    ocp_nlp_out_set(backend.nlp_config(), backend.nlp_dims(), backend.nlp_out(), stage, "x", const_cast<double*>(x.data()));
}

void set_stage_u(Backend& backend, int stage, const std::vector<double>& u) {
    ocp_nlp_out_set(backend.nlp_config(), backend.nlp_dims(), backend.nlp_out(), stage, "u", const_cast<double*>(u.data()));
}

void reset_full_guess(Backend& backend, const std::vector<double>& x, const std::vector<double>& u_guess) {
    for (int stage = 0; stage < backend.horizon(); ++stage) {
        set_stage_x(backend, stage, x);
        set_stage_u(backend, stage, u_guess);
    }
    set_stage_x(backend, backend.horizon(), x);
}

void shift_warm_start(Backend& backend) {
    std::vector<double> temp_x(static_cast<std::size_t>(backend.nx()), 0.0);
    std::vector<double> temp_u(static_cast<std::size_t>(backend.nu()), 0.0);

    for (int stage = 0; stage < backend.horizon() - 1; ++stage) {
        get_stage_x(backend, stage + 1, temp_x);
        set_stage_x(backend, stage, temp_x);
        get_stage_u(backend, stage + 1, temp_u);
        set_stage_u(backend, stage, temp_u);
    }
    get_stage_u(backend, backend.horizon() - 1, temp_u);
    set_stage_u(backend, backend.horizon() - 1, temp_u);
    get_stage_x(backend, backend.horizon(), temp_x);
    set_stage_x(backend, backend.horizon(), temp_x);
}

void set_runtime_solver_option(Backend& backend, const char* field, int value) {
    ocp_nlp_solver_opts_set(backend.nlp_config(), backend.nlp_opts(), field, &value);
}

void set_runtime_solver_option(Backend& backend, const char* field, double value) {
    ocp_nlp_solver_opts_set(backend.nlp_config(), backend.nlp_opts(), field, &value);
}

void apply_runtime_phase_schedule(
    Backend& backend,
    const RuntimeConfig& config,
    const std::vector<double>& x_current,
    RuntimePhase& current_phase
) {
    if (!config.runtime_phase_schedule.enabled) {
        return;
    }

    const RuntimePhase desired_phase = state_near_upright_for_fast_phase(x_current, config)
        ? RuntimePhase::tracking
        : RuntimePhase::transient;
    if (desired_phase == current_phase) {
        return;
    }

    const RuntimeConfig::SolverPhaseOptions& phase_options =
        desired_phase == RuntimePhase::tracking
            ? config.runtime_phase_schedule.tracking
            : config.runtime_phase_schedule.transient;

    set_runtime_solver_option(backend, "max_iter", phase_options.max_iter);
    if (phase_options.qp_iter_max > 0) {
        set_runtime_solver_option(backend, "qp_iter_max", phase_options.qp_iter_max);
    }
    set_runtime_solver_option(backend, "tol_stat", phase_options.tol_stat);
    set_runtime_solver_option(backend, "tol_eq", phase_options.tol_eq);
    set_runtime_solver_option(backend, "tol_ineq", phase_options.tol_ineq);
    set_runtime_solver_option(backend, "tol_comp", phase_options.tol_comp);
    current_phase = desired_phase;
}

std::pair<std::vector<double>, double> timed_make_step(
    Backend& backend,
    const RuntimeConfig& config,
    const std::vector<double>& x_current,
    bool& initialized_guess,
    std::vector<double>& last_successful_u,
    RuntimePhase& current_phase) {
    if (x_current.size() != static_cast<std::size_t>(backend.nx())) {
        throw std::runtime_error(
            "Current state size mismatch: expected " + std::to_string(backend.nx()) +
            ", got " + std::to_string(x_current.size()));
    }
    const std::vector<double> zero_input(static_cast<std::size_t>(backend.nu()), 0.0);
    if (!initialized_guess) {
        reset_full_guess(backend, x_current, zero_input);
        initialized_guess = true;
    }

    if (config.reset_state_guess_each_step) {
        for (int stage = 0; stage <= backend.horizon(); ++stage) {
            set_stage_x(backend, stage, x_current);
        }
    }

    apply_runtime_phase_schedule(backend, config, x_current, current_phase);
    set_state_bounds(backend, x_current);
    const auto tic = std::chrono::steady_clock::now();
    int status = backend.solve();
    double solve_time = std::chrono::duration<double>(std::chrono::steady_clock::now() - tic).count();
    std::vector<double> u_current(static_cast<std::size_t>(backend.nu()), 0.0);
    get_stage_u(backend, 0, u_current);

    const auto non_finite = [&]() {
        return !std::all_of(u_current.begin(), u_current.end(), [](double value) { return std::isfinite(value); });
    };
    const auto build_failure_message = [&](int solver_status) {
        std::string message = "acados solver failed";
        if (solver_status != 0 && solver_status != 2) {
            message += " with status " + std::to_string(solver_status);
        }
        if (non_finite()) {
            message += (solver_status != 0 && solver_status != 2) ? " and returned non-finite control." : " with non-finite control.";
        }
        return message;
    };

    if ((status != 0 && status != 2) || non_finite()) {
        if (!config.reset_full_guess_on_failure) {
            throw std::runtime_error(build_failure_message(status));
        }

        backend.reset(1);
        reset_full_guess(backend, x_current, last_successful_u.empty() ? zero_input : last_successful_u);
        set_state_bounds(backend, x_current);

        const auto retry_tic = std::chrono::steady_clock::now();
        status = backend.solve();
        solve_time += std::chrono::duration<double>(std::chrono::steady_clock::now() - retry_tic).count();
        get_stage_u(backend, 0, u_current);

        if ((status != 0 && status != 2) || non_finite()) {
            throw std::runtime_error(build_failure_message(status));
        }
    }

    last_successful_u = u_current;
    shift_warm_start(backend);
    return {u_current, solve_time};
}

std::vector<double> simulate_step(Backend& backend, const std::vector<double>& x_current, const std::vector<double>& u_current) {
    if (x_current.size() != static_cast<std::size_t>(backend.nx())) {
        throw std::runtime_error(
            "Simulation state size mismatch: expected " + std::to_string(backend.nx()) +
            ", got " + std::to_string(x_current.size()));
    }
    if (u_current.size() != static_cast<std::size_t>(backend.nu())) {
        throw std::runtime_error(
            "Simulation input size mismatch: expected " + std::to_string(backend.nu()) +
            ", got " + std::to_string(u_current.size()));
    }
    sim_in_set(backend.sim_config_ptr(), backend.sim_dims(), backend.sim_in_ptr(), "x", const_cast<double*>(x_current.data()));
    sim_in_set(backend.sim_config_ptr(), backend.sim_dims(), backend.sim_in_ptr(), "u", const_cast<double*>(u_current.data()));

    const int status = backend.sim_solve();
    if (status != ACADOS_SUCCESS) {
        throw std::runtime_error("acados simulation solver failed with status " + std::to_string(status));
    }

    std::vector<double> next_state(static_cast<std::size_t>(backend.nx()), 0.0);
    sim_out_get(backend.sim_config_ptr(), backend.sim_dims(), backend.sim_out_ptr(), "x", next_state.data());
    return next_state;
}

} // namespace

int main(int argc, char** argv) {
    try {
        const RuntimeOptions options = parse_args(argc, argv);
        const std::filesystem::path project_root = std::filesystem::path(PENDULUM_PROJECT_ROOT).lexically_normal();
        const std::filesystem::path config_path =
            project_root / "c_generated_code" / ("pendulum_" + std::to_string(options.links) + "link_ocp") / "runtime_config.json";
        const RuntimeConfig config = load_runtime_config(config_path);
        validate_runtime_config(config, options.links);
        const std::filesystem::path output_directory =
            options.output_dir.empty() ? (project_root / "data" / config.output_folder_name) : options.output_dir;
        std::filesystem::create_directories(output_directory);

        auto backend = make_backend(config.n_links);
        const auto backend_create_start = std::chrono::steady_clock::now();
        const int create_status = backend->create();
        const double backend_create_s =
            std::chrono::duration<double>(std::chrono::steady_clock::now() - backend_create_start).count();
        if (create_status != 0) {
            throw std::runtime_error("Failed to create native acados runtime with status " + std::to_string(create_status));
        }
        validate_backend_layout(config, *backend);

        // Override the sim solver integration period to physics_dt for substep loop.
        double physics_dt_val = config.physics_dt;
        sim_in_set(backend->sim_config_ptr(), backend->sim_dims(),
                   backend->sim_in_ptr(), "T", &physics_dt_val);
        const int physics_substeps = std::max(1,
            static_cast<int>(std::llround(config.t_step / config.physics_dt)));

        std::vector<double> x_current = config.initial_state;
        std::vector<double> last_successful_u(static_cast<std::size_t>(backend->nu()), 0.0);
        bool initialized_guess = false;
        RuntimePhase current_phase = RuntimePhase::unknown;

        const int max_swingup_steps =
            std::max(1, static_cast<int>(std::llround(config.max_swingup_time_s / config.t_step)));
        const int hold_steps_total =
            std::max(1, static_cast<int>(std::llround(config.balance_hold_time_s / config.t_step)));
        const int total_steps = options.steps_override > 0
            ? options.steps_override
            : (max_swingup_steps + hold_steps_total);
        int convergence_step = -1;
        int hold_steps_elapsed = 0;
        int hold_balanced_steps = 0;

        if (!options.quiet && !options.json_timing) {
            std::cout << "Running " << config.system_label << " with native C++ runtime...\n";
            std::cout << "Saving outputs under: " << output_directory << "\n";
        }

        std::vector<StepRecord> records;
        records.push_back(
            StepRecord{
                0,
                0.0,
                0.0,
                std::numeric_limits<double>::quiet_NaN(),
                std::numeric_limits<double>::quiet_NaN(),
                std::numeric_limits<double>::quiet_NaN(),
                x_current,
            });

        std::vector<double> solve_times;
        const auto wall_clock_start = std::chrono::steady_clock::now();

        for (int step = 0; step < total_steps; ++step) {
            const auto [u_current, solve_time] =
                timed_make_step(*backend, config, x_current, initialized_guess, last_successful_u, current_phase);
            solve_times.push_back(solve_time);

            const double cart_acceleration = u_current.front();
            const double derived_force = evaluate_inverse_dynamics(x_current, cart_acceleration, config).derived_force_N;
            const double sim_time = static_cast<double>(step) * config.t_step;
            const double wall_elapsed_before_sim =
                std::chrono::duration<double>(std::chrono::steady_clock::now() - wall_clock_start).count();
            if (!options.quiet && !options.json_timing) {
                print_step_status(step + 1, sim_time, wall_elapsed_before_sim, solve_time, cart_acceleration, x_current, config.n_links);
            }

            for (int sub = 0; sub < physics_substeps; ++sub) {
                x_current = simulate_step(*backend, x_current, u_current);
            }
            const double wall_elapsed_after_sim =
                std::chrono::duration<double>(std::chrono::steady_clock::now() - wall_clock_start).count();
            records.push_back(StepRecord{step + 1, static_cast<double>(step + 1) * config.t_step, wall_elapsed_after_sim, solve_time, cart_acceleration, derived_force,
                                         x_current});

            if (std::abs(x_current[0]) > config.cart_position_limit) {
                if (!options.quiet && !options.json_timing) {
                    std::cout << "Aborting: cart left track at x=" << std::fixed << std::setprecision(3)
                              << x_current[0] << " m (limit " << config.cart_position_limit << " m)\n";
                }
                break;
            }

            const bool in_balance = state_within_balance_thresholds(x_current, config.n_links,
                    config.convergence_angle_threshold_rad,
                    config.convergence_rate_threshold_rad_s,
                    config.convergence_cart_position_threshold_m);

            if (options.steps_override <= 0) {
                if (convergence_step < 0) {
                    // Phase 1: swing-up — looking for first balanced step
                    if (in_balance) {
                        convergence_step = step + 1;
                    } else if (step + 1 >= max_swingup_steps) {
                        break;  // never converged within swing-up budget
                    }
                } else {
                    // Phase 2: hold — measure balance quality
                    hold_steps_elapsed += 1;
                    if (in_balance) {
                        hold_balanced_steps += 1;
                    }
                    if (hold_steps_elapsed >= hold_steps_total) {
                        break;  // hold phase complete
                    }
                }
            }
        }

        const double total_wall_s =
            std::chrono::duration<double>(std::chrono::steady_clock::now() - wall_clock_start).count();
        const TimingStats all_stats = compute_timing_stats(solve_times, config.t_step);
        std::vector<double> steady_times;
        if (options.warmup < static_cast<int>(solve_times.size())) {
            steady_times.assign(solve_times.begin() + options.warmup, solve_times.end());
        }
        const TimingStats steady_stats = compute_timing_stats(steady_times, config.t_step);

        if (options.json_timing) {
            nlohmann::json summary = {
                {"links", config.n_links},
                {"control_interval_ms", 1000.0 * config.t_step},
                {"steps", solve_times.size()},
                {"warmup", options.warmup},
                {"backend_create_ms", 1000.0 * backend_create_s},
                {"total_wall_ms", 1000.0 * total_wall_s},
                {"cold_solve_ms", solve_times.empty() ? std::numeric_limits<double>::quiet_NaN() : 1000.0 * solve_times.front()},
                {"all", {
                    {"samples", all_stats.samples},
                    {"avg_ms", 1000.0 * all_stats.avg_s},
                    {"median_ms", 1000.0 * all_stats.median_s},
                    {"p95_ms", 1000.0 * all_stats.p95_s},
                    {"p99_ms", 1000.0 * all_stats.p99_s},
                    {"max_ms", 1000.0 * all_stats.max_s},
                    {"deadline_ms", 1000.0 * all_stats.deadline_s},
                    {"missed_deadlines", all_stats.missed_deadlines},
                    {"real_time_safe", all_stats.real_time_safe},
                }},
                {"steady", {
                    {"samples", steady_stats.samples},
                    {"avg_ms", 1000.0 * steady_stats.avg_s},
                    {"median_ms", 1000.0 * steady_stats.median_s},
                    {"p95_ms", 1000.0 * steady_stats.p95_s},
                    {"p99_ms", 1000.0 * steady_stats.p99_s},
                    {"max_ms", 1000.0 * steady_stats.max_s},
                    {"deadline_ms", 1000.0 * steady_stats.deadline_s},
                    {"missed_deadlines", steady_stats.missed_deadlines},
                    {"real_time_safe", steady_stats.real_time_safe},
                }},
            };
            std::cout << summary.dump(2) << "\n";
        } else {
            summarize_final_behavior(records, config.n_links, config.t_step);
            std::cout << "\nConstruction:\n";
            std::cout << std::fixed << std::setprecision(3);
            std::cout << "  backend create   = " << std::setw(8) << 1000.0 * backend_create_s << " ms\n";
            std::cout << "  total wall       = " << std::setw(8) << 1000.0 * total_wall_s << " ms\n\n";
            print_timing_summary(solve_times, config.t_step, options.warmup, "All solves");
        }

        if (!options.no_csv) {
            const std::filesystem::path csv_path = output_directory / "time_series.csv";
            write_csv(csv_path, records, config.n_links, config.t_step);
            if (!options.json_timing) {
                std::cout << "Saved CSV data to " << csv_path << "\n";
            }
        }
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << "\n";
        return 1;
    }
}
