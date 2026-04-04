#!/bin/bash
# =====================================================================
# prepare_wham_inputs.sh
# Preparação de inputs para análise WHAM
# 
# Tarefa:
#   1. Extrair z0 (pull-coord1-init) de cada janela
#   2. Criar metadata_replicaR.dat com todos os parâmetros
#   3. Copiar/symlinkar arquivos .pullf para estrutura padronizada
#   4. (Opcional) Subamostrar forças para reduzir correlação
# =====================================================================

set -euo pipefail

# ----------------------------- CONFIG --------------------------------

# Diretório raiz (ajustar se necessário)
PROJ_ROOT="/home/users/jferreir/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs"

# Réplicas a processar
REPLICAS=(1 2 3)

# Janelas
WIN_MIN=0
WIN_MAX=45

# Parâmetros físicos (constantes para todas as janelas)
K_FORCE=1000           # kJ/mol/nm² (constante de força umbrella)
TEMP=310.15            # K (temperatura)
TMIN=1000              # ps (tempo mínimo a descartar, 1 ns)
TMAX=10000             # ps (tempo máximo, 10 ns completos)

# Intervalo de amostragem
# Se nstenergy=100 e dt=0.002 ps/step, então intervalo = 100*0.002 = 0.2 ps
DT_MDRUN=0.002         # ps/step (dt do GROMACS)
NSTENERGY=100          # steps entre writes de energia/força
DT_SAMPLING=$(echo "$NSTENERGY * $DT_MDRUN" | bc)  # intervalo efetivo

# Subsampling (reduzir correlação)
# Se quiser, pegar a cada N_SUBSAMPLE pontos
N_SUBSAMPLE=1          # 1 = sem subsampling, 5 = pegar a cada 5 pontos

# Diretório de output
OUTPUT_BASE_DIR="${PROJ_ROOT}/wham_inputs"
mkdir -p "${OUTPUT_BASE_DIR}"

echo "============================================================"
echo "  Preparação de Inputs para WHAM"
echo "============================================================"
echo ""
echo "Config:"
echo "  PROJ_ROOT        : ${PROJ_ROOT}"
echo "  K_FORCE          : ${K_FORCE} kJ/mol/nm²"
echo "  TEMP             : ${TEMP} K"
echo "  TMIN             : ${TMIN} ps"
echo "  TMAX             : ${TMAX} ps"
echo "  DT_SAMPLING      : ${DT_SAMPLING} ps"
echo "  N_SUBSAMPLE      : ${N_SUBSAMPLE}"
echo "  OUTPUT_BASE_DIR  : ${OUTPUT_BASE_DIR}"
echo ""

# =====================================================================
# PARTE 1: Extrair z0 (pull-coord1-init) de cada janela
# =====================================================================

echo ">> PARTE 1: Extraindo z0 de cada janela (via .mdp files)..."
echo ""

# Criar arquivo com z0 values (será preenchido iterativamente)
Z0_FILE="${OUTPUT_BASE_DIR}/z0_values.dat"
: > "${Z0_FILE}"
echo "# win  z0_nm" >> "${Z0_FILE}"

for (( i=${WIN_MIN}; i<=${WIN_MAX}; i++ )); do
  # Procurar pull-coord1-init em umbrella_prod_i.mdp
  mdp_file="${PROJ_ROOT}/replica1/umbrella_prod_${i}.mdp"
  
  if [[ ! -f "$mdp_file" ]]; then
    echo "[WIN ${i}] SKIP - ${mdp_file} não encontrado"
    echo "$i  0.0" >> "${Z0_FILE}"
    continue
  fi
  
  # Extrair pull-coord1-init (formato: pull-coord1-init = 4.5)
  z0=$(grep -E "^pull-coord1-init" "$mdp_file" | awk -F'=' '{print $NF}' | xargs)
  
  if [[ -z "$z0" ]]; then
    echo "[WIN ${i}] ⚠️  z0 não encontrado em ${mdp_file}"
    z0="0.0"
  fi
  
  printf "%2d  %.4f\n" "$i" "$z0" >> "${Z0_FILE}"
  printf "[WIN %2d] z0 = %.4f nm\n" "$i" "$z0"
done

echo ""
echo "✅ z0 values salvos em: ${Z0_FILE}"
echo ""

# =====================================================================
# PARTE 2: Criar metadata e estrutura de diretórios por réplica
# =====================================================================

echo ">> PARTE 2: Criando metadados e estrutura para cada réplica..."
echo ""

for rep in "${REPLICAS[@]}"; do
  
  echo "== Replica ${rep} =="
  
  # Diretório para esta réplica
  rep_dir="${OUTPUT_BASE_DIR}/replica${rep}"
  mkdir -p "${rep_dir}"
  
  # Arquivo de metadados
  metadata_file="${rep_dir}/metadata_replica${rep}.dat"
  : > "${metadata_file}"
  
  # Cabeçalho
  cat >> "${metadata_file}" << 'EOF'
# Metadados para WHAM - Replica R
# Colunas:
#   1. i              : índice da janela (0-45)
#   2. z0_nm          : posição inicial da janela (pull-coord1-init)
#   3. k_kjmolnm2     : constante de força (kJ/mol/nm²)
#   4. T_K            : temperatura (K)
#   5. tmin_ps        : tempo inicial de análise (ps)
#   6. tmax_ps        : tempo final de análise (ps)
#   7. dt_ps          : intervalo de amostragem das forças (ps)
#   8. pullf_file     : arquivo de força umbrella (relativo ou absoluto)
#   9. tpr_file       : arquivo .tpr (para referência; opcional para WHAM)
#
# i    z0           k        T       tmin    tmax    dt        pullf_file             tpr_file
EOF

  # Preencher metadados para cada janela
  for (( i=${WIN_MIN}; i<=${WIN_MAX}; i++ )); do
    
    # Ler z0 do arquivo criado anteriormente
    z0=$(awk -v w="$i" '$1==w {print $2}' "${Z0_FILE}")
    
    # Arquivo de força (caminho relativo ao rep_dir)
    pullf_file="../../replica${rep}/umbrella_prod_${i}_pullf.xvg"
    tpr_file="../../replica${rep}/umbrella_prod_${i}.tpr"
    
    # Construir linha
    printf "%2d   %.4f   %4d   %.2f   %d   %d   %.3f   %-40s  %-40s\n" \
      "$i" "$z0" "$K_FORCE" "$TEMP" "$TMIN" "$TMAX" "$DT_SAMPLING" \
      "$pullf_file" "$tpr_file" >> "${metadata_file}"
  done
  
  echo "   ✅ Metadados: ${metadata_file}"
  
  # ---------------------------------------------------------------
  # PARTE 3: Copiar/symlinkar arquivos .pullf
  # ---------------------------------------------------------------
  
  echo "   >> Preparando arquivos .pullf..."
  
  for (( i=${WIN_MIN}; i<=${WIN_MAX}; i++ )); do
    src="${PROJ_ROOT}/replica${rep}/umbrella_prod_${i}_pullf.xvg"
    dst="${rep_dir}/replica${rep}_${i}.pullf"
    
    if [[ ! -f "$src" ]]; then
      echo "      ⚠️  ${src} não encontrado"
      continue
    fi
    
    # Copiar (se preferir symlink, descomentar abaixo)
    cp "${src}" "${dst}"
    
    # OU usar symlink:
    # ln -sf "${src}" "${dst}"
  done
  
  num_pullf=$(ls -1 "${rep_dir}"/*.pullf 2>/dev/null | wc -l)
  echo "      ✅ ${num_pullf} arquivos .pullf copiados"
  
  echo ""
done

echo ""

# =====================================================================
# PARTE 4: Criar arquivo de índices para WHAM (pullf_files.dat)
# =====================================================================

echo ">> PARTE 3: Criando arquivo de índices (pullf_files.dat)..."
echo ""

# Este arquivo lista todos os arquivos .pullf com suas posições (z0)
pullf_index="${OUTPUT_BASE_DIR}/pullf_files.dat"
: > "${pullf_index}"

echo "# Índice de arquivos de força para WHAM" >> "${pullf_index}"
echo "# Formato: arquivo_pullf  z0_nm" >> "${pullf_index}"
echo "" >> "${pullf_index}"

for rep in "${REPLICAS[@]}"; do
  rep_dir="${OUTPUT_BASE_DIR}/replica${rep}"
  
  for (( i=${WIN_MIN}; i<=${WIN_MAX}; i++ )); do
    z0=$(awk -v w="$i" '$1==w {print $2}' "${Z0_FILE}")
    pullf_file="${rep_dir}/replica${rep}_${i}.pullf"
    
    # Listar no índice (caminho relativo ou absoluto)
    echo "${pullf_file}  ${z0}" >> "${pullf_index}"
  done
done

echo "✅ Índice criado: ${pullf_index}"
echo "   Total de janelas: $(wc -l < "${pullf_index}") linhas (46*3 + cabeçalho)"
echo ""

# =====================================================================
# PARTE 5: Resumo e próximos passos
# =====================================================================

echo "============================================================"
echo "  Resumo"
echo "============================================================"
echo ""
echo "📁 Estrutura criada:"
echo ""
echo "   ${OUTPUT_BASE_DIR}/"
echo "   ├── z0_values.dat                  : z0 de cada janela"
echo "   ├── pullf_files.dat                : índice para WHAM"
echo "   ├── replica1/"
echo "   │   ├── metadata_replica1.dat      : metadados replica 1"
echo "   │   ├── replica1_0.pullf           : arquivo de força"
echo "   │   ├── replica1_1.pullf"
echo "   │   └── ..."
echo "   ├── replica2/"
echo "   │   └── [idem]"
echo "   └── replica3/"
echo "       └── [idem]"
echo ""

echo "📋 Arquivos de metadados:"
for rep in "${REPLICAS[@]}"; do
  metadata_file="${OUTPUT_BASE_DIR}/replica${rep}/metadata_replica${rep}.dat"
  if [[ -f "$metadata_file" ]]; then
    echo "   ✅ $(basename "$metadata_file")"
    head -3 "$metadata_file" | grep -v "^#" | head -1 | xargs echo "      Exemplo: "
  fi
done

echo ""
echo "🎯 Próximos passos:"
echo ""
echo "  1. Verificar metadados:"
echo "     head -20 ${OUTPUT_BASE_DIR}/replica1/metadata_replica1.dat"
echo ""
echo "  2. Verificar índice:"
echo "     head -10 ${OUTPUT_BASE_DIR}/pullf_files.dat"
echo ""
echo "  3. Rodar WHAM (exemplo):"
echo "     gmx_mpi wham -it ${OUTPUT_BASE_DIR}/pullf_files.dat \\"
echo "       -o ${OUTPUT_BASE_DIR}/pmf_final.xvg \\"
echo "       -hist ${OUTPUT_BASE_DIR}/hist_final.xvg \\"
echo "       -unit kJ"
echo ""
echo "  4. (OPCIONAL) Analisar outputs:"
echo "     - pmf_final.xvg      : Free Energy Profile"
echo "     - hist_final.xvg     : Histogramas de sampling"
echo ""

echo "============================================================"
echo "✅ Preparação concluída em $(date)"
echo "============================================================"
