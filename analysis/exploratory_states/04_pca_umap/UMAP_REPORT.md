# Plan 2 Round C - UMAP Diagnostic

## Scope

UMAP is a non-linear diagnostic visualization. It is not predictive, is not used to define states, and does not replace PCA, clustering stability, or change-point analysis.

## Grid

- Feature sets: F1 primitives and F2 resistance.
- n_neighbors: 8, 12, 20, 30.
- min_dist: 0.0, 0.1, 0.3.
- Seeds: 11, 29, 47, 71, 101; one CPU thread for determinism.
- Each configuration is evaluated by trustworthiness and cross-seed k-nearest-neighbor overlap.

## Canonical display

The displayed embedding is pre-specified as n_neighbors=12, min_dist=0.1, seed=11. It was not selected for visual separation.

## Canonical-display diagnostics

- F1_primitives_primary: mean trustworthiness = 0.983; mean seed kNN overlap = 0.708.
- F2_resistance_primary: mean trustworthiness = 0.977; mean seed kNN overlap = 0.723.
