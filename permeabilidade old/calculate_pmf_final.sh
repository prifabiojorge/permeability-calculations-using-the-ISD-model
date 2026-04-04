#!/bin/bash
set -e

module purge
module load gnu12/12.2.0
module load openmpi4/4.1.4
module load gromacs/2024.3-gcc-12.2.0-cuda-12.2

echo "======================================================================"
echo "CALCULATING PMF WITH WHAM (FINAL - WITH EXTENDED WINDOWS)"
echo "======================================================================"
echo ""

if [ ! -f "pullf_files_merged.dat" ]; then
    echo "❌ ERROR: pullf_files_merged.dat not found!"
    echo "   Run create_wham_input_list.sh first"
    exit 1
fi

TOTAL_WINDOWS=$(wc -l < pullf_files_merged.dat)
echo "Total windows: ${TOTAL_WINDOWS}"
echo ""

echo "Running WHAM..."
echo ""

gmx_mpi wham -if pullf_files_merged.dat \
             -o pmf_final_extended.xvg \
             -hist histogram_final_extended.dat \
             -bsres profile_bootstrap_final.xvg \
             -nBootstrap 200 \
             -temp 310 \
             -tol 1e-6 \
             -v

echo ""
echo "======================================================================"
echo "✅ WHAM CALCULATION COMPLETE"
echo "======================================================================"
echo ""
echo "Output files generated:"
echo "  📊 pmf_final_extended.xvg           - Free energy profile (ΔG vs Z)"
echo "  📈 histogram_final_extended.dat     - Window overlap analysis"
echo "  📉 profile_bootstrap_final.xvg      - Error estimates (bootstrap)"
echo ""
echo "Next steps:"
echo "  1. Plot PMF: xmgrace pmf_final_extended.xvg"
echo "  2. Check overlap: python analyze_histogram.py"
echo "  3. Extract barrier height and binding energy"
echo ""

