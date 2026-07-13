# Harmonized naphthoquinone comparator data

These files support the bounded CNFD/beta-lapachone/plumbagin comparison in the
revised manuscript.

- `harmonized_permeability_results.tsv`: canonical PMF, diffusion, resistance,
  and intrinsic-permeability results under one half-bilayer convention.
- `*_pmf_bulk_normalized.tsv`: PMF profiles after per-replica normalization to
  the bulk-water region and replica averaging.
- `*_diffusion_numerical_acf.dat`: primary numerical-ACF/Hummer profiles.
- `*_diffusion_biexponential_pacf.dat`: fitted-PACF sensitivity profiles from
  the same Hummer formalism.
- `pbc_aware_*_window_summary.tsv`: PBC-aware hydration, lipid-contact, and
  orientation summaries calculated from replica/window means.
- `beta_lapachone_experimental_evidence.tsv`: assay-specific literature facts
  and the limitations governing their use in the manuscript.

The simulated intrinsic `P_eff`, cellular `P_app`, intestinal-perfusion
`P_eff`, and oral bioavailability are retained as separate observables.  The
experimental entries do not calibrate the simulated values.

