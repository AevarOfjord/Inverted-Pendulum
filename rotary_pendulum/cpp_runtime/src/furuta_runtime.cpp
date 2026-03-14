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
#include <regex>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

#include "acados/utils/types.h"
#include "acados_c/ocp_nlp_interface.h"
#include "acados_c/sim_interface.h"

#include "acados_solver_furuta_pendulum.h"
#include "acados_sim_solver_furuta_pendulum.h"

namespace {

// ---------------------------------------------------------------------------
// Configuration structs
// ---------------------------------------------------------------------------

struct RuntimeConfig {
    int state_size = 4;
    int input_size = 1;
    int n_horizon  = 0;
    int max_simulation_steps = 0;
    double t_step             = 0.05;
    double balance_hold_time_s = 5.0;
    double torque_limit       = 0.0;
    double arm_vel_limit      = 0.0;
    double link_vel_limit     = 0.0;
    std::string system_label;
    std::string gif_filename;
    std::string output_folder_name;
    std::vector<double> initial_state;
    bool reset_full_guess_on_failure = false;
};

struct RuntimeOptions {
    int steps_override = -1;
    int warmup         = 0;
    std::filesystem::path output_dir;
};

struct StepRecord {
    int    step           = 0;
    double sim_time_s     = 0.0;
    double wall_elapsed_s = 0.0;
    double solve_time_s   = std::numeric_limits<double>::quiet_NaN();
    double tau_Nm         = std::numeric_limits<double>::quiet_NaN();
    // state: [phi, theta, dphi, dtheta]
    std::vector<double> state;
};

// ---------------------------------------------------------------------------
// Config parsing (minimal JSON field extraction via regex)
// ---------------------------------------------------------------------------

std::string read_text(const std::filesystem::path& path) {
    std::ifstream input(path);
    if (!input) {
        throw std::runtime_error("Unable to open file: " + path.string());
    }
    std::ostringstream buffer;
    buffer << input.rdbuf();
    return buffer.str();
}

double extract_number(const std::string& text, const std::string& key) {
    const std::regex pattern("\"" + key + "\"\\s*:\\s*([-+0-9.eE]+)");
    std::smatch match;
    if (!std::regex_search(text, match, pattern)) {
        throw std::runtime_error("Missing numeric key in runtime config: " + key);
    }
    return std::stod(match[1].str());
}

bool extract_bool(const std::string& text, const std::string& key) {
    const std::regex pattern("\"" + key + "\"\\s*:\\s*(true|false)");
    std::smatch match;
    if (!std::regex_search(text, match, pattern)) {
        throw std::runtime_error("Missing boolean key in runtime config: " + key);
    }
    return match[1].str() == "true";
}

std::string extract_string(const std::string& text, const std::string& key) {
    const std::regex pattern("\"" + key + "\"\\s*:\\s*\"([^\"]*)\"");
    std::smatch match;
    if (!std::regex_search(text, match, pattern)) {
        throw std::runtime_error("Missing string key in runtime config: " + key);
    }
    return match[1].str();
}

std::vector<double> extract_number_array(const std::string& text, const std::string& key) {
    const std::regex pattern("\"" + key + "\"\\s*:\\s*\\[([^\\]]*)\\]");
    std::smatch match;
    if (!std::regex_search(text, match, pattern)) {
        throw std::runtime_error("Missing array key in runtime config: " + key);
    }
    std::vector<double> values;
    std::stringstream stream(match[1].str());
    std::string token;
    while (std::getline(stream, token, ',')) {
        const auto first = token.find_first_not_of(" \t\n\r");
        if (first == std::string::npos) continue;
        const auto last = token.find_last_not_of(" \t\n\r");
        values.push_back(std::stod(token.substr(first, last - first + 1)));
    }
    return values;
}

RuntimeConfig load_runtime_config(const std::filesystem::path& config_path) {
    const std::string text = read_text(config_path);
    RuntimeConfig config;
    config.state_size            = static_cast<int>(extract_number(text, "state_size"));
    config.input_size            = static_cast<int>(extract_number(text, "input_size"));
    config.n_horizon             = static_cast<int>(extract_number(text, "n_horizon"));
    config.max_simulation_steps  = static_cast<int>(extract_number(text, "max_simulation_steps"));
    config.t_step                = extract_number(text, "t_step");
    config.balance_hold_time_s   = extract_number(text, "balance_hold_time_s");
    config.torque_limit          = extract_number(text, "torque_limit");
    config.arm_vel_limit         = extract_number(text, "arm_vel_limit");
    config.link_vel_limit        = extract_number(text, "link_vel_limit");
    config.system_label          = extract_string(text, "system_label");
    config.gif_filename          = extract_string(text, "gif_filename");
    config.output_folder_name    = extract_string(text, "output_folder_name");
    config.initial_state         = extract_number_array(text, "initial_state");
    config.reset_full_guess_on_failure = extract_bool(text, "reset_full_guess_on_failure");
    return config;
}

RuntimeOptions parse_args(int argc, char** argv) {
    RuntimeOptions options;
    for (int index = 1; index < argc; ++index) {
        const std::string argument = argv[index];
        auto require_value = [&](const std::string& flag) -> std::string {
            if (index + 1 >= argc) throw std::runtime_error("Missing value for " + flag);
            return argv[++index];
        };
        if (argument == "--steps") {
            options.steps_override = std::stoi(require_value(argument));
        } else if (argument == "--warmup") {
            options.warmup = std::stoi(require_value(argument));
        } else if (argument == "--output-dir") {
            options.output_dir = require_value(argument);
        } else {
            throw std::runtime_error("Unknown argument: " + argument);
        }
    }
    return options;
}

// ---------------------------------------------------------------------------
// Convergence helpers
// ---------------------------------------------------------------------------

double wrapped_angle(double theta) {
    return std::atan2(std::sin(theta), std::cos(theta));
}

bool state_within_balance_thresholds(const std::vector<double>& state) {
    // state: [phi, theta, dphi, dtheta]
    constexpr double angle_threshold    = 0.05;    // rad
    constexpr double rate_threshold     = 0.25;    // rad/s — pendulum angular velocity
    constexpr double arm_vel_threshold  = 1.0;     // rad/s — arm settled

    if (std::abs(wrapped_angle(state[1])) > angle_threshold) return false;
    if (std::abs(state[3]) > rate_threshold)  return false;
    if (std::abs(state[2]) > arm_vel_threshold) return false;
    return true;
}

// ---------------------------------------------------------------------------
// Timing output
// ---------------------------------------------------------------------------

void print_timing_summary(const std::vector<double>& solve_times, double deadline, int warmup, const std::string& label) {
    if (solve_times.empty()) {
        std::cout << label << ": no timing samples available.\n";
        return;
    }

    auto print_stats = [&](const std::vector<double>& times, const std::string& title) {
        std::vector<double> sorted_times = times;
        std::sort(sorted_times.begin(), sorted_times.end());

        const auto percentile = [&](double p) -> double {
            const double pos   = p * static_cast<double>(sorted_times.size() - 1);
            const auto   lower = static_cast<std::size_t>(std::floor(pos));
            const auto   upper = static_cast<std::size_t>(std::ceil(pos));
            const double frac  = pos - static_cast<double>(lower);
            return sorted_times[lower] + frac * (sorted_times[upper] - sorted_times[lower]);
        };

        const double mean = std::accumulate(times.begin(), times.end(), 0.0) / static_cast<double>(times.size());
        const int missed  = static_cast<int>(
            std::count_if(times.begin(), times.end(), [&](double v) { return v > deadline; }));

        std::cout << title << ":\n";
        std::cout << "  samples          = " << times.size() << "\n";
        std::cout << std::fixed << std::setprecision(3);
        std::cout << "  avg              = " << std::setw(8) << 1000.0 * mean                   << " ms\n";
        std::cout << "  median           = " << std::setw(8) << 1000.0 * percentile(0.5)        << " ms\n";
        std::cout << "  p95              = " << std::setw(8) << 1000.0 * percentile(0.95)       << " ms\n";
        std::cout << "  p99              = " << std::setw(8) << 1000.0 * percentile(0.99)       << " ms\n";
        std::cout << "  max              = " << std::setw(8) << 1000.0 * sorted_times.back()    << " ms\n";
        std::cout << "  deadline         = " << std::setw(8) << 1000.0 * deadline               << " ms\n";
        std::cout << "  missed deadlines = " << missed << "\n";
        std::cout << "  real-time safe   = " << (missed == 0 ? "yes" : "no") << "\n";
    };

    std::cout << "\nCold-start solve time: " << std::fixed << std::setprecision(3)
              << 1000.0 * solve_times.front() << " ms\n";
    print_stats(solve_times, label);

    if (warmup < static_cast<int>(solve_times.size())) {
        std::vector<double> steady_state(solve_times.begin() + warmup, solve_times.end());
        std::cout << "\n";
        print_stats(steady_state, "Steady-state solves");
    }
}

void print_step_status(int step, double sim_time, double wall_elapsed, double solve_time,
                       double tau, const std::vector<double>& state) {
    // state: [phi, theta, dphi, dtheta]
    const double theta_wrapped = wrapped_angle(state[1]);
    std::cout << std::fixed << std::setprecision(2)
              << "step " << std::setw(3) << std::setfill('0') << step << std::setfill(' ')
              << " | sim=" << std::setw(6) << sim_time << "s"
              << " | wall=" << std::setw(7) << wall_elapsed << "s"
              << " | solve=" << std::setw(8) << 1000.0 * solve_time << "ms"
              << " | tau=" << std::showpos << std::setw(7) << std::setprecision(3) << tau << std::noshowpos << "Nm"
              << " | theta=" << std::showpos << std::setw(7) << std::setprecision(3)
              << theta_wrapped * 180.0 / M_PI << std::noshowpos << "deg"
              << " | dphi=" << std::showpos << std::setw(7) << std::setprecision(3)
              << state[2] << std::noshowpos << "rad/s"
              << "\n";
}

// ---------------------------------------------------------------------------
// CSV output
// ---------------------------------------------------------------------------

void write_csv(const std::filesystem::path& csv_path,
               const std::vector<StepRecord>& records,
               double deadline) {
    std::ofstream output(csv_path);
    if (!output) {
        throw std::runtime_error("Unable to open CSV for writing: " + csv_path.string());
    }

    // Header matches what main.py's load_time_series_csv expects
    output << "step,sim_time_s,wall_elapsed_s,solve_time_s,solve_time_ms,"
           << "deadline_s,deadline_missed,tau_Nm,"
           << "phi_rad,theta_rad,dphi_rad_s,dtheta_rad_s,theta_wrapped_rad\n";

    output << std::fixed << std::setprecision(16);
    for (const auto& record : records) {
        const bool valid = std::isfinite(record.solve_time_s);
        output << record.step << ","
               << record.sim_time_s << ","
               << record.wall_elapsed_s << ",";
        if (valid) {
            output << record.solve_time_s << "," << (1000.0 * record.solve_time_s);
        } else {
            output << "nan,nan";
        }
        output << "," << deadline
               << "," << (valid && record.solve_time_s > deadline ? 1 : 0)
               << "," << record.tau_Nm
               << "," << record.state[0]    // phi
               << "," << record.state[1]    // theta
               << "," << record.state[2]    // dphi
               << "," << record.state[3]    // dtheta
               << "," << wrapped_angle(record.state[1])
               << "\n";
    }
}

// ---------------------------------------------------------------------------
// acados backend (single model — no dispatch needed)
// ---------------------------------------------------------------------------

class FurutaBackend {
public:
    FurutaBackend() = default;
    ~FurutaBackend() { free_all(); }

    int create() {
        solver_capsule_ = furuta_pendulum_acados_create_capsule();
        if (!solver_capsule_) return 1;
        int status = furuta_pendulum_acados_create(solver_capsule_);
        if (status != 0) return status;

        sim_capsule_ = furuta_pendulum_acados_sim_solver_create_capsule();
        if (!sim_capsule_) return 1;
        status = furuta_pendulum_acados_sim_create(sim_capsule_);
        return status;
    }

    int solve()    { return furuta_pendulum_acados_solve(solver_capsule_); }
    int reset(int reset_qp) { return furuta_pendulum_acados_reset(solver_capsule_, reset_qp); }
    int sim_solve(){ return furuta_pendulum_acados_sim_solve(sim_capsule_); }

    int free_all() {
        int status = 0;
        if (sim_capsule_) {
            status = furuta_pendulum_acados_sim_free(sim_capsule_);
            furuta_pendulum_acados_sim_solver_free_capsule(sim_capsule_);
            sim_capsule_ = nullptr;
        }
        if (solver_capsule_) {
            status = furuta_pendulum_acados_free(solver_capsule_);
            furuta_pendulum_acados_free_capsule(solver_capsule_);
            solver_capsule_ = nullptr;
        }
        return status;
    }

    int nx()      const { return FURUTA_PENDULUM_NX; }
    int nu()      const { return FURUTA_PENDULUM_NU; }
    int horizon() const { return FURUTA_PENDULUM_N;  }

    ocp_nlp_config* nlp_config() const { return furuta_pendulum_acados_get_nlp_config(solver_capsule_); }
    ocp_nlp_dims*   nlp_dims()   const { return furuta_pendulum_acados_get_nlp_dims(solver_capsule_);   }
    ocp_nlp_in*     nlp_in()     const { return furuta_pendulum_acados_get_nlp_in(solver_capsule_);     }
    ocp_nlp_out*    nlp_out()    const { return furuta_pendulum_acados_get_nlp_out(solver_capsule_);    }

    sim_config* sim_config_ptr() const { return furuta_pendulum_acados_get_sim_config(sim_capsule_); }
    void*       sim_dims()       const { return furuta_pendulum_acados_get_sim_dims(sim_capsule_);   }
    sim_in*     sim_in_ptr()     const { return furuta_pendulum_acados_get_sim_in(sim_capsule_);     }
    sim_out*    sim_out_ptr()    const { return furuta_pendulum_acados_get_sim_out(sim_capsule_);    }

private:
    furuta_pendulum_solver_capsule*     solver_capsule_ = nullptr;
    furuta_pendulum_sim_solver_capsule* sim_capsule_    = nullptr;
};

// ---------------------------------------------------------------------------
// Solver interaction helpers
// ---------------------------------------------------------------------------

void set_stage_x(FurutaBackend& b, int stage, const std::vector<double>& x) {
    ocp_nlp_out_set(b.nlp_config(), b.nlp_dims(), b.nlp_out(), b.nlp_in(), stage, "x",
                    const_cast<double*>(x.data()));
}

void set_stage_u(FurutaBackend& b, int stage, const std::vector<double>& u) {
    ocp_nlp_out_set(b.nlp_config(), b.nlp_dims(), b.nlp_out(), b.nlp_in(), stage, "u",
                    const_cast<double*>(u.data()));
}

std::vector<double> get_stage_x(FurutaBackend& b, int stage) {
    std::vector<double> x(static_cast<std::size_t>(b.nx()), 0.0);
    ocp_nlp_out_get(b.nlp_config(), b.nlp_dims(), b.nlp_out(), stage, "x", x.data());
    return x;
}

std::vector<double> get_stage_u(FurutaBackend& b, int stage) {
    std::vector<double> u(static_cast<std::size_t>(b.nu()), 0.0);
    ocp_nlp_out_get(b.nlp_config(), b.nlp_dims(), b.nlp_out(), stage, "u", u.data());
    return u;
}

void set_state_bounds(FurutaBackend& b, const std::vector<double>& x) {
    ocp_nlp_constraints_model_set(b.nlp_config(), b.nlp_dims(), b.nlp_in(), b.nlp_out(),
                                  0, "lbx", const_cast<double*>(x.data()));
    ocp_nlp_constraints_model_set(b.nlp_config(), b.nlp_dims(), b.nlp_in(), b.nlp_out(),
                                  0, "ubx", const_cast<double*>(x.data()));
}

void reset_full_guess(FurutaBackend& b, const std::vector<double>& x, const std::vector<double>& u_guess) {
    for (int stage = 0; stage < b.horizon(); ++stage) {
        set_stage_x(b, stage, x);
        set_stage_u(b, stage, u_guess);
    }
    set_stage_x(b, b.horizon(), x);
}

void shift_warm_start(FurutaBackend& b) {
    for (int stage = 0; stage < b.horizon() - 1; ++stage) {
        set_stage_x(b, stage, get_stage_x(b, stage + 1));
        set_stage_u(b, stage, get_stage_u(b, stage + 1));
    }
    set_stage_u(b, b.horizon() - 1, get_stage_u(b, b.horizon() - 1));
    set_stage_x(b, b.horizon(),     get_stage_x(b, b.horizon()));
}

std::pair<std::vector<double>, double> timed_make_step(
    FurutaBackend& backend,
    const RuntimeConfig& config,
    const std::vector<double>& x_current,
    bool& initialized_guess,
    std::vector<double>& last_successful_u)
{
    const std::vector<double> zero_input(static_cast<std::size_t>(backend.nu()), 0.0);
    if (!initialized_guess) {
        reset_full_guess(backend, x_current, zero_input);
        initialized_guess = true;
    }

    set_state_bounds(backend, x_current);
    const auto tic = std::chrono::steady_clock::now();
    int status = backend.solve();
    double solve_time = std::chrono::duration<double>(std::chrono::steady_clock::now() - tic).count();
    auto u_current = get_stage_u(backend, 0);

    const auto non_finite = [&]() {
        return !std::all_of(u_current.begin(), u_current.end(),
                            [](double v) { return std::isfinite(v); });
    };

    if ((status != 0 && status != 2) || non_finite()) {
        if (!config.reset_full_guess_on_failure) {
            throw std::runtime_error("acados solver failed with status " + std::to_string(status));
        }
        backend.reset(1);
        reset_full_guess(backend, x_current, last_successful_u.empty() ? zero_input : last_successful_u);
        set_state_bounds(backend, x_current);

        const auto retry_tic = std::chrono::steady_clock::now();
        status = backend.solve();
        solve_time += std::chrono::duration<double>(std::chrono::steady_clock::now() - retry_tic).count();
        u_current = get_stage_u(backend, 0);

        if ((status != 0 && status != 2) || non_finite()) {
            throw std::runtime_error("acados solver failed with status " + std::to_string(status));
        }
    }

    last_successful_u = u_current;
    shift_warm_start(backend);
    return {u_current, solve_time};
}

std::vector<double> simulate_step(FurutaBackend& b,
                                  const std::vector<double>& x_current,
                                  const std::vector<double>& u_current)
{
    sim_in_set(b.sim_config_ptr(), b.sim_dims(), b.sim_in_ptr(), "x",
               const_cast<double*>(x_current.data()));
    sim_in_set(b.sim_config_ptr(), b.sim_dims(), b.sim_in_ptr(), "u",
               const_cast<double*>(u_current.data()));

    const int status = b.sim_solve();
    if (status != ACADOS_SUCCESS) {
        throw std::runtime_error("acados sim solver failed with status " + std::to_string(status));
    }

    std::vector<double> next_state(static_cast<std::size_t>(b.nx()), 0.0);
    sim_out_get(b.sim_config_ptr(), b.sim_dims(), b.sim_out_ptr(), "x", next_state.data());
    return next_state;
}

} // namespace

// ---------------------------------------------------------------------------
// main
// ---------------------------------------------------------------------------

int main(int argc, char** argv) {
    try {
        const RuntimeOptions options = parse_args(argc, argv);

        const std::filesystem::path project_root =
            std::filesystem::path(FURUTA_PROJECT_ROOT).lexically_normal();
        const std::filesystem::path config_path =
            project_root / "c_generated_code" / "furuta_ocp" / "runtime_config.json";
        const RuntimeConfig config = load_runtime_config(config_path);

        const std::filesystem::path output_directory =
            options.output_dir.empty()
                ? (project_root / "data" / config.output_folder_name)
                : options.output_dir;
        std::filesystem::create_directories(output_directory);

        FurutaBackend backend;
        const int create_status = backend.create();
        if (create_status != 0) {
            throw std::runtime_error("Failed to create acados runtime with status " +
                                     std::to_string(create_status));
        }

        std::vector<double> x_current = config.initial_state;
        std::vector<double> last_successful_u(static_cast<std::size_t>(backend.nu()), 0.0);
        bool initialized_guess = false;

        const int total_steps =
            options.steps_override > 0 ? options.steps_override : config.max_simulation_steps;
        const int hold_steps_required =
            std::max(1, static_cast<int>(std::llround(config.balance_hold_time_s / config.t_step)));
        int balanced_steps = 0;

        std::cout << "Running " << config.system_label << " — native C++ runtime\n";
        std::cout << "Output directory: " << output_directory << "\n";

        std::vector<StepRecord> records;
        records.push_back({0, 0.0, 0.0,
                           std::numeric_limits<double>::quiet_NaN(),
                           std::numeric_limits<double>::quiet_NaN(),
                           x_current});

        std::vector<double> solve_times;
        const auto wall_start = std::chrono::steady_clock::now();

        for (int step = 0; step < total_steps; ++step) {
            const auto [u_current, solve_time] =
                timed_make_step(backend, config, x_current, initialized_guess, last_successful_u);
            solve_times.push_back(solve_time);

            const double tau         = u_current.front();
            const double sim_time    = static_cast<double>(step) * config.t_step;
            const double wall_before =
                std::chrono::duration<double>(std::chrono::steady_clock::now() - wall_start).count();

            print_step_status(step + 1, sim_time, wall_before, solve_time, tau, x_current);

            x_current = simulate_step(backend, x_current, u_current);
            const double wall_after =
                std::chrono::duration<double>(std::chrono::steady_clock::now() - wall_start).count();

            records.push_back({step + 1,
                               static_cast<double>(step + 1) * config.t_step,
                               wall_after,
                               solve_time,
                               tau,
                               x_current});

            if (state_within_balance_thresholds(x_current)) {
                ++balanced_steps;
            } else {
                balanced_steps = 0;
            }

            if (options.steps_override <= 0 && balanced_steps >= hold_steps_required) {
                break;
            }
        }

        // Final state summary
        std::cout << "\nFinal state:\n" << std::fixed << std::setprecision(4);
        std::cout << "  phi   = " << x_current[0] << " rad\n";
        std::cout << "  theta = " << x_current[1] << " rad  (wrapped: "
                  << wrapped_angle(x_current[1]) * 180.0 / M_PI << " deg)\n";
        std::cout << "  dphi  = " << x_current[2] << " rad/s\n";
        std::cout << "  dtheta= " << x_current[3] << " rad/s\n";

        print_timing_summary(solve_times, config.t_step, options.warmup, "\nAll solves");

        const std::filesystem::path csv_path = output_directory / "time_series.csv";
        write_csv(csv_path, records, config.t_step);
        std::cout << "Saved CSV to " << csv_path << "\n";
        return 0;

    } catch (const std::exception& error) {
        std::cerr << "Error: " << error.what() << "\n";
        return 1;
    }
}
