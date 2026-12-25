"""The project's videos.  Every one shows recorded benchmark trials of the C++ controller.

``python -m pendulum.videos`` remakes everything under media/.
"""
from __future__ import annotations

import math
import subprocess
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Callable, Optional

import numpy as np
from PIL import Image

from pendulum.drawing import (
    ACCENT,
    BACKGROUND,
    MUTED,
    PANEL,
    PUSH,
    TEXT,
    WARNING,
    Canvas,
    Color,
    Scene,
    VideoWriter,
    link_color,
    make_gif,
)
from pendulum.recording import Recording, build, record

MEDIA = Path(__file__).resolve().parent.parent / "media"
WIDTH, HEIGHT, FPS = 1920, 1080, 50
TRAIL_S = 0.5
FADE_S = 0.35
REPOSITORY = "github.com/AevarOfjord/Inverted-Pendulum"
Frame = Callable[[int], Image.Image]


def _state(recording: Recording, index: int) -> np.ndarray:
    return np.asarray(recording.states[min(index, len(recording.states) - 1)])


def _tips(scene: Scene, recording: Recording, index: int) -> np.ndarray:
    first = max(0, index - round(TRAIL_S / recording.interval_s))
    return np.array([scene.points(state)[-1] for state in recording.states[first : index + 1]])


def _is_balanced(recording: Recording, index: int) -> bool:
    start = recording.balanced_from
    return start is not None and index >= start


def _status(recording: Recording, index: int) -> tuple[str, Color]:
    if _is_balanced(recording, index):
        return "Balanced", ACCENT
    pushed = np.flatnonzero(np.any(recording.pushes != 0.0, axis=1))
    if pushed.size and index >= pushed[0]:
        return "Pushed, recovering", PUSH
    n = recording.params.n_links
    angles = _state(recording, index)[1 : 1 + n]
    if np.max(np.abs(np.arctan2(np.sin(angles), np.cos(angles)))) < 0.3:
        return "Balancing", ACCENT
    return "Swinging up", WARNING


def _bar(canvas: Canvas, x: float, y: float, width: float, label: str, value: str, share: float, color: Color, centered: bool = False) -> None:
    canvas.text(x, y, label, 22, MUTED)
    canvas.text(x + width, y, value, 22, TEXT, bold=True, anchor="ra")
    top = y + 36
    canvas.box(x, top, x + width, top + 10, PANEL, 5)
    share = float(np.clip(share, -1.0, 1.0))
    left = x + 0.5 * width * (1.0 + min(share, 0.0)) if centered else x
    length = (0.5 if centered else 1.0) * abs(share) * width
    if length >= 1.0:
        canvas.box(left, top, left + length, top + 10, color, 5 if length > 10 else 0)


def _run_frame(recording: Recording, title: str, caption: str) -> Frame:
    """Return the drawing of one run, with its live numbers on the left."""
    params = recording.params
    scene = Scene(params, [recording.states], 560, 40, WIDTH - 40, HEIGHT - 90)
    limit_ms = 1000.0 * recording.interval_s
    pushed = np.flatnonzero(np.any(recording.pushes != 0.0, axis=1))

    def draw(index: int) -> Image.Image:
        index = min(index, len(recording.states) - 1)
        canvas = Canvas(WIDTH, HEIGHT)
        scene.track(canvas)
        scene.trail(canvas, _tips(scene, recording, index), link_color(params.n_links - 1, max(2, params.n_links)))
        points = scene.chain(canvas, _state(recording, index))
        if pushed.size and pushed[0] <= index < pushed[0] + round(0.6 * FPS):
            push = recording.pushes[pushed[0]]
            link = int(np.argmax(np.abs(push)))
            scene.arrow(canvas, points[link], math.copysign(1.0, push[link]))
        status, color = _status(recording, index)
        canvas.text(72, 70, title, 64, TEXT, bold=True)
        canvas.dot((84, 176), 8, color)
        canvas.text(106, 176, status, 28, color, anchor="lm")
        x, width, force = 72, 380, float(recording.forces[index])
        canvas.text(x, 240, "Time", 22, MUTED)
        canvas.text(x + width, 240, f"{index * recording.interval_s:.1f} s", 22, TEXT, bold=True, anchor="ra")
        _bar(canvas, x, 292, width, "Motor force", f"{force:+.0f} N", force / params.force_limit, WARNING, centered=True)
        solve = float(recording.solve_ms[index])
        _bar(canvas, x, 374, width, "Computing", f"{solve:.1f} of {limit_ms:.0f} ms", solve / limit_ms, ACCENT)
        for row, line in enumerate(reversed(caption.split("\n"))):
            canvas.text(72, HEIGHT - 60 - 36 * row, line, 25, MUTED, anchor="ls")
        return canvas.finish()

    return draw


def _grid_frame(recordings: list[Recording], title: str, caption: str) -> Frame:
    """Return the drawing of several runs side by side, all started at the same moment."""
    columns, top, bottom = 4, 130, HEIGHT - 80
    rows = math.ceil(len(recordings) / columns)
    cell_width, cell_height = (WIDTH - 80) / columns, (bottom - top) / rows
    scenes = []
    for number, recording in enumerate(recordings):
        left, upper = 40 + (number % columns) * cell_width, top + (number // columns) * cell_height
        scenes.append((Scene(recording.params, [recording.states], left + 14, upper + 14, left + cell_width - 14, upper + cell_height - 14), left, upper))

    def draw(index: int) -> Image.Image:
        canvas = Canvas(WIDTH, HEIGHT)
        canvas.text(48, 42, title, 46, TEXT, bold=True)
        canvas.text(WIDTH - 48, 72, f"{index / FPS:.1f} s", 30, MUTED, anchor="rm")
        for recording, (scene, left, upper) in zip(recordings, scenes):
            canvas.box(left + 8, upper + 8, left + cell_width - 8, upper + cell_height - 8, PANEL, 16)
            row = min(index, len(recording.states) - 1)
            scene.track(canvas)
            scene.trail(canvas, _tips(scene, recording, row), link_color(recording.params.n_links - 1, max(2, recording.params.n_links)))
            scene.chain(canvas, _state(recording, row))
            canvas.text(left + 28, upper + 24, str(recording.params.n_links), 40, ACCENT if _is_balanced(recording, row) else TEXT, bold=True)
        canvas.text(48, HEIGHT - 34, caption, 25, MUTED, anchor="ls")
        return canvas.finish()

    return draw


def _overlay_frame(recordings: list[Recording], title: str, caption: str) -> Frame:
    """Return the drawing of many runs of the same chain on top of each other."""
    scene = Scene(recordings[0].params, [recording.states for recording in recordings], 560, 40, WIDTH - 40, HEIGHT - 90)

    def draw(index: int) -> Image.Image:
        canvas = Canvas(WIDTH, HEIGHT)
        scene.track(canvas)
        for recording in recordings:
            scene.chain(canvas, _state(recording, index), opacity=0.22)
        balanced = sum(_is_balanced(recording, index) for recording in recordings)
        canvas.text(72, 70, title, 64, TEXT, bold=True)
        canvas.text(72, 240, "Time", 22, MUTED)
        canvas.text(452, 240, f"{index / FPS:.1f} s", 22, TEXT, bold=True, anchor="ra")
        _bar(canvas, 72, 292, 380, "Balanced", f"{balanced} of {len(recordings)}", balanced / len(recordings), ACCENT)
        for row, line in enumerate(reversed(caption.split("\n"))):
            canvas.text(72, HEIGHT - 60 - 36 * row, line, 25, MUTED, anchor="ls")
        return canvas.finish()

    return draw


def _card_frame(title: str, lines: list[str], footer: str = "") -> Frame:
    """Return a page of text."""
    canvas = Canvas(WIDTH, HEIGHT)
    top = HEIGHT / 2 - 34 * len(lines) - 60
    canvas.text(WIDTH / 2, top, title, 76, TEXT, bold=True, anchor="mm")
    for row, line in enumerate(lines):
        canvas.text(WIDTH / 2, top + 110 + 62 * row, line, 36, MUTED, anchor="mm")
    if footer:
        canvas.text(WIDTH / 2, HEIGHT - 90, footer, 30, ACCENT, anchor="mm")
    picture = canvas.finish()
    return lambda index: picture


def _write(frame: Frame, duration_s: float, path: Path, fade: bool = True, quality: int = 20) -> Path:
    count, fade_frames = round(duration_s * FPS), round(FADE_S * FPS)
    empty = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    with VideoWriter(path, WIDTH, HEIGHT, FPS, quality) as video:
        for index in range(count):
            picture = frame(index)
            visible = min(1.0, (index + 1) / fade_frames, (count - index) / fade_frames) if fade else 1.0
            video.write(picture if visible >= 1.0 else Image.blend(empty, picture, visible))
    return path


def save_run_video(recording: Recording, path: Path) -> None:
    """Write the video of one run."""
    n = recording.params.n_links
    _write(_run_frame(recording, f"{n} link" + "s" * (n > 1), "Simulation"), len(recording.states) / FPS, path, fade=False)


# --- The videos under media/ --------------------------------------------------

MASSES = "Link masses are wrong by up to 5%, and the controller is not told."
SINGLE_RUNS = {1: 5.0, 2: 5.0, 3: 5.0, 5: 7.5, 8: 9.0}  # link count: seconds shown




def _make_segment(job: tuple[str, str]) -> Path:
    """Record and draw one part of the film.  Runs in its own process."""
    name, directory = job
    path = Path(directory) / f"{name}.mp4"
    kind, _, detail = name.partition("-")
    if kind == "title":
        return _write(_card_frame(
            "Balancing a chain of pendulums", ["One motor pushes a cart. Every joint swings freely.", "Simulated, with a controller that plans 50 times per second."],
        ), 4.0, path)
    if kind == "run":
        n = int(detail)
        duration = SINGLE_RUNS[n]
        caption = "Simulation. The controller\nknows the exact state,\nbut not the exact masses."
        return _write(_run_frame(record(n, hold_time_s=duration), f"{n} link" + "s" * (n > 1), caption), duration, path)
    if kind == "all":
        recordings = [record(n, hold_time_s=8.0) for n in range(1, 9)]
        return _write(_grid_frame(recordings, "One to eight links", f"Simulation. {MASSES}"), 8.0, path)
    if kind == "starts":
        controller = build(5)
        recordings = [record(5, seed, hold_time_s=8.0, controller=controller) for seed in range(1000, 1050)]
        caption = "Simulation. Every chain has\nother link masses, wrong by\nup to 5%, and the controller\nis not told."
        return _write(_overlay_frame(recordings, "50 starts", caption), 8.0, path)
    if kind == "push":
        caption = "Simulation with noisy encoders,\nfriction, encoder offsets and\na late motor. The controller\nlearns them while it runs."
        run = record(3, 1001, sensor_noise=3.0e-5, flaws="all", hold_time_s=8.0)
        return _write(_run_frame(run, "A push", caption), 9.0, path)
    if kind == "end":
        return _write(_card_frame(
            "1 to 7 links: 150 of 150 swing-ups each", ["8 links: 147 and 150 of 150, in two runs", "Random starts, wrong link masses, exact state, 20 ms per step", "All results are simulated. No hardware has been built yet."], REPOSITORY,
        ), 6.0, path)
    raise ValueError(name)


FILM = ("title", *(f"run-{n}" for n in SINGLE_RUNS), "all", "starts", "push", "end")


def make_media(only: Optional[str] = None) -> None:
    """Record every run again and write the film and the GIFs."""
    with tempfile.TemporaryDirectory() as scratch:
        names = [name for name in FILM if only is None or name == only]
        with ProcessPoolExecutor(max_workers=4) as pool:
            parts = dict(zip(names, pool.map(_make_segment, [(name, scratch) for name in names])))
        if only is None:
            listing = Path(scratch) / "parts.txt"
            listing.write_text("".join(f"file '{parts[name]}'\n" for name in FILM), encoding="utf-8")
            MEDIA.mkdir(exist_ok=True)
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy",
                 "-movflags", "+faststart", str(MEDIA / "showcase.mp4")], check=True,
            )
        for name, gif, width, start, length in GIFS:
            if name in parts:
                make_gif(parts[name], MEDIA / gif, width, start_s=start, duration_s=length)


# Part of the film, file, width, start and length in seconds.  The faded ends are left out.
GIFS = (
    ("run-8", "eight_links.gif", 880, FADE_S, 7.5),
    ("all", "one_to_eight.gif", 960, FADE_S, 6.5),
    ("starts", "fifty_starts.gif", 800, FADE_S, 6.5),
    ("push", "push.gif", 800, 2.4, 6.0),
)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=FILM, help="make the GIF of one part of the film")
    make_media(parser.parse_args().only)
