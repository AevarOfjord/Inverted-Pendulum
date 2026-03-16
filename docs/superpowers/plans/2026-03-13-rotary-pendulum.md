# Rotary (Furuta) Pendulum Implementation Plan

> Historical planning document. This file is preserved as an implementation snapshot, not as the current source of truth for workflow commands or repo structure. For the live Furuta workflow, use `rotary_pendulum/README.md` and `rotary_pendulum/Makefile`.

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a self-contained Furuta (rotary) pendulum MPC swing-up and balance controller inside `rotary_pendulum/`, structured identically to the parent cart-pendulum project so it can be extracted as a standalone GitHub repo later.

**Architecture:** The subfolder mirrors the parent project's four-file structure (`model`, `mpc`, `simulator`, `main`) with a new 3D Lagrangian dynamics model replacing the planar cart model, the same acados/CasADi/C++ toolchain, and the full sweep infrastructure (`make test` / `make test-results`). The subfolder shares the parent's `acados/` submodule via a relative path rather than duplicating it.

**Tech Stack:** Python 3.9+, CasADi (symbolic dynamics), acados (OCP solver, SQP_RTI), HPIPM (QP backend), C++17 (runtime loop), CMake 3.16+, Matplotlib/Pillow (plotting/animation).

---

## File Map

### Files to create

| Path | Responsibility |
|---|---|
| `rotary_pendulum/model.py` | 3D Furuta dynamics, state/parameter definitions, CasADi symbolic model |
| `rotary_pendulum/mpc.py` | OCP setup, solver profile, cache logic, runtime config writer |
| `rotary_pendulum/simulator.py` | CasADi integrator wrapper (thin, mirrors parent) |
| `rotary_pendulum/main.py` | CLI, simulation loop, plotting, animation, sweep infrastructure |
| `rotary_pendulum/cpp_runtime/src/furuta_runtime.cpp` | C++ real-time simulation loop |
| `rotary_pendulum/cpp_runtime/CMakeLists.txt` | CMake build for C++ runtime |
| `rotary_pendulum/Makefile` | `install`, `build-native`, `run`, `test`, `test-results` targets |
| `rotary_pendulum/requirements.txt` | Python dependencies (same as parent) |
| `rotary_pendulum/README.md` | Standalone project README |
| `rotary_pendulum/.gitignore` | Ignores generated code, build dirs, venv, data/tests |

### Files NOT created

- No `acados/` copy — use `../acados` via relative path
- No separate `docs/` yet — parent docs cover the shared concepts

---

## Chunk 1: Project Skeleton and Dynamics Model

### Task 1: Create the folder skeleton

**Files:**
- Create: `rotary_pendulum/` (directory)
- Create: `rotary_pendulum/.gitignore`
- Create: `rotary_pendulum/requirements.txt`

- [ ] **Step 1: Create directory and .gitignore**

```bash
mkdir -p rotary_pendulum/cpp_runtime/src
mkdir -p rotary_pendulum/data
```

Create `rotary_pendulum/.gitignore`:
```
.venv/
__pycache__/
*.pyc
*.o
*.so
*.dylib
*.dll
c_generated_code/
cpp_runtime/build/
data/tests/
.mplconfig/
.cache/
.DS_Store
firebase-debug.log
*.log
```

- [ ] **Step 2: Create requirements.txt**

```
acados_template
casadi
numpy
matplotlib
pillow
```

- [ ] **Step 3: Commit skeleton**

```bash
git add rotary_pendulum/
git commit -m "feat(rotary): add project skeleton"
```

---

### Task 2: Furuta dynamics model — `rotary_pendulum/model.py`

This is the most important task. The Furuta pendulum has:
- **Arm** (link 0): horizontal rotating arm driven by motor torque τ. Arm angle `φ` measured from a fixed reference in the horizontal plane. Arm length `L₀`, mass `m₀` (treated as uniform rod).
- **Pendulum** (link 1): vertical rod attached to the tip of the arm by a revolute joint. Pendulum angle `θ` measured from the **upright vertical** (θ=0 upright, θ=π hanging). Pendulum length `L₁`, mass `m₁`.

**State vector:** `x = [φ, θ, dφ, dθ]` (4D)

**Input:** `u = [τ]` — torque applied to the arm (N·m)

**Lagrangian derivation (3D):**

The pendulum tip position in world frame:
```
arm_tip = [L₀ cos(φ), L₀ sin(φ), 0]
pendulum_com = arm_tip + (L₁/2) * [sin(θ)cos(φ), sin(θ)sin(φ), cos(θ)]
```

Note: `cos(θ)` is the vertical component because θ=0 is upright (vertical).

The velocity of the pendulum CoM involves both `dφ` and `dθ` — this is where the Coriolis coupling enters.

**Files:**
- Create: `rotary_pendulum/model.py`

- [ ] **Step 1: Write the symbolic model function**

```python
from __future__ import annotations

import os
import ctypes
from pathlib import Path
from typing import Any, Dict, Tuple

import casadi as ca
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent
PARENT_ROOT = PROJECT_ROOT.parent
LOCAL_ACADOS_ROOT = PARENT_ROOT / "acados"
LOCAL_ACADOS_LIB = LOCAL_ACADOS_ROOT / "lib"
LOCAL_ACADOS_INTERFACE = LOCAL_ACADOS_ROOT / "interfaces" / "acados_template" / "acados_template"


def _prepend_env_path(name: str, value: Path) -> None:
    if not value.exists():
        return
    current = [e for e in os.environ.get(name, "").split(os.pathsep) if e]
    s = str(value)
    if s not in current:
        os.environ[name] = os.pathsep.join([s, *current]) if current else s


def _configure_acados_environment() -> None:
    if not LOCAL_ACADOS_ROOT.exists():
        return
    os.environ["ACADOS_SOURCE_DIR"] = str(LOCAL_ACADOS_ROOT)
    os.environ.setdefault("ACADOS_PYTHON_INTERFACE_PATH", str(LOCAL_ACADOS_INTERFACE))
    _prepend_env_path("DYLD_LIBRARY_PATH", LOCAL_ACADOS_LIB)
    _prepend_env_path("LD_LIBRARY_PATH", LOCAL_ACADOS_LIB)
    for lib in ("libblasfeo.dylib", "libhpipm.dylib", "libqpOASES_e.dylib", "libacados.dylib"):
        p = LOCAL_ACADOS_LIB / lib
        if p.exists():
            try:
                ctypes.CDLL(str(p))
            except OSError:
                pass


_configure_acados_environment()

try:
    from acados_template import AcadosModel
except ImportError:
    AcadosModel = None


# Physical parameters
ARM_LENGTH   = 0.15   # m  — rotating arm length
ARM_MASS     = 0.10   # kg — arm mass (treated as uniform rod)
LINK_LENGTH  = 0.30   # m  — pendulum link length
LINK_MASS    = 0.10   # kg — pendulum link mass
ARM_INERTIA  = ARM_MASS  * ARM_LENGTH**2  / 3.0   # rod about pivot end
LINK_INERTIA = LINK_MASS * LINK_LENGTH**2 / 12.0  # rod about CoM
GRAVITY      = 9.81   # m/s²
ARM_DAMPING  = 0.005  # N·m·s/rad
LINK_DAMPING = 0.002  # N·m·s/rad
TORQUE_LIMIT = 3.0    # N·m
ARM_VEL_LIMIT  = 20.0 # rad/s
LINK_VEL_LIMIT = 30.0 # rad/s
MASS_REG = 1e-9       # mass matrix regularisation


def get_state_size() -> int:
    return 4


def get_default_parameters() -> Dict[str, Any]:
    return {
        "arm_length":   ARM_LENGTH,
        "arm_mass":     ARM_MASS,
        "arm_inertia":  ARM_INERTIA,
        "link_length":  LINK_LENGTH,
        "link_mass":    LINK_MASS,
        "link_inertia": LINK_INERTIA,
        "g":            GRAVITY,
        "arm_damping":  ARM_DAMPING,
        "link_damping": LINK_DAMPING,
        "torque_limit": TORQUE_LIMIT,
        "arm_vel_limit":  ARM_VEL_LIMIT,
        "link_vel_limit": LINK_VEL_LIMIT,
        "t_step":  0.05,
        "n_horizon": 30,
        "simulation_steps": 300,
        "balance_hold_time_s": 5.0,
        "input_regularization": 1e-3,
        "sim_method_num_stages": 4,
        "sim_method_num_steps":  4,
        # Cost weights
        "w_energy_stage":          10.0,
        "w_upright_stage":          3.0,
        "w_angular_velocity_stage": 0.05,
        "w_arm_velocity_stage":     0.02,
        "w_energy_terminal":        5.0,
        "w_upright_terminal":      30.0,
        "w_angular_velocity_terminal": 1.0,
        "w_arm_velocity_terminal":     0.5,
        # Labels
        "system_label": "Furuta (Rotary Inverted) Pendulum",
        "gif_filename": "furuta_pendulum.gif",
        # Derived
        "state_size": get_state_size(),
        "code_export_directory": "c_generated_code/furuta_ocp",
        "acados_source_dir": str(LOCAL_ACADOS_ROOT),
        "acados_lib_path":   str(LOCAL_ACADOS_LIB),
        "acados_include_path": str(LOCAL_ACADOS_ROOT / "include"),
    }


def _upright_potential_energy(params: Dict[str, Any]) -> float:
    """Potential energy when pendulum is upright (θ=0)."""
    # Arm CoM is at half arm length horizontally — constant height, zero PE contribution relative to hanging
    # Pendulum CoM is at arm_tip + (link_length/2) * [0, 0, 1] when θ=0 (upright)
    return float(params["link_mass"] * params["g"] * params["link_length"] / 2.0)


def _hanging_potential_energy(params: Dict[str, Any]) -> float:
    """Potential energy when pendulum hangs down (θ=π)."""
    return float(-params["link_mass"] * params["g"] * params["link_length"] / 2.0)


def build_symbolic_model(params: Dict[str, Any] = None) -> Dict[str, Any]:
    """Build 3D Furuta pendulum dynamics using CasADi symbolic differentiation."""
    p = get_default_parameters()
    if params is not None:
        p.update(params)

    # State and input symbols
    phi   = ca.SX.sym("phi")    # arm angle (horizontal plane)
    theta = ca.SX.sym("theta")  # pendulum angle from upright vertical
    dphi  = ca.SX.sym("dphi")   # arm angular velocity
    dtheta = ca.SX.sym("dtheta")# pendulum angular velocity
    x    = ca.vertcat(phi, theta, dphi, dtheta)
    xdot = ca.SX.sym("xdot", 4, 1)
    tau  = ca.SX.sym("tau")     # motor torque
    u    = ca.vertcat(tau)

    L0  = float(p["arm_length"])
    L1  = float(p["link_length"])
    m0  = float(p["arm_mass"])
    m1  = float(p["link_mass"])
    I0  = float(p["arm_inertia"])
    I1  = float(p["link_inertia"])
    g   = float(p["g"])
    b0  = float(p["arm_damping"])
    b1  = float(p["link_damping"])

    # Arm CoM position (horizontal, at L0/2 along arm)
    arm_com = ca.vertcat(
        (L0 / 2.0) * ca.cos(phi),
        (L0 / 2.0) * ca.sin(phi),
        0.0,
    )

    # Arm tip position
    arm_tip = ca.vertcat(L0 * ca.cos(phi), L0 * ca.sin(phi), 0.0)

    # Pendulum CoM position (3D)
    # θ=0 → upright (+z), θ=π → hanging (-z)
    pend_com = arm_tip + (L1 / 2.0) * ca.vertcat(
        ca.sin(theta) * ca.cos(phi),
        ca.sin(theta) * ca.sin(phi),
        ca.cos(theta),
    )

    # Generalised coordinates and velocities
    q  = ca.vertcat(phi, theta)
    dq = ca.vertcat(dphi, dtheta)

    # Kinetic energy via Jacobian method
    v_arm_com  = ca.jacobian(arm_com,  q) @ dq
    v_pend_com = ca.jacobian(pend_com, q) @ dq

    T_arm  = 0.5 * m0 * ca.dot(v_arm_com, v_arm_com)  + 0.5 * I0 * dphi**2
    T_pend = 0.5 * m1 * ca.dot(v_pend_com, v_pend_com) + 0.5 * I1 * dtheta**2
    T = T_arm + T_pend

    # Potential energy (arm CoM is always at z=0, only pendulum CoM has height)
    V = m1 * g * pend_com[2]

    # Lagrangian
    L = T - V

    # Euler-Lagrange: M(q) ddq = Q - C(q,dq)
    dL_ddq = ca.gradient(L, dq)
    dL_dq  = ca.gradient(L, q)
    M = ca.jacobian(dL_ddq, dq)
    C = ca.jacobian(dL_ddq, q) @ dq - dL_dq

    # Generalised forces: [tau - arm_damping*dphi, -link_damping*dtheta]
    Q = ca.vertcat(tau - b0 * dphi, -b1 * dtheta)

    # Solve for accelerations with regularisation
    M_reg = M + float(p.get("mass_matrix_regularization", MASS_REG)) * ca.SX.eye(2)
    ddq = ca.solve(M_reg, Q - C)

    # Explicit ODE: xdot = [dphi, dtheta, ddphi, ddtheta]
    f_expl = ca.vertcat(dphi, dtheta, ddq[0], ddq[1])
    f_impl = xdot - f_expl

    # Energy terms for cost
    E_up = _upright_potential_energy(p)
    E_hang = _hanging_potential_energy(p)
    energy_scale = max(abs(E_up - E_hang), 1.0)
    total_energy = T + V
    energy_error = total_energy - E_up

    upright_cost = 1.0 - ca.cos(theta)   # 0 when upright, 2 when hanging
    angular_vel_cost = dtheta**2
    arm_vel_cost = dphi**2

    # NLS residuals (for Gauss-Newton Hessian approximation)
    stage_residual = ca.vertcat(
        ca.sqrt(float(p["w_energy_stage"]))          * energy_error / energy_scale,
        ca.sqrt(2.0 * float(p["w_upright_stage"]))   * ca.sin(theta / 2.0),
        ca.sqrt(float(p["w_angular_velocity_stage"])) * dtheta,
        ca.sqrt(float(p["w_arm_velocity_stage"]))     * dphi,
        ca.sqrt(float(p["input_regularization"]))     * tau,
    )
    terminal_residual = ca.vertcat(
        ca.sqrt(float(p["w_energy_terminal"]))             * energy_error / energy_scale,
        ca.sqrt(2.0 * float(p["w_upright_terminal"]))      * ca.sin(theta / 2.0),
        ca.sqrt(float(p["w_angular_velocity_terminal"]))   * dtheta,
        ca.sqrt(float(p["w_arm_velocity_terminal"]))       * dphi,
    )

    return {
        "params":            p,
        "x":                 x,
        "u":                 u,
        "xdot":              xdot,
        "f_expl":            f_expl,
        "f_impl":            f_impl,
        "stage_residual":    stage_residual,
        "terminal_residual": terminal_residual,
        "energy_error":      energy_error,
        "upright_cost":      upright_cost,
        "angular_vel_cost":  angular_vel_cost,
        "arm_vel_cost":      arm_vel_cost,
        "total_energy":      total_energy,
        "energy_scale":      energy_scale,
        "E_up":              E_up,
    }


def template_model(params: Dict[str, Any] = None):
    """Build an acados-compatible AcadosModel for the Furuta pendulum."""
    if AcadosModel is None:
        raise ImportError("acados_template is not installed.")
    sym = build_symbolic_model(params)
    model = AcadosModel()
    model.name = "furuta_pendulum"
    model.x    = sym["x"]
    model.xdot = sym["xdot"]
    model.u    = sym["u"]
    model.f_expl_expr = sym["f_expl"]
    model.f_impl_expr = sym["f_impl"]
    model.cost_y_expr   = sym["stage_residual"]
    model.cost_y_expr_e = sym["terminal_residual"]
    return model


def pack_state(phi: float, theta: float, dphi: float, dtheta: float) -> np.ndarray:
    return np.array([phi, theta, dphi, dtheta], dtype=float).reshape(4, 1)


def unpack_state(state: np.ndarray) -> Tuple[float, float, float, float]:
    s = np.asarray(state, dtype=float).reshape(-1)
    return float(s[0]), float(s[1]), float(s[2]), float(s[3])


def compute_arm_tip(phi: float, params: Dict[str, Any]) -> np.ndarray:
    """Return arm tip position [x, y, z] for animation."""
    L0 = float(params["arm_length"])
    return np.array([L0 * np.cos(phi), L0 * np.sin(phi), 0.0])


def compute_pendulum_tip(phi: float, theta: float, params: Dict[str, Any]) -> np.ndarray:
    """Return pendulum tip position [x, y, z] for animation."""
    tip = compute_arm_tip(phi, params)
    L1 = float(params["link_length"])
    tip += L1 * np.array([np.sin(theta) * np.cos(phi),
                           np.sin(theta) * np.sin(phi),
                           np.cos(theta)])
    return tip
```

- [ ] **Step 2: Verify the model builds without error**

```bash
cd rotary_pendulum
python3 -c "
import sys; sys.path.insert(0, '.')
from model import build_symbolic_model
sym = build_symbolic_model()
print('State dim:', sym['x'].shape)
print('f_expl dim:', sym['f_expl'].shape)
print('stage_residual dim:', sym['stage_residual'].shape)
print('terminal_residual dim:', sym['terminal_residual'].shape)
print('E_up:', sym['E_up'])
print('OK')
"
```

Expected output:
```
State dim: (4, 1)
f_expl dim: (4, 1)
stage_residual dim: (5, 1)
terminal_residual dim: (4, 1)
E_up: 0.147...
OK
```

- [ ] **Step 3: Commit model**

```bash
git add rotary_pendulum/model.py
git commit -m "feat(rotary): add 3D Furuta Lagrangian dynamics model"
```

---

## Chunk 2: MPC Setup and Simulator

### Task 3: OCP solver setup — `rotary_pendulum/mpc.py`

SQP_RTI is used for the Furuta pendulum (single link, dynamics complexity comparable to 1-link cart). The OCP has:
- 4D state with arm velocity and link velocity bounds
- No position constraints (arm is unbounded)
- Torque input constraint: `[-torque_limit, torque_limit]`

**Files:**
- Create: `rotary_pendulum/mpc.py`

- [ ] **Step 1: Write mpc.py**

```python
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict

import numpy as np

from model import get_state_size, template_model, get_default_parameters

try:
    from acados_template import AcadosOcp, AcadosOcpSolver
except ImportError:
    AcadosOcp = None
    AcadosOcpSolver = None


def _shared_lib_suffix() -> str:
    if sys.platform == "darwin":
        return ".dylib"
    if sys.platform.startswith("win"):
        return ".dll"
    return ".so"


def _solver_profile() -> Dict[str, Any]:
    """SQP_RTI: single-link Furuta is tractable with one iteration."""
    return {
        "qp_solver":         "PARTIAL_CONDENSING_HPIPM",
        "cost_type":         "NONLINEAR_LS",
        "hessian_approx":    "GAUSS_NEWTON",
        "nlp_solver_type":   "SQP_RTI",
        "nlp_solver_max_iter": 1,
        "globalization":     "FIXED_STEP",
        "globalization_line_search_use_sufficient_descent": 0,
        "regularize_method": "CONVEXIFY",
        "levenberg_marquardt": 1e-3,
        "qp_solver_iter_max": 200,
        "qp_solver_cond_N":  10,
        "tol":               1e-4,
    }


def _cache_paths(export_dir: Path) -> Dict[str, Path]:
    suffix = _shared_lib_suffix()
    return {
        "json":      export_dir / "furuta_pendulum.json",
        "signature": export_dir / "solver_cache_signature.json",
        "shared_lib": export_dir / f"libacados_ocp_solver_furuta_pendulum{suffix}",
    }


def _solver_signature(params: Dict[str, Any]) -> Dict[str, Any]:
    profile = _solver_profile()
    return {
        "cache_version": 1,
        "t_step":       float(params["t_step"]),
        "n_horizon":    int(params["n_horizon"]),
        "arm_length":   float(params["arm_length"]),
        "arm_mass":     float(params["arm_mass"]),
        "link_length":  float(params["link_length"]),
        "link_mass":    float(params["link_mass"]),
        "torque_limit": float(params["torque_limit"]),
        "arm_vel_limit":  float(params["arm_vel_limit"]),
        "link_vel_limit": float(params["link_vel_limit"]),
        **{k: profile[k] for k in ("nlp_solver_type", "nlp_solver_max_iter",
                                    "globalization", "levenberg_marquardt",
                                    "qp_solver_iter_max", "tol")},
        "sim_method_num_stages": int(params["sim_method_num_stages"]),
        "sim_method_num_steps":  int(params["sim_method_num_steps"]),
    }


def _should_rebuild(export_dir: Path, signature: Dict[str, Any]) -> bool:
    paths = _cache_paths(export_dir)
    if not all(paths[k].exists() for k in ("json", "shared_lib", "signature")):
        return True
    try:
        cached = json.loads(paths["signature"].read_text())
    except json.JSONDecodeError:
        return True
    return cached != signature


def _write_signature(export_dir: Path, signature: Dict[str, Any]) -> None:
    _cache_paths(export_dir)["signature"].write_text(
        json.dumps(signature, indent=2, sort_keys=True)
    )


def _sanitize_generated_makefile(export_dir: Path) -> None:
    mf = export_dir / "Makefile"
    if not mf.exists():
        return
    original = mf.read_text()
    sanitized = original.replace(
        "$(CC) -shared $^ -o $(LIBACADOS_OCP_SOLVER) $(LDFLAGS) $(LDLIBS) \\\n\t-L$(EXTERNAL_DIR) -l$(EXTERNAL_LIB)\n",
        "$(CC) -shared $^ -o $(LIBACADOS_OCP_SOLVER) $(LDFLAGS) $(LDLIBS)\n",
    )
    if sanitized != original:
        mf.write_text(sanitized)


def _build_runtime_config(params: Dict[str, Any]) -> Dict[str, Any]:
    # Initial state: arm at 0, pendulum hanging (θ=π), all velocities 0
    initial_state = [0.0, float(np.pi - 0.10), 0.0, 0.0]
    return {
        "state_size":          get_state_size(),
        "input_size":          1,
        "n_horizon":           int(params["n_horizon"]),
        "t_step":              float(params["t_step"]),
        "max_simulation_steps": int(params["simulation_steps"]),
        "balance_hold_time_s": float(params["balance_hold_time_s"]),
        "torque_limit":        float(params["torque_limit"]),
        "arm_vel_limit":       float(params["arm_vel_limit"]),
        "link_vel_limit":      float(params["link_vel_limit"]),
        "system_label":        str(params["system_label"]),
        "gif_filename":        str(params["gif_filename"]),
        "output_folder_name":  "Furuta",
        "initial_state":       initial_state,
        "reset_full_guess_on_failure": False,
    }


def template_mpc(params: Dict[str, Any] = None):
    if AcadosOcp is None:
        raise ImportError("acados_template is not installed.")

    p = get_default_parameters()
    if params is not None:
        p.update(params)

    model   = template_model(p)
    profile = _solver_profile()
    nx      = get_state_size()
    nu      = 1
    N       = int(p["n_horizon"])

    ocp = AcadosOcp()
    ocp.model = model
    ocp.solver_options.N_horizon = N
    ocp.solver_options.tf = N * float(p["t_step"])
    ocp.code_gen_opts.acados_lib_path = str(p["acados_lib_path"])

    export_dir = Path(p["code_export_directory"]).resolve()
    export_dir.mkdir(parents=True, exist_ok=True)
    ocp.code_gen_opts.code_export_directory = str(export_dir)

    # Cost: NONLINEAR_LS — residual dims are 5 (stage) and 4 (terminal)
    ocp.cost.cost_type   = "NONLINEAR_LS"
    ocp.cost.cost_type_e = "NONLINEAR_LS"
    ocp.cost.W   = np.eye(5)
    ocp.cost.W_e = np.eye(4)
    ocp.cost.yref   = np.zeros(5)
    ocp.cost.yref_e = np.zeros(4)

    # Input constraint: torque
    ocp.constraints.lbu    = np.array([-float(p["torque_limit"])], dtype=float)
    ocp.constraints.ubu    = np.array([ float(p["torque_limit"])], dtype=float)
    ocp.constraints.idxbu  = np.array([0], dtype=int)

    # State constraints: arm velocity and link velocity only (arm angle is unbounded)
    # State layout: [phi, theta, dphi, dtheta]
    ocp.constraints.idxbx = np.array([2, 3], dtype=int)
    ocp.constraints.lbx   = np.array([-float(p["arm_vel_limit"]),  -float(p["link_vel_limit"])],  dtype=float)
    ocp.constraints.ubx   = np.array([ float(p["arm_vel_limit"]),   float(p["link_vel_limit"])],  dtype=float)
    ocp.constraints.idxbx_e = ocp.constraints.idxbx.copy()
    ocp.constraints.lbx_e   = ocp.constraints.lbx.copy()
    ocp.constraints.ubx_e   = ocp.constraints.ubx.copy()

    ocp.constraints.x0 = np.zeros(nx)

    # Solver options
    ocp.solver_options.qp_solver        = profile["qp_solver"]
    ocp.solver_options.hessian_approx   = profile["hessian_approx"]
    ocp.solver_options.integrator_type  = "IRK"
    ocp.solver_options.nlp_solver_type  = profile["nlp_solver_type"]
    ocp.solver_options.nlp_solver_max_iter = profile["nlp_solver_max_iter"]
    ocp.solver_options.globalization    = profile["globalization"]
    ocp.solver_options.globalization_line_search_use_sufficient_descent = profile[
        "globalization_line_search_use_sufficient_descent"
    ]
    ocp.solver_options.regularize_method   = profile["regularize_method"]
    ocp.solver_options.levenberg_marquardt = profile["levenberg_marquardt"]
    ocp.solver_options.qp_solver_iter_max  = profile["qp_solver_iter_max"]
    ocp.solver_options.qp_solver_cond_N    = min(int(profile["qp_solver_cond_N"]), N)
    ocp.solver_options.tol                 = profile["tol"]
    ocp.solver_options.print_level         = 0
    ocp.solver_options.sim_method_num_stages = int(p["sim_method_num_stages"])
    ocp.solver_options.sim_method_num_steps  = int(p["sim_method_num_steps"])

    signature = _solver_signature(p)
    rebuild   = _should_rebuild(export_dir, signature)
    json_file = str(export_dir / "furuta_pendulum.json")

    if rebuild:
        AcadosOcpSolver.generate(ocp, json_file=json_file, verbose=True)
        _sanitize_generated_makefile(export_dir)
        AcadosOcpSolver.build(str(export_dir), verbose=True)

    solver = AcadosOcpSolver(None, json_file=json_file, build=False, generate=False, verbose=True)

    # Write runtime config for C++ loop
    runtime_cfg_path = export_dir / "runtime_config.json"
    runtime_cfg_path.write_text(json.dumps(_build_runtime_config(p), indent=2, sort_keys=True))

    if rebuild:
        _write_signature(export_dir, signature)

    zero_state = np.zeros(nx)
    zero_input = np.zeros(nu)
    for stage in range(N + 1):
        solver.set(stage, "x", zero_state)
        if stage < N:
            solver.set(stage, "u", zero_input)

    solver._reset_full_guess_on_failure = False
    return solver
```

- [ ] **Step 2: Commit**

```bash
git add rotary_pendulum/mpc.py
git commit -m "feat(rotary): add OCP solver setup (SQP_RTI)"
```

---

### Task 4: Simulator wrapper — `rotary_pendulum/simulator.py`

Thin wrapper identical in structure to the parent project.

**Files:**
- Create: `rotary_pendulum/simulator.py`

- [ ] **Step 1: Write simulator.py**

```python
from __future__ import annotations

from typing import Any, Dict

import casadi as ca
import numpy as np

from model import build_symbolic_model


class CasadiSimulator:
    def __init__(self, integrator: ca.Function, state_size: int):
        self.integrator = integrator
        self.state_size = state_size
        self.current_state = np.zeros((state_size, 1), dtype=float)

    def set_initial_state(self, x0: np.ndarray) -> None:
        self.current_state = np.asarray(x0, dtype=float).reshape(self.state_size, 1)

    def make_step(self, u: np.ndarray) -> np.ndarray:
        result = self.integrator(
            x0=self.current_state,
            p=np.asarray(u, dtype=float).reshape(1, 1),
        )
        self.current_state = np.asarray(result["xf"], dtype=float).reshape(self.state_size, 1)
        return self.current_state.copy()


def template_simulator(params: Dict[str, Any] = None) -> CasadiSimulator:
    sym = build_symbolic_model(params)
    integrator = ca.integrator(
        "furuta_integrator",
        "cvodes",
        {"x": sym["x"], "p": sym["u"], "ode": sym["f_expl"]},
        0.0,
        float(sym["params"]["t_step"]),
        {"abstol": 1e-9, "reltol": 1e-9},
    )
    return CasadiSimulator(integrator=integrator, state_size=int(sym["params"]["state_size"]))
```

- [ ] **Step 2: Commit**

```bash
git add rotary_pendulum/simulator.py
git commit -m "feat(rotary): add CasADi simulator wrapper"
```

---

## Chunk 3: Main Entry Point and Sweep Infrastructure

### Task 5: Main entry point — `rotary_pendulum/main.py`

This mirrors the structure of the parent `main.py` but simplified for a single system (no `--links` argument). It includes:
- Single-run simulation with CSV + GIF + time-series plot output
- `--sweep-control-intervals` mode (same matrix: 10–100 ms, N=5–75)
- `--analyze-sweep-results` mode (same scoring formula)
- `--postprocess-only` mode
- `--prepare-runtime` mode

The convergence criteria are the same as the cart project:
- `|θ| ≤ 0.05 rad` (pendulum near upright)
- `|dθ| ≤ 0.25 rad/s`
- `|dphi| ≤ 1.0 rad/s` (arm has settled)

**Files:**
- Create: `rotary_pendulum/main.py`

- [ ] **Step 1: Write the full main.py**

The structure mirrors `../main.py`. Copy the sweep, scoring, plotting, and CSV infrastructure verbatim — only change:
1. Import from `model`, `mpc`, `simulator` (local)
2. Remove all `--links` / multi-link logic
3. Replace `pack_state`/`unpack_state` calls with Furuta equivalents
4. Replace cart animation (2D) with a 3D top-view arm + pendulum animation
5. Replace cart position constraint references with arm velocity references
6. Keep identical convergence detection, CSV columns, scoring formula, and plot functions

Key constants at the top of `main.py`:

```python
CONVERGENCE_ANGLE_THRESHOLD_RAD    = 0.05
CONVERGENCE_RATE_THRESHOLD_RAD_S   = 0.25
CONVERGENCE_ARM_VEL_THRESHOLD_RAD_S = 1.0
TRACK_HALF_LENGTH_M = None   # not used — no cart; arm is unbounded
```

The hard filter in `compute_control_interval_score()`:
- Keep: `max_solve_ms >= control_interval_ms`
- Replace cart excursion filter with: `max_arm_velocity_rad_s > arm_vel_limit * 1.5` (arm spinning uncontrollably)

Animation: draw a top-down view showing the arm sweeping in the horizontal plane, with a side inset showing the pendulum angle. Use Matplotlib's `projection='3d'` for a 3D perspective view as the main animation frame.

- [ ] **Step 2: Verify single-run Python simulation works**

```bash
cd rotary_pendulum
python3 main.py --prepare-runtime
python3 main.py
```

Expected: simulation runs, produces `data/Furuta/time_series.csv` and plots.

- [ ] **Step 3: Commit**

```bash
git add rotary_pendulum/main.py
git commit -m "feat(rotary): add main entry point, simulation loop, sweep infrastructure"
```

---

## Chunk 4: C++ Runtime and Build System

### Task 6: C++ runtime — `rotary_pendulum/cpp_runtime/src/furuta_runtime.cpp`

Mirrors `../cpp_runtime/src/pendulum_runtime.cpp` with these changes:
- Only one model (`furuta_pendulum`) — no link-count dispatch
- `RuntimeConfig` has `torque_limit`, `arm_vel_limit`, `link_vel_limit` instead of cart fields
- State layout: `[phi, theta, dphi, dtheta]`
- Convergence check: `|theta| < 0.05 && |dtheta| < 0.25 && |dphi| < 1.0`
- Output CSV columns match what `main.py` expects

**Files:**
- Create: `rotary_pendulum/cpp_runtime/src/furuta_runtime.cpp`

- [ ] **Step 1: Write furuta_runtime.cpp**

Adapt `../cpp_runtime/src/pendulum_runtime.cpp`:
- Remove the link-count dispatch switch and all `#include "acados_solver_cart_pendulum_Nlink.h"` headers
- Add single include: `#include "acados_solver_furuta_pendulum.h"`
- Rename `RuntimeConfig` fields to match Furuta config keys
- Update `run_simulation()` convergence check
- Update CSV header to: `step,sim_time_s,wall_elapsed_s,solve_time_s,tau_Nm,phi_rad,theta_rad,dphi_rad_s,dtheta_rad_s`
- Keep all timing, warm-start, and failure-reset logic unchanged

- [ ] **Step 2: Write CMakeLists.txt**

```cmake
cmake_minimum_required(VERSION 3.16)
project(furuta_runtime LANGUAGES C CXX)

set(CMAKE_C_STANDARD 99)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

set(FURUTA_PROJECT_ROOT "${CMAKE_CURRENT_SOURCE_DIR}/..")
set(ACADOS_ROOT "${FURUTA_PROJECT_ROOT}/../acados")
set(ACADOS_INCLUDE "${ACADOS_ROOT}/include")
set(ACADOS_LIB_DIR "${ACADOS_ROOT}/lib")
set(GENERATED_DIR "${FURUTA_PROJECT_ROOT}/c_generated_code/furuta_ocp")

if(NOT EXISTS "${GENERATED_DIR}")
    message(FATAL_ERROR "Missing generated directory: ${GENERATED_DIR}. Run `python3 main.py --prepare-runtime` first.")
endif()

if(APPLE)
    find_program(BREW_EXECUTABLE brew)
    if(BREW_EXECUTABLE)
        execute_process(
            COMMAND "${BREW_EXECUTABLE}" --prefix libomp
            OUTPUT_VARIABLE LIBOMP_PREFIX
            OUTPUT_STRIP_TRAILING_WHITESPACE
            ERROR_QUIET
        )
    endif()
endif()

file(GLOB MODEL_SOURCES "${GENERATED_DIR}/furuta_pendulum_model/*.c")
set(RUNTIME_SOURCES
    src/furuta_runtime.cpp
    "${GENERATED_DIR}/acados_sim_solver_furuta_pendulum.c"
    ${MODEL_SOURCES}
)

add_executable(furuta_runtime ${RUNTIME_SOURCES})

target_compile_definitions(furuta_runtime PRIVATE FURUTA_PROJECT_ROOT="${FURUTA_PROJECT_ROOT}")

target_include_directories(furuta_runtime PRIVATE
    "${ACADOS_INCLUDE}"
    "${ACADOS_INCLUDE}/acados"
    "${ACADOS_INCLUDE}/blasfeo/include"
    "${ACADOS_INCLUDE}/hpipm/include"
    "${GENERATED_DIR}"
    "${GENERATED_DIR}/furuta_pendulum_model"
)

target_link_directories(furuta_runtime PRIVATE "${ACADOS_LIB_DIR}")
target_link_libraries(furuta_runtime PRIVATE
    "${GENERATED_DIR}/libacados_ocp_solver_furuta_pendulum${CMAKE_SHARED_LIBRARY_SUFFIX}"
    acados hpipm blasfeo qpOASES_e
)

set_target_properties(furuta_runtime PROPERTIES
    BUILD_RPATH "${ACADOS_LIB_DIR};${GENERATED_DIR}"
)

if(APPLE)
    find_program(INSTALL_NAME_TOOL_EXECUTABLE install_name_tool REQUIRED)
    add_custom_command(TARGET furuta_runtime POST_BUILD
        COMMAND "${INSTALL_NAME_TOOL_EXECUTABLE}"
            -change "libacados_ocp_solver_furuta_pendulum${CMAKE_SHARED_LIBRARY_SUFFIX}"
            "@rpath/libacados_ocp_solver_furuta_pendulum${CMAKE_SHARED_LIBRARY_SUFFIX}"
            "$<TARGET_FILE:furuta_runtime>"
    )
endif()
```

- [ ] **Step 3: Commit**

```bash
git add rotary_pendulum/cpp_runtime/
git commit -m "feat(rotary): add C++ runtime and CMake build"
```

---

### Task 7: Makefile — `rotary_pendulum/Makefile`

**Files:**
- Create: `rotary_pendulum/Makefile`

- [ ] **Step 1: Write Makefile**

```makefile
PYTHON := $(shell if [ -x ./.venv/bin/python ]; then printf '%s' ./.venv/bin/python; else printf '%s' python3; fi)
CPP_RUNTIME_BIN := ./cpp_runtime/build/furuta_runtime
VENV_PYTHON := ./.venv/bin/python
BREW := $(shell if [ -x /opt/homebrew/bin/brew ]; then printf '%s' /opt/homebrew/bin/brew; else command -v brew 2>/dev/null; fi)
LIBOMP_PREFIX := $(shell if [ -n "$(BREW)" ]; then $(BREW) --prefix libomp 2>/dev/null; fi)
ACADOS_ROOT := $(shell realpath ../acados)

CMAKE_CACHE_RESET = \
	@if [ -f $(1)/CMakeCache.txt ]; then \
		current_source="$$(cd $(2) && pwd)"; \
		cached_source="$$(sed -n 's/^CMAKE_HOME_DIRECTORY:INTERNAL=//p' $(1)/CMakeCache.txt)"; \
		if [ -n "$$cached_source" ] && [ "$$cached_source" != "$$current_source" ]; then \
			printf "Removing stale CMake build directory %s\n" "$(1)"; \
			rm -rf $(1); \
		fi; \
	fi

.PHONY: install build-native run run-python prepare-runtime postprocess test test-results

install:
	@if [ ! -x $(VENV_PYTHON) ]; then python3 -m venv .venv; fi
	@$(VENV_PYTHON) -m pip install --upgrade pip
	@$(VENV_PYTHON) -m pip install -r requirements.txt

build-native:
	@$(PYTHON) main.py --prepare-runtime
	$(call CMAKE_CACHE_RESET,cpp_runtime/build,cpp_runtime)
	@cmake -S cpp_runtime -B cpp_runtime/build \
		$(if $(LIBOMP_PREFIX), \
			-DOpenMP_C_FLAGS="-Xpreprocessor -fopenmp" \
			-DOpenMP_CXX_FLAGS="-Xpreprocessor -fopenmp" \
			-DOpenMP_C_LIB_NAMES=omp \
			-DOpenMP_CXX_LIB_NAMES=omp \
			-DOpenMP_omp_LIBRARY="$(LIBOMP_PREFIX)/lib/libomp.dylib" \
		)
	@cmake --build cpp_runtime/build -j4

run:
	@$(PYTHON) main.py --prepare-runtime
	@$(MAKE) build-native
	@$(CPP_RUNTIME_BIN)
	@$(PYTHON) main.py --postprocess-only

run-python:
	@$(PYTHON) main.py

prepare-runtime:
	@$(PYTHON) main.py --prepare-runtime

postprocess:
	@$(PYTHON) main.py --postprocess-only

test:
	@$(PYTHON) main.py --sweep-control-intervals \
	  --control-interval-start-ms 10 --control-interval-stop-ms 100 \
	  --control-interval-step-ms 10 --sweep-start 5 --sweep-stop 75 --sweep-step 5

test-results:
	@$(PYTHON) main.py --analyze-sweep-results
```

- [ ] **Step 2: Verify `make install` works**

```bash
cd rotary_pendulum
make install
```

- [ ] **Step 3: Commit**

```bash
git add rotary_pendulum/Makefile
git commit -m "feat(rotary): add Makefile with install, build, run, test targets"
```

---

## Chunk 5: README and End-to-End Verification

### Task 8: README — `rotary_pendulum/README.md`

**Files:**
- Create: `rotary_pendulum/README.md`

- [ ] **Step 1: Write README.md**

Cover:
- What the Furuta pendulum is (one paragraph, with a diagram description)
- Prerequisites (same as parent: Python 3.9+, CMake, GCC/Clang, libomp on macOS)
- Installation: `make install`
- Quick start: `make run` (3 commands: prepare, build, run)
- Sweep: `make test` then `make test-results`
- Project structure table
- Link back to the parent InvertedPendulum project for shared concepts (solver design, cost function docs)
- MIT license note

- [ ] **Step 2: Commit README**

```bash
git add rotary_pendulum/README.md
git commit -m "docs(rotary): add README"
```

---

### Task 9: End-to-end verification

- [ ] **Step 1: Run full prepare + Python simulation**

```bash
cd rotary_pendulum
source .venv/bin/activate
python3 main.py --prepare-runtime
python3 main.py
```

Expected: solver compiles, simulation runs to balance, `data/Furuta/time_series.csv` and GIF produced.

- [ ] **Step 2: Build and run C++ runtime**

```bash
make build-native
./cpp_runtime/build/furuta_runtime
python3 main.py --postprocess-only
```

Expected: C++ run completes, plots generated from CSV.

- [ ] **Step 3: Run a small sweep**

```bash
python3 main.py --sweep-control-intervals \
  --control-interval-start-ms 20 --control-interval-stop-ms 60 \
  --control-interval-step-ms 20 --sweep-start 10 --sweep-stop 30 --sweep-step 10
python3 main.py --analyze-sweep-results
```

Expected: CSV written, heatmaps and top-10 plots generated under `data/tests/Furuta/`.

- [ ] **Step 4: Final commit**

```bash
git add rotary_pendulum/
git commit -m "feat(rotary): complete Furuta pendulum MPC project"
```

---

## Notes for the Implementer

### The 3D kinematics — most likely source of bugs

The pendulum CoM position is:
```
arm_tip + (L1/2) * [sin(θ)cos(φ),  sin(θ)sin(φ),  cos(θ)]
```
The `cos(θ)` vertical component is **positive** because θ=0 is upright (+z). At θ=π (hanging), `cos(π) = -1`, so the pendulum hangs below the arm tip. Verify this by checking `E_up > E_hang` in the model output.

### Weight tuning if swing-up fails

If the pendulum fails to swing up:
1. Increase `w_energy_stage` (currently 10.0) — more aggressive energy pumping
2. Increase `torque_limit` (currently 3.0 N·m) — allow larger control actions
3. Increase `n_horizon` (currently 30) — longer look-ahead

If the arm spins uncontrollably:
1. Increase `w_arm_velocity_stage` (currently 0.02)
2. Decrease `torque_limit`

### Animation choices

The 3D animation is the most complex part of `main.py`. A simpler fallback if 3D Matplotlib proves difficult: use two subplots side by side — a top-down 2D view of the arm sweeping, and a side view of the pendulum angle over time. This is easier to implement and equally informative.

### Shared acados submodule

The `rotary_pendulum/` folder uses `../acados` — it does not have its own submodule. When extracting to a standalone repo, update the path in `model.py` (`LOCAL_ACADOS_ROOT = PARENT_ROOT / "acados"` → `PROJECT_ROOT / "acados"`) and add acados as a git submodule.
