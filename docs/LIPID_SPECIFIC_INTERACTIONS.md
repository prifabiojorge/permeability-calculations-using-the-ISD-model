# CNFD Lipid-Specific Interaction Analysis

This analysis resolves the PBC-aware CNFD contact metric into POPC, POPE,
cholesterol (CHL1), and PSM contributions. It reuses the three existing CNFD
ST-eUS replicas and does not require new molecular dynamics.

## Definitions

- A lipid residue is in contact when any lipid heavy atom is within 0.45 nm of
  a CNFD heavy atom.
- A lipid is locally available when any heavy atom is within 1.20 nm of CNFD.
- Species enrichment is the fraction of contacts from a lipid species divided
  by its fraction among locally available lipids, after aggregation within each
  replica and umbrella window.
- The first 2 ns are discarded only from the first 10 ns segment.
- Contact persistence is evaluated at the native 2 ps resolution in windows
  0, 15, 23, 30, 35, 40, and 45, using 0.45/0.50 nm formation/termination
  thresholds.
- Hydrogen bonds require a donor-acceptor distance no greater than 0.35 nm and
  a D-H...A angle of at least 150 degrees.

Robustness was evaluated over contact cutoffs of 0.40, 0.45, and 0.50 nm and
local-availability radii of 1.00, 1.20, and 1.50 nm. Association was classified
as preferential only when enrichment was replicated, spatially continuous,
cutoff-robust, supported by sufficient events, and accompanied by orthogonal
interaction evidence.

## Result

No lipid species passed the prespecified association gate. Cholesterol showed
the largest local enrichment, but its direction was not preserved over the
full cutoff-sensitivity grid. Hydrogen-bond occupancies were low, and median
contact durations were similar among lipid species. The analysis therefore
does not demonstrate reproducible component-selective association of CNFD.

See the machine-readable gate in
[`data/lipid_specific/cnfd_lipid_specific_gate.tsv`](../data/lipid_specific/cnfd_lipid_specific_gate.tsv)
and Figure S9 in
[`figures/supplementary/Figure_S9_CNFD_lipid_specific_contacts.png`](../figures/supplementary/Figure_S9_CNFD_lipid_specific_contacts.png).

## Reproduction Scope

The compact outputs and consolidation script are archived here. Re-running the
trajectory-level extraction requires the production trajectories, a compatible
manifest, and the optional dependencies in `requirements-lipid-specific.txt`.
Machine-specific manifests and raw trajectories are intentionally excluded.

```bash
python -m pip install -r requirements-lipid-specific.txt
python scripts/analysis/60_lipid_specific_interactions.py --help
python scripts/analysis/61_consolidate_lipid_specific.py --help
```
