from __future__ import annotations

from pathlib import Path

import numpy as np
import pyvista as pv

from scientific_viz_portfolio.io_utils import ensure_dir, generated_data_dir
from scientific_viz_portfolio.synthetic_fields import create_molecular_property_volume, create_uncertainty_surface
from scientific_viz_portfolio.vtk_export import export_structured_grid_vtk, export_uniform_grid_vti


def test_ensure_dir_creates_directory(tmp_path: Path) -> None:
    target = tmp_path / "nested" / "output"
    created = ensure_dir(target)
    assert created.exists()
    assert created.is_dir()


def test_export_uniform_grid_vti_writes_file() -> None:
    out_file = generated_data_dir() / "test_molecular_export.vti"
    fields, meta = create_molecular_property_volume(shape=(14, 16, 18), seed=7)
    export_uniform_grid_vti(out_file, fields, origin=meta["origin"], spacing=meta["spacing"])

    assert out_file.exists()
    mesh = pv.read(out_file)
    assert mesh.dimensions == (14, 16, 18)
    assert "binding_affinity_proxy" in mesh.array_names


def test_export_structured_grid_vtk_writes_file() -> None:
    out_file = generated_data_dir() / "test_uncertainty_export.vtk"
    fields, _ = create_uncertainty_surface(nx=32, ny=28)

    export_structured_grid_vtk(
        out_file,
        fields["x"],
        fields["y"],
        fields["prediction"],
        point_data={
            "uncertainty": fields["uncertainty"],
            "risk_score": fields["risk_score"],
        },
    )

    assert out_file.exists()
    mesh = pv.read(out_file)
    assert mesh.n_points == fields["x"].size
    assert "uncertainty" in mesh.array_names
    assert np.isfinite(np.asarray(mesh["risk_score"])) .all()
