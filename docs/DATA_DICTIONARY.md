# Data Dictionary

`data/pmf/` contains the three CNFD WHAM PMF replicas. Each profile is independently referenced to the mean bulk-water region at `z >= 3.5 nm` before averaging.

`data/diffusion/diffusion_profile.dat` is the primary numerical-ACF position-dependent diffusion profile. `diffusion_profile_pacf.dat` is a bi-exponential PACF sensitivity treatment within the same Hummer position-autocorrelation formalism.

`data/comparators/` contains harmonized CNFD, beta-lapachone, and plumbagin PMF and diffusion profiles, plus PBC-aware hydration, lipid-contact, and orientation summaries. Simulated intrinsic lipid-phase permeability and experimental cellular or intestinal transport values remain distinct observables.

`analysis/exploratory_states/` contains frozen matrices, reproducibility contracts, state assignments, boundaries, robustness outputs, and the two supporting figures from the exploratory multivariate analysis.
