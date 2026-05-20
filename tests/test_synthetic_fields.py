from __future__ import annotations

import numpy as np

from scientific_viz_portfolio.synthetic_fields import (
    create_gaussian_blob_field,
    create_molecular_property_volume,
    create_physiology_flow_field,
    create_uncertainty_surface,
)


def test_gaussian_blob_field_shape_and_finite() -> None:
    field, meta = create_gaussian_blob_field(shape=(20, 22, 24), noise_scale=0.01, seed=5)
    assert field.shape == (20, 22, 24)
    assert np.isfinite(field).all()
    assert meta["shape"] == (20, 22, 24)


def test_molecular_property_volume_fields() -> None:
    fields, meta = create_molecular_property_volume(shape=(24, 26, 28), seed=11)
    assert set(fields) == {"binding_affinity_proxy", "permeability_proxy", "uncertainty"}
    for arr in fields.values():
        assert arr.shape == (24, 26, 28)
        assert np.isfinite(arr).all()
    assert fields["uncertainty"].min() >= 0.0
    assert meta["shape"] == (24, 26, 28)


def test_physiology_flow_field_shapes_and_finite() -> None:
    fields, meta = create_physiology_flow_field(shape=(18, 20, 22))
    expected = {"velocity_x", "velocity_y", "velocity_z", "pressure", "wall_shear_proxy", "inside_channel"}
    assert set(fields) == expected
    for arr in fields.values():
        assert arr.shape == (18, 20, 22)
        assert np.isfinite(arr).all()
    assert meta["shape"] == (18, 20, 22)


def test_uncertainty_surface_non_negative() -> None:
    fields, meta = create_uncertainty_surface(nx=42, ny=38)
    assert fields["prediction"].shape == (42, 38)
    assert fields["uncertainty"].shape == (42, 38)
    assert np.isfinite(fields["prediction"]).all()
    assert np.isfinite(fields["uncertainty"]).all()
    assert fields["uncertainty"].min() >= 0.0
    assert meta["shape"] == (42, 38)
