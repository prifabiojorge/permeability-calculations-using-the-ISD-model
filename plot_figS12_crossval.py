#!/usr/bin/env python3
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

def plot_figS12_crossval(output='Figure_S12_CrossValidation.png'):
    """
    Plots the cross-validation of P_eff between PACF and Hummer 
    D(perp) integration, based on the validated walkthrough table.
    """
    # Data from Table
    methods = ['PACF\n(Primary)', 'Hummer\n(Cross-Validation)']
    peff_half = [0.227, 0.182]
    peff_bilayer = [0.114, 0.091]
    
    # Setup Figure structure
    fig, ax = plt.subplots(figsize=(8, 6))
    
    bar_width = 0.35
    x = np.arange(len(methods))
    
    colors_half = ['#95A5A6', '#BDC3C7']
    colors_bilayer = ['#2980B9', '#8E44AD']
    
    # Plot Single Leaflet (Half) lightly in background
    ax.bar(x - bar_width/2, peff_half, bar_width, label='Single Leaflet (Integration)', 
           color=colors_half, edgecolor='black', alpha=0.6, linestyle='--')
           
    # Plot Full Bilayer (Correction = / 2) solidly in foreground
    ax.bar(x + bar_width/2, peff_bilayer, bar_width, label='Full Bilayer (Corrected)', 
           color=colors_bilayer, edgecolor='black', linewidth=1.5, alpha=0.9)
           
    # Annotate Values for Bilayer explicitly
    for i, val in enumerate(peff_bilayer):
        ax.text(i + bar_width/2, val + 0.005, f"{val:.3f}", ha='center', va='bottom', 
                fontsize=12, fontweight='bold', color=colors_bilayer[i])
                
    # Formatting
    ax.set_xticks(x)
    ax.set_xticklabels(methods, fontsize=12, fontweight='bold')
    ax.set_ylabel(r'Effective Permeability $P_{eff}$ (cm/s)', fontsize=14, fontweight='bold')
    ax.set_title('Cross-Validation of $P_{eff}$ via Independent $D_\perp(z)$ Methods', 
                 fontsize=15, fontweight='bold', pad=15)
                 
    ax.set_ylim(0, 0.32)
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    
    ax.text(0.03, 0.96, "Values exhibit <25% discrepancy,\nconfirming robust $O(10^{-1})$\norder of magnitude.", 
            transform=ax.transAxes, ha='left', va='top', fontsize=11, style='italic',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor='gray', alpha=0.9))

    ax.legend(loc='upper right', fontsize=11, frameon=True, edgecolor='black')
    
    plt.tight_layout()
    plt.savefig(output, dpi=300, facecolor='white')
    print(f"✓ Figure saved: {output}")

if __name__ == '__main__':
    plot_figS12_crossval()
