## v2.0.0 reproducibility package

- Replaces legacy JCIM-facing documentation with the JPC B-aligned CNFD package.
- Publishes a clean, processed-data-only archive: no raw trajectories, checkpoints, or manuscript/reviewer files.
- Adds a machine-readable release contract, independent validation gates, SHA-256 manifest, and GitHub Actions validation.
- Preserves the audited CNFD primary and PACF sensitivity estimates, CGenFF penalty provenance, comparator context, and compact exploratory-state package.
- Removes legacy unsupported diffusion/charge artifacts and documents the scope of the archived data.

Validation completed locally from a clean clone:
- `30_calculate_peff.py`
- `40_reviewer_metric_audit.py`
- `50_validate_exploratory_states.py`
- `validate_repository.py`

The included `grompp_smoke.sh` remains a final COARACI gate because GROMACS and COARACI credentials are unavailable in this local environment.