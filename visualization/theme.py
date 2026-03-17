"""Shared visual theme helpers for Matplotlib outputs."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Literal

import matplotlib.pyplot as plt

PALETTE: Dict[str, str] = {
    "figure": "#eef1f5",
    "panel": "#ffffff",
    "text": "#1d1d1f",
    "muted": "#6e6e73",
    "line": "#d9dde5",
    "grid": "#e7ebf2",
    "blue": "#0071e3",
    "green": "#34c759",
    "orange": "#ff9f0a",
    "red": "#ff453a",
    "teal": "#64d2ff",
    "indigo": "#5856d6",
    "pink": "#ff6482",
    "brown": "#a2845e",
    "shadow": "#d7dde8",
}

LINK_COLORS = (
    PALETTE["blue"],
    PALETTE["green"],
    PALETTE["orange"],
    PALETTE["pink"],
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
    """Apply a restrained, product-style Matplotlib theme."""
    plt.rcParams.update(
        {
            "figure.facecolor": PALETTE["figure"],
            "savefig.facecolor": PALETTE["figure"],
            "axes.facecolor": PALETTE["panel"],
            "axes.edgecolor": PALETTE["line"],
            "axes.labelcolor": PALETTE["muted"],
            "axes.titlecolor": PALETTE["text"],
            "axes.linewidth": 0.8,
            "axes.titlepad": 14,
            "font.family": "sans-serif",
            "font.sans-serif": [
                "SF Pro Display",
                "SF Pro Text",
                "Helvetica Neue",
                "Arial",
                "DejaVu Sans",
            ],
            "font.size": 11,
            "axes.titlesize": 15,
            "axes.titleweight": 600,
            "axes.labelsize": 10,
            "xtick.color": PALETTE["muted"],
            "ytick.color": PALETTE["muted"],
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "grid.color": PALETTE["grid"],
            "grid.linewidth": 0.8,
            "grid.alpha": 0.7,
            "legend.frameon": False,
            "legend.fontsize": 9,
            "lines.linewidth": 2.4,
            "lines.solid_capstyle": "round",
            "lines.solid_joinstyle": "round",
        }
    )


def color(name: str) -> str:
    return PALETTE[name]


def link_color(index: int) -> str:
    return LINK_COLORS[index % len(LINK_COLORS)]


def style_axis(axis: plt.Axes, *, grid_axis: Literal["both", "x", "y"] = "y") -> None:
    axis.set_facecolor(PALETTE["panel"])
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    axis.spines["left"].set_visible(False)
    axis.spines["bottom"].set_visible(False)
    axis.tick_params(length=0, pad=6)
    axis.grid(True, axis=grid_axis, color=PALETTE["grid"], linewidth=0.8, alpha=0.75)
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
        figure.tight_layout()
        return
    policy = HEADER_LAYOUTS[layout]
    top_inches = policy.content_top_in if has_subtitle else policy.content_top_no_subtitle_in
    top = _y_from_top_inches(figure, top_inches)
    figure.tight_layout(rect=(0.0, 0.0, 1.0, top))
