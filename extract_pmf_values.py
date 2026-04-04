#!/usr/bin/env python3
"""
Extrai valores de PMF para validar correlação com D_⊥
"""
import numpy as np

# Load PMF (replica 1 como referência)
pmf = []
with open('pmf_replica1.xvg', 'r') as f:
    for line in f:
        if line.startswith('#') or line.startswith('@'):
            continue
        try:
            parts = line.split()
            if len(parts) >= 2:
                z = float(parts[0])
                F = float(parts[1])
                pmf.append([z, F])
        except:
            continue

pmf = np.array(pmf)
z_pmf = pmf[:, 0]
F_pmf = pmf[:, 1]

# Encontrar valores específicos para validação
print("PMF VALUES FOR VALIDATION:")
print("="*50)

# z ~ 2.3 nm (entrada interface)
idx1 = np.argmin(np.abs(z_pmf - 2.3))
print(f"z={z_pmf[idx1]:.2f} nm: PMF={F_pmf[idx1]:.2f} kJ/mol")

# z ~ 3.0 nm (mínimo esperado)
idx2 = np.argmin(np.abs(z_pmf - 3.0))
print(f"z={z_pmf[idx2]:.2f} nm: PMF={F_pmf[idx2]:.2f} kJ/mol")

# z ~ 4.6 nm (saída)
idx3 = np.argmin(np.abs(z_pmf - 4.6))
print(f"z={z_pmf[idx3]:.2f} nm: PMF={F_pmf[idx3]:.2f} kJ/mol")

# Mínimo global
idx_min = np.argmin(F_pmf)
print(f"\nMínimo global: z={z_pmf[idx_min]:.2f} nm, PMF={F_pmf[idx_min]:.2f} kJ/mol")

print("="*50)
