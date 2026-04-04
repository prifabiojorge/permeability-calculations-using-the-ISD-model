# CNFD Membrane Permeability - Reproducibility Package

This repository contains all essential data, scripts, and input files required to reproduce the results of the study "Membrane Permeability of a Semi-Synthetic Naphthoquinone Derivative Across Intestinal Enterocyte Membranes: Insights from Enhanced Sampling Molecular Dynamics" submitted to the Journal of Chemical Information and Modeling.

## Contents

- `data/`: Processed simulation data (PMF profiles, position-dependent diffusion coefficients, bootstrap uncertainty estimates)
- `inputs/`: GROMACS input files (.mdp), topology files (.top, .itp), initial structures (.gro), and molecular structure files (.mol2, .sdf)
- `scripts/`: Python and Bash scripts for data analysis and figure generation
- `figures/`: Generated publication figures (if any)

## Requirements

- GROMACS 2024.3 (or compatible version)
- Python ≥ 3.11 with NumPy, SciPy, Matplotlib
- Bash shell (for workflow scripts)

## Simulation Parameters

### Force Field and Partial Charges
- Force field: CHARMM36m with TIP3P water model (GROMACS 2024.3)
- Partial charges: RESP charges derived via R.E.D. Server from B3LYP/6‑31G(d,p) electrostatic potentials with implicit solvation (CPCM, water), processed through CGenFF v4.6 with rounding to 0.001 e and neutrality adjustment. The final charges are provided in `inputs/topologies/cnfd.itp`.

### Topology Files

The complete set of topology files required to reproduce the simulations:

| File | Description |
|------|-------------|
| `inputs/topologies/topol.top` | Main topology file (includes all ITPs below) |
| `inputs/topologies/toppar/forcefield.itp` | CHARMM36m force field definitions |
| `inputs/topologies/toppar/CNF.itp` | CNFD ligand topology (28 atoms, CGenFF charges) |
| `inputs/topologies/toppar/POPC.itp` | 1-palmitoyl-2-oleoyl-sn-glycero-3-phosphocholine |
| `inputs/topologies/toppar/POPE.itp` | 1-palmitoyl-2-oleoyl-sn-glycero-3-phosphoethanolamine |
| `inputs/topologies/toppar/CHL1.itp` | Cholesterol |
| `inputs/topologies/toppar/PSM.itp` | N-palmitoyl-sphingomyelin |
| `inputs/topologies/toppar/TIP3.itp` | TIP3P water model |
| `inputs/topologies/toppar/POT.itp` | Potassium ion (K⁺) |
| `inputs/topologies/toppar/CLA.itp` | Chloride ion (Cl⁻) |
| `inputs/topologies/cnfd.itp` | Alternative CNFD topology (for reference) |
| `inputs/topologies/cnf_ffbonded.itp` | CNFD bonded parameters (CGenFF) |

The main topology (`topol.top`) defines the system composition:
- 1× CNF, 42× CHL1, 80× POPC, 40× POPE, 14× PSM, 27× K⁺, 27× Cl⁻, 10426× TIP3

### Membrane System
- Lipid composition: POPC:POPE:cholesterol:PSM = 4:3:2:1 molar ratio
- Total lipids: 256 (128 per leaflet)
- Water molecules: ~52,000 TIP3P
- Ions: Na⁺, K⁺, Cl⁻ approximating physiological ionic strength (150 mM total monovalent ion concentration)
- Total atoms: ~170,000
- Box dimensions: approximately 9.5 nm × 9.5 nm × 12 nm

### Umbrella Sampling Protocol
- Windows: 46 windows spanning z = -2 to +5 nm
- Force constant: 3000 kJ·mol⁻¹·nm⁻²
- Production time: 20 ns per window
- Replicas: 3 independent replicas

### Simulated Tempering (ST‑eUS)
- Temperature ladder: 9 evenly spaced states from 310.15 K to 374.15 K
- λ values: 0.0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875, 1.0
- Integrator: md‑vv (velocity‑Verlet)

Input files for equilibration and production are provided in `inputs/gromacs/`. The ST‑eUS parameters are defined in `inputs/gromacs/template_prod_steus.mdp`.

## Processed Data

- PMF profiles: `data/pmf/pmf_replica1.xvg`, `pmf_replica2.xvg`, `pmf_replica3.xvg` (full‑length profiles also available as `*_full.xvg`)
- Position‑dependent diffusion coefficients: `data/diffusion/diffusion_profile.dat` (Hummer's method), `diffusion_profile_msd.dat` (MSD), `diffusion_profile_pacf.dat` (PACF)
- Bootstrap uncertainty estimates: `data/bootstrap/bsResult_replica1.xvg`, `bsResult_replica2.xvg`, `bsResult_replica3.xvg` (full‑length also available)

## Analysis Scripts

- `scripts/analysis/30_calculate_peff.py`: Calculate effective permeability from PMF and diffusion profiles
- `scripts/analysis/20_calculate_diffusion_hummer_full.py`: Compute diffusion coefficients using Hummer's method
- `scripts/analysis/25_calculate_diffusion_msd.py`: Compute diffusion coefficients using mean‑square displacement (MSD)
- `scripts/analysis/26_calculate_diffusion_pacf.py`: Compute diffusion coefficients using position autocorrelation function (PACF)

## Reproducing Key Results

To reproduce the central finding (P_eff = 0.11 cm/s reported in the manuscript):

1. Install the required Python packages (see `requirements.txt`).
2. Run the analysis script:
   ```bash
   cd scripts/analysis
   python 30_calculate_peff.py
   ```

The script reads the PMF and diffusion profiles from the `data/` directory and outputs the permeability coefficient. Using the provided data, the script yields **P_eff = 0.1234 cm/s (replica 3 + Hummer)**, which lies within the reported uncertainty of 0.11 ± 0.03 cm/s.

## Molecular Structure of CNFD

- SMILES: `c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2`
- MOL2: `inputs/structures/cnfd.mol2`
- SDF: `inputs/structures/CNFD.sdf`

## License

This work is licensed under a Creative Commons Attribution 4.0 International License (CC‑BY 4.0). See the `LICENSE` file for details.

## Citation

If you use this data or code in your research, please cite the original manuscript (currently under review at JCIM) and this repository.

## Contact

For questions regarding this reproducibility package, please contact the corresponding author.

---

*This package was prepared in response to JCIM editorial requirements for Data and Software Availability.*