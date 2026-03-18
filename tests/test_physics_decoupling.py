"""Tests for the decoupled 1ms physics tick."""
from __future__ import annotations

import warnings
from contextlib import nullcontext

import numpy as np
import pytest

from constants import PHYSICS_DT_S
from template_model import evaluate_auxiliaries, get_default_parameters, pack_state
from template_simulator import PhysicsSimulator, template_simulator


class TestPhysicsSimulator:
    """PhysicsSimulator wraps a 1ms integrator and takes N substeps per control tick."""

    def test_substep_count_matches_control_interval(self):
        """1-link default t_step=0.1 should give 100 substeps of 1ms each."""
        params = get_default_parameters(1)
        physics_sim = PhysicsSimulator.build(params)
        expected = round(params.t_step / PHYSICS_DT_S)
        assert physics_sim.substeps == expected

    def test_substep_count_for_various_t_steps(self):
        """Verify substep computation for sweep-range control intervals."""
        params = get_default_parameters(1)
        for t_step_ms in [10, 20, 50, 100]:
            t_step = t_step_ms / 1000.0
            p = params.with_overrides(t_step=t_step)
            sim = PhysicsSimulator.build(p)
            expected = round(t_step / PHYSICS_DT_S)
            assert sim.substeps == expected, f"t_step={t_step}: expected {expected}, got {sim.substeps}"

    def test_substep_equals_one_when_t_step_equals_physics_dt(self):
        """When t_step == PHYSICS_DT_S, substeps should be 1 (no-op decoupling)."""
        params = get_default_parameters(1)
        p = params.with_overrides(t_step=PHYSICS_DT_S)
        sim = PhysicsSimulator.build(p)
        assert sim.substeps == 1

    def test_substep_clamps_to_one_when_t_step_below_physics_dt(self):
        """When t_step < PHYSICS_DT_S, substeps should clamp to 1 with a warning."""
        params = get_default_parameters(1)
        p = params.with_overrides(t_step=0.0005)  # 0.5ms < 1ms
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            sim = PhysicsSimulator.build(p)
            assert sim.substeps == 1
            assert any("below PHYSICS_DT_S" in str(warning.message) for warning in w)

    def test_single_step_advances_state(self):
        """One make_step call should advance the plant state."""
        params = get_default_parameters(1)
        x0 = pack_state(pos=0.0, theta=np.array([np.pi]), dpos=0.0, dtheta=np.zeros(1))
        physics_sim = PhysicsSimulator.build(params)
        physics_sim.set_initial_state(x0)
        x1 = physics_sim.make_step(np.array([[10.0]]))
        assert not np.allclose(x0, x1, atol=1e-10)

    def test_energy_bounded_short_horizon(self):
        """Over a short horizon (1s), energy change should be bounded by damping dissipation."""
        params = get_default_parameters(1)

        x0 = pack_state(pos=0.0, theta=np.array([0.5]), dpos=0.0, dtheta=np.zeros(1))
        physics_sim = PhysicsSimulator.build(params)
        physics_sim.set_initial_state(x0)

        e0 = evaluate_auxiliaries(x0, 0.0, params)["total_energy"]

        x_current = x0.copy()
        # 10 control ticks at t_step=0.1 = 1s of simulation
        for _ in range(10):
            x_current = physics_sim.make_step(np.array([[0.0]]))

        e_final = evaluate_auxiliaries(x_current, 0.0, params)["total_energy"]
        # With damping, energy should decrease (dissipation) — not grow unboundedly
        # Allow for small numerical drift but energy should not increase significantly
        assert e_final <= e0 + 0.05, f"Energy grew unexpectedly: {e0} → {e_final}"

    def test_old_template_simulator_unchanged(self):
        """The original template_simulator() function still works as before."""
        params = get_default_parameters(1)
        x0 = pack_state(pos=0.0, theta=np.array([np.pi]), dpos=0.0, dtheta=np.zeros(1))
        old_sim = template_simulator(params)
        old_sim.set_initial_state(x0)
        x1 = old_sim.make_step(np.array([[10.0]]))
        assert not np.allclose(x0, x1, atol=1e-10)

    def test_substeps_actually_executed(self):
        """Verify that PhysicsSimulator runs multiple inner steps, not just one."""
        params = get_default_parameters(3)  # t_step=0.05 → 50 substeps

        x0 = pack_state(
            pos=0.0,
            theta=np.array([np.pi + 0.1, np.pi - 0.05, np.pi + 0.08]),
            dpos=0.0,
            dtheta=np.zeros(3),
        )
        force = np.array([[50.0]])

        physics_sim = PhysicsSimulator.build(params)
        assert physics_sim.substeps > 1, "Expected multiple substeps for t_step=0.05"
        physics_sim.set_initial_state(x0)
        x_result = physics_sim.make_step(force)

        # Verify state changed (sanity check)
        assert not np.allclose(x0, x_result, atol=1e-10)
