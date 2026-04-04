#!/usr/bin/env python3
"""
Script para Figura S6: Histogramas Agregados do WHAM (hist_final.xvg)
CNFD-PD76 Pipeline - COARACI HPC Cluster

O que mostra:
- Occupancy (counts) vs z (nm) do arquivo hist_final.xvg
- Resultado combinado de todas as 3 réplicas após análise WHAM
- Identifica regiões de amostragem fraca vs forte

Objetivo:
- Demonstrar amostragem contínua ao longo de todo z
- Destacar onde amostragem é mais/menos densa
- Validar que não há gaps críticos

Input:
- hist_final.xvg (output do gmx wham)
  Formato típico:
  # Coluna 1: z (nm)
  # Coluna 2: counts ou probability
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import argparse
import sys

class WHAMHistogramAnalyzer:
    """Analisador de histograma final do WHAM."""
    
    def __init__(self, verbose=True):
        self.verbose = verbose
    
    def read_hist_final(self, hist_file: str) -> tuple:
        """
        Lê arquivo hist_final.xvg do gmx wham.
        
        Returns:
            z_values: coordenadas z (nm)
            counts: número de observações por bin
        """
        z_values = []
        counts = []
        
        with open(hist_file, 'r') as f:
            for line in f:
                line = line.strip()
                
                # Skip comments and empty lines
                if not line or line.startswith('@') or line.startswith('#'):
                    continue
                
                parts = line.split()
                if len(parts) >= 2:
                    try:
                        z = float(parts[0])
                        count = float(parts[1])
                        z_values.append(z)
                        counts.append(count)
                    except ValueError:
                        continue
        
        return np.array(z_values), np.array(counts)
    
    def analyze_sampling(self, z_values, counts, threshold_weak=0.1):
        """
        Analisa qualidade de amostragem ao longo de z.
        
        Args:
            z_values: array de coordenadas z
            counts: array de contagens
            threshold_weak: fração de máximo para considerar "fraca"
        
        Returns:
            dict com estatísticas de amostragem
        """
        
        counts_norm = counts / np.max(counts)
        
        # Identificar regiões fracas
        weak_mask = counts_norm < threshold_weak
        weak_regions = []
        
        in_weak = False
        start_weak = None
        
        for i, (z, is_weak) in enumerate(zip(z_values, weak_mask)):
            if is_weak and not in_weak:
                start_weak = z
                in_weak = True
            elif not is_weak and in_weak:
                weak_regions.append((start_weak, z_values[i-1]))
                in_weak = False
        
        # Close last region if needed
        if in_weak:
            weak_regions.append((start_weak, z_values[-1]))
        
        # Gaps (zero counts)
        zero_mask = counts == 0
        n_zeros = np.sum(zero_mask)
        
        # Coverage
        coverage = (len(counts) - n_zeros) / len(counts)
        
        return {
            'total_bins': len(z_values),
            'total_counts': np.sum(counts),
            'mean_counts': np.mean(counts),
            'median_counts': np.median(counts),
            'max_counts': np.max(counts),
            'min_counts': np.min(counts[counts > 0]) if np.any(counts > 0) else 0,
            'n_zero_bins': n_zeros,
            'coverage': coverage * 100,
            'weak_regions': weak_regions,
            'n_weak_bins': np.sum(weak_mask),
            'frac_weak': np.sum(weak_mask) / len(counts) * 100
        }
    
    def identify_regions(self, z_values):
        """Identifica regiões biológicas (água, interface, membrana)."""
        
        regions = []
        
        for z in z_values:
            if z > 3.0:
                regions.append('Bulk Water')
            elif z > 1.5:
                regions.append('Interface')
            else:
                regions.append('Membrane')
        
        return np.array(regions)
    
    def plot_hist_final(self, hist_file: str = "hist_final.xvg",
                       output_file: str = "FigS6_wham_histogram_final.png",
                       dpi: int = 600,
                       plot_style: str = "bar"):
        """
        Gera figura S6: histograma final do WHAM.
        
        Args:
            hist_file: arquivo hist_final.xvg
            output_file: nome do output
            dpi: resolução
            plot_style: 'bar' ou 'line'
        """
        
        if self.verbose:
            print("=" * 70)
            print("Processing: WHAM Final Histogram (Figure S6)")
            print("=" * 70)
        
        # Ler dados
        z_values, counts = self.read_hist_final(hist_file)
        
        if len(z_values) == 0:
            raise ValueError(f"No data found in {hist_file}")
        
        # Análise
        stats = self.analyze_sampling(z_values, counts, threshold_weak=0.1)
        
        if self.verbose:
            print(f"\nFile: {hist_file}")
            print(f"  Total bins:        {stats['total_bins']}")
            print(f"  Total counts:      {stats['total_counts']:.0f}")
            print(f"  Mean counts/bin:   {stats['mean_counts']:.1f}")
            print(f"  Median counts/bin: {stats['median_counts']:.1f}")
            print(f"  Max counts:        {stats['max_counts']:.0f}")
            print(f"  Zero bins:         {stats['n_zero_bins']} ({100-stats['coverage']:.1f}%)")
            print(f"  Coverage:          {stats['coverage']:.1f}%")
            print(f"  Weak bins (<10%):  {stats['n_weak_bins']} ({stats['frac_weak']:.1f}%)")
        
        # Identificar regiões
        regions = self.identify_regions(z_values)
        
        # Preparar figura
        self._set_publication_style()
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Background colorido por região
        ax.axvspan(z_values[0], 3.0, alpha=0.1, color='blue', label='Bulk Water')
        ax.axvspan(1.5, 3.0, alpha=0.1, color='gray', label='Interface')
        ax.axvspan(z_values[-1], 1.5, alpha=0.1, color='orange', label='Membrane')
        
        # Plot histogram
        if plot_style == "bar":
            bin_width = np.mean(np.diff(z_values))
            ax.bar(z_values, counts, width=bin_width*0.9, 
                  color='darkblue', alpha=0.7, edgecolor='black', linewidth=0.5)
        else:  # line
            ax.plot(z_values, counts, color='darkblue', linewidth=2, alpha=0.8)
            ax.fill_between(z_values, 0, counts, color='darkblue', alpha=0.3)
        
        # Highlight weak regions
        threshold = stats['max_counts'] * 0.1
        weak_mask = counts < threshold
        
        if np.any(weak_mask):
            ax.fill_between(z_values, 0, counts, where=weak_mask,
                          color='red', alpha=0.3, label='Weak sampling (<10%)')
        
        # Highlight zero bins
        zero_mask = counts == 0
        if np.any(zero_mask):
            for z in z_values[zero_mask]:
                ax.axvline(z, color='red', linestyle=':', alpha=0.5, linewidth=1)
        
        # Labels
        ax.set_xlabel('Reaction Coordinate z (nm)', fontsize=14, fontweight='bold')
        ax.set_ylabel('Sampling Counts (observations)', fontsize=14, fontweight='bold')
        ax.set_title('Total Sampling Along Reaction Coordinate (WHAM Final Histogram)',
                    fontsize=15, fontweight='bold')
        
        # Grid
        ax.grid(True, axis='y', linestyle=':', alpha=0.3)
        ax.set_axisbelow(True)
        
        # Legend
        handles, labels = ax.get_legend_handles_labels()
        # Remove duplicates
        by_label = dict(zip(labels, handles))
        ax.legend(by_label.values(), by_label.keys(), 
                 loc='upper right', fontsize=11, framealpha=0.95)
        
        # Statistics text box
        textstr = '\n'.join([
            f'Total observations: {stats["total_counts"]:.0f}',
            f'Coverage: {stats["coverage"]:.1f}%',
            f'Mean/bin: {stats["mean_counts"]:.1f}',
            f'Weak bins: {stats["n_weak_bins"]} ({stats["frac_weak"]:.1f}%)'
        ])
        
        props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
        ax.text(0.02, 0.98, textstr, transform=ax.transAxes, fontsize=10,
               verticalalignment='top', bbox=props)
        
        plt.tight_layout()
        plt.savefig(output_file, dpi=dpi, bbox_inches='tight', facecolor='white')
        
        if self.verbose:
            print(f"\n✓ Figure saved: {output_file}")
        
        plt.close()
        
        # Print warnings if needed
        if stats['n_zero_bins'] > 0:
            print(f"\n⚠️  WARNING: {stats['n_zero_bins']} bins with zero counts!")
            print(f"   This may indicate gaps in sampling.")
        
        if stats['frac_weak'] > 20:
            print(f"\n⚠️  WARNING: {stats['frac_weak']:.1f}% of bins are weakly sampled (<10% max)")
            print(f"   Consider extending simulation time.")
        
        if stats['weak_regions']:
            print(f"\n⚠️  Weak sampling regions (z coordinate):")
            for start, end in stats['weak_regions']:
                print(f"     {start:.2f} - {end:.2f} nm")
        
        return stats
    
    def compare_sampling_by_region(self, hist_file: str):
        """Compara amostragem entre regiões biológicas."""
        
        z_values, counts = self.read_hist_final(hist_file)
        regions = self.identify_regions(z_values)
        
        print("\n" + "=" * 70)
        print("SAMPLING BY REGION")
        print("=" * 70)
        
        for region_name in ['Bulk Water', 'Interface', 'Membrane']:
            mask = regions == region_name
            if np.any(mask):
                region_counts = counts[mask]
                region_z = z_values[mask]
                
                print(f"\n{region_name}:")
                print(f"  z range:       {region_z[0]:.2f} - {region_z[-1]:.2f} nm")
                print(f"  Total counts:  {np.sum(region_counts):.0f}")
                print(f"  Mean/bin:      {np.mean(region_counts):.1f}")
                print(f"  Median/bin:    {np.median(region_counts):.1f}")
                print(f"  Zero bins:     {np.sum(region_counts == 0)}")
        
        print("=" * 70)
    
    @staticmethod
    def _set_publication_style():
        """Configura estilo publication-ready."""
        plt.rcParams.update({
            'font.family': 'DejaVu Sans',
            'font.size': 11,
            'axes.linewidth': 1.2,
            'axes.labelsize': 13,
            'xtick.labelsize': 11,
            'ytick.labelsize': 11,
            'xtick.major.width': 1.0,
            'ytick.major.width': 1.0,
            'xtick.major.size': 5,
            'ytick.major.size': 5,
            'xtick.direction': 'in',
            'ytick.direction': 'in',
            'legend.frameon': True,
            'legend.fontsize': 10,
        })


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure S6: WHAM Final Histogram",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Usage examples:
    python plot_wham_histogram_s6.py
    python plot_wham_histogram_s6.py --hist-file wham_combined/hist_final.xvg
    python plot_wham_histogram_s6.py --style line
    python plot_wham_histogram_s6.py --compare-regions
        """
    )
    
    parser.add_argument('--hist-file', type=str, default='hist_final.xvg',
                       help='Path to hist_final.xvg from WHAM')
    parser.add_argument('--output', type=str, default='FigS6_wham_histogram_final.png',
                       help='Output filename')
    parser.add_argument('--style', type=str, default='bar',
                       choices=['bar', 'line'],
                       help='Plot style: bar or line')
    parser.add_argument('--compare-regions', action='store_true',
                       help='Compare sampling by biological region')
    parser.add_argument('--dpi', type=int, default=600,
                       help='Resolution in DPI')
    parser.add_argument('-q', '--quiet', action='store_true',
                       help='Quiet mode')
    
    args = parser.parse_args()
    
    analyzer = WHAMHistogramAnalyzer(verbose=not args.quiet)
    
    try:
        # Check if file exists
        if not Path(args.hist_file).exists():
            print(f"❌ Error: File not found: {args.hist_file}")
            print(f"\n💡 HINT: Run WHAM first to generate hist_final.xvg")
            print(f"   Example: gmx wham -it tpr_files.dat -ix pullx_files.dat -o pmf.xvg")
            sys.exit(1)
        
        # Generate plot
        stats = analyzer.plot_hist_final(
            hist_file=args.hist_file,
            output_file=args.output,
            dpi=args.dpi,
            plot_style=args.style
        )
        
        # Compare by region if requested
        if args.compare_regions:
            analyzer.compare_sampling_by_region(args.hist_file)
        
        print("\n" + "=" * 70)
        print("✅ Figure S6 generated successfully!")
        print("=" * 70)
        
        # Final assessment
        if stats['coverage'] > 95 and stats['frac_weak'] < 20:
            print("\n✅ EXCELLENT: Sampling is continuous and strong throughout")
        elif stats['coverage'] > 90:
            print("\n✅ GOOD: Sampling is mostly continuous with some weak regions")
        else:
            print("\n⚠️  CAUTION: Significant gaps or weak sampling detected")
            print("   Consider extending simulation time or adding more windows")
    
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
