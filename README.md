# Permeability Calculations using the ISD Model

> **Project:** Predicting High Membrane Permeability for CNFD via Simulated Tempering-Enhanced Umbrella Sampling in an Intestinal Enterocyte Bilayer Model  
> **Journal:** Journal of Chemical Information and Modeling (JCIM)  
> **Author:** Dr. Fábio Jorge de Nazaré Ferreira — fabio.ferreira@ufam.edu.br — Brazil

This repository contains the analysis scripts, processing pipelines, and essential parameters required to reproduce the permeability ($P_{eff}$) results for the CNFD molecule as reported in our JCIM submission.

---

## 🔬 Scientific Context

The study characterizes the passive permeability of the CNFD molecule through a multi-component lipid bilayer representing an intestinal enterocyte membrane. 

### Methodology (ST-eUS + ISD)
We employ a unified pipeline for permeability characterization:
1.  **Simulated Tempering-Enhanced Umbrella Sampling (ST-eUS):** Efficient sampling of the Potential of Mean Force (PMF) along the membrane normal ($z$-axis).
2.  **Inhomogeneous Solubility-Diffusion (ISD) Model:** Integration of the PMF $F(z)$ and the local diffusion coefficient $D_{\perp}(z)$ to compute $P_{eff}$.
3.  **Diffusion Calculation:** Extraction of $D_{\perp}(z)$ from position autocorrelation functions (PACF) or the Hummer method.

---

## 📂 Repository Structure

- `30_calculate_peff.py`: Final script for $P_{eff}$ calculation via the ISD model.
- `26_calculate_diffusion_pacf.py`: Calculation of $D_{\perp}(z)$ profiles using the PACF method.
- `20_calculate_diffusion_hummer_full.py`: Cross-validation of diffusion coefficients via the Hummer method.
- `10_run_wham_full.sh`: Pipeline to run WHAM and generate the PMF profile.
- `run_pacf_analysis.sh`: Automated pipeline for the PACF diffusion analysis.
- `generate_figure1_methodology.py`: Script to reproduce Figure 1 (System & Methodology).
- `plot_figure4_validated.py`: Script to generate Figure 4 (ISD Integrand & Benchmarking).

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- NumPy, SciPy, Matplotlib
- GROMACS 2024.3+ (for initial data generation)

### Usage Example
To compute the effective permeability from existing PMF and diffusion data:
```bash
python3 30_calculate_peff.py --pmf pmf.xvg --diff diffusion.dat --temp 310.15
```

---

## 📜 Reproducibility & Data Sharing

Aligned with JCIM's Data Sharing and Reproducibility policy (doi:10.1021/acs.jcim.0c01389), we provide all machine-readable inputs and scripts. Trajectory files are excluded due to size constraints but can be provided upon request.

**Permanent Archival:** A static snapshot of this repository is available on Zenodo [DOI Placeholder].

---

## ⚖️ License
This project is licensed under the MIT License - see the LICENSE file for details.

---
<!-- Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil -->
