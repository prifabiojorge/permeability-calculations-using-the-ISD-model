# Plan 2 Round E - Robustness Audit

## Scope

This is a sensitivity audit of an exploratory, descriptive segmentation. It is not predictive and does not validate a permeability model for new molecules.

## Tests

- Feature substitutions test redundancy and the derived-resistance formulation.
- Scaling, Hummer/PACF diffusion, leave-one-compound-out, endpoint exclusion, and leave-one-replica-out are reported without selecting the most favorable result.
- Leave-one-replica-out changes only structural descriptors; the PMF/D profiles are frozen and therefore this is not full simulation-level uncertainty propagation.
- PACF boundaries use the F1-selected Hummer penalty unchanged; the audit tests estimator sensitivity at fixed complexity.

## Outcome

- Clustering scenarios marked SENSITIVE (ARI target < 0.65): F2_resistance, F2_contact, F1_standard_scaler, leave_one_compound_CNFD, leave_one_replica_CNFD_1, leave_one_replica_CNFD_3.
- Hummer-to-PACF boundary comparisons marked SENSITIVE (> 0.20 nm): 2/9.
- Any sensitivity is retained as ambiguity. It prevents a claim that the corresponding state order or boundary is invariant.

## Interpretation boundary

Only patterns surviving this audit can be described as robustly supported within this dataset. All state labels remain provisional, descriptive, and non-predictive.
