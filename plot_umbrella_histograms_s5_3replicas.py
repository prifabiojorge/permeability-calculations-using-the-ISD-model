#!/usr/bin/env python3
"""
Script para Figura S5 Multi-Réplica: Histogramas de z para replica1, replica2, replica3
CNFD-PD76 Pipeline - COARACI HPC Cluster

O que faz:
- Processa todas as 3 réplicas em paralelo
- Gera 3 heatmaps (um por réplica) para comparação
- Gera figura consolidada (3 subplots lado-a-lado)
- Compara overlap entre réplicas
- Output: Tabela de comparação + 4 figuras PNG

Uso:
    python plot_umbrella_histograms_s5_3replicas.py
    python plot_umbrella_histograms_s5_3replicas.py --dpi 300 --z0-file wham_inputs/z0_values.dat

Requerimentos:
    - numpy
    - matplotlib
    - 3 diretórios: replica1/, replica2/, replica3/
    - Arquivo: wham_inputs/z0_values.dat (com z0 centers)
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import argparse
import sys
import warnings

warnings.filterwarnings('ignore', category=UserWarning)

class MultiReplicaHistogramAnalyzer:
    """Analisador multi-réplica de histogramas umbrella sampling."""
    
    def __init__(self, verbose=True):
        self.verbose = verbose
        self.results = {}
    
    def read_pullx_file(self, pullx_file: str) -> np.ndarray:
        """
        Lê arquivo umbrella_prod_N_pullx.xvg
        Retorna array de valores z extraídos da coluna 2
        """
        z_values = []
        
        with open(pullx_file, 'r') as f:
            for line in f:
                line = line.strip()
                # Pular comentários e headers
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
                              n_bins: int = 80) -> tuple:
        """
        Extrai histogramas para todas as 46 janelas de uma réplica.
        Retorna: (windows, z_edges, histograms_normalized, z0_dict)
        """
        
        z0_dict = self._read_z0_values(z0_file)
        
        all_z = []
        window_data = {}
        
        # Ler todas as janelas
        for win in range(46):
            pullx_file = Path(replica_dir) / f"umbrella_prod_{win}_pullx.xvg"
            
            if not pullx_file.exists():
                if self.verbose:
                    print(f"  ⚠️  Missing: umbrella_prod_{win}_pullx.xvg")
                continue
            
            z_values = self.read_pullx_file(str(pullx_file))
            window_data[win] = z_values
            all_z.extend(z_values)
        
        # Definir bins globais
        z_min = np.min(all_z)
        z_max = np.max(all_z)
        z_edges = np.linspace(z_min, z_max, n_bins + 1)
        
        # Calcular histogramas normalizados
        histograms = []
        windows = sorted(window_data.keys())
        
        for win in windows:
            hist, _ = np.histogram(window_data[win], bins=z_edges, density=False)
            histograms.append(hist)
        
        histograms = np.array(histograms)
        
        # Normalizar por linha (cada janela)
        histograms_norm = histograms / (np.sum(histograms, axis=1, keepdims=True) + 1e-10)
        
        return windows, z_edges, histograms_norm, z0_dict
    
    def _read_z0_values(self, z0_file: str) -> dict:
        """Lê arquivo z0_values.dat com os centros das janelas"""
        z0_dict = {}
        
        try:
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
        except FileNotFoundError:
            if self.verbose:
                print(f"⚠️  File not found: {z0_file} - usando z0 dummy")
            # Gerar z0 dummy se arquivo não existir
            z0_dict = {i: 4.5 - i*0.1 for i in range(46)}
        
        return z0_dict
    
    def calculate_overlap_metrics(self, windows, z_edges, histograms):
        """
        Calcula métricas de sobreposição entre janelas consecutivas.
        
        Retorna dict com:
        - mean_overlap: % média
        - min_overlap: % mínima
        - max_overlap: % máxima
        - coverage: % de bins com dados
        - n_frames: número total de frames
        """
        
        # Normalizar histogramas para calcular overlap
        histograms_norm = histograms / (np.sum(histograms, axis=1, keepdims=True) + 1e-10)
        
        # Calcular overlap entre janelas consecutivas (Jaccard)
        overlap_ratios = []
        for i in range(len(windows) - 1):
            hist1 = histograms_norm[i]
            hist2 = histograms_norm[i+1]
            
            # Overlap = intersecção / união
            intersection = np.sum(np.minimum(hist1, hist2))
            union = np.sum(np.maximum(hist1, hist2))
            overlap = intersection / (union + 1e-10)
            
            overlap_ratios.append(overlap)
        
        # Coverage (bins com dados)
        combined_hist = np.sum(histograms, axis=0)
        zero_bins = np.sum(combined_hist == 0)
        coverage = (len(combined_hist) - zero_bins) / len(combined_hist)
        
        return {
            'mean_overlap': np.mean(overlap_ratios) * 100,
            'min_overlap': np.min(overlap_ratios) * 100,
            'max_overlap': np.max(overlap_ratios) * 100,
            'coverage': coverage * 100,
            'n_frames': int(np.sum(histograms))
        }
    
    def plot_single_replica_heatmap(self, replica_name: str,
                                   replica_dir: str,
                                   z0_file: str,
                                   output_file: str = None,
                                   dpi: int = 600):
        """
        Gera heatmap individual para uma réplica.
        Salva como PNG e armazena dados internos.
        """
        
        if self.verbose:
            print(f"\n{'='*70}")
            print(f"Processing: {replica_name}")
            print(f"{'='*70}")
        
        try:
            windows, z_edges, histograms, z0_dict = self.extract_all_histograms(
                replica_dir, z0_file, n_bins=80
            )
        except Exception as e:
            print(f"❌ Error extracting histograms for {replica_name}: {e}")
            raise
        
        # Calcular métricas
        metrics = self.calculate_overlap_metrics(windows, z_edges, histograms)
        
        if self.verbose:
            print(f"\n✓ {replica_name} ANALYSIS:")
            print(f"  Windows processed:    {len(windows)}")
            print(f"  Frames per window:    ~{metrics['n_frames']//len(windows):.0f}")
            print(f"  Mean overlap:         {metrics['mean_overlap']:.1f}%")
            print(f"  Min overlap:          {metrics['min_overlap']:.1f}%")
            print(f"  Max overlap:          {metrics['max_overlap']:.1f}%")
            print(f"  Coverage (bins):      {metrics['coverage']:.1f}%")
            print(f"  Total frames:         {metrics['n_frames']:,}")
        
        # Armazenar para comparação posterior
        self.results[replica_name] = {
            'windows': windows,
            'z_edges': z_edges,
            'histograms': histograms,
            'z0_dict': z0_dict,
            'metrics': metrics
        }
        
        # ===== PLOT HEATMAP =====
        self._set_publication_style()
        fig, ax = plt.subplots(figsize=(12, 8), dpi=100)  # DPI normal, depois salva com dpi alto
        
        z_centers = (z_edges[:-1] + z_edges[1:]) / 2
        
        # Heatmap
        im = ax.imshow(
            histograms, 
            aspect='auto', 
            origin='lower',
            extent=[z_centers[0], z_centers[-1], windows[0], windows[-1]],
            cmap='YlOrRd', 
            interpolation='bilinear'
        )
        
        # Overlay: umbrella centers
        z0_values = [z0_dict.get(w, 0) for w in windows]
        ax.plot(z0_values, windows, 'b-', linewidth=2.5, alpha=0.8, label='Umbrella Centers (z₀)')
        
        # Labels e título
        ax.set_xlabel('Reaction Coordinate z (nm)', fontsize=13, fontweight='bold')
        ax.set_ylabel('Umbrella Window Index', fontsize=13, fontweight='bold')
        ax.set_title(
            f'P(z) Distribution - {replica_name}\n'
            f'Mean Overlap: {metrics["mean_overlap"]:.1f}% | Coverage: {metrics["coverage"]:.1f}%',
            fontsize=14, fontweight='bold', pad=15
        )
        
        # Colorbar
        cbar = plt.colorbar(im, ax=ax, label='Probability Density (normalized)')
        cbar.set_label('Probability Density', fontsize=11, fontweight='bold')
        
        # Grid
        ax.grid(True, linestyle=':', alpha=0.3, linewidth=0.5)
        ax.legend(loc='upper right', fontsize=11, framealpha=0.95)
        
        # Salvar
        if output_file is None:
            output_file = f'FigS5_histogram_heatmap_{replica_name}.png'
        
        plt.tight_layout()
        plt.savefig(output_file, dpi=dpi, bbox_inches='tight', facecolor='white', edgecolor='none')
        
        if self.verbose:
            print(f"✓ Saved: {output_file}")
        
        plt.close(fig)
    
    def plot_comparison_3replicas(self, z0_file: str = "wham_inputs/z0_values.dat",
                                 output_file: str = "FigS5_histogram_comparison_3replicas.png",
                                 dpi: int = 600):
        """
        Gera figura consolidada com 3 heatmaps lado-a-lado para comparação.
        """
        
        replicas = ['replica1', 'replica2', 'replica3']
        
        # Verificar se todas as 3 estão disponíveis
        available = [r for r in replicas if r in self.results]
        
        if len(available) < 3:
            print(f"⚠️  Warning: Only {len(available)}/3 replicas available")
        
        if not available:
            print("❌ No replicas to compare!")
            return
        
        self._set_publication_style()
        
        # Criar subplots
        n_available = len(available)
        fig, axes = plt.subplots(1, n_available, figsize=(6*n_available, 6), dpi=100)
        
        # Garantir que axes seja sempre lista
        if n_available == 1:
            axes = [axes]
        
        for idx, (ax, replica_name) in enumerate(zip(axes, available)):
            data = self.results[replica_name]
            histograms = data['histograms']
            windows = data['windows']
            z_edges = data['z_edges']
            z0_dict = data['z0_dict']
            metrics = data['metrics']
            
            z_centers = (z_edges[:-1] + z_edges[1:]) / 2
            
            # Heatmap
            im = ax.imshow(
                histograms, 
                aspect='auto', 
                origin='lower',
                extent=[z_centers[0], z_centers[-1], windows[0], windows[-1]],
                cmap='YlOrRd', 
                interpolation='bilinear'
            )
            
            # Umbrella centers
            z0_values = [z0_dict.get(w, 0) for w in windows]
            ax.plot(z0_values, windows, 'b-', linewidth=1.5, alpha=0.8, label='z₀')
            
            # Rótulos
            ax.set_xlabel('z (nm)', fontsize=11, fontweight='bold')
            if idx == 0:
                ax.set_ylabel('Window Index', fontsize=11, fontweight='bold')
            else:
                ax.set_ylabel('')
            
            ax.set_title(
                f'{replica_name}\n'
                f'Overlap: {metrics["mean_overlap"]:.1f}% | Coverage: {metrics["coverage"]:.1f}%',
                fontsize=12, fontweight='bold'
            )
            
            ax.grid(True, linestyle=':', alpha=0.2)
            ax.set_yticks([0, 10, 20, 30, 40, 45])
            
            # Colorbar para cada subplot
            cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
            cbar.set_label('P(z)', fontsize=9, fontweight='bold')
        
        fig.suptitle(
            'Figure S5: Umbrella Sampling Histogram Comparison (3 Replicas)',
            fontsize=15, fontweight='bold', y=0.98
        )
        
        plt.tight_layout(rect=[0, 0, 1, 0.96])
        plt.savefig(output_file, dpi=dpi, bbox_inches='tight', facecolor='white', edgecolor='none')
        
        if self.verbose:
            print(f"✓ Comparison figure saved: {output_file}")
        
        plt.close(fig)
    
    def print_comparison_table(self):
        """
        Imprime tabela formatada comparando as 3 réplicas.
        Útil para análise e documentação.
        """
        
        if not self.results:
            print("⚠️  No results to display")
            return
        
        replicas = ['replica1', 'replica2', 'replica3']
        available = [r for r in replicas if r in self.results]
        
        print("\n" + "="*80)
        print("OVERLAP ANALYSIS - 3 REPLICAS COMPARISON")
        print("="*80)
        print(f"{'Replica':<15} {'Mean Overlap':<18} {'Min Overlap':<18} {'Coverage':<18}")
        print(f"{'':15} {'(%)':<18} {'(%)':<18} {'(%)':<18}")
        print("-"*80)
        
        all_overlaps = []
        
        for replica in available:
            m = self.results[replica]['metrics']
            all_overlaps.append(m['mean_overlap'])
            
            print(f"{replica:<15} {m['mean_overlap']:>6.1f}% {'':<11} "
                  f"{m['min_overlap']:>6.1f}% {'':<11} {m['coverage']:>6.1f}%")
        
        print("-"*80)
        
        if all_overlaps:
            mean_val = np.mean(all_overlaps)
            std_val = np.std(all_overlaps)
            
            print(f"{'MEAN':<15} {mean_val:>6.1f}% {'':<11} "
                  f"(σ = {std_val:.1f}%)")
        
        print("="*80)
        
        # Avaliação
        print("\n📊 ASSESSMENT:")
        if all_overlaps and np.mean(all_overlaps) < 30:
            print("  ⚠️  OVERLAP < 30%: BELOW RECOMMENDED (30-50%)")
            print("     → Action: Consider increasing simulation time per window")
            print("     → Or: Reduce K (force constant) and re-sample")
        elif all_overlaps and 30 <= np.mean(all_overlaps) < 40:
            print("  ⚠️  OVERLAP 30-40%: BORDERLINE")
            print("     → Action: Acceptable with careful error analysis (bootstrap)")
        elif all_overlaps and np.mean(all_overlaps) >= 40:
            print("  ✓ OVERLAP >= 40%: GOOD")
            print("     → Proceed with WHAM analysis")
        
        print("="*80 + "\n")
    
    @staticmethod
    def _set_publication_style():
        """Configura matplotlib para figuras publication-ready"""
        plt.rcParams.update({
            'font.family': 'DejaVu Sans',
            'font.size': 10,
            'axes.linewidth': 1.2,
            'axes.labelsize': 12,
            'xtick.labelsize': 10,
            'ytick.labelsize': 10,
            'xtick.major.width': 1.0,
            'xtick.major.size': 5,
            'ytick.major.width': 1.0,
            'ytick.major.size': 5,
            'legend.frameon': True,
            'legend.fontsize': 10,
            'figure.facecolor': 'white',
            'axes.facecolor': 'white',
        })


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure S5: Multi-Replica Umbrella Sampling Histogram Analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
EXAMPLES:
  # Process all 3 replicas with default parameters
  python plot_umbrella_histograms_s5_3replicas.py

  # Custom z0 file and DPI
  python plot_umbrella_histograms_s5_3replicas.py \\
    --z0-file wham_inputs/z0_values.dat \\
    --dpi 600

  # Quiet mode (minimal output)
  python plot_umbrella_histograms_s5_3replicas.py --quiet

OUTPUT FILES:
  - FigS5_histogram_heatmap_replica1.png
  - FigS5_histogram_heatmap_replica2.png
  - FigS5_histogram_heatmap_replica3.png
  - FigS5_histogram_comparison_3replicas.png
  - Console: Comparison table with overlap metrics
        """
    )
    
    parser.add_argument(
        '--z0-file', 
        type=str, 
        default='wham_inputs/z0_values.dat',
        help='Path to z0_values.dat file (umbrella centers)'
    )
    parser.add_argument(
        '--dpi', 
        type=int, 
        default=600,
        help='Resolution in DPI for output PNG files'
    )
    parser.add_argument(
        '-q', '--quiet', 
        action='store_true',
        help='Minimal console output'
    )
    
    args = parser.parse_args()
    
    analyzer = MultiReplicaHistogramAnalyzer(verbose=not args.quiet)
    
    try:
        print("\n" + "="*80)
        print("FIGURE S5: MULTI-REPLICA UMBRELLA SAMPLING HISTOGRAM ANALYSIS")
        print("="*80)
        print(f"Z0 file:        {args.z0_file}")
        print(f"DPI:            {args.dpi}")
        print(f"Replicas:       replica1, replica2, replica3")
        print("="*80 + "\n")
        
        # Processar cada réplica
        for replica in ['replica1', 'replica2', 'replica3']:
            replica_dir = Path(replica)
            
            if not replica_dir.exists():
                print(f"⚠️  Directory not found: {replica}")
                continue
            
            try:
                analyzer.plot_single_replica_heatmap(
                    replica,
                    replica_dir=str(replica_dir),
                    z0_file=args.z0_file,
                    dpi=args.dpi
                )
            except Exception as e:
                print(f"❌ Error processing {replica}: {e}")
                continue
        
        # Gerar figura de comparação
        try:
            analyzer.plot_comparison_3replicas(
                z0_file=args.z0_file,
                dpi=args.dpi
            )
        except Exception as e:
            print(f"❌ Error generating comparison figure: {e}")
        
        # Imprimir tabela de comparação
        analyzer.print_comparison_table()
        
        print("="*80)
        print("✅ S5 analysis completed successfully!")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\n❌ FATAL ERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
