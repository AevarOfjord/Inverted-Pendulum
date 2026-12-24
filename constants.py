"""Shared constants for the inverted-pendulum MPC project.

All threshold and visualization constants live here so every module can import
from a single source of truth — avoiding duplication between Python and C++
(the C++ runtime reads these via runtime_config.json).
"""
from __future__ import annotations

# ── Balance / convergence thresholds ────────────────────────────────────────
# These must match the values written into runtime_config.json so the C++
# runtime and Python analysis produce identical convergence decisions.
CONVERGENCE_ANGLE_THRESHOLD_RAD: float = 0.05
CONVERGENCE_RATE_THRESHOLD_RAD_S: float = 0.25
CONVERGENCE_CART_POSITION_THRESHOLD_M: float = 0.10

# ── Soft cart bound ─────────────────────────────────────────────────────────
# Penalty on exceeding the controller's cart bound when soft_state_bounds is on.
# Large enough to act like a hard wall while keeping every QP feasible.
CART_SLACK_LINEAR: float = 1.0e3
CART_SLACK_QUADRATIC: float = 1.0e4

# ── Physics simulation fidelity ────────────────────────────────────────────
# Fixed plant integration timestep.  The MPC control interval (t_step) is a
# multiple of this.  Between control updates the last commanded force is held
# constant (zero-order hold), matching real actuator behavior.
PHYSICS_DT_S: float = 0.001  # 1 ms → 1 kHz physics rate

# ── Solver deadline enforcement ──────────────────────────────────────────
# Safety margin subtracted from the control interval to set the solver's
# wall-clock budget.  Leaves headroom for plant integration, logging, and
# Python overhead.  The solver stops iterating when wall time exceeds
# (t_step - DEADLINE_SAFETY_MARGIN_S).
DEADLINE_SAFETY_MARGIN_S: float = 0.002  # 2 ms

# ── Solver boundaries ────────────────────────────────────────────────────────
# Longer chains than this predict with shorter integration steps.
COARSE_PREDICTION_MAX_LINKS: int = 5
# ── Correction from new readings ─────────────────────────────────────────────
# A finished solve's force is corrected with newer readings while every link is this close to
# upright and this slow.
CORRECTION_MAX_ANGLE_RAD: float = 0.3
CORRECTION_MAX_RATE_RAD_S: float = 3.0
