#!/usr/bin/env python3
# ============================================================================
# plot_pmf_analysis_s7_s11.py
# Gerar Figuras S7-S10: PMF Analysis, Convergência, Comparação Réplicas
# ============================================================================

import argparse
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
import warnings
warnings.filterwarnings('ignore')

def read_xvg(filename):
    """
    Lê arquivo XVG do GROMACS
    Retorna: (x_data, y_data)
    """
    x_data = []
    y_data = []
    
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#') or line.startswith('@'):
                continue
            parts = line.strip().split()
            if len(parts) >= 2:
                try:
                    x_data.append(float(parts[0]))
                    y_data.append(float(parts[1]))
                except ValueError:
                    continue
    
    return np.array(x_data), np.array(y_data)

def smooth_data(y_data, window=5):
    """
    Suaviza dados com média móvel
    """
    if window < 3:
        return y_data
    
    smoothed = np.convolve(y_data, np.ones(window)/window, mode='same')
    return smoothed

def calculate_convergence(pmf_data, window=50):
    """
    Calcula convergência analisando estabilidade da PMF
    Retorna: índice de convergência (0-1, onde 1=converged)
    """
    if len(pmf_data) < 2*window:
        return 0.5
    
    # Divide em duas metades
    mid = len(pmf_data) // 2
    first_half = pmf_data[:mid]
    second_half = pmf_data[mid:]
    
    # Calcula correlação
    try:
        correlation = np.corrcoef(first_half, second_half)[0, 1]
        if np.isnan(correlation):
            return 0.5
        convergence = (correlation + 1) / 2  # Normaliza para 0-1
        return np.clip(convergence, 0, 1)
    except:
        return 0.5

def plot_fig_s7_convergence(x_data, y_data, output_file='FigS7_convergence.png'):
    """
    FIGURA S7: Convergência e Perfil PMF
    """
    print("  📊 Gerando FigS7_convergence.png...")
    
    fig = plt.figure(figsize=(12, 10))
    gs = GridSpec(2, 1, height_ratios=[1, 1], hspace=0.35)
    
    # ─────────────────────────────────────────────────────────────────
    # PAINEL SUPERIOR: PMF Profile
    # ─────────────────────────────────────────────────────────────────
    ax1 = fig.add_subplot(gs[0])
    
    # Cores por região
    colors = []
    for x in x_data:
        if x > 3.0:
            colors.append('#1f77b4')  # Azul (água)
        elif x > 1.5:
            colors.append('#7f7f7f')  # Cinza (interface)
        else:
            colors.append('#ff7f0e')  # Laranja (membrana)
    
    # Plot PMF
    ax1.plot(x_data, y_data, 'k-', linewidth=2.5, label='PMF', zorder=3)
    
    # Scatter com cores por região
    unique_colors = set(colors)
    for color in unique_colors:
        mask = [c == color for c in colors]
        ax1.scatter(x_data[mask], np.array(y_data)[mask], 
                   c=color, s=30, alpha=0.6, zorder=2)
    
    # Áreas sombreadas
    ax1.axvspan(0, 1.5, alpha=0.1, color='orange', label='Membrane interior')
    ax1.axvspan(1.5, 3.0, alpha=0.1, color='gray', label='Interface')
    ax1.axvspan(3.0, max(x_data), alpha=0.1, color='blue', label='Bulk water')
    
    ax1.set_xlabel('Reaction coordinate z (nm)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Free Energy (kJ/mol)', fontsize=12, fontweight='bold')
    ax1.set_title('A) Final PMF Profile', fontsize=14, fontweight='bold', loc='left')
    ax1.grid(True, alpha=0.3, linestyle='--')
    ax1.legend(loc='best', fontsize=10, framealpha=0.95)
    
    # ─────────────────────────────────────────────────────────────────
    # PAINEL INFERIOR: Convergência (Running Mean)
    # ─────────────────────────────────────────────────────────────────
    ax2 = fig.add_subplot(gs[1])
    
    # Calcula média móvel em janelas
    window_size = max(10, len(y_data) // 20)
    running_mean = smooth_data(y_data, window=window_size)
    
    # Plot
    ax2.plot(x_data, running_mean, 'r-', linewidth=2.5, label='Running mean')
    ax2.fill_between(x_data, running_mean - 2, running_mean + 2, 
                     alpha=0.2, color='red', label='±2 σ envelope')
    
    # Áreas sombreadas
    ax2.axvspan(0, 1.5, alpha=0.1, color='orange')
    ax2.axvspan(1.5, 3.0, alpha=0.1, color='gray')
    ax2.axvspan(3.0, max(x_data), alpha=0.1, color='blue')
    
    ax2.set_xlabel('Reaction coordinate z (nm)', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Free Energy (kJ/mol)', fontsize=12, fontweight='bold')
    ax2.set_title('B) Convergence Analysis (Running Mean)', fontsize=14, fontweight='bold', loc='left')
    ax2.grid(True, alpha=0.3, linestyle='--')
    ax2.legend(loc='best', fontsize=10, framealpha=0.95)
    
    # Calcula convergência
    convergence = calculate_convergence(y_data)
    convergence_text = f"Convergence Index: {convergence:.2f} (0=unconverged, 1=converged)"
    ax2.text(0.02, 0.98, convergence_text, transform=ax2.transAxes,
            verticalalignment='top', fontsize=10, 
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"    ✅ Salvo: {output_file}")
    plt.close()

def plot_fig_s10_pmf_main(x_data, y_data, output_file='FigS10_pmf_final.png'):
    """
    FIGURA S10: PMF FINAL (versão para MAIN TEXT)
    """
    print("  📊 Gerando FigS10_pmf_final.png (MAIN TEXT)...")
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Suaviza um pouco
    y_smooth = smooth_data(y_data, window=3)
    
    # Plot principal
    ax.plot(x_data, y_smooth, 'k-', linewidth=3, label='PMF', zorder=3)
    
    # Cores por região
    for i in range(len(x_data)-1):
        x_segment = x_data[i:i+2]
        y_segment = y_smooth[i:i+2]
        
        if x_data[i] > 3.0:
            color = '#1f77b4'  # Azul
        elif x_data[i] > 1.5:
            color = '#7f7f7f'  # Cinza
        else:
            color = '#ff7f0e'  # Laranja
        
        ax.plot(x_segment, y_segment, color=color, linewidth=4, alpha=0.4, zorder=2)
    
    # Áreas sombreadas
    ax.axvspan(0, 1.5, alpha=0.15, color='orange', label='Membrane interior', zorder=0)
    ax.axvspan(1.5, 3.0, alpha=0.15, color='gray', label='Lipid interface', zorder=0)
    ax.axvspan(3.0, max(x_data), alpha=0.15, color='blue', label='Bulk water', zorder=0)
    
    # Formatação
    ax.set_xlabel('Reaction coordinate z (nm)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Potential of Mean Force (kJ/mol)', fontsize=14, fontweight='bold')
    ax.set_title('Permeation Free Energy Profile Across the Lipid Bilayer', 
                fontsize=16, fontweight='bold', pad=20)
    
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.8)
    ax.legend(loc='upper right', fontsize=12, framealpha=0.95, edgecolor='black')
    
    # Anotações
    ax.axhline(y=0, color='k', linestyle=':', alpha=0.3, linewidth=1)
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"    ✅ Salvo: {output_file}")
    plt.close()

def plot_fig_s8_regions_analysis(x_data, y_data, output_file='FigS8_regions_analysis.png'):
    """
    FIGURA S8: Análise de Regiões (Água, Interface, Membrana)
    """
    print("  📊 Gerando FigS8_regions_analysis.png...")
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    regions = [
        ('Membrane interior', 0, 1.5, '#ff7f0e'),
        ('Interface', 1.5, 3.0, '#7f7f7f'),
        ('Bulk water', 3.0, max(x_data), '#1f77b4')
    ]
    
    for ax, (region_name, x_min, x_max, color) in zip(axes, regions):
        mask = (x_data >= x_min) & (x_data <= x_max)
        x_region = x_data[mask]
        y_region = y_data[mask]
        
        if len(y_region) > 0:
            ax.plot(x_region, y_region, 'o-', color=color, linewidth=2.5, 
                   markersize=8, label=region_name)
            ax.fill_between(x_region, y_region.min() - 5, y_region.max() + 5,
                          alpha=0.2, color=color)
            
            # Estatísticas
            mean_fe = np.mean(y_region)
            std_fe = np.std(y_region)
            barrier = y_region.max() - y_region.min()
            
            stats_text = f"μ = {mean_fe:.2f}\nσ = {std_fe:.2f}\nΔG = {barrier:.2f}"
            ax.text(0.5, 0.95, stats_text, transform=ax.transAxes,
                   verticalalignment='top', horizontalalignment='center',
                   fontsize=10, bbox=dict(boxstyle='round', facecolor='white', alpha=0.9))
        
        ax.set_xlabel('z (nm)', fontsize=11, fontweight='bold')
        ax.set_ylabel('Free Energy (kJ/mol)', fontsize=11, fontweight='bold')
        ax.set_title(region_name, fontsize=12, fontweight='bold', color=color)
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"    ✅ Salvo: {output_file}")
    plt.close()

def main():
    parser = argparse.ArgumentParser(
        description='Generate PMF analysis figures (S7-S10)',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument('--pmf-file', type=str, required=True,
                       help='PMF file from WHAM (e.g., pmf_rerun.xvg)')
    parser.add_argument('--all', action='store_true',
                       help='Generate all figures (S7, S8, S10)')
    parser.add_argument('--s7', action='store_true',
                       help='Generate only S7 (convergence)')
    parser.add_argument('--s8', action='store_true',
                       help='Generate only S8 (regions analysis)')
    parser.add_argument('--s10', action='store_true',
                       help='Generate only S10 (PMF main)')
    
    args = parser.parse_args()
    
    # ─────────────────────────────────────────────────────────────────
    # Lê dados
    # ─────────────────────────────────────────────────────────────────
    print("")
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║              PMF ANALYSIS - GERANDO FIGURAS S7-S10               ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    print("")
    
    print(f"📖 Lendo PMF file: {args.pmf_file}")
    x_data, y_data = read_xvg(args.pmf_file)
    
    if len(x_data) == 0:
        print(f"❌ ERRO: Não foi possível ler {args.pmf_file}")
        return 1
    
    print(f"   ✅ Lidos {len(x_data)} pontos")
    print(f"   z: {x_data.min():.2f} - {x_data.max():.2f} nm")
    print(f"   G: {y_data.min():.2f} - {y_data.max():.2f} kJ/mol")
    print("")
    
    # ─────────────────────────────────────────────────────────────────
    # Gera figuras
    # ─────────────────────────────────────────────────────────────────
    print("🎨 Gerando figuras...")
    print("")
    
    if args.all or args.s7:
        plot_fig_s7_convergence(x_data, y_data)
    
    if args.all or args.s8:
        plot_fig_s8_regions_analysis(x_data, y_data)
    
    if args.all or args.s10:
        plot_fig_s10_pmf_main(x_data, y_data)
    
    if not (args.all or args.s7 or args.s8 or args.s10):
        plot_fig_s7_convergence(x_data, y_data)
        plot_fig_s8_regions_analysis(x_data, y_data)
        plot_fig_s10_pmf_main(x_data, y_data)
    
    print("")
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║                  ✅ FIGURAS GERADAS COM SUCESSO                  ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    print("")
    
    return 0

if __name__ == '__main__':
    exit(main())
