# Example 01: Molecular Property Volume

Creates a synthetic 3D scalar landscape resembling molecular permeability, binding behavior, and uncertainty.

## Relevance
- Drug discovery and ADMET-style interpretation patterns
- Scientific asset review for AI model outputs
- Repeatable volume and isosurface generation

## Outputs
- `data/generated/molecular_property_volume.vti`
- `outputs/molecular_slice.png`
- `outputs/molecular_isosurface.png`

## Run
```bash
python examples/01_molecular_property_volume/generate_data.py
python examples/01_molecular_property_volume/visualize_pyvista.py
```
