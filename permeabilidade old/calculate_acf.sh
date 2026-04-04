#!/bin/bash
# Este script calcula a função de autocorrelação (ACF) da posição do pull
# para cada janela de Umbrella Sampling.

echo "Iniciando o cálculo das ACFs para todas as janelas..."

GMX_EXEC="gmx_mpi"

# Cria um diretório para guardar os resultados das ACFs
mkdir -p acf_files

for i in $(seq 0 75); do
    echo "Processando Janela ${i}..."
    
    PULLX_FILE="../window_final_${i}/umbrella_final_${i}_pullx.xvg"
    ACF_OUTPUT_FILE="acf_files/acf_window_${i}.xvg"

    # Verifica se o ficheiro pullx existe
    if [ -f "${PULLX_FILE}" ]; then
        # Usa gmx analyze para calcular a autocorrelação
        # A opção -ac calcula a ACF. O GROMACS pergunta qual coluna usar.
        # O 'echo 1' automaticamente fornece o número da coluna de dados (coluna 2, índice 1).
        echo 1 | ${GMX_EXEC} analyze -f ${PULLX_FILE} -ac ${ACF_OUTPUT_FILE} -b 1000
    else
        echo "Aviso: Ficheiro ${PULLX_FILE} não encontrado. A pular."
    fi
done

echo "Cálculo das ACFs concluído. Os ficheiros estão em 'acf_files/'."
