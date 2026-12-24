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

# Minimum balance fraction for a sweep config to be considered viable.
# The fraction of simulation steps where all angles and rates are within
# convergence thresholds.  Configs below this are excluded from scoring.
MIN_BALANCE_FRACTION: float = 0.5

# Default hold window for declaring a closed-loop run fully stabilized.
# Sweep rows should carry their configured value, but legacy rows may not, so
# scoring falls back to this default when the per-row field is absent.
DEFAULT_BALANCE_HOLD_TIME_S: float = 10.0

# Minimum continuous balanced hold required for a sweep row to count as
# hardware-feasible. This is intentionally lower than the default runtime hold
# window so scoring can accept shorter but still meaningful stabilization.
FEASIBILITY_HOLD_TIME_S: float = 2.0

# ── Solver deadline enforcement ──────────────────────────────────────────
# Safety margin subtracted from the control interval to set the solver's
# wall-clock budget.  Leaves headroom for plant integration, logging, and
# Python overhead.  The solver stops iterating when wall time exceeds
# (t_step - DEADLINE_SAFETY_MARGIN_S).
DEADLINE_SAFETY_MARGIN_S: float = 0.002  # 2 ms

# Visualization-only track half-length — used to draw the physical track in
# animations and plots.  This is NOT the OCP cart-position constraint; each
# link count has its own `cart_position_limit` in template_model.py that the
# solver enforces (1.5 m for all link counts = 3 m total track).  Scoring uses
# the per-run `cart_position_limit` (falling back to this constant for legacy
# CSVs that pre-date the per-link field).
TRACK_HALF_LENGTH_M: float = 1.5

# ── Sweep runtime constants ──────────────────────────────────────────────────
# These govern the sweep orchestration logic in sweep.py.  Centralised here so
# they are visible alongside other project-wide thresholds.
SWEEP_EARLY_ABORT_GRACE_S: float = 1.0   # minimum wall time before abort is allowed
SWEEP_EARLY_ABORT_CAP_S: float = 10.0    # absolute cap on early-abort check window
SWEEP_MAX_SOLVE_TIME_S: float = 5.0      # per-step solve wall time that marks a row infeasible
SWEEP_MAX_SOLVE_TIME_8LINK_S: float = 10.0  # extended cutoff for 8-link unbounded runs
SWEEP_BALANCE_HOLD_TIME_S: float = 10.0  # hold window used during sweep runs (matches default run hold)
MIN_FEASIBLE_ROWS_BEFORE_SKIP_UNBOUNDED: int = 3  # unbounded pass skipped if fewer feasible rows
DUAL_MODE_MIN_LINKS: int = 1             # minimum link count that gets dual-mode sweeps

# ── Solver boundaries ────────────────────────────────────────────────────────
# Links up to this count predict with explicit RK4; longer chains use IRK.
EXPLICIT_INTEGRATOR_MAX_LINKS: int = 5
# Above this count the angular-rate bounds are always soft.
HARD_RATE_BOUND_MAX_LINKS: int = 3
# Which solver runs use: "chain" (chain_solver.py) or "acados".  The environment variable
# PENDULUM_SOLVER overrides it, and reaches parallel workers too.
DEFAULT_SOLVER_BACKEND: str = "chain"
# Runs that do not say otherwise enforce the solve deadline up to this count.
DEADLINE_DEFAULT_MAX_LINKS: dict[str, int] = {"acados": 5, "chain": 8}

# ── Correction from new readings ─────────────────────────────────────────────
# A finished solve's force is corrected with newer readings while every link is this close to
# upright and this slow.
CORRECTION_MAX_ANGLE_RAD: float = 0.3
CORRECTION_MAX_RATE_RAD_S: float = 3.0

# ── Visualization constants ──────────────────────────────────────────────────
PLOT_DPI: int = 180
GIF_DPI: int = 100
GIF_FPS: int = 20
GRID_ALPHA: float = 0.16
FIG_SIZE_DIAGNOSTIC = (12.5, 13.0)   # 5-panel closed-loop plots
FIG_SIZE_ANIMATION = (12.5, 5.8)     # single-pendulum animation
FIG_SIZE_ANIMATION_3D = (10, 8)      # 3D perspective animation
FIG_SIZE_TIMING = (12.5, 4.8)        # solver timing plot
FIG_SIZE_SCORE = (13, 7)             # top-10 score metrics
FIG_SIZE_TOP10 = (12, 13)            # top-10 overlay scatter
FIG_SIZE_TOP10_GIF = (22, 10)        # 2×5 multi-clip GIF figure
FIG_SIZE_SWEEP_LANDSCAPE = (14, 10)  # 2×2 sweep heatmap dashboard
FIG_SIZE_SWEEP_TRADEOFFS = (13, 7.5) # full-sweep tradeoff scatter
