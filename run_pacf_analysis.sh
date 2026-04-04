#!/bin/bash
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
#=============================================================================
# run_pacf_analysis.sh
# Run the PACF diffusion + P_eff pipeline on COARACI
#
# Usage:
#   cd /home/users/jferreir/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs
#   bash run_pacf_analysis.sh
#=============================================================================

set -e

echo "============================================================"
echo "  PACF DIFFUSION + P_eff PIPELINE"
echo "  Method: D = var(z) / tau_corr(PACF fit)"
echo "  Ref: Hummer (2005) New J. Phys. 7, 34"
echo "  $(date)"
echo "============================================================"

source ~/.bashrc 2>/dev/null || true
conda activate base 2>/dev/null || true

echo ""
echo "[STEP 1/3] Prerequisites check..."
echo "---"

for rep in 1 2 3; do
    dir="replica${rep}"
    if [ -d "$dir" ]; then
        n_files=$(ls ${dir}/umbrella_prod_*_pullx*.xvg 2>/dev/null | wc -l)
        echo "  ${dir}: ${n_files} pullx files"
    else
        echo "  ${dir}: NOT FOUND"
    fi
done

n_pmf=$(ls pmf_replica*_full.xvg 2>/dev/null | wc -l)
echo "  PMF files: ${n_pmf}"

for f in diffusion_profile.dat diffusion_profile_pacf.dat; do
    if [ -f "$f" ]; then echo "  $f: EXISTS"
    else echo "  $f: not yet"; fi
done

echo ""
echo "[STEP 2/3] Running PACF analysis..."
echo "---"
python 26_calculate_diffusion_pacf.py 2>&1 | tee pacf_analysis.log

echo ""
echo "[STEP 3/3] Running P_eff calculation..."
echo "---"
python 30_calculate_peff.py 2>&1 | tee peff_calculation.log

echo ""
echo "============================================================"
echo "  ALL DONE"
echo "  Output files:"
echo "    diffusion_profile_pacf.dat     - PACF D(z) profile"
echo "    diffusion_profile_pacf_rep*.dat - Per-replica profiles"
echo "    peff_results.txt               - P_eff results (all methods)"
echo "    pacf_analysis.log              - Full PACF log"
echo "    peff_calculation.log           - Full P_eff log"
echo "============================================================"
echo ""
echo "To copy results to local machine:"
echo "  scp coaraci:$(pwd)/{diffusion_profile_pacf.dat,peff_results.txt,pacf_analysis.log} ."
