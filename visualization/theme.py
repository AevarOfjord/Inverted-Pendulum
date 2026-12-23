"""Shared visual theme helpers for Matplotlib outputs."""
from __future__ import annotations

import warnings
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Literal, Union

import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.ticker import FuncFormatter

PALETTE: Dict[str, str] = {
    "figure": "#f3f5f8",
    "panel": "#ffffff",
    "panel_alt": "#f7f9fc",
    "text": "#17202a",
    "muted": "#5d6976",
    "line": "#ced6e0",
    "grid": "#e6ebf2",
    "shadow": "#d7dde8",
    "blue": "#2f80ed",
    "green": "#219653",
    "orange": "#f2994a",
    "red": "#d64545",
    "teal": "#1597a5",
    "indigo": "#4c5bd4",
    "pink": "#ef5b8d",
    "brown": "#9b6b43",
    "slate": "#6b7280",
    "gold": "#c48f00",
    # Semantic roles used across plots and reports.
    "nominal": "#2f80ed",
    "feasible": "#219653",
    "warning": "#f2994a",
    "critical": "#d64545",
    "failed": "#8f5b99",
    "recommended": "#0e9f6e",
    "threshold": "#6c757d",
}

LINK_COLORS = (
    PALETTE["blue"],
    PALETTE["green"],
    PALETTE["orange"],
    PALETTE["pink"],
    PALETTE["indigo"],
    PALETTE["teal"],
    PALETTE["brown"],
)

SHOW_FIGURE_HEADERS = True


@dataclass(frozen=True)
class HeaderLayoutPolicy:
    title_top_in: float
    subtitle_top_in: float
    content_top_in: float
    content_top_no_subtitle_in: float


HEADER_LAYOUTS: Dict[str, HeaderLayoutPolicy] = {
    "default": HeaderLayoutPolicy(
        title_top_in=0.18,
        subtitle_top_in=0.46,
        content_top_in=0.84,
        content_top_no_subtitle_in=0.58,
    ),
    "compact": HeaderLayoutPolicy(
        title_top_in=0.18,
        subtitle_top_in=0.44,
        content_top_in=0.68,
        content_top_no_subtitle_in=0.52,
    ),
    "dense": HeaderLayoutPolicy(
        title_top_in=0.18,
        subtitle_top_in=0.46,
        content_top_in=0.96,
        content_top_no_subtitle_in=0.70,
    ),
}


def _y_from_top_inches(figure: plt.Figure, top_inches: float) -> float:
    height_in = float(figure.get_size_inches()[1])
    return 1.0 - (top_inches / height_in)


def apply_theme() -> None:
    """Apply a restrained engineering dashboard theme."""
    plt.rcParams.update(
        {
            "figure.facecolor": PALETTE["figure"],
            "savefig.facecolor": PALETTE["figure"],
            "axes.facecolor": PALETTE["panel"],
            "axes.edgecolor": PALETTE["line"],
            "axes.labelcolor": PALETTE["muted"],
            "axes.titlecolor": PALETTE["text"],
            "axes.linewidth": 0.8,
            "axes.titlepad": 12,
            "font.family": "sans-serif",
            "font.sans-serif": [
                "Avenir Next",
                "SF Pro Display",
                "SF Pro Text",
                "Helvetica Neue",
                "Arial",
                "DejaVu Sans",
            ],
            "font.size": 11,
            "axes.titlesize": 14,
            "axes.titleweight": 600,
            "axes.labelsize": 10,
            "xtick.color": PALETTE["muted"],
            "ytick.color": PALETTE["muted"],
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "grid.color": PALETTE["grid"],
            "grid.linewidth": 0.8,
            "grid.alpha": 0.8,
            "legend.frameon": False,
            "legend.fontsize": 9,
            "lines.linewidth": 2.3,
            "lines.solid_capstyle": "round",
            "lines.solid_joinstyle": "round",
        }
    )


def color(name: str) -> str:
    return PALETTE[name]


def link_color(index: int) -> str:
    return LINK_COLORS[index % len(LINK_COLORS)]


def status_color(label: str) -> str:
    mapping = {
        "strict": PALETTE["feasible"],
        "strict_feasible": PALETTE["feasible"],
        "feasible": PALETTE["feasible"],
        "nonfinite_convergence": PALETTE["critical"],
        "track_limit_exceeded": PALETTE["failed"],
        "insufficient_balance_fraction": PALETTE["warning"],
        "warning": PALETTE["warning"],
        "failed": PALETTE["critical"],
        "failed_run": PALETTE["critical"],
        "none": PALETTE["nominal"],
        "recommended": PALETTE["recommended"],
    }
    return mapping.get(label, PALETTE["nominal"])


def style_axis(axis: plt.Axes, *, grid_axis: Literal["both", "x", "y"] = "y") -> None:
    axis.set_facecolor(PALETTE["panel"])
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    axis.spines["left"].set_visible(False)
    axis.spines["bottom"].set_visible(False)
    axis.tick_params(length=0, pad=6)
    axis.grid(True, axis=grid_axis, color=PALETTE["grid"], linewidth=0.8, alpha=0.8)
    axis.set_axisbelow(True)


def add_figure_header(
    figure: plt.Figure,
    title: str,
    subtitle: str | None = None,
    *,
    layout: Literal["default", "compact", "dense"] = "default",
) -> None:
    if not SHOW_FIGURE_HEADERS:
        return
    policy = HEADER_LAYOUTS[layout]
    figure.suptitle(
        title,
        x=0.06,
        y=_y_from_top_inches(figure, policy.title_top_in),
        ha="left",
        fontsize=18,
        fontweight=600,
        color=PALETTE["text"],
    )
    if subtitle:
        figure.text(
            0.06,
            _y_from_top_inches(figure, policy.subtitle_top_in),
            subtitle,
            ha="left",
            va="top",
            fontsize=10,
            color=PALETTE["muted"],
        )


def reserve_header_space(
    figure: plt.Figure,
    *,
    has_subtitle: bool = True,
    layout: Literal["default", "compact", "dense"] = "default",
) -> None:
    if not SHOW_FIGURE_HEADERS:
        with warnings.catch_warnings():
            warnings.filterwarnings(
                "ignore",
                message="This figure includes Axes that are not compatible with tight_layout",
                category=UserWarning,
            )
            figure.tight_layout()
        return
    policy = HEADER_LAYOUTS[layout]
    top_inches = policy.content_top_in if has_subtitle else policy.content_top_no_subtitle_in
    top = _y_from_top_inches(figure, top_inches)
    with warnings.catch_warnings():
        warnings.filterwarnings(
            "ignore",
            message="This figure includes Axes that are not compatible with tight_layout",
            category=UserWarning,
        )
        figure.tight_layout(rect=(0.0, 0.0, 1.0, top))


def format_seconds(value: float, decimals: int = 2) -> str:
    return f"{value:.{decimals}f} s"


def format_milliseconds(value: float, decimals: int = 1) -> str:
    return f"{value:.{decimals}f} ms"


def format_formatter(decimals: int = 1, suffix: str = "") -> FuncFormatter:
    """Return a compact number formatter for axes."""
    return FuncFormatter(lambda value, _pos: f"{value:.{decimals}f}{suffix}")


# ── GIF overlay style constants ───────────────────────────────────────────────

GIF_TEXT_FONTSIZE: int = 11

GIF_INFO_BOX: Dict[str, object] = {
    "boxstyle": "round,pad=0.35",
    "facecolor": PALETTE["panel"],
    "edgecolor": "none",
    "alpha": 0.92,
}


# ── Unified save helpers ──────────────────────────────────────────────────────

def save_figure(
    figure: plt.Figure,
    path: Union[str, Path],
    *,
    dpi: int = 180,
) -> None:
    """Save a figure with consistent dpi, bbox, and background."""
    figure.savefig(
        str(path),
        dpi=dpi,
        bbox_inches="tight",
        facecolor=figure.get_facecolor(),
    )


def save_animation(
    anim: animation.FuncAnimation,
    path: Union[str, Path],
    *,
    fps: float,
    dpi: int = 100,
) -> None:
    """Save an animation with consistent PillowWriter settings."""
    anim.save(str(path), writer=animation.PillowWriter(fps=fps), dpi=dpi)

