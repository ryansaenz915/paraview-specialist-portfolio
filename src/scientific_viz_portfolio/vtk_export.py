"""VTK/PyVista export helpers."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pyvista as pv


def _validate_same_shape(arrays: dict[str, np.ndarray]):
    shapes = {k: np.asarray(v).shape for k, v in arrays.items()}
    unique_shapes = set(shapes.values())
    if len(unique_shapes) != 1:
        raise ValueError(f"All arrays must share shape. Found: {shapes}")
    shape = next(iter(unique_shapes))
    if len(shape) != 3:
        raise ValueError(f"Expected 3D arrays, got {shape}")
    return shape


def export_uniform_grid_vti(
    output_path: Path | str,
    scalar_fields: dict[str, np.ndarray],
    origin: tuple[float, float, float] = (0.0, 0.0, 0.0),
    spacing: tuple[float, float, float] = (1.0, 1.0, 1.0),
):
    shape = _validate_same_shape(scalar_fields)
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    grid = pv.ImageData(dimensions=shape)
    grid.origin = origin
    grid.spacing = spacing

    for name, arr in scalar_fields.items():
        grid.point_data[name] = np.asarray(arr, dtype=float).ravel(order="F")

    grid.save(output)
    return output


def export_structured_grid_vtk(
    output_path: Path | str,
    x: np.ndarray,
    y: np.ndarray,
    z: np.ndarray,
    point_data: dict[str, np.ndarray] | None = None,
):
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    grid = pv.StructuredGrid(x, y, z)
    if point_data:
        for name, arr in point_data.items():
            data = np.asarray(arr, dtype=float)
            if data.shape != x.shape:
                raise ValueError(f"Point data '{name}' shape {data.shape} != grid shape {x.shape}")
            grid.point_data[name] = data.ravel(order="F")

    grid.save(output)
    return output
