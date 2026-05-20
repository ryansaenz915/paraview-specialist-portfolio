from __future__ import annotations

import sys
from pathlib import Path

import pyvista as pv

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from scientific_viz_portfolio.plotting import camera_preset, output_image_path


def main() -> None:
    data_file = ROOT / "data" / "generated" / "molecular_property_volume.vti"
    if not data_file.exists():
        raise FileNotFoundError(f"Missing {data_file}. Run generate_data.py first.")

    grid = pv.read(data_file)
    output_dir = ROOT / "examples" / "01_molecular_property_volume" / "outputs"

    p1 = pv.Plotter(off_screen=True)
    p1.add_mesh(grid.slice(normal="z"), scalars="binding_affinity_proxy", cmap="viridis", show_scalar_bar=True)
    p1.add_text("Molecular Property Slice", font_size=12)
    p1.camera_position = camera_preset("iso")
    p1.screenshot(output_image_path(output_dir, "molecular_slice.png"))
    p1.close()

    contour = grid.contour(isosurfaces=3, scalars="permeability_proxy")
    p2 = pv.Plotter(off_screen=True)
    p2.add_mesh(contour, scalars="permeability_proxy", cmap="plasma", opacity=0.75, show_scalar_bar=True)
    p2.add_text("Permeability Isosurface", font_size=12)
    p2.camera_position = camera_preset("iso")
    p2.screenshot(output_image_path(output_dir, "molecular_isosurface.png"))
    p2.close()

    print(f"Saved screenshots to {output_dir}")


if __name__ == "__main__":
    main()
