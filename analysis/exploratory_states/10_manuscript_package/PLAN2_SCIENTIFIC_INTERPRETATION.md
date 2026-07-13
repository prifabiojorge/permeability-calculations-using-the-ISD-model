# Plan 2 Round F - Scientific Interpretation

## Scope

This exploratory analysis organizes ordered membrane-coordinate profiles for three compounds. It is not predictive, not causal, and does not establish a transferable permeability classifier.

## Supported conditional interpretation

- P2-C01: The outermost provisional segments of all three compounds are hydrated and make relatively few lipid contacts. Evidence: state_interpretation.tsv;Fig_P2_1_standardized_profiles;Fig_P2_main_mechanistic_consensus. Robustness: Feature replacement by lipid contacts retained ARI=0.785, but CNFD leave-one-replica sensitivity limits universality.
- P2-C02: CNFD and beta-lapachone reach central segments with high mean PMF (11.65 and 12.73 kJ/mol) and high mean log10 local resistance (7.93 and 7.84). Evidence: state_centroids.tsv;Fig_P2_5_energetics_state_bands;Fig_P2_6_state_centroid_heatmap. Robustness: Profile contrast is descriptive; F2_resistance partition ARI=0.468 means discrete state identity is formulation-sensitive.
- P2-C03: Plumbagin occupies a distinct favorable central regime with mean PMF -6.90 kJ/mol and mean log10 local resistance 4.83. Evidence: state_centroids.tsv;Fig_P2_5_energetics_state_bands;pacf_change_point_sensitivity.tsv. Robustness: Central profile contrast is strong, but its 1.73-nm Hummer boundary shifts by 0.203 nm with PACF and is therefore marginally sensitive.
- P2-C04: CNFD and beta-lapachone show descriptively similar outer-to-inner dehydration and lipid-contact progression, with different transition positions and barrier intensity. Evidence: state_interpretation.tsv;boundary_context.tsv;Fig_P2_main_mechanistic_consensus. Robustness: This similarity is profile-level only; StandardScaler ARI=0.634 and CNFD omission/replica tests prevent an invariant sequence claim.
- P2-C05: The proposed inner plumbagin transition near 0.67 nm is not consolidated across diffusion estimators. Evidence: consensus_boundaries.tsv;pacf_change_point_sensitivity.tsv;Fig_P2_8_robustness_panel. Robustness: The nearest PACF boundary differs by 1.265 nm; the candidate remains suggestive and is not used to segment the profile.

## Preserved discrepancies

- F2_resistance and F2_contact disagree with the primary F1 Ward partition (ARI 0.468 and 0.489).
- StandardScaler changes the partition enough to fall below the prespecified threshold (ARI 0.634).
- CNFD is sensitive to leave-one-compound-out and to omission of structural replicas 1 and 3.
- PLU boundary sensitivity is retained: the 1.73-nm displacement is 0.203 nm and the 0.67-nm candidate does not recur comparably with PACF.

## Interpretation boundary

The useful result is a restrained profile-level comparison: CNFD and beta-lapachone develop central energetic/resistance barriers, whereas plumbagin retains a favorable central PMF. The exact number and placement of discrete segments remain method-dependent. Editorial inclusion is deferred to Gate P2-G12.
