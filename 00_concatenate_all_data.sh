#!/bin/bash
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
# ============================================================================
# 00_concatenate_all_data.sh
# ============================================================================
# Concatenate part1 + part2 US pullx/pullf data for ALL replicas.
# Run from the CNFD project root on COARACI.
#
# BEFORE part2:  umbrella_prod_X_pullx.xvg  (part1 only)
# AFTER  part2:  umbrella_prod_X_part2_pullx.xvg
# OUTPUT:        umbrella_prod_X_pullx_full.xvg  (part1+part2)
#
# Usage:  bash 00_concatenate_all_data.sh
# ============================================================================

set -uo pipefail

echo "============================================================"
echo "STEP 0: CONCATENATE PART1 + PART2 DATA (ALL REPLICAS)"
echo "============================================================"
echo "Start time: $(date)"
echo ""

BASEDIR=$(pwd)
LOGFILE="${BASEDIR}/00_concat_log.txt"
> "$LOGFILE"

# ------------------------------------------------------------------
# Function: concatenate XVG files (skip headers from part2)
# ------------------------------------------------------------------
concat_xvg() {
    local part1="$1"
    local part2="$2"
    local output="$3"
    
    if [[ ! -f "$part1" ]]; then
        echo "  [WARN] Part1 not found: $part1" | tee -a "$LOGFILE"
        return 1
    fi
    
    if [[ ! -f "$part2" ]]; then
        echo "  [WARN] Part2 not found: $part2 -- using part1 only" | tee -a "$LOGFILE"
        cp "$part1" "$output"
        return 0
    fi
    
    # Count data lines
    n1=$(grep -cvE '^[#@]' "$part1" || true)
    n2=$(grep -cvE '^[#@]' "$part2" || true)
    
    # Get last time from part1 and first time from part2
    t1_last=$(grep -vE '^[#@]' "$part1" | tail -1 | awk '{print $1}')
    t2_first=$(grep -vE '^[#@]' "$part2" | head -1 | awk '{print $1}')
    
    echo "  Part1: $n1 frames (last t=$t1_last)" | tee -a "$LOGFILE"
    echo "  Part2: $n2 frames (first t=$t2_first)" | tee -a "$LOGFILE"
    
    # Concatenate: all of part1 + data lines of part2
    cat "$part1" > "$output"
    grep -vE '^[#@]' "$part2" >> "$output"
    
    n_total=$(grep -cvE '^[#@]' "$output" || true)
    echo "  Combined: $n_total frames -> $output" | tee -a "$LOGFILE"
    
    return 0
}

# ------------------------------------------------------------------
# Process each replica
# ------------------------------------------------------------------
for rep_dir in replica1 replica2 replica3; do
    echo "" | tee -a "$LOGFILE"
    echo "============================================" | tee -a "$LOGFILE"
    echo "Processing: $rep_dir" | tee -a "$LOGFILE"
    echo "============================================" | tee -a "$LOGFILE"
    
    if [[ ! -d "$rep_dir" ]]; then
        echo "  [ERROR] Directory $rep_dir not found!" | tee -a "$LOGFILE"
        continue
    fi
    
    cd "$BASEDIR/$rep_dir"
    
    # Detect number of windows
    max_win=-1
    for f in umbrella_prod_*_pullx.xvg; do
        [[ -f "$f" ]] || continue
        # Extract window number (handle both umbrella_prod_X_pullx.xvg)
        win=$(echo "$f" | sed -E 's/umbrella_prod_([0-9]+)_pullx\.xvg/\1/')
        [[ "$win" =~ ^[0-9]+$ ]] && [[ $win -gt $max_win ]] && max_win=$win
    done
    
    if [[ $max_win -lt 0 ]]; then
        echo "  [ERROR] No umbrella_prod_*_pullx.xvg files found!" | tee -a "$LOGFILE"
        cd "$BASEDIR"
        continue
    fi
    
    n_windows=$((max_win + 1))
    echo "  Detected $n_windows windows (0 to $max_win)" | tee -a "$LOGFILE"
    
    success=0
    skipped=0
    
    for i in $(seq 0 $max_win); do
        echo "" | tee -a "$LOGFILE"
        echo "  --- Window $i ---" | tee -a "$LOGFILE"
        
        # pullx
        echo "  [pullx]" | tee -a "$LOGFILE"
        if concat_xvg \
            "umbrella_prod_${i}_pullx.xvg" \
            "umbrella_prod_${i}_part2_pullx.xvg" \
            "umbrella_prod_${i}_pullx_full.xvg"; then
            success=$((success + 1))
        else
            skipped=$((skipped + 1))
        fi
        
        # pullf  
        echo "  [pullf]" | tee -a "$LOGFILE"
        concat_xvg \
            "umbrella_prod_${i}_pullf.xvg" \
            "umbrella_prod_${i}_part2_pullf.xvg" \
            "umbrella_prod_${i}_pullf_full.xvg" \
            || true
    done
    
    echo "" | tee -a "$LOGFILE"
    echo "  Summary: $success windows concatenated, $skipped skipped" | tee -a "$LOGFILE"
    
    cd "$BASEDIR"
done

echo ""
echo "============================================================"
echo "CONCATENATION COMPLETE"
echo "Log saved to: $LOGFILE"
echo "End time: $(date)"
echo "============================================================"
echo ""
echo "Next step: bash 10_run_wham_full.sh"
