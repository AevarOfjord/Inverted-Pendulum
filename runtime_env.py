"""Shared environment setup for plotting and cache-heavy imports."""
from __future__ import annotations

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
MPLCONFIG_PATH = PROJECT_ROOT / ".mplconfig"
CACHE_PATH = PROJECT_ROOT / ".cache"


def configure_project_environment() -> None:
    """Set writable local cache locations before importing Matplotlib-heavy code."""
    MPLCONFIG_PATH.mkdir(exist_ok=True)
    CACHE_PATH.mkdir(exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(MPLCONFIG_PATH))
    os.environ.setdefault("XDG_CACHE_HOME", str(CACHE_PATH))
    os.environ.setdefault("MPLBACKEND", "Agg")
