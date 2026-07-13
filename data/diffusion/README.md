# CNFD diffusion-profile status

All diffusion values are stored in units of `10^-5 cm2/s`.

| File | Status | Manuscript use |
|---|---|---|
| `diffusion_profile.dat` | Numerical integration of the position ACF within the Hummer formalism | Primary |
| `diffusion_profile_pacf.dat` | Bi-exponential fit of the same position ACF/Hummer formalism | Sensitivity analysis |
The numerical-ACF and fitted-PACF files are not independent diffusion methods.
Legacy MSD and RNEMD exploratory artifacts are intentionally absent from this
canonical release. Regenerate the
reviewer-facing extrema and ratios with:

```bash
python scripts/analysis/40_reviewer_metric_audit.py
```
