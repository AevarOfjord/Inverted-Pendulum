"""Shared utility functions used across multiple modules.

Anything here must be pure (no I/O, no side effects) so it is safe to import
from any module without triggering heavyweight setup.
"""
from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent


def pendulum_folder_name(n_links: int) -> str:
    """Return the canonical folder label for n_links (e.g. '3 Pendulums')."""
    return f"{n_links} Pendulum" if n_links == 1 else f"{n_links} Pendulums"


def normalize_mode_label(mode: str) -> str:
    """Normalize public/internal mode labels onto the logical mode names.

    Canonical forms: "feasible" and "nonfeasible".
    Aliases accepted: "real_time"/"deadline_enforced" → "feasible";
                      "unconstrained"/"unbounded"     → "nonfeasible".
    """
    normalized = str(mode or "").strip().lower()
    if normalized in {"feasible", "real_time", "deadline_enforced"}:
        return "feasible"
    if normalized in {"nonfeasible", "unconstrained", "unbounded"}:
        return "nonfeasible"
    raise ValueError(
        f"Unsupported mode '{mode}'. "
        "Expected feasible/nonfeasible (or aliases: real_time/unconstrained/deadline_enforced/unbounded)."
    )


def mode_results_folder_name(mode: str) -> str:
    """Return the directory name for a mode (kept short for filesystem paths)."""
    return "Feasible" if normalize_mode_label(mode) == "feasible" else "Nonfeasible"


def mode_display_name(mode: str) -> str:
    """Return the human-readable display name for a mode."""
    return "Real Time Feasible" if normalize_mode_label(mode) == "feasible" else "Non Real Time Feasible"


def mode_internal_name(mode: str) -> str:
    """Return the internal mode label used in row metadata."""
    return "deadline_enforced" if normalize_mode_label(mode) == "feasible" else "unbounded"


def mode_csv_suffix(mode: str) -> str:
    """Return the persisted CSV suffix for a mode."""
    return normalize_mode_label(mode)


def pendulum_data_directory(n_links: int) -> Path:
    return PROJECT_ROOT / "data" / pendulum_folder_name(n_links)


def pendulum_results_directory(n_links: int) -> Path:
    return pendulum_data_directory(n_links) / "Results"


def pendulum_results_mode_directory(n_links: int, mode: str) -> Path:
    return pendulum_results_directory(n_links) / mode_results_folder_name(mode)


def pendulum_tuning_directory(n_links: int) -> Path:
    return pendulum_data_directory(n_links) / "Tuning"


def pendulum_tuning_sweep_directory(n_links: int) -> Path:
    return pendulum_tuning_directory(n_links) / "Sweep"


def pendulum_tuning_sweep_mode_directory(n_links: int, mode: str) -> Path:
    return pendulum_tuning_sweep_directory(n_links) / mode_results_folder_name(mode)


def pendulum_tuning_cmaes_directory(n_links: int) -> Path:
    return pendulum_tuning_directory(n_links) / "CMA-ES"


def pendulum_tuning_cmaes_mode_directory(n_links: int, mode: str) -> Path:
    return pendulum_tuning_cmaes_directory(n_links) / mode_results_folder_name(mode)


def s_to_ms(seconds: float) -> float:
    """Convert seconds to milliseconds."""
    return seconds * 1000.0


def ms_to_s(milliseconds: float) -> float:
    """Convert milliseconds to seconds."""
    return milliseconds * 0.001
