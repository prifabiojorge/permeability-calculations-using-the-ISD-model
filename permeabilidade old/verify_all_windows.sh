#!/bin/bash

echo "======================================================================"
echo "VERIFICANDO COMPLETUDE DAS 10 JANELAS ESTENDIDAS"
echo "======================================================================"
echo ""

CRITICAL_WINDOWS=(70 13 8 14 74 65 61 59 54 72)

for i in "${CRITICAL_WINDOWS[@]}"; do
    WINDOW_DIR="window_extended_${i}"
    PULLF_FILE="${WINDOW_DIR}/umbrella_final_${i}.part0002_pullf.xvg"
    
    if [ -f "${PULLF_FILE}" ]; then
        FRAMES=$(grep -v "^[@#]" ${PULLF_FILE} | wc -l)
        FIRST_TIME=$(grep -v "^[@#]" ${PULLF_FILE} | head -1 | awk '{print $1}')
        LAST_TIME=$(grep -v "^[@#]" ${PULLF_FILE} | tail -1 | awk '{print $1}')
        
        echo "✅ Window ${i}:"
        echo "   Frames: ${FRAMES}"
        echo "   Time range: ${FIRST_TIME} - ${LAST_TIME} ps"
        echo ""
    else
        echo "❌ Window ${i}: ARQUIVO FALTANDO!"
        echo ""
    fi
done

echo "======================================================================"
echo "VERIFICAÇÃO COMPLETA"
echo "======================================================================"

