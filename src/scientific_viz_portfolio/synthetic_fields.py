"""Synthetic scientific fields for portfolio examples."""

from __future__ import annotations

from typing import Any

import numpy as np


def _axes_from_shape(shape: tuple[int, int, int], extent: tuple[float, float] = (-1.0, 1.0)):
    lo, hi = extent
    return (
        np.linspace(lo, hi, shape[0]),
        np.linspace(lo, hi, shape[1]),
        np.linspace(lo, hi, shape[2]),
    )


def create_gaussian_blob_field(
    shape: tuple[int, int, int] = (64, 64, 64),
    blobs: list[dict[str, Any]] | None = None,
    gradient: tuple[float, float, float] = (0.0, 0.0, 0.0),
    noise_scale: float = 0.0,
    seed: int = 0,
):
    rng = np.random.default_rng(seed)
    x, y, z = _axes_from_shape(shape)
    xx, yy, zz = np.meshgrid(x, y, z, indexing="ij")

    if blobs is None:
        blobs = [
            {"center": (-0.3, 0.2, -0.1), "sigma": 0.22, "amplitude": 1.0},
            {"center": (0.3, -0.2, 0.3), "sigma": 0.18, "amplitude": 0.8},
        ]

    field = np.zeros(shape, dtype=float)
    for b in blobs:
        cx, cy, cz = b["center"]
        sigma = float(b["sigma"])
        amp = float(b["amplitude"])
        d2 = (xx - cx) ** 2 + (yy - cy) ** 2 + (zz - cz) ** 2
        field += amp * np.exp(-d2 / (2.0 * sigma**2))

    gx, gy, gz = gradient
    field += gx * xx + gy * yy + gz * zz
    if noise_scale > 0.0:
        field += noise_scale * rng.normal(size=shape)

    metadata = {
        "shape": shape,
        "extent": (-1.0, 1.0),
        "blobs": blobs,
        "gradient": gradient,
        "noise_scale": noise_scale,
    }
    return field, metadata


def create_molecular_property_volume(shape: tuple[int, int, int] = (64, 64, 64), seed: int = 13):
    x, y, z = _axes_from_shape(shape, extent=(-1.5, 1.5))
    xx, yy, zz = np.meshgrid(x, y, z, indexing="ij")

    binding_affinity_proxy, _ = create_gaussian_blob_field(
        shape=shape,
        blobs=[
            {"center": (-0.6, 0.35, -0.2), "sigma": 0.42, "amplitude": 1.2},
            {"center": (0.45, -0.3, 0.3), "sigma": 0.30, "amplitude": 0.85},
            {"center": (0.25, 0.25, -0.6), "sigma": 0.25, "amplitude": 0.65},
        ],
        gradient=(0.10, -0.04, 0.08),
        noise_scale=0.03,
        seed=seed,
    )

    permeability_proxy, _ = create_gaussian_blob_field(
        shape=shape,
        blobs=[
            {"center": (-0.2, -0.4, 0.3), "sigma": 0.35, "amplitude": 0.95},
            {"center": (0.6, 0.1, -0.5), "sigma": 0.22, "amplitude": 0.70},
        ],
        gradient=(-0.05, 0.10, 0.03),
        noise_scale=0.02,
        seed=seed + 1,
    )

    radius = np.sqrt(xx**2 + yy**2 + zz**2)
    uncertainty = 0.08 + 0.35 * (radius / radius.max()) + 0.08 * np.abs(np.sin(2.0 * xx) * np.cos(1.6 * yy))
    uncertainty = np.clip(uncertainty, 0.0, None)

    spacing = (
        float((x[-1] - x[0]) / (shape[0] - 1)),
        float((y[-1] - y[0]) / (shape[1] - 1)),
        float((z[-1] - z[0]) / (shape[2] - 1)),
    )

    fields = {
        "binding_affinity_proxy": binding_affinity_proxy,
        "permeability_proxy": permeability_proxy,
        "uncertainty": uncertainty,
    }
    metadata = {
        "origin": (float(x[0]), float(y[0]), float(z[0])),
        "spacing": spacing,
        "shape": shape,
    }
    return fields, metadata


def create_physiology_flow_field(shape: tuple[int, int, int] = (56, 56, 96), seed: int = 17):
    rng = np.random.default_rng(seed)
    x, y, z = _axes_from_shape(shape, extent=(-1.0, 1.0))
    xx, yy, zz = np.meshgrid(x, y, z, indexing="ij")

    centerline_y = 0.25 * np.sin(np.pi * zz)
    radius = 0.75
    radial = np.sqrt(xx**2 + (yy - centerline_y) ** 2)
    inside = radial <= radius

    profile = np.clip(1.0 - (radial / radius) ** 2, 0.0, None)
    velocity_z = 1.8 * profile
    velocity_x = 0.12 * np.sin(np.pi * zz) * profile
    velocity_y = 0.12 * np.cos(np.pi * zz) * profile

    velocity_x += 0.01 * rng.normal(size=shape)
    velocity_y += 0.01 * rng.normal(size=shape)
    velocity_z += 0.015 * rng.normal(size=shape)

    velocity_x *= inside
    velocity_y *= inside
    velocity_z *= inside

    pressure = 1.2 - 0.9 * (zz + 1.0) / 2.0 + 0.15 * radial
    pressure = np.where(inside, pressure, np.nan)

    wall_distance = np.clip(radius - radial, 0.0, None)
    wall_shear_proxy = np.where(inside, np.exp(-6.0 * wall_distance), 0.0)

    spacing = (
        float((x[-1] - x[0]) / (shape[0] - 1)),
        float((y[-1] - y[0]) / (shape[1] - 1)),
        float((z[-1] - z[0]) / (shape[2] - 1)),
    )

    fields = {
        "velocity_x": velocity_x,
        "velocity_y": velocity_y,
        "velocity_z": velocity_z,
        "pressure": np.nan_to_num(pressure, nan=float(np.nanmean(pressure))),
        "wall_shear_proxy": wall_shear_proxy,
        "inside_channel": inside.astype(float),
    }
    metadata = {
        "origin": (float(x[0]), float(y[0]), float(z[0])),
        "spacing": spacing,
        "shape": shape,
        "channel_radius": radius,
    }
    return fields, metadata


def create_uncertainty_surface(nx: int = 120, ny: int = 120, seed: int = 23):
    rng = np.random.default_rng(seed)
    x = np.linspace(0.0, 1.0, nx)
    y = np.linspace(0.0, 1.0, ny)
    xx, yy = np.meshgrid(x, y, indexing="ij")

    prediction = (
        1.2 * np.exp(-((xx - 0.35) ** 2 + (yy - 0.55) ** 2) / 0.03)
        + 0.7 * np.sin(2.5 * np.pi * xx) * np.cos(1.8 * np.pi * yy)
        + 0.3 * xx
    )

    dist = np.sqrt((xx - 0.5) ** 2 + (yy - 0.5) ** 2)
    uncertainty = 0.06 + 1.8 * np.maximum(dist - 0.23, 0.0)
    uncertainty += 0.02 * np.abs(rng.normal(size=prediction.shape))
    uncertainty = np.clip(uncertainty, 0.0, None)

    risk_score = np.abs(prediction) * (1.0 + uncertainty)

    fields = {
        "x": xx,
        "y": yy,
        "prediction": prediction,
        "uncertainty": uncertainty,
        "risk_score": risk_score,
    }
    metadata = {
        "shape": prediction.shape,
        "x_range": (float(x.min()), float(x.max())),
        "y_range": (float(y.min()), float(y.max())),
    }
    return fields, metadata
