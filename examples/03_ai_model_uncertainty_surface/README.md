# Example 03: AI Model Uncertainty Surface

Creates a structured surface showing model prediction, uncertainty, and risk over a scientific parameter space.

## Relevance
- AI model evaluation and scientific ML interpretation
- Uncertainty-focused review and annotation support
- Reproducible visual communication of risk regions

## Outputs
- `data/generated/ai_model_uncertainty_surface.vtk`
- `outputs/uncertainty_surface.png`
- `outputs/risk_contours.png`

## Run
```bash
python examples/03_ai_model_uncertainty_surface/generate_data.py
python examples/03_ai_model_uncertainty_surface/visualize_pyvista.py
```
