"""Helpers for repeatable camera and screenshot paths."""

from __future__ import annotations

from pathlib import Path

from .io_utils import ensure_dir

CAMERA_PRESETS = {
    "iso": ((2.4, 2.4, 2.0), (0.0, 0.0, 0.0), (0.0, 0.0, 1.0)),
    "flow": ((2.8, -1.8, 1.8), (0.0, 0.0, 0.0), (0.0, 0.0, 1.0)),
    "surface": ((1.4, -1.9, 1.2), (0.5, 0.5, 0.0), (0.0, 0.0, 1.0)),
}


def camera_preset(name: str = "iso"):
    return CAMERA_PRESETS.get(name, CAMERA_PRESETS["iso"])


def output_image_path(example_output_dir: Path | str, filename: str) -> Path:
    return ensure_dir(example_output_dir) / filename
