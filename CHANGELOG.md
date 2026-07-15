# Changelog

## Unreleased

- Added the PBC-aware lipid-specific CNFD contact analysis, compact enrichment,
  hydrogen-bond, chemical-contact, persistence, and cutoff-sensitivity outputs.
- Added Figure S9 and two diagnostic panels for species-resolved interactions.
- Added repository gates for three-replica, 46-window lipid-specific coverage
  and the prespecified component-selective association decision.
- Recorded the version-specific Zenodo DOI for archived release `v2.0.1`.

## v2.0.1

- Set `nstexpanded = 1000` explicitly in the simulated-tempering production template and representative window MDP.
- Extended the protocol gate so a missing `nstexpanded` value fails validation before release.

## v2.0.0

- Reframed the package for the JPC B manuscript and added a machine-readable release contract.
- Replaced legacy permeability outputs with the primary numerical-ACF/Hummer calculation and the fitted-PACF sensitivity calculation.
- Added audited system metadata, comparator profiles, PBC-aware structural summaries, and the compact exploratory-state package used for Figures S7-S8.
- Archived only representative inputs and processed data; production trajectories remain available on reasonable request because of their size.
- Removed legacy RNEMD and MSD material from the canonical release surface.

## v1.0.2 and earlier

Legacy JCIM-oriented releases are retained as historical records and are superseded by the v2 series for the current manuscript.
