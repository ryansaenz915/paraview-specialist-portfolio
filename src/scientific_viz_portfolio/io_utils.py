"""Utilities for path and directory management."""

from __future__ import annotations

from pathlib import Path


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def ensure_dir(path: Path | str) -> Path:
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def generated_data_dir() -> Path:
    return ensure_dir(project_root() / "data" / "generated")


def screenshot_dir() -> Path:
    return ensure_dir(project_root() / "screenshots")
