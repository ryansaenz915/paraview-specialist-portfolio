from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pyvista as pv

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from scientific_viz_portfolio.plotting import camera_preset, output_image_path


def main() -> None:
    data_file = ROOT / "data" / "generated" / "physiology_flow_field.vti"
    if not data_file.exists():
        raise FileNotFoundError(f"Missing {data_file}. Run generate_data.py first.")

    grid = pv.read(data_file)
    output_dir = ROOT / "examples" / "02_physiology_flow_field" / "outputs"

    vx = np.asarray(grid["velocity_x"])
    vy = np.asarray(grid["velocity_y"])
    vz = np.asarray(grid["velocity_z"])
    grid["velocity"] = np.column_stack((vx, vy, vz))

    source = pv.Disc(center=(0.0, 0.0, -0.95), inner=0.0, outer=0.65, normal=(0.0, 0.0, 1.0), r_res=1, c_res=20)
    stream = grid.streamlines_from_source(source, vectors="velocity", max_length=2.8)

    p1 = pv.Plotter(off_screen=True)
    p1.set_background("black")
    p1.add_mesh(stream.tube(radius=0.01), color="deepskyblue")
    p1.add_mesh(grid.outline(), color="white")
    p1.add_text("Flow Streamlines", font_size=12)
    p1.camera_position = camera_preset("flow")
    p1.screenshot(output_image_path(output_dir, "flow_streamlines.png"))
    p1.close()

    p2 = pv.Plotter(off_screen=True)
    p2.add_mesh(grid.slice(normal="z"), scalars="pressure", cmap="coolwarm", show_scalar_bar=True)
    p2.add_text("Pressure Slice", font_size=12)
    p2.camera_position = camera_preset("flow")
    p2.screenshot(output_image_path(output_dir, "pressure_slice.png"))
    p2.close()

    print(f"Saved screenshots to {output_dir}")


if __name__ == "__main__":
    main()
