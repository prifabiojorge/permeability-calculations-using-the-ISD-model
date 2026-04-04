#!/bin/bash
set -e

module purge
module load gnu12/12.2.0
module load openmpi4/4.1.4
module load gromacs/2024.3-gcc-12.2.0-cuda-12.2

cd /home/users/jferreir/charmm-gui-5492539842/gromacs/extended_windows

echo "======================================================================="
echo "PREPARANDO ARQUIVOS PARA WHAM"
echo "======================================================================="

# Gerar tpr-files.dat se não existir
if [ ! -f "tpr-files.dat" ]; then
    echo "Gerando tpr-files.dat..."
    ls -d window_extended_* 2>/dev/null | sort -V | while read dir; do
        echo "${dir}/topol.tpr"
    done > tpr-files.dat
fi

# Verificar arquivos críticos
if [ ! -f "tpr-files.dat" ]; then
    echo "❌ ERRO: tpr-files.dat não encontrado!"
    exit 1
fi

if [ ! -f "pullf_files_merged.dat" ]; then
    echo "❌ ERRO: pullf_files_merged.dat não encontrado!"
    exit 1
fi

echo "✅ Arquivos verificados:"
echo "   - tpr-files.dat: $(wc -l < tpr-files.dat) janelas"
echo "   - pullf_files_merged.dat: $(wc -l < pullf_files_merged.dat) arquivos de força"
echo ""

echo "======================================================================="
echo "EXECUTANDO WHAM"
echo "======================================================================="
echo ""

gmx_mpi wham -it tpr-files.dat \
             -if pullf_files_merged.dat \
             -o pmf_final_extended.xvg \
             -hist histogram_final_extended.xvg \
             -bsres profile_bootstrap_final.xvg \
             -nBootstrap 200 \
             -temp 310 \
             -tol 1e-6 \
             -v

echo ""
echo "======================================================================="
echo "✅ WHAM CALCULADO COM SUCESSO"
echo "======================================================================="
echo ""
echo "Arquivos gerados:"
echo "  📊 pmf_final_extended.xvg      - Perfil de energia livre (ΔG vs Z)"
echo "  📈 histogram_final_extended.xvg - Análise de sobreposição de janelas"
echo "  📉 profile_bootstrap_final.xvg  - Estimativas de erro (bootstrap)"
echo ""

