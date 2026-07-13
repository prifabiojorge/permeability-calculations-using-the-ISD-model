# Plan 2 Round A - Analysis Matrix Build

- Primary state-discovery unit: one compound-window row (138 rows).
- Replica-window rows: 414; reserved for structural robustness, not molecular sample-size inflation.
- PMF and diffusion were interpolated from frozen Phase 5 profiles at PBC-aware z values.
- No profile extrapolation is permitted. One outermost CNFD PMF point may be edge-clipped within 0.025 nm and is flagged in the matrix.
- Integrated P_eff is rechecked against Phase 5 but intentionally excluded from the feature matrix.
- Primary diffusion: numerical ACF/Hummer; PACF columns are sensitivity-only.
