"""Read a rig description and turn it into the parameters the controller uses."""
from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np

from pendulum.model import _compute_configuration_potential, get_default_parameters
from pendulum.parameters import SimulationParams

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib

DEFAULT_RIG = Path(__file__).resolve().parent.parent / "configs" / "rigs" / "rig.toml"
MAX_LINKS = 6  # what the firmware has room for
METAL_LINKS = 5  # the metal parts are numbered for this many


@dataclass(frozen=True)
class Rig:
    """One rig with a given number of links mounted."""

    n_links: int
    pulley_radius: float
    moving_mass: float  # cart, belt, motor rotor and pulleys, as felt at the belt
    rotor_mass: float   # the rotor and its pulley alone
    belt_stiffness: float  # N, force per relative stretch
    belt_length: float     # m, the whole loop
    belt_to_motor: float   # m, from the middle of the track
    viscous_friction: float
    dry_friction: float
    dry_friction_error: float  # N, how far the real one may be off
    force_limit: float
    position_limit: float
    speed_limit: float
    trip_position: float
    trip_speed: float
    bumper_position: float
    cart_noise: float        # m, what the controller assumes
    joint_noise: float       # rad, what the controller assumes
    sensor_noise: float      # rad, random error of one joint reading
    sensor_offset: float     # rad, largest error of a joint reading near upright
    rate_drift: float
    mass_uncertainty: float  # relative, how far the controller may adjust the weighed link masses
    joint_signs: Tuple[int, ...]
    horizon: int             # control intervals that the controller looks ahead
    max_swingup_time: float
    links: Tuple[Dict[str, float], ...]
    plan_file: Path          # swing-up to start from, if it exists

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
            n_horizon=self.horizon,
            max_swingup_time_s=self.max_swingup_time,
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
    if len(rig.joint_signs) != rig.n_links or any(abs(sign) != 1 for sign in rig.joint_signs):
        problems.append("joint signs must be 1 or -1, one for every link")
    positive = (rig.pulley_radius, rig.moving_mass, rig.rotor_mass, rig.belt_stiffness, rig.force_limit, rig.position_limit, rig.speed_limit, rig.cart_noise, rig.joint_noise)
    if min(positive) <= 0.0 or any(min(link["mass"], link["length"], link["inertia"]) <= 0.0 for link in rig.links):
        problems.append("masses, lengths, inertias, limits and noise must be positive")
    if problems:
        raise ValueError("Bad rig description: " + "; ".join(problems))


def load_rig(n_links: int, path: Path = DEFAULT_RIG) -> Rig:
    """Read a rig file for a build with this many links."""
    if not 1 <= n_links <= MAX_LINKS:
        raise ValueError(f"The rig supports 1 to {MAX_LINKS} links, not {n_links}.")
    with open(path, "rb") as handle:
        raw: Dict[str, Any] = tomllib.load(handle)
    drive, limits, sensors = raw["drive"], raw["limits"], raw["sensors"]
    # Every link but the last carries another joint.
    metal = "_metal" if n_links >= int(raw["drive"]["metal_from"]) else ""
    # The metal ones near the cart are stronger and have their own values.  They are numbered as in a
    # build with five links.  Four links leave out number 1.
    first = 1 + max(METAL_LINKS - n_links, 0)
    kinds = [("tip" if i == n_links - 1 else "middle") + metal for i in range(n_links)]
    kinds = [f"{kind}_{first + i}" if f"{kind}_{first + i}" in raw["links"] else kind for i, kind in enumerate(kinds)]
    links = [{name: float(value) for name, value in raw["links"][kind].items()} for kind in kinds]
    radius = float(drive["pulley_radius"])
    rotating = (float(drive["rotor_inertia"]) + float(drive["pulley_inertia"])) / radius**2
    rig = Rig(
        n_links=n_links, pulley_radius=radius, moving_mass=float(drive[f"cart_mass{metal}"]) + rotating, rotor_mass=rotating,
        belt_stiffness=float(drive["belt_stiffness"]),
        belt_length=float(drive["belt_length"]), belt_to_motor=float(drive["belt_to_motor"]),
        viscous_friction=float(drive["viscous_friction"]), dry_friction=float(drive["dry_friction"]),
        dry_friction_error=float(drive["dry_friction_error"]),
        force_limit=float(limits[f"force{metal}"]), position_limit=float(limits["position"]), speed_limit=float(limits["speed"]),
        trip_position=float(limits["trip_position"]), trip_speed=float(limits["trip_speed"]),
        bumper_position=float(limits["bumper_position"]), cart_noise=float(sensors["cart_noise"]), joint_noise=float(sensors["joint_noise"]),
        sensor_noise=float(sensors["sensor_noise"]), sensor_offset=float(sensors["sensor_offset"]),
        rate_drift=float(sensors["rate_drift"]), mass_uncertainty=float(sensors["mass_uncertainty"]),
        joint_signs=tuple(int(sign) for sign in sensors["joint_signs"][:n_links]),
        horizon=int(raw["control"]["horizons"][n_links - 1]),
        max_swingup_time=float(raw["control"]["max_swingup_time"]), links=tuple(links),
        plan_file=path.parent / "plans" / f"{path.stem}_{n_links}.json",
    )
    _check(rig)
    return rig
