#!/bin/bash
# =====================================================================
# validate_replicas.sh
# Valida convergência rodando WHAM separadamente por réplica
# =====================================================================

set -euo pipefail

PROJ_ROOT="/home/users/jferreir/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs"
OUTPUT_DIR="${PROJ_ROOT}/wham_validation"
mkdir -p "${OUTPUT_DIR}"

cd "${OUTPUT_DIR}"

echo "============================================================"
echo "  Validação de Réplicas - Rodando WHAM Separadamente"
echo "============================================================"
echo ""

declare -a pmf_values

for rep in 1 2 3; do
  
  echo ">> Réplica $rep"
  echo ""
  
  # Criar arquivos de índice para esta réplica
  tpr_file="${OUTPUT_DIR}/tpr_files_rep${rep}.dat"
  pullx_file="${OUTPUT_DIR}/pullx_files_rep${rep}.dat"
  
  : > "${tpr_file}"
  : > "${pullx_file}"
  
  # Preencher índices
  for i in $(seq 0 45); do
    echo "${PROJ_ROOT}/replica${rep}/umbrella_prod_${i}.tpr" >> "${tpr_file}"
    echo "${PROJ_ROOT}/replica${rep}/umbrella_prod_${i}_pullx.xvg" >> "${pullx_file}"
  done
  
  # Rodar WHAM
  echo "   Rodando WHAM..."
  gmx_mpi wham -it "${tpr_file}" \
    -ix "${pullx_file}" \
    -o "pmf_replica${rep}.xvg" \
    -hist "hist_replica${rep}.xvg" \
    -unit kJ \
    -min 0.0 -max 4.5 \
    -bins 100 \
    -v 2>&1 | grep -E "Converged|Maximum|Wrote" || true
  
  echo ""
  
  # Extrair resultado
  if [[ -f "pmf_replica${rep}.xvg" ]]; then
    
    # Mínimo
    min_val=$(awk 'NF>0 && $1!~/@|#/ {if(NR==1||$2<min){min=$2; z=$1}} END {print min}' "pmf_replica${rep}.xvg")
    min_z=$(awk 'NF>0 && $1!~/@|#/ {if(NR==1||$2<min){min=$2; z=$1}} END {print z}' "pmf_replica${rep}.xvg")
    
    # Final
    final_val=$(tail -1 "pmf_replica${rep}.xvg" | awk '{print $2}')
    
    # Armazenar para comparação
    pmf_values[$rep]=$min_val
    
    echo "   ✅ Réplica $rep:"
    printf "      Mínimo: ΔG = %.2f kJ/mol @ Z = %.3f nm\n" "$min_val" "$min_z"
    printf "      Final:  ΔG = %.2f kJ/mol\n" "$final_val"
    
  else
    echo "   ❌ Erro ao rodar WHAM para réplica $rep"
  fi
  
  echo ""
done

# =====================================================================
# Comparação entre réplicas
# =====================================================================

echo "============================================================"
echo "  Comparação Entre Réplicas"
echo "============================================================"
echo ""

if [[ ${#pmf_values[@]} -eq 3 ]]; then
  
  min1=${pmf_values[1]}
  min2=${pmf_values[2]}
  min3=${pmf_values[3]}
  
  mean=$(echo "scale=2; ($min1 + $min2 + $min3) / 3" | bc)
  
  # Calcular desvios
  dev1=$(echo "scale=3; $min1 - $mean" | bc)
  dev2=$(echo "scale=3; $min2 - $mean" | bc)
  dev3=$(echo "scale=3; $min3 - $mean" | bc)
  
  # Desvio padrão
  var=$(echo "scale=4; ($dev1*$dev1 + $dev2*$dev2 + $dev3*$dev3) / 3" | bc)
  std=$(echo "scale=3; sqrt($var)" | bc)
  
  echo "Mínimos de cada réplica:"
  printf "  Réplica 1: %.2f kJ/mol (desvio: %+.2f)\n" "$min1" "$dev1"
  printf "  Réplica 2: %.2f kJ/mol (desvio: %+.2f)\n" "$min2" "$dev2"
  printf "  Réplica 3: %.2f kJ/mol (desvio: %+.2f)\n" "$min3" "$dev3"
  echo ""
  printf "Média: %.2f ± %.2f kJ/mol\n" "$mean" "$std"
  echo ""
  
  # Análise de convergência
  max_dev=$(awk -v d1="$dev1" -v d2="$dev2" -v d3="$dev3" 'BEGIN {
    if (d1<0) d1=-d1
    if (d2<0) d2=-d2
    if (d3<0) d3=-d3
    if (d1>d2) m=d1; else m=d2
    if (d3>m) m=d3
    printf "%.3f", m
  }')
  
  echo "Divergência máxima entre réplicas: ±${max_dev} kJ/mol"
  echo ""
  
  if (( $(echo "$max_dev < 2.0" | bc -l) )); then
    echo "✅ EXCELENTE: Réplicas convergem (<2 kJ/mol)"
    echo "   Resultado é ROBUSTO e PUBLICÁVEL"
  elif (( $(echo "$max_dev < 3.0" | bc -l) )); then
    echo "✅ BOM: Réplicas convergem (<3 kJ/mol)"
    echo "   Resultado é válido com caveatos"
  else
    echo "⚠️  ALERTA: Divergência alta (>3 kJ/mol)"
    echo "   Pode indicar amostragem insuficiente em alguma réplica"
  fi
  
else
  echo "❌ Não foi possível completar análise"
fi

echo ""
echo "============================================================"
echo "  Arquivos de Saída"
echo "============================================================"
echo ""
echo "Outputs em: ${OUTPUT_DIR}/"
echo ""
ls -lh "${OUTPUT_DIR}"/*.xvg 2>/dev/null | awk '{print "  " $9 " (" $5 ")"}'

echo ""
echo "============================================================"
echo "✅ Validação concluída em $(date)"
echo "============================================================"
