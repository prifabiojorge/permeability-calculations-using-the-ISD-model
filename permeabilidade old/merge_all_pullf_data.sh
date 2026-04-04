#!/bin/bash
set -e

echo "======================================================================"
echo "MERGING ORIGINAL (0-10 ns) + EXTENDED (10-15 ns) DATA"
echo "======================================================================"
echo ""

CRITICAL_WINDOWS=(70 13 8 14 74 65 61 59 54 72)
GROMACS_DIR="/home/users/jferreir/charmm-gui-5492539842/gromacs"

for window_id in "${CRITICAL_WINDOWS[@]}"; do
    echo "Processing window ${window_id}..."
    
    WINDOW_DIR="window_extended_${window_id}"
    ORIGINAL_FILE="${GROMACS_DIR}/window_final_${window_id}/umbrella_final_${window_id}_pullf.xvg"
    EXTENDED_FILE="${WINDOW_DIR}/umbrella_final_${window_id}.part0002_pullf.xvg"
    MERGED_FILE="${WINDOW_DIR}/umbrella_final_${window_id}_pullf_merged.xvg"
    
    # Verificar se arquivos existem
    if [ ! -f "${ORIGINAL_FILE}" ]; then
        echo "  ❌ Original file missing: ${ORIGINAL_FILE}"
        continue
    fi
    
    if [ ! -f "${EXTENDED_FILE}" ]; then
        echo "  ❌ Extended file missing: ${EXTENDED_FILE}"
        continue
    fi
    
    # Extrair cabeçalho do arquivo original
    grep "^[@#]" ${ORIGINAL_FILE} > ${MERGED_FILE}
    
    # Adicionar dados originais (0-10 ns)
    grep -v "^[@#]" ${ORIGINAL_FILE} >> ${MERGED_FILE}
    
    # Adicionar dados estendidos (10-15 ns), excluindo ponto duplicado em 10000 ps
    grep -v "^[@#]" ${EXTENDED_FILE} | awk '$1 > 10000.0' >> ${MERGED_FILE}
    
    # Verificar resultado
    TOTAL_FRAMES=$(grep -v "^[@#]" ${MERGED_FILE} | wc -l)
    FIRST_TIME=$(grep -v "^[@#]" ${MERGED_FILE} | head -1 | awk '{print $1}')
    LAST_TIME=$(grep -v "^[@#]" ${MERGED_FILE} | tail -1 | awk '{print $1}')
    
    echo "  ✅ Merged file created: ${MERGED_FILE}"
    echo "     Total frames: ${TOTAL_FRAMES}"
    echo "     Time range: ${FIRST_TIME} - ${LAST_TIME} ps"
    
    # Verificar continuidade
    echo "     Last 3 frames of original:"
    grep -v "^[@#]" ${ORIGINAL_FILE} | tail -3 | awk '{printf "       %s ps: %s\n", $1, $2}'
    
    echo "     First 3 frames of extended (after merge):"
    grep -v "^[@#]" ${EXTENDED_FILE} | awk '$1 > 10000.0' | head -3 | awk '{printf "       %s ps: %s\n", $1, $2}'
    
    echo ""
done

echo "======================================================================"
echo "✅ ALL MERGES COMPLETE"
echo "======================================================================"

