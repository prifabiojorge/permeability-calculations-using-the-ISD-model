#!/usr/bin/env python3
"""
RNEMD Analysis Script for CNFD Membrane Permeability
=====================================================
Author: Antigravity OS / jferreir
Date: 2026-02-01

Purpose:
    Calculate position-dependent diffusion coefficient D_⊥(z) from RNEMD
    ultra-slow pulling simulation.

Method:
    D_⊥(z) = k_B T × v / <F_friction(z)>
    
    Where:
    - k_B = Boltzmann constant
    - T = temperature (K)
    - v = pulling velocity (nm/ps)
    - F_friction(z) = averaged friction force at position z

Usage:
    python analyze_rnemd.py pullf.xvg pullx.xvg [--output diffusion_profile.dat]

Output:
    - diffusion_profile.dat: [z(nm), D_⊥(cm²/s), D_⊥_error(cm²/s)]
    - rnemd_analysis.png: Publication-ready figure
    - rnemd_stats.txt: Statistical summary

Requirements:
    numpy, matplotlib, scipy
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
import argparse
import sys

# ============================================================================
# CONSTANTS
# ============================================================================
k_B = 0.008314  # kJ/(mol·K) - Boltzmann constant
k_B_SI = 1.380649e-23  # J/K
AVOGADRO = 6.02214076e23

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def parse_xvg(filename):
    """
    Parse GROMACS XVG file, skipping comments and metadata.
    
    Returns:
        numpy array with shape (n_points, n_columns)
    """
    data = []
    with open(filename, 'r') as f:
        for line in f:
            # Skip comments and metadata
            if line.startswith('#') or line.startswith('@'):
                continue
            # Parse data lines
            try:
                values = [float(x) for x in line.split()]
                data.append(values)
            except ValueError:
                continue  # Skip malformed lines
    
    if len(data) == 0:
        raise ValueError(f"No data found in {filename}")
    
    return np.array(data)


def calculate_diffusion_profile(pullf_file, pullx_file, 
                                  v=0.00001, T=310.15, 
                                  bin_width=0.05,
                                  output_dat='diffusion_profile_rnemd.dat',
                                  output_png='rnemd_analysis.png'):
    """
    Calculate D_⊥(z) from RNEMD pulling simulation.
    
    Parameters:
    -----------
    pullf_file : str
        Path to pullf.xvg (forces)
    pullx_file : str
        Path to pullx.xvg (positions)
    v : float
        Pulling velocity (nm/ps)
    T : float
        Temperature (K)
    bin_width : float
        Bin width for binning along z (nm)
    output_dat : str
        Output filename for numerical data
    output_png : str
        Output filename for plot
    
    Returns:
    --------
    z_centers : array
        Center of bins along z (nm)
    D_perp : array
        Diffusion coefficient D_⊥(z) in cm²/s
    D_perp_err : array
        Error estimate for D_⊥(z)
    """
    
    print("="*60)
    print("RNEMD ANALYSIS: D_⊥(z) CALCULATION")
    print("="*60)
    print(f"Input files:")
    print(f"  - Force:    {pullf_file}")
    print(f"  - Position: {pullx_file}")
    print(f"Parameters:")
    print(f"  - Pulling velocity: {v} nm/ps")
    print(f"  - Temperature: {T} K")
    print(f"  - Bin width: {bin_width} nm")
    print("="*60)
    
    # Parse XVG files
    print("\nReading data files...")
    pullf = parse_xvg(pullf_file)  # columns: time, force
    pullx = parse_xvg(pullx_file)  # columns: time, z-position
    
    print(f"  pullf.xvg: {pullf.shape[0]} frames")
    print(f"  pullx.xvg: {pullx.shape[0]} frames")
    
    # Extract data
    time_f = pullf[:, 0]   # time (ps)
    force = pullf[:, 1]    # force (kJ/(mol·nm))
    
    time_x = pullx[:, 0]   # time (ps)
    z_pos = pullx[:, 1]    # z-position (nm)
    
    # Verify time alignment (interpolate if necessary)
    if not np.allclose(time_f, time_x, atol=0.1):
        print("  WARNING: Time arrays not aligned. Interpolating...")
        # Interpolate force onto position times
        force_interp = interp1d(time_f, force, kind='linear', 
                                 bounds_error=False, fill_value='extrapolate')
        force = force_interp(time_x)
        time = time_x
    else:
        time = time_f
    
    # Remove initial transient (first 10% of data)
    n_skip = int(0.1 * len(time))
    time = time[n_skip:]
    force = force[n_skip:]
    z_pos = z_pos[n_skip:]
    
    print(f"\nAfter removing initial transient (10%):")
    print(f"  Effective data points: {len(time)}")
    print(f"  Time range: {time[0]:.1f} - {time[-1]:.1f} ps")
    print(f"  z range: {z_pos.min():.2f} - {z_pos.max():.2f} nm")
    
    # Create bins along z
    z_min, z_max = z_pos.min(), z_pos.max()
    bins = np.arange(z_min, z_max + bin_width, bin_width)
    z_centers = (bins[:-1] + bins[1:]) / 2
    
    print(f"\nBinning:")
    print(f"  Number of bins: {len(z_centers)}")
    print(f"  Bin width: {bin_width} nm")
    
    # Bin forces by z-position
    force_avg = []
    force_std = []
    counts = []
    
    for i in range(len(bins) - 1):
        mask = (z_pos >= bins[i]) & (z_pos < bins[i+1])
        n_samples = mask.sum()
        counts.append(n_samples)
        
        if n_samples >= 10:  # Require at least 10 samples
            # Take absolute value of force (friction magnitude)
            force_bin = np.abs(force[mask])
            force_avg.append(np.mean(force_bin))
            force_std.append(np.std(force_bin) / np.sqrt(n_samples))  # SEM
        else:
            force_avg.append(np.nan)
            force_std.append(np.nan)
    
    force_avg = np.array(force_avg)
    force_std = np.array(force_std)
    counts = np.array(counts)
    
    # Report binning quality
    valid_bins = ~np.isnan(force_avg)
    print(f"  Valid bins: {valid_bins.sum()} / {len(z_centers)}")
    print(f"  Min samples/bin: {counts[valid_bins].min()}")
    print(f"  Max samples/bin: {counts[valid_bins].max()}")
    print(f"  Average samples/bin: {counts[valid_bins].mean():.0f}")
    
    # Calculate D_⊥(z) via Stokes-Einstein relation
    # D = k_B T / ζ
    # ζ = F_friction / v
    # Therefore: D = k_B T × v / F_friction
    
    print(f"\nCalculating D_⊥(z)...")
    D_perp_gromacs = (k_B * T * v) / force_avg  # nm²/ps (GROMACS units)
    
    # Convert to cm²/s (standard units)
    # 1 nm²/ps = 10⁻¹⁴ m²/(10⁻¹² s) = 10⁻² m²/s = 10⁻⁷ m²/s
    conversion_factor = 1e-7  # nm²/ps → m²/s
    D_perp_SI = D_perp_gromacs * conversion_factor  # m²/s
    D_perp_cm2s = D_perp_SI * 1e4  # m²/s → cm²/s
    
    # Error propagation: δD/D = δF/F (since k_B, T, v are exact)
    D_perp_err = D_perp_cm2s * (force_std / force_avg)
    
    # Replace infinities/nans
    D_perp_cm2s = np.where(np.isfinite(D_perp_cm2s), D_perp_cm2s, np.nan)
    D_perp_err = np.where(np.isfinite(D_perp_err), D_perp_err, np.nan)
    
    # Save numerical data
    print(f"\nSaving data to {output_dat}...")
    header = f"RNEMD Diffusion Profile D_⊥(z)\n"
    header += f"Pulling velocity: {v} nm/ps\n"
    header += f"Temperature: {T} K\n"
    header += f"Columns: z(nm)  D_perp(cm²/s)  D_perp_err(cm²/s)  counts"
    np.savetxt(output_dat, 
               np.column_stack([z_centers, D_perp_cm2s, D_perp_err, counts]),
               header=header,
               fmt='%.6f  %.6e  %.6e  %d')
    
    # ========================================================================
    # PLOTTING
    # ========================================================================
    print(f"\nGenerating figure: {output_png}...")
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 12), 
                                     gridspec_kw={'hspace': 0.3})
    
    # ---- SUBPLOT 1: Friction Force Profile ----
    ax1.plot(z_centers, force_avg, 'o-', color='darkblue', 
             markersize=6, linewidth=2, label='Mean Friction Force')
    ax1.fill_between(z_centers, 
                      force_avg - force_std, 
                      force_avg + force_std, 
                      alpha=0.25, color='blue', label='±1 SEM')
    
    ax1.set_xlabel('z position (nm)', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Friction Force (kJ/(mol·nm))', fontsize=14, fontweight='bold')
    ax1.set_title(f'RNEMD Friction Profile (v = {v} nm/ps, T = {T} K)', 
                  fontsize=16, fontweight='bold')
    ax1.legend(loc='best', fontsize=12, frameon=True, shadow=True)
    ax1.grid(alpha=0.3, linestyle='--')
    ax1.tick_params(labelsize=12)
    
    # ---- SUBPLOT 2: Diffusion Coefficient D_⊥(z) ----
    ax2.errorbar(z_centers, D_perp_cm2s, yerr=D_perp_err, 
                 fmt='o-', color='darkred', markersize=6, linewidth=2,
                 capsize=4, capthick=2, elinewidth=1.5,
                 label='D_⊥(z) from RNEMD')
    
    # Reference line: bulk water diffusion
    D_water_bulk = 1.5e-5  # cm²/s (typical at 310 K)
    ax2.axhline(D_water_bulk, color='gray', linestyle='--', linewidth=2,
                label=f'Bulk water (~{D_water_bulk:.1e} cm²/s)')
    
    ax2.set_xlabel('z position (nm)', fontsize=14, fontweight='bold')
    ax2.set_ylabel('D_⊥ (cm²/s)', fontsize=14, fontweight='bold')
    ax2.set_title('Position-Dependent Diffusion Coefficient', 
                  fontsize=16, fontweight='bold')
    ax2.legend(loc='best', fontsize=12, frameon=True, shadow=True)
    ax2.grid(alpha=0.3, linestyle='--')
    ax2.tick_params(labelsize=12)
    ax2.set_yscale('log')  # Log scale for D_⊥
    
    # Add region labels (membrane structure)
    # Assuming standard bilayer: z < 1.5 = core, 1.5-3.0 = interface, > 3.0 = water
    ax2.axvspan(z_min, 1.5, alpha=0.1, color='orange', label='Membrane Core')
    ax2.axvspan(1.5, 3.0, alpha=0.1, color='gray', label='Headgroup Interface')
    ax2.axvspan(3.0, z_max, alpha=0.1, color='blue', label='Bulk Water')
    
    plt.tight_layout()
    plt.savefig(output_png, dpi=600, bbox_inches='tight')
    print(f"✓ Figure saved: {output_png}")
    
    # ========================================================================
    # STATISTICS
    # ========================================================================
    print("\n" + "="*60)
    print("RNEMD ANALYSIS SUMMARY")
    print("="*60)
    print(f"z range: {z_min:.2f} - {z_max:.2f} nm")
    
    # Filter valid data
    valid = ~np.isnan(D_perp_cm2s)
    if valid.sum() > 0:
        print(f"\nDiffusion coefficient range:")
        print(f"  D_⊥(min) = {np.nanmin(D_perp_cm2s):.3e} cm²/s")
        print(f"  D_⊥(max) = {np.nanmax(D_perp_cm2s):.3e} cm²/s")
        print(f"  D_⊥(avg) = {np.nanmean(D_perp_cm2s):.3e} cm²/s")
        print(f"  Heterogeneity factor: {np.nanmax(D_perp_cm2s)/np.nanmin(D_perp_cm2s):.1f}×")
        
        # Identify regions
        z_core = z_centers[valid] < 1.5
        z_interface = (z_centers[valid] >= 1.5) & (z_centers[valid] < 3.0)
        z_water = z_centers[valid] >= 3.0
        
        if z_water.sum() > 0:
            D_water_avg = D_perp_cm2s[valid][z_water].mean()
            print(f"\nRegional averages:")
            print(f"  D_⊥(water): {D_water_avg:.3e} cm²/s")
        
        if z_interface.sum() > 0:
            D_interface_avg = D_perp_cm2s[valid][z_interface].mean()
            print(f"  D_⊥(interface): {D_interface_avg:.3e} cm²/s")
        
        if z_core.sum() > 0:
            D_core_avg = D_perp_cm2s[valid][z_core].mean()
            print(f"  D_⊥(core): {D_core_avg:.3e} cm²/s")
    
    print("="*60)
    print("\n✓✓✓ RNEMD ANALYSIS COMPLETE ✓✓✓\n")
    
    return z_centers, D_perp_cm2s, D_perp_err


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description='Analyze RNEMD simulation to calculate D_⊥(z)',
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    
    parser.add_argument('pullf', type=str, 
                        help='Path to pullf.xvg (force file)')
    parser.add_argument('pullx', type=str, 
                        help='Path to pullx.xvg (position file)')
    parser.add_argument('--velocity', '-v', type=float, default=0.00001, 
                        help='Pulling velocity (nm/ps)')
    parser.add_argument('--temperature', '-T', type=float, default=310.15, 
                        help='Temperature (K)')
    parser.add_argument('--bin-width', '-b', type=float, default=0.05, 
                        help='Bin width for z-binning (nm)')
    parser.add_argument('--output-dat', '-od', type=str, 
                        default='diffusion_profile_rnemd.dat', 
                        help='Output data filename')
    parser.add_argument('--output-png', '-op', type=str, 
                        default='rnemd_analysis.png', 
                        help='Output figure filename')
    
    args = parser.parse_args()
    
    # Run analysis
    try:
        z, D, D_err = calculate_diffusion_profile(
            args.pullf, args.pullx,
            v=args.velocity,
            T=args.temperature,
            bin_width=args.bin_width,
            output_dat=args.output_dat,
            output_png=args.output_png
        )
    except Exception as e:
        print(f"\nERROR: {e}", file=sys.stderr)
        sys.exit(1)
