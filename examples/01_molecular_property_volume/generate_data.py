from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from scientific_viz_portfolio.io_utils import generated_data_dir
from scientific_viz_portfolio.synthetic_fields import create_molecular_property_volume
from scientific_viz_portfolio.vtk_export import export_uniform_grid_vti


def main() -> None:
    fields, metadata = create_molecular_property_volume(shape=(64, 64, 64))
    output = generated_data_dir() / "molecular_property_volume.vti"
    export_uniform_grid_vti(output, fields, origin=metadata["origin"], spacing=metadata["spacing"])
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
