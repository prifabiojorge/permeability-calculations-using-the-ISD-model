# CNFD Membrane Permeability - Reproducibility Package

This repository contains all essential data, scripts, and input files required to reproduce the results of the study "Mechanistic characterization of CNFD membrane permeation via simulated tempering-enhanced umbrella sampling" submitted to the Journal of Chemical Information and Modeling.

## Contents

- `data/`: Processed simulation data (PMF profiles, position-dependent diffusion coefficients)
- `inputs/`: GROMACS input files (.mdp), topology files (.top, .itp), initial structures (.gro), and molecular structure files (.mol2, .sdf)
- `scripts/`: Python and Bash scripts for data analysis and figure generation
- `figures/`: Generated publication figures (if any)
- `manuscript/`: Manuscript source files (optional)

## Requirements

- GROMACS 2024.3 (or compatible version)
- Python ≥ 3.11 with NumPy, SciPy, Matplotlib
- Bash shell (for workflow scripts)

## Reproducing the Simulation Pipeline

### 1. Topology and Force Field Parameters

The CHARMM36m force field parameters for CNFD (6b,7-dihydro-5H-cyclopenta[b]naphtho[2,1-d]furan-5,6(9aH)-dione) are provided in `inputs/topologies/cnfd.itp` and `inputs/topologies/cnf_ffbonded.itp`. These files were generated via CGenFF with RESP charges.

The molecular structure of CNFD is available in machine-readable formats:
- SMILES: `c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2`
- MOL2: `inputs/structures/cnfd.mol2`
- SDF: `inputs/structures/CNFD.sdf`

### 2. System Setup and Equilibration

Input files for system minimization and equilibration are in `inputs/gromacs/`:
- `em.mdp`: Energy minimization parameters
- `em_vacuum.mdp`: Vacuum minimization parameters
- `em_vacuum.gro`: Initial coordinates after minimization

### 3. Simulated Tempering-Enhanced Umbrella Sampling (ST-eUS)

The key innovation of this study is the use of simulated tempering to enhance convergence of umbrella sampling. The ST-eUS parameters are defined in `inputs/gromacs/template_prod_steus.mdp`:

- `simulated-tempering = yes`
- `sim-temp-low = 310.15 K`
- `sim-temp-high = 374.15 K`
- `temperature-lambdas = 0.0 0.125 0.25 0.375 0.5 0.625 0.75 0.875 1.0`
- `integrator = md-vv`

Example production and equilibration files for window 0 are provided: `umbrella_equil_0.mdp` and `umbrella_prod_0.mdp`.

### 4. Processed Data

- PMF profiles: `data/pmf/pmf_replica1.xvg` (additional replicas available upon request)
- Position-dependent diffusion coefficients: `data/diffusion/diffusion_profile.dat` (PACF method), `data/diffusion/diffusion_profile_msd.dat` (MSD method), `data/diffusion/diffusion_profile_pacf.dat` (PACF replica 1)

### 5. Analysis Scripts

- `scripts/analysis/30_calculate_peff.py`: Calculate effective permeability from PMF and diffusion profiles
- `scripts/analysis/20_calculate_diffusion_hummer_full.py`: Compute diffusion coefficients using Hummer's method
- `scripts/analysis/25_calculate_diffusion_msd.py`: Compute diffusion coefficients using MSD
- `scripts/analysis/26_calculate_diffusion_pacf.py`: Compute diffusion coefficients using position autocorrelation function (PACF)

### 6. Reproducing Key Results

To reproduce the central finding (Peff = 0.11 cm/s):

1. Ensure all dependencies are installed.
2. Run the analysis script:
   ```bash
   cd scripts/analysis
   python 30_calculate_peff.py
   ```
   This script reads the PMF and diffusion profiles from the `data/` directory and outputs the permeability coefficient.

## Data Availability

All computational data and analysis scripts supporting this study are publicly available via Zenodo at [DOI_PENDING]. The repository includes:
- Potential of mean force profiles and position-dependent diffusion coefficients
- GROMACS input files for equilibrium MD, simulated tempering, and umbrella sampling simulations, including temperature ladder weights
- CHARMM36m force field parameters for CNFD generated via CGenFF
- Python scripts for inhomogeneous solubility–diffusion model calculations and figure generation
- Initial system coordinates (.gro) and topology files (.top)

## License

This work is licensed under a Creative Commons Attribution 4.0 International License (CC-BY 4.0). See the `LICENSE` file for details.

## Citation

If you use this data or code in your research, please cite the original manuscript (currently under review at JCIM) and this repository.

## Contact

For questions regarding this reproducibility package, please contact the corresponding author.

---

*This package was prepared in response to JCIM editorial requirements for Data and Software Availability.*