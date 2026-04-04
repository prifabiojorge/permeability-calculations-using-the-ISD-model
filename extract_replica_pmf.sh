#!/bin/bash
# =====================================================================
# extract_replica_pmf.sh
# Extrai valores reais dos PMF de cada réplica (sem bc)
# =====================================================================

VALIDATION_DIR="/home/users/jferreir/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs/wham_validation"

cd "$VALIDATION_DIR"

echo "============================================================"
echo "  Extração de Valores PMF - Réplicas"
echo "============================================================"
echo ""

# Arrays para armazenar valores
declare -a min_values
declare -a final_values
declare -a min_z

for rep in 1 2 3; do
  pmf_file="pmf_replica${rep}.xvg"
  
  if [[ -f "$pmf_file" ]]; then
    
    echo ">> Réplica $rep: $pmf_file"
    echo ""
    
    # Extrair mínimo
    result=$(awk 'NF>0 && $1!~/@|#/ {
      if(NR==1 || $2<min) {
        min=$2
        z=$1
      }
    } 
    END {
      printf "%.2f %.4f", min, z
    }' "$pmf_file")
    
    min_val=$(echo "$result" | awk '{print $1}')
    z_val=$(echo "$result" | awk '{print $2}')
    
    min_values[$rep]=$min_val
    min_z[$rep]=$z_val
    
    # Extrair final
    final_val=$(tail -1 "$pmf_file" | awk '{print $2}')
    final_values[$rep]=$final_val
    
    printf "   Mínimo:  ΔG = %7.2f kJ/mol @ Z = %.4f nm\n" "$min_val" "$z_val"
    printf "   Final:   ΔG = %7.2f kJ/mol\n" "$final_val"
    
    # Mostrar primeiros e últimos dados
    echo ""
    echo "   Primeiros dados (Z inicial):"
    awk 'NF>0 && $1!~/@|#/ && NR<=3 {printf "      Z=%.4f  ΔG=%7.2f kJ/mol\n", $1, $2}' "$pmf_file"
    
    echo ""
    echo "   Últimos dados (Z final):"
    awk 'NF>0 && $1!~/@|#/ {line=$0} END {printf "      Z=%.4f  ΔG=%7.2f kJ/mol\n", $1, $2}' "$pmf_file" | tail -3
    
    echo ""
    echo ""
  else
    echo "   ❌ $pmf_file não encontrado"
    echo ""
  fi
done

# =====================================================================
# Comparação entre réplicas
# =====================================================================

echo "============================================================"
echo "  COMPARAÇÃO - Resumo Final"
echo "============================================================"
echo ""

if [[ ${#min_values[@]} -eq 3 ]]; then
  
  min1=${min_values[1]}
  min2=${min_values[2]}
  min3=${min_values[3]}
  
  echo "Mínimos globais (ΔG):"
  printf "  Réplica 1: %7.2f kJ/mol @ Z = %.4f nm\n" "$min1" "${min_z[1]}"
  printf "  Réplica 2: %7.2f kJ/mol @ Z = %.4f nm\n" "$min2" "${min_z[2]}"
  printf "  Réplica 3: %7.2f kJ/mol @ Z = %.4f nm\n" "$min3" "${min_z[3]}"
  echo ""
  
  # Calcular divergência usando awk
  stats=$(awk -v m1="$min1" -v m2="$min2" -v m3="$min3" 'BEGIN {
    mean = (m1 + m2 + m3) / 3
    dev1 = m1 - mean
    dev2 = m2 - mean
    dev3 = m3 - mean
    
    # Desvio padrão
    var = (dev1*dev1 + dev2*dev2 + dev3*dev3) / 3
    if (var < 0) var = -var
    std = sqrt(var)
    
    # Máximo desvio absoluto
    if (dev1<0) dev1 = -dev1
    if (dev2<0) dev2 = -dev2
    if (dev3<0) dev3 = -dev3
    max_dev = dev1
    if (dev2 > max_dev) max_dev = dev2
    if (dev3 > max_dev) max_dev = dev3
    
    printf "%.2f %.2f %.3f", mean, std, max_dev
  }')
  
  mean=$(echo "$stats" | awk '{print $1}')
  std=$(echo "$stats" | awk '{print $2}')
  max_dev=$(echo "$stats" | awk '{print $3}')
  
  echo "Estatísticas:"
  printf "  Média:                  %7.2f kJ/mol\n" "$mean"
  printf "  Desvio padrão:          %7.2f kJ/mol\n" "$std"
  printf "  Máximo desvio (uma réplica): ±%.3f kJ/mol\n" "$max_dev"
  echo ""
  
  # Comparação com resultado combinado
  echo "Comparação com resultado COMBINADO (3 réplicas):"
  if [[ -f "../wham_inputs/pmf_final.xvg" ]]; then
    combined_min=$(awk 'NF>0 && $1!~/@|#/ {if(NR==1||$2<min) min=$2} END {print min}' "../wham_inputs/pmf_final.xvg")
    printf "  PMF combinado mínimo:   %7.2f kJ/mol\n" "$combined_min"
    diff=$(awk "BEGIN {printf \"%.2f\", $combined_min - $mean}")
    printf "  Diferença vs. média:    %7s kJ/mol\n" "$diff"
  fi
  
  echo ""
  echo "AVALIAÇÃO:"
  
  if (( $(awk "BEGIN {print ($max_dev < 2.0) ? 1 : 0}") )); then
    echo "  ✅ EXCELENTE: Réplicas convergem (<2 kJ/mol)"
    echo "  ✅ Resultado é ROBUSTO e PUBLICÁVEL"
  elif (( $(awk "BEGIN {print ($max_dev < 3.0) ? 1 : 0}") )); then
    echo "  ✅ BOM: Réplicas convergem (<3 kJ/mol)"
    echo "  ✅ Resultado é válido com caveatos"
  else
    echo "  ⚠️  ALERTA: Divergência alta (>3 kJ/mol)"
    echo "  ⚠️  Pode indicar amostragem insuficiente"
  fi
  
else
  echo "❌ Erro: nem todas as réplicas foram processadas"
fi

echo ""
echo "============================================================"
echo "✅ Extração concluída"
echo "============================================================"
