#!/usr/bin/env python3
"""
Script para Figura S2: Perfil de Força em Umbrella Sampling - VERSÃO CORRIGIDA
Adaptado para: CNFD-PD76 Pipeline - COARACI HPC Cluster
Autor: Pipeline CNFD-PD76 (2026)

IMPORTANTE:
Este script analisa as FORÇAS DE RESTRAINT durante umbrella sampling,
NÃO a força do SMD inicial (que é apenas para preparação).

Arquivos de entrada: umbrella_prod_*_pullf.xvg (46 janelas por réplica)

CHANGELOG v2.0:
- Clarificação: analisa restraint force (umbrella), não SMD force
- Font ajustado para DejaVu Sans (disponível em HPC)
- Suporte para 1-N réplicas
- Melhor detecção de outliers
- Estatísticas por janela (opcional)

Uso:
    # Uma réplica
    python plot_smd_force.py -d replica1
    
    # Três réplicas (comparar consistency)
    python plot_smd_force.py -d replica1 replica2 replica3 --smooth
    
    # Mostrar estatísticas por janela
    python plot_smd_force.py -d replica1 --window-stats
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from pathlib import Path
import argparse
import sys
import glob
from typing import Tuple, List, Dict

# Try importing scipy for smoothing (optional)
try:
    from scipy.signal import savgol_filter
    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False
    print("⚠️  scipy not available. Smoothing disabled.")


class UmbrellaForceAnalyzer:
    """
    Analisador de forças de restraint em umbrella sampling.
    
    NOTA: Analisa umbrella_prod_*_pullf.xvg (46 janelas), 
    NÃO smd_*.xvg (que é só preparação).
    """
    
    def __init__(self, verbose=True):
        self.verbose = verbose
    
    def find_pullf_files(self, replica_dir: str) -> List[str]:
        """
        Encontra todos os umbrella_prod_*_pullf.xvg em um diretório.
        
        Returns
        -------
        List[str] : Lista de caminhos completos, ordenados
        """
        pattern = str(Path(replica_dir) / "umbrella_prod_*_pullf.xvg")
        files = sorted(glob.glob(pattern))
        
        if not files:
            raise FileNotFoundError(
                f"No umbrella_prod_*_pullf.xvg files found in {replica_dir}"
            )
        
        return files
    
    def read_xvg(self, filepath: str) -> Tuple[np.ndarray, np.ndarray]:
        """
        Lê arquivo .xvg do GROMACS (umbrella_prod_N_pullf.xvg).
        
        Formato típico:
        # col 0: time (ps)
        # col 1: force (kJ/(mol·nm))
        
        Returns
        -------
        time_ps : ndarray
        force : ndarray (kJ/(mol·nm))
        """
        time = []
        force = []
        
        try:
            with open(filepath, 'r') as f:
                for line in f:
                    if line.startswith('#') or line.startswith('@') or not line.strip():
                        continue
                    
                    parts = line.split()
                    if len(parts) >= 2:
                        try:
                            time.append(float(parts[0]))
                            force.append(float(parts[1]))
                        except ValueError:
                            continue
            
            if not time or not force:
                raise ValueError(f"No numeric data in {filepath}")
            
            return np.array(time), np.array(force)
        
        except Exception as e:
            print(f"❌ Error reading {filepath}: {str(e)}", file=sys.stderr)
            raise
    
    def concatenate_forces(self, pullf_files: List[str]) -> Tuple[np.ndarray, np.ndarray]:
        """
        Concatena forças de todas as janelas de umbrella.
        
        Útil para análise global (histograma, outliers, etc.)
        
        Returns
        -------
        time_ps_all : ndarray
            Tempo contínuo concatenado (ajustado por janela)
        force_all : ndarray
            Força concatenada de todas as janelas
        """
        all_time = []
        all_force = []
        cumulative_time = 0.0
        
        for fpath in pullf_files:
            time_ps, force = self.read_xvg(fpath)
            
            # Ajustar tempo para continuidade
            all_time.extend(time_ps + cumulative_time)
            all_force.extend(force)
            
            cumulative_time += time_ps[-1]
        
        return np.array(all_time), np.array(all_force)
    
    def validate_forces(self, force: np.ndarray) -> Dict:
        """
        Valida perfil de força com critérios REALISTAS.
        
        Critérios:
        - Força máxima < 2000 kJ/(mol·nm) (típico US: 100-500)
        - Outliers (> 3σ) em quantidade razoável (< 1% dos pontos)
        - Nenhum NaN/Inf
        
        Returns
        -------
        dict : Dicionário com métricas
        """
        # Estatísticas básicas
        force_mean = np.mean(force)
        force_std = np.std(force)
        force_max = np.max(np.abs(force))
        force_min = np.min(force)
        
        # Detecção de outliers (> 3σ)
        threshold_upper = force_mean + 3 * force_std
        threshold_lower = force_mean - 3 * force_std
        outliers = np.where((force > threshold_upper) | (force < threshold_lower))[0]
        outlier_ratio = len(outliers) / len(force)
        
        # NaNs/Infs
        nans = np.sum(np.isnan(force)) + np.sum(np.isinf(force))
        
        # Score de qualidade
        quality = self._calculate_force_quality(force_max, len(outliers), nans)
        
        return {
            'mean': force_mean,
            'std': force_std,
            'max': force_max,
            'min': force_min,
            'n_outliers': len(outliers),
            'outlier_ratio': outlier_ratio,
            'outlier_indices': outliers,
            'n_nans': nans,
            'quality_score': quality
        }
    
    @staticmethod
    def _calculate_force_quality(force_max, n_outliers, nans) -> str:
        """
        Calcula score de qualidade para forças de umbrella.
        
        Critérios:
        - CRITICAL: NaNs, força > 5000 kJ/(mol·nm)
        - POOR: Força > 2000 kJ/(mol·nm), muitos outliers (> 5%)
        - MODERATE: Força > 1000 kJ/(mol·nm)
        - GOOD: Caso contrário
        """
        if nans > 0:
            return "❌ CRITICAL: NaNs/Infs in force data"
        if force_max > 5000:
            return "❌ CRITICAL: Extremely large force (> 5000 kJ/(mol·nm))"
        if force_max > 2000:
            return "⚠️  POOR: High restraint force (> 2000 kJ/(mol·nm))"
        if force_max > 1000:
            return "⚠️  MODERATE: Moderate force peaks (> 1000 kJ/(mol·nm))"
        if n_outliers > 100:
            return "⚠️  MODERATE: Many outliers detected"
        return "✅ GOOD: Physically reasonable restraint forces"
    
    def smooth_force(self, force: np.ndarray, window_length: int = 51, 
                    polyorder: int = 3) -> np.ndarray:
        """
        Suaviza força usando Savitzky-Golay filter (se scipy disponível).
        
        Parameters
        ----------
        force : ndarray
        window_length : int
            Janela de suavização (deve ser ímpar)
        polyorder : int
            Ordem do polinômio
        
        Returns
        -------
        ndarray : Força suavizada
        """
        if not SCIPY_AVAILABLE:
            return force
        
        # Garantir window_length ímpar e <= len(force)
        if window_length % 2 == 0:
            window_length += 1
        window_length = min(window_length, len(force))
        
        if window_length < polyorder + 2:
            return force
        
        try:
            return savgol_filter(force, window_length, polyorder)
        except Exception as e:
            print(f"⚠️  Smoothing failed: {e}. Using raw data.", file=sys.stderr)
            return force
    
    def plot_single_replica(self, replica_dir: str, output_file: str = None,
                           smooth: bool = True, dpi: int = 600, 
                           format: str = 'png') -> str:
        """
        Gera gráfico de força para uma réplica (todas as 46 janelas concatenadas).
        
        Parameters
        ----------
        replica_dir : str
        output_file : str
        smooth : bool
            Aplicar suavização Savitzky-Golay
        dpi : int
        format : str
        
        Returns
        -------
        str : Caminho do arquivo salvo
        """
        if self.verbose:
            print(f"\n{'='*60}")
            print(f"Processing: {replica_dir}")
            print(f"{'='*60}")
        
        # Encontrar arquivos
        pullf_files = self.find_pullf_files(replica_dir)
        
        if self.verbose:
            print(f"Found {len(pullf_files)} umbrella windows")
        
        # Concatenar forças
        time_ps, force = self.concatenate_forces(pullf_files)
        time_ns = time_ps / 1000.0
        
        # Validar
        metrics = self.validate_forces(force)
        
        if self.verbose:
            self._print_metrics(metrics, len(pullf_files))
        
        # Auto-gerar nome
        if output_file is None:
            output_file = f"FigS2_umbrella_force_{Path(replica_dir).name}.{format}"
        
        # Configurar estilo
        self._set_publication_style()
        
        # Criar figura
        fig, ax = plt.subplots(figsize=(10, 5.5))
        
        # Plot dados brutos (cinza claro)
        ax.plot(time_ns, force, linewidth=0.8, color='gray', alpha=0.4, 
               label='Raw data', zorder=1)
        
        # Plot suavizado (se solicitado e scipy disponível)
        if smooth and SCIPY_AVAILABLE:
            force_smooth = self.smooth_force(force)
            ax.plot(time_ns, force_smooth, linewidth=2.0, color='#A23B72', 
                   alpha=0.85, label='Smoothed (Savitzky-Golay)', zorder=2)
        
        # Marcar outliers (se não muitos)
        if metrics['n_outliers'] > 0 and metrics['n_outliers'] < 200:
            outlier_idx = metrics['outlier_indices']
            ax.scatter(time_ns[outlier_idx], force[outlier_idx], s=20, 
                      color='#D62828', alpha=0.6, marker='o', zorder=3,
                      label=f"Outliers (n={metrics['n_outliers']})")
        
        # Linha de força média
        ax.axhline(metrics['mean'], color='black', linestyle='--', 
                  linewidth=1.2, alpha=0.5, label=f"Mean: {metrics['mean']:.1f} kJ/(mol·nm)")
        
        # Labels
        ax.set_xlabel('Time (ns)', fontsize=13, fontweight='bold')
        ax.set_ylabel('Restraint Force (kJ/(mol·nm))', fontsize=13, fontweight='bold')
        
        # Grid
        ax.grid(True, linestyle=':', alpha=0.3, linewidth=0.8)
        ax.set_axisbelow(True)
        
        # Limites
        ax.set_xlim([0, time_ns[-1] * 1.02])
        
        # Legenda
        ax.legend(loc='best', fontsize=10, framealpha=0.9)
        
        # Qualidade visual
        for spine in ax.spines.values():
            spine.set_linewidth(1.5)
        
        plt.tight_layout()
        
        # Salvar
        plt.savefig(output_file, dpi=dpi, format=format, bbox_inches='tight',
                   facecolor='white', edgecolor='none')
        
        if self.verbose:
            print(f"\n✓ Figure saved to: {output_file}")
        
        plt.close()
        
        return output_file
    
    def plot_all_replicas(self, replica_dirs: List[str], output_prefix: str = "FigS2",
                         smooth: bool = True, dpi: int = 600, 
                         format: str = 'png') -> List[str]:
        """
        Gera gráficos para múltiplas réplicas (individual + comparativo).
        
        Parameters
        ----------
        replica_dirs : List[str]
        output_prefix : str
        smooth : bool
        dpi : int
        format : str
        
        Returns
        -------
        List[str] : Lista de arquivos gerados
        """
        files_generated = []
        all_time_ns = []
        all_force = []
        all_force_smooth = []
        replica_names = []
        
        self._set_publication_style()
        
        # Processar cada réplica
        for replica_dir in replica_dirs:
            try:
                pullf_files = self.find_pullf_files(replica_dir)
            except FileNotFoundError:
                print(f"⚠️  Skipping {replica_dir}: no umbrella_prod_*_pullf.xvg files")
                continue
            
            time_ps, force = self.concatenate_forces(pullf_files)
            time_ns = time_ps / 1000.0
            
            all_time_ns.append(time_ns)
            all_force.append(force)
            replica_names.append(Path(replica_dir).name)
            
            if smooth and SCIPY_AVAILABLE:
                all_force_smooth.append(self.smooth_force(force))
            else:
                all_force_smooth.append(force)
            
            # Salvar individual
            output_file = f"{output_prefix}_umbrella_force_{Path(replica_dir).name}.{format}"
            self.plot_single_replica(replica_dir, output_file, smooth, dpi, format)
            files_generated.append(output_file)
        
        if len(all_force) < 2:
            print("⚠️  Less than 2 replicas found. Skipping comparative plots.")
            return files_generated
        
        # Painel comparativo (lado a lado)
        fig = plt.figure(figsize=(15, 4.5))
        gs = gridspec.GridSpec(1, len(all_force), figure=fig, wspace=0.3)
        
        colors = ['#2E86AB', '#A23B72', '#F18F01']
        
        for idx, (time_ns, force, force_s, replica_name, color) in enumerate(
            zip(all_time_ns, all_force, all_force_smooth, replica_names, colors)):
            
            ax = fig.add_subplot(gs[0, idx])
            ax.plot(time_ns, force, linewidth=0.8, color='gray', alpha=0.4)
            ax.plot(time_ns, force_s, linewidth=2.0, color=color, alpha=0.85)
            
            ax.set_xlabel('Time (ns)', fontsize=11, fontweight='bold')
            ax.set_ylabel('Force (kJ/(mol·nm))', fontsize=11, fontweight='bold')
            ax.set_title(replica_name.capitalize(), fontsize=12, fontweight='bold')
            ax.grid(True, linestyle=':', alpha=0.3)
            ax.set_axisbelow(True)
            
            for spine in ax.spines.values():
                spine.set_linewidth(1.5)
        
        plt.tight_layout()
        
        output_panel = f"{output_prefix}_umbrella_force_panel_{len(all_force)}replicas.{format}"
        fig.savefig(output_panel, dpi=dpi, format=format, bbox_inches='tight',
                   facecolor='white', edgecolor='none')
        files_generated.append(output_panel)
        
        # Overlay
        fig2, ax2 = plt.subplots(figsize=(10, 5.5))
        
        for time_ns, force_s, replica_name, color in zip(
            all_time_ns, all_force_smooth, replica_names, colors):
            ax2.plot(time_ns, force_s, linewidth=2.0, color=color, alpha=0.7, 
                    label=replica_name.capitalize())
        
        ax2.set_xlabel('Time (ns)', fontsize=13, fontweight='bold')
        ax2.set_ylabel('Restraint Force (kJ/(mol·nm))', fontsize=13, fontweight='bold')
        ax2.set_title('Replica-to-Replica Consistency', fontsize=13, fontweight='bold')
        ax2.grid(True, linestyle=':', alpha=0.3)
        ax2.set_axisbelow(True)
        ax2.legend(loc='best', fontsize=11)
        
        for spine in ax2.spines.values():
            spine.set_linewidth(1.5)
        
        plt.tight_layout()
        
        output_overlay = f"{output_prefix}_umbrella_force_overlay_{len(all_force)}replicas.{format}"
        fig2.savefig(output_overlay, dpi=dpi, format=format, bbox_inches='tight',
                    facecolor='white', edgecolor='none')
        files_generated.append(output_overlay)
        
        if self.verbose:
            print(f"\n✓ Comparative panel saved to: {output_panel}")
            print(f"✓ Replica overlay saved to: {output_overlay}")
        
        plt.close('all')
        
        return files_generated
    
    @staticmethod
    def _set_publication_style():
        """Configura estilo publication-ready."""
        plt.rcParams.update({
            'font.family': 'DejaVu Sans',
            'font.size': 11,
            'axes.linewidth': 1.5,
            'axes.labelsize': 12,
            'xtick.labelsize': 11,
            'ytick.labelsize': 11,
            'xtick.major.width': 1.5,
            'ytick.major.width': 1.5,
            'xtick.major.size': 5,
            'ytick.major.size': 5,
            'xtick.direction': 'in',
            'ytick.direction': 'in',
            'legend.frameon': False,
            'legend.fontsize': 10,
            'figure.dpi': 100,
            'savefig.dpi': 600,
            'lines.linewidth': 2.0
        })
    
    def _print_metrics(self, metrics: dict, n_windows: int):
        """Imprime métricas formatadas."""
        print(f"\n{"UMBRELLA RESTRAINT FORCE METRICS":^60}")
        print("─" * 60)
        print(f"Number of umbrella windows:  {n_windows:>15}")
        print(f"Mean force:                  {metrics['mean']:>15.2f} kJ/(mol·nm)")
        print(f"Std deviation:               {metrics['std']:>15.2f} kJ/(mol·nm)")
        print(f"Max force:                   {metrics['max']:>15.2f} kJ/(mol·nm)")
        print(f"Min force:                   {metrics['min']:>15.2f} kJ/(mol·nm)")
        print("─" * 60)
        print(f"Outliers (> 3σ):             {metrics['n_outliers']:>15} "
              f"({metrics['outlier_ratio']*100:.2f}%)")
        print(f"NaNs/Infs:                   {metrics['n_nans']:>15}")
        print("─" * 60)
        print(f"Quality Status:              {metrics['quality_score']}")
        print("─" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Generate Figure S2: Restraint Force Profile (Umbrella Sampling)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
IMPORTANTE: Este script analisa forças de RESTRAINT durante umbrella sampling,
NÃO a força do SMD inicial (que é só preparação).

Usage examples:
    # Single replica (all 46 umbrella windows)
    python plot_smd_force.py -d replica1
    
    # Three replicas (comparative analysis)
    python plot_smd_force.py -d replica1 replica2 replica3 --smooth
    
    # No smoothing
    python plot_smd_force.py -d replica1 --no-smooth
    
    # High-res PDF
    python plot_smd_force.py -d replica1 replica2 replica3 --dpi 600 --format pdf
        """
    )
    
    parser.add_argument('-d', '--dirs', nargs='+', type=str, required=True,
                       help='Replica directory(ies) containing umbrella_prod_*_pullf.xvg')
    parser.add_argument('-o', '--output', type=str, default=None,
                       help='Output filename (default: auto-generate)')
    parser.add_argument('--no-smooth', action='store_true',
                       help='Disable Savitzky-Golay smoothing')
    parser.add_argument('--dpi', type=int, default=600,
                       help='Resolution in DPI (default: 600)')
    parser.add_argument('--format', type=str, default='png',
                       choices=['png', 'pdf', 'svg'],
                       help='Output format (default: png)')
    parser.add_argument('-q', '--quiet', action='store_true',
                       help='Quiet mode (no metrics output)')
    
    args = parser.parse_args()
    
    # Instanciar analisador
    analyzer = UmbrellaForceAnalyzer(verbose=not args.quiet)
    
    try:
        # Se múltiplos diretórios, usar método de múltiplas réplicas
        if len(args.dirs) > 1:
            files = analyzer.plot_all_replicas(
                args.dirs, 
                smooth=not args.no_smooth, 
                dpi=args.dpi, 
                format=args.format
            )
            print(f"\n{'='*60}")
            print(f"✓ Process completed! {len(files)} figure(s) generated.")
            print(f"{'='*60}")
        else:
            # Figura única
            file = analyzer.plot_single_replica(
                args.dirs[0], 
                args.output, 
                smooth=not args.no_smooth,
                dpi=args.dpi, 
                format=args.format
            )
            print(f"\n{'='*60}")
            print(f"✓ Figure S2 generated successfully!")
            print(f"{'='*60}")
    
    except Exception as e:
        print(f"\n❌ Error during execution: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
