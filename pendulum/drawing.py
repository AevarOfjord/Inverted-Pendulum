"""Draws the cart and the chain, and writes frames to video files.

Frames are drawn with Pillow at twice the size and scaled down, which gives smooth edges.
"""
from __future__ import annotations

import shutil
import subprocess
from functools import cache
from pathlib import Path
from typing import Iterable, Optional

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from pendulum.model import compute_link_points
from pendulum.parameters import SimulationParams

OVERSAMPLING = 2
BACKGROUND = (11, 15, 26)
PANEL = (18, 24, 40)
TRACK = (58, 70, 98)
TEXT = (236, 240, 248)
MUTED = (143, 155, 181)
ACCENT = (74, 222, 160)
WARNING = (255, 176, 74)
PUSH = (255, 92, 92)
CART = (214, 221, 236)
# Colors along the chain, from the cart to the tip.
CHAIN_STOPS = np.array([(72, 202, 255), (124, 140, 255), (214, 108, 255), (255, 104, 160)], dtype=float)
CART_SIZE_M = (0.24, 0.11)

Color = tuple[int, ...]
FONT_FILES = {
    False: ("Inter-Medium.otf", "HelveticaNeue.ttc", "Arial.ttf", "DejaVuSans.ttf"),
    True: ("Inter-Bold.otf", "HelveticaNeue.ttc", "Arial Bold.ttf", "DejaVuSans-Bold.ttf"),
}


@cache
def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    """Return the first of the preferred fonts that this computer has."""
    import matplotlib

    bundled = Path(matplotlib.get_data_path()) / "fonts" / "ttf" / FONT_FILES[bold][-1]
    for name in (*FONT_FILES[bold], str(bundled)):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    raise OSError("No usable font found.")


def link_color(index: int, count: int) -> Color:
    position = 0.0 if count == 1 else index / (count - 1) * (len(CHAIN_STOPS) - 1)
    low = min(int(position), len(CHAIN_STOPS) - 2)
    mixed = CHAIN_STOPS[low] + (position - low) * (CHAIN_STOPS[low + 1] - CHAIN_STOPS[low])
    return tuple(int(value) for value in mixed)


def blend(color: Color, amount: float, base: Color = BACKGROUND) -> Color:
    return tuple(int(b + amount * (c - b)) for c, b in zip(color, base))


class Canvas:
    """One frame.  Every size and position is in pixels of the finished frame."""

    def __init__(self, width: int, height: int, background: Color = BACKGROUND):
        self.size = (width, height)
        self._image = Image.new("RGB", (width * OVERSAMPLING, height * OVERSAMPLING), background)
        self._draw = ImageDraw.Draw(self._image, "RGBA")

    def line(self, points: Iterable[Iterable[float]], color: Color, width: float) -> None:
        scaled = [tuple(value * OVERSAMPLING for value in point) for point in points]
        self._draw.line(scaled, fill=color, width=max(1, round(width * OVERSAMPLING)), joint="curve")

    def dot(self, center: Iterable[float], radius: float, color: Color) -> None:
        x, y = (value * OVERSAMPLING for value in center)
        r = radius * OVERSAMPLING
        self._draw.ellipse((x - r, y - r, x + r, y + r), fill=color)

    def box(self, left: float, top: float, right: float, bottom: float, color: Color, radius: float = 0.0) -> None:
        corners = [value * OVERSAMPLING for value in (left, top, right, bottom)]
        self._draw.rounded_rectangle(corners, radius * OVERSAMPLING, fill=color)

    def polygon(self, points: Iterable[Iterable[float]], color: Color) -> None:
        self._draw.polygon([tuple(value * OVERSAMPLING for value in point) for point in points], fill=color)

    def text(self, x: float, y: float, text: str, size: int, color: Color = TEXT, bold: bool = False, anchor: str = "la") -> None:
        self._draw.text((x * OVERSAMPLING, y * OVERSAMPLING), text, fill=color, font=font(size * OVERSAMPLING, bold), anchor=anchor)

    def finish(self) -> Image.Image:
        return self._image.reduce(OVERSAMPLING)


class Scene:
    """Places a track and chains in a rectangle of the canvas.

    ``runs`` holds the states that will be drawn, so that no link leaves the rectangle.
    """

    def __init__(
        self, params: SimulationParams, runs: Iterable[np.ndarray], left: float, top: float, right: float, bottom: float,
        headroom: float = 0.1,
    ):
        self.params = params
        self.reach = float(np.sum(params.link_lengths))
        farthest = max(
            float(np.abs(states[:, :1] + np.cumsum(params.link_lengths * np.sin(states[:, 1 : 1 + params.n_links]), axis=1)).max())
            for states in runs
        )
        half_width = max(params.cart_position_limit + CART_SIZE_M[0], farthest + 0.05)
        self.scale = min((right - left) / (2.0 * half_width), (bottom - top) / (2.0 * (self.reach + headroom)))
        self.center = (0.5 * (left + right), 0.5 * (top + bottom))
        # Thick links on short chains, thinner ones where many share the height.
        self.link_width = float(np.clip(0.042 * self.scale, 4.0, 14.0))

    def at(self, x: float, y: float) -> tuple[float, float]:
        return self.center[0] + self.scale * x, self.center[1] - self.scale * y

    def points(self, state: np.ndarray) -> np.ndarray:
        """Return the pivot and the far end of every link, in pixels."""
        ends = compute_link_points(float(state[0]), state[1 : 1 + self.params.n_links], self.params)
        return np.array([self.at(x, y) for x, y in ends])

    def track(self, canvas: Canvas) -> None:
        limit = self.params.cart_position_limit + 0.5 * CART_SIZE_M[0]
        y = -0.5 * CART_SIZE_M[1] - 0.012
        canvas.line((self.at(-limit, y), self.at(limit, y)), TRACK, max(2.0, 0.012 * self.scale))
        for side in (-limit, limit):
            canvas.line((self.at(side, y - 0.03), self.at(side, y + 0.09)), TRACK, max(2.0, 0.016 * self.scale))

    def trail(self, canvas: Canvas, tips: np.ndarray, color: Color) -> None:
        """Draw where the tip came from.  ``tips`` holds pixels, oldest first."""
        for index in range(1, len(tips)):
            age = index / len(tips)
            canvas.line(tips[index - 1 : index + 1], (*color, int(130 * age**2)), 0.7 * self.link_width * age + 0.5)

    def chain(self, canvas: Canvas, state: np.ndarray, opacity: float = 1.0) -> np.ndarray:
        """Draw the cart and the links, and return the link ends in pixels."""
        points = self.points(state)
        alpha = int(255 * opacity)
        half_width, half_height = 0.5 * CART_SIZE_M[0] * self.scale, 0.5 * CART_SIZE_M[1] * self.scale
        x, y = points[0]
        canvas.box(x - half_width, y - half_height, x + half_width, y + half_height, (*CART, alpha), 0.25 * half_height)
        count = len(points) - 1
        for index in range(count):
            canvas.line(points[index : index + 2], (*link_color(index, count), alpha), self.link_width)
        if opacity >= 1.0:
            canvas.dot(points[0], 0.75 * self.link_width, BACKGROUND)
            for index in range(1, count + 1):
                canvas.dot(points[index], 0.72 * self.link_width, link_color(index - 1, count))
                canvas.dot(points[index], 0.3 * self.link_width, BACKGROUND)
            canvas.dot(points[0], 0.35 * self.link_width, TEXT)
        return points

    def arrow(self, canvas: Canvas, tip: Iterable[float], direction: float, color: Color = PUSH) -> None:
        """Draw an arrow that pushes sideways against ``tip``."""
        x, y = tip
        size = 0.11 * self.scale
        start = x - direction * (0.32 * self.scale + size)
        head = x - direction * (size + self.link_width)
        canvas.line(((start, y), (head, y)), color, 0.32 * size)
        canvas.polygon(((head + direction * size, y), (head, y - 0.55 * size), (head, y + 0.55 * size)), color)


class VideoWriter:
    """Sends frames to ffmpeg."""

    def __init__(self, path: Path, width: int, height: int, fps: int, quality: int = 20):
        ffmpeg = shutil.which("ffmpeg")
        if ffmpeg is None:
            raise RuntimeError("Making videos needs ffmpeg. Install it with your package manager.")
        path.parent.mkdir(parents=True, exist_ok=True)
        self._process = subprocess.Popen(
            [ffmpeg, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{width}x{height}",
             "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", str(quality), "-tune", "animation",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(path)],
            stdin=subprocess.PIPE,
        )

    def write(self, frame: Image.Image) -> None:
        assert self._process.stdin is not None
        self._process.stdin.write(frame.tobytes())

    def close(self) -> None:
        assert self._process.stdin is not None
        self._process.stdin.close()
        if self._process.wait() != 0:
            raise RuntimeError("ffmpeg could not write the video.")

    def __enter__(self) -> VideoWriter:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()


def make_gif(video: Path, path: Path, width: int, fps: int = 25, start_s: float = 0.0, duration_s: Optional[float] = None, colors: int = 64) -> None:
    """Turn a part of a video into a small GIF."""
    ffmpeg = shutil.which("ffmpeg")
    assert ffmpeg is not None
    length = [] if duration_s is None else ["-t", str(duration_s)]
    graph = (
        f"fps={fps},scale={width}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors={colors}:stats_mode=diff[p];"
        "[b][p]paletteuse=dither=none:diff_mode=rectangle"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [ffmpeg, "-y", "-loglevel", "error", "-ss", str(start_s), *length, "-i", str(video), "-filter_complex", graph, str(path)],
        check=True,
    )
