"""ParaView workflow script for molecular property volume.

This script is readable as documentation and runnable with pvpython if available.
"""

from __future__ import annotations

DATA_FILE = "data/generated/molecular_property_volume.vti"


def workflow_steps() -> list[str]:
    return [
        "Open data/generated/molecular_property_volume.vti",
        "Apply and inspect binding_affinity_proxy, permeability_proxy, uncertainty",
        "Add Slice filter for cross-sectional property analysis",
        "Add Contour filter on permeability_proxy",
        "Optionally use volume rendering on binding_affinity_proxy",
        "Tune colormap and camera for standardized asset capture",
    ]


def main() -> None:
    try:
        from paraview.simple import Contour, GetActiveViewOrCreate, OpenDataFile, Render, Show, Slice  # type: ignore

        src = OpenDataFile(DATA_FILE)
        view = GetActiveViewOrCreate("RenderView")
        Show(src, view)

        sl = Slice(Input=src)
        Show(sl, view)

        ct = Contour(Input=src)
        ct.ContourBy = ["POINTS", "permeability_proxy"]
        ct.Isosurfaces = [0.2, 0.5, 0.8]
        Show(ct, view)
        Render(view)
    except Exception:
        for i, step in enumerate(workflow_steps(), start=1):
            print(f"{i}. {step}")


if __name__ == "__main__":
    main()
