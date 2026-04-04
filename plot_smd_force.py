#!/usr/bin/env python3
"""
Script to generate Figure S2: Pulling Force vs Time (SMD)
Adapted for: CNFD-PD76 Pipeline - COARACI HPC Cluster
Author: CNFD-PD76 Pipeline (2026)
Based on: SMD force analysis (literature + GROMACS best practices)

Input: umbrella_prod_*_pullf.xvg (force files for each window)
Output: FigS2_SMD_force_replicaN.png (600 DPI, publication-quality)

Strategy:
    - Extracts force from all 46 umbrella windows
    - Concatenates into a continuous time series
    - Detects abnormal peaks (> 3σ)
    - Generates plots with raw data + optional smoothing

Usage:
    python plot_smd_force.py -d replica1
    python plot_smd_force.py -d replica1 replica2 replica3 --smooth
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from pathlib import Path
import argparse
import sys
import warnings
from typing import Tuple, List, Dict

# Suppress scipy warnings if not installed
try:
    from scipy.signal import savgol_filter
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False
    warnings.warn("scipy not installed. Savitzky-Golay smoothing unavailable.", UserWarning)


class SMDForceAnalyzer:
    """SMD pulling force analyzer with validation metrics."""
    
    def __init__(self, verbose=True):
        self.verbose = verbose
    
    def read_xvg(self, filepath: str) -> Tuple[np.ndarray, np.ndarray]:
        """
        Reads GROMACS .xvg pulling force file.
        Robust to different formats.
        
        Returns
        -------
        time_ps : ndarray
            Time in picoseconds
        force : ndarray
            Force in kJ/(mol·nm)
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
                raise ValueError(f"No numeric data found in {filepath}")
            
            return np.array(time), np.array(force)
        
        except FileNotFoundError:
            print(f"❌ Error: File {filepath} not found!", file=sys.stderr)
            raise
        except Exception as e:
            print(f"❌ Error reading {filepath}: {str(e)}", file=sys.stderr)
            raise
    
    def concatenate_umbrella_forces(self, replica_dir: str) -> Tuple[np.ndarray, np.ndarray]:
        """
        Concatenates forces from all 46 umbrella windows into a time series.
        
        Simulates the original SMD trajectory by aggregating force data
        from each window in the expected sequence.
        
        Parameters
        ----------
        replica_dir : str
            Replica directory (e.g., 'replica1')
        
        Returns
        -------
        time_cumulative : ndarray
            Cumulative time in picoseconds
        force_concatenated : ndarray
            Concatenated force
        window_info : dict
            Info about each processed window
        """
        replica_path = Path(replica_dir)
        
        # Search for umbrella_prod_*_pullf.xvg (46 windows: 0-45)
        force_files = sorted(replica_path.glob('umbrella_prod_*_pullf.xvg'),
                            key=lambda x: int(x.stem.split('_')[2]))
        
        if not force_files:
            raise FileNotFoundError(
                f"No umbrella_prod_*_pullf.xvg files found in {replica_dir}"
            )
        
        if self.verbose:
            print(f"\nFound {len(force_files)} force files.")
            print(f"Window range: 0 to {len(force_files)-1}")
        
        time_cumulative = []
        force_concatenated = []
        window_info = {}
        
        cumulative_time = 0.0
        
        for i, force_file in enumerate(force_files):
            window_idx = int(force_file.stem.split('_')[2])
            
            time_ps, force = self.read_xvg(str(force_file))
            
            # Adjust time to be continuous
            time_adjusted = time_ps + cumulative_time
            
            time_cumulative.extend(time_adjusted)
            force_concatenated.extend(force)
            
            # Store info
            window_info[window_idx] = {
                'file': force_file.name,
                'time_start': cumulative_time,
                'time_end': cumulative_time + time_ps[-1],
                'duration_ps': time_ps[-1],
                'force_mean': np.mean(force),
                'force_max': np.max(force),
                'n_frames': len(force)
            }
            
            cumulative_time = time_adjusted[-1]
        
        return np.array(time_cumulative), np.array(force_concatenated), window_info
    
    def validate_force_profile(self, force: np.ndarray) -> dict:
        """
        Validates force profile and detects anomalies.
        
        Criteria:
        - Absence of NaNs/Infs
        - No peaks > 3σ (outliers)
        - Reasonable maximum force (< 2000 kJ/(mol·nm) typical)
        
        Returns
        -------
        dict : Dictionary with validation metrics
        """
        # Detect NaNs/Infs
        nans = np.sum(np.isnan(force)) + np.sum(np.isinf(force))
        
        # Statistics
        mean_force = np.mean(force)
        std_force = np.std(force)
        max_force = np.max(force)
        min_force = np.min(force)
        
        # Detect outliers (> 3σ)
        outlier_mask = np.abs(force - mean_force) > 3 * std_force
        outlier_indices = np.where(outlier_mask)[0]
        
        # Quality score
        quality_score = self._calculate_quality_score(
            nans, len(outlier_indices), max_force
        )
        
        return {
            'mean': mean_force,
            'std': std_force,
            'max': max_force,
            'min': min_force,
            'n_nans': nans,
            'n_outliers': len(outlier_indices),
            'outlier_indices': outlier_indices,
            'quality_score': quality_score
        }
    
    @staticmethod
    def _calculate_quality_score(nans, n_outliers, max_force) -> str:
        """Calculates qualitative validation score."""
        if nans > 0:
            return "❌ CRITICAL: NaNs/Infs detected"
        if max_force > 2000:
            return "⚠️  POOR: Max force too high (> 2000)"
        if n_outliers > 10:
            return "⚠️  MODERATE: Multiple outliers detected"
        if n_outliers > 0:
            return "⚠️  MINOR: Some abnormal peaks (< 3σ)"
        return "✅ GOOD: Physically reasonable force profile"
    
    def smooth_force(self, force: np.ndarray, window_length: int = 51, 
                     polyorder: int = 3) -> np.ndarray:
        """
        Applies Savitzky-Golay filter for robust smoothing.
        
        Preserves features while reducing noise.
        """
        if not HAS_SCIPY:
            if self.verbose:
                print("⚠️  scipy not available. Returning raw data.")
            return force
        
        # Ensure window_length is odd and smaller than n_frames
        if window_length % 2 == 0:
            window_length += 1
        
        window_length = min(window_length, len(force) - 1)
        if window_length % 2 == 0:
            window_length -= 1
        
        if window_length < 5:
            if self.verbose:
                print("⚠️  Series too short for smoothing. Returning raw data.")
            return force
        
        return savgol_filter(force, window_length, polyorder)
    
    def plot_single_replica(self, replica_dir: str, output_file: str = None,
                           smooth: bool = True, dpi: int = 600, 
                           format: str = 'png') -> str:
        """
        Generates publication-quality plot for a single replica.
        
        Parameters
        ----------
        replica_dir : str
            Replica directory
        output_file : str
            Output filename (auto-generated if None)
        smooth : bool
            If True, applies Savitzky-Golay smoothing
        dpi : int
            Resolution in DPI
        format : str
            Output format
        
        Returns
        -------
        str : Path to the saved file
        """
        if self.verbose:
            print(f"\n{'='*70}")
            print(f"Processing: {replica_dir}")
            print(f"{'='*70}")
        
        # Concatenate forces from all 46 windows
        time_ps, force, window_info = self.concatenate_umbrella_forces(replica_dir)
        time_ns = time_ps / 1000.0
        
        # Validate
        metrics = self.validate_force_profile(force)
        
        if self.verbose:
            self._print_metrics(metrics)
            print(f"\nTotal time: {time_ns[-1]:.2f} ns ({len(time_ps)} frames)")
        
        # Smoothing
        if smooth and HAS_SCIPY:
            force_smooth = self.smooth_force(force)
        else:
            force_smooth = None
        
        # Auto-generate name
        if output_file is None:
            output_file = f"FigS2_SMD_force_{Path(replica_dir).name}.{format}"
        
        # Publication style
        self._set_publication_style()
        
        # Create figure
        fig, ax = plt.subplots(figsize=(10, 5.5))
        
        # Plot
        if force_smooth is not None:
            ax.plot(time_ns, force, linewidth=0.6, color='gray', alpha=0.4, 
                   label='Raw data')
            ax.plot(time_ns, force_smooth, linewidth=2.2, color='#A23B72', 
                   alpha=0.9, label='Smoothed (Savitzky-Golay)')
        else:
            ax.plot(time_ns, force, linewidth=1.5, color='#A23B72', alpha=0.85)
        
        # Highlight outliers
        if metrics['n_outliers'] > 0 and metrics['n_outliers'] < 50:
            outlier_times = time_ns[metrics['outlier_indices']]
            outlier_forces = force[metrics['outlier_indices']]
            ax.scatter(outlier_times, outlier_forces, s=30, color='#D62828', 
                      alpha=0.6, zorder=5, label=f"Outliers (n={metrics['n_outliers']})")
        
        # Axes and labels (US English)
        ax.set_xlabel('Time (ns)', fontsize=13, fontweight='bold')
        ax.set_ylabel('Pulling Force (kJ mol$^{-1}$ nm$^{-1}$)', fontsize=13, fontweight='bold')
        
        # Grid
        ax.grid(True, linestyle=':', alpha=0.3, linewidth=0.8)
        ax.set_axisbelow(True)
        
        # Limits
        ax.set_xlim([0, time_ns[-1] * 1.02])
        
        # Legend
        if force_smooth is not None or metrics['n_outliers'] > 0:
            ax.legend(loc='best', fontsize=10, framealpha=0.9)
        
        # Visual quality
        for spine in ax.spines.values():
            spine.set_linewidth(1.5)
        
        plt.tight_layout()
        
        # Save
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
        Generates plots for multiple replicas.
        
        Parameters
        ----------
        replica_dirs : List[str]
            List of directories ['replica1', 'replica2', 'replica3']
        output_prefix : str
            Prefix for output names
        smooth : bool
            If True, applies smoothing
        dpi : int
            Resolution
        format : str
            Output format
        
        Returns
        -------
        List[str] : List of generated files
        """
        files_generated = []
        all_time_ns = []
        all_force = []
        replica_names = []
        
        self._set_publication_style()
        
        # Read data from all replicas
        for replica_dir in replica_dirs:
            try:
                time_ps, force, _ = self.concatenate_umbrella_forces(replica_dir)
                all_time_ns.append(time_ps / 1000.0)
                all_force.append(force)
                replica_names.append(Path(replica_dir).name)
                
                # Also generate individual plot
                output_file = f"{output_prefix}_force_{Path(replica_dir).name}.png"
                self.plot_single_replica(replica_dir, output_file, smooth, dpi, format)
                files_generated.append(output_file)
            
            except Exception as e:
                print(f"⚠️  Error processing {replica_dir}: {str(e)}")
                continue
        
        if len(all_force) < 2:
            print("⚠️  Less than 2 replicas found. Skipping comparative plots.")
            return files_generated
        
        # Comparative plot (panel with 3 replicas)
        fig = plt.figure(figsize=(15, 4.5))
        gs = gridspec.GridSpec(1, 3, figure=fig, wspace=0.35)
        
        colors = ['#2E86AB', '#A23B72', '#F18F01']
        
        for idx, (time_ns, force, replica_name, color) in enumerate(
            zip(all_time_ns, all_force, replica_names, colors)):
            
            # Handle potential index out of bounds if > 3 replicas
            if idx >= 3:
                break
            
            ax = fig.add_subplot(gs[0, idx])
            ax.plot(time_ns, force, linewidth=1.0, color=color, alpha=0.75)
            
            ax.set_xlabel('Time (ns)', fontsize=11, fontweight='bold')
            ax.set_ylabel('Force (kJ mol$^{-1}$ nm$^{-1}$)', fontsize=11, fontweight='bold')
            ax.set_title(replica_name.capitalize(), fontsize=12, fontweight='bold')
            ax.grid(True, linestyle=':', alpha=0.3)
            ax.set_axisbelow(True)
            
            for spine in ax.spines.values():
                spine.set_linewidth(1.5)
        
        # Overlay plot
        fig2, ax2 = plt.subplots(figsize=(10, 5.5))
        
        for idx, (time_ns, force, replica_name) in enumerate(zip(all_time_ns, all_force, replica_names)):
            color = colors[idx % len(colors)]
            ax2.plot(time_ns, force, linewidth=1.5, color=color, alpha=0.7, 
                    label=replica_name.capitalize())
        
        ax2.set_xlabel('Time (ns)', fontsize=13, fontweight='bold')
        ax2.set_ylabel('Pulling Force (kJ mol$^{-1}$ nm$^{-1}$)', fontsize=13, fontweight='bold')
        ax2.set_title('Replica-to-Replica Consistency (Force Profile)', 
                     fontsize=13, fontweight='bold')
        ax2.grid(True, linestyle=':', alpha=0.3)
        ax2.set_axisbelow(True)
        ax2.legend(loc='best', fontsize=11)
        
        for spine in ax2.spines.values():
            spine.set_linewidth(1.5)
        
        plt.tight_layout()
        
        # Save
        output_panel = f"{output_prefix}_force_panel_replicas.png"
        fig.savefig(output_panel, dpi=dpi, format=format, bbox_inches='tight',
                   facecolor='white', edgecolor='none')
        files_generated.append(output_panel)
        
        output_overlay = f"{output_prefix}_force_overlay_replicas.png"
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
        """Sets matplotlib style for publication quality."""
        plt.rcParams.update({
            'font.family': 'Arial',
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
    
    def _print_metrics(self, metrics: dict):
        """Prints formatted metrics in English."""
        print(f"\n{'FORCE PROFILE METRICS (SMD)':^70}")
        print("─" * 70)
        print(f"Mean Force:                  {metrics['mean']:>15.2f} kJ/(mol·nm)")
        print(f"Max Force:                   {metrics['max']:>15.2f} kJ/(mol·nm)")
        print(f"Min Force:                   {metrics['min']:>15.2f} kJ/(mol·nm)")
        print(f"Std Deviation:               {metrics['std']:>15.2f} kJ/(mol·nm)")
        print("─" * 70)
        print(f"NaNs/Infs detected:          {metrics['n_nans']:>15}")
        print(f"Outliers (> 3σ):             {metrics['n_outliers']:>15}")
        print("─" * 70)
        print(f"Quality Status:              {metrics['quality_score']}")
        print("─" * 70)


def main():
    parser = argparse.ArgumentParser(
        description="Generates Figure S2: Pulling Force vs Time (SMD)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Usage Examples:
    # Single replica
    python plot_smd_force.py -d replica1
    
    # Three replicas (generates individual + comparative plots)
    python plot_smd_force.py -d replica1 replica2 replica3 --smooth
    
    # With custom options
    python plot_smd_force.py -d replica1 -o MyFigS2.pdf --format pdf --no-smooth
        """
    )
    
    parser.add_argument('-d', '--dirs', nargs='+', type=str, required=True,
                       help='Replica directory(ies) [e.g., replica1, replica1 replica2 replica3]')
    parser.add_argument('-o', '--output', type=str, default=None,
                       help='Output filename (default: FigS2_SMD_force_replicaN.png)')
    parser.add_argument('--no-smooth', action='store_true',
                       help='Disable Savitzky-Golay smoothing')
    parser.add_argument('--dpi', type=int, default=600,
                       help='Resolution in DPI (default: 600 - publication quality)')
    parser.add_argument('--format', type=str, default='png',
                       choices=['png', 'pdf', 'svg'],
                       help='Output format (default: png)')
    parser.add_argument('-q', '--quiet', action='store_true',
                       help='Quiet mode')
    
    args = parser.parse_args()
    
    # Instantiate analyzer
    analyzer = SMDForceAnalyzer(verbose=not args.quiet)
    
    try:
        # If multiple directories
        if len(args.dirs) > 1:
            files = analyzer.plot_all_replicas(args.dirs, smooth=not args.no_smooth,
                                               dpi=args.dpi, format=args.format)
            print(f"\n{'='*70}")
            print(f"✓ Process completed! {len(files)} figure(s) generated.")
            print(f"{'='*70}")
        else:
            # Single figure
            file = analyzer.plot_single_replica(args.dirs[0], args.output,
                                                smooth=not args.no_smooth,
                                                dpi=args.dpi, format=args.format)
            print(f"\n{'='*70}")
            print(f"✓ Figure S2 generated successfully!")
            print(f"{'='*70}")
    
    except Exception as e:
        print(f"\n❌ Execution error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
