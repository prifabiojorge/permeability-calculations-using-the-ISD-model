#!/usr/bin/env python3
"""
Correct interpretation: WHAM PMF is already centered at membrane
"""

import numpy as np
import matplotlib.pyplot as plt

# Load PMF (already centered!)
data = np.loadtxt('bsResult.xvg', comments=['#', '@'])

z_nm = data[:, 0]  # Already centered at membrane (Z=0)
z_angstrom = z_nm * 10
pmf = data[:, 1]
pmf_error = data[:, 2]

print("="*70)
print("  CORRECT PMF INTERPRETATION")
print("="*70)

print(f"\nZ range: {z_nm.min():.3f} to {z_nm.max():.3f} nm")
print(f"         {z_angstrom.min():.1f} to {z_angstrom.max():.1f} Å")
print(f"\nPMF range: {pmf.min():.2f} to {pmf.max():.2f} kJ/mol")

# Identify features
idx_min = np.argmin(pmf)
z_min = z_angstrom[idx_min]
pmf_min = pmf[idx_min]
pmf_min_error = pmf_error[idx_min]

print(f"\nAdsorption well:")
print(f"  Position: {z_min:.1f} Å")
print(f"  Depth: {pmf_min:.2f} ± {pmf_min_error:.2f} kJ/mol")

# Find barrier after minimum
idx_after_min = np.where(z_angstrom > z_min)[0]
if len(idx_after_min) > 0:
    idx_max = idx_after_min[np.argmax(pmf[idx_after_min])]
    z_max = z_angstrom[idx_max]
    pmf_max = pmf[idx_max]
    pmf_max_error = pmf_error[idx_max]
    
    # Barrier relative to water (last 10% of data)
    n_water = max(1, len(pmf) // 10)
    pmf_water = np.mean(pmf[-n_water:])
    
    barrier_height = pmf_max - pmf_water
    
    print(f"\nEnergy barrier:")
    print(f"  Position: {z_max:.1f} Å")
    print(f"  Height: {pmf_max:.2f} ± {pmf_max_error:.2f} kJ/mol")
    print(f"  Relative to water: {barrier_height:.2f} kJ/mol")

# Plot publication-ready figure
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(z_angstrom, pmf, 'b-', linewidth=3, label='PMF')
ax.fill_between(z_angstrom, pmf - pmf_error, pmf + pmf_error, 
                alpha=0.3, color='lightblue', label='Bootstrap error')

# Reference lines
ax.axhline(y=0, color='gray', linestyle='--', alpha=0.5, linewidth=1)
ax.axvline(x=0, color='red', linestyle='--', linewidth=2, 
           alpha=0.7, label='Bilayer center')

# Annotate bilayer regions
ax.axvspan(-21, 21, alpha=0.1, color='yellow', label='Hydrophobic core')

# Annotate key features
ax.plot(z_min, pmf_min, 'go', markersize=12, zorder=5)
ax.annotate(f'Adsorption\nΔG = {pmf_min:.1f} kJ/mol\nZ = {z_min:.1f} Å',
            xy=(z_min, pmf_min), xytext=(z_min-5, pmf_min-2),
            fontsize=10, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='lightgreen', alpha=0.8),
            arrowprops=dict(arrowstyle='->', lw=2, color='green'))

if 'z_max' in locals():
    ax.plot(z_max, pmf_max, 'ro', markersize=12, zorder=5)
    ax.annotate(f'Barrier\nΔG‡ = {barrier_height:.1f} kJ/mol\nZ = {z_max:.1f} Å',
                xy=(z_max, pmf_max), xytext=(z_max+5, pmf_max+1),
                fontsize=10, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='lightcoral', alpha=0.8),
                arrowprops=dict(arrowstyle='->', lw=2, color='red'))

ax.set_xlabel('Z Coordinate (Å)', fontsize=14, fontweight='bold')
ax.set_ylabel('Free Energy (kJ/mol)', fontsize=14, fontweight='bold')
ax.set_title('Potential of Mean Force Profile\n(Z=0 at Bilayer Center)', 
             fontsize=16, fontweight='bold')
ax.legend(fontsize=11, loc='best', framealpha=0.9)
ax.grid(alpha=0.3)

# Set limits to show full range
ax.set_xlim(z_angstrom.min()-5, z_angstrom.max()+5)

plt.tight_layout()
plt.savefig('pmf_correct_interpretation.png', dpi=300, bbox_inches='tight')
print(f"\n✅ Figure saved: pmf_correct_interpretation.png")

print("\n" + "="*70)
print("CONCLUSION: PMF is already correctly centered!")
print("Z = 0 corresponds to bilayer center.")
print("No further correction needed.")
print("="*70 + "\n")
