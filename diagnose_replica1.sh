#!/bin/bash
# =====================================================================
# diagnose_replica1.sh
# Diagnóstico detalhado da divergência da Réplica 1
# =====================================================================

set -euo pipefail

REPLICA_DIR="/home/users/jferreir/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs/replica1"
DIAG_DIR="${REPLICA_DIR}/diagnostic_rep1"
mkdir -p "${DIAG_DIR}"

echo "============================================================"
echo "  DIAGNÓSTICO - Réplica 1 Divergência"
echo "============================================================"
echo ""

cd "${REPLICA_DIR}"

# =====================================================================
# 1. Verificar estrutura de dados
# =====================================================================

echo ">> 1. Estrutura de Arquivos"
echo ""

num_pullx=$(ls -1 umbrella_prod_*_pullx.xvg 2>/dev/null | wc -l)
num_tpr=$(ls -1 umbrella_prod_*.tpr 2>/dev/null | wc -l)

echo "   Arquivos .pullx.xvg: $num_pullx"
echo "   Arquivos .tpr: $num_tpr"
echo ""

# =====================================================================
# 2. Verificar intervalo de Z
# =====================================================================

echo ">> 2. Intervalo de Z em cada janela"
echo ""

cat > "${DIAG_DIR}/z_range_by_window.dat" << 'EOF'
# win  z_min  z_max  z_mean
EOF

for i in 0 5 10 15 20 22 25 30 35 40 45; do
  pullx_file="umbrella_prod_${i}_pullx.xvg"
  
  if [[ -f "$pullx_file" ]]; then
    stats=$(awk 'NF>0 && $1!~/@|#/ {
      sum+=$2; n++
      if(NR==1 || $2<min) min=$2
      if(NR==1 || $2>max) max=$2
    }
    END {
      if(n>0) printf "%.4f %.4f %.4f\n", min, max, sum/n
    }' "$pullx_file")
    
    z_min=$(echo "$stats" | awk '{print $1}')
    z_max=$(echo "$stats" | awk '{print $2}')
    z_mean=$(echo "$stats" | awk '{print $3}')
    
    printf "%2d  %.4f  %.4f  %.4f\n" "$i" "$z_min" "$z_max" "$z_mean" | tee -a "${DIAG_DIR}/z_range_by_window.dat"
  fi
done

echo ""

# =====================================================================
# 3. Verificar cobertura de Z esperada vs observada
# =====================================================================

echo ">> 3. Cobertura de Espaço de Coordenadas"
echo ""

# Z esperado de cada janela (pull-coord1-init)
echo "Z esperado (pull-coord1-init) vs Z observado (média):"
echo ""
echo "Win  Z_expected  Z_observed  Δ(expected-observed)"
echo "---  ----------  ----------  -------------------"

for i in 0 5 10 15 20 22 25 30 35 40 45; do
  mdp_file="umbrella_prod_${i}.mdp"
  pullx_file="umbrella_prod_${i}_pullx.xvg"
  
  if [[ -f "$mdp_file" && -f "$pullx_file" ]]; then
    z_expected=$(grep "^pull-coord1-init" "$mdp_file" | awk -F'=' '{print $NF}' | xargs)
    z_observed=$(awk 'NF>0 && $1!~/@|#/ {sum+=$2; n++} END {if(n>0) printf "%.4f", sum/n}' "$pullx_file")
    
    delta=$(awk "BEGIN {printf \"%.4f\", $z_expected - $z_observed}")
    
    printf "%2d   %.4f      %.4f      %+.4f\n" "$i" "$z_expected" "$z_observed" "$delta"
  fi
done

echo ""

# =====================================================================
# 4. Verificar se Z está invertida
# =====================================================================

echo ">> 4. Verificação de Inversão de Coordenada Z"
echo ""

# Primeira janela
echo "Janela 0 (esperado Z ~4.5 nm):"
head -30 umbrella_prod_0_pullx.xvg | grep -v "@\|#" | head -5 | awk '{printf "  t=%.1f ps  Z=%.4f nm\n", $1, $2}'

echo ""

# Última janela
echo "Janela 45 (esperado Z ~0.0 nm):"
tail -10 umbrella_prod_45_pullx.xvg | awk '{printf "  t=%.1f ps  Z=%.4f nm\n", $1, $2}'

echo ""

# =====================================================================
# 5. Verificar distribuição de Z ao longo da simulação
# =====================================================================

echo ">> 5. Drift de Z ao longo do tempo (janelas selecionadas)"
echo ""

for win in 0 22 45; do
  pullx_file="umbrella_prod_${win}_pullx.xvg"
  
  if [[ -f "$pullx_file" ]]; then
    echo "Janela $win:"
    
    # Dividir em 3 blocos de tempo
    nlines=$(awk 'NF>0 && $1!~/@|#/' "$pullx_file" | wc -l)
    block_size=$((nlines / 3))
    
    # Bloco 1 (início)
    z1=$(awk -v n="$block_size" 'NF>0 && $1!~/@|#/ && NR<=n {sum+=$2} END {printf "%.4f", sum/NR}' "$pullx_file")
    
    # Bloco 2 (meio)
    z2=$(awk -v n="$block_size" 'NF>0 && $1!~/@|#/ && NR>n && NR<=2*n {sum+=$2} END {printf "%.4f", sum/NR}' "$pullx_file")
    
    # Bloco 3 (fim)
    z3=$(awk -v n="$block_size" 'NF>0 && $1!~/@|#/ && NR>2*n {sum+=$2} END {printf "%.4f", sum/NR}' "$pullx_file")
    
    printf "  Início (0-33%%)  : Z=%.4f nm\n" "$z1"
    printf "  Meio   (33-67%%) : Z=%.4f nm\n" "$z2"
    printf "  Fim    (67-100%%): Z=%.4f nm\n" "$z3"
    
    # Calcular drift
    drift=$(awk "BEGIN {printf \"%.4f\", $z3 - $z1}")
    printf "  Drift total     : %+.4f nm\n" "$drift"
    echo ""
  fi
done

# =====================================================================
# 6. Comparar com Réplicas 2 e 3
# =====================================================================

echo ">> 6. Comparação com Réplicas 2 e 3"
echo ""

echo "Z médio em janelas selecionadas:"
echo ""
echo "Win  Rep1      Rep2      Rep3      Δ(Rep1-Rep2)"
echo "---  --------  --------  --------  -----------"

for i in 0 10 22 35 45; do
  z1=$(awk 'NF>0 && $1!~/@|#/ {sum+=$2; n++} END {if(n>0) printf "%.4f", sum/n}' "umbrella_prod_${i}_pullx.xvg" 2>/dev/null || echo "NA")
  z2=$(awk 'NF>0 && $1!~/@|#/ {sum+=$2; n++} END {if(n>0) printf "%.4f", sum/n}' "../replica2/umbrella_prod_${i}_pullx.xvg" 2>/dev/null || echo "NA")
  z3=$(awk 'NF>0 && $1!~/@|#/ {sum+=$2; n++} END {if(n>0) printf "%.4f", sum/n}' "../replica3/umbrella_prod_${i}_pullx.xvg" 2>/dev/null || echo "NA")
  
  if [[ "$z1" != "NA" && "$z2" != "NA" ]]; then
    delta=$(awk "BEGIN {printf \"%.4f\", $z1 - $z2}")
    printf "%2d   %.4f    %.4f    %.4f    %+.4f\n" "$i" "$z1" "$z2" "$z3" "$delta"
  fi
done

echo ""

# =====================================================================
# 7. Verificar arquivo .mdp de janela crítica
# =====================================================================

echo ">> 7. Verificar Parâmetros de Pull (janela 22)"
echo ""

if [[ -f "umbrella_prod_22.mdp" ]]; then
  echo "Parâmetros de pulling relevantes:"
  grep -E "^pull-|^tinit|^nsteps" umbrella_prod_22.mdp | head -20
  echo ""
fi

# =====================================================================
# 8. Resumo e diagnóstico
# =====================================================================

echo "============================================================"
echo "  RESUMO DIAGNÓSTICO"
echo "============================================================"
echo ""

# Detectar padrão
rep1_z0=$(awk 'NF>0 && $1!~/@|#/ {sum+=$2; n++} END {if(n>0) printf "%.4f", sum/n}' "umbrella_prod_0_pullx.xvg")
rep1_z45=$(awk 'NF>0 && $1!~/@|#/ {sum+=$2; n++} END {if(n>0) printf "%.4f", sum/n}' "umbrella_prod_45_pullx.xvg")

rep2_z0=$(awk 'NF>0 && $1!~/@|#/ {sum+=$2; n++} END {if(n>0) printf "%.4f", sum/n}' "../replica2/umbrella_prod_0_pullx.xvg")
rep2_z45=$(awk 'NF>0 && $1!~/@|#/ {sum+=$2; n++} END {if(n>0) printf "%.4f", sum/n}' "../replica2/umbrella_prod_45_pullx.xvg")

echo "Padrão de cobertura Z:"
echo "  Rep1: WIN0 (Z=$rep1_z0) → WIN45 (Z=$rep1_z45)"
echo "  Rep2: WIN0 (Z=$rep2_z0) → WIN45 (Z=$rep2_z45)"
echo ""

# Análise
if (( $(awk "BEGIN {print ($rep1_z0 > $rep1_z45) ? 1 : 0}") )); then
  if (( $(awk "BEGIN {print ($rep1_z0 < 3.0) ? 1 : 0}") )); then
    echo "❌ PROBLEMA IDENTIFICADO: Coordenada Z INVERTIDA"
    echo "   Réplica 1 foi simulada com Z reverso (4.5 → 0 instead of 0 → 4.5)"
    echo "   MAS Réplicas 2 e 3 estão corretas"
  fi
fi

if (( $(awk "BEGIN {print ($rep1_z0 > $rep2_z0 + 0.5) ? 1 : 0}") )); then
  echo "⚠️  Rep1 tem Z offset diferente (~$rep1_z0 vs ~$rep2_z0)"
fi

echo ""
echo "============================================================"
echo "✅ Diagnóstico salvo em: ${DIAG_DIR}/"
echo "============================================================"
