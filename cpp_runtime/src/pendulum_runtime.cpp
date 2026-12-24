// Closed-loop swing-up with the C++ controller (cpp_solver/controller.hpp) and a simulated
// pendulum.  A program for real hardware keeps the loop in simulate() and replaces the plant.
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
#include <random>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

#include "runtime_config.hpp"

namespace {

struct RuntimeOptions {
    int links = 3;
    int steps_override = -1;
    int warmup = 0;
    bool quiet = false;
    bool no_csv = false;
    bool json_timing = false;
    std::vector<double> mass_scale;  // plant only: the controller has to find it
    std::vector<double> start_angles;
    double sensor_noise = -1.0;  // from 0 up, the controller gets noisy encoder readings instead of the state
    unsigned seed = 0;
    std::filesystem::path config_path;
    std::filesystem::path output_dir;
};

struct StepRecord {
    int step = 0;
    double sim_time_s = 0.0;
    double wall_elapsed_s = 0.0;
    double solve_time_s = std::numeric_limits<double>::quiet_NaN();
    double force_N = std::numeric_limits<double>::quiet_NaN();
    std::vector<double> state;
    int recovered = 0;
    int late = 0;
};

std::vector<double> parse_list(const std::string& text) {
    std::vector<double> values;
    std::stringstream stream(text);
    for (std::string item; std::getline(stream, item, ',');) values.push_back(std::stod(item));
    return values;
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
        } else if (argument == "--mass-scale") {
            options.mass_scale = parse_list(require_value(argument));
        } else if (argument == "--start-angles") {
            options.start_angles = parse_list(require_value(argument));
        } else if (argument == "--sensor-noise") {
            options.sensor_noise = std::stod(require_value(argument));
            if (!(options.sensor_noise >= 0.0)) throw std::runtime_error("--sensor-noise must be >= 0");
        } else if (argument == "--seed") {
            options.seed = static_cast<unsigned>(std::stoul(require_value(argument)));
        } else if (argument == "--config") {
            options.config_path = require_value(argument);
        } else if (argument == "--output-dir") {
            options.output_dir = require_value(argument);
        } else {
            throw std::runtime_error("Unknown argument: " + argument);
        }
    }

    if (options.links < 1 || options.links > 8) {
        throw std::runtime_error("--links must be in [1, 8]");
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

void print_step_status(int step, double sim_time, double wall_elapsed, double solve_time, double force,
                       const std::vector<double>& state, int n_links) {
    const auto angles = wrapped_angles(state, n_links);
    const double pos = state[0];
    const double dpos = state[1 + n_links];

    std::cout << std::fixed << std::setprecision(2)
              << "step " << std::setw(3) << std::setfill('0') << step << std::setfill(' ')
              << " | sim=" << std::setw(6) << sim_time << "s"
              << " | wall=" << std::setw(7) << wall_elapsed << "s"
              << " | solve=" << std::setw(8) << 1000.0 * solve_time << "ms"
              << " | force=" << std::showpos << std::setw(8) << std::setprecision(3) << force << std::noshowpos << "N"
              << " | pos=" << std::showpos << std::setw(7) << pos << std::noshowpos << "m"
              << " | dpos=" << std::showpos << std::setw(7) << dpos << std::noshowpos << "m/s"
              << " | theta_wrapped=[" << format_angles(angles) << "]\n";
}

void write_csv(const std::filesystem::path& csv_path, const std::vector<StepRecord>& records, int n_links, double deadline) {
    std::ofstream output(csv_path);
    if (!output) {
        throw std::runtime_error("Unable to open CSV for writing: " + csv_path.string());
    }

    output << "step,sim_time_s,wall_elapsed_s,solve_time_s,solve_time_ms,deadline_s,deadline_missed,retry_count,late_control_fallback,force_N,pos_m,dpos_m_s";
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
               << record.recovered << "," << record.late << ","
               << record.force_N << ","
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

bool within_balance_band(const std::vector<double>& state, const RuntimeConfig& config) {
    const int n = config.n_links;
    for (double angle : wrapped_angles(state, n)) {
        if (std::abs(angle) > config.balance_angle_rad) return false;
    }
    for (int link = 0; link < n; ++link) {
        if (std::abs(state[2 + n + link]) > config.balance_rate_rad_s) return false;
    }
    return std::abs(state[0]) <= config.balance_cart_position_m;
}

// The simulated pendulum, integrated at the physics rate.
class SimulatedPlant {
public:
    SimulatedPlant(const RuntimeConfig& config, const std::vector<double>& mass_scale)
        : interval_s_(config.controller.interval_s),
          steps_(std::max(1, static_cast<int>(std::lround(interval_s_ / config.controller.physics_step_s)))),
          trajectory_(2 * static_cast<std::size_t>(config.state_size())) {
        chain::ProblemData data = config.problem;
        data.horizon = 1;
        data.terminal_lqr_scale = 0.0;
        model_ = chain_create(config.n_links, &data);
        chain_set_mass_scale(model_, mass_scale.data());
    }
    ~SimulatedPlant() { chain_destroy(model_); }
    SimulatedPlant(const SimulatedPlant&) = delete;
    SimulatedPlant& operator=(const SimulatedPlant&) = delete;

    // Hold one force for a control interval.
    void advance(std::vector<double>& state, double force) {
        chain_rollout(model_, state.data(), &force, 1, interval_s_, steps_, trajectory_.data());
        std::copy(trajectory_.begin() + static_cast<std::ptrdiff_t>(state.size()), trajectory_.end(), state.begin());
    }

    // Apply one force per physics tick and read the encoders after each of them.
    void advance(std::vector<double>& state, const std::vector<double>& forces, double noise, std::mt19937& random,
                 std::vector<double>& readings) {
        const std::size_t nx = state.size(), nq = nx / 2;
        for (std::size_t tick = 0; tick < forces.size(); ++tick) {
            chain_rollout(model_, state.data(), &forces[tick], 1, interval_s_ / static_cast<double>(forces.size()), 1,
                          trajectory_.data());
            std::copy(trajectory_.begin() + static_cast<std::ptrdiff_t>(nx), trajectory_.end(), state.begin());
            read(state, noise, random, &readings[tick * nq]);
        }
    }

    // The cart position, and the angle of every joint relative to the link below.
    static void read(const std::vector<double>& state, double noise, std::mt19937& random, double* reading) {
        std::normal_distribution<double> normal;
        for (std::size_t i = 0; i < state.size() / 2; ++i)
            reading[i] = state[i] - (i > 1 ? state[i - 1] : 0.0) + noise * normal(random);
    }

private:
    void* model_ = nullptr;
    double interval_s_;
    int steps_;
    std::vector<double> trajectory_;
};

struct RunResult {
    std::vector<StepRecord> records;
    std::vector<double> solve_times;
    std::string outcome = "never_balanced";
    double balance_time_s = std::numeric_limits<double>::quiet_NaN();
    double balance_fraction = 0.0;
    int late = 0, recovered = 0;
};

RunResult simulate(chain::Controller& controller, SimulatedPlant& plant, const RuntimeConfig& config,
                   const RuntimeOptions& options, std::vector<double> state) {
    const double interval = config.controller.interval_s;
    const int swingup_steps = std::max(1, static_cast<int>(std::lround(config.max_swingup_time_s / interval)));
    const int hold_steps = std::max(1, static_cast<int>(std::lround(config.balance_hold_time_s / interval)));
    const int total_steps = options.steps_override > 0 ? options.steps_override : swingup_steps + hold_steps;
    const auto began = std::chrono::steady_clock::now();
    const auto elapsed = [&] { return std::chrono::duration<double>(std::chrono::steady_clock::now() - began).count(); };

    RunResult result;
    StepRecord start;
    start.state = state;
    result.records.push_back(start);
    double force = 0.0;  // what the cart receives during this interval
    const bool from_readings = controller.state_estimator() != nullptr;
    const auto ticks = static_cast<std::size_t>(config.estimator.ticks);
    std::vector<double> forces(ticks, 0.0), applied(ticks, 0.0), readings(ticks * (state.size() / 2));
    std::mt19937 random(options.seed);
    int converged_at = -1, held = 0, balanced = 0;

    for (int step = 0; step < total_steps; ++step) {
        chain::Command command;
        if (!from_readings) {
            command = controller.compute(state.data(), force);
        } else if (step == 0) {
            plant.read(state, options.sensor_noise, random, readings.data());
            command = controller.begin(readings.data());
        } else {
            applied = forces;
            const bool usable = controller.react(readings.data(), applied.data(), force, forces.data());
            command = controller.plan();
            command.failed |= !usable;
        }
        result.solve_times.push_back(command.seconds);
        result.late += command.late;
        result.recovered += command.recovered;
        if (!options.quiet && !options.json_timing) {
            print_step_status(step + 1, step * interval, elapsed(), command.seconds, force, state, config.n_links);
        }
        if (command.failed) {
            result.outcome = "solver_failed";
            break;
        }

        if (from_readings) {
            plant.advance(state, forces, options.sensor_noise, random, readings);
            force = std::accumulate(forces.begin(), forces.end(), 0.0) / static_cast<double>(ticks);
        } else {
            plant.advance(state, force);
        }
        result.records.push_back(StepRecord{step + 1, (step + 1) * interval, elapsed(), command.seconds, force, state,
                                            command.recovered, command.late});
        force = command.force;

        if (!std::isfinite(state[0]) || std::abs(state[0]) > config.cart_position_limit) {
            result.outcome = "left_track";
            break;
        }
        const bool in_balance = within_balance_band(state, config);
        if (converged_at < 0) {
            if (in_balance) {
                converged_at = step + 1;
                result.balance_time_s = converged_at * interval;
                result.outcome = "reached_balance";
            } else if (options.steps_override <= 0 && step + 1 >= swingup_steps) {
                break;
            }
        } else {
            ++held;
            balanced += in_balance;
            if (options.steps_override <= 0 && held >= hold_steps) break;
        }
    }
    if (held > 0) {
        result.balance_fraction = static_cast<double>(balanced) / held;
        if (result.outcome == "reached_balance" && held >= hold_steps && within_balance_band(state, config)) {
            result.outcome = "balanced";
        }
    }
    return result;
}

nlohmann::json to_json(const TimingStats& stats) {
    return {
        {"samples", stats.samples},
        {"avg_ms", 1000.0 * stats.avg_s},
        {"median_ms", 1000.0 * stats.median_s},
        {"p95_ms", 1000.0 * stats.p95_s},
        {"p99_ms", 1000.0 * stats.p99_s},
        {"max_ms", 1000.0 * stats.max_s},
        {"deadline_ms", 1000.0 * stats.deadline_s},
        {"missed_deadlines", stats.missed_deadlines},
        {"real_time_safe", stats.real_time_safe},
    };
}

} // namespace

int main(int argc, char** argv) {
    try {
        const RuntimeOptions options = parse_args(argc, argv);
        const std::filesystem::path project_root = std::filesystem::path(PENDULUM_PROJECT_ROOT).lexically_normal();
        const std::filesystem::path config_path = !options.config_path.empty()
            ? options.config_path
            : project_root / "c_generated_code" / ("pendulum_" + std::to_string(options.links) + "link_ocp") / "runtime_config.json";
        const RuntimeConfig config = load_runtime_config(config_path);
        const auto n_links = static_cast<std::size_t>(config.n_links);
        if (config.n_links != options.links) {
            throw std::runtime_error("The runtime config is for " + std::to_string(config.n_links) + " links, not " +
                                     std::to_string(options.links));
        }
        const std::vector<double> mass_scale =
            options.mass_scale.empty() ? std::vector<double>(n_links, 1.0) : options.mass_scale;
        std::vector<double> state = config.initial_state;
        if (mass_scale.size() != n_links || (!options.start_angles.empty() && options.start_angles.size() != n_links)) {
            throw std::runtime_error("--mass-scale and --start-angles need one value per link");
        }
        std::copy(options.start_angles.begin(), options.start_angles.end(), state.begin() + 1);
        const std::filesystem::path output_directory =
            options.output_dir.empty() ? (project_root / "data" / config.output_folder_name) : options.output_dir;

        const auto create_start = std::chrono::steady_clock::now();
        const auto controller = make_controller(config, options.sensor_noise >= 0.0);
        const double create_s = std::chrono::duration<double>(std::chrono::steady_clock::now() - create_start).count();
        SimulatedPlant plant(config, mass_scale);

        if (!options.quiet && !options.json_timing) {
            std::cout << "Running " << config.system_label << " with native C++ runtime...\n";
        }
        const auto run_start = std::chrono::steady_clock::now();
        const RunResult result = simulate(*controller, plant, config, options, state);
        const double total_wall_s = std::chrono::duration<double>(std::chrono::steady_clock::now() - run_start).count();

        const double interval = config.controller.interval_s;
        if (options.json_timing) {
            std::vector<double> steady_times;
            if (options.warmup < static_cast<int>(result.solve_times.size())) {
                steady_times.assign(result.solve_times.begin() + options.warmup, result.solve_times.end());
            }
            const std::vector<double> found(controller->mass_scale(), controller->mass_scale() + n_links);
            const nlohmann::json summary = {
                {"links", config.n_links},
                {"outcome", result.outcome},
                {"balance_time_s", result.balance_time_s},
                {"balance_fraction", result.balance_fraction},
                {"estimated_mass_scale", found},
                {"late_solves", result.late},
                {"recovered_solves", result.recovered},
                {"control_interval_ms", 1000.0 * interval},
                {"steps", result.solve_times.size()},
                {"warmup", options.warmup},
                {"controller_create_ms", 1000.0 * create_s},
                {"total_wall_ms", 1000.0 * total_wall_s},
                {"cold_solve_ms", 1000.0 * result.solve_times.front()},
                {"all", to_json(compute_timing_stats(result.solve_times, interval))},
                {"steady", to_json(compute_timing_stats(steady_times, interval))},
            };
            std::cout << summary.dump(2) << "\n";
        } else {
            summarize_final_behavior(result.records, config.n_links, interval);
            std::cout << "\nOutcome: " << result.outcome;
            if (std::isfinite(result.balance_time_s)) {
                std::cout << ", upright after " << std::setprecision(2) << result.balance_time_s << " s, in the balance band for "
                          << std::setprecision(1) << 100.0 * result.balance_fraction << "% of the hold";
            }
            std::cout << "\n  late solves      = " << result.late << "\n  recovered solves = " << result.recovered << "\n";
            print_timing_summary(result.solve_times, interval, options.warmup, "All control steps");
        }

        if (!options.no_csv) {
            std::filesystem::create_directories(output_directory);
            const std::filesystem::path csv_path = output_directory / "time_series.csv";
            write_csv(csv_path, result.records, config.n_links, interval);
            if (!options.json_timing) {
                std::cout << "Saved CSV data to " << csv_path << "\n";
            }
        }
        return result.outcome == "solver_failed" ? 1 : 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << "\n";
        return 1;
    }
}
