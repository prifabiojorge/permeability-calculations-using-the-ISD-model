# Plan 2 Round D - Clustering

## Scope

Ward clustering is the primary unsupervised partition. It is descriptive, not predictive, and does not by itself define mechanistic states or causal pathways.

## Selection

- Selected k for descriptive comparison: 3.
- Status: STABLE_CANDIDATE.
- Reason: Smallest k satisfying silhouette >= 0.25, median ARI >= 0.75, and median consensus >= 0.70.
- Silhouette: 0.468; median bootstrap ARI: 0.780; median consensus fraction: 0.920.
- Gaussian mixture agreement with Ward at k=3: ARI=0.650.
- HDBSCAN found 3 dense clusters but marked 41/138 points as noise (relative validity=0.069). Its ARI=1.000 is conditional on non-noise points and is not global confirmation of a complete partition.
- Gaussian mixture and HDBSCAN are method sensitivities; they do not override the Ward selection.
- The next phase must compare labels with ordered change points before any state name is assigned.
