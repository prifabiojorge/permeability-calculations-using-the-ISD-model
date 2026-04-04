#!/bin/bash
# ============================================================================
# REFAZER WHAM CORRETAMENTE - VERSÃO FINAL CORRIGIDA
# Remove opção -profile (não existe em GROMACS 2024.3)
# ============================================================================

set -e

echo ""
echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║       REFAZENDO WHAM - VERSÃO FINAL CORRIGIDA                     ║"
echo "║       Data: 08 janeiro 2026 | GROMACS 2024.3 compatível           ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

# ============================================================================
# VERIFICAR DIRETÓRIO ATUAL
# ============================================================================

if [ ! -d "replica1" ] || [ ! -d "replica2" ] || [ ! -d "replica3" ]; then
    echo "❌ ERRO: Não encontradas réplicas (replica1, replica2, replica3)"
    echo "   Execute este script no diretório que contém replica1/, replica2/, replica3/"
    exit 1
fi

echo "✅ Encontradas 3 réplicas (replica1, replica2, replica3)"
echo ""

# ============================================================================
# DIAGNÓSTICO: CONTAR ARQUIVOS
# ============================================================================

echo "📋 DIAGNÓSTICO: Verificando estrutura de dados..."
echo ""

N_TPR=$(find replica{1,2,3} -name "umbrella_prod_*.tpr" 2>/dev/null | wc -l)
N_PULLX_PROD=$(find replica{1,2,3} -name "umbrella_prod_*_pullx.xvg" 2>/dev/null | wc -l)
N_PULLX_EQUIL=$(find replica{1,2,3} -name "umbrella_equil_*_pullx.xvg" 2>/dev/null | wc -l)
N_PULLX_TOTAL=$(find replica{1,2,3} -name "*pullx.xvg" 2>/dev/null | wc -l)

echo "  Arquivos TPR encontrados:              $N_TPR"
echo "  Arquivos Pullx PRODUÇÃO:               $N_PULLX_PROD"
echo "  Arquivos Pullx EQUILIBRAÇÃO:           $N_PULLX_EQUIL"
echo "  Total Pullx (equil + prod):            $N_PULLX_TOTAL"
echo ""

echo "  ℹ️  Vamos usar APENAS pullx de PRODUÇÃO ($N_PULLX_PROD)"
echo ""

if [ "$N_TPR" -ne "$N_PULLX_PROD" ]; then
    echo "⚠️  AVISO: TPR ($N_TPR) ≠ Pullx PROD ($N_PULLX_PROD)"
    echo "   Isso pode indicar estrutura inconsistente"
fi

echo ""

# ============================================================================
# CRIAR NOVO DIRETÓRIO WHAM
# ============================================================================

echo "🔧 Criando novo diretório WHAM limpo..."
echo ""

if [ -d "wham_rerun_clean" ]; then
    echo "  Removendo wham_rerun_clean antigo..."
    rm -rf wham_rerun_clean
fi

mkdir -p wham_rerun_clean
cd wham_rerun_clean

echo "✅ Diretório criado e limpo: wham_rerun_clean/"
echo ""

# ============================================================================
# LISTAR ARQUIVOS COM CAMINHOS ABSOLUTOS
# ============================================================================

echo "📝 Criando listas de arquivos (caminhos absolutos)..."
echo ""

# TPR files
echo "  Listando TPR files (umbrella_prod_*.tpr)..."
find $(pwd)/../replica{1,2,3} -name "umbrella_prod_*.tpr" -type f | sort > tpr_files.dat
N_TPR_LIST=$(wc -l < tpr_files.dat)
echo "    ✓ TPR files listados: $N_TPR_LIST"

# Pullx files - APENAS produção!
echo "  Listando Pullx files (umbrella_prod_*_pullx.xvg APENAS)..."
find $(pwd)/../replica{1,2,3} -name "umbrella_prod_*_pullx.xvg" -type f | sort > pullx_files.dat
N_PULLX_LIST=$(wc -l < pullx_files.dat)
echo "    ✓ Pullx files listados: $N_PULLX_LIST (apenas PRODUÇÃO)"

echo ""

# Verificar match
if [ "$N_TPR_LIST" -ne "$N_PULLX_LIST" ]; then
    echo "❌ ERRO: Número de TPR ($N_TPR_LIST) ≠ Pullx ($N_PULLX_LIST)"
    echo ""
    echo "   Primeiros TPR files:"
    head -3 tpr_files.dat | sed 's/^/     /'
    echo ""
    echo "   Primeiros Pullx files:"
    head -3 pullx_files.dat | sed 's/^/     /'
    echo ""
    echo "   Verifique se nomes/caminhos estão corretos!"
    exit 1
fi

echo "✅ Ambas listas têm $N_TPR_LIST arquivos (match perfeito!)"
echo ""

# ============================================================================
# MOSTRAR AMOSTRA (DEBUG)
# ============================================================================

echo "📊 Amostra de arquivos (primeiras 3 linhas):"
echo ""
echo "  TPR files:"
head -3 tpr_files.dat | sed 's/^/    /'

echo ""
echo "  Pullx files (PRODUÇÃO APENAS):"
head -3 pullx_files.dat | sed 's/^/    /'

echo ""
echo "  (Total: $N_TPR_LIST arquivos de cada tipo)"
echo ""

# ============================================================================
# EXECUTAR WHAM
# ============================================================================

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║                     EXECUTANDO WHAM                              ║"
echo "║      Bins: 500 | Modo: Produção apenas | Tolerance: 1e-6        ║"
echo "║      GROMACS: 2024.3 (sem opção -profile)                        ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

echo "⏳ Isso pode levar 5-30 minutos (depende de dados)..."
echo "   Processando $N_TPR_LIST janelas × 3 réplicas..."
echo ""

# REMOVIDA OPÇÃO -profile (não existe em 2024.3)
gmx_mpi wham -it tpr_files.dat \
         -ix pullx_files.dat \
         -o pmf_rerun.xvg \
         -hist hist_rerun.xvg \
         -b 500 \
         -bins 500 \
         -tol 1e-6 \
         -v

WHAM_EXIT=$?

echo ""

if [ $WHAM_EXIT -eq 0 ]; then
    echo "✅ WHAM executado com SUCESSO!"
else
    echo "❌ WHAM terminou com erro (código: $WHAM_EXIT)"
    echo "   Verifique mensagens acima"
    exit 1
fi

echo ""

# ============================================================================
# VERIFICAR OUTPUTS
# ============================================================================

echo "📋 Verificando outputs gerados..."
echo ""

SUCCESS=0

if [ -f "pmf_rerun.xvg" ]; then
    LINES=$(grep -v "^#\|^@" pmf_rerun.xvg | wc -l)
    SIZE=$(ls -lh pmf_rerun.xvg | awk '{print $5}')
    echo "✅ pmf_rerun.xvg"
    echo "   Tamanho: $SIZE | Linhas de dados: $LINES"
    SUCCESS=$((SUCCESS + 1))
fi

if [ -f "hist_rerun.xvg" ]; then
    LINES=$(grep -v "^#\|^@" hist_rerun.xvg | wc -l)
    SIZE=$(ls -lh hist_rerun.xvg | awk '{print $5}')
    echo "✅ hist_rerun.xvg"
    echo "   Tamanho: $SIZE | Linhas de dados: $LINES"
    SUCCESS=$((SUCCESS + 1))
fi

echo ""

if [ $SUCCESS -lt 2 ]; then
    echo "⚠️  AVISO: Nem todos outputs foram gerados!"
    echo "   Verifique execução do WHAM acima"
fi

# ============================================================================
# COPIAR OUTPUTS
# ============================================================================

echo "📦 Copiando outputs para diretório pai..."
cp pmf_rerun.xvg ../
cp hist_rerun.xvg ../

echo "✅ Copiados com sucesso:"
echo "   - pmf_rerun.xvg"
echo "   - hist_rerun.xvg"
echo ""

# ============================================================================
# VOLTAR AO DIRETÓRIO ORIGINAL
# ============================================================================

cd ..

# ============================================================================
# PRÓXIMAS AÇÕES
# ============================================================================

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║               WHAM RERUN COMPLETO (FINAL) ✅                     ║"
echo "╠════════════════════════════════════════════════════════════════════╣"
echo "║                                                                    ║"
echo "║  PRÓXIMAS AÇÕES (execute no mesmo diretório):                    ║"
echo "║                                                                    ║"
echo "║  1️⃣  Analisar novo histograma com S6:                            ║"
echo "║                                                                    ║"
echo "║      python plot_wham_histogram_s6.py \\                          ║"
echo "║        --hist-file hist_rerun.xvg \\                             ║"
echo "║        --output FigS6_rerun.png \\                               ║"
echo "║        --compare-regions                                         ║"
echo "║                                                                    ║"
echo "║  2️⃣  Comparar antigo vs novo:                                    ║"
echo "║                                                                    ║"
echo "║      eog FigS6_wham_histogram_final.png FigS6_rerun.png &       ║"
echo "║                                                                    ║"
echo "║  3️⃣  Se S6_rerun OK (coverage >90%), gerar PMF (S7-S10):        ║"
echo "║                                                                    ║"
echo "║      python plot_pmf_analysis_s7_s11.py \\                       ║"
echo "║        --pmf-file pmf_rerun.xvg \\                               ║"
echo "║        --all                                                     ║"
echo "║                                                                    ║"
echo "║  4️⃣  Visualizar PMF novo:                                        ║"
echo "║                                                                    ║"
echo "║      eog FigS7_*.png FigS10_*.png &                             ║"
echo "║                                                                    ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

echo "📊 Resumo do WHAM Rerun (FINAL):"
echo "   Diretório: wham_rerun_clean/"
echo "   Arquivos processados: $N_TPR_LIST (TPR + Pullx PRODUÇÃO)"
echo "   Bins: 500"
echo "   Modo: Produção apenas (sem equilibração)"
echo "   GROMACS: 2024.3 compatible"
echo "   Outputs: pmf_rerun.xvg, hist_rerun.xvg"
echo ""

echo "🎉 Script de refazer WHAM (final) completado!"
echo ""
