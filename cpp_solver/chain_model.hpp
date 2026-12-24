// Equations of motion of a cart with an N-link chain, for a batch of independent states.
//
// With absolute link angles the mass matrix is M_jk = D_jk cos(th_j - th_k), where D depends
// only on the masses and lengths.  Nothing else in the dynamics needs more than sines and
// cosines of the angles, so one evaluation is a few hundred operations, and
// `kWidth` horizon stages are evaluated at once in the lanes of one register.
#pragma once

#include <type_traits>

#include "chain_solver.h"
#include "simd.hpp"

namespace chain {

// What a sensitivity is taken by: the start state (without the cart position) and the
// force, or one mass scale per link.
struct ByStateAndForce {};
struct ByMassScale {};

template <int N>
struct ChainModel {
    static constexpr int NQ = N + 1;
    static constexpr int NX = 2 * NQ;
    // Sensitivity columns: every state except the cart position, which nothing depends on, then the force.
    static constexpr int NS = NX;

    double total_mass, cart_damping, regularization;
    double b[N];     // cart-link coupling: M_0j = b_j cos(th_j)
    double gb[N];    // gravity torque: gb_j sin(th_j)
    double D[N][N];  // link-link coupling, without the inertia on the diagonal
    double inertia[N];
    double damping[N];
    // Dry friction of each joint follows dry[j] * y / (1 + y^4)^(1/4), y = joint speed / friction_speed.
    double dry[N] = {};
    double friction_speed = 1.0;
    bool has_dry = false;
    // One link's share of the terms above, per unit of its mass scale.
    double link_mass[N], link_inertia[N], arm[N][N], gravity;

    void set(const ModelData& data, const double* scale, const double* damping_scale) {
        total_mass = data.cart_mass;
        cart_damping = data.cart_damping;
        regularization = data.regularization;
        gravity = data.gravity;
        for (int j = 0; j < N; ++j) {
            b[j] = 0.0;
            for (int k = 0; k < N; ++k) D[j][k] = 0.0;
        }
        for (int i = 0; i < N; ++i) {
            const double mass = data.masses[i] * scale[i];
            total_mass += mass;
            inertia[i] = data.inertias[i] * scale[i];
            damping[i] = data.damping[i] * damping_scale[i];
            link_mass[i] = data.masses[i];
            link_inertia[i] = data.inertias[i];
            for (int j = 0; j < N; ++j) arm[i][j] = j < i ? data.lengths[j] : j == i ? data.com[i] : 0.0;
            for (int j = 0; j <= i; ++j) {
                b[j] += mass * arm[i][j];
                for (int k = 0; k <= i; ++k) D[j][k] += mass * arm[i][j] * arm[i][k];
            }
        }
        for (int j = 0; j < N; ++j) gb[j] = data.gravity * b[j];
    }

    void set_dry_friction(const double* values, double speed) {
        friction_speed = speed;
        has_dry = false;
        for (int j = 0; j < N; ++j) {
            dry[j] = values[j];
            has_dry = has_dry || values[j] != 0.0;
        }
    }

    struct Point {
        Vec s[N], c[N];
        Vec sd[N][N], cd[N][N];     // D_jk sin(th_j - th_k), D_jk cos(th_j - th_k)
        Vec L[NQ][NQ], inv_d[NQ];  // LDL' factor of the mass matrix
        Vec acc[NQ];
    };

    // State layout: q = (cart, angles), v = (cart velocity, link rates).
    inline void solve_mass(const Point& p, Vec* r) const {
        for (int i = 1; i < NQ; ++i)
            for (int k = 0; k < i; ++k) r[i] -= p.L[i][k] * r[k];
        for (int i = 0; i < NQ; ++i) r[i] *= p.inv_d[i];
        for (int i = NQ - 2; i >= 0; --i)
            for (int k = i + 1; k < NQ; ++k) r[i] -= p.L[k][i] * r[k];
    }

    inline void accelerate(const Vec* q, const Vec* v, Vec force, Point& p) const {
        const Vec* rate = v + 1;
        for (int j = 0; j < N; ++j) sincos(q[1 + j], p.s[j], p.c[j]);
        Vec M[NQ][NQ];
        Vec r[NQ];
        M[0][0] = broadcast(total_mass + regularization);
        r[0] = force - cart_damping * v[0];
        for (int j = 0; j < N; ++j) {
            M[1 + j][0] = b[j] * p.c[j];
            M[1 + j][1 + j] = broadcast(D[j][j] + inertia[j] + regularization);
            r[0] += b[j] * p.s[j] * rate[j] * rate[j];
            r[1 + j] = gb[j] * p.s[j] - damping[j] * rate[j];
        }
        for (int j = 0; j < N; ++j) {
            for (int k = 0; k < j; ++k) {
                p.sd[j][k] = D[j][k] * (p.s[j] * p.c[k] - p.c[j] * p.s[k]);
                p.cd[j][k] = D[j][k] * (p.c[j] * p.c[k] + p.s[j] * p.s[k]);
                M[1 + j][1 + k] = p.cd[j][k];
                r[1 + j] -= p.sd[j][k] * rate[k] * rate[k];
                r[1 + k] += p.sd[j][k] * rate[j] * rate[j];
            }
        }
        if (has_dry) {
            for (int j = 0; j < N; ++j) {
                const Vec y = (j > 0 ? rate[j] - rate[j - 1] : rate[0]) / friction_speed;
                const Vec torque = dry[j] * y / square_root(square_root(1.0 + y * y * y * y));
                r[1 + j] -= torque;
                if (j > 0) r[j] += torque;
            }
        }
        for (int j = 0; j < NQ; ++j) {
            Vec scaled[NQ];
            Vec diagonal = M[j][j];
            for (int k = 0; k < j; ++k) {
                scaled[k] = M[j][k];
                for (int m = 0; m < k; ++m) scaled[k] -= p.L[k][m] * scaled[m];
                p.L[j][k] = scaled[k] * p.inv_d[k];
                diagonal -= p.L[j][k] * scaled[k];
            }
            p.inv_d[j] = 1.0 / diagonal;
        }
        solve_mass(p, r);
        for (int i = 0; i < NQ; ++i) p.acc[i] = r[i];
    }

    // out[:, i] = right-hand side minus M a that link i adds, per unit of its mass scale.
    inline void link_forces(const Vec* v, const Point& p, Vec (*out)[N]) const {
        const Vec* rate = v + 1;
        const Vec* a = p.acc + 1;
        for (int i = 0; i < N; ++i) {
            // Acceleration of the link's centre of mass, which the link pushes back against.
            Vec across = p.acc[0], up = broadcast(0.0);
            for (int j = 0; j <= i; ++j) {
                across += arm[i][j] * (p.c[j] * a[j] - p.s[j] * rate[j] * rate[j]);
                up -= arm[i][j] * (p.s[j] * a[j] + p.c[j] * rate[j] * rate[j]);
            }
            out[0][i] = -link_mass[i] * across;
            for (int j = 0; j < N; ++j)
                out[1 + j][i] = link_mass[i] * arm[i][j] * (p.s[j] * (up + gravity) - p.c[j] * across);
            out[1 + i][i] -= link_inertia[i] * a[i];
        }
    }

    // out = d(acceleration) for state directions (dq, dv) plus the direct effect of `By`.
    // Differentiates M(q) a = r itself, so the factorization in `p` is reused.
    template <typename By>
    inline void accelerate_sensitivity(const Vec* v, const Point& p, const Vec (*dq)[NS], const Vec (*dv)[NS],
                                       Vec (*out)[NS]) const {
        const Vec* rate = v + 1;
        const Vec* a = p.acc + 1;
        Vec angle_part[NQ][N], rate_part[NQ][N];
        for (int j = 0; j < N; ++j) {
            const Vec square = rate[j] * rate[j];
            angle_part[0][j] = b[j] * (p.c[j] * square + p.s[j] * a[j]);
            rate_part[0][j] = 2.0 * b[j] * p.s[j] * rate[j];
            angle_part[1 + j][j] = gb[j] * p.c[j] + b[j] * p.s[j] * p.acc[0];
            rate_part[1 + j][j] = broadcast(-damping[j]);
        }
        for (int j = 0; j < N; ++j) {
            for (int k = 0; k < j; ++k) {
                const Vec sine = p.sd[j][k], cosine = p.cd[j][k];
                const Vec by_k = cosine * rate[k] * rate[k] - sine * a[k];  // row j, angle k
                const Vec by_j = cosine * rate[j] * rate[j] + sine * a[j];  // row k, angle j
                angle_part[1 + j][k] = by_k;
                angle_part[1 + j][j] -= by_k;
                angle_part[1 + k][j] = by_j;
                angle_part[1 + k][k] -= by_j;
                rate_part[1 + j][k] = -2.0 * sine * rate[k];
                rate_part[1 + k][j] = 2.0 * sine * rate[j];
            }
        }
        if (has_dry) {
            for (int j = 0; j < N; ++j) {
                const Vec y = (j > 0 ? rate[j] - rate[j - 1] : rate[0]) / friction_speed;
                const Vec inverse = 1.0 / (1.0 + y * y * y * y);
                const Vec slope = dry[j] / friction_speed * inverse * square_root(square_root(inverse));
                rate_part[1 + j][j] -= slope;
                if (j > 0) {
                    rate_part[1 + j][j - 1] += slope;
                    rate_part[j][j] += slope;
                    rate_part[j][j - 1] -= slope;
                }
            }
        }
        constexpr bool by_mass = std::is_same<By, ByMassScale>::value;
        Vec link[NQ][N];
        if (by_mass) link_forces(v, p, link);
        for (int col = 0; col < (by_mass ? N : NS); ++col) {
            Vec r[NQ];
            for (int i = 0; i < NQ; ++i) {
                Vec sum = angle_part[i][0] * dq[1][col] + rate_part[i][0] * dv[1][col];
                for (int j = 1; j < N; ++j) sum += angle_part[i][j] * dq[1 + j][col] + rate_part[i][j] * dv[1 + j][col];
                r[i] = sum;
            }
            r[0] -= cart_damping * dv[0][col];
            if (by_mass) {
                for (int i = 0; i < NQ; ++i) r[i] += link[i][col];
            } else if (col == NS - 1) {
                r[0] += 1.0;
            }
            solve_mass(p, r);
            for (int i = 0; i < NQ; ++i) out[i][col] = r[i];
        }
    }

    // One classical Runge-Kutta step of x = (q, v).
    inline void step(Vec* x, Vec force, double h) const {
        static const double node[4] = {0.0, 0.5, 0.5, 1.0};
        static const double weight[4] = {1.0 / 6.0, 1.0 / 3.0, 1.0 / 3.0, 1.0 / 6.0};
        Vec kq[NQ] = {}, kv[NQ] = {}, end[NX];
        for (int i = 0; i < NX; ++i) end[i] = x[i];
        for (int stage = 0; stage < 4; ++stage) {
            Vec q[NQ], v[NQ];
            Point p;
            for (int i = 0; i < NQ; ++i) {
                q[i] = x[i] + node[stage] * h * kq[i];
                v[i] = x[NQ + i] + node[stage] * h * kv[i];
            }
            accelerate(q, v, force, p);
            for (int i = 0; i < NQ; ++i) {
                kq[i] = v[i];
                kv[i] = p.acc[i];
                end[i] += weight[stage] * h * kq[i];
                end[NQ + i] += weight[stage] * h * kv[i];
            }
        }
        for (int i = 0; i < NX; ++i) x[i] = end[i];
    }

    // The same step, also propagating S = d(state)/d(initial angles, velocities, force), or
    // d(state)/d(mass scales) in the first N columns.
    template <typename By>
    inline void step_with_sensitivity(Vec* x, Vec (*S)[NS], Vec force, double h) const {
        static const double node[4] = {0.0, 0.5, 0.5, 1.0};
        static const double weight[4] = {1.0 / 6.0, 1.0 / 3.0, 1.0 / 3.0, 1.0 / 6.0};
        Vec kq[NQ] = {}, kv[NQ] = {}, end[NX];
        Vec Kq[NQ][NS] = {}, Kv[NQ][NS] = {}, End[NX][NS];
        for (int i = 0; i < NX; ++i) {
            end[i] = x[i];
            for (int j = 0; j < NS; ++j) End[i][j] = S[i][j];
        }
        for (int stage = 0; stage < 4; ++stage) {
            Vec q[NQ], v[NQ], dq[NQ][NS], dv[NQ][NS];
            Point p;
            const double offset = node[stage] * h, w = weight[stage] * h;
            for (int i = 0; i < NQ; ++i) {
                q[i] = x[i] + offset * kq[i];
                v[i] = x[NQ + i] + offset * kv[i];
                for (int j = 0; j < NS; ++j) {
                    dq[i][j] = S[i][j] + offset * Kq[i][j];
                    dv[i][j] = S[NQ + i][j] + offset * Kv[i][j];
                }
            }
            accelerate(q, v, force, p);
            accelerate_sensitivity<By>(v, p, dq, dv, Kv);
            for (int i = 0; i < NQ; ++i) {
                kq[i] = v[i];
                kv[i] = p.acc[i];
                end[i] += w * kq[i];
                end[NQ + i] += w * kv[i];
                for (int j = 0; j < NS; ++j) {
                    Kq[i][j] = dv[i][j];
                    End[i][j] += w * Kq[i][j];
                    End[NQ + i][j] += w * Kv[i][j];
                }
            }
        }
        for (int i = 0; i < NX; ++i) {
            x[i] = end[i];
            for (int j = 0; j < NS; ++j) S[i][j] = End[i][j];
        }
    }
};

}  // namespace chain
