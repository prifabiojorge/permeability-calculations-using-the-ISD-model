#!/bin/bash
#SBATCH --job-name=CNFD_US_STEUS
#SBATCH --array=0-45
#SBATCH --partition=gpu-x
#SBATCH --nodes=1
#SBATCH --gpus-per-node=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=32GB
#SBATCH --time=72:00:00
#SBATCH --output=logs/us_%a_%j.log
#SBATCH --error=logs/us_%a_%j.err

set -e

readonly WINDOW="${SLURM_ARRAY_TASK_ID}"
readonly SOURCE_DIR=$(pwd)
readonly WORK_DIR="/scratch/local/${SLURM_JOB_ID}_${WINDOW}"
export OMP_NUM_THREADS=8
export CUDA_VISIBLE_DEVICES=0

cleanup() {
    echo "Iniciando backup dos arquivos de output..."
    if [ -d "${WORK_DIR}" ]; then
        cd "${WORK_DIR}"
        
        # Copia arquivos de estrutura e topologia
        cp -v umbrella_equil_${WINDOW}.gro "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v umbrella_prod_${WINDOW}.gro "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v umbrella_prod_${WINDOW}.tpr "${SOURCE_DIR}/" 2>/dev/null || true
        
        # Copia trajetórias e energias
        cp -v umbrella_prod_${WINDOW}.xtc "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v umbrella_prod_${WINDOW}.edr "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v umbrella_prod_${WINDOW}.cpt "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v umbrella_prod_${WINDOW}.log "${SOURCE_DIR}/" 2>/dev/null || true
        
        # Copia arquivos de PULL (usando curinga para pegar _pullx.xvg ou .pullx.xvg)
        cp -v *pullx*.xvg "${SOURCE_DIR}/" 2>/dev/null || true
        cp -v *pullf*.xvg "${SOURCE_DIR}/" 2>/dev/null || true
        
        # Diagnóstico final antes de apagar
        echo "Arquivos presentes no scratch antes da remoção:"
        ls -lh
        
        cd /tmp
        rm -rf "${WORK_DIR}"
        echo "Limpeza concluída."
    else
        echo "Erro: Diretório de trabalho ${WORK_DIR} não encontrado para limpeza."
    fi
}
trap cleanup EXIT

module purge 2>/dev/null || true
module load gnu12/12.2.0 openmpi4/4.1.4 gromacs/2024.3-gcc-12.2.0-cuda-12.2

mkdir -p "${WORK_DIR}"
cd "${WORK_DIR}"

cp "${SOURCE_DIR}/topol.top" "${SOURCE_DIR}/index.ndx" "${SOURCE_DIR}/conf_${WINDOW}.gro" "${SOURCE_DIR}/umbrella_equil_${WINDOW}.mdp" "${SOURCE_DIR}/umbrella_prod_${WINDOW}.mdp" .
[ -d "${SOURCE_DIR}/toppar" ] && cp -r "${SOURCE_DIR}/toppar" .

gmx_mpi grompp -f umbrella_equil_${WINDOW}.mdp -c conf_${WINDOW}.gro -r conf_${WINDOW}.gro -p topol.top -n index.ndx -o umbrella_equil_${WINDOW}.tpr -v -maxwarn 1
gmx_mpi mdrun -v -deffnm umbrella_equil_${WINDOW} -ntomp 8 -nb gpu -pme gpu -bonded gpu -gpu_id 0 -pin on

gmx_mpi grompp -f umbrella_prod_${WINDOW}.mdp -c umbrella_equil_${WINDOW}.gro -r conf_${WINDOW}.gro -t umbrella_equil_${WINDOW}.cpt -p topol.top -n index.ndx -o umbrella_prod_${WINDOW}.tpr -v -maxwarn 1
gmx_mpi mdrun -v -deffnm umbrella_prod_${WINDOW} -ntomp 8 -nb gpu -pme gpu -bonded gpu -gpu_id 0 -pin on

echo "✓ Janela $WINDOW completa!"
exit 0
