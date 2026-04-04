#!/bin/bash

echo "=========================================="
echo "  DIAGNÓSTICO DE COORDENADAS DO PMF"
echo "=========================================="

echo ""
echo "1. Primeiras 5 linhas de dados do PMF:"
head -40 bsResult.xvg | grep -v "^[@#]" | head -5

echo ""
echo "2. Últimas 5 linhas de dados do PMF:"
tail -5 bsResult.xvg

echo ""
echo "3. Verificando arquivos tpr das janelas:"
if [ -d ../window_final_0 ]; then
    cd ../window_final_0
    echo "MEMB" | gmx_mpi traj -s umbrella_final_0.tpr -f umbrella_final_0.xtc \
                              -com -b 0 -e 0 -ox temp_frame0.xvg -quiet 2>/dev/null
    
    if [ -f temp_frame0.xvg ]; then
        Z_MEMB=$(grep -v "^[@#]" temp_frame0.xvg | head -1 | awk '{print $4}')
        echo "Membrana na janela 0 (frame 0): $Z_MEMB nm"
        rm temp_frame0.xvg
    fi
    cd ../analise_big
else
    echo "⚠️  Diretório window_final_0 não encontrado"
fi

echo ""
echo "=========================================="
