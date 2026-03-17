"""Shared utility functions used across multiple modules.

Anything here must be pure (no I/O, no side effects) so it is safe to import
from any module without triggering heavyweight setup.
"""
from __future__ import annotations


def pendulum_folder_name(n_links: int) -> str:
    """Return the canonical folder label for n_links (e.g. '3 Pendulums')."""
    return f"{n_links} Pendulum" if n_links == 1 else f"{n_links} Pendulums"


def s_to_ms(seconds: float) -> float:
    """Convert seconds to milliseconds."""
    return seconds * 1000.0


def ms_to_s(milliseconds: float) -> float:
    """Convert milliseconds to seconds."""
    return milliseconds * 0.001
