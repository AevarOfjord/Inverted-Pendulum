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
TRACK_HALF_LENGTH_M: float = 1.0

# ── Visualization constants ──────────────────────────────────────────────────
PLOT_DPI: int = 150
GRID_ALPHA: float = 0.3
FIG_SIZE_DIAGNOSTIC = (11, 14)    # 5-panel closed-loop plots
FIG_SIZE_ANIMATION = (11, 5)      # single-pendulum animation
FIG_SIZE_TIMING = (11, 4)         # solver timing plot
FIG_SIZE_HORIZON_SWEEP = (11, 13) # 4-panel horizon comparison
FIG_SIZE_HEATMAP = (15, 12)       # 2×2 control-interval heatmap
FIG_SIZE_SCORE = (13, 7)          # top-10 score metrics
FIG_SIZE_TOP10 = (12, 13)         # top-10 overlay scatter
FIG_SIZE_TOP10_GIF = (12, 24)     # 5×2 multi-clip GIF figure
