"""A recorded run and what is made from it."""
from __future__ import annotations

import csv
import shutil

import numpy as np
import pytest

from pendulum.plots import save_run_plot
from pendulum.recording import record, save_csv
from pendulum.robustness import _build_controller, run_trial
from pendulum.videos import save_run_video


@pytest.fixture(scope="module")
def pushed():
    return record(1, sensor_noise=3.0e-5, flaws="push")


def test_recording_is_the_benchmark_trial(pushed):
    controller, params = _build_controller(1, enforce_deadline=False, sensor_noise=3.0e-5)
    trial = run_trial(controller, params, 1000, 0.05, False, 3.0e-5, "push")
    assert pushed.result.success
    assert (pushed.result.balance_time_s, pushed.result.max_cart_m) == (trial.balance_time_s, trial.max_cart_m)
    assert len(pushed.states) == len(pushed.forces) == len(pushed.solve_ms) == trial.solves


def test_recording_ends_upright_and_shows_the_push(pushed):
    assert np.cos(pushed.states[pushed.balanced_from :, 1]).min() > 0.99
    rows = np.flatnonzero(np.any(pushed.pushes != 0.0, axis=1))
    assert rows.size == 5 and np.all(np.diff(rows) == 1)


def test_run_files_are_written(pushed, tmp_path):
    save_csv(pushed, tmp_path / "run.csv")
    save_run_plot(pushed, tmp_path / "run.png")
    with (tmp_path / "run.csv").open(newline="") as file:
        assert len(list(csv.DictReader(file))) == len(pushed.states)
    assert (tmp_path / "run.png").stat().st_size > 10_000
    if shutil.which("ffmpeg"):
        save_run_video(pushed, tmp_path / "run.mp4")
        assert (tmp_path / "run.mp4").stat().st_size > 10_000
