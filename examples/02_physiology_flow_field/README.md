# Example 02: Physiology Flow Field

Creates a curved-channel, physiology-inspired flow field with pressure and wall-shear proxies.

## Relevance
- Human physiology and physics-style flow interpretation
- CFD-like visual QA patterns for AI-derived assets
- Streamline, slice, and directional review workflows

## Outputs
- `data/generated/physiology_flow_field.vti`
- `outputs/flow_streamlines.png`
- `outputs/pressure_slice.png`

## Run
```bash
python examples/02_physiology_flow_field/generate_data.py
python examples/02_physiology_flow_field/visualize_pyvista.py
```
