"""Tests for the complete C++ controller and the native runtime built on it."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pytest

import native_controller
from chain_solver import HEADERS, SOURCE_DIRECTORY, SOURCES, NativeRk4Model, build_chain_solver
from mass_estimator import _mass_sensitivity
from native_controller import NativeController, build_runtime_config, write_runtime_config
from robustness import run_trial, sample_scenario
from simulation import build_controller, compute_control
from template_model import get_default_parameters

PROJECT_ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("n_links", [1, 3, 5, 8])
def test_mass_sensitivity_matches_casadi(n_links):
    params = get_default_parameters(n_links)
    solver = build_chain_solver(params)
    reference = _mass_sensitivity(params, params.t_step)
    rng = np.random.default_rng(n_links)
    for _ in range(3):
        state, scale = 2.0 * rng.normal(size=params.state_size), rng.uniform(0.8, 1.2, n_links)
        force = float(20.0 * rng.normal())
        solver.set_mass_scale(scale)
        expected = np.asarray(reference(state, force, scale))
        actual = solver.mass_sensitivity(state, force, params.t_step, 1)
        np.testing.assert_allclose(actual, expected, atol=1.0e-9 * np.abs(expected).max())


@pytest.mark.parametrize("n_links", [1, 2, 4])
def test_controller_matches_the_python_controller(n_links):
    """Same measurements in, same forces and masses out, through swing-up and catch."""
    params = get_default_parameters(n_links)
    python = build_controller(params, verbose=False, force_deadline=False)
    python.start_run()
    native = NativeController(params, enforce_deadline=False)
    state, plant_params = sample_scenario(params, 3, 0.05)
    plant = NativeRk4Model(plant_params)
    force = 0.0
    for _ in range(150):
        command = native.compute(state, force)
        expected, _, _ = compute_control(python, state, force, params)
        assert not (command.late or command.recovered or command.failed)
        assert command.force == pytest.approx(float(expected[0, 0]), abs=1.0e-5)
        state, force = plant.advance(state, force, params.t_step), float(expected[0, 0])
    np.testing.assert_allclose(native.mass_scale, python.mass_estimator.scale, atol=1.0e-9)


def test_controller_balances_with_unknown_masses():
    params = get_default_parameters(3)
    controller = NativeController(params, enforce_deadline=False)
    result = run_trial(controller, params, seed=5, mass_error=0.05, enforce_deadline=False)
    assert result.outcome == "balanced"


def test_late_solves_follow_the_previous_plan(monkeypatch):
    """With a deadline nobody can meet, the forces are those of the stored plan."""
    params = get_default_parameters(2)
    config = build_runtime_config(params)
    original = native_controller._controller_inputs

    def with_impossible_deadline(*args):
        problem, settings, lqr, plan = original(*args)
        settings.deadline_s, settings.deadline_margin_s = 1.0e-9, 0.0
        return problem, settings, lqr, plan

    monkeypatch.setattr(native_controller, "_controller_inputs", with_impossible_deadline)
    controller = NativeController(params)
    commands = [controller.compute(np.asarray(config["initial_state"]), 0.0) for _ in range(3)]
    assert [command.late for command in commands] == [1, 1, 1]
    np.testing.assert_allclose([command.force for command in commands], config["plan"]["forces"][:3])


def test_an_unreadable_measurement_is_reported_and_survived():
    params = get_default_parameters(2)
    controller = NativeController(params, enforce_deadline=False)
    plant = NativeRk4Model(params)
    state, _ = sample_scenario(params, 1, 0.0)
    force = 0.0
    for step in range(300):
        measured = state.copy()
        if step == 100:
            measured[1] = np.nan
        command = controller.compute(measured, force)
        assert command.failed == (step == 100)
        assert np.isfinite(command.force) and abs(command.force) <= params.force_limit + 1.0e-9
        state, force = plant.advance(state, force, params.t_step), command.force
    assert np.abs(np.sin(state[1:3])).max() < 0.05 and np.cos(state[1:3]).min() > 0.0


def test_a_new_run_forgets_the_learned_masses():
    params = get_default_parameters(2)
    controller = NativeController(params, enforce_deadline=False)
    state, plant_params = sample_scenario(params, 3, 0.05)
    plant = NativeRk4Model(plant_params)
    first = controller.compute(state, 0.0).force
    controller.compute(plant.advance(state, 5.0, params.t_step), 5.0)
    assert np.abs(controller.mass_scale - 1.0).max() > 0.0
    controller.start_run()
    np.testing.assert_array_equal(controller.mass_scale, 1.0)
    assert controller.compute(state, 0.0).force == first


def test_unsupported_settings_are_refused():
    with pytest.raises(ValueError, match="compensate_solve_time"):
        NativeController(get_default_parameters(1).with_overrides(compensate_solve_time=False))


@pytest.fixture(scope="module")
def runtime(tmp_path_factory):
    """The native runtime program, built without optimization to keep this quick."""
    compiler = os.environ.get("CXX") or shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
    if compiler is None:
        pytest.skip("no C++ compiler")
    binary = tmp_path_factory.mktemp("runtime") / "pendulum_runtime"
    source = PROJECT_ROOT / "cpp_runtime"
    subprocess.run(
        [
            compiler, "-std=c++17", "-O1", f"-I{SOURCE_DIRECTORY}", f"-I{source / 'include'}",
            f'-DPENDULUM_PROJECT_ROOT="{PROJECT_ROOT}"', str(source / "src" / "pendulum_runtime.cpp"),
            *(str(SOURCE_DIRECTORY / name) for name in SOURCES), "-o", str(binary),
        ],
        check=True, capture_output=True,
    )
    return binary


def test_runtime_balances_and_finds_the_masses(runtime, tmp_path):
    params = get_default_parameters(2)
    config = write_runtime_config(params, tmp_path / "config.json")
    completed = subprocess.run(
        [str(runtime), "--links", "2", "--config", str(config), "--mass-scale", "1.04,0.97",
         "--output-dir", str(tmp_path), "--json-timing"],
        check=True, capture_output=True, text=True,
    )
    summary = json.loads(completed.stdout)
    assert summary["outcome"] == "balanced"
    np.testing.assert_allclose(summary["estimated_mass_scale"], [1.04, 0.97], atol=1.0e-3)

    from io_csv import load_time_series_csv

    states, inputs, *_ = load_time_series_csv(tmp_path / "time_series.csv", params)
    assert len(states) == summary["steps"] + 1 and len(inputs) == summary["steps"]
    assert np.abs(states[-1]).max() < 7.0 and np.cos(states[-1, 1:3]).min() > 0.99


def test_runtime_explains_an_outdated_config(runtime, tmp_path):
    config = tmp_path / "config.json"
    config.write_text(json.dumps({"n_links": 2, "t_step": 0.02}))
    completed = subprocess.run([str(runtime), "--links", "2", "--config", str(config)], capture_output=True, text=True)
    assert completed.returncode == 1
    assert "--prepare-runtime" in completed.stderr


def test_every_solver_file_is_part_of_the_build_key():
    assert {path.name for path in SOURCE_DIRECTORY.iterdir()} == {*HEADERS, *SOURCES}
