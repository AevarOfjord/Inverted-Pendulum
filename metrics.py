"""Metrics computation for MPC closed-loop results.

All functions here are pure computations over numpy arrays — no I/O or side
effects — making them easy to unit-test in isolation.
"""
from __future__ import annotations

from typing import Any, Dict, Mapping, Tuple

import numpy as np

from constants import (
    CONVERGENCE_ANGLE_THRESHOLD_RAD,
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
    derived_forces: np.ndarray | None = None,
) -> Dict[str, float]:
    """Compute acceleration usage metrics plus derived-force diagnostics."""
    acceleration_limit = float(_param_value(params, "cart_acceleration_limit"))
    inputs = np.asarray(inputs, dtype=float).reshape(-1)
    derived_force_array = np.asarray(derived_forces, dtype=float).reshape(-1) if derived_forces is not None else np.asarray([], dtype=float)
    if inputs.size == 0:
        return {
            "peak_cart_accel_m_s2": float("nan"),
            "rms_cart_accel_m_s2": float("nan"),
            "control_effort_l1": 0.0,
            "max_accel_utilization": float("nan"),
            "peak_derived_force_N": float("nan"),
            "rms_derived_force_N": float("nan"),
        }

    peak_acceleration = float(np.max(np.abs(inputs)))
    return {
        "peak_cart_accel_m_s2": peak_acceleration,
        "rms_cart_accel_m_s2": float(np.sqrt(np.mean(np.square(inputs)))),
        "control_effort_l1": float(np.sum(np.abs(inputs))),
        "max_accel_utilization": float(peak_acceleration / acceleration_limit) if acceleration_limit > 0.0 else float("nan"),
        "peak_derived_force_N": (
            float(np.max(np.abs(derived_force_array))) if derived_force_array.size else float("nan")
        ),
        "rms_derived_force_N": (
            float(np.sqrt(np.mean(np.square(derived_force_array)))) if derived_force_array.size else float("nan")
        ),
    }


def compute_convergence_metrics(
    states: np.ndarray,
    params: SimulationParams | Mapping[str, Any],
    *,
    convergence_step: int | None = None,
) -> Dict[str, float]:
    """Compute convergence timing and hold-phase balance quality.

    If *convergence_step* is provided (from the live simulation loop), it is used
    directly.  Otherwise the function detects the first balanced sample from the
    state trajectory.  ``balance_fraction`` is computed over the hold phase only
    (samples after convergence) so it measures sustained balance quality.
    """
    balanced_mask = _balance_mask(states, params)
    t_step = float(_param_value(params, "t_step"))
    balance_hold_time_s = float(_param_value(params, "balance_hold_time_s"))
    hold_steps = max(1, int(round(balance_hold_time_s / t_step)))

    # Determine convergence step (first balanced sample)
    if convergence_step is not None:
        converged = True
        convergence_time_s = float(convergence_step * t_step)
    elif np.any(balanced_mask):
        convergence_step = int(np.argmax(balanced_mask))
        converged = True
        convergence_time_s = float(convergence_step * t_step)
    else:
        converged = False
        convergence_time_s = float("nan")

    # First balance time (may differ from convergence_step when called post-hoc)
    if np.any(balanced_mask):
        first_balance_index = int(np.argmax(balanced_mask))
        first_balance_time_s = float(first_balance_index * t_step)
    else:
        first_balance_time_s = float("nan")

    # Hold-phase balance fraction: only samples after convergence
    if converged and convergence_step is not None:
        hold_start = convergence_step
        hold_end = min(hold_start + hold_steps, len(balanced_mask))
        hold_mask = balanced_mask[hold_start:hold_end]
        balance_fraction = float(np.mean(hold_mask.astype(float))) if hold_mask.size else 0.0
    else:
        balance_fraction = 0.0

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
        "balance_fraction": balance_fraction,
        "balance_entry_count": int(balance_entry_count),
        "balance_exit_count": int(balance_exit_count),
        "final_hold_duration_s": float(trailing_balance_steps * t_step),
        "balance_angle_threshold_rad": float(CONVERGENCE_ANGLE_THRESHOLD_RAD),
        "balance_rate_threshold_rad_s": float(CONVERGENCE_RATE_THRESHOLD_RAD_S),
        "balance_cart_position_threshold_m": float(_param_value(params, "cart_position_limit")),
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
    )
