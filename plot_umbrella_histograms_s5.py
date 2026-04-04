#!/usr/bin/env python3
"""
Script para Figura S5: Histogramas de z por Janela (Heatmap)
CNFD-PD76 Pipeline - COARACI HPC Cluster

O que mostra:
- Distribuição de z para todas as 46 janelas em um único gráfico
- Formato: Heatmap 2D (janela vs z) com cores representando densidade
- Objetivo: Demonstrar sobreposição entre janelas (essencial para WHAM)

Variações:
- Opção A: Heatmap (compact, mostra padrão geral)
- Opção B: Curvas sobrepostas (mais detalhado)
- Opção C: Violino (mostra distribuição estatística)
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from pathlib import Path
import argparse
import sys

class UmbrellaHistogramAnalyzer:
    """Analisador de histogramas de z por janela."""
    
    def __init__(self, verbose=True):
        self.verbose = verbose
    
    def read_pullx_file(self, pullx_file: str) -> np.ndarray:
        """Lê arquivo umbrella_prod_N_pullx.xvg e retorna array de z."""
        z_values = []
        
        with open(pullx_file, 'r') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('@') or line.startswith('#'):
                    continue
                
                parts = line.split()
                if len(parts) >= 2:
                    try:
                        z = float(parts[1])
                        z_values.append(z)
                    except ValueError:
                        continue
        
        return np.array(z_values)
    
    def extract_all_histograms(self, replica_dir: str, 
                              z0_file: str = "wham_inputs/z0_values.dat",
                              n_bins: int = 50) -> tuple:
        """
        Extrai histogramas para todas as 46 janelas.
        
        Returns:
            windows: array de índices de janelas
            z_edges: arestas de bins (comum para todas)
            histograms: array 2D (n_windows x n_bins)
            z0_dict: dict com centros umbrella
        """
        
        # Ler z₀ values
        z0_dict = self._read_z0_values(z0_file)
        
        # Coletar todos os dados z para determinar range
        all_z = []
        window_data = {}
        
        for win in range(46):
            pullx_file = Path(replica_dir) / f"umbrella_prod_{win}_pullx.xvg"
            
            if not pullx_file.exists():
                if self.verbose:
                    print(f"  Warning: {pullx_file} not found, skipping")
                continue
            
            z_values = self.read_pullx_file(str(pullx_file))
            window_data[win] = z_values
            all_z.extend(z_values)
            
            if self.verbose:
                print(f"  Window {win:2d}: {len(z_values):6d} frames, " +
                      f"z_mean = {np.mean(z_values):7.4f} nm ✓")
        
        # Determinar bins comuns (para facilitar comparação)
        z_min = np.min(all_z)
        z_max = np.max(all_z)
        z_edges = np.linspace(z_min, z_max, n_bins + 1)
        z_centers = (z_edges[:-1] + z_edges[1:]) / 2
        
        # Calcular histogramas
        histograms = []
        windows = sorted(window_data.keys())
        
        for win in windows:
            hist, _ = np.histogram(window_data[win], bins=z_edges, density=False)
            histograms.append(hist)
        
        histograms = np.array(histograms)
        
        if self.verbose:
            print(f"\n  Range z: {z_min:.4f} to {z_max:.4f} nm")
            print(f"  Bins: {n_bins}")
        
        return windows, z_edges, histograms, z0_dict
    
    def _read_z0_values(self, z0_file: str) -> dict:
        """Lê arquivo z0_values.dat"""
        z0_dict = {}
        
        with open(z0_file, 'r') as f:
            for line in f:
                if line.startswith('#') or not line.strip():
                    continue
                
                parts = line.split()
                if len(parts) >= 2:
                    try:
                        win = int(parts[0])
                        z0 = float(parts[1])
                        z0_dict[win] = z0
                    except ValueError:
                        continue
        
        return z0_dict
    
    def plot_heatmap(self, replica_dir: str = "replica1",
                    z0_file: str = "wham_inputs/z0_values.dat",
                    output_file: str = "FigS5_histogram_heatmap.png",
                    dpi: int = 600):
        """
        Gera heatmap 2D de z vs window.
        """
        
        if self.verbose:
            print("=" * 60)
            print("Processing: Umbrella Window Histograms (Heatmap)")
            print("=" * 60)
            print(f"Extracting histograms for all windows...\n")
        
        windows, z_edges, histograms, z0_dict = self.extract_all_histograms(
            replica_dir, z0_file, n_bins=80
        )
        
        # Normalizar para densidade
        histograms_norm = histograms / (np.sum(histograms, axis=1, keepdims=True) + 1e-10)
        
        # Preparar figura
        self._set_publication_style()
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # Z centers para plot
        z_centers = (z_edges[:-1] + z_edges[1:]) / 2
        
        # Heatmap com escala logarítmica
        im = ax.imshow(histograms_norm, aspect='auto', origin='lower',
                       extent=[z_centers[0], z_centers[-1], windows[0], windows[-1]],
                       cmap='YlOrRd', interpolation='bilinear')
        
        # Adicionar linhas de z₀ (centros umbrella)
        z0_values = [z0_dict.get(w, 0) for w in windows]
        ax.plot(z0_values, windows, 'b-', linewidth=2.5, alpha=0.7, label='Umbrella centers (z₀)')
        
        # Labels e título
        ax.set_xlabel('Reaction Coordinate z (nm)', fontsize=13, fontweight='bold')
        ax.set_ylabel('Window Index', fontsize=13, fontweight='bold')
        ax.set_title('Probability Distributions P(z) for All Umbrella Windows',
                    fontsize=14, fontweight='bold')
        
        # Colorbar
        cbar = plt.colorbar(im, ax=ax, label='Probability Density (normalized)')
        cbar.ax.tick_params(labelsize=10)
        
        # Grid
        ax.grid(True, linestyle=':', alpha=0.2, linewidth=0.5)
        ax.set_axisbelow(True)
        
        # Legenda
        ax.legend(loc='upper right', fontsize=11, framealpha=0.95)
        
        # Y-axis: mostrar alguns windows importantes
        ax.set_yticks([0, 10, 20, 30, 40, 45])
        
        plt.tight_layout()
        plt.savefig(output_file, dpi=dpi, bbox_inches='tight', facecolor='white')
        
        if self.verbose:
            print(f"\n✓ Figure saved to: {output_file}\n")
            self._print_overlap_analysis(windows, z0_dict, z_centers, histograms_norm)
        
        plt.close()
    
    def plot_overlaid_distributions(self, replica_dir: str = "replica1",
                                   z0_file: str = "wham_inputs/z0_values.dat",
                                   output_file: str = "FigS5_histogram_overlaid.png",
                                   dpi: int = 600):
        """
        Gera figura com curvas sobrepostas de todas as janelas.
        """
        
        if self.verbose:
            print("=" * 60)
            print("Processing: Umbrella Window Histograms (Overlaid)")
            print("=" * 60)
            print(f"Extracting histograms for all windows...\n")
        
        windows, z_edges, histograms, z0_dict = self.extract_all_histograms(
            replica_dir, z0_file, n_bins=80
        )
        
        # Normalizar
        histograms_norm = histograms / (np.sum(histograms, axis=1, keepdims=True) + 1e-10)
        
        # Z centers
        z_centers = (z_edges[:-1] + z_edges[1:]) / 2
        
        # Preparar figura
        self._set_publication_style()
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Colormap para as 46 janelas
        cmap = plt.cm.get_cmap('viridis')
        colors = cmap(np.linspace(0, 1, len(windows)))
        
        # Plot cada janela com cor suave
        for i, (win, color) in enumerate(zip(windows, colors)):
            ax.fill_between(z_centers, 0, histograms_norm[i], alpha=0.3, 
                           color=color, label=f'W{win}' if i % 5 == 0 else '')
            ax.plot(z_centers, histograms_norm[i], color=color, linewidth=0.8, alpha=0.7)
        
        # Adicionar linhas verticais nos z₀
        z0_values = [z0_dict.get(w, 0) for w in windows]
        
        # Cores para z₀ (azul para água, cinza para interface, laranja para membrana)
        for z0, win in zip(z0_values, windows):
            if z0 > 3.0:
                color_z0 = 'blue'
                alpha_z0 = 0.3
            elif z0 > 1.5:
                color_z0 = 'gray'
                alpha_z0 = 0.3
            else:
                color_z0 = 'orange'
                alpha_z0 = 0.3
            
            ax.axvline(z0, color=color_z0, linestyle=':', alpha=alpha_z0, linewidth=0.5)
        
        ax.set_xlabel('Reaction Coordinate z (nm)', fontsize=13, fontweight='bold')
        ax.set_ylabel('Probability Density (normalized)', fontsize=13, fontweight='bold')
        ax.set_title('Overlaid Probability Distributions P(z) for All Umbrella Windows',
                    fontsize=14, fontweight='bold')
        
        ax.grid(True, linestyle=':', alpha=0.3)
        ax.set_axisbelow(True)
        
        plt.tight_layout()
        plt.savefig(output_file, dpi=dpi, bbox_inches='tight', facecolor='white')
        
        if self.verbose:
            print(f"\n✓ Figure saved to: {output_file}\n")
            self._print_overlap_analysis(windows, z0_dict, z_centers, histograms_norm)
        
        plt.close()
    
    def _print_overlap_analysis(self, windows, z0_dict, z_centers, histograms):
        """Analisa e imprime métricas de sobreposição."""
        
        print("=" * 60)
        print("OVERLAP ANALYSIS")
        print("=" * 60)
        
        # Verificar overlap entre janelas consecutivas
        overlap_ratios = []
        
        for i in range(len(windows) - 1):
            win1, win2 = windows[i], windows[i+1]
            hist1, hist2 = histograms[i], histograms[i+1]
            
            # Sobreposição: mínimo de duas distribuições
            overlap = np.sum(np.minimum(hist1, hist2)) / np.sum(np.maximum(hist1, hist2))
            overlap_ratios.append(overlap)
        
        mean_overlap = np.mean(overlap_ratios)
        min_overlap = np.min(overlap_ratios)
        
        print(f"\nConsecutive Window Overlaps:")
        print(f"  Mean overlap:     {mean_overlap:.1%}")
        print(f"  Min overlap:      {min_overlap:.1%}")
        print(f"  Status:           ", end="")
        
        if mean_overlap > 0.5:
            print("✅ EXCELLENT (>50%)")
        elif mean_overlap > 0.3:
            print("✅ GOOD (30-50%)")
        else:
            print("⚠️  POOR (<30%)")
        
        # Verificar se há "buracos" (regiões sem cobertura)
        combined_hist = np.sum(histograms, axis=0)
        zero_bins = np.sum(combined_hist == 0)
        coverage = (len(combined_hist) - zero_bins) / len(combined_hist)
        
        print(f"\nReaction Coordinate Coverage:")
        print(f"  Bins with data:   {coverage:.1%}")
        print(f"  Status:           ", end="")
        
        if coverage > 0.95:
            print("✅ EXCELLENT (>95%)")
        elif coverage > 0.90:
            print("✅ GOOD (90-95%)")
        else:
            print("⚠️  MODERATE (<90%)")
        
        print("\n" + "=" * 60)
    
    @staticmethod
    def _set_publication_style():
        """Configura estilo publication-ready."""
        plt.rcParams.update({
            'font.family': 'DejaVu Sans',
            'font.size': 10,
            'axes.linewidth': 1.2,
            'axes.labelsize': 12,
            'xtick.labelsize': 11,
            'ytick.labelsize': 11,
            'xtick.major.width': 1.0,
            'ytick.major.width': 1.0,
            'xtick.major.size': 4,
            'ytick.major.size': 4,
            'xtick.direction': 'in',
            'ytick.direction': 'in',
            'legend.frameon': True,
            'legend.fontsize': 10,
        })


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure S5: Histogram Overlaps for Umbrella Windows",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Usage examples:
    python plot_umbrella_histograms_s5.py --replica replica1
    python plot_umbrella_histograms_s5.py --replica replica1 --style heatmap
    python plot_umbrella_histograms_s5.py --replica replica1 --style overlaid
    python plot_umbrella_histograms_s5.py --replica replica1 --both
        """
    )
    
    parser.add_argument('--replica', type=str, default='replica1',
                       help='Replica directory (default: replica1)')
    parser.add_argument('--z0-file', type=str, default='wham_inputs/z0_values.dat',
                       help='Path to z0_values.dat')
    parser.add_argument('--style', type=str, default='heatmap',
                       choices=['heatmap', 'overlaid'],
                       help='Plot style (default: heatmap)')
    parser.add_argument('--both', action='store_true',
                       help='Generate both heatmap and overlaid versions')
    parser.add_argument('--dpi', type=int, default=600,
                       help='Resolution in DPI (default: 600)')
    parser.add_argument('-q', '--quiet', action='store_true',
                       help='Quiet mode')
    
    args = parser.parse_args()
    
    analyzer = UmbrellaHistogramAnalyzer(verbose=not args.quiet)
    
    try:
        if args.both or args.style == 'heatmap':
            analyzer.plot_heatmap(
                replica_dir=args.replica,
                z0_file=args.z0_file,
                output_file='FigS5_histogram_heatmap.png',
                dpi=args.dpi
            )
        
        if args.both or args.style == 'overlaid':
            analyzer.plot_overlaid_distributions(
                replica_dir=args.replica,
                z0_file=args.z0_file,
                output_file='FigS5_histogram_overlaid.png',
                dpi=args.dpi
            )
        
        print("\n" + "=" * 60)
        print("✓ Figure S5 generated successfully!")
        print("=" * 60)
    
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
