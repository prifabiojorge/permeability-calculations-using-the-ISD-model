import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import simps

# --- Configuração ---
NUM_WINDOWS = 76
# A sua simulação de produção de 10ns guardou um frame a cada 10 ps (nstxout-compressed = 5000, dt=0.002).
# gmx analyze usa esta informação.
# --- Fim da Configuração ---

window_centers = []
diffusion_coeffs = []

print("Iniciando o cálculo do perfil de difusão D(z)...")

for i in range(NUM_WINDOWS):
    pullx_file = f"../window_final_{i}/umbrella_final_{i}_pullx.xvg"
    acf_file = f"acf_files/acf_window_{i}.xvg"
    
    try:
        # 1. Carrega a trajetória da posição e o centro da janela
        # Usamos usecols=(0, 1) para garantir que lemos apenas as duas primeiras colunas, mesmo que existam mais
        time_pullx, pos = np.loadtxt(pullx_file, comments=["#", "@"], unpack=True, usecols=(0, 1))
        # Remove a parte da equilibração (primeiros 1000 ps)
        equil_frames = int(1000 / (time_pullx[1] - time_pullx[0]))
        pos_prod = pos[equil_frames:]
        window_centers.append(np.mean(pos_prod))
        
        # 2. Calcula a variância da posição na parte de produção
        variance = np.var(pos_prod)
        
        # 3. Carrega a função de autocorrelação (ACF)
        # CORREÇÃO: Usamos um loop manual para ler o ficheiro e ignorar linhas com formato incorreto
        time_acf, acf = [], []
        with open(acf_file, 'r') as f:
            for line in f:
                if line.strip().startswith('#') or line.strip().startswith('@'):
                    continue
                parts = line.split()
                if len(parts) == 2:
                    try:
                        time_acf.append(float(parts[0]))
                        acf.append(float(parts[1]))
                    except ValueError:
                        continue # Ignora linhas que não podem ser convertidas para float
        
        time_acf = np.array(time_acf)
        acf = np.array(acf)

        # 4. Integra a ACF
        integral_acf = simps(acf, time_acf)
        
        # 5. Calcula o coeficiente de difusão D(z) = var(z) / integral(ACF)
        if integral_acf > 0:
            D = variance / integral_acf # Unidades serão nm^2/ps
            diffusion_coeffs.append(D)
            print(f"Janela {i}: z = {np.mean(pos_prod):.3f} nm, D = {D:.3e} nm^2/ps")
        else:
            # Se a integral for zero ou negativa, é um artefacto. Ignoramos este ponto.
            print(f"Aviso: Integral da ACF inválida para a Janela {i}. A pular.")
            # Adicionamos um placeholder para manter o alinhamento
            window_centers.pop() # Remove o centro que adicionamos

    except Exception as e:
        print(f"Erro ao processar a janela {i}: {e}")

# Converte para unidades comuns (cm^2/s)
# 1 nm^2/ps = 1e-14 cm^2 / 1e-12 s = 1e-2 cm^2/s
diffusion_coeffs_si = np.array(diffusion_coeffs) * 1e-2

# Ordena os dados para plotagem
if len(window_centers) > 0:
    sorted_indices = np.argsort(window_centers)
    sorted_centers = np.array(window_centers)[sorted_indices]
    sorted_diffusion = np.array(diffusion_coeffs_si)[sorted_indices]

    # --- Plotagem ---
    plt.figure(figsize=(10, 6))
    plt.plot(sorted_centers, sorted_diffusion, marker='o', linestyle='-')
    plt.xlabel("Coordenada de Reação (z, nm)", fontsize=14)
    plt.ylabel("Coeficiente de Difusão, D(z) (cm²/s)", fontsize=14)
    plt.title("Perfil de Coeficiente de Difusão", fontsize=16)
    plt.grid(True, linestyle='--')
    plt.yscale('log') # Usa escala logarítmica para o eixo Y
    plt.savefig("diffusion_profile.png", dpi=300)
    print("\nGráfico 'diffusion_profile.png' salvo com sucesso!")
    
    # Salva os dados brutos
    np.savetxt("diffusion_data.txt", np.c_[sorted_centers, sorted_diffusion], 
               header="Coordenada_z(nm) Difusao(cm^2/s)")
    print("Dados brutos salvos em 'diffusion_data.txt'.")
else:
    print("\nNenhum dado de difusão foi calculado com sucesso. Nenhum gráfico foi gerado.")
