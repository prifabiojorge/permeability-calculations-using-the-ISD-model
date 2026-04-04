#!/usr/bin/env python3
"""
Script to generate Figure S1: SMD Trajectory (Z vs Time)
Adapted for: CNFD-PD76 Pipeline - COARACI HPC Cluster
Author: CNFD-PD76 Pipeline (2026)
Based on: GROMACS SMD best practices + validation literature

Input: smd_z.xvg (extracted from GROMACS)
Output: FigS1_SMD_trajectory_replicaN.png (600 DPI, publication-quality)

Usage:
    python plot_smd_trajectory.py -d replica1 -o FigS1_SMD_trajectory_replica1.png
    python plot_smd_trajectory.py -d replica1 replica2 replica3  # For all 3 replicas
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from pathlib import Path
import argparse
import sys
from typing import Tuple, List

class SMDTrajectoryAnalyzer:
    """SMD trajectory analyzer with physics-based validation metrics."""
    
    def __init__(self, verbose=True):
        self.verbose = verbose
    
    def read_xvg(self, filepath: str) -> Tuple[np.ndarray, np.ndarray]:
        """
        Reads GROMACS .xvg file, ignoring metadata headers.
        Robust against different comment formats.
        
        Returns
        -------
        time_ps : ndarray
            Time in picoseconds
        z_nm : ndarray
            Z coordinate in nanometers
        """
        time = []
        z_data = []
        
        try:
            with open(filepath, 'r') as f:
                for line in f:
                    # Skip GROMACS metadata
                    if line.startswith('#') or line.startswith('@') or not line.strip():
                        continue
                    
                    parts = line.split()
                    if len(parts) >= 2:
                        try:
                            time.append(float(parts[0]))
                            z_data.append(float(parts[1]))
                        except ValueError:
                            continue
            
            if not time or not z_data:
                raise ValueError(f"No numeric data found in {filepath}")
            
            return np.array(time), np.array(z_data)
        
        except FileNotFoundError:
            print(f"❌ Error: File {filepath} not found!", file=sys.stderr)
            raise
        except Exception as e:
            print(f"❌ Error reading {filepath}: {str(e)}", file=sys.stderr)
            raise
    
    def validate_trajectory(self, time_ps: np.ndarray, z_nm: np.ndarray) -> dict:
        """
        Validates SMD trajectory and calculates quality metrics.
        
        Validation criteria:
        - Absence of jumps > 0.5 nm (NaNs or PBC artifacts)
        - Continuous and reasonable velocity
        - No sharp direction inversions (>50% reversion)
        
        Returns
        -------
        dict : Dictionary containing validation metrics
        """
        time_ns = time_ps / 1000.0
        
        # Basic calculations
        delta_z = z_nm[-1] - z_nm[0]
        delta_t = time_ns[-1]
        mean_velocity = delta_z / delta_t if delta_t > 0 else 0
        
        # Detect sharp jumps
        dz = np.diff(z_nm)
        dt = np.diff(time_ns)
        
        # Handle division by zero for instant velocity
        with np.errstate(divide='ignore', invalid='ignore'):
            instantaneous_velocity = dz / dt
            instantaneous_velocity = np.nan_to_num(instantaneous_velocity)

        # Threshold: 5x the expected mean velocity
        velocity_threshold = 5 * abs(mean_velocity)
        jumps = np.where(np.abs(instantaneous_velocity) > velocity_threshold)[0]
        
        # Reversions (backward movement)
        reversions = np.sum(dz * mean_velocity < 0)
        reversion_ratio = reversions / len(dz) if len(dz) > 0 else 0
        
        # NaNs and Infs
        nans = np.sum(np.isnan(z_nm)) + np.sum(np.isinf(z_nm))
        
        max_vel = np.max(np.abs(instantaneous_velocity)) if len(instantaneous_velocity) > 0 else 0

        return {
            'total_time_ns': delta_t,
            'z_initial': z_nm[0],
            'z_final': z_nm[-1],
            'delta_z': delta_z,
            'mean_velocity': mean_velocity,
            'max_velocity': max_vel,
            'n_jumps': len(jumps),
            'n_reversions': reversions,
            'reversion_ratio': reversion_ratio,
            'n_nans': nans,
            'velocity_threshold': velocity_threshold,
            'quality_score': self._calculate_quality_score(
                nans, len(jumps), reversion_ratio, velocity_threshold, max_vel
            )
        }
    
    @staticmethod
    def _calculate_quality_score(nans, n_jumps, reversion_ratio, threshold, max_vel) -> str:
        """Calculates qualitative validation score."""
        if nans > 0:
            return "❌ CRITICAL: NaNs/Infs detected"
        if n_jumps > 5:
            return "⚠️  POOR: Multiple sharp jumps detected"
        if reversion_ratio > 0.5:
            return "⚠️  POOR: Excessive motion reversal"
        if max_vel > threshold:
            return "⚠️  MODERATE: Velocity spikes detected"
        return "✅ GOOD: Physically reasonable trajectory"
    
    def plot_single_replica(self, replica_dir: str, output_file: str = None, 
                           dpi: int = 600, format: str = 'png') -> str:
        """
        Generates a publication-quality plot for a single replica.
        
        Parameters
        ----------
        replica_dir : str
            Replica directory (e.g., 'replica1')
        output_file : str
            Output filename (if None, auto-generated)
        dpi : int
            Resolution (default: 600)
        format : str
            Output format ('png', 'pdf', 'svg')
        
        Returns
        -------
        str : Path to the saved file
        """
        smd_file = Path(replica_dir) / "smd_z.xvg"
        
        if not smd_file.exists():
            raise FileNotFoundError(f"File {smd_file} not found")
        
        if self.verbose:
            print(f"\n{'='*60}")
            print(f"Processing: {replica_dir}")
            print(f"{'='*60}")
            print(f"Reading file: {smd_file}")
        
        # Read data
        time_ps, z_nm = self.read_xvg(str(smd_file))
        time_ns = time_ps / 1000.0
        
        # Validate
        metrics = self.validate_trajectory(time_ps, z_nm)
        
        if self.verbose:
            self._print_metrics(metrics)
        
        # Auto-generate name if needed
        if output_file is None:
            output_file = f"FigS1_SMD_trajectory_{Path(replica_dir).name}.{format}"
        
        # Configure publication style
        self._set_publication_style()
        
        # Create figure
        fig, ax = plt.subplots(figsize=(9, 5.5))
        
        # Plot trajectory
        ax.plot(time_ns, z_nm, linewidth=2.2, color='#2E86AB', alpha=0.85)
        
        # Highlight start and end points with formal English labels
        ax.plot(time_ns[0], z_nm[0], 'o', markersize=8, color='#06A77D', 
                label=f'Initial: z={z_nm[0]:.2f} nm', zorder=5)
        ax.plot(time_ns[-1], z_nm[-1], 's', markersize=8, color='#D62828', 
                label=f'Final: z={z_nm[-1]:.2f} nm', zorder=5)
        
        # Axes and labels (US English)
        ax.set_xlabel('Time (ns)', fontsize=13, fontweight='bold')
        ax.set_ylabel('Reaction Coordinate $z$ (nm)', fontsize=13, fontweight='bold')
        
        # Grid
        ax.grid(True, linestyle=':', alpha=0.3, linewidth=0.8)
        ax.set_axisbelow(True)
        
        # Limits
        ax.set_xlim([0, time_ns[-1] * 1.02])
        z_margin = (z_nm.max() - z_nm.min()) * 0.08
        ax.set_ylim([z_nm.min() - z_margin, z_nm.max() + z_margin])
        
        # Legend (US English)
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
    
    def plot_all_replicas(self, replica_dirs: List[str], output_prefix: str = "FigS1",
                         dpi: int = 600, format: str = 'png') -> List[str]:
        """
        Generates plots for multiple replicas (panel and overlay).
        
        Parameters
        ----------
        replica_dirs : List[str]
            List of replica directories ['replica1', 'replica2', 'replica3']
        output_prefix : str
            Prefix for output files
        
        Returns
        -------
        List[str] : List of generated files
        """
        files_generated = []
        all_time_ns = []
        all_z = []
        replica_names = []
        
        self._set_publication_style()
        
        # Read data from all replicas
        for replica_dir in replica_dirs:
            smd_file = Path(replica_dir) / "smd_z.xvg"
            
            if not smd_file.exists():
                print(f"⚠️  Skipping {replica_dir}: file {smd_file} not found")
                continue
            
            time_ps, z_nm = self.read_xvg(str(smd_file))
            all_time_ns.append(time_ps / 1000.0)
            all_z.append(z_nm)
            replica_names.append(Path(replica_dir).name)
            
            # Also save individual plot
            output_file = f"{output_prefix}_trajectory_{Path(replica_dir).name}.png"
            self.plot_single_replica(replica_dir, output_file, dpi, format)
            files_generated.append(output_file)
        
        if len(all_z) < 2:
            print("⚠️  Less than 2 replicas found. Skipping comparative plots.")
            return files_generated
        
        # Comparative plot (3 replicas in single panel)
        fig = plt.figure(figsize=(12, 4))
        gs = gridspec.GridSpec(1, 3, figure=fig, wspace=0.3)
        
        colors = ['#2E86AB', '#A23B72', '#F18F01']
        
        for idx, (time_ns, z, replica_name, color) in enumerate(
            zip(all_time_ns, all_z, replica_names, colors)):
            
            # Check if index exceeds grid (handle more than 3 replicas gracefully)
            if idx >= 3:
                break

            ax = fig.add_subplot(gs[0, idx])
            ax.plot(time_ns, z, linewidth=2.0, color=color, alpha=0.85)
            ax.plot(time_ns[0], z[0], 'o', markersize=6, color='#06A77D', zorder=5)
            ax.plot(time_ns[-1], z[-1], 's', markersize=6, color='#D62828', zorder=5)
            
            ax.set_xlabel('Time (ns)', fontsize=11, fontweight='bold')
            ax.set_ylabel('$z$ (nm)', fontsize=11, fontweight='bold')
            ax.set_title(replica_name.capitalize(), fontsize=12, fontweight='bold')
            ax.grid(True, linestyle=':', alpha=0.3)
            ax.set_axisbelow(True)
            
            for spine in ax.spines.values():
                spine.set_linewidth(1.5)
        
        # Overlay plot
        fig2, ax2 = plt.subplots(figsize=(9, 5.5))
        
        for idx, (time_ns, z, replica_name) in enumerate(zip(all_time_ns, all_z, replica_names)):
            color = colors[idx % len(colors)]
            ax2.plot(time_ns, z, linewidth=2.0, color=color, alpha=0.7, label=replica_name.capitalize())
        
        ax2.set_xlabel('Time (ns)', fontsize=13, fontweight='bold')
        ax2.set_ylabel('Reaction Coordinate $z$ (nm)', fontsize=13, fontweight='bold')
        ax2.set_title('Replica-to-Replica Consistency', fontsize=13, fontweight='bold')
        ax2.grid(True, linestyle=':', alpha=0.3)
        ax2.set_axisbelow(True)
        ax2.legend(loc='best', fontsize=11)
        
        for spine in ax2.spines.values():
            spine.set_linewidth(1.5)
        
        plt.tight_layout()
        
        # Save
        output_panel = f"{output_prefix}_trajectory_panel_replicas.png"
        fig.savefig(output_panel, dpi=dpi, format=format, bbox_inches='tight',
                   facecolor='white', edgecolor='none')
        files_generated.append(output_panel)
        
        output_overlay = f"{output_prefix}_trajectory_overlay_replicas.png"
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
        print(f"\n{'SMD TRAJECTORY METRICS':^60}")
        print("─" * 60)
        print(f"Total time simulated:        {metrics['total_time_ns']:>10.2f} ns")
        print(f"Initial Z (bulk water):      {metrics['z_initial']:>10.3f} nm")
        print(f"Final Z (membrane):          {metrics['z_final']:>10.3f} nm")
        print(f"Total ΔZ:                    {metrics['delta_z']:>10.3f} nm")
        print(f"Mean velocity:               {metrics['mean_velocity']:>10.4f} nm/ns")
        print(f"Max velocity:                {metrics['max_velocity']:>10.4f} nm/ns")
        print(f"Jump threshold:              {metrics['velocity_threshold']:>10.4f} nm/ns")
        print("─" * 60)
        print(f"Sharp jumps detected:        {metrics['n_jumps']:>10} (ideal: 0-1)")
        print(f"Direction reversions:        {metrics['n_reversions']:>10} ({metrics['reversion_ratio']*100:>5.1f}%)")
        print(f"NaNs/Infs:                   {metrics['n_nans']:>10}")
        print("─" * 60)
        print(f"Quality Status:              {metrics['quality_score']}")
        print("─" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Generates Figure S1: SMD Trajectory (Z vs Time) for Supplementary Material",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Usage Examples:
    # Single replica
    python plot_smd_trajectory.py -d replica1
    
    # Three replicas (generates individual + comparative plots)
    python plot_smd_trajectory.py -d replica1 replica2 replica3
    
    # With output options
    python plot_smd_trajectory.py -d replica1 -o MyFigS1.pdf --format pdf --dpi 300
        """
    )
    
    parser.add_argument('-d', '--dirs', nargs='+', type=str, required=True,
                       help='Replica directory(ies) [e.g., replica1, replica1 replica2 replica3]')
    parser.add_argument('-o', '--output', type=str, default=None,
                       help='Output filename (default: FigS1_SMD_trajectory_replicaN.png)')
    parser.add_argument('--dpi', type=int, default=600,
                       help='Resolution in DPI (default: 600 - publication quality)')
    parser.add_argument('--format', type=str, default='png', 
                       choices=['png', 'pdf', 'svg'],
                       help='Output format (default: png)')
    parser.add_argument('-q', '--quiet', action='store_true',
                       help='Quiet mode (no metrics printing)')
    
    args = parser.parse_args()
    
    # Instantiate analyzer
    analyzer = SMDTrajectoryAnalyzer(verbose=not args.quiet)
    
    try:
        # If multiple directories, use multiple replica method
        if len(args.dirs) > 1:
            files = analyzer.plot_all_replicas(args.dirs, dpi=args.dpi, format=args.format)
            print(f"\n{'='*60}")
            print(f"✓ Process completed! {len(files)} figure(s) generated.")
            print(f"{'='*60}")
        else:
            # Single figure
            file = analyzer.plot_single_replica(args.dirs[0], args.output, 
                                               dpi=args.dpi, format=args.format)
            print(f"\n{'='*60}")
            print(f"✓ Figure S1 generated successfully!")
            print(f"{'='*60}")
    
    except Exception as e:
        print(f"\n❌ Execution error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
