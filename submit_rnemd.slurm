#!/bin/bash
#SBATCH --job-name=CNFD_RNEMD
#SBATCH --partition=gpu-x
#SBATCH --nodes=1
#SBATCH --gpus-per-node=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32GB
#SBATCH --time=84:00:00
#SBATCH --output=logs/rnemd_%j.log
#SBATCH --error=logs/rnemd_%j.err

# ============================================================================
# RNEMD ULTRA-SLOW PULLING - CNFD MEMBRANE PERMEABILITY
# ============================================================================
# Author: jferreir / Antigravity OS
# Date: 2026-02-01
# Purpose: Characterize D_⊥(z) via reverse non-equilibrium MD
# Estimated runtime: 60-84 hours (240 ns production, z=2.3→4.6 nm)
# ============================================================================

set -e  # Exit immediately if any command fails

# ==========================
# CONFIGURATION
# ==========================
readonly SOURCE_DIR=$(pwd)
readonly WORK_DIR="/scratch/local/${SLURM_JOB_ID}_RNEMD"
export OMP_NUM_THREADS=8
export CUDA_VISIBLE_DEVICES=0

# Starting configuration (OPTIMIZED FOR z=2.3→4.6 nm)
# Using interface region (z=2.3 nm) to cover interface→core transition
readonly START_GRO="conf_23.gro"  # Window 23: z=2.3 nm (headgroups/interface)
readonly TOPOLOGY="topol.top"
readonly INDEX="index.ndx"
readonly MDP_FILE="rnemd_pull.mdp"

# ==========================
# CLEANUP FUNCTION
# ==========================
cleanup() {
    echo "============================================"
    echo "Iniciando backup dos arquivos de output..."
    echo "============================================"
    
    if [ -d "${WORK_DIR}" ]; then
        cd "${WORK_DIR}"
        
        # Critical files for analysis
        echo "Copiando arquivos CRÍTICOS para análise..."
        cp -v rnemd_pull_pullf.xvg "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v rnemd_pull_pullx.xvg "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v rnemd_pull.log "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v rnemd_pull.edr "${SOURCE_DIR}/" 2>/dev/null || true
        
        # Structure files
        echo "Copiando arquivos de estrutura..."
        cp -v rnemd_pull.gro "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v rnemd_pull.tpr "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v rnemd_pull.cpt "${SOURCE_DIR}/" 2>/dev/null || true
        
        # Compressed trajectory (LARGE FILE - ~50 GB)
        echo "Copiando trajetória comprimida (pode demorar)..."
        cp -v rnemd_pull.xtc "${SOURCE_DIR}/" 2>/dev/null || true
        
        # Diagnostic
        echo ""
        echo "Arquivos presentes no scratch antes da remoção:"
        ls -lh
        
        # Remove scratch directory
        cd /tmp
        rm -rf "${WORK_DIR}"
        echo "Limpeza concluída."
    else
        echo "Erro: Diretório de trabalho ${WORK_DIR} não encontrado."
    fi
}
trap cleanup EXIT

# ==========================
# MODULE LOADING
# ==========================
echo "============================================"
echo "Carregando módulos GROMACS..."
echo "============================================"
module purge 2>/dev/null || true
module load gnu12/12.2.0 openmpi4/4.1.4 gromacs/2024.3-gcc-12.2.0-cuda-12.2

# Check if GROMACS loaded successfully
if ! command -v gmx_mpi &> /dev/null; then
    echo "ERRO: gmx_mpi não encontrado. Verifique módulos."
    exit 1
fi

echo "✓ GROMACS carregado: $(which gmx_mpi)"

# ==========================
# SETUP WORKING DIRECTORY
# ==========================
echo ""
echo "============================================"
echo "Configurando diretório de trabalho..."
echo "============================================"
mkdir -p "${WORK_DIR}"
cd "${WORK_DIR}"
echo "Working directory: ${WORK_DIR}"

# Copy necessary files
echo "Copiando arquivos de entrada..."
cp "${SOURCE_DIR}/${TOPOLOGY}" .
cp "${SOURCE_DIR}/${INDEX}" .
cp "${SOURCE_DIR}/${START_GRO}" .
cp "${SOURCE_DIR}/${MDP_FILE}" .

# Copy force field parameters (toppar directory)
if [ -d "${SOURCE_DIR}/toppar" ]; then
    echo "Copiando diretório toppar..."
    cp -r "${SOURCE_DIR}/toppar" .
else
    echo "AVISO: toppar/ não encontrado. Esperando que topol.top seja standalone."
fi

# Verify critical files exist
for file in "${TOPOLOGY}" "${INDEX}" "${START_GRO}" "${MDP_FILE}"; do
    if [ ! -f "$file" ]; then
        echo "ERRO: Arquivo $file não encontrado!"
        exit 1
    fi
done
echo "✓ Todos os arquivos de entrada presentes."

# ==========================
# GROMPP: CREATE TPR FILE
# ==========================
echo ""
echo "============================================"
echo "Executando grompp (criando TPR)..."
echo "============================================"
gmx_mpi grompp \
    -f "${MDP_FILE}" \
    -c "${START_GRO}" \
    -r "${START_GRO}" \
    -p "${TOPOLOGY}" \
    -n "${INDEX}" \
    -o rnemd_pull.tpr \
    -v \
    -maxwarn 1

if [ $? -ne 0 ]; then
    echo "ERRO: grompp falhou. Verifique logs acima."
    exit 1
fi
echo "✓ TPR file criado: rnemd_pull.tpr"

# ==========================
# MDRUN: PRODUCTION (200 NS)
# ==========================
echo ""
echo "============================================"
echo "Iniciando MDRUN (240 ns de produção)..."
echo "Tempo estimado: 60-84 horas"
echo "Cobertura: z = 2.3 → 4.6 nm (interface → core)"
echo "Progresso pode ser monitorado em:"
echo "  tail -f ${SOURCE_DIR}/logs/rnemd_${SLURM_JOB_ID}.log"
echo "============================================"
echo "INÍCIO: $(date)"

gmx_mpi mdrun \
    -v \
    -deffnm rnemd_pull \
    -ntomp 8 \
    -nb gpu \
    -pme gpu \
    -bonded gpu \
    -gpu_id 0 \
    -pin on

if [ $? -ne 0 ]; then
    echo "ERRO: mdrun falhou. Verifique logs."
    exit 1
fi

echo ""
echo "FIM: $(date)"
echo "✓ Simulação RNEMD concluída!"

# ==========================
# POST-PROCESSING
# ==========================
echo ""
echo "============================================"
echo "Pós-processamento rápido..."
echo "============================================"

# Check if pullf.xvg was generated
if [ -f "rnemd_pull_pullf.xvg" ]; then
    echo "✓ rnemd_pull_pullf.xvg detectado ($(du -h rnemd_pull_pullf.xvg | cut -f1))"
    wc -l rnemd_pull_pullf.xvg
else
    echo "AVISO: rnemd_pull_pullf.xvg NÃO ENCONTRADO!"
fi

if [ -f "rnemd_pull_pullx.xvg" ]; then
    echo "✓ rnemd_pull_pullx.xvg detectado ($(du -h rnemd_pull_pullx.xvg | cut -f1))"
    wc -l rnemd_pull_pullx.xvg
else
    echo "AVISO: rnemd_pull_pullx.xvg NÃO ENCONTRADO!"
fi

# Quick energy analysis
if [ -f "rnemd_pull.edr" ]; then
    echo ""
    echo "Extração de energia total (diagnóstico)..."
    echo "Total-Energy" | gmx_mpi energy -f rnemd_pull.edr -o energy_total.xvg 2>/dev/null || true
    if [ -f "energy_total.xvg" ]; then
        echo "✓ energy_total.xvg gerado (verificar conservação de energia)"
    fi
fi

echo ""
echo "============================================"
echo "✓✓✓ JOB RNEMD COMPLETO ✓✓✓"
echo "============================================"
echo "Próximos passos:"
echo "  1. Verificar logs: logs/rnemd_${SLURM_JOB_ID}.log"
echo "  2. Executar análise: python analyze_rnemd.py"
echo "  3. Gerar D_⊥(z) profile e integrar no ISD model"
echo "============================================"

exit 0
