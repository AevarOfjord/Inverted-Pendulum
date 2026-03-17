"""Metrics computation for MPC closed-loop results.

All functions here are pure computations over numpy arrays — no I/O or side
effects — making them easy to unit-test in isolation.
"""
from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

import numpy as np

from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
    CONVERGENCE_CART_POSITION_THRESHOLD_M,
    CONVERGENCE_RATE_THRESHOLD_RAD_S,
)
from params_schema import SimulationParams
from utils import s_to_ms as _s_to_ms


def _param_value(params: SimulationParams | Mapping[str, Any], name: str) -> Any:
    """Read a config value from the typed config or a legacy mapping."""
    if hasattr(params, name):
        return getattr(params, name)
    return params[name]


def _wrapped_theta_and_rates(
    states: np.ndarray,
    params: SimulationParams | Mapping[str, Any],
) -> Tuple[np.ndarray, np.ndarray]:
    """Extract wrapped angles and angular rates from the packed state matrix."""
    n_links = int(_param_value(params, "n_links"))
    theta = states[:, 1 : 1 + n_links]
    dtheta = states[:, 2 + n_links :]
    wrapped_theta = np.arctan2(np.sin(theta), np.cos(theta))
    return wrapped_theta, dtheta


def _balance_mask(
    states: np.ndarray,
    params: SimulationParams | Mapping[str, Any],
) -> np.ndarray:
    """Return a boolean mask for samples inside the balance envelope."""
    wrapped_theta, dtheta = _wrapped_theta_and_rates(states, params)
    return (
        np.max(np.abs(wrapped_theta), axis=1) <= CONVERGENCE_ANGLE_THRESHOLD_RAD
    ) & (
        np.max(np.abs(dtheta), axis=1) <= CONVERGENCE_RATE_THRESHOLD_RAD_S
    ) & (
        np.abs(states[:, 0]) <= CONVERGENCE_CART_POSITION_THRESHOLD_M
    )


def _count_transitions(mask: np.ndarray) -> Tuple[int, int]:
    """Return (entries, exits) for a boolean state mask."""
    if mask.size == 0:
        return 0, 0
    entries = int(np.sum((~mask[:-1]) & mask[1:])) + int(mask[0])
    exits = int(np.sum(mask[:-1] & (~mask[1:])))
    return entries, exits


def compute_timing_metrics(times: np.ndarray, deadline: float) -> Dict[str, Any]:
    """Compute timing statistics for reporting and horizon sweeps."""
    if times.size == 0:
        return {
            "samples": 0,
            "avg_ms": float("nan"),
            "median_ms": float("nan"),
            "solve_time_std_ms": float("nan"),
            "p95_ms": float("nan"),
            "p99_ms": float("nan"),
            "max_ms": float("nan"),
            "deadline_ms": _s_to_ms(deadline),
            "deadline_margin_min_ms": float("nan"),
            "p95_deadline_ratio": float("nan"),
            "max_deadline_ratio": float("nan"),
            "missed_deadlines": 0,
            "deadline_overrun_rate": 0.0,
            "deadline_overrun_total_ms": 0.0,
            "real_time_safe": False,
        }

    milliseconds = np.asarray(times, dtype=float) * 1000.0
    missed_deadlines = int(np.sum(times > deadline))
    overrun_ms = np.maximum(milliseconds - _s_to_ms(deadline), 0.0)
    deadline_ms = _s_to_ms(deadline)
    p95_ms = float(np.percentile(milliseconds, 95))
    max_ms = float(np.max(milliseconds))
    return {
        "samples": int(times.size),
        "avg_ms": float(np.mean(milliseconds)),
        "median_ms": float(np.median(milliseconds)),
        "solve_time_std_ms": float(np.std(milliseconds)),
        "p95_ms": p95_ms,
        "p99_ms": float(np.percentile(milliseconds, 99)),
        "max_ms": max_ms,
        "deadline_ms": deadline_ms,
        "deadline_margin_min_ms": float(deadline_ms - max_ms),
        "p95_deadline_ratio": float(p95_ms / deadline_ms) if deadline_ms > 0.0 else float("nan"),
        "max_deadline_ratio": float(max_ms / deadline_ms) if deadline_ms > 0.0 else float("nan"),
        "missed_deadlines": missed_deadlines,
        "deadline_overrun_rate": float(missed_deadlines / times.size),
        "deadline_overrun_total_ms": float(np.sum(overrun_ms)),
        "real_time_safe": missed_deadlines == 0,
    }


def compute_final_behavior_metrics(
    states: np.ndarray,
    params: SimulationParams | Mapping[str, Any],
) -> Dict[str, float]:
    """Compute final-second behavior metrics for comparisons across runs."""
    from template_model import unpack_state  # local import avoids circular dep

    n_links = int(_param_value(params, "n_links"))
    samples_in_final_second = max(1, int(round(1.0 / float(_param_value(params, "t_step")))))
    final_window = states[-samples_in_final_second:]
    theta_window = final_window[:, 1 : 1 + n_links]
    dtheta_window = final_window[:, 2 + n_links :]
    wrapped_theta_error = np.arctan2(np.sin(theta_window), np.cos(theta_window))
    return {
        "max_wrapped_angle_rad": float(np.max(np.abs(wrapped_theta_error))),
        "max_angular_rate_rad_s": float(np.max(np.abs(dtheta_window))),
        "max_cart_position_m": float(np.max(np.abs(final_window[:, 0]))),
        "mean_cart_position_m": float(np.mean(final_window[:, 0])),
    }


def compute_trajectory_metrics(states: np.ndarray) -> Dict[str, float]:
    """Compute whole-trajectory metrics for sweep comparisons."""
    return {
        "max_cart_excursion_m": float(np.max(np.abs(states[:, 0]))),
        "rms_cart_position_m": float(np.sqrt(np.mean(np.square(states[:, 0])))),
    }


def compute_control_metrics(
    inputs: np.ndarray,
    params: SimulationParams | Mapping[str, Any],
) -> Dict[str, float]:
    """Compute force usage and control-effort metrics."""
    force_limit = float(_param_value(params, "force_limit"))
    inputs = np.asarray(inputs, dtype=float).reshape(-1)
    if inputs.size == 0:
        return {
            "peak_force_N": float("nan"),
            "rms_force_N": float("nan"),
            "control_effort_l1": 0.0,
            "max_force_utilization": float("nan"),
        }

    peak_force = float(np.max(np.abs(inputs)))
    return {
        "peak_force_N": peak_force,
        "rms_force_N": float(np.sqrt(np.mean(np.square(inputs)))),
        "control_effort_l1": float(np.sum(np.abs(inputs))),
        "max_force_utilization": float(peak_force / force_limit) if force_limit > 0.0 else float("nan"),
    }


def compute_convergence_metrics(
    states: np.ndarray,
    params: SimulationParams | Mapping[str, Any],
) -> Dict[str, float]:
    """Find the earliest time the system enters a balanced region and stays there."""
    balanced_mask = _balance_mask(states, params)
    t_step = float(_param_value(params, "t_step"))

    sustained_mask = np.zeros_like(balanced_mask, dtype=bool)
    sustained = True
    for index in range(balanced_mask.size - 1, -1, -1):
        sustained = sustained and bool(balanced_mask[index])
        sustained_mask[index] = sustained

    if np.any(sustained_mask):
        first_index = int(np.argmax(sustained_mask))
        convergence_time_s = first_index * t_step
        converged = True
    else:
        convergence_time_s = float("nan")
        converged = False

    if np.any(balanced_mask):
        first_balance_index = int(np.argmax(balanced_mask))
        first_balance_time_s = float(first_balance_index * t_step)
    else:
        first_balance_time_s = float("nan")

    balance_entry_count, balance_exit_count = _count_transitions(balanced_mask)
    trailing_balance_steps = 0
    for is_balanced in balanced_mask[::-1]:
        if not is_balanced:
            break
        trailing_balance_steps += 1

    return {
        "converged": int(converged),
        "convergence_time_s": float(convergence_time_s),
        "first_balance_time_s": first_balance_time_s,
        "balance_fraction": float(np.mean(balanced_mask.astype(float))) if balanced_mask.size else 0.0,
        "balance_entry_count": int(balance_entry_count),
        "balance_exit_count": int(balance_exit_count),
        "final_hold_duration_s": float(trailing_balance_steps * t_step),
        "balance_angle_threshold_rad": float(CONVERGENCE_ANGLE_THRESHOLD_RAD),
        "balance_rate_threshold_rad_s": float(CONVERGENCE_RATE_THRESHOLD_RAD_S),
        "balance_cart_position_threshold_m": float(CONVERGENCE_CART_POSITION_THRESHOLD_M),
    }


def state_within_balance_thresholds(
    state: np.ndarray,
    params: SimulationParams | Mapping[str, Any],
) -> bool:
    """Return True when the current state is inside the upright hold region."""
    from template_model import unpack_state  # local import avoids circular dep

    _, theta, _, dtheta = unpack_state(state, params=params)
    wrapped_theta = np.arctan2(np.sin(theta), np.cos(theta))
    return bool(
        np.max(np.abs(wrapped_theta)) <= CONVERGENCE_ANGLE_THRESHOLD_RAD
        and np.max(np.abs(dtheta)) <= CONVERGENCE_RATE_THRESHOLD_RAD_S
        and abs(float(state.reshape(-1)[0])) <= CONVERGENCE_CART_POSITION_THRESHOLD_M
    )
