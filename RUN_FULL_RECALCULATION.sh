#!/bin/bash
# ============================================================================
# RUN_FULL_RECALCULATION.sh
# ============================================================================
# Master script: executes the COMPLETE PMF + Diffusion recalculation pipeline.
# Run from the CNFD project root on COARACI.
#
# Pipeline:
#   Step 0: Concatenate part1+part2 pullx/pullf data
#   Step 1: Run WHAM with full data (3 replicas)
#   Step 2: Calculate diffusion profile (Hummer method)
#
# Usage:
#   bash RUN_FULL_RECALCULATION.sh 2>&1 | tee full_recalc.log
#
# After completion, download these files locally:
#   scp coaraci:~/.../cnfd/pmf_replica{1,2,3}_full.xvg .
#   scp coaraci:~/.../cnfd/diffusion_profile_full.dat .
#
# Then run locally:
#   python plot_figure4_peff.py
# ============================================================================

set -euo pipefail

echo "################################################################"
echo "#  FULL PMF + DIFFUSION RECALCULATION PIPELINE"
echo "#  $(date)"
echo "################################################################"
echo ""

echo "STEP 0: CONCATENATE DATA"
echo "------------------------"
bash 00_concatenate_all_data.sh
echo ""

echo "STEP 1: RUN WHAM"
echo "-----------------"
bash 10_run_wham_full.sh
echo ""

echo "STEP 2: CALCULATE DIFFUSION"
echo "----------------------------"
python 20_calculate_diffusion_hummer_full.py
echo ""

echo "################################################################"
echo "#  PIPELINE COMPLETE"
echo "#  $(date)"
echo "################################################################"
echo ""
echo "Download results to local machine:"
echo "  scp coaraci:$(pwd)/pmf_replica*_full.xvg ."
echo "  scp coaraci:$(pwd)/diffusion_profile_full.dat ."
echo ""
echo "Then run locally:"
echo "  python plot_figure4_peff.py"
