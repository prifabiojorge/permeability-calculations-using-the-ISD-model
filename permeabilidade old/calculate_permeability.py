import numpy as np
from scipy.integrate import simpson
import matplotlib.pyplot as plt

# --- Configuração ---
k_B = 1.380649e-23
N_A = 6.02214076e23
T = 310.0

pmf_bootstrap_file = "pmf_bootstrap_profiles.xvg"
diffusion_file = "diffusion_data.txt"
# --- Fim da Configuração ---

print("Starting calculation of the permeability coefficient (P)...")

try:
    # 1. Carrega os dados de difusão D(z)
    z_diff, D_z = np.loadtxt(diffusion_file, comments="#", unpack=True)
    D_z_si = D_z * 1e-4

    # 2. Leitura robusta dos perfis de PMF do bootstrap
    print(f"Reading and parsing bootstrap PMF file: {pmf_bootstrap_file}")
    with open(pmf_bootstrap_file, 'r') as f:
        lines = f.readlines()

    all_profiles_data = []
    current_profile = []
    for line in lines:
        if line.strip().startswith(('#', '@')):
            continue
        # O marcador '&' separa os diferentes perfis de bootstrap no ficheiro
        if line.strip().startswith('&'):
            if current_profile:
                all_profiles_data.append(np.array(current_profile))
            current_profile = []
            continue
        
        parts = line.split()
        if len(parts) >= 2:
            try:
                current_profile.append([float(p) for p in parts])
            except ValueError:
                pass # Ignora linhas que não podem ser convertidas
    
    if current_profile:
        all_profiles_data.append(np.array(current_profile))

    # A primeira "coluna" de perfis é o PMF médio, as seguintes são as de bootstrap
    # Vamos usar todos os perfis para a estatística
    num_bootstraps = len(all_profiles_data)
    if num_bootstraps == 0:
        raise ValueError("No valid profiles found in bootstrap file.")

    print(f"Found {num_bootstraps} bootstrapped PMF profiles.")
    
    # Assume que a coordenada z é a mesma para todos
    z_pmf = all_profiles_data[0][:, 0]
    z_pmf_si = z_pmf * 1e-9
    
    bootstrap_profiles_kjmol = [prof[:, 1] for prof in all_profiles_data]
    bootstrap_profiles_J = (np.array(bootstrap_profiles_kjmol).T * 1000 / N_A)
    
    # 3. Interpola D(z) para a mesma grade de z do PMF
    D_z_interp = np.interp(z_pmf, z_diff, D_z_si)
    
    permeabilities = []
    kBT = k_B * T

    # 4. Loop sobre cada perfil de PMF bootstrapado
    for i in range(num_bootstraps):
        G_z = bootstrap_profiles_J[:, i]
        offset = np.mean(G_z[z_pmf >= 3.5])
        G_z_shifted = G_z - offset
        
        integrand = np.exp(G_z_shifted / kBT) / D_z_interp
        
        # 5. Integra numericamente
        resistance = simpson(integrand, z_pmf_si)
        
        if resistance > 0:
            P = 1.0 / resistance
            permeabilities.append(P)

    # 7. Converte para cm/s e calcula as estatísticas
    permeabilities_cms = np.array(permeabilities) * 100
    
    mean_P = np.mean(permeabilities_cms)
    std_P = np.std(permeabilities_cms)
    
    logP = np.log10(mean_P)
    logP_error = std_P / (mean_P * np.log(10))

    print("\n--- Final Results ---")
    print(f"Permeability Coefficient (P) = ({mean_P:.2e} ± {std_P:.2e}) cm/s")
    print(f"log10(P) = {logP:.2f} ± {logP_error:.2f}")

    # Plotagem
    plt.figure(figsize=(8, 6))
    plt.hist(permeabilities_cms, bins='auto', density=True, edgecolor='black', alpha=0.7)
    plt.title("Distribution of Permeability Coefficients (Bootstrap)")
    plt.xlabel("Permeability, P (cm/s)")
    plt.ylabel("Probability Density")
    plt.axvline(mean_P, color='red', linestyle='--', label=f'Mean = {mean_P:.2e} cm/s')
    plt.legend()
    plt.tick_params(axis='both', which='major', labelsize=12)
    plt.tight_layout()
    plt.savefig("permeability_distribution.png", dpi=300)
    print("\nGraph of P distribution saved as 'permeability_distribution.png'.")

except Exception as e:
    print(f"\nAn error occurred: {e}")
