# Plan 2 Round C - Linear PCA

## Scope

PCA is an exploratory, descriptive map of the frozen mechanistic feature space. It is not predictive, does not estimate P_eff for new molecules, and does not define discrete states by itself.

## Design

- F1 uses PMF, primary log10 D, hydration, and orientation.
- F2 replaces PMF/log10 D with the derived local resistance formulation.
- RobustScaler is primary; StandardScaler is a scaling sensitivity.
- Bootstrap samples contiguous four-window blocks within each compound.
- Leave-one-compound-out fits on two compounds and projects the held-out third compound; it is a descriptive geometry check, not supervised validation.

## Bootstrap loading stability

- F1_primitives_primary PC1: median |cosine| = 0.988; 5th-95th percentile = 0.781-0.999.
- F1_primitives_primary PC2: median |cosine| = 0.970; 5th-95th percentile = 0.755-0.997.
- F2_resistance_primary PC1: median |cosine| = 0.972; 5th-95th percentile = 0.796-0.999.
- F2_resistance_primary PC2: median |cosine| = 0.963; 5th-95th percentile = 0.779-0.997.

## Leave-one-compound-out loading similarity

- F1_primitives_primary PC1: mean |cosine| = 0.915; range = 0.830-0.989 across held-out compounds.
- F1_primitives_primary PC2: mean |cosine| = 0.909; range = 0.825-0.978 across held-out compounds.
- F2_resistance_primary PC1: mean |cosine| = 0.921; range = 0.793-0.993 across held-out compounds.
- F2_resistance_primary PC2: mean |cosine| = 0.868; range = 0.792-0.981 across held-out compounds.

PC1 stability is the Gate P2-G04 requirement. PC2 remains descriptive; lower-tail bootstrap and leave-one-compound-out variation are retained as uncertainty, and no state claim is made at this phase.
