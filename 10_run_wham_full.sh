#!/bin/bash
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
# ============================================================================
# 10_run_wham_full.sh
# ============================================================================
# Run gmx wham using CONCATENATED (part1+part2) pullx data for each replica.
# Must be run AFTER 00_concatenate_all_data.sh.
# Run from the CNFD project root on COARACI.
#
# Outputs:
#   analise_wham_full/pmf_replica{1,2,3}.xvg
#   analise_wham_full/hist_replica{1,2,3}.xvg
#   analise_wham_full/bsResult_replica{1,2,3}.xvg
#
# Usage:  bash 10_run_wham_full.sh
# ============================================================================

set -uo pipefail

echo "============================================================"
echo "STEP 1: RUN WHAM WITH FULL (PART1+PART2) DATA"
echo "============================================================"
echo "Start time: $(date)"
echo ""

BASEDIR=$(pwd)
OUTDIR="${BASEDIR}/analise_wham_full"
mkdir -p "$OUTDIR"

# WHAM parameters (matching original and manuscript methodology)
BTIME=2000     # Discard first 2 ns equilibration (ps)
NBOOT=50       # Bootstrap iterations for uncertainty
TEMP=310       # Temperature (K)
ZMIN=0         # Minimum z for PMF
ZMAX=4.5       # Maximum z for PMF

# ------------------------------------------------------------------
# Function: generate tpr and pullx input file lists for gmx wham
# ------------------------------------------------------------------
generate_input_lists() {
    local repdir="$1"
    local tpr_list="$2"
    local pullx_list="$3"
    
    > "$tpr_list"
    > "$pullx_list"
    
    local count=0
    local i=0
    while true; do
        # Use full pullx if available, fall back to original
        local pullx_file=""
        if [[ -f "${repdir}/umbrella_prod_${i}_pullx_full.xvg" ]]; then
            pullx_file="${repdir}/umbrella_prod_${i}_pullx_full.xvg"
        elif [[ -f "${repdir}/umbrella_prod_${i}_pullx.xvg" ]]; then
            pullx_file="${repdir}/umbrella_prod_${i}_pullx.xvg"
        else
            break  # No more windows
        fi
        
        # Find corresponding TPR
        # Try multiple naming conventions
        local tpr_file=""
        for pattern in \
            "${repdir}/umbrella_prod_${i}.tpr" \
            "${repdir}/umbrella_equil_${i}.tpr" \
            "${repdir}/03_tpr/umbrella_prod_${i}.tpr" \
            "${repdir}/03_tpr/umbrella_equil_${i}.tpr"; do
            if [[ -f "$pattern" ]]; then
                tpr_file="$pattern"
                break
            fi
        done
        
        if [[ -z "$tpr_file" ]]; then
            echo "  [WARN] No TPR found for window $i in $repdir" | tee -a "$OUTDIR/wham_log.txt"
            ((i++))
            continue
        fi
        
        echo "$tpr_file" >> "$tpr_list"
        echo "$pullx_file" >> "$pullx_list"
        ((count++))
        ((i++))
    done
    
    echo "  $count windows listed" | tee -a "$OUTDIR/wham_log.txt"
}

# ------------------------------------------------------------------
# Process each replica
# ------------------------------------------------------------------
for repnum in 1 2 3; do
    rep_dir="replica${repnum}"
    echo "" | tee -a "$OUTDIR/wham_log.txt"
    echo "============================================" | tee -a "$OUTDIR/wham_log.txt"
    echo "WHAM: Replica $repnum ($rep_dir)" | tee -a "$OUTDIR/wham_log.txt"
    echo "============================================" | tee -a "$OUTDIR/wham_log.txt"
    
    if [[ ! -d "$rep_dir" ]]; then
        echo "  [ERROR] $rep_dir not found!" | tee -a "$OUTDIR/wham_log.txt"
        continue
    fi
    
    # Generate input lists
    TPR_LIST="${OUTDIR}/tpr_replica${repnum}_full.dat"
    PULLX_LIST="${OUTDIR}/pullx_replica${repnum}_full.dat"
    
    echo "  Generating input file lists..." | tee -a "$OUTDIR/wham_log.txt"
    generate_input_lists "$rep_dir" "$TPR_LIST" "$PULLX_LIST"
    
    # Validate lists
    n_tpr=$(wc -l < "$TPR_LIST")
    n_pullx=$(wc -l < "$PULLX_LIST")
    
    if [[ $n_tpr -ne $n_pullx ]]; then
        echo "  [ERROR] Mismatch: $n_tpr TPR vs $n_pullx pullx files!" | tee -a "$OUTDIR/wham_log.txt"
        continue
    fi
    
    if [[ $n_tpr -eq 0 ]]; then
        echo "  [ERROR] No windows found!" | tee -a "$OUTDIR/wham_log.txt"
        continue
    fi
    
    echo "  Running gmx wham with $n_tpr windows..." | tee -a "$OUTDIR/wham_log.txt"
    echo "  Parameters: -b $BTIME -nBootstrap $NBOOT -temp $TEMP -min $ZMIN -max $ZMAX" | tee -a "$OUTDIR/wham_log.txt"
    
    # Run WHAM
    gmx wham \
        -it "$TPR_LIST" \
        -ix "$PULLX_LIST" \
        -o  "${OUTDIR}/pmf_replica${repnum}_full.xvg" \
        -hist "${OUTDIR}/hist_replica${repnum}_full.xvg" \
        -unit kJ \
        -b "$BTIME" \
        -nBootstrap "$NBOOT" \
        -bsres "${OUTDIR}/bsResult_replica${repnum}_full.xvg" \
        -temp "$TEMP" \
        -min "$ZMIN" \
        -max "$ZMAX" \
        2>&1 | tee -a "$OUTDIR/wham_log.txt"
    
    if [[ $? -eq 0 ]]; then
        echo "  [OK] PMF computed for replica $repnum" | tee -a "$OUTDIR/wham_log.txt"
    else
        echo "  [ERROR] WHAM failed for replica $repnum" | tee -a "$OUTDIR/wham_log.txt"
    fi
done

# ------------------------------------------------------------------
# Copy results to project root for easy transfer
# ------------------------------------------------------------------
echo "" | tee -a "$OUTDIR/wham_log.txt"
echo "============================================" | tee -a "$OUTDIR/wham_log.txt"
echo "Copying final PMFs to project root" | tee -a "$OUTDIR/wham_log.txt"
echo "============================================" | tee -a "$OUTDIR/wham_log.txt"

for repnum in 1 2 3; do
    src="${OUTDIR}/pmf_replica${repnum}_full.xvg"
    dst="${BASEDIR}/pmf_replica${repnum}_full.xvg"
    if [[ -f "$src" ]]; then
        cp "$src" "$dst"
        echo "  Copied: $dst" | tee -a "$OUTDIR/wham_log.txt"
    fi
done

echo ""
echo "============================================================"
echo "WHAM COMPLETE"
echo "Results in: $OUTDIR/"
echo "End time: $(date)"
echo "============================================================"
echo ""
echo "Next step: python 20_calculate_diffusion_hummer_full.py"
