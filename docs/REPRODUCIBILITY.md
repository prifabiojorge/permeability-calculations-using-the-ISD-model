# Reproducing the Canonical Analyses

Install the core dependencies with `python -m pip install -r requirements.txt` and run:

```bash
python scripts/analysis/30_calculate_peff.py
python scripts/analysis/40_reviewer_metric_audit.py
python scripts/validation/validate_repository.py
```

The first two commands regenerate the numerical-ACF/Hummer primary CNFD intrinsic permeability and the fitted-PACF sensitivity result from archived processed profiles. The validator checks the release contract, input topology, figures, comparator summaries, and release hygiene.

The `analysis/exploratory_states` directory preserves the frozen data and results supporting Figures S7-S8. It is exploratory, uses ordered membrane profiles rather than independent molecular samples, and does not train a predictive permeability model.

Raw production trajectories are intentionally absent from Git. They are available from the corresponding author upon reasonable request.
