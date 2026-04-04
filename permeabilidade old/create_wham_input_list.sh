#!/bin/bash
set -e

echo "======================================================================"
echo "CREATING WHAM INPUT FILE LIST"
echo "======================================================================"
echo ""

GROMACS_DIR="/home/users/jferreir/charmm-gui-5492539842/gromacs"
EXTENDED_DIR="/home/users/jferreir/charmm-gui-5492539842/gromacs/extended_windows"

> pullf_files_merged.dat

EXTENDED_WINDOWS=(70 13 8 14 74 65 61 59 54 72)

echo "Adding extended windows (15 ns)..."
for i in "${EXTENDED_WINDOWS[@]}"; do
    MERGED_FILE="${EXTENDED_DIR}/window_extended_$i/umbrella_final_${i}_pullf_merged.xvg"
    
    if [ -f "${MERGED_FILE}" ]; then
        echo "${MERGED_FILE}" >> pullf_files_merged.dat
        echo "  ✅ Window $i (extended, 15 ns)"
    else
        echo "  ❌ Window $i: merged file not found!"
    fi
done

echo ""
echo "Adding non-extended windows (10 ns)..."

for i in {0..75}; do
    # Skip extended windows
    if echo "${EXTENDED_WINDOWS[@]}" | grep -qw "$i"; then
        continue
    fi
    
    ORIGINAL_FILE="${GROMACS_DIR}/window_final_$i/umbrella_final_${i}_pullf.xvg"
    
    if [ -f "${ORIGINAL_FILE}" ]; then
        echo "${ORIGINAL_FILE}" >> pullf_files_merged.dat
    else
        echo "  ⚠️  Window $i: original file not found"
    fi
done

TOTAL=$(wc -l < pullf_files_merged.dat)

echo ""
echo "======================================================================"
echo "✅ pullf_files_merged.dat CREATED"
echo "   Total windows: ${TOTAL}"
echo "   Expected: 76 (10 extended + 66 original)"
echo "======================================================================"

if [ "$TOTAL" -ne 76 ]; then
    echo ""
    echo "⚠️  WARNING: Expected 76 windows, found ${TOTAL}"
    echo "   Please check for missing files!"
fi

