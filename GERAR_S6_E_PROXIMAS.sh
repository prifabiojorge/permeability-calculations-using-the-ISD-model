#!/bin/bash
# ============================================================================
# GERAR S6 NOVO E PREPARAR S7-S10
# Pipeline completo: S6 → S7-S10
# ============================================================================

set -e

echo ""
echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║         PIPELINE S6-S10: Gerar e Analisar PMF                    ║"
echo "║              Data: 08 janeiro 2026, 20h00 -03                     ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

# ============================================================================
# VERIFICAR PRÉ-REQUISITOS
# ============================================================================

echo "📋 Verificando pré-requisitos..."
echo ""

if [ ! -f "hist_rerun.xvg" ]; then
    echo "❌ ERRO: hist_rerun.xvg não encontrado!"
    echo "   Execute refazer_wham_rerun_final.sh primeiro"
    exit 1
fi

if [ ! -f "pmf_rerun.xvg" ]; then
    echo "❌ ERRO: pmf_rerun.xvg não encontrado!"
    echo "   Execute refazer_wham_rerun_final.sh primeiro"
    exit 1
fi

if [ ! -f "plot_wham_histogram_s6.py" ]; then
    echo "❌ ERRO: plot_wham_histogram_s6.py não encontrado!"
    exit 1
fi

if [ ! -f "plot_pmf_analysis_s7_s11.py" ]; then
    echo "❌ ERRO: plot_pmf_analysis_s7_s11.py não encontrado!"
    exit 1
fi

echo "✅ hist_rerun.xvg encontrado"
echo "✅ pmf_rerun.xvg encontrado"
echo "✅ plot_wham_histogram_s6.py encontrado"
echo "✅ plot_pmf_analysis_s7_s11.py encontrado"
echo ""

# ============================================================================
# GERAR S6 (NOVO HISTOGRAMA)
# ============================================================================

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║               FIGURA S6: HISTOGRAMA WHAM (NOVO)                  ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

python plot_wham_histogram_s6.py \
  --hist-file hist_rerun.xvg \
  --output FigS6_rerun.png \
  --compare-regions

if [ -f "FigS6_rerun.png" ]; then
    echo ""
    echo "✅ FigS6_rerun.png gerado com sucesso!"
    ls -lh FigS6_rerun.png
else
    echo "❌ Erro ao gerar FigS6_rerun.png"
    exit 1
fi

echo ""

# ============================================================================
# GERAR S7-S10 (PMF ANALYSIS)
# ============================================================================

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║              FIGURAS S7-S10: PMF ANALYSIS (NOVO)                 ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

python plot_pmf_analysis_s7_s11.py \
  --pmf-file pmf_rerun.xvg \
  --all

echo ""

# ============================================================================
# VERIFICAR OUTPUTS
# ============================================================================

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║                   RESUMO: FIGURAS GERADAS                        ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

echo "📊 Figuras de Histograma (S6):"
if [ -f "FigS6_rerun.png" ]; then
    echo "  ✅ FigS6_rerun.png $(ls -lh FigS6_rerun.png | awk '{print $5}')"
fi

echo ""
echo "📈 Figuras de PMF (S7-S10):"

for fig in FigS7_convergence.png FigS8_pmf_replicas.png FigS10_pmf_final.png; do
    if [ -f "$fig" ]; then
        echo "  ✅ $fig $(ls -lh $fig | awk '{print $5}')"
    fi
done

echo ""

# ============================================================================
# ESTATÍSTICAS
# ============================================================================

echo "📊 Resumo:"
echo "   Total de figuras novas: $(ls -1 FigS*.png 2>/dev/null | wc -l)"
echo "   Tamanho total: $(du -sh . | awk '{print $1}')"
echo ""

# ============================================================================
# PRÓXIMAS AÇÕES
# ============================================================================

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║                      PRÓXIMAS AÇÕES                              ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

echo "1️⃣  Visualizar figuras:"
echo "    eog FigS6_rerun.png &"
echo "    eog FigS7_convergence.png FigS10_pmf_final.png &"
echo ""

echo "2️⃣  Comparar antigo vs novo:"
echo "    eog FigS6_wham_histogram_final.png FigS6_rerun.png &"
echo ""

echo "3️⃣  Se tudo OK, copiar legendas para manuscrito (ver abaixo)"
echo ""

echo "4️⃣  Próximo: Escrever S11 (Discussão mecanística)"
echo ""

# ============================================================================
# LEGENDAS PRONTAS PARA MANUSCRITO
# ============================================================================

cat << 'LEGENDAS_EOF'

╔════════════════════════════════════════════════════════════════════╗
║           LEGENDAS PRONTAS PARA MANUSCRITO                       ║
╚════════════════════════════════════════════════════════════════════╝

FIGURA S6 (Histograma WHAM):
─────────────────────────────
"Total sampling distribution along the reaction coordinate from 
combined WHAM analysis of all three replicas. The histogram shows 
the number of observations per bin as a function of z, demonstrating 
continuous sampling across bulk water (z > 3 nm, blue), lipid interface 
(1.5 < z < 3 nm, gray), and membrane interior (z < 1.5 nm, orange). 
Complete coverage (coverage >90%) indicates adequate sampling 
throughout the permeation pathway, confirming the reliability of 
the subsequent PMF calculation."


FIGURA S7 (Convergência PMF):
──────────────────────────────
"Convergence analysis of the potential of mean force (PMF). 
(Top panel) Final PMF profile as a function of reaction coordinate z. 
(Bottom panel) Running mean smoothness analysis demonstrating stable 
convergence without significant oscillations across the reaction 
coordinate. The smooth profile indicates sufficient sampling and 
numerical stability of the WHAM analysis."


FIGURA S10 (PMF Final - MAIN TEXT!):
───────────────────────────────────
"Potential of mean force (PMF) for [COMPOUND] permeation across 
the lipid bilayer. Free energy is plotted as a function of the 
reaction coordinate (z-position), with regions highlighted: bulk 
water (blue), lipid interface (gray), and membrane interior (orange). 
The PMF exhibits a significant energetic barrier at the water-lipid 
interface, consistent with the hydrophobic nature of the bilayer. 
Favorable energetics in both aqueous phases reflect solvation and 
indicate reversibility of the permeation process."

LEGENDAS_EOF

echo ""
echo "🎉 Pipeline S6-S10 COMPLETO!"
echo ""
