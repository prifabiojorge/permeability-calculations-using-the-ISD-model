# CNFD lipid-specific interaction gate

Primary definition: residue contact <= 0.45 nm; local availability <= 1.20 nm.

**ARCHITECT_SPECIFIC_ASSOCIATION=NOT_DEMONSTRATED**
No lipid species met the full enrichment, replication, cutoff-robustness, event-count, continuity, and orthogonal-evidence gate.

Energy rerun is permitted only for passing species.

| species | candidate_windows | three_consecutive_windows | cutoff_direction_stable | hbond_occupancy_max | persistence_superior | localized_chemical_contact | orthogonal_evidence | specific_association_gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| POPC | 22,23,34 | False | False | 0 | False | False | False | False |
| POPE | 38,39 | False | False | 0 | False | True | True | False |
| CHL1 | 35,36,37,40 | True | False | 0.023941 | True | True | True | False |
| PSM |  | False | True | 0 | False | False | False | False |
