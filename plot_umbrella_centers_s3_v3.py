#!/usr/bin/env python3
"""
Script para Figura S3: Posição Inicial das Janelas de Umbrella (z₀)
VERSÃO 3 - Lê z₀ de wham_inputs/z0_values.dat
"""

import numpy as np
import matplotlib.pyplot as plt
import argparse
import sys

def read_z0_from_wham(z0_file="wham_inputs/z0_values.dat"):
    """Lê z₀ do arquivo gerado pelo prepare_wham_inputs.sh"""
    window_indices = []
    z0_values = []
    
    with open(z0_file, 'r') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            
            parts = line.split()
            if len(parts) >= 2:
                win = int(parts[0])
                z0 = float(parts[1])
                window_indices.append(win)
                z0_values.append(z0)
    
    return np.array(window_indices), np.array(z0_values)

def validate_z0_distribution(z0_values):
    """Valida distribuição de z₀"""
    dz0 = np.diff(z0_values)
    
    return {
        'total_range': z0_values[0] - z0_values[-1],  # De alto para baixo
        'mean_spacing': np.abs(np.mean(dz0)),
        'std_spacing': np.std(dz0),
        'min_spacing': np.min(np.abs(dz0)),
        'max_spacing': np.max(np.abs(dz0)),
        'uniformity_ratio': np.std(dz0) / np.abs(np.mean(dz0))
    }

def plot_z0_distribution(z0_file="wham_inputs/z0_values.dat", 
                        output_file="FigS3_umbrella_centers_distribution.png",
                        dpi=600):
    """Gera figura S3"""
    
    print("=" * 60)
    print("Extracting z₀ values from wham_inputs/z0_values.dat...")
    print("=" * 60)
    
    windows, z0_values = read_z0_from_wham(z0_file)
    
    # Mostrar valores
    for i, (w, z) in enumerate(zip(windows, z0_values)):
        print(f"  Window {w:2d}: z₀ = {z:7.4f} nm ✓")
    
    # Métricas
    metrics = validate_z0_distribution(z0_values)
    
    print(f"\n{'UMBRELLA WINDOW DISTRIBUTION METRICS':^60}")
    print("─" * 60)
    print(f"Total z₀ range:               {metrics['total_range']:>15.3f} nm")
    print(f"Mean window spacing (Δz₀):   {metrics['mean_spacing']:>15.5f} nm")
    print(f"Std deviation (Δz₀):         {metrics['std_spacing']:>15.5f} nm")
    print(f"Min spacing:                 {metrics['min_spacing']:>15.5f} nm")
    print(f"Max spacing:                 {metrics['max_spacing']:>15.5f} nm")
    print(f"Uniformity ratio (σ/μ):      {metrics['uniformity_ratio']:>15.4f}")
    print("─" * 60)
    
    if metrics['uniformity_ratio'] < 0.05:
        quality = "✅ EXCELLENT"
    elif metrics['uniformity_ratio'] < 0.10:
        quality = "✅ GOOD"
    else:
        quality = "⚠️  MODERATE"
    
    print(f"Distribution Quality:        {quality}")
    print("─" * 60)
    
    # Plot
    plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans'})
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), 
                                    gridspec_kw={'height_ratios': [3, 1]})
    
    # Painel 1: z₀ vs window
    ax1.plot(windows, z0_values, 'o-', linewidth=2, color='#2E86AB',
            markersize=5, markeredgecolor='white', markeredgewidth=1.2)
    
    # Regiões
    ax1.axhspan(4.5, 3.0, alpha=0.1, color='blue', label='Bulk water')
    ax1.axhspan(3.0, 1.5, alpha=0.1, color='gray', label='Interface')
    ax1.axhspan(1.5, 0, alpha=0.1, color='orange', label='Membrane')
    
    ax1.set_xlabel('Window Index', fontsize=13, fontweight='bold')
    ax1.set_ylabel('Umbrella Center z₀ (nm)', fontsize=13, fontweight='bold')
    ax1.set_title('Distribution of Umbrella Sampling Windows', 
                 fontsize=14, fontweight='bold')
    ax1.grid(True, linestyle=':', alpha=0.3)
    ax1.legend(loc='best', fontsize=10)
    ax1.set_xlim([-1, 46])
    
    # Painel 2: Espaçamento
    dz0 = -np.diff(z0_values)  # Positivo (descendo)
    ax2.bar(windows[:-1], dz0, width=0.8, color='#A23B72', 
           alpha=0.7, edgecolor='black', linewidth=0.5)
    
    ax2.axhline(metrics['mean_spacing'], color='red', linestyle='--',
               linewidth=1.5, label=f"Mean: {metrics['mean_spacing']:.4f} nm")
    
    ax2.fill_between([-1, 46],
                     metrics['mean_spacing'] - metrics['std_spacing'],
                     metrics['mean_spacing'] + metrics['std_spacing'],
                     alpha=0.15, color='red')
    
    ax2.set_xlabel('Window Index', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Δz₀ (nm)', fontsize=12, fontweight='bold')
    ax2.set_xlim([-1, 46])
    ax2.grid(True, linestyle=':', alpha=0.3, axis='y')
    ax2.legend(loc='best', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=dpi, bbox_inches='tight', facecolor='white')
    
    print(f"\n✓ Figure saved to: {output_file}\n")
    print("=" * 60)
    print("✓ Figure S3 generated successfully!")
    print("=" * 60)
    
    plt.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Figure S3")
    parser.add_argument('--z0-file', default='wham_inputs/z0_values.dat',
                       help='Path to z0_values.dat')
    parser.add_argument('-o', '--output', default='FigS3_umbrella_centers_distribution.png',
                       help='Output filename')
    parser.add_argument('--dpi', type=int, default=600, help='DPI')
    
    args = parser.parse_args()
    
    try:
        plot_z0_distribution(args.z0_file, args.output, args.dpi)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)

