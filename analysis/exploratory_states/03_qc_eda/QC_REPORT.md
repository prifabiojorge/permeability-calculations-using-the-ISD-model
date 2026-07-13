# Plan 2 Round B - QC and Feature Freeze

## Dataset

- 138 compound-window rows from the PBC-aware Phase 2 matrix.
- No missing values or imputation in candidate features.
- Counts were retained on the raw scale: absolute skewness did not justify log1p under the prespecified rule.

## Redundancy decision

- Hydrating water oxygens versus lipid-residue contacts: Spearman rho = -0.905.
- This exceeds the 0.90 redundancy threshold in absolute value. Hydration is retained in the primary F1/F2 sets; contacts replace hydration only in explicit sensitivity sets.
- PMF, log D and log local resistance are kept in mutually exclusive formulations because local resistance is derived from PMF and D.

## Outliers

- Modified-z diagnostic flagged 24 feature-level observations. All are retained and reported; no point was removed.
- The flags concentrate in physically meaningful PMF/resistance extrema near the membrane center for CNFD/LAP, in the strongly favorable PLU interfacial PMF minimum, and in one PLU orientation value. They are not treated as corrupted measurements.

## Released feature sets

- `F1_primitives_primary`: released after hydration/contact redundancy control
- `F1_contact_sensitivity`: tests whether states depend on choosing hydration versus contacts
- `F2_resistance_primary`: uses local resistance in place of its dependent PMF/logD components
- `F2_contact_sensitivity`: tests local resistance with the alternative structural descriptor
- `F3_raw_structural_diagnostic`: retained for plots only because hydration/contact rho exceeds the redundancy threshold
