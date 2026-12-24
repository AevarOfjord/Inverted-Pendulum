"""Read a rig description and turn it into the parameters the controller uses."""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np

from params_schema import SimulationParams
from template_model import _compute_configuration_potential, get_default_parameters

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib

DEFAULT_RIG = Path(__file__).resolve().parent.parent / "configs" / "rigs" / "first_rig.toml"
LINK_TABLES = {1: "one_link", 2: "two_links"}


@dataclass(frozen=True)
class Rig:
    """One rig with a given number of links mounted."""

    n_links: int
    pulley_radius: float
    moving_mass: float  # cart, motor rotor and pulleys, as felt at the belt
    viscous_friction: float
    dry_friction: float
    friction_compensation: float
    tracking_bandwidth: float
    tracking_lag: float
    force_limit: float
    position_limit: float
    speed_limit: float
    trip_position: float
    trip_speed: float
    bumper_position: float
    joint_noise: float
    rate_drift: float
    mass_uncertainty: float  # relative, how far the controller may adjust the weighed link masses
    joint_signs: Tuple[int, ...]
    max_swingup_time: float
    links: Tuple[Dict[str, float], ...]

    def link_values(self, name: str) -> np.ndarray:
        return np.array([link[name] for link in self.links], dtype=float)

    def controller_params(self) -> SimulationParams:
        """Return the project's settings for this link count with this rig's physical values."""
        params = get_default_parameters(self.n_links).with_overrides(
            m_cart=self.moving_mass,
            cart_damping=self.viscous_friction,
            cart_position_limit=self.position_limit,
            cart_velocity_limit=self.speed_limit,
            force_limit=self.force_limit,
            link_masses=self.link_values("mass"),
            link_lengths=self.link_values("length"),
            com_positions=self.link_values("com"),
            link_inertias=self.link_values("inertia"),
            joint_damping=self.link_values("damping"),
            max_swingup_time_s=self.max_swingup_time,
            solver_backend="chain",
        )
        upright = _compute_configuration_potential(np.zeros(self.n_links), params)
        hanging = _compute_configuration_potential(np.full(self.n_links, np.pi), params)
        return params.with_overrides(
            upright_potential_energy=upright, hanging_potential_energy=hanging,
            energy_scale=max(abs(upright - hanging), 1.0),
        )


def _check(rig: Rig) -> None:
    problems: List[str] = []
    if not rig.position_limit < rig.trip_position < rig.bumper_position:
        problems.append("position < trip_position < bumper_position must hold")
    if not rig.speed_limit < rig.trip_speed:
        problems.append("speed must be below trip_speed")
    if not 0.0 <= rig.friction_compensation <= 1.0:
        problems.append("friction_compensation must be between 0 and 1")
    if any(abs(sign) != 1 for sign in rig.joint_signs):
        problems.append("joint signs must be 1 or -1")
    positive = (rig.pulley_radius, rig.moving_mass, rig.force_limit, rig.position_limit, rig.speed_limit, rig.joint_noise)
    if min(positive) <= 0.0 or any(min(link["mass"], link["length"], link["inertia"]) <= 0.0 for link in rig.links):
        problems.append("masses, lengths, inertias, limits and noise must be positive")
    if problems:
        raise ValueError("Bad rig description: " + "; ".join(problems))


def load_rig(n_links: int, path: Path = DEFAULT_RIG) -> Rig:
    """Read a rig file for a build with this many links."""
    if n_links not in LINK_TABLES:
        raise ValueError(f"The rig supports 1 or 2 links, not {n_links}.")
    with open(path, "rb") as handle:
        raw: Dict[str, Any] = tomllib.load(handle)
    drive, limits, sensors = raw["drive"], raw["limits"], raw["sensors"]
    links = tuple({name: float(value) for name, value in link.items()} for link in raw[LINK_TABLES[n_links]])
    if len(links) != n_links:
        raise ValueError(f"{path} has {len(links)} [[{LINK_TABLES[n_links]}]] tables, expected {n_links}.")
    radius = float(drive["pulley_radius"])
    rotating = (float(drive["rotor_inertia"]) + float(drive["pulley_inertia"])) / radius**2
    rig = Rig(
        n_links=n_links, pulley_radius=radius, moving_mass=float(drive["cart_mass"]) + rotating,
        viscous_friction=float(drive["viscous_friction"]), dry_friction=float(drive["dry_friction"]),
        friction_compensation=float(drive["friction_compensation"]),
        tracking_bandwidth=float(drive["tracking_bandwidth"]), tracking_lag=float(drive["tracking_lag"]),
        force_limit=float(limits["force"]), position_limit=float(limits["position"]), speed_limit=float(limits["speed"]),
        trip_position=float(limits["trip_position"]), trip_speed=float(limits["trip_speed"]),
        bumper_position=float(limits["bumper_position"]), joint_noise=float(sensors["joint_noise"]),
        rate_drift=float(sensors["rate_drift"]), mass_uncertainty=float(sensors["mass_uncertainty"]),
        joint_signs=(int(sensors["joint_1_sign"]), int(sensors["joint_2_sign"]))[:n_links],
        max_swingup_time=float(raw["control"]["max_swingup_time"]), links=links,
    )
    _check(rig)
    return rig
