# Plan 2 Round D - Multivariate Change Points

## Scope

PELT and dynamic programming are used to locate candidate multivariate transitions along ordered z profiles. They are descriptive, are not used to define states alone, and do not imply a causal molecular pathway.

## Design

- PELT l2 segmentation, minimum segment length of three windows.
- Penalty grid: 1, 2, 3, 4, 5, 6, 8, 10.
- Penalty selection by bootstrap recurrence, then minimum recurrence, then parsimony.
- Structural bootstrap resamples the three replica identities with replacement; PMF and D remain frozen compound-level profiles.
- A boundary is robust only at recurrence >= 0.80 within +/- 0.20 nm.
- Recurrence is conditional on the frozen PMF/D profiles and does not quantify force-field, PMF, or D-profile uncertainty.
- PELT and Dynp use the same l2 segmentation objective; their agreement is an optimization-consistency check, not independent validation.

## Selected profile status

- CNFD / F1_primitives_primary: ROBUST_BOUNDARIES_PRESENT; penalty=3.0; boundaries=4; minimum recurrence=1.000.
- LAP / F1_primitives_primary: ROBUST_BOUNDARIES_PRESENT; penalty=5.0; boundaries=3; minimum recurrence=1.000.
- PLU / F1_primitives_primary: ROBUST_BOUNDARIES_PRESENT; penalty=10.0; boundaries=2; minimum recurrence=1.000.
- CNFD / F2_resistance_primary: ROBUST_BOUNDARIES_PRESENT; penalty=5.0; boundaries=2; minimum recurrence=0.890.
- LAP / F2_resistance_primary: ROBUST_BOUNDARIES_PRESENT; penalty=8.0; boundaries=1; minimum recurrence=1.000.
- PLU / F2_resistance_primary: ROBUST_BOUNDARIES_PRESENT; penalty=8.0; boundaries=1; minimum recurrence=1.000.
