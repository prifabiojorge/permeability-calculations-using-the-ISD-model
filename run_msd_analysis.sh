#!/bin/bash
#=============================================================================
# run_msd_analysis.sh
# Run the MSD diffusion + P_eff pipeline on COARACI
#
# Usage:
#   cd /home/users/jferreir/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs
#   bash run_msd_analysis.sh
#
# Prerequisites:
#   - Python 3 with numpy, scipy
#   - umbrella_prod_*_pullx_full.xvg files in replica{1,2,3}/
#   - pmf_replica*_full.xvg in current dir (or analise_wham_full/)
#   - diffusion_profile.dat in current dir (for comparison)
#
# Author: jferreir
# Date: 2026-02-15
#=============================================================================

set -e

echo "============================================================"
echo "  MSD DIFFUSION + P_eff PIPELINE"
echo "  $(date)"
echo "============================================================"

# Activate conda if needed
source ~/.bashrc 2>/dev/null || true
conda activate base 2>/dev/null || true

echo ""
echo "[STEP 1/3] Checking prerequisites..."
echo "---"

# Check directory
for rep in 1 2 3; do
    dir="replica${rep}"
    if [ -d "$dir" ]; then
        n_files=$(ls ${dir}/umbrella_prod_*_pullx*.xvg 2>/dev/null | wc -l)
        echo "  ${dir}: ${n_files} pullx files"
    else
        echo "  ${dir}: NOT FOUND"
    fi
done

# Check PMF files
n_pmf=$(ls pmf_replica*_full.xvg 2>/dev/null | wc -l)
echo "  PMF files: ${n_pmf}"

# Check existing diffusion profiles
for f in diffusion_profile.dat diffusion_profile_msd.dat; do
    if [ -f "$f" ]; then
        echo "  $f: EXISTS"
    else
        echo "  $f: not yet"
    fi
done

echo ""
echo "[STEP 2/3] Running MSD analysis..."
echo "---"
python 25_calculate_diffusion_msd.py 2>&1 | tee msd_analysis.log

echo ""
echo "[STEP 3/3] Running P_eff calculation..."
echo "---"
python 30_calculate_peff.py 2>&1 | tee peff_calculation.log

echo ""
echo "============================================================"
echo "  ALL DONE"
echo "  Output files:"
echo "    diffusion_profile_msd.dat    - MSD D(z) profile"
echo "    diffusion_profile_msd_rep*.dat - Per-replica profiles"
echo "    peff_results.txt             - P_eff results"
echo "    msd_analysis.log             - Full MSD log"
echo "    peff_calculation.log         - Full P_eff log"
echo "============================================================"
echo ""
echo "To copy results to local machine:"
echo "  scp coaraci:$(pwd)/{diffusion_profile_msd.dat,peff_results.txt} ."
