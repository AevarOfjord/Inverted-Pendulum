// Sequential quadratic programming solver written for this project's swing-up problem.
//
// It solves the same optimal control problem as template_mpc.py builds for acados, and is
// fast because it only solves that problem:
//   * the equations of motion are hand-written and run for several horizon stages at once
//     in SIMD lanes (chain_model.hpp);
//   * there is one input, so every Riccati step divides by a number instead of
//     factorizing a matrix;
//   * the cost Hessian is a diagonal plus one energy vector per stage;
//   * most QPs have no active limit, and are then solved exactly by one Riccati sweep.
//     The interior-point iterations only start when that solution violates a limit.
// See docs/chain_solver.md.
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdlib>
#include <limits>
#include <memory>
#include <new>
#include <vector>

#include "chain_model.hpp"
#include "chain_solver.h"

using namespace chain;

namespace {

template <typename T>
struct AlignedAllocator {
    typedef T value_type;
    AlignedAllocator() = default;
    template <typename U> AlignedAllocator(const AlignedAllocator<U>&) {}
    T* allocate(std::size_t n) { return static_cast<T*>(::operator new(n * sizeof(T), std::align_val_t(64))); }
    void deallocate(T* p, std::size_t) { ::operator delete(p, std::align_val_t(64)); }
    template <typename U> bool operator==(const AlignedAllocator<U>&) const { return true; }
    template <typename U> bool operator!=(const AlignedAllocator<U>&) const { return false; }
};
typedef std::vector<double, AlignedAllocator<double>> Buffer;

struct SolverBase {
    virtual ~SolverBase() = default;
    virtual void set_mass_scale(const double* scale) = 0;
    virtual void set_joint_friction(const double* damping_scale, const double* dry, double speed) = 0;
    virtual void set_lqr(const double* factors) = 0;
    virtual int solve(const double* x0, int max_iterations, double budget_s, Stats* stats) = 0;
    virtual void rollout(const double* x0, const double* u, int intervals, double interval, int substeps, double* out) = 0;
    virtual void one_step_sensitivity(const double* x0, double u, double interval, int substeps, double* out) = 0;
    virtual void mass_sensitivity(const double* x0, double u, double interval, int substeps, double* out) = 0;
    virtual double* states() = 0;
    virtual double* inputs() = 0;
    virtual const double* feedback() = 0;
};

// Columns of fixed-size matrices are padded to whole registers.
template <int ROWS>
constexpr int padded() { return (ROWS + kWidth - 1) / kWidth * kWidth; }

// C[:, j] = M C-major times X[:, j] for columns first..COLS-1, skipping inner index 0.
template <int ROWS, int COLS, int STRIDE>
inline void multiply(const double* M, const double* X, double* C, int first) {
    constexpr int LANES = STRIDE / kWidth;
    constexpr int BLOCK = LANES > 3 ? 2 : 4;
    int j = first;
    for (; j + BLOCK <= COLS; j += BLOCK) {
        Vec acc[BLOCK][LANES] = {};
        for (int k = 1; k < ROWS; ++k) {
            Vec column[LANES];
            for (int l = 0; l < LANES; ++l) column[l] = chain::load(M + k * STRIDE + l * kWidth);
            for (int c = 0; c < BLOCK; ++c) {
                const Vec factor = chain::broadcast(X[(j + c) * STRIDE + k]);
                for (int l = 0; l < LANES; ++l) acc[c][l] += column[l] * factor;
            }
        }
        for (int c = 0; c < BLOCK; ++c)
            for (int l = 0; l < LANES; ++l) chain::store(C + (j + c) * STRIDE + l * kWidth, acc[c][l]);
    }
    for (; j < COLS; ++j) {
        Vec acc[LANES] = {};
        for (int k = 1; k < ROWS; ++k) {
            const Vec factor = chain::broadcast(X[j * STRIDE + k]);
            for (int l = 0; l < LANES; ++l) acc[l] += chain::load(M + k * STRIDE + l * kWidth) * factor;
        }
        for (int l = 0; l < LANES; ++l) chain::store(C + j * STRIDE + l * kWidth, acc[l]);
    }
}

template <int ROWS, int STRIDE>
inline void multiply_vector(const double* M, const double* x, double* out) {
    constexpr int LANES = STRIDE / kWidth;
    Vec acc[LANES] = {};
    for (int k = 0; k < ROWS; ++k) {
        const Vec factor = chain::broadcast(x[k]);
        for (int l = 0; l < LANES; ++l) acc[l] += chain::load(M + k * STRIDE + l * kWidth) * factor;
    }
    for (int l = 0; l < LANES; ++l) chain::store(out + l * kWidth, acc[l]);
}

template <int N>
class Solver final : public SolverBase {
    typedef chain::ChainModel<N> Model;
    static constexpr int NQ = N + 1;
    static constexpr int NX = 2 * NQ;
    static constexpr int NP = padded<NX>();
    static constexpr int MAT = NP * NX;
    static constexpr int NB = N + 2;  // bounded states: cart position, cart velocity, link rates

  public:
    explicit Solver(const ProblemData& data)
        : d(data), H(data.horizon), xs((H + 1) * NX), us(H), x_try((H + 1) * NX), u_try(H),
          A(H * MAT), At(H * MAT), B(H * NP), c(H * NP),
          energy((H + 1) * NP), diag((H + 1) * NP), grad((H + 1) * NP), Huu(H), hu(H),
          P((H + 1) * MAT), p((H + 1) * NP), Pc(H * NP), K(H * NP), inv_huu(H), kff(H), PB(H * NP),
          dx((H + 1) * NP), du(H), qd((H + 1) * NP), qg((H + 1) * NP), rd(H), rg(H), weights(H * NP),
          soft(2 * NB * H), hard(2 * H) {
        for (int i = 0; i < N; ++i) scale[i] = damping_scale[i] = 1.0;
        lqr.assign(NX * NX * (N + 1), 0.0);
        model.set(d.model, scale, damping_scale);
        bounds[0] = d.cart_position_bound;
        bounds[1] = d.cart_velocity_bound;
        index[0] = 0;
        index[1] = NQ;
        for (int j = 0; j < N; ++j) {
            bounds[2 + j] = d.rate_bound;
            index[2 + j] = NQ + 1 + j;
        }
        for (int k = 0; k < H; ++k) {
            const double w = k + 1 < H ? d.dt : 1.0;
            for (int side = 0; side < 2; ++side) {
                for (int i = 0; i < NB; ++i) {
                    soft.linear[2 * NB * k + side * NB + i] = w * (i == 0 ? d.cart_slack_linear : d.slack_linear);
                    soft.quadratic[2 * NB * k + side * NB + i] = w * (i == 0 ? d.cart_slack_quadratic : d.slack_quadratic);
                }
            }
        }
    }

    double* states() override { return xs.data(); }
    double* inputs() override { return us.data(); }
    const double* feedback() override { return K.data(); }

    void set_mass_scale(const double* values) override {
        for (int i = 0; i < N; ++i) scale[i] = values[i];
        model.set(d.model, scale, damping_scale);
        update_terminal();
    }

    void set_joint_friction(const double* values, const double* dry, double speed) override {
        for (int i = 0; i < N; ++i) damping_scale[i] = values[i];
        model.set(d.model, scale, damping_scale);
        model.set_dry_friction(dry, speed);
    }

    // Cholesky factor of the LQR cost-to-go for nominal masses, then its derivative by each scale.
    void set_lqr(const double* factors) override {
        lqr.assign(factors, factors + NX * NX * (N + 1));
        update_terminal();
    }

    void rollout(const double* x0, const double* u, int intervals, double interval, int substeps, double* out) override {
        Vec x[NX];
        for (int i = 0; i < NX; ++i) x[i] = chain::broadcast(out[i] = x0[i]);
        for (int k = 0; k < intervals; ++k) {
            for (int s = 0; s < substeps; ++s) model.step(x, chain::broadcast(u[k]), interval / substeps);
            for (int i = 0; i < NX; ++i) out[(k + 1) * NX + i] = x[i][0];
        }
    }

    // Writes the end state, then d(end)/d(start state, force) row by row.
    void one_step_sensitivity(const double* x0, double u, double interval, int substeps, double* out) override {
        Vec x[NX], S[NX][NX];
        for (int i = 0; i < NX; ++i) x[i] = chain::broadcast(x0[i]);
        identity(S);
        for (int s = 0; s < substeps; ++s) model.template step_with_sensitivity<chain::ByStateAndForce>(x, S, chain::broadcast(u), interval / substeps);
        for (int i = 0; i < NX; ++i) {
            out[i] = x[i][0];
            out[NX + i * (NX + 1)] = i == 0 ? 1.0 : 0.0;
            for (int j = 0; j < NX; ++j) out[NX + i * (NX + 1) + 1 + j] = S[i][j][0];
        }
    }

    // Writes d(end state)/d(mass scales) row by row.
    void mass_sensitivity(const double* x0, double u, double interval, int substeps, double* out) override {
        Vec x[NX], S[NX][NX] = {};
        for (int i = 0; i < NX; ++i) x[i] = chain::broadcast(x0[i]);
        for (int s = 0; s < substeps; ++s)
            model.template step_with_sensitivity<chain::ByMassScale>(x, S, chain::broadcast(u), interval / substeps);
        for (int i = 0; i < NX; ++i)
            for (int j = 0; j < N; ++j) out[i * N + j] = S[i][j][0];
    }

    int solve(const double* x0, int max_iterations, double budget_s, Stats* stats) override {
        const auto began = std::chrono::steady_clock::now();
        const auto elapsed = [&] {
            return std::chrono::duration<double>(std::chrono::steady_clock::now() - began).count();
        };
        Stats result = {};
        int status = kMaxIterations;
        double longest = 0.0, last = 0.0;
        double cost = linearize();
        std::fill(weights.begin(), weights.end(), 0.0);
        for (int iteration = 0; iteration < max_iterations; ++iteration) {
            for (int i = 0; i < NX; ++i) dx[i] = x0[i] - xs[i];
            if (!std::isfinite(cost)) { status = kNotFinite; break; }
            const bool solved = solve_qp(result);
            ++result.sqp_iterations;
            if (!solved) { status = kQpFailed; break; }
            const double step = step_size();
            const double alpha = line_search(x0, cost, result);
            if (alpha <= 0.0) { status = kNotFinite; break; }
            std::copy(x_try.begin(), x_try.end(), xs.begin());  // the Python side holds views of xs and us
            std::copy(u_try.begin(), u_try.end(), us.begin());
            result.step = step * alpha;
            cost = trial_cost;
            result.defect = trial_defect;
            if (step < d.tolerance) { status = kConverged; break; }
            const double now = elapsed();
            longest = std::max(longest, now - last);
            last = now;
            if (iteration + 1 == max_iterations || now + longest > budget_s) break;
            cost = linearize();
        }
        result.cost = cost;
        result.seconds = elapsed();
        *stats = result;
        return status;
    }

  private:
    // Primal-dual variables of one group of inequality constraints, both sides, all stages.
    struct Constraints {
        explicit Constraints(int n)
            : size(n), linear(n), quadratic(n), gap(n), t(n), lam(n), s(n), mu(n), dt(n), dlam(n), ds(n), dmu(n),
              what(n), gamma(n), rc_t(n), rc_s(n) {}
        int size;
        Buffer linear, quadratic;  // slack penalty
        Buffer gap;                // bound minus value at the linearization point, for x + dx
        Buffer t, lam, s, mu, dt, dlam, ds, dmu, what, gamma, rc_t, rc_s;
    };

    // ---- Linearization ---------------------------------------------------------------

    static void identity(Vec (*S)[NX]) {
        for (int i = 0; i < NX; ++i)
            for (int j = 0; j < NX; ++j) S[i][j] = chain::broadcast(i == j + 1 ? 1.0 : 0.0);
    }

    // Stage indices of one batch; a partly filled last batch repeats the last stage.
    int lane_stage(int batch, int lane) const { return std::min(batch * kWidth + lane, H - 1); }

    double linearize() {
        const double h = d.dt / d.substeps;
        for (int batch = 0; batch * kWidth < H; ++batch) {
            Vec x[NX], u, S[NX][NX];
            gather(batch, xs, us, x, u);
            identity(S);
            for (int s = 0; s < d.substeps; ++s) model.template step_with_sensitivity<chain::ByStateAndForce>(x, S, u, h);
            for (int lane = 0; lane < kWidth && batch * kWidth + lane < H; ++lane) {
                const int k = batch * kWidth + lane;
                double* a = &A[k * MAT];
                double* at = &At[k * MAT];
                for (int i = 0; i < NX; ++i) {
                    c[k * NP + i] = x[i][lane] - xs[(k + 1) * NX + i];
                    a[i] = at[i * NP] = i == 0 ? 1.0 : 0.0;
                    for (int j = 1; j < NX; ++j) a[j * NP + i] = at[i * NP + j] = S[i][j - 1][lane];
                    B[k * NP + i] = S[i][NX - 1][lane];
                }
            }
        }
        return cost_derivatives();
    }

    void gather(int batch, const Buffer& from_x, const Buffer& from_u, Vec* x, Vec& u) const {
        double lanes[NX + 1][kWidth];
        for (int lane = 0; lane < kWidth; ++lane) {
            const int k = lane_stage(batch, lane);
            for (int i = 0; i < NX; ++i) lanes[i][lane] = from_x[k * NX + i];
            lanes[NX][lane] = from_u[k];
        }
        for (int i = 0; i < NX; ++i) x[i] = chain::load(lanes[i]);
        u = chain::load(lanes[NX]);
    }

    // Energy relative to rest at upright.  Fills its gradient when `g` is given.
    double energy_error(const double* x, double* g) const {
        const double v = x[NQ];
        const double* rate = x + NQ + 1;
        double sine[N], cosine[N];
        for (int j = 0; j < N; ++j) {
            sine[j] = std::sin(x[1 + j]);
            cosine[j] = std::cos(x[1 + j]);
        }
        double momentum[NQ];
        momentum[0] = model.total_mass * v;
        double potential = 0.0;
        for (int j = 0; j < N; ++j) {
            momentum[0] += model.b[j] * cosine[j] * rate[j];
            momentum[1 + j] = model.b[j] * cosine[j] * v + model.inertia[j] * rate[j];
            double turning = 0.0;
            for (int k = 0; k < N; ++k) {
                momentum[1 + j] += model.D[j][k] * (cosine[j] * cosine[k] + sine[j] * sine[k]) * rate[k];
                turning += model.D[j][k] * (sine[j] * cosine[k] - cosine[j] * sine[k]) * rate[k];
            }
            potential += model.gb[j] * (cosine[j] - 1.0);
            if (g) g[1 + j] = -rate[j] * turning - model.b[j] * sine[j] * v * rate[j] - model.gb[j] * sine[j];
        }
        double kinetic = momentum[0] * v;
        for (int j = 0; j < N; ++j) kinetic += momentum[1 + j] * rate[j];
        if (g) {
            g[0] = 0.0;
            for (int i = 0; i < NQ; ++i) g[NQ + i] = momentum[i];
        }
        return 0.5 * kinetic + potential;
    }

    void update_terminal() {
        double R[NX][NX];
        for (int i = 0; i < NX; ++i) {
            for (int j = 0; j < NX; ++j) {
                R[i][j] = lqr[i * NX + j];
                for (int m = 0; m < N; ++m) R[i][j] += (scale[m] - 1.0) * lqr[(m + 1) * NX * NX + i * NX + j];
            }
        }
        for (int i = 0; i < NX; ++i) {
            for (int j = 0; j < NX; ++j) {
                double sum = 0.0;
                for (int m = 0; m < NX; ++m) sum += R[m][i] * R[m][j];
                terminal[i][j] = d.terminal_lqr_scale * sum;
            }
        }
    }

    // Cost of one stage without its limits.  Fills gradient and Gauss-Newton Hessian when asked.
    double stage_cost(int k, const double* x, bool derivatives) {
        const bool last = k == H;
        const double* w = last ? d.terminal_weights : d.stage_weights;
        const double time = last ? 1.0 : d.dt;
        double* g = &energy[k * NP];
        const double error = energy_error(x, derivatives ? g : nullptr);
        const double energy_root = std::sqrt(time * w[0]) / d.energy_scale;
        double cost = 0.5 * energy_root * energy_root * error * error;
        cost += 0.5 * time * (w[3] * x[0] * x[0] + w[4] * x[NQ] * x[NQ]);
        for (int j = 0; j < N; ++j)
            cost += 0.5 * time * (w[1] * (1.0 - std::cos(x[1 + j])) + w[2] * x[NQ + 1 + j] * x[NQ + 1 + j]);
        double gain[NX], projected[NX];
        const bool with_lqr = last && d.terminal_lqr_scale > 0.0;
        if (with_lqr) {
            double e[NX];
            for (int i = 0; i < NX; ++i) {
                e[i] = x[i];
                gain[i] = 1.0;
            }
            for (int j = 0; j < N; ++j) {
                e[1 + j] = std::sin(x[1 + j]);
                gain[1 + j] = std::cos(x[1 + j]);
            }
            for (int i = 0; i < NX; ++i) {
                projected[i] = 0.0;
                for (int j = 0; j < NX; ++j) projected[i] += terminal[i][j] * e[j];
                cost += 0.5 * projected[i] * e[i];
            }
        }
        if (!derivatives) return cost;
        double* diagonal = &diag[k * NP];
        double* gradient = &grad[k * NP];
        const double damping_term = time * d.damping_term;
        for (int i = 0; i < NX; ++i) {
            g[i] *= energy_root;
            gradient[i] = energy_root * error * g[i];
        }
        diagonal[0] = time * w[3] + damping_term;
        gradient[0] += time * w[3] * x[0];
        diagonal[NQ] = time * w[4] + damping_term;
        gradient[NQ] += time * w[4] * x[NQ];
        for (int j = 0; j < N; ++j) {
            diagonal[1 + j] = 0.25 * time * w[1] * (1.0 + std::cos(x[1 + j])) + damping_term;
            gradient[1 + j] += 0.5 * time * w[1] * std::sin(x[1 + j]);
            diagonal[NQ + 1 + j] = time * w[2] + damping_term;
            gradient[NQ + 1 + j] += time * w[2] * x[NQ + 1 + j];
        }
        if (last) {
            for (int i = 0; i < NX; ++i) {
                for (int j = 0; j < NX; ++j)
                    terminal_hessian[j * NP + i] = with_lqr ? gain[i] * terminal[i][j] * gain[j] : 0.0;
                if (with_lqr) gradient[i] += gain[i] * projected[i];
            }
        }
        return cost;
    }

    double penalty(const double* x, int k) const {
        const double* linear = &soft.linear[2 * NB * (k - 1)];
        const double* quadratic = &soft.quadratic[2 * NB * (k - 1)];
        double total = 0.0;
        for (int i = 0; i < NB; ++i) {
            const double excess = std::max(0.0, std::fabs(x[index[i]]) - bounds[i]);
            total += (linear[i] + 0.5 * quadratic[i] * excess) * excess;
        }
        return total;
    }

    double cost_derivatives() {
        double total = 0.0;
        for (int k = 0; k <= H; ++k) {
            total += stage_cost(k, &xs[k * NX], true);
            if (k > 0) total += penalty(&xs[k * NX], k);
        }
        for (int k = 0; k < H; ++k) {
            Huu[k] = d.dt * (d.input_weight + d.damping_term);
            hu[k] = d.dt * d.input_weight * us[k];
            total += 0.5 * d.dt * d.input_weight * us[k] * us[k];
        }
        return total;
    }

    // ---- Quadratic program -----------------------------------------------------------

    // Backward Riccati recursion for the current diagonal terms `qd`, `rd`.
    bool factorize() {
        double W[MAT] __attribute__((aligned(64)));
        double* last = &P[H * MAT];
        for (int j = 0; j < NX; ++j) {
            for (int i = 0; i < NP; ++i)
                last[j * NP + i] = terminal_hessian[j * NP + i] + energy[H * NP + i] * energy[H * NP + j];
            last[j * NP + j] += qd[H * NP + j];
        }
        for (int k = H - 1; k >= 0; --k) {
            const double* next = &P[(k + 1) * MAT];
            multiply_vector<NX, NP>(next, &B[k * NP], &PB[k * NP]);
            multiply_vector<NX, NP>(next, &c[k * NP], &Pc[k * NP]);
            double huu = rd[k];
            for (int i = 0; i < NX; ++i) huu += PB[k * NP + i] * B[k * NP + i];
            if (!(huu > 0.0) || !std::isfinite(huu)) return false;
            inv_huu[k] = 1.0 / huu;
            double* gain = &K[k * NP];
            multiply_vector<NX, NP>(&At[k * MAT], &PB[k * NP], gain);
            for (int i = 0; i < NX; ++i) gain[i] *= -inv_huu[k];
            if (k == 0) break;
            // The cart position enters the dynamics only through itself, so the first
            // column of A is a unit vector and is skipped in both products.
            multiply<NX, NX, NP>(next, &A[k * MAT], W, 1);
            const double* a = &A[k * MAT];
            for (int j = 1; j < NX; ++j)
                for (int i = 0; i < NP; ++i) W[j * NP + i] += next[i] * a[j * NP];
            double* now = &P[k * MAT];
            multiply<NX, NX, NP>(&At[k * MAT], W, now, 1);
            const double* at = &At[k * MAT];
            const double* e = &energy[k * NP];
            for (int j = 1; j < NX; ++j) {
                const double from_gain = -huu * gain[j];
                for (int i = 0; i < NP; ++i)
                    now[j * NP + i] += at[i] * W[j * NP] + e[i] * e[j] + from_gain * gain[i];
                now[j * NP] = W[j * NP] + from_gain * gain[0];
                now[j * NP + j] += qd[k * NP + j];
            }
            now[0] = next[0] - huu * gain[0] * gain[0] + qd[k * NP];
            for (int j = 1; j < NX; ++j) now[j] = now[j * NP];
            for (int i = NX; i < NP; ++i) now[i] = 0.0;
            // Keep rounding errors from growing into an asymmetric matrix.
            for (int j = 1; j < NX; ++j)
                for (int i = 1; i < j; ++i) now[i * NP + j] = now[j * NP + i] = 0.5 * (now[i * NP + j] + now[j * NP + i]);
        }
        return true;
    }

    // Solve for the step with gradients `qg`, `rg`, reusing the factorization.
    void substitute() {
        for (int i = 0; i < NX; ++i) p[H * NP + i] = qg[H * NP + i];
        for (int k = H - 1; k >= 0; --k) {
            double y[NP] __attribute__((aligned(64)));
            for (int i = 0; i < NP; ++i) y[i] = Pc[k * NP + i] + p[(k + 1) * NP + i];
            double h = rg[k];
            for (int i = 0; i < NX; ++i) h += B[k * NP + i] * y[i];
            kff[k] = -h * inv_huu[k];
            if (k == 0) break;
            double* now = &p[k * NP];
            multiply_vector<NX, NP>(&At[k * MAT], y, now);
            for (int i = 0; i < NP; ++i) now[i] += qg[k * NP + i] + K[k * NP + i] * h;
        }
        for (int k = 0; k < H; ++k) {
            const double* from = &dx[k * NP];
            double input = kff[k];
            for (int i = 0; i < NX; ++i) input += K[k * NP + i] * from[i];
            du[k] = input;
            double* to = &dx[(k + 1) * NP];
            multiply_vector<NX, NP>(&A[k * MAT], from, to);
            for (int i = 0; i < NP; ++i) to[i] += B[k * NP + i] * input + c[k * NP + i];
        }
    }

    bool step_respects_limits() const {
        for (int k = 0; k < H; ++k) {
            if (!(std::fabs(us[k] + du[k]) <= d.force_limit)) return false;
            for (int i = 0; i < NB; ++i)
                if (!(std::fabs(xs[(k + 1) * NX + index[i]] + dx[(k + 1) * NP + index[i]]) <= bounds[i])) return false;
        }
        return true;
    }

    // Distance to each limit after the step, for both constraint groups.
    void distances(Buffer& soft_e, Buffer& hard_e) const {
        for (int k = 0; k < H; ++k) {
            for (int i = 0; i < NB; ++i) {
                const double value = xs[(k + 1) * NX + index[i]] + dx[(k + 1) * NP + index[i]];
                soft_e[2 * NB * k + i] = value + bounds[i];
                soft_e[2 * NB * k + NB + i] = bounds[i] - value;
            }
            hard_e[2 * k] = us[k] + du[k] + d.force_limit;
            hard_e[2 * k + 1] = d.force_limit - us[k] - du[k];
        }
    }

    // Eliminate the inequality variables into diagonal terms and gradients of the LQ problem.
    void condense() {
        for (int i = 0; i < soft.size; ++i) {
            const double w = soft.lam[i] / soft.t[i], v = soft.mu[i] / soft.s[i];
            const double inverse = 1.0 / (soft.quadratic[i] + v + w);
            const double rt = soft.rc_t[i] / soft.t[i], rs = soft.rc_s[i] / soft.s[i];
            const double beta = soft.lam[i] + soft.mu[i] - soft.linear[i] - soft.quadratic[i] * soft.s[i] - rt - rs;
            soft.what[i] = w * (1.0 - w * inverse);
            soft.gamma[i] = soft.lam[i] - rt - w * beta * inverse + soft.what[i] * (soft.t[i] - soft.s[i]);
        }
        for (int i = 0; i < hard.size; ++i) {
            hard.what[i] = hard.lam[i] / hard.t[i];
            hard.gamma[i] = 2.0 * hard.lam[i] - hard.rc_t[i] / hard.t[i];
        }
        qd = diag;
        qg = grad;
        for (int k = 0; k < H; ++k) {
            const double* w = &soft.what[2 * NB * k];
            const double* g = &soft.gamma[2 * NB * k];
            for (int i = 0; i < NB; ++i) {
                const double value = xs[(k + 1) * NX + index[i]];
                qd[(k + 1) * NP + index[i]] += w[i] + w[NB + i];
                qg[(k + 1) * NP + index[i]] += -g[i] + w[i] * (value + bounds[i]) + g[NB + i] - w[NB + i] * (bounds[i] - value);
            }
            const double* wu = &hard.what[2 * k];
            const double* gu = &hard.gamma[2 * k];
            rd[k] = Huu[k] + wu[0] + wu[1];
            rg[k] = hu[k] - gu[0] + wu[0] * (us[k] + d.force_limit) + gu[1] - wu[1] * (d.force_limit - us[k]);
        }
    }

    // Recover the inequality steps from the distances reached by the last LQ solution.
    void expand() {
        distances(soft.gap, hard.gap);
        for (int i = 0; i < soft.size; ++i) {
            const double w = soft.lam[i] / soft.t[i], v = soft.mu[i] / soft.s[i];
            const double rt = soft.rc_t[i] / soft.t[i], rs = soft.rc_s[i] / soft.s[i];
            const double beta = soft.lam[i] + soft.mu[i] - soft.linear[i] - soft.quadratic[i] * soft.s[i] - rt - rs;
            const double miss = soft.gap[i] - soft.t[i] + soft.s[i];
            soft.ds[i] = (beta - w * miss) / (soft.quadratic[i] + v + w);
            soft.dt[i] = miss + soft.ds[i];
            soft.dlam[i] = -rt - w * soft.dt[i];
            soft.dmu[i] = -rs - v * soft.ds[i];
        }
        for (int i = 0; i < hard.size; ++i) {
            hard.dt[i] = hard.gap[i] - hard.t[i];
            hard.dlam[i] = -(hard.rc_t[i] + hard.lam[i] * hard.dt[i]) / hard.t[i];
        }
    }

    static double longest_step(const Buffer& value, const Buffer& step) {
        double ratio = 0.0;  // largest -step / value
        const int n = static_cast<int>(value.size());
        for (int i = 0; i < n; ++i) {
            const double r = -step[i] / value[i];
            ratio = r > ratio ? r : ratio;
        }
        return ratio;
    }

    static double dot_after(const Buffer& a, const Buffer& da, const Buffer& b, const Buffer& db, double alpha) {
        double sum = 0.0;
        const int n = static_cast<int>(a.size());
        for (int i = 0; i < n; ++i) sum += (a[i] + alpha * da[i]) * (b[i] + alpha * db[i]);
        return sum;
    }

    double complementarity(double alpha) const {
        const double sum = dot_after(soft.t, soft.dt, soft.lam, soft.dlam, alpha)
            + dot_after(soft.s, soft.ds, soft.mu, soft.dmu, alpha) + dot_after(hard.t, hard.dt, hard.lam, hard.dlam, alpha);
        return sum / (2 * soft.size + hard.size);
    }

    double max_step() const {
        const double ratio = std::max({longest_step(soft.t, soft.dt), longest_step(soft.lam, soft.dlam),
                                       longest_step(soft.s, soft.ds), longest_step(soft.mu, soft.dmu),
                                       longest_step(hard.t, hard.dt), longest_step(hard.lam, hard.dlam)});
        return ratio > 1.0 ? 1.0 / ratio : 1.0;
    }

    static void advance(Buffer& value, const Buffer& step, double alpha) {
        const int n = static_cast<int>(value.size());
        for (int i = 0; i < n; ++i) value[i] += alpha * step[i];
    }

    bool solve_qp(Stats& stats) {
        qd = diag;
        qg = grad;
        rd = Huu;
        rg = hu;
        if (!factorize()) return false;
        substitute();
        ++stats.riccati_sweeps;
        if (step_respects_limits()) return true;

        // Mehrotra predictor-corrector interior-point method, started at that solution.
        distances(soft.gap, hard.gap);
        const double floor = 1.0e-2;
        for (int i = 0; i < soft.size; ++i) {
            const double g = soft.gap[i];
            soft.s[i] = std::max(floor, floor - g);
            soft.t[i] = g + soft.s[i];
            soft.lam[i] = std::min(0.5 * soft.linear[i], floor / soft.t[i]);
            if (g < 0.0) soft.lam[i] = 0.5 * soft.linear[i];
            soft.mu[i] = soft.linear[i] - soft.lam[i];
        }
        for (int i = 0; i < hard.size; ++i) {
            hard.t[i] = std::max(1.0, hard.gap[i]);
            hard.lam[i] = floor / hard.t[i];
        }
        std::fill(soft.dt.begin(), soft.dt.end(), 0.0);
        soft.dlam = soft.ds = soft.dmu = soft.dt;
        std::fill(hard.dt.begin(), hard.dt.end(), 0.0);
        hard.dlam = hard.dt;
        double residual = 1.0;  // share of the initial linear residuals that is left
        for (int iteration = 0; iteration < d.max_qp_iterations; ++iteration) {
            ++stats.qp_iterations;
            const double mu = complementarity(0.0);
            if (!std::isfinite(mu)) return false;
            for (int i = 0; i < soft.size; ++i) {
                soft.rc_t[i] = soft.lam[i] * soft.t[i];
                soft.rc_s[i] = soft.mu[i] * soft.s[i];
            }
            for (int i = 0; i < hard.size; ++i) hard.rc_t[i] = hard.lam[i] * hard.t[i];
            condense();
            if (!factorize()) return false;
            substitute();
            ++stats.riccati_sweeps;
            expand();
            const double affine = max_step();
            const double ratio = complementarity(affine) / mu;
            const double target = std::max(ratio * ratio * ratio * mu, 0.1 * qp_tolerance);
            for (int i = 0; i < soft.size; ++i) {
                soft.rc_t[i] += soft.dt[i] * soft.dlam[i] - target;
                soft.rc_s[i] += soft.ds[i] * soft.dmu[i] - target;
            }
            for (int i = 0; i < hard.size; ++i) hard.rc_t[i] += hard.dt[i] * hard.dlam[i] - target;
            condense();
            substitute();
            expand();
            double alpha = max_step();
            alpha = alpha < 1.0 ? 0.995 * alpha : 1.0;
            advance(soft.t, soft.dt, alpha);
            advance(soft.lam, soft.dlam, alpha);
            advance(soft.s, soft.ds, alpha);
            advance(soft.mu, soft.dmu, alpha);
            advance(hard.t, hard.dt, alpha);
            advance(hard.lam, hard.dlam, alpha);
            residual *= 1.0 - alpha;
            // The LQ solution satisfies the dynamics exactly.  Once nearly full steps are
            // taken it is also the current iterate, so it can be returned directly.
            if (complementarity_now() < qp_tolerance && residual < 1.0e-6 && alpha > 0.9) break;
        }
        for (int k = 0; k < H; ++k)
            if (!std::isfinite(du[k])) return false;
        return residual < 1.0e-2;
    }

    double complementarity_now() const {
        double sum = 0.0;
        for (int i = 0; i < soft.size; ++i) sum += soft.t[i] * soft.lam[i] + soft.s[i] * soft.mu[i];
        for (int i = 0; i < hard.size; ++i) sum += hard.t[i] * hard.lam[i];
        return sum / (2 * soft.size + hard.size);
    }

    // ---- Globalization ---------------------------------------------------------------

    double step_size() const {
        double largest = 0.0;
        for (int k = 0; k <= H; ++k)
            for (int i = 0; i < NX; ++i) largest = std::max(largest, std::fabs(dx[k * NP + i]));
        for (int k = 0; k < H; ++k) largest = std::max(largest, std::fabs(du[k]) / d.force_limit);
        return largest;
    }

    // Cost at the trial point plus weighted dynamics violations.
    double merit() {
        const double h = d.dt / d.substeps;
        double violation = 0.0;
        trial_cost = trial_defect = 0.0;
        for (int batch = 0; batch * kWidth < H; ++batch) {
            Vec x[NX], u;
            gather(batch, x_try, u_try, x, u);
            for (int s = 0; s < d.substeps; ++s) model.step(x, u, h);
            for (int lane = 0; lane < kWidth && batch * kWidth + lane < H; ++lane) {
                const int k = batch * kWidth + lane;
                for (int i = 0; i < NX; ++i) {
                    const double gap = std::fabs(x[i][lane] - x_try[(k + 1) * NX + i]);
                    violation += weights[k * NP + i] * gap;
                    trial_defect = std::max(trial_defect, gap);
                }
            }
        }
        for (int k = 0; k <= H; ++k) {
            trial_cost += stage_cost(k, &x_try[k * NX], false);
            if (k > 0) trial_cost += penalty(&x_try[k * NX], k);
            if (k < H) trial_cost += 0.5 * d.dt * d.input_weight * u_try[k] * u_try[k];
        }
        return trial_cost + violation;
    }

    double line_search(const double* x0, double cost, Stats& stats) {
        // The start of the trajectory is measured, so it moves there at once.  The error
        // this makes in the first interval belongs to the merit of the current point.
        double violation = 0.0, slope = 0.0;
        for (int k = 0; k < H; ++k) {
            double costate[NP] __attribute__((aligned(64)));
            multiply_vector<NX, NP>(&P[(k + 1) * MAT], &dx[(k + 1) * NP], costate);
            for (int i = 0; i < NX; ++i) {
                const double multiplier = std::fabs(costate[i] + p[(k + 1) * NP + i]);
                double& w = weights[k * NP + i];
                w = std::max(multiplier, 0.5 * (w + multiplier));
                violation += w * std::fabs(c[k * NP + i]);
            }
            slope += hu[k] * du[k];
        }
        for (int k = 0; k <= H; ++k) {
            double moved[NX];
            for (int i = 0; i < NX; ++i) {
                slope += grad[k * NP + i] * dx[k * NP + i];
                moved[i] = xs[k * NX + i] + dx[k * NP + i];
            }
            if (k > 0) slope += penalty(moved, k) - penalty(&xs[k * NX], k);
        }
        slope = std::min(slope - violation, 0.0);
        const double start = cost + violation;
        double alpha = 1.0, tried = 0.0;
        for (;;) {
            for (int k = 0; k <= H; ++k)
                for (int i = 0; i < NX; ++i) x_try[k * NX + i] = xs[k * NX + i] + alpha * dx[k * NP + i];
            for (int i = 0; i < NX; ++i) x_try[i] = x0[i];
            for (int k = 0; k < H; ++k)
                u_try[k] = std::min(d.force_limit, std::max(-d.force_limit, us[k] + alpha * du[k]));
            const double value = merit();
            ++stats.line_search_trials;
            const bool finite = std::isfinite(value);
            if (finite) tried = alpha;
            if (finite && value <= start + 1.0e-4 * alpha * slope + 1.0e-8 * std::fabs(start)) return alpha;
            if (0.7 * alpha <= 0.05) return tried == alpha ? alpha : 0.0;
            alpha *= 0.7;
        }
    }

    const ProblemData d;
    const int H;
    Model model;
    double scale[N], damping_scale[N];
    double bounds[NB];
    int index[NB];
    std::vector<double> lqr;
    double terminal[NX][NX];
    double terminal_hessian[MAT] __attribute__((aligned(64))) = {};
    static constexpr double qp_tolerance = 1.0e-7;
    double trial_cost = 0.0, trial_defect = 0.0;
    Buffer xs, us, x_try, u_try;
    Buffer A, At, B, c, energy, diag, grad, Huu, hu;
    Buffer P, p, Pc, K, inv_huu, kff, PB, dx, du, qd, qg, rd, rg, weights;
    Constraints soft, hard;
};

SolverBase* create(int n_links, const ProblemData& data) {
    switch (n_links) {
        case 1: return new Solver<1>(data);
        case 2: return new Solver<2>(data);
        case 3: return new Solver<3>(data);
        case 4: return new Solver<4>(data);
        case 5: return new Solver<5>(data);
        case 6: return new Solver<6>(data);
        case 7: return new Solver<7>(data);
        case 8: return new Solver<8>(data);
        default: return nullptr;
    }
}

}  // namespace

extern "C" {

int chain_problem_size() { return sizeof(ProblemData); }
int chain_simd_width() { return kWidth; }
void* chain_create(int n_links, const ProblemData* data) { return create(n_links, *data); }
void chain_destroy(void* solver) { delete static_cast<SolverBase*>(solver); }
void chain_set_mass_scale(void* solver, const double* scale) { static_cast<SolverBase*>(solver)->set_mass_scale(scale); }
void chain_set_joint_friction(void* solver, const double* damping_scale, const double* dry, double speed) {
    static_cast<SolverBase*>(solver)->set_joint_friction(damping_scale, dry, speed);
}
void chain_set_lqr(void* solver, const double* factors) { static_cast<SolverBase*>(solver)->set_lqr(factors); }
double* chain_states(void* solver) { return static_cast<SolverBase*>(solver)->states(); }
double* chain_inputs(void* solver) { return static_cast<SolverBase*>(solver)->inputs(); }
const double* chain_feedback(void* solver) { return static_cast<SolverBase*>(solver)->feedback(); }
int chain_solve(void* solver, const double* x0, int max_iterations, double budget_s, Stats* stats) {
    return static_cast<SolverBase*>(solver)->solve(x0, max_iterations, budget_s, stats);
}
void chain_rollout(void* solver, const double* x0, const double* u, int intervals, double interval, int substeps,
                   double* out) {
    static_cast<SolverBase*>(solver)->rollout(x0, u, intervals, interval, substeps, out);
}
void chain_sensitivity(void* solver, const double* x0, double u, double interval, int substeps, double* out) {
    static_cast<SolverBase*>(solver)->one_step_sensitivity(x0, u, interval, substeps, out);
}
void chain_mass_sensitivity(void* solver, const double* x0, double u, double interval, int substeps, double* out) {
    static_cast<SolverBase*>(solver)->mass_sensitivity(x0, u, interval, substeps, out);
}

}  // extern "C"
