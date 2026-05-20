from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from scientific_viz_portfolio.io_utils import generated_data_dir
from scientific_viz_portfolio.synthetic_fields import create_uncertainty_surface
from scientific_viz_portfolio.vtk_export import export_structured_grid_vtk


def main() -> None:
    fields, _ = create_uncertainty_surface(nx=120, ny=120)
    output = generated_data_dir() / "ai_model_uncertainty_surface.vtk"
    export_structured_grid_vtk(
        output,
        fields["x"],
        fields["y"],
        fields["prediction"],
        point_data={
            "prediction": fields["prediction"],
            "uncertainty": fields["uncertainty"],
            "risk_score": fields["risk_score"],
        },
    )
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
