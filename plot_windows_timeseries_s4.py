#!/usr/bin/env python3
"""
Script para Figura S4: z(t) em Janelas de Umbrella Representativas
VERSÃO CORRIGIDA - Lê de umbrella_prod_N_pullx.xvg
Adaptado para: CNFD-PD76 Pipeline - COARACI HPC Cluster

O que mostra:
- 3 subplots lado-a-lado: windows 0, 22, 45
- z(t) em nanômetros vs tempo em picosegundos
- z₀ (target da restraint) em linha vermelha tracejada
- Banda ±1σ em sombreado rosa
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import argparse
import sys

class UmbrellaTimeriesAnalyzer:
    """Analisador de z(t) em janelas de umbrella."""
    
    def __init__(self, verbose=True):
        self.verbose = verbose
    
    def read_pullx_file(self, pullx_file: str) -> tuple:
        """
        Lê arquivo umbrella_prod_N_pullx.xvg
        
        Formato:
        @     xaxis  label "Time (ps)"
        @     yaxis  label "Pull coordinate (nm)"
        @TYPE xy
        0.0     4.5234
        0.05    4.5167
        ...
        
        Returns:
            time_ps: array de tempo em ps
            z_nm: array de z em nm
        """
        time_ps = []
        z_nm = []
        
        with open(pullx_file, 'r') as f:
            for line in f:
                line = line.strip()
                
                # Skip headers e comentários
                if not line or line.startswith('@') or line.startswith('#'):
                    continue
                
                parts = line.split()
                if len(parts) >= 2:
                    try:
                        t = float(parts[0])
                        z = float(parts[1])
                        time_ps.append(t)
                        z_nm.append(z)
                    except ValueError:
                        continue
        
        if not time_ps:
            raise ValueError(f"No data found in {pullx_file}")
        
        return np.array(time_ps), np.array(z_nm)
    
    def calculate_metrics(self, z_nm: np.ndarray, z0_nm: float) -> dict:
        """Calcula métricas de qualidade de restraint."""
        
        # Flutuação
        z_mean = np.mean(z_nm)
        sigma = np.std(z_nm)
        
        # Drift (diferença entre início e fim)
        z_start = z_nm[0]
        z_end = z_nm[-1]
        drift = z_end - z_start
        
        # Amplitude (range)
        amplitude = np.max(z_nm) - np.min(z_nm)
        
        # Centro (deve estar próximo de z0)
        center_offset = z_mean - z0_nm
        
        # Qualidade
        if abs(drift) < 0.1 and sigma < 0.2:
            quality = "✅ GOOD"
        elif abs(drift) < 0.3 or sigma < 0.5:
            quality = "⚠️  MODERATE"
        else:
            quality = "❌ CRITICAL"
        
        return {
            'z_mean': z_mean,
            'sigma': sigma,
            'z_start': z_start,
            'z_end': z_end,
            'drift': drift,
            'amplitude': amplitude,
            'center_offset': center_offset,
            'quality': quality
        }
    
    def plot_timeseries(self, replica_dir: str = "replica1",
                       windows: list = None,
                       z0_file: str = "wham_inputs/z0_values.dat",
                       output_file: str = "FigS4_representative_windows_timeseries.png",
                       dpi: int = 600):
        """
        Gera figura S4 com z(t) para janelas representativas.
        
        Args:
            replica_dir: diretório com umbrella_prod_N_pullx.xvg
            windows: lista de window indices (default: [0, 22, 45])
            z0_file: arquivo com z₀ values
            output_file: nome do arquivo de saída
            dpi: resolução
        """
        
        if windows is None:
            windows = [0, 22, 45]
        
        if self.verbose:
            print("=" * 60)
            print("Processing: Umbrella Windows Time Series (z(t))")
            print("=" * 60)
            print(f"Selected windows: {windows}\n")
        
        # Ler z₀ values
        z0_dict = self._read_z0_values(z0_file)
        
        # Preparar figura
        fig, axes = plt.subplots(1, len(windows), figsize=(14, 4.5))
        if len(windows) == 1:
            axes = [axes]
        
        self._set_publication_style()
        
        # Processar cada janela
        all_metrics = []
        
        for idx, (ax, win) in enumerate(zip(axes, windows)):
            if self.verbose:
                print(f"  Window {win}: ", end="", flush=True)
            
            # Arquivo de entrada
            pullx_file = Path(replica_dir) / f"umbrella_prod_{win}_pullx.xvg"
            
            if not pullx_file.exists():
                print(f"❌ File not found: {pullx_file}")
                continue
            
            # Ler dados
            try:
                time_ps, z_nm = self.read_pullx_file(str(pullx_file))
            except Exception as e:
                print(f"❌ Error reading: {e}")
                continue
            
            # z₀ para esta janela
            z0_nm = z0_dict.get(win, np.mean(z_nm))
            
            # Calcular métricas
            metrics = self.calculate_metrics(z_nm, z0_nm)
            all_metrics.append(metrics)
            
            if self.verbose:
                print(f"z₀={z0_nm:.3f} nm, σ={metrics['sigma']:.3f} nm, " +
                      f"drift={metrics['drift']:+.3f} nm {metrics['quality']}")
            
            # Plot
            self._plot_window(ax, time_ps, z_nm, z0_nm, metrics, win)
        
        plt.tight_layout()
        plt.savefig(output_file, dpi=dpi, bbox_inches='tight', facecolor='white')
        
        if self.verbose:
            print(f"\n✓ Figure saved to: {output_file}\n")
            self._print_summary(windows, all_metrics, z0_dict)
        
        plt.close()
    
    def _read_z0_values(self, z0_file: str) -> dict:
        """Lê arquivo z0_values.dat e retorna dict {window: z0}"""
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
    
    def _plot_window(self, ax, time_ps, z_nm, z0_nm, metrics, window_idx):
        """Plota z(t) para uma janela específica."""
        
        # Traço bruto
        ax.plot(time_ps, z_nm, linewidth=1.0, color='gray', alpha=0.6, label='z(t)')
        
        # Linha z₀ (target)
        ax.axhline(z0_nm, color='red', linestyle='--', linewidth=2.0, 
                  alpha=0.8, label=f'z₀ = {z0_nm:.3f} nm')
        
        # Banda ±1σ
        ax.fill_between(time_ps, z0_nm - metrics['sigma'], z0_nm + metrics['sigma'],
                       color='red', alpha=0.15, label=f'±σ = ±{metrics["sigma"]:.3f} nm')
        
        # Formatação
        ax.set_xlabel('Time (ps)', fontsize=11, fontweight='bold')
        ax.set_ylabel('z coordinate (nm)', fontsize=11, fontweight='bold')
        ax.set_title(f'Window {window_idx}\n({self._get_region_name(z0_nm)})',
                    fontsize=12, fontweight='bold')
        
        ax.grid(True, linestyle=':', alpha=0.3)
        ax.legend(loc='best', fontsize=9, framealpha=0.95)
        
        # Limites
        z_min, z_max = np.min(z_nm), np.max(z_nm)
        z_margin = (z_max - z_min) * 0.15
        ax.set_ylim([z_min - z_margin, z_max + z_margin])
        
        # Adicionar caixa com métricas
        textstr = (f"σ = {metrics['sigma']:.3f} nm\n"
                  f"drift = {metrics['drift']:+.3f} nm\n"
                  f"{metrics['quality']}")
        ax.text(0.98, 0.05, textstr, transform=ax.transAxes,
               fontsize=9, verticalalignment='bottom', horizontalalignment='right',
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    @staticmethod
    def _get_region_name(z0_nm: float) -> str:
        """Retorna nome da região baseado em z₀."""
        if z0_nm > 3.0:
            return "Bulk Water"
        elif z0_nm > 1.5:
            return "Interface"
        else:
            return "Membrane"
    
    @staticmethod
    def _set_publication_style():
        """Configura estilo publication-ready."""
        plt.rcParams.update({
            'font.family': 'DejaVu Sans',
            'font.size': 10,
            'axes.linewidth': 1.2,
            'axes.labelsize': 11,
            'xtick.labelsize': 10,
            'ytick.labelsize': 10,
            'xtick.major.width': 1.0,
            'ytick.major.width': 1.0,
            'xtick.major.size': 4,
            'ytick.major.size': 4,
            'xtick.direction': 'in',
            'ytick.direction': 'in',
            'legend.frameon': True,
            'legend.fontsize': 9,
        })
    
    def _print_summary(self, windows, all_metrics, z0_dict):
        """Imprime resumo das métricas."""
        print("=" * 60)
        print("WINDOW QUALITY ASSESSMENT")
        print("=" * 60)
        
        for win, metrics in zip(windows, all_metrics):
            z0 = z0_dict.get(win, 0)
            print(f"\nWindow {win}: z₀ = {z0:.4f} nm")
            print(f"  z_mean:         {metrics['z_mean']:.4f} nm")
            print(f"  Fluctuation σ:  {metrics['sigma']:.4f} nm")
            print(f"  Drift:          {metrics['drift']:+.4f} nm")
            print(f"  Amplitude:      {metrics['amplitude']:.4f} nm")
            print(f"  Quality:        {metrics['quality']}")
        
        print("\n" + "=" * 60)
        print("✓ Figure S4 generated successfully!")
        print("=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure S4: z(t) in Representative Umbrella Windows",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Usage examples:
    python plot_windows_timeseries_s4.py --replica replica1
    python plot_windows_timeseries_s4.py --replica replica1 --windows 0 22 45
    python plot_windows_timeseries_s4.py --replica replica1 --windows 0 10 20 30 40 45
        """
    )
    
    parser.add_argument('--replica', type=str, default='replica1',
                       help='Replica directory (default: replica1)')
    parser.add_argument('--windows', type=int, nargs='+', default=[0, 22, 45],
                       help='Window indices to plot (default: 0 22 45)')
    parser.add_argument('--z0-file', type=str, default='wham_inputs/z0_values.dat',
                       help='Path to z0_values.dat (default: wham_inputs/z0_values.dat)')
    parser.add_argument('-o', '--output', type=str, 
                       default='FigS4_representative_windows_timeseries.png',
                       help='Output filename')
    parser.add_argument('--dpi', type=int, default=600,
                       help='Resolution in DPI (default: 600)')
    parser.add_argument('-q', '--quiet', action='store_true',
                       help='Quiet mode (no output)')
    
    args = parser.parse_args()
    
    analyzer = UmbrellaTimeriesAnalyzer(verbose=not args.quiet)
    
    try:
        analyzer.plot_timeseries(
            replica_dir=args.replica,
            windows=args.windows,
            z0_file=args.z0_file,
            output_file=args.output,
            dpi=args.dpi
        )
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
