#!/bin/bash
# ============================================================================
# PREPARE_RNEMD.SH - Script auxiliar para preparação de RNEMD
# ============================================================================
# Author: jferreir / Antigravity OS
# Date: 2026-02-01
# Purpose: Automatizar criação de grupos de índice e verificação de pré-requisitos
# ============================================================================

set -e

echo "============================================"
echo "RNEMD PREPARATION SCRIPT"
echo "============================================"
echo ""

# ==========================
# 1. Verificar arquivos necessários
# ==========================
echo "1. Verificando arquivos de entrada..."

REQUIRED_FILES=("topol.top" "rnemd_pull.mdp" "submit_rnemd.slurm")
MISSING=0

for file in "${REQUIRED_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✓ $file"
    else
        echo "  ✗ $file - NÃO ENCONTRADO!"
        MISSING=1
    fi
done

if [ $MISSING -eq 1 ]; then
    echo ""
    echo "ERRO: Arquivos obrigatórios faltando. Verifique setup."
    exit 1
fi

# ==========================
# 2. Verificar configuração inicial
# ==========================
echo ""
echo "2. Verificando configuração inicial (.gro)..."

# Listar configurações disponíveis
echo "  Configurações .gro disponíveis:"
ls -1 conf_*.gro 2>/dev/null | head -n 10 || echo "    Nenhum conf_*.gro encontrado"

# Perguntar ao usuário qual usar
echo ""
read -p "  Digite o nome do arquivo .gro inicial (ex: conf_23.gro): " START_GRO

if [ ! -f "$START_GRO" ]; then
    echo "  ERRO: $START_GRO não encontrado!"
    exit 1
fi

echo "  ✓ Usando: $START_GRO"

# Atualizar submit_rnemd.slurm
echo "  Atualizando submit_rnemd.slurm..."
sed -i "s/readonly START_GRO=.*/readonly START_GRO=\"$START_GRO\"/" submit_rnemd.slurm
echo "  ✓ submit_rnemd.slurm atualizado"

# ==========================
# 3. Criar grupos de índice
# ==========================
echo ""
echo "3. Criando grupos de índice (index.ndx)..."
echo ""
echo "  INSTRUÇÕES:"
echo "  - Identificar CNFD no sistema"
echo "  - Criar grupo 'CNFD' (molécula a ser puxada)"
echo "  - Criar grupo 'Membrane_COM' (POPC+POPE+CHOL+PSM)"
echo ""
echo "  Exemplo de comandos:"
echo "    > a CNFD"
echo "    > name <number> CNFD"
echo "    > a POPC | a POPE | a CHOL | a PSM"
echo "    > name <number> Membrane_COM"
echo "    > q"
echo ""
read -p "Pressione ENTER para abrir gmx make_ndx..."

# Verificar se GROMACS está disponível
if ! command -v gmx &> /dev/null; then
    echo "  Carregando módulo GROMACS..."
    module purge 2>/dev/null || true
    module load gnu12/12.2.0 openmpi4/4.1.4 gromacs/2024.3-gcc-12.2.0-cuda-12.2 2>/dev/null || true
    
    if ! command -v gmx &> /dev/null; then
        echo "  AVISO: gmx não encontrado. Você precisará carregar GROMACS manualmente:"
        echo "    module load gnu12/12.2.0 openmpi4/4.1.4 gromacs/2024.3-gcc-12.2.0-cuda-12.2"
        echo "    gmx make_ndx -f $START_GRO -o index.ndx"
        exit 0
    fi
fi

gmx make_ndx -f "$START_GRO" -o index.ndx

if [ ! -f "index.ndx" ]; then
    echo "  ERRO: index.ndx não foi criado!"
    exit 1
fi

echo "  ✓ index.ndx criado"

# ==========================
# 4. Verificar grupos criados
# ==========================
echo ""
echo "4. Verificando grupos em index.ndx..."

CNFD_FOUND=$(grep -i "CNFD" index.ndx || echo "")
MEMBRANE_FOUND=$(grep -i "Membrane_COM" index.ndx || echo "")

if [ -z "$CNFD_FOUND" ]; then
    echo "  ⚠ AVISO: Grupo 'CNFD' não encontrado em index.ndx"
    echo "    Você precisará editar rnemd_pull.mdp manualmente"
else
    echo "  ✓ Grupo CNFD detectado"
fi

if [ -z "$MEMBRANE_FOUND" ]; then
    echo "  ⚠ AVISO: Grupo 'Membrane_COM' não encontrado em index.ndx"
    echo "    Você precisará editar rnemd_pull.mdp manualmente"
else
    echo "  ✓ Grupo Membrane_COM detectado"
fi

# ==========================
# 5. Criar diretório de logs
# ==========================
echo ""
echo "5. Criando diretório de logs..."
mkdir -p logs
echo "  ✓ logs/ criado"

# ==========================
# 6. Verificar SLURM script
# ==========================
echo ""
echo "6. Verificando submit_rnemd.slurm..."

if [ -x "submit_rnemd.slurm" ]; then
    echo "  ✓ submit_rnemd.slurm executável"
else
    chmod +x submit_rnemd.slurm
    echo "  ✓ Permissões corrigidas"
fi

# ==========================
# 7. Resumo final
# ==========================
echo ""
echo "============================================"
echo "PREPARAÇÃO COMPLETA!"
echo "============================================"
echo ""
echo "Próximos passos:"
echo "  1. Revisar rnemd_pull.mdp (verificar grupos de pulling)"
echo "  2. Submeter job: sbatch submit_rnemd.slurm"
echo "  3. Monitorar: tail -f logs/rnemd_*.log"
echo ""
echo "Arquivos prontos:"
echo "  - $START_GRO (configuração inicial)"
echo "  - index.ndx (grupos de índice)"
echo "  - submit_rnemd.slurm (script SLURM)"
echo "  - logs/ (diretório para outputs)"
echo ""
echo "Tempo estimado de simulação: 48-72 horas"
echo "============================================"

