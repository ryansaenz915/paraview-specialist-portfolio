from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from scientific_viz_portfolio.io_utils import generated_data_dir
from scientific_viz_portfolio.synthetic_fields import create_physiology_flow_field
from scientific_viz_portfolio.vtk_export import export_uniform_grid_vti


def main() -> None:
    fields, metadata = create_physiology_flow_field(shape=(56, 56, 96))
    output = generated_data_dir() / "physiology_flow_field.vti"
    export_uniform_grid_vti(
        output,
        {
            "velocity_x": fields["velocity_x"],
            "velocity_y": fields["velocity_y"],
            "velocity_z": fields["velocity_z"],
            "pressure": fields["pressure"],
            "wall_shear_proxy": fields["wall_shear_proxy"],
            "inside_channel": fields["inside_channel"],
        },
        origin=metadata["origin"],
        spacing=metadata["spacing"],
    )
    speed = np.sqrt(fields["velocity_x"] ** 2 + fields["velocity_y"] ** 2 + fields["velocity_z"] ** 2)
    print(f"Wrote {output}")
    print(f"Speed range: {speed.min():.3f} to {speed.max():.3f}")


if __name__ == "__main__":
    main()
