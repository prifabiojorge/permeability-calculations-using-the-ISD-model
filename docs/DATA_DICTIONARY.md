# Data Dictionary

`data/pmf/` contains the three CNFD WHAM PMF replicas. Each profile is independently referenced to the mean bulk-water region at `z >= 3.5 nm` before averaging.

`data/diffusion/diffusion_profile.dat` is the primary numerical-ACF position-dependent diffusion profile. `diffusion_profile_pacf.dat` is a bi-exponential PACF sensitivity treatment within the same Hummer position-autocorrelation formalism.

`data/comparators/` contains harmonized CNFD, beta-lapachone, and plumbagin PMF and diffusion profiles, plus PBC-aware hydration, lipid-contact, and orientation summaries. Simulated intrinsic lipid-phase permeability and experimental cellular or intestinal transport values remain distinct observables.

`analysis/exploratory_states/` contains frozen matrices, reproducibility contracts, state assignments, boundaries, robustness outputs, and the two supporting figures from the exploratory multivariate analysis.

`data/lipid_specific/` contains the PBC-aware species-resolved CNFD contact analysis. The replica-window table records contact and local-availability counts for POPC, POPE, CHL1, and PSM across three replicas and 46 windows. The summary, sensitivity, hydrogen-bond, chemical-contact, minimum-distance, persistence, survival, and gate tables support Figure S9 and the component-selective association decision. Empty enrichment values denote windows that did not meet the prespecified contact-frequency requirement and are not interpreted as zero enrichment.
