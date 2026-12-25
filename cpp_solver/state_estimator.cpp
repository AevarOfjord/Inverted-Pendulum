#include "state_estimator.hpp"

#include <algorithm>
#include <cmath>
#include <vector>

#include "chain_model.hpp"

namespace chain {
namespace {

typedef std::vector<double> Matrix;  // row by row

inline void add_scaled(double* target, const double* source, double factor, int count) {
    for (int i = 0; i < count; ++i) target[i] += factor * source[i];
}

// Replace the upper triangle of A by U with A = U'U.
bool factorize(double* A, int n) {
    for (int k = 0; k < n; ++k) {
        double* row = A + k * n;
        if (!(row[k] > 0.0) || !std::isfinite(row[k])) return false;
        const double inverse = 1.0 / std::sqrt(row[k]);
        for (int j = k; j < n; ++j) row[j] *= inverse;
        for (int i = k + 1; i < n; ++i) add_scaled(A + i * n + i, row + i, -row[i], n - i);
    }
    return true;
}

// Replace the n x columns matrix B by the solution of U'X = B.
void solve_transposed(const double* U, int n, double* B, int columns) {
    for (int k = 0; k < n; ++k) {
        double* row = B + k * columns;
        const double inverse = 1.0 / U[k * n + k];
        for (int j = 0; j < columns; ++j) row[j] *= inverse;
        for (int i = k + 1; i < n; ++i) add_scaled(B + i * columns, row, -U[k * n + i], columns);
    }
}

void solve_upper(const double* U, int n, double* b) {
    for (int k = n - 1; k >= 0; --k) {
        for (int j = k + 1; j < n; ++j) b[k] -= U[k * n + j] * b[j];
        b[k] /= U[k * n + k];
    }
}

double friction_curve(double y) { return y / std::sqrt(std::sqrt(1.0 + y * y * y * y)); }
double friction_slope(double y) {
    const double inverse = 1.0 / (1.0 + y * y * y * y);
    return inverse * std::sqrt(std::sqrt(inverse));
}

template <int N>
class Estimator final : public StateEstimator {
    static constexpr int NQ = N + 1;
    static constexpr int NX = 2 * NQ;
    static constexpr int NU = 3 * N + 5;             // unknowns, the motor lag last
    static constexpr int LAG = NU - 1;
    static constexpr int DYNAMIC = NX + NU;          // what the motion depends on
    static constexpr int SIZE = DYNAMIC + N;         // and the encoder offsets
    static constexpr int COLUMNS = SIZE + NQ;        // and a push on the cart and every link
    static constexpr int MOTION = DYNAMIC + NQ;      // columns of the motion's sensitivity

    // Acceleration derivatives at the middle of a few ticks.
    struct Slope {
        double by_state[NQ][NX], by_unknown[NQ][NU + NQ], by_force[NQ];
    };

  public:
    Estimator(const ModelData& model, double force_limit, const EstimatorSettings& settings)
        : data_(model), s_(settings), force_limit_(force_limit), ticks_(settings.ticks),
          slopes_((settings.ticks + settings.linearization_ticks - 1) / settings.linearization_ticks),
          covariance_(SIZE * SIZE), root_(SIZE * SIZE), scratch_(SIZE * SIZE), observed_(ticks_ * NQ * COLUMNS),
          known_(ticks_ * NQ * COLUMNS), errors_(ticks_ * NQ), target_(ticks_ * NQ), carried_(SIZE * COLUMNS),
          carried_known_(SIZE * COLUMNS), scaled_(ticks_ * NQ * COLUMNS), information_(COLUMNS * COLUMNS),
          transposed_(COLUMNS * SIZE), path_((ticks_ + 1) * NX), actings_(ticks_ + 1), by_lag_(ticks_ + 1) {
        const double zero[NQ] = {};
        reset(zero);
    }

    void reset(const double* reading) override {
        std::fill(state_, state_ + NX, 0.0);
        state_[0] = reading[0];
        for (int i = 1; i < NQ; ++i) state_[i] = reading[i] + (i > 1 ? state_[i - 1] : 0.0);
        acting_ = 0.0;
        std::copy(s_.prior, s_.prior + NU, unknowns_);
        std::fill(offsets_, offsets_ + N, 0.0);
        pushed_ = false;
        intervals_ = 0;

        // Absolute angle i is the sum of the joint angles up to i, so errors add up along the chain.
        std::fill(covariance_.begin(), covariance_.end(), 0.0);
        const auto at = [&](int i, int j) -> double& { return covariance_[i * SIZE + j]; };
        const double noise = s_.reading_std * s_.reading_std, offset = s_.offset_std * s_.offset_std;
        at(0, 0) = s_.cart_reading_std * s_.cart_reading_std;
        for (int i = 0; i < N; ++i) {
            for (int j = 0; j < N; ++j) at(1 + i, 1 + j) = (std::min(i, j) + 1) * (noise + offset);
            for (int j = 0; j <= i; ++j) at(1 + i, DYNAMIC + j) = at(DYNAMIC + j, 1 + i) = -offset;
            at(DYNAMIC + i, DYNAMIC + i) = offset;
        }
        for (int i = NQ; i < NX; ++i) at(i, i) = s_.initial_rate_std * s_.initial_rate_std;
        for (int i = 0; i < NU; ++i) at(NX + i, NX + i) = s_.prior_std[i] * s_.prior_std[i];
        use(unknowns_);
    }

    bool update(const double* readings, const double* forces) override {
        double state[NX], unknowns[NU], offsets[N], end[NX], found[SIZE] = {}, solution[COLUMNS], step[SIZE], shift[SIZE];
        double push_std[NQ] = {s_.cart_friction_curve_error * std::fabs(unknowns_[2 * N + 1])};
        double acting = acting_;
        bool pushed = false;
        ++intervals_;
        bool usable = square_root();
        for (int round = 0; usable && round < s_.max_linearizations; ++round) {
            shifted(found, shift);
            for (int i = 0; i < NX; ++i) state[i] = state_[i] + shift[i];
            for (int i = 0; i < NU; ++i) unknowns[i] = clip(i, unknowns_[i] + shift[NX + i]);
            for (int i = 0; i < N; ++i) offsets[i] = offsets_[i] + shift[DYNAMIC + i];
            use(unknowns);
            linearize(state, acting_, forces);
            compare(offsets, readings);
            std::copy(&path_[ticks_ * NX], &path_[ticks_ * NX] + NX, end);
            acting = actings_[ticks_];

            // Count everything unknown in standard deviations from the last estimate.
            const int rows = ticks_ * NQ;
            by_root(observed_, rows, known_);
            by_root(carried_, SIZE, carried_known_);
            for (int r = 0; r < rows; ++r) {
                target_[r] = errors_[r];
                for (int j = 0; j < SIZE; ++j) target_[r] += known_[r * COLUMNS + j] * found[j];
            }
            double surprise = 0.0;
            usable = explain(push_std, solution, surprise);
            pushed = surprise > counted_ + s_.surprise_limit * std::sqrt(2.0 * counted_);
            double stds[NQ];
            for (int i = 0; i < NQ; ++i) stds[i] = pushed ? s_.push_std : push_std[i];
            if (usable && pushed) usable = explain(stds, solution, surprise);
            double largest = 0.0;
            for (int i = 0; i < SIZE; ++i) {
                for (int j = 0; j < NQ; ++j) carried_known_[i * COLUMNS + SIZE + j] *= stds[j];
                step[i] = solution[i] - found[i];
                largest = std::max(largest, std::fabs(step[i]));
            }
            usable = usable && std::isfinite(largest);
            if (intervals_ > s_.relinearized_intervals || largest < s_.relinearization_step) break;
            // The last linearization keeps the step it was solved for.
            if (round + 1 < s_.max_linearizations) std::copy(solution, solution + SIZE, found);
        }
        if (usable) {
            // `step` and the pushes are what the last simulation did not include yet.
            for (int i = 0; i < NX; ++i) {
                const double* row = &carried_known_[i * COLUMNS];
                for (int j = 0; j < SIZE; ++j) end[i] += row[j] * step[j];
                for (int j = SIZE; j < COLUMNS; ++j) end[i] += row[j] * solution[j];
            }
            for (int i = 0; i < NX; ++i) usable = usable && std::isfinite(end[i]);
        }
        if (!usable) {
            use(unknowns_);
            predict(state_, acting_, forces);
            return false;
        }
        shifted(solution, shift);
        std::copy(end, end + NX, state_);
        acting_ = acting;
        pushed_ = pushed;
        for (int i = 0; i < NU; ++i) unknowns_[i] = clip(i, unknowns_[i] + shift[NX + i]);
        for (int i = 0; i < N; ++i) offsets_[i] += shift[DYNAMIC + i];
        use(unknowns_);
        carry_covariance();
        return true;
    }

    void predict(double* state, double& acting, const double* forces) override {
        for (int k = 0; k < ticks_; ++k) {
            acting += share_ * (forces[k] - acting);
            advance(state, acting, s_.tick_s);
        }
    }

    void compensate(double* state, double& acting, const double* planned, double* forces) override {
        for (int k = 0; k < ticks_; ++k) {
            const double command = planned[k] + cart_friction(state[NQ]);
            forces[k] = std::max(std::min(command, force_limit_), -force_limit_);
            acting += share_ * (forces[k] - acting);
            advance(state, acting, s_.tick_s);
        }
    }

    void lead(double* state, double acting) override { advance(state, acting, unknowns_[LAG] * s_.tick_s); }

    const double* state() const override { return state_; }
    double acting_force() const override { return acting_; }
    const double* unknowns() const override { return unknowns_; }
    const double* offsets() const override { return offsets_; }
    bool pushed() const override { return pushed_; }

  private:
    double clip(int i, double value) const { return std::max(std::min(value, s_.upper[i]), s_.lower[i]); }

    // ---- Motion ----------------------------------------------------------------------

    void use(const double* unknowns) {
        model_.set(data_, unknowns, unknowns + N + 1);
        joint_dry_ = unknowns + 2 * N + 2;
        joint_speed_ = std::exp(unknowns[NU - 2]);
        model_.set_dry_friction(joint_dry_, joint_speed_);
        extra_damping_ = (unknowns[N] - 1.0) * data_.cart_damping;
        cart_dry_ = unknowns[2 * N + 1];
        cart_speed_ = std::exp(unknowns[NU - 3]);
        lag_ = unknowns[LAG];
        share_ = 1.0 - std::exp(-1.0 / lag_);
    }

    // What resists the cart beyond the nominal damping.
    double cart_friction(double speed) const {
        return cart_dry_ * friction_curve(speed / cart_speed_) + extra_damping_ * speed;
    }

    // One Runge-Kutta step under a constant motor force.
    void advance(double* x, double force, double h) const {
        static const double node[4] = {0.0, 0.5, 0.5, 1.0}, weight[4] = {1.0 / 6.0, 1.0 / 3.0, 1.0 / 3.0, 1.0 / 6.0};
        double kq[NQ] = {}, kv[NQ] = {}, end[NX];
        std::copy(x, x + NX, end);
        for (int stage = 0; stage < 4; ++stage) {
            Vec q[NQ], v[NQ];
            for (int i = 0; i < NQ; ++i) {
                q[i] = broadcast(x[i] + node[stage] * h * kq[i]);
                kq[i] = x[NQ + i] + node[stage] * h * kv[i];
                v[i] = broadcast(kq[i]);
            }
            typename ChainModel<N>::Point p;
            model_.accelerate(q, v, broadcast(force - cart_friction(kq[0])), p);
            for (int i = 0; i < NQ; ++i) {
                kv[i] = p.acc[i][0];
                end[i] += weight[stage] * h * kq[i];
                end[NQ + i] += weight[stage] * h * kv[i];
            }
        }
        std::copy(end, end + NX, x);
    }

    // Derivatives of the acceleration at the middle of every group of ticks.
    void find_slopes() {
        const int groups = static_cast<int>(slopes_.size());
        for (int first = 0; first < groups; first += kWidth) {
            double lanes[NX + 1][kWidth];
            for (int lane = 0; lane < kWidth; ++lane) {
                const int start = std::min(first + lane, groups - 1) * s_.linearization_ticks;
                const int middle = start + std::min(s_.linearization_ticks, ticks_ - start) / 2;
                for (int i = 0; i < NX; ++i) lanes[i][lane] = path_[middle * NX + i];
                lanes[NX][lane] = actings_[middle + 1];
                lanes[NX][lane] -= cart_friction(lanes[NQ][lane]);
            }
            Vec q[NQ], v[NQ], none[NQ][NX] = {}, dq[NQ][NX] = {}, dv[NQ][NX] = {}, by_state[NQ][NX], by_mass[NQ][NX];
            for (int i = 0; i < NQ; ++i) {
                q[i] = load(lanes[i]);
                v[i] = load(lanes[NQ + i]);
                if (i > 0) dq[i][i - 1] = broadcast(1.0);
                dv[i][NQ + i - 1] = broadcast(1.0);
            }
            typename ChainModel<N>::Point p;
            model_.accelerate(q, v, load(lanes[NX]), p);
            model_.template accelerate_sensitivity<ByStateAndForce>(v, p, dq, dv, by_state);
            model_.template accelerate_sensitivity<ByMassScale>(v, p, none, none, by_mass);

            // Generalized forces of joint friction and pushes, before dividing by the mass matrix.
            Vec torque[2 * N + 1 + N][NQ] = {};
            Vec *damping = torque[0], *dry = torque[N], *speed = torque[2 * N], *push = torque[2 * N + 1];
            for (int j = 0; j < N; ++j) {
                damping[j * NQ + 1 + j] = -data_.damping[j] * v[1 + j];
                const Vec y = (j > 0 ? v[1 + j] - v[j] : v[1]) / joint_speed_;
                const Vec inverse = 1.0 / (1.0 + y * y * y * y);
                const Vec root = square_root(square_root(inverse));
                dry[j * NQ + 1 + j] = -y * root;
                const Vec faster = joint_dry_[j] * y * inverse * root;
                speed[1 + j] += faster;
                if (j > 0) {
                    dry[j * NQ + j] = y * root;
                    speed[j] -= faster;
                }
                push[j * NQ] = broadcast(1.0);
                for (int i = 0; i <= j; ++i) push[j * NQ + 1 + i] = data_.lengths[i] * p.c[i];
            }
            for (auto& column : torque) model_.solve_mass(p, column);

            for (int lane = 0; lane < kWidth && first + lane < groups; ++lane) {
                Slope& slope = slopes_[first + lane];
                const double cart_rate = v[0][lane], y = cart_rate / cart_speed_;
                const double by_speed = -extra_damping_ - cart_dry_ * friction_slope(y) / cart_speed_;
                for (int i = 0; i < NQ; ++i) {
                    const double by_force = slope.by_force[i] = by_state[i][NX - 1][lane];
                    slope.by_state[i][0] = 0.0;
                    for (int j = 1; j < NX; ++j) slope.by_state[i][j] = by_state[i][j - 1][lane];
                    slope.by_state[i][NQ] += by_force * by_speed;
                    double* row = slope.by_unknown[i];
                    for (int j = 0; j < N; ++j) {
                        row[j] = by_mass[i][j][lane];
                        row[N + 1 + j] = damping[j * NQ + i][lane];
                        row[2 * N + 2 + j] = dry[j * NQ + i][lane];
                        row[NU + 1 + j] = push[j * NQ + i][lane];
                    }
                    row[N] = -by_force * data_.cart_damping * cart_rate;
                    row[2 * N + 1] = -by_force * friction_curve(y);
                    row[NU - 3] = by_force * cart_dry_ * friction_slope(y) * y;
                    row[NU - 2] = speed[i][lane];
                    row[LAG] = 0.0;  // filled per tick, from by_lag_
                    row[NU] = by_force;
                }
            }
        }
    }

    // Simulate the interval, and how its motion changes with everything unknown.
    void linearize(const double* state, double acting, const double* forces) {
        std::copy(state, state + NX, path_.begin());
        actings_[0] = acting;
        by_lag_[0] = 0.0;
        const double share_slope = -std::exp(-1.0 / lag_) / (lag_ * lag_);
        for (int k = 0; k < ticks_; ++k) {
            const double missing = forces[k] - actings_[k];
            by_lag_[k + 1] = by_lag_[k] * (1.0 - share_) + share_slope * missing;
            actings_[k + 1] = actings_[k] + share_ * missing;
            double* next = &path_[(k + 1) * NX];
            std::copy(next - NX, next, next);
            advance(next, actings_[k + 1], s_.tick_s);
        }
        find_slopes();

        double S[NX][MOTION] = {};
        for (int i = 0; i < NX; ++i) S[i][i] = 1.0;
        const double h = s_.tick_s;
        for (int k = 0; k < ticks_; ++k) {
            const Slope& slope = slopes_[k / s_.linearization_ticks];
            double change[NX][MOTION] = {};
            for (int i = 0; i < NQ; ++i) {
                add_scaled(change[i], S[NQ + i], h, MOTION);
                double* row = change[NQ + i];
                for (int j = 1; j < NX; ++j) add_scaled(row, S[j], h * slope.by_state[i][j], MOTION);
                add_scaled(row + NX, slope.by_unknown[i], h, NU + NQ);
                row[NX + LAG] += h * slope.by_force[i] * by_lag_[k + 1];
            }
            for (int i = 0; i < NQ; ++i) {
                add_scaled(S[i], change[i], 1.0, MOTION);
                add_scaled(S[i], change[NQ + i], 0.5 * h, MOTION);
                add_scaled(S[NQ + i], change[NQ + i], 1.0, MOTION);
                for (int j = 1; j < NX; ++j) add_scaled(S[NQ + i], change[j], 0.5 * h * slope.by_state[i][j], MOTION);
            }
            for (int i = 0; i < NQ; ++i) {
                double* row = &observed_[(k * NQ + i) * COLUMNS];
                spread_columns(S[i], row);
                if (i > 1) {
                    add_scaled(row, S[i - 1], -1.0, DYNAMIC);
                    add_scaled(row + SIZE, S[i - 1] + DYNAMIC, -1.0, NQ);
                }
                if (i > 0) row[DYNAMIC + i - 1] = 1.0;
            }
        }
        std::fill(carried_.begin(), carried_.end(), 0.0);
        for (int i = 0; i < NX; ++i) spread_columns(S[i], &carried_[i * COLUMNS]);
        for (int i = NX; i < SIZE; ++i) carried_[i * COLUMNS + i] = 1.0;
    }

    // The offsets sit between the unknowns and the pushes.
    static void spread_columns(const double* from, double* to) {
        std::copy(from, from + DYNAMIC, to);
        std::fill(to + DYNAMIC, to + SIZE, 0.0);
        std::copy(from + DYNAMIC, from + MOTION, to + SIZE);
    }

    // ---- Statistics ------------------------------------------------------------------

    // Stretch per force: the short way to the motor and the long way round share the load.
    double belt_compliance(double position) const {
        if (!(s_.belt_stiffness > 0.0)) return 0.0;
        const double near = std::min(std::max(s_.belt_to_motor - position, 0.0), s_.belt_length);
        return near * (s_.belt_length - near) / (s_.belt_length * s_.belt_stiffness);
    }

    // Errors of the simulated interval in standard deviations of a reading.
    void compare(const double* offsets, const double* readings) {
        counted_ = 0;
        for (int k = 0; k < ticks_; ++k) {
            const double* x = &path_[(k + 1) * NX];
            // The motor runs ahead of the cart by what its force, less that for the rotor, stretches the belt.
            const double acceleration = (x[NQ] - x[NQ - NX]) / s_.tick_s;
            const double stretch = belt_compliance(x[0]) * (actings_[k + 1] - s_.rotor_mass * acceleration);
            for (int i = 0; i < NQ; ++i) {
                const double reading = readings[k * NQ + i];
                const double expected = i == 0 ? x[0] + stretch : x[i] - (i > 1 ? x[i - 1] : 0.0) + offsets[i - 1];
                const double inverse = 1.0 / (i == 0 ? s_.cart_reading_std : s_.reading_std);
                const bool present = std::isfinite(reading);
                double* row = &observed_[(k * NQ + i) * COLUMNS];
                for (int j = 0; j < COLUMNS; ++j) row[j] *= present ? inverse : 0.0;
                errors_[k * NQ + i] = present ? (reading - expected) * inverse : 0.0;
                counted_ += present;
            }
        }
    }

    // Lower triangular square root of the covariance.  Its entries differ by many orders of
    // magnitude, so each is first divided by its size.
    bool square_root() {
        double spread[SIZE];
        for (int i = 0; i < SIZE; ++i) spread[i] = std::sqrt(covariance_[i * SIZE + i]) + 1.0e-12;
        for (int i = 0; i < SIZE; ++i)
            for (int j = 0; j < SIZE; ++j)
                scratch_[i * SIZE + j] = covariance_[i * SIZE + j] / (spread[i] * spread[j]) + (i == j ? 1.0e-10 : 0.0);
        if (!factorize(scratch_.data(), SIZE)) return false;
        for (int i = 0; i < SIZE; ++i)
            for (int j = 0; j < SIZE; ++j) root_[i * SIZE + j] = j <= i ? spread[i] * scratch_[j * SIZE + i] : 0.0;
        return true;
    }

    static Vec square_root(Vec value) { return chain::square_root(value); }

    void shifted(const double* solution, double* shift) const {
        for (int i = 0; i < SIZE; ++i) {
            shift[i] = 0.0;
            for (int j = 0; j <= i; ++j) shift[i] += root_[i * SIZE + j] * solution[j];
        }
    }

    // out = M with its first SIZE columns multiplied by the root.
    void by_root(const Matrix& M, int rows, Matrix& out) const {
        for (int r = 0; r < rows; ++r) {
            const double* from = &M[r * COLUMNS];
            double* to = &out[r * COLUMNS];
            std::fill(to, to + SIZE, 0.0);
            for (int k = 0; k < SIZE; ++k)
                if (from[k] != 0.0) add_scaled(to, &root_[k * SIZE], from[k], k + 1);
            std::copy(from + SIZE, from + COLUMNS, to + SIZE);
        }
    }

    // Find the likeliest unknowns, their information matrix, and how unlikely the readings still are.
    bool explain(const double* push_std, double* solution, double& surprise) {
        const int rows = ticks_ * NQ;
        std::fill(information_.begin(), information_.end(), 0.0);
        std::fill(solution, solution + COLUMNS, 0.0);
        for (int i = 0; i < COLUMNS; ++i) information_[i * COLUMNS + i] = 1.0;
        for (int r = 0; r < rows; ++r) {
            const double* from = &known_[r * COLUMNS];
            double* row = &scaled_[r * COLUMNS];
            std::copy(from, from + SIZE, row);
            for (int j = 0; j < NQ; ++j) row[SIZE + j] = from[SIZE + j] * push_std[j];
            for (int i = 0; i < COLUMNS; ++i) add_scaled(&information_[i * COLUMNS + i], row + i, row[i], COLUMNS - i);
            add_scaled(solution, row, target_[r], COLUMNS);
        }
        if (!factorize(information_.data(), COLUMNS)) return false;
        solve_transposed(information_.data(), COLUMNS, solution, 1);
        solve_upper(information_.data(), COLUMNS, solution);
        surprise = 0.0;
        for (int r = 0; r < rows; ++r) {
            double left = target_[r];
            for (int j = 0; j < COLUMNS; ++j) left -= scaled_[r * COLUMNS + j] * solution[j];
            surprise += target_[r] * left;
        }
        return std::isfinite(surprise);
    }

    // Covariance at the end of the interval: carried * information^-1 * carried' + drift.
    void carry_covariance() {
        for (int i = 0; i < SIZE; ++i)
            for (int j = 0; j < COLUMNS; ++j) transposed_[j * SIZE + i] = carried_known_[i * COLUMNS + j];
        solve_transposed(information_.data(), COLUMNS, transposed_.data(), SIZE);
        std::fill(covariance_.begin(), covariance_.end(), 0.0);
        for (int k = 0; k < COLUMNS; ++k) {
            const double* row = &transposed_[k * SIZE];
            for (int i = 0; i < SIZE; ++i) add_scaled(&covariance_[i * SIZE + i], row + i, row[i], SIZE - i);
        }
        for (int i = 0; i < SIZE; ++i)
            for (int j = 0; j < i; ++j) covariance_[i * SIZE + j] = covariance_[j * SIZE + i];
        for (int i = NQ; i < NX; ++i) {
            const double drift = i == NQ ? s_.cart_rate_drift : s_.link_rate_drift;
            covariance_[i * SIZE + i] += drift * drift;
        }
    }

    const ModelData data_;
    const EstimatorSettings s_;
    const double force_limit_;
    const int ticks_;
    ChainModel<N> model_;
    const double* joint_dry_ = nullptr;
    double joint_speed_ = 1.0, extra_damping_ = 0.0, cart_dry_ = 0.0, cart_speed_ = 1.0, lag_ = 1.0, share_ = 1.0;

    double state_[NX], unknowns_[NU], offsets_[N], acting_ = 0.0;
    bool pushed_ = false;
    int intervals_ = 0, counted_ = 0;
    std::vector<Slope> slopes_;
    Matrix covariance_, root_, scratch_, observed_, known_, errors_, target_, carried_, carried_known_, scaled_,
        information_, transposed_, path_, actings_, by_lag_;
};

}  // namespace

std::unique_ptr<StateEstimator> StateEstimator::create(int n_links, const ModelData& model, double force_limit,
                                                       const EstimatorSettings& settings) {
    switch (n_links) {
        case 1: return std::make_unique<Estimator<1>>(model, force_limit, settings);
        case 2: return std::make_unique<Estimator<2>>(model, force_limit, settings);
        case 3: return std::make_unique<Estimator<3>>(model, force_limit, settings);
        case 4: return std::make_unique<Estimator<4>>(model, force_limit, settings);
        case 5: return std::make_unique<Estimator<5>>(model, force_limit, settings);
        case 6: return std::make_unique<Estimator<6>>(model, force_limit, settings);
        case 7: return std::make_unique<Estimator<7>>(model, force_limit, settings);
        case 8: return std::make_unique<Estimator<8>>(model, force_limit, settings);
        default: return nullptr;
    }
}

}  // namespace chain
