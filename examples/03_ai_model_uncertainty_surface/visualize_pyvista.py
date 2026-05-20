from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pyvista as pv

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from scientific_viz_portfolio.plotting import camera_preset, output_image_path


def main() -> None:
    data_file = ROOT / "data" / "generated" / "ai_model_uncertainty_surface.vtk"
    if not data_file.exists():
        raise FileNotFoundError(f"Missing {data_file}. Run generate_data.py first.")

    output_dir = ROOT / "examples" / "03_ai_model_uncertainty_surface" / "outputs"

    mesh = pv.read(data_file)

    p = pv.Plotter(off_screen=True)
    p.add_mesh(mesh, scalars="uncertainty", cmap="magma", show_scalar_bar=True)
    p.add_text("Uncertainty Surface", font_size=12)
    p.camera_position = camera_preset("surface")
    p.screenshot(output_image_path(output_dir, "uncertainty_surface.png"))
    p.close()

    points = mesh.points
    x_vals = np.sort(np.unique(points[:, 0]))
    y_vals = np.sort(np.unique(points[:, 1]))
    nx = x_vals.size
    ny = y_vals.size

    uncertainty = np.asarray(mesh["uncertainty"]).reshape((nx, ny), order="F")
    risk = np.asarray(mesh["risk_score"]).reshape((nx, ny), order="F")

    fig, ax = plt.subplots(figsize=(7, 5), dpi=140)
    cf = ax.contourf(x_vals, y_vals, risk.T, levels=16, cmap="viridis")
    ax.contour(x_vals, y_vals, uncertainty.T, levels=8, colors="white", linewidths=0.7)
    ax.set_title("Risk Contours")
    ax.set_xlabel("Parameter 1")
    ax.set_ylabel("Parameter 2")
    fig.colorbar(cf, ax=ax, label="Risk Score")
    fig.tight_layout()
    fig.savefig(output_image_path(output_dir, "risk_contours.png"))
    plt.close(fig)

    print(f"Saved screenshots to {output_dir}")


if __name__ == "__main__":
    main()
