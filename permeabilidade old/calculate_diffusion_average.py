import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import simpson # Usando 'simpson' que é a função mais recente
import pandas as pd # Importa a biblioteca pandas

# --- Configuração ---
NUM_WINDOWS = 76
# --- Fim da Configuração ---

window_centers = []
diffusion_coeffs = []

print("Starting diffusion profile D(z) calculation...")

for i in range(NUM_WINDOWS):
    pullx_file = f"../window_final_{i}/umbrella_final_{i}_pullx.xvg"
    acf_file = f"acf_files/acf_window_{i}.xvg"
    
    try:
        # 1. Carrega a trajetória da posição e o centro da janela
        time_pullx, pos = np.loadtxt(pullx_file, comments=["#", "@"], unpack=True, usecols=(0, 1))
        equil_frames = int(1000 / (time_pullx[1] - time_pullx[0]))
        pos_prod = pos[equil_frames:]
        window_centers.append(np.mean(pos_prod))
        
        # 2. Calcula a variância
        variance = np.var(pos_prod)
        
        # 3. Carrega a ACF de forma robusta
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
                        continue
        
        time_acf = np.array(time_acf)
        acf = np.array(acf)

        # 4. Integra a ACF
        integral_acf = simpson(acf, time_acf)
        
        # 5. Calcula o coeficiente de difusão D(z)
        if integral_acf > 0:
            D = variance / integral_acf
            diffusion_coeffs.append(D)
            print(f"Window {i}: z = {np.mean(pos_prod):.3f} nm, D = {D:.3e} nm^2/ps")
        else:
            print(f"Warning: Invalid ACF integral for Window {i}. Skipping.")
            window_centers.pop()

    except Exception as e:
        print(f"Error processing window {i}: {e}")

# Converte para unidades SI (cm^2/s)
diffusion_coeffs_si = np.array(diffusion_coeffs) * 1e-2

# Ordena os dados para plotagem
if len(window_centers) > 0:
    sorted_indices = np.argsort(window_centers)
    sorted_centers = np.array(window_centers)[sorted_indices]
    sorted_diffusion = np.array(diffusion_coeffs_si)[sorted_indices]

    # --- CÁLCULO DA MÉDIA MÓVEL (LINHA DE TENDÊNCIA) ---
    # Converte para uma Série pandas para facilitar o cálculo
    s = pd.Series(sorted_diffusion)
    # Calcula a média móvel com uma janela de 5 pontos. O 'center=True' torna-a mais suave.
    moving_average = s.rolling(window=5, center=True, min_periods=1).mean()

    # --- Plotagem (em Inglês) ---
    plt.figure(figsize=(12, 7))
    # Plota os dados brutos como pontos dispersos e semitransparentes
    plt.plot(sorted_centers, sorted_diffusion, marker='o', linestyle='None', alpha=0.5, label='Raw Data per Window')
    # Plota a linha de tendência
    plt.plot(sorted_centers, moving_average, color='red', linewidth=2.5, label='Moving Average (Trend)')
    
    plt.xlabel("Reaction Coordinate (z, nm)", fontsize=16)
    plt.ylabel("Diffusion Coefficient, D(z) (cm²/s)", fontsize=16)
    plt.title("Diffusion Coefficient Profile", fontsize=20)
    plt.grid(True, which='both', linestyle='--')
    plt.yscale('log')
    plt.legend(fontsize=12)
    plt.tick_params(axis='both', which='major', labelsize=12)
    plt.tight_layout()

    plt.savefig("diffusion_profile_with_trend.png", dpi=300)
    print("\nGraph 'diffusion_profile_with_trend.png' saved successfully!")
    
    # Salva os dados brutos
    np.savetxt("diffusion_data_with_trend.txt", np.c_[sorted_centers, sorted_diffusion, moving_average], 
               header="Coordinate_z(nm) Raw_Diffusion(cm^2/s) Moving_Average(cm^2/s)")
    print("Raw data with trendline saved to 'diffusion_data_with_trend.txt'.")
else:
    print("\nNo successful diffusion data was calculated. No graph was generated.")
