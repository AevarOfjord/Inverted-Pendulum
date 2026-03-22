"""Tests for profile overrides and placeholder artifact generation."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

import template_mpc
import template_model
from visualization.sweep_plots import save_placeholder_artifact


def test_profile_overrides_are_loaded_from_json(tmp_path, monkeypatch):
    profiles_path = tmp_path / "profiles.json"
    profiles_path.write_text(
        json.dumps({"3": {"n_horizon": 17, "t_step": 0.123}}, indent=2),
        encoding="utf-8",
    )
    monkeypatch.setattr(template_model, "PROFILES_PATH", profiles_path)

    params = template_model.get_default_parameters(3)

    assert params.n_horizon == 17
    assert params.t_step == 0.123


def test_placeholder_artifact_respects_png_suffix(tmp_path):
    output_path = tmp_path / "placeholder.png"

    save_placeholder_artifact("No data", output_path)

    with Image.open(output_path) as image:
        assert image.format == "PNG"


def test_placeholder_artifact_respects_gif_suffix(tmp_path):
    output_path = tmp_path / "placeholder.gif"

    save_placeholder_artifact("No data", output_path)

    with Image.open(output_path) as image:
        assert image.format == "GIF"


def test_solver_max_iter_split_by_link_count():
    for n_links in range(1, 4):
        profile = template_mpc._solver_profile(n_links)
        assert profile["nlp_solver_max_iter"] == 1

    for n_links in range(4, 6):
        profile = template_mpc._solver_profile(n_links)
        assert profile["nlp_solver_max_iter"] == 2

    for n_links in range(6, 8):
        profile = template_mpc._solver_profile(n_links)
        assert profile["nlp_solver_max_iter"] == 3

    profile = template_mpc._solver_profile(8)
    assert profile["nlp_solver_max_iter"] == 4
