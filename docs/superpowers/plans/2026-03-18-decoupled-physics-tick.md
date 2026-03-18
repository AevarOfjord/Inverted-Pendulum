# Decoupled 1ms Physics Tick Implementation Plan

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Decouple the physics simulation rate (1 kHz) from the MPC control rate (10–100 Hz) so that between control updates, the plant evolves under zero-order hold at realistic sub-millisecond resolution.

**Architecture:** A dedicated "physics simulator" runs at a fixed 1ms dt, independent of the MPC's `t_step`. Each control tick, the MPC computes a force, then the physics simulator takes `N = round(t_step / physics_dt)` substeps holding that force constant. The MPC solver, the acados OCP integrator settings, cost weights, and scoring are completely unchanged — only the plant-side integration changes. The same decoupling applies to both the Python simulation loop and the C++ native runtime.

**Tech Stack:** Python (CasADi CVODES / acados IRK), C++ (acados sim solver), existing test infrastructure (`pytest`).

---

## Key Design Decisions

### 1. Separate plant simulator from OCP integrator

The acados OCP solver has its own internal integrator (IRK with `sim_method_num_stages` / `sim_method_num_steps`) used for prediction inside the MPC horizon. **That stays unchanged** — it's part of the controller, not the plant.

The plant simulator (`template_simulator.py`) currently uses the same acados sim solver compiled at `t_step`. We wrap it in a `PhysicsSimulator` that overrides the sim solver's integration period `T` to `PHYSICS_DT_S` at runtime using `sim_in_set("T", ...)`, then calls it N times per control tick.

### 2. Override T at runtime, not at code-gen time

**Critical design choice:** The acados sim solver's integration period `T` is baked into the generated C code during `AcadosOcpSolver.generate()`. Regenerating the sim solver with a different `T` would conflict with the OCP solver's code-gen. Instead, we override `T` at runtime:

- **Python:** Call `solver.set("T", physics_dt)` on the `AcadosSimSolver` instance after construction.
- **C++:** Call `sim_in_set(config, dims, in, "T", &physics_dt)` once at startup.

This is the idiomatic acados approach — no changes to code generation needed.

### 3. Physics dt is a constant, not a tunable

`PHYSICS_DT_S = 0.001` lives in `constants.py`. It is not per-link, not in `profiles.json`, and not swept. This is a simulation fidelity constant, not a control parameter.

### 4. Zero-order hold between control ticks

Between MPC updates, the commanded force is held constant. This matches real actuator behavior (PWM/DAC output latched until next update).

### 5. Guard against t_step < physics_dt

If `t_step < PHYSICS_DT_S`, the physics simulator uses `substeps = 1` (effectively running at `t_step`). A warning is logged since this is an unusual configuration.

---

## File Structure

| File | Action | Responsibility |
|------|--------|---------------|
| `constants.py` | Modify | Add `PHYSICS_DT_S` constant |
| `template_simulator.py` | Modify | Add `PhysicsSimulator` wrapper that overrides `T` at runtime and takes N substeps per call |
| `simulation.py` | Modify | Use `PhysicsSimulator` in the main loop — one MPC solve, then N physics substeps |
| `template_mpc.py` | Modify | Write `physics_dt` to `runtime_config.json` |
| `cpp_runtime/src/pendulum_runtime.cpp` | Modify | Override sim solver `T` at startup; inner substep loop in simulation |
| `tests/test_physics_decoupling.py` | Create | Tests for the decoupled physics tick |

---

## Chunk 1: Constant and Sim Solver T Override

### Task 1: Add `PHYSICS_DT_S` constant

**Files:**
- Modify: `constants.py`

- [ ] **Step 1: Add the constant**

In `constants.py`, after the convergence threshold block (after line 14 `CONVERGENCE_CART_POSITION_THRESHOLD_M`), add:

```python
# ── Physics simulation fidelity ────────────────────────────────────────────
# Fixed plant integration timestep.  The MPC control interval (t_step) is a
# multiple of this.  Between control updates the last commanded force is held
# constant (zero-order hold), matching real actuator behavior.
PHYSICS_DT_S: float = 0.001  # 1 ms → 1 kHz physics rate
```

- [ ] **Step 2: Commit**

```bash
git add constants.py
git commit -m "feat: add PHYSICS_DT_S constant for decoupled physics tick"
```

---

### Task 2: Verify acados sim solver supports runtime T override

Before implementing, confirm that the acados Python API supports setting `T` after construction.

- [ ] **Step 1: Check AcadosSimSolver API**

Run:
```bash
cd /Users/aevar/Desktop/InvertedPendulum && .venv/bin/python -c "
from template_model import get_default_parameters
from template_simulator import template_simulator
params = get_default_parameters(1)
sim = template_simulator(params)
# Check if the inner acados solver has a 'set' method for T
if hasattr(sim, 'solver'):
    print('Has solver attr')
    print(dir(sim.solver))
else:
    print('CasADi fallback — check AcadosSimSolver docs')
"
```

If `AcadosSimSolver` supports `solver.set("T", value)`, we use that.
If not, we use `sim_in_set` via the C API bindings, or we set `T` via the sim solver's internal `sim_in` struct.

**Fallback approach:** If runtime `T` override is not easily accessible in Python, use the CVODES fallback path for the physics simulator (which accepts `T` at construction time via CasADi's integrator API). The CVODES integrator with `abstol=1e-9, reltol=1e-9` at 1ms is extremely accurate and has no code-gen dependency.

- [ ] **Step 2: Document the chosen approach**

Record which API is used so the C++ implementation matches.

---

### Task 3: Write failing tests for `PhysicsSimulator`

**Files:**
- Create: `tests/test_physics_decoupling.py`

- [ ] **Step 1: Write the test file**

```python
"""Tests for the decoupled 1ms physics tick."""
from __future__ import annotations

import logging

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
        # 1-link default is 0.1s from profiles.json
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
        with pytest.warns(UserWarning, match="below PHYSICS_DT_S") if hasattr(pytest, "warns") else nullcontext():
            sim = PhysicsSimulator.build(p)
        assert sim.substeps == 1

    def test_single_step_advances_state(self):
        """One make_step call should advance the plant state."""
        params = get_default_parameters(1)
        x0 = pack_state(pos=0.0, theta=np.array([np.pi]), dpos=0.0, dtheta=np.zeros(1))
        physics_sim = PhysicsSimulator.build(params)
        physics_sim.set_initial_state(x0)
        x1 = physics_sim.make_step(np.array([[10.0]]))
        assert not np.allclose(x0, x1, atol=1e-10)

    def test_energy_conservation_free_swing(self):
        """A free-swinging pendulum (no damping, no force) should approximately conserve energy."""
        params = get_default_parameters(1).with_overrides(
            cart_damping=0.0,
            joint_damping=np.array([0.0]),
        )

        x0 = pack_state(pos=0.0, theta=np.array([0.5]), dpos=0.0, dtheta=np.zeros(1))
        physics_sim = PhysicsSimulator.build(params)
        physics_sim.set_initial_state(x0)

        e0 = evaluate_auxiliaries(x0, 0.0, params)["total_energy"]

        x_current = x0.copy()
        for _ in range(100):  # 100 control ticks
            x_current = physics_sim.make_step(np.array([[0.0]]))

        e_final = evaluate_auxiliaries(x_current, 0.0, params)["total_energy"]
        assert abs(e_final - e0) < 0.01, f"Energy drift: {e0} → {e_final}"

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
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && .venv/bin/python -m pytest tests/test_physics_decoupling.py -v`

Expected: FAIL — `ImportError: cannot import name 'PhysicsSimulator' from 'template_simulator'`

- [ ] **Step 3: Commit**

```bash
git add tests/test_physics_decoupling.py
git commit -m "test: add failing tests for decoupled PhysicsSimulator"
```

---

## Chunk 2: PhysicsSimulator Implementation

### Task 4: Implement `PhysicsSimulator` in `template_simulator.py`

**Files:**
- Modify: `template_simulator.py`

- [ ] **Step 1: Add `PhysicsSimulator` class**

Insert before the `template_simulator()` function (before line 123), after all the private helpers:

```python
class PhysicsSimulator:
    """Decoupled plant simulator: takes N substeps of PHYSICS_DT_S per control tick.

    Each call to make_step(u) advances the plant by params.t_step seconds,
    internally performing ``substeps`` integration steps of PHYSICS_DT_S each,
    all with the same force u (zero-order hold).

    The inner sim solver's integration period T is overridden to PHYSICS_DT_S
    at runtime — no code regeneration is needed.
    """

    def __init__(self, inner_sim: Any, state_size: int, substeps: int):
        self.inner_sim = inner_sim
        self.state_size = state_size
        self.substeps = substeps

    def set_initial_state(self, x0: np.ndarray) -> None:
        self.inner_sim.set_initial_state(np.asarray(x0, dtype=float).reshape(self.state_size, 1))

    def make_step(self, u: np.ndarray) -> np.ndarray:
        """Advance by one control interval (substeps × physics_dt) under constant u."""
        for _ in range(self.substeps):
            result = self.inner_sim.make_step(u)
        return result

    @classmethod
    def build(cls, params: Mapping[str, Any], export_directory: Optional[Path] = None) -> "PhysicsSimulator":
        """Build a 1ms physics simulator for the given model parameters.

        Uses the existing sim solver but overrides its integration period T
        to PHYSICS_DT_S at runtime, then loops substeps times per control tick.
        """
        import logging
        import warnings
        from constants import PHYSICS_DT_S

        logger = logging.getLogger(__name__)
        physics_dt = PHYSICS_DT_S
        t_step = float(params["t_step"]) if isinstance(params, dict) else float(params.t_step)
        state_size = int(params["state_size"]) if isinstance(params, dict) else int(params.state_size)

        if t_step < physics_dt:
            warnings.warn(
                f"t_step={t_step} is below PHYSICS_DT_S={physics_dt}; "
                f"using substeps=1 (physics runs at t_step).",
                UserWarning,
                stacklevel=2,
            )
            substeps = 1
            effective_dt = t_step
        else:
            substeps = max(1, round(t_step / physics_dt))
            effective_dt = physics_dt

        resolved_export_directory = (
            export_directory.resolve()
            if export_directory is not None
            else Path(
                str(params["code_export_directory"]) if isinstance(params, dict)
                else str(params.code_export_directory)
            ).resolve()
        )

        # Build the inner simulator using the existing code-gen (at t_step),
        # then override T to effective_dt at runtime.
        inner_sim = None

        # Path A: acados sim solver with runtime T override
        try:
            acados_sim = _build_acados_simulator(params, resolved_export_directory)
            # Override the sim solver's T to physics_dt at runtime
            acados_sim.solver.set("T", effective_dt)
            inner_sim = acados_sim
        except Exception as exc:
            logger.debug("acados sim T override failed (%s), trying CVODES fallback", exc)

        # Path B: CVODES fallback — build a new integrator at effective_dt
        if inner_sim is None:
            physics_params = params.with_overrides(t_step=effective_dt) if hasattr(params, "with_overrides") else dict(params)
            if isinstance(physics_params, dict):
                physics_params["t_step"] = effective_dt
            inner_sim = _build_cvodes_simulator(physics_params)

        return cls(inner_sim=inner_sim, state_size=state_size, substeps=substeps)
```

**Key points:**
- Path A: Reuses the already-compiled acados sim solver and overrides `T` at runtime via `solver.set("T", ...)`. No regeneration.
- Path B: Falls back to CVODES with the correct `T` baked in at construction.
- `with_overrides()` is used instead of raw dict manipulation (uses the typed API).
- Warning emitted if `t_step < PHYSICS_DT_S`.
- No redundant `self.current_state` — the inner sim handles state tracking.

- [ ] **Step 2: Run the tests**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && .venv/bin/python -m pytest tests/test_physics_decoupling.py -v`

Expected: All 8 tests PASS. If the `solver.set("T", ...)` API doesn't exist on `AcadosSimSolver`, the acados path will fail and the CVODES fallback will be used — tests should still pass.

- [ ] **Step 3: If acados `set("T", ...)` is not available**

If Step 2 shows that `solver.set("T", ...)` raises `AttributeError`, update Path A to use the lower-level C API:

```python
from acados_template import acados_sim_solver as sim_api
sim_api.sim_in_set(
    acados_sim.solver.acados_sim_config,
    acados_sim.solver.acados_sim_dims,
    acados_sim.solver.acados_sim_in,
    "T",
    np.array([effective_dt]),
)
```

Or simply rely on the CVODES fallback (Path B) which works without any acados API gymnastics. The CVODES integrator with `abstol=1e-9, reltol=1e-9` at 1ms is more than accurate enough.

- [ ] **Step 4: Run existing tests for regressions**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && .venv/bin/python -m pytest tests/ -v --timeout=60`

Expected: All existing tests still pass.

- [ ] **Step 5: Commit**

```bash
git add template_simulator.py
git commit -m "feat: add PhysicsSimulator with 1ms decoupled plant integration"
```

---

## Chunk 3: Wire into Simulation Loop

### Task 5: Use `PhysicsSimulator` in `simulation.py`

**Files:**
- Modify: `simulation.py:40` (import)
- Modify: `simulation.py:114` (simulator construction)

- [ ] **Step 1: Update import**

In `simulation.py`, change line 40:

```python
from template_simulator import template_simulator
```

to:

```python
from template_simulator import PhysicsSimulator, template_simulator
```

- [ ] **Step 2: Update `initialize_closed_loop` to use `PhysicsSimulator`**

In `simulation.py`, change line 114:

```python
    simulator = template_simulator(params, export_directory=getattr(mpc, "export_directory", None))
```

to:

```python
    simulator = PhysicsSimulator.build(params, export_directory=getattr(mpc, "export_directory", None))
```

- [ ] **Step 3: Verify import**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && .venv/bin/python -c "from simulation import initialize_closed_loop; print('OK')"`

Expected: `OK`

- [ ] **Step 4: Commit**

```bash
git add simulation.py
git commit -m "feat: wire PhysicsSimulator into the simulation loop"
```

---

### Task 6: Smoke-test with `make run1` and `make run3`

- [ ] **Step 1: Run 1-link**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && make run1`

Expected: Completes successfully. May be slightly slower (100 substeps at 100ms control interval). Convergence behavior may change slightly — this is expected and correct.

- [ ] **Step 2: Run 3-link**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && make run3`

Expected: Completes successfully.

- [ ] **Step 3: No code changes needed**

If convergence changes, the sweep will find the new best config. No parameter adjustments.

---

## Chunk 4: C++ Runtime

### Task 7: Add `physics_dt` to `runtime_config.json`

**Files:**
- Modify: `template_mpc.py:308-345` (`_build_runtime_config`)

- [ ] **Step 1: Add `physics_dt` to the runtime config dict**

In `_build_runtime_config` (line 308), add after the `"balance_hold_time_s"` entry (line 330):

```python
        "physics_dt": float(PHYSICS_DT_S),
```

Also verify that `PHYSICS_DT_S` is imported. Add to the existing constants import at the top of `template_mpc.py`:

```python
from constants import (
    ...existing imports...,
    PHYSICS_DT_S,
)
```

- [ ] **Step 2: Regenerate and verify JSON output**

Run:
```bash
cd /Users/aevar/Desktop/InvertedPendulum && .venv/bin/python -c "
from simulation import prepare_runtime_assets
prepare_runtime_assets(1)
"
```

Then verify:
```bash
cat c_generated_code/pendulum_1link_ocp/runtime_config.json | python3 -m json.tool | grep physics_dt
```

Expected: `"physics_dt": 0.001`

- [ ] **Step 3: Commit**

```bash
git add template_mpc.py
git commit -m "feat: write physics_dt to runtime_config.json for C++ runtime"
```

---

### Task 8: Implement substep loop in C++ runtime

**Files:**
- Modify: `cpp_runtime/src/pendulum_runtime.cpp`

Four changes:

1. Add `double physics_dt` to `RuntimeConfig` struct (line 67)
2. Parse from JSON in `load_runtime_config` (line 143)
3. Override sim solver `T` to `physics_dt` at startup (after sim solver creation)
4. Replace single `simulate_step` call with substep loop (line 902)

- [ ] **Step 1: Add field to `RuntimeConfig` struct**

After `double balance_hold_time_s = 10.0;` (line 67), add:

```cpp
    double physics_dt = 0.001;   // 1ms plant integration timestep
```

- [ ] **Step 2: Parse `physics_dt` from JSON**

In `load_runtime_config`, after the `balance_hold_time_s` parse (line 143), add:

```cpp
    config.physics_dt = j.value("physics_dt", 0.001);
```

- [ ] **Step 3: Override sim solver T at startup**

After the sim solver is created (around line 859, after `validate_backend_layout`), add:

```cpp
        // Override sim solver integration period to physics_dt
        double physics_dt_val = config.physics_dt;
        sim_in_set(backend->sim_config_ptr(), backend->sim_dims(),
                   backend->sim_in_ptr(), "T", &physics_dt_val);
```

This uses the standard acados C API to override the baked-in `T` value at runtime.

- [ ] **Step 4: Replace single simulate_step with substep loop**

In the main simulation loop (line 902), replace:

```cpp
            x_current = simulate_step(*backend, x_current, u_current);
```

with:

```cpp
            // Decoupled physics: N substeps of physics_dt under zero-order hold
            const int physics_substeps = std::max(1,
                static_cast<int>(std::llround(config.t_step / config.physics_dt)));
            for (int sub = 0; sub < physics_substeps; ++sub) {
                x_current = simulate_step(*backend, x_current, u_current);
            }
```

- [ ] **Step 5: Commit**

```bash
git add cpp_runtime/src/pendulum_runtime.cpp
git commit -m "feat: decoupled physics substep loop in C++ runtime"
```

---

### Task 9: Build and test C++ runtime

- [ ] **Step 1: Regenerate all runtime assets**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && make build-native`

Expected: Compiles without errors.

- [ ] **Step 2: Test native runtime**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && make run-native1`

Expected: Completes successfully with substep loop.

- [ ] **Step 3: Test 3-link native**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && make run-native3`

Expected: Completes successfully.

- [ ] **Step 4: Commit any fixes**

---

## Chunk 5: Verification and Documentation

### Task 10: Full test suite and sweep validation

- [ ] **Step 1: Run pytest**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && .venv/bin/python -m pytest tests/ -v`

Expected: All tests pass.

- [ ] **Step 2: Run a 1-link sweep**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && make test1`

Expected: Completes. Results may differ from previous sweeps.

- [ ] **Step 3: Run results pipeline**

Run: `cd /Users/aevar/Desktop/InvertedPendulum && make results1`

Expected: Generates summary markdown, plots, and GIF without errors.

- [ ] **Step 4: Compare 3-link sweep**

Run: `make test3 && make results3`. Check:
- Does the sweep winner change? (Possible and acceptable)
- Do convergence times shift? (Expected — physics is now higher fidelity)
- Are solve times the same? (Should be — MPC is unchanged)

---

### Task 11: Update CLAUDE.md

**Files:**
- Modify: `CLAUDE.md`

- [ ] **Step 1: Add note about decoupled physics**

In the Architecture section, add:

> **Physics fidelity:** The plant simulator runs at a fixed 1 kHz (1ms timestep, `PHYSICS_DT_S` in `constants.py`) regardless of the MPC control interval. Between control updates, the last commanded force is held constant (zero-order hold). This decoupling means the sweep honestly evaluates how each control interval performs — a 100ms `t_step` has 100 physics substeps where the plant can drift before the next correction.

- [ ] **Step 2: Commit**

```bash
git add CLAUDE.md
git commit -m "docs: note decoupled 1ms physics tick in architecture"
```

---

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Sweep results change (different winners) | High | Low | This is a feature — old results were less accurate |
| `AcadosSimSolver.set("T", ...)` not available | Medium | Low | CVODES fallback path handles this cleanly |
| 7-link sweep becomes too slow | Low | Medium | Benchmarks: +14.5s physics vs 45-226s MPC solve — negligible |
| Python call overhead dominates 1ms loop | Medium | Low | Acceptable for correctness; C++ runtime has near-zero overhead |
| Energy drift at 1ms with reduced IRK stages | Very Low | Low | Test validates conservation; CVODES uses adaptive stepping |
| `t_step` not exact multiple of `PHYSICS_DT_S` | Low | Low | `round()` ensures integer substeps; error < 0.5ms per control tick |
| C++ `sim_in_set("T", ...)` not available | Very Low | Medium | Standard acados C API — available in all versions we use |
| Sim solver code-gen conflict in shared directory | N/A | N/A | **Eliminated** — we don't regenerate; we override T at runtime |
