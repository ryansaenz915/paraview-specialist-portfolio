# Scientific Visualization Portfolio: ParaView-Compatible Workflows for AI Research Assets

## Short Summary
This repository demonstrates reproducible scientific visualization workflows using synthetic simulation-style datasets, VTK-compatible exports, Python visualization, and ParaView pipeline scripts.

## Candidate Positioning
This portfolio is intentionally focused on practical readiness rather than claiming deep direct ParaView tenure. It builds on adjacent experience in scientific computing, ML model development, drug discovery modeling, human physiology and physics-inspired modeling, 3D visualization, simulation-style data interpretation, Python automation, and reproducible analysis workflows.

## Why This Repo Exists
AI research projects frequently require clean visual assets, reproducible scene generation, accurate interpretation of scientific data, and consistent annotation criteria. This repo demonstrates workflows that support those needs.

## Portfolio Examples
1. Molecular Property Volume: 3D scalar field resembling molecular permeability, solubility, and ADMET-style gradients.
2. Physiology Flow Field: Vector-field visualization representing simplified flow through a biological or mechanical channel.
3. AI Model Uncertainty Surface: Surface-style visualization showing predictions, uncertainty, and high-risk regions.

## Skills Demonstrated
- VTK-compatible dataset generation
- ParaView pipeline scripting
- PyVista rendering
- Scalar fields
- Vector fields
- Streamlines
- Contours
- Isosurfaces
- Color mapping
- Camera presets
- Reproducible scientific visualization
- ML uncertainty visualization
- Scientific communication
- Asset generation for AI evaluation workflows

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python examples/01_molecular_property_volume/generate_data.py
python examples/01_molecular_property_volume/visualize_pyvista.py
```

Windows PowerShell:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python examples\01_molecular_property_volume\generate_data.py
python examples\01_molecular_property_volume\visualize_pyvista.py
```

## ParaView Usage
Generated `.vtk` and `.vti` files are ParaView-compatible.

1. Open ParaView.
2. File > Open.
3. Select a generated `.vti` or `.vtk` file.
4. Click Apply.
5. Add contour, slice, glyph, streamline, or volume rendering filters.
6. Adjust color map and camera.

## Portfolio Screenshots
See `screenshots/README.md` for placeholders and instructions.

## Survey Response Draft
A short survey response draft is included in `notes/survey_response_draft.md`.
