"""Estimate how much sensor noise each link count can take while balancing.

For the chain linearized at upright this combines a steady-state Kalman filter on
1 kHz position readings with LQR feedback, and scales the noise until 3.5 standard
deviations of the motion fill the balance band.  It keeps the best of a few LQR
weightings.  This is what a nearly ideal linear controller could do, so a benchmark
result close to it leaves little to gain without better sensors or a faster loop.

Usage: python scripts/sensor_noise_limit.py
"""
from __future__ import annotations

import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import casadi as ca  # noqa: E402
import numpy as np  # noqa: E402
from scipy.linalg import expm, solve_discrete_are, solve_discrete_lyapunov  # noqa: E402

from pendulum.constants import (  # noqa: E402
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
    PHYSICS_DT_S,
)
from pendulum.model import build_symbolic_model, get_default_parameters  # noqa: E402

BAND_STANDARD_DEVIATIONS = 3.5
# (control interval, delay from the last reading to the force), in seconds.
TIMINGS = ((0.02, 0.02), (0.02, 0.001), (0.001, 0.001))


def _discretize(slope: np.ndarray, interval_s: float) -> tuple[np.ndarray, np.ndarray]:
    nx = slope.shape[0]
    augmented = np.zeros((nx + 1, nx + 1))
    augmented[:nx] = slope * interval_s
    discrete = expm(augmented)[:nx]
    return discrete[:, :nx], discrete[:, nx:]


def noise_limit(n_links: int, interval_s: float, delay_s: float) -> float:
    """Return the largest reading noise (rad and m) that keeps the chain in the balance band."""
    symbolic = build_symbolic_model(get_default_parameters(n_links))
    x, u, p = symbolic["x"], symbolic["u"], symbolic["p"]
    jacobian = ca.Function("slope", [x, u, p], [ca.jacobian(symbolic["f_expl"], ca.vertcat(x, u))])
    slope = np.asarray(jacobian(np.zeros(x.numel()), 0.0, np.ones(n_links)))
    nx, n_readings = x.numel(), 1 + n_links

    # Error of the estimate for readings with a standard deviation of 1.
    a, b = _discretize(slope, PHYSICS_DT_S)
    observe = np.eye(nx)[:n_readings]
    before = solve_discrete_are(a.T, observe.T, 1.0e-6 * b @ b.T + 1.0e-9 * np.eye(nx), np.eye(n_readings))
    gain = before @ observe.T @ np.linalg.inv(observe @ before @ observe.T + np.eye(n_readings))
    error = (np.eye(nx) - gain @ observe) @ before
    to_force, _ = _discretize(slope, delay_s)
    error = to_force @ error @ to_force.T

    a, b = _discretize(slope, interval_s)
    innovation = a @ error @ a.T - error
    worst = []
    for rate_weight, cart_weight, force_cost in product((1.0, 10.0), (0.01, 1.0), (1.0e-6, 2.5e-3)):
        weights = np.concatenate((
            [cart_weight / 0.1**2], np.full(n_links, 1.0 / 0.05**2), [1.0 / 0.5**2], np.full(n_links, rate_weight / 0.25**2),
        ))
        cost_to_go = solve_discrete_are(a, b, np.diag(weights), np.array([[force_cost]]))
        feedback = np.linalg.solve(b.T @ cost_to_go @ b + force_cost, b.T @ cost_to_go @ a)
        motion = solve_discrete_lyapunov(a - b @ feedback, 0.5 * (innovation + innovation.T))
        deviation = np.sqrt(np.diag(motion + error))
        worst.append(max(
            deviation[0] / CONVERGENCE_CART_POSITION_THRESHOLD_M,
            np.max(deviation[1:n_readings]) / CONVERGENCE_ANGLE_THRESHOLD_RAD,
            np.max(deviation[n_readings + 1 :]) / CONVERGENCE_RATE_THRESHOLD_RAD_S,
        ))
    return 1.0 / (BAND_STANDARD_DEVIATIONS * min(worst))


if __name__ == "__main__":
    print("| Links | " + " | ".join(f"{1000 * i:.0f} ms interval, {1000 * d:.0f} ms delay" for i, d in TIMINGS) + " |")
    print("| ---: |" + " ---: |" * len(TIMINGS))
    for links in range(1, 8):
        print(f"| {links} | " + " | ".join(f"{noise_limit(links, *timing):.1e}" for timing in TIMINGS) + " |")
