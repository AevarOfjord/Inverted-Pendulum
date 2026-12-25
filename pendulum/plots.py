"""Plots of one run and of the benchmark results."""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from pendulum.drawing import (
    ACCENT,
    BACKGROUND,
    MUTED,
    PANEL,
    PUSH,
    TEXT,
    TRACK,
    WARNING,
    Color,
    link_color,
)
from pendulum.recording import Recording


def _hex(color: Color) -> str:
    return "#" + "".join(f"{value:02x}" for value in color[:3])


STYLE = {
    "figure.facecolor": _hex(BACKGROUND), "savefig.facecolor": _hex(BACKGROUND), "axes.facecolor": _hex(PANEL),
    "axes.edgecolor": _hex(TRACK), "axes.labelcolor": _hex(MUTED), "axes.titlecolor": _hex(TEXT), "text.color": _hex(TEXT),
    "xtick.color": _hex(MUTED), "ytick.color": _hex(MUTED), "grid.color": _hex(TRACK), "grid.alpha": 0.4,
    "axes.grid": True, "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "font.family": ["Inter", "Helvetica Neue", "Arial", "DejaVu Sans"], "axes.titlelocation": "left",
}


def save_run_plot(recording: Recording, path: Path) -> None:
    """Plot the link angles, the cart, the force and the computing time of one run."""
    params, times = recording.params, recording.times
    n = params.n_links
    angles = recording.states[:, 1 : 1 + n]
    wrapped = np.degrees(np.arctan2(np.sin(angles), np.cos(angles)))
    wrapped[:-1][np.abs(np.diff(wrapped, axis=0)) > 180.0] = np.nan  # no line across a full turn
    import logging

    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # fonts are a wish list
    with plt.rc_context(STYLE):
        figure, axes = plt.subplots(4, 1, figsize=(10, 9), sharex=True, constrained_layout=True, height_ratios=(2, 1, 1, 1))
        for index in range(n):
            axes[0].plot(times, wrapped[:, index], color=_hex(link_color(index, n)), linewidth=1.6, label=f"link {index + 1}")
        axes[0].set(title=f"{params.system_label}: angle of each link from upright", ylabel="degrees", yticks=range(-180, 181, 90))
        axes[0].legend(ncols=n, loc="lower right", fontsize=8)
        axes[1].plot(times, recording.states[:, 0], color=_hex(TEXT), linewidth=1.6)
        for side in (-1, 1):
            axes[1].axhline(side * params.cart_position_limit, color=_hex(PUSH), linewidth=1.0, linestyle="--")
        axes[1].set(title="Cart position (dashed: end of the track)", ylabel="m")
        axes[2].step(times, recording.forces, where="post", color=_hex(WARNING), linewidth=1.4)
        axes[2].set(title="Motor force", ylabel="N", ylim=(-1.1 * params.force_limit, 1.1 * params.force_limit))
        axes[3].plot(times, recording.solve_ms, color=_hex(ACCENT), linewidth=1.2)
        limit = 1000.0 * recording.interval_s
        axes[3].axhline(limit, color=_hex(PUSH), linewidth=1.0, linestyle="--")
        axes[3].set(title="Computing time per step (dashed: deadline)", ylabel="ms", yscale="log", xlabel="seconds")
        pushed = np.flatnonzero(np.any(recording.pushes != 0.0, axis=1))
        for axis in axes:
            axis.margins(x=0.0)
            if pushed.size:
                axis.axvspan(times[pushed[0]], times[pushed[-1]] + recording.interval_s, color=_hex(PUSH), alpha=0.5)
        figure.savefig(path, dpi=150)
        plt.close(figure)
