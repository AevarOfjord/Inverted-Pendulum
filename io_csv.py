"""CSV save/load utilities for trajectory and sweep data."""
from __future__ import annotations

import csv
import logging
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np

from params_schema import SimulationParams

logger = logging.getLogger(__name__)


def save_time_series_csv(rows: List[Dict[str, Any]], output_directory: Path) -> Path:
    """Save per-step simulation and solver data to CSV."""
    csv_path = output_directory / "time_series.csv"
    if not rows:
        raise ValueError("No rows available to save.")

    fieldnames = list(rows[0].keys())
    try:
        with csv_path.open("w", newline="") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    except OSError as exc:
        raise OSError(f"Failed to write time-series CSV to {csv_path}: {exc}") from exc

    return csv_path


def load_time_series_csv(
    csv_path: Path,
    params: SimulationParams,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, List[Dict[str, Any]], Dict[str, np.ndarray]]:
    """Load a saved trajectory CSV and reconstruct arrays for post-processing."""
    from template_model import evaluate_auxiliaries  # local import avoids circular dep

    rows: List[Dict[str, Any]] = []
    with csv_path.open(newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        for raw_row in reader:
            parsed_row: Dict[str, Any] = {}
            for key, value in raw_row.items():
                if value is None or value == "":
                    parsed_row[key] = float("nan")
                    continue
                try:
                    parsed_row[key] = float(value)
                except ValueError:
                    parsed_row[key] = value
            rows.append(parsed_row)

    if not rows:
        raise ValueError(f"No rows found in {csv_path}.")

    n_links = params.n_links
    state_size = params.state_size
    states = np.zeros((len(rows), state_size), dtype=float)
    for index, row in enumerate(rows):
        states[index, 0] = float(row["pos_m"])
        for link_index in range(n_links):
            states[index, 1 + link_index] = float(row[f"theta_{link_index + 1}_rad"])
        states[index, 1 + n_links] = float(row["dpos_m_s"])
        for link_index in range(n_links):
            states[index, 2 + n_links + link_index] = float(row[f"dtheta_{link_index + 1}_rad_s"])

    inputs = np.asarray(
        [float(row["cart_accel_m_s2"]) for row in rows[1:] if not np.isnan(float(row["cart_accel_m_s2"]))],
        dtype=float,
    )
    time_grid = np.asarray([float(row["sim_time_s"]) for row in rows], dtype=float)
    solve_times = np.asarray(
        [float(row["solve_time_s"]) for row in rows[1:] if not np.isnan(float(row["solve_time_s"]))],
        dtype=float,
    )

    aux_columns = (
        "kinetic_energy_J",
        "potential_energy_J",
        "total_energy_J",
        "energy_error_J",
        "upright_angle_cost",
        "angular_velocity_cost",
        "cart_position_cost",
        "cart_velocity_cost",
    )
    have_auxiliaries = all(column in rows[0] for column in aux_columns)

    if have_auxiliaries:
        aux_history = {
            "kinetic_energy": np.asarray([float(row["kinetic_energy_J"]) for row in rows], dtype=float),
            "potential_energy": np.asarray([float(row["potential_energy_J"]) for row in rows], dtype=float),
            "total_energy": np.asarray([float(row["total_energy_J"]) for row in rows], dtype=float),
            "energy_error": np.asarray([float(row["energy_error_J"]) for row in rows], dtype=float),
            "upright_angle_cost": np.asarray([float(row["upright_angle_cost"]) for row in rows], dtype=float),
            "angular_velocity_cost": np.asarray([float(row["angular_velocity_cost"]) for row in rows], dtype=float),
            "cart_position_cost": np.asarray([float(row["cart_position_cost"]) for row in rows], dtype=float),
            "cart_velocity_cost": np.asarray([float(row["cart_velocity_cost"]) for row in rows], dtype=float),
        }
    else:
        logger.info("Missing auxiliary energy/cost columns in CSV. Recomputing fallback metrics dynamically.")
        auxiliary_rows = []
        for index, row in enumerate(rows):
            cart_acceleration = (
                0.0 if index == 0 or np.isnan(float(row["cart_accel_m_s2"])) else float(row["cart_accel_m_s2"])
            )
            auxiliary_rows.append(evaluate_auxiliaries(states[index], cart_acceleration, params))
        aux_history = {
            key: np.asarray([entry[key] for entry in auxiliary_rows], dtype=float)
            for key in auxiliary_rows[0].keys()
            if key not in {"cart_acceleration", "derived_force"}
        }

    return states, inputs, time_grid, solve_times, rows, aux_history




def save_sweep_summary_csv(
    rows: List[Dict[str, Any]],
    output_directory: Path,
    filename: str = "control_interval_sweep_summary.csv",
) -> Path:
    """Persist aggregate sweep results."""
    if not rows:
        raise ValueError("No sweep rows available to save.")
    csv_path = output_directory / filename
    fieldnames: List[str] = []
    for row in rows:
        for key in row.keys():
            if key not in fieldnames:
                fieldnames.append(key)
    try:
        with csv_path.open("w", newline="") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    except OSError as exc:
        raise OSError(f"Failed to write sweep summary CSV to {csv_path}: {exc}") from exc
    return csv_path


def load_sweep_summary_csv(
    csv_path: Path,
    filename: str = "control_interval_sweep_summary.csv",
) -> List[Dict[str, Any]]:
    """Read a sweep summary CSV back as a list of row dicts.

    If *csv_path* is a directory, the default filename is appended automatically.
    """
    resolved = csv_path / filename if csv_path.is_dir() else csv_path
    if not resolved.exists():
        raise FileNotFoundError(f"Sweep summary CSV not found: {resolved}")
    with resolved.open(newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        return list(reader)
