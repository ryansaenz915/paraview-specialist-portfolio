"""ParaView workflow script for AI model uncertainty surface."""

from __future__ import annotations

DATA_FILE = "data/generated/ai_model_uncertainty_surface.vtk"


def workflow_steps() -> list[str]:
    return [
        "Open data/generated/ai_model_uncertainty_surface.vtk",
        "Color by uncertainty to identify out-of-domain regions",
        "Add Contour on risk_score for threshold-based review",
        "Use Plot Over Line for parameter trend interpretation",
        "Use consistent camera and colormap presets for comparison workflows",
    ]


def main() -> None:
    try:
        from paraview.simple import Contour, GetActiveViewOrCreate, OpenDataFile, Render, Show  # type: ignore

        src = OpenDataFile(DATA_FILE)
        view = GetActiveViewOrCreate("RenderView")
        Show(src, view)

        ct = Contour(Input=src)
        ct.ContourBy = ["POINTS", "risk_score"]
        ct.Isosurfaces = [0.5, 0.8, 1.1]
        Show(ct, view)
        Render(view)
    except Exception:
        for i, step in enumerate(workflow_steps(), start=1):
            print(f"{i}. {step}")


if __name__ == "__main__":
    main()
