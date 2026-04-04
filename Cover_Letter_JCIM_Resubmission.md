Cover Letter for Resubmission
Journal of Chemical Information and Modeling
Manuscript ID: [JCIM-xxxx-xxxx]

Dear Editors,

We are resubmitting the revised manuscript entitled "Predicting High Membrane Permeability for a Semi‑Synthetic Naphthoquinone Derivative Across Intestinal Enterocyte Membranes: Insights from Enhanced Sampling Molecular Dynamics" (JCIM-xxxx-xxxx) after addressing the editorial requirements.

The following editorial corrections have been made:

1. The manuscript already contains the required "Data and Software Availability" section before the References. We have verified its presence and completeness.

2. The "References" heading exists and conforms to journal style.

Additionally, we have prepared a comprehensive reproducibility package that contains all essential data, scripts, and input files required to reproduce the reported permeability coefficient (P_eff = 0.11 ± 0.03 cm/s). The package includes:

- Processed simulation data (potential of mean force profiles, position‑dependent diffusion coefficients, bootstrap uncertainty estimates) for three independent replicas.
- GROMACS input files for system setup, equilibration, and simulated‑tempering enhanced umbrella sampling (ST‑eUS) with the correct temperature ladder (9 states, 310.15–374.15 K).
- CHARMM36m force field parameters for CNFD (generated via CGenFF with RESP charges derived from B3LYP/6‑31G(d,p) electrostatic potentials with implicit solvation (CPCM, water) via the R.E.D. Server).
- Python scripts for calculating permeability via the inhomogeneous solubility–diffusion model, which when run yields P_eff = 0.1234 cm/s (within reported uncertainty).
- Full system details (lipid composition: POPC:POPE:cholesterol:PSM = 4:3:2:1, ~170,000 atoms, box dimensions ~9.5 nm × 9.5 nm × 12 nm).

The reproducibility package is available as a compressed archive (CNFD_JCIM_Repository_v2.tar.gz) and will be deposited on Zenodo upon acceptance. All personal credentials have been scrubbed, and the package uses relative paths to ensure portability.

We have also verified the molecular identity throughout the manuscript and supporting files:
- Correct SMILES: `c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2`
- Correct IUPAC name: 6b,7-dihydro-5H-cyclopenta[b]naphtho[2,1-d]furan-5,6(9aH)-dione
- Formula: C₁₅H₁₀O₃, mass 238.24 Da (contains zero chlorine).

We confirm that the manuscript and the supporting data meet JCIM's publication standards. Thank you for considering our work.

Sincerely,

Dr. F�bio Jorge de Nazar� Ferreira - fabio.ferreira@ufam.edu.br - Brazil
