"""ParaView workflow script for physiology flow field."""

from __future__ import annotations

DATA_FILE = "data/generated/physiology_flow_field.vti"


def workflow_steps() -> list[str]:
    return [
        "Open data/generated/physiology_flow_field.vti",
        "Create velocity vector from velocity_x, velocity_y, velocity_z with Calculator",
        "Use Stream Tracer with Custom Source at the inlet",
        "Use Slice to inspect pressure",
        "Use Glyph to inspect local direction and magnitude",
        "Tune colormap/camera for consistent scientific review assets",
    ]


def main() -> None:
    try:
        from paraview.simple import Calculator, GetActiveViewOrCreate, OpenDataFile, Render, Show, Slice, StreamTracerWithCustomSource  # type: ignore

        src = OpenDataFile(DATA_FILE)
        view = GetActiveViewOrCreate("RenderView")
        Show(src, view)

        calc = Calculator(Input=src)
        calc.ResultArrayName = "velocity"
        calc.Function = "velocity_x*iHat + velocity_y*jHat + velocity_z*kHat"

        st = StreamTracerWithCustomSource(Input=calc)
        Show(st, view)

        sl = Slice(Input=src)
        Show(sl, view)
        Render(view)
    except Exception:
        for i, step in enumerate(workflow_steps(), start=1):
            print(f"{i}. {step}")


if __name__ == "__main__":
    main()
