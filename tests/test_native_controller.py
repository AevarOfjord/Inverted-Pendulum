"""Tests for the complete C++ controller and the native runtime built on it."""
from __future__ import annotations

import csv
import json
import os
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pytest

from pendulum import native_controller, simulation
from pendulum.chain_solver import (
    HEADERS,
    SOURCE_DIRECTORY,
    SOURCES,
    NativeRk4Model,
    build_chain_solver,
)
from pendulum.mass_estimator import _mass_sensitivity
from pendulum.model import get_default_parameters
from pendulum.native_controller import (
    NativeController,
    Sensors,
    build_runtime_config,
    write_runtime_config,
)
from pendulum.realistic_plant import FLAW_CASES, RealisticPlant
from pendulum.robustness import run_trial, sample_scenario
from pendulum.simulation import build_controller, compute_control, control_from_readings
from pendulum.state_estimator import StateEstimator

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
    python = build_controller(params, force_deadline=False)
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


READING_STD = 3.0e-5


def real_chain(params, seed, case="all"):
    """A start and a chain with wrong masses, friction, encoder offsets and a late motor."""
    state, plant_params = sample_scenario(params, seed, 0.05)
    scale = np.asarray(plant_params.link_masses) / np.asarray(params.link_masses)
    rng = np.random.default_rng(seed)
    return state, RealisticPlant.draw(params, scale, FLAW_CASES[case], rng), rng


@pytest.mark.parametrize("n_links", [1, 3, 8])
def test_state_estimator_matches_the_python_one(n_links):
    params = get_default_parameters(n_links)
    python = StateEstimator(params, READING_STD)
    native = NativeController(params, enforce_deadline=False, sensors=Sensors(READING_STD))
    state, plant, rng = real_chain(params, 3)
    first = plant.readings(state, READING_STD, rng)[0]
    python.reset(first)
    native.begin(first)
    push = np.zeros(1 + n_links)
    push[-1] = 0.5
    pushes = 0
    for step in range(80):  # past the intervals that are linearized more than once
        forces = 6.0 * np.sin(0.35 * step) + np.linspace(0.0, 1.0, python.ticks)
        states = plant.tick_states(state, forces, push if 60 <= step < 65 else 0.0)
        state, readings = states[-1], plant.readings(states, READING_STD, rng)
        python.update(readings, forces)
        assert native.absorb(readings, forces)
        found = native.estimate
        np.testing.assert_allclose(found.state, python.state, atol=1.0e-9)
        np.testing.assert_allclose(found.unknowns, python.unknowns, atol=1.0e-6)
        np.testing.assert_allclose(found.offsets, python.offsets, atol=1.0e-9)
        assert found.acting_force == pytest.approx(python.acting_force, abs=1.0e-9)
        assert found.pushed == python.pushed
        pushes += found.pushed
    assert pushes > 0


def test_control_from_readings_matches_the_python_one(monkeypatch):
    """Both drive their own copy of the same flawed chain, and the two runs stay the same."""
    params = get_default_parameters(2)

    class QuickClock:  # makes every Python estimate ready within the first tick, like the C++ one
        now = 0.0

        def perf_counter(self):
            self.now += 1.0e-9
            return self.now

    monkeypatch.setattr(simulation, "time", QuickClock())

    def run(native):
        state, plant, rng = real_chain(params, 3)
        first, forces, states = plant.readings(state, READING_STD, rng)[0], np.zeros(20), []
        if native:
            controller = NativeController(params, enforce_deadline=False, sensors=Sensors(READING_STD))
            command = controller.begin(first).force
        else:
            controller = build_controller(params, force_deadline=False, reading_std=READING_STD)
            controller.start_run()
            controller.state_estimator.reset(first)
            command = float(compute_control(controller, controller.state_estimator.state, 0.0, params)[0][0, 0])
        for _ in range(200):
            ticks = plant.tick_states(state, forces)
            state, readings = ticks[-1], plant.readings(ticks, READING_STD, rng)
            if native:
                forces, usable = controller.react(readings, forces, command)
                command = controller.plan().force
                assert usable
            else:
                forces, solved, _, _ = control_from_readings(controller, readings, forces, command, params)
                command = float(solved[0, 0])
            states.append(state)
        return np.array(states)

    # Loose enough for an estimate that takes a tick longer on a busy machine.
    np.testing.assert_allclose(run(native=True), run(native=False), atol=1.0e-2)


def test_controller_balances_a_flawed_chain_from_readings():
    params = get_default_parameters(3)
    controller = NativeController(params, enforce_deadline=False, sensors=Sensors(READING_STD))
    result = run_trial(controller, params, 5, 0.05, False, sensor_noise=READING_STD, flaws="all but push")
    assert result.outcome == "balanced"


def test_missing_readings_are_survived():
    """One encoder drops out for an interval, and later all of them do."""
    params = get_default_parameters(2)
    controller = NativeController(params, enforce_deadline=False, sensors=Sensors(READING_STD))
    state, plant, rng = real_chain(params, 1, "encoder offsets")
    command, forces = controller.begin(plant.readings(state, READING_STD, rng)[0]).force, np.zeros(20)
    for step in range(400):
        states = plant.tick_states(state, forces)
        state, readings = states[-1], plant.readings(states, READING_STD, rng)
        if step == 60:
            readings[:, 1] = np.nan
        if step == 300:
            readings[:] = np.nan
        forces, usable = controller.react(readings, forces, command)
        result = controller.plan()
        assert usable and not result.failed
        assert np.all(np.abs(forces) <= params.force_limit + 1.0e-9)
        command = result.force
    assert np.cos(state[1:3]).min() > 0.999


def test_sensor_settings_reach_the_estimator():
    params = get_default_parameters(2)
    sensors = Sensors(
        READING_STD, offset_std=0.0, compensate_friction=False, answer_delay_s=0.002,
        expected={"mass_scale": (1.02, 0.0), "cart_dry_friction_n": (2.0, 0.0), "force_lag_ticks": (0.05, 0.0)},
    )
    controller = NativeController(params, sensors=sensors)
    hanging = np.array([0.0, np.pi, 0.0])
    controller.begin(hanging)
    readings = np.tile(hanging, (20, 1))
    forces, usable = controller.react(readings, 0.0, 3.0)
    assert usable
    np.testing.assert_array_equal(forces, 3.0)  # far from upright, and no friction added
    np.testing.assert_allclose(controller.estimate.unknowns[:2], 1.02)
    np.testing.assert_allclose(controller.estimate.offsets, 0.0, atol=1.0e-12)
    assert controller.estimate.unknowns[-1] == pytest.approx(0.05)
    assert controller.expected_state[3] > 0.0
    command = controller.plan()
    states, planned = controller.planned
    assert states.shape == (params.n_horizon + 1, 6) and planned.shape == (params.n_horizon,)
    assert not command.failed


def test_readings_and_states_are_not_mixed_up():
    params = get_default_parameters(1)
    with pytest.raises(ValueError, match="without sensors"):
        NativeController(params).react(np.zeros((20, 2)), 0.0, 0.0)
    with pytest.raises(ValueError, match="20 readings"):
        NativeController(params, sensors=Sensors(READING_STD)).react(np.zeros((19, 2)), 0.0, 0.0)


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

    with (tmp_path / "time_series.csv").open(newline="") as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == summary["steps"] + 1
    assert min(np.cos(float(rows[-1][f"theta_{link}_rad"])) for link in (1, 2)) > 0.99


def test_runtime_balances_from_noisy_readings(runtime, tmp_path):
    config = write_runtime_config(get_default_parameters(2), tmp_path / "config.json")
    completed = subprocess.run(
        [str(runtime), "--links", "2", "--config", str(config), "--mass-scale", "1.04,0.97",
         "--sensor-noise", "3e-5", "--output-dir", str(tmp_path), "--json-timing"],
        check=True, capture_output=True, text=True,
    )
    summary = json.loads(completed.stdout)
    assert summary["outcome"] == "balanced"
    np.testing.assert_allclose(summary["estimated_mass_scale"], [1.04, 0.97], atol=5.0e-3)


def test_runtime_explains_an_outdated_config(runtime, tmp_path):
    config = tmp_path / "config.json"
    config.write_text(json.dumps({"n_links": 2, "t_step": 0.02}))
    completed = subprocess.run([str(runtime), "--links", "2", "--config", str(config)], capture_output=True, text=True)
    assert completed.returncode == 1
    assert "runtime-config" in completed.stderr


def test_every_solver_file_is_part_of_the_build_key():
    assert {path.name for path in SOURCE_DIRECTORY.iterdir()} == {*HEADERS, *SOURCES}
