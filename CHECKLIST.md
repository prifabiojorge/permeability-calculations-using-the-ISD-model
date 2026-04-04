# Checklist for JCIM Resubmission

## ✅ Completed Tasks

### 1. Manuscript Corrections
- [x] Added section "Data and Software Availability" before References
- [x] Fixed heading "References" (capitalization)
- [x] Updated SMILES string to correct CNFD structure
- [x] Included mention of MOL2 and SDF formats
- [x] Separated "SUPPLEMENTARY MATERIAL" from "Data and Software Availability"

### 2. Repository Structure Created
- [x] Organized directory tree for data sharing
- [x] Created README.md with reproduction instructions
- [x] Created requirements.txt for Python dependencies
- [x] Added CC-BY 4.0 LICENSE file
- [x] Created FETCH_INSTRUCTIONS.md for missing files

### 3. Data Files Collected (Local)
- [x] PMF profiles (3 replicas)
- [x] Diffusion coefficient profiles
- [x] Bootstrap analysis results
- [x] CNFD molecular structure (MOL2, SDF, SMILES)
- [x] GROMACS input file (historical RNEMD file)
- [x] Topology file (references missing ITP files)
- [x] Python analysis scripts

### 4. Scripts Organized
- [x] Main permeability calculation script (30_calculate_peff.py)
- [x] Diffusion analysis scripts (PACF, MSD)
- [x] Plotting scripts for figures
- [x] Cluster file fetch script

## 🔄 Pending Tasks

### 1. Essential Files from Cluster COARACI
- [ ] CNF.itp (CGenFF parameters for CNFD)
- [ ] Other CHARMM36m force field ITP files
- [ ] ST-eUS MDP files with temperature ladder (310-350K)
- [ ] Complete topology files with all includes
- [ ] Initial system coordinate files (.gro)

### 2. Repository Publication
- [ ] Create GitHub repository (public/private)
- [ ] Upload all files
- [ ] Connect to Zenodo for DOI generation
- [ ] Obtain private link for reviewers
- [ ] Update manuscript with actual DOI

### 3. Final Verification
- [ ] Test script execution with provided data
- [ ] Verify PMF and diffusion profiles are consistent
- [ ] Confirm P_eff = 0.11 cm/s reproduction
- [ ] Check all file paths in scripts
- [ ] Validate MOL2/SDF file correctness

### 4. Submission Package
- [ ] Update cover letter mentioning corrections
- [ ] Provide private repository link to editors
- [ ] Confirm Supporting Information (PDF) is separate
- [ ] Double-check journal formatting requirements

## 🚀 Next Steps

### Immediate (Day 1)
1. Use `fetch_cluster_files.py` or manual SSH to retrieve missing files
2. Organize retrieved files in repository structure
3. Test that all scripts run with complete dataset

### Short-term (Day 2)
1. Create GitHub repository
2. Upload all files
3. Set up Zenodo integration for DOI
4. Update manuscript with DOI (replace [DOI_PENDING])

### Final (Day 3)
1. Run final reproduction test
2. Prepare cover letter with private link
3. Submit corrected manuscript to JCIM

## 📋 JCIM Requirements Verification

### Data and Software Availability Section
- [x] Exact heading "Data and Software Availability" ✓
- [x] Placed before References ✓
- [x] Includes molecular structure in machine-readable format ✓
- [x] Specifies repository (Zenodo) with placeholder ✓
- [x] Lists data categories (PMF, diffusion, scripts, inputs) ✓
- [x] Mentions software versions (GROMACS 2024.3, Python 3.11) ✓
- [x] States no proprietary data/software used ✓

### References Heading
- [x] Heading "References" present before reference list ✓
- [x] Proper capitalization ✓

### Supporting Information
- [x] Separate "SUPPLEMENTARY MATERIAL" section maintained ✓
- [x] Clear distinction between SI and data availability ✓

## 📞 Contact Points
- Cluster access: [USER]@[HOST]
- Repository setup: GitHub + Zenodo integration
- Manuscript questions: JCIM editorial office

## ⚠️ Critical Notes
1. The RNEMD MDP file included is historical; actual ST-eUS MDP files needed
2. CNF.itp is essential for reproducibility (force field parameters)
3. Temperature ladder weights for simulated tempering must be included
4. Ensure no trajectory files (>TB) are uploaded (JCIM allows exclusion)
5. Private Zenodo link required for peer review
---
<!-- Dr. F�bio Jorge de Nazar� Ferreira - fabio.ferreira@ufam.edu.br - Brazil -->
