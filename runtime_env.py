"""Shared environment setup for plotting and cache-heavy imports."""
from __future__ import annotations

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
MPLCONFIG_PATH = PROJECT_ROOT / ".mplconfig"
CACHE_PATH = PROJECT_ROOT / ".cache"


def configure_project_environment() -> None:
    """Set cache locations and BLAS threads. Call this before importing NumPy or Matplotlib."""
    MPLCONFIG_PATH.mkdir(exist_ok=True)
    CACHE_PATH.mkdir(exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(MPLCONFIG_PATH))
    os.environ.setdefault("XDG_CACHE_HOME", str(CACHE_PATH))
    os.environ.setdefault("MPLBACKEND", "Agg")
    # The controller only multiplies small matrices.  Extra BLAS threads slow that
    # down, and with parallel trials or sweeps they compete with the solver.
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ.setdefault(name, "1")
