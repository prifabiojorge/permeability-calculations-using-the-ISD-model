#!/usr/bin/env python3
"""
RNEMD ANALYSIS - Manual Version (No Matplotlib)
================================================
Analyzes RNEMD data and outputs numerical results only.
For use when matplotlib is not available.
"""

import numpy as np
import sys

# Constants
k_B = 0.008314  # kJ/(mol·K)
T = 310.15  # K
v = 0.00001  # nm/ps (pulling velocity)
bin_width = 0.05  # nm

def parse_xvg(filename):
    """Parse GROMACS XVG file."""
    data = []
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#') or line.startswith('@'):
                continue
            try:
                values = [float(x) for x in line.split()]
                data.append(values)
            except:
                continue
    return np.array(data)

def analyze_rnemd_minimal(pullf_file, pullx_file):
    """Analyze RNEMD data without plots."""
    print("="*70)
    print("RNEMD ANALYSIS - D_⊥(z) CALCULATION")
    print("="*70)
    
    # Load data
    print("\nLoading data...")
    pullf = parse_xvg(pullf_file)
    pullx = parse_xvg(pullx_file)
    
    time_f, force = pullf[:, 0], pullf[:, 1]
    time_x, z_pos = pullx[:, 0], pullx[:, 1]
    
    print(f"  pullf: {len(time_f)} frames")
    print(f"  pullx: {len(time_x)} frames")
    print(f"  Time range: {time_f[0]:.1f} - {time_f[-1]:.1f} ps")
    print(f"  z range: {z_pos.min():.3f} - {z_pos.max():.3f} nm")
    
    # Remove initial transient (10%)
    n_skip = int(0.1 * len(time_f))
    force = force[n_skip:]
    z_pos = z_pos[n_skip:]
    
    print(f"\nAfter transient removal:")
    print(f"  Effective frames: {len(force)}")
    print(f"  z range: {z_pos.min():.3f} - {z_pos.max():.3f} nm")
    
    # Create bins
    z_min, z_max = z_pos.min(), z_pos.max()
    bins = np.arange(z_min, z_max + bin_width, bin_width)
    z_centers = (bins[:-1] + bins[1:]) / 2
    
    print(f"\nBinning:")
    print(f"  Number of bins: {len(z_centers)}")
    print(f"  Bin width: {bin_width} nm")
    
    # Bin forces
    force_avg = []
    force_std = []
    counts = []
    
    for i in range(len(bins) - 1):
        mask = (z_pos >= bins[i]) & (z_pos < bins[i+1])
        n = mask.sum()
        counts.append(n)
        
        if n >= 10:
            F = np.abs(force[mask])
            force_avg.append(np.mean(F))
            force_std.append(np.std(F) / np.sqrt(n))
        else:
            force_avg.append(np.nan)
            force_std.append(np.nan)
    
    force_avg = np.array(force_avg)
    force_std = np.array(force_std)
    counts = np.array(counts)
    
    valid = ~np.isnan(force_avg)
    print(f"  Valid bins: {valid.sum()} / {len(z_centers)}")
    print(f"  Samples/bin: min={counts[valid].min()}, max={counts[valid].max()}, avg={counts[valid].mean():.0f}")
    
    # Calculate D_⊥(z)
    print(f"\nCalculating D_⊥(z)...")
    print(f"  Formula: D = k_B * T * v / F_friction")
    print(f"  k_B = {k_B} kJ/(mol·K)")
    print(f"  T = {T} K")
    print(f"  v = {v} nm/ps")
    
    D_gromacs = (k_B * T * v) / force_avg  # nm²/ps
    D_cm2s = D_gromacs * 1e-3  # convert to cm²/s (1 nm²/ps = 10⁻³ cm²/s)
    D_err = D_cm2s * (force_std / force_avg)
    
    D_cm2s = np.where(np.isfinite(D_cm2s), D_cm2s, np.nan)
    D_err = np.where(np.isfinite(D_err), D_err, np.nan)
    
    # Save results
    output_file = 'diffusion_profile_rnemd.dat'
    print(f"\nSaving: {output_file}")
    header = f"RNEMD Diffusion Profile D_⊥(z)\n"
    header += f"v={v} nm/ps, T={T} K\n"
    header += f"z(nm)  Force(kJ/mol/nm)  Force_err  D_perp(cm²/s)  D_perp_err  counts"
    
    np.savetxt(output_file,
               np.column_stack([z_centers, force_avg, force_std, D_cm2s, D_err, counts]),
               header=header,
               fmt='%.5f  %.5e  %.5e  %.5e  %.5e  %d')
    
    # Statistics
    print("\n" + "="*70)
    print("STATISTICS")
    print("="*70)
    
    valid = ~np.isnan(force_avg)
    if valid.sum() > 0:
        print(f"\nForce (friction):")
        print(f"  F_min = {np.nanmin(force_avg):.2f} kJ/(mol·nm)")
        print(f"  F_max = {np.nanmax(force_avg):.2f} kJ/(mol·nm)")
        print(f"  F_avg = {np.nanmean(force_avg):.2f} kJ/(mol·nm)")
        
        print(f"\nDiffusion coefficient:")
        print(f"  D_min = {np.nanmin(D_cm2s):.3e} cm²/s")
        print(f"  D_max = {np.nanmax(D_cm2s):.3e} cm²/s")
        print(f"  D_avg = {np.nanmean(D_cm2s):.3e} cm²/s")
        print(f"  Heterogeneity: {np.nanmax(D_cm2s)/np.nanmin(D_cm2s):.1f} fold")
        
        # Regional analysis
        z_interface = (z_centers >= 2.3) & (z_centers < 3.5)
        z_core = z_centers >= 3.5
        
        if z_interface.sum() > 0:
            D_interface = D_cm2s[z_interface & valid]
            if len(D_interface) > 0:
                print(f"\nInterface region (2.3-3.5 nm):")
                print(f"  D_avg = {np.mean(D_interface):.3e} cm²/s")
                print(f"  F_avg = {np.mean(force_avg[z_interface & valid]):.2f} kJ/(mol·nm)")
        
        if z_core.sum() > 0:
            D_core = D_cm2s[z_core & valid]
            if len(D_core) > 0:
                print(f"\nCore region (>3.5 nm):")
                print(f"  D_avg = {np.mean(D_core):.3e} cm²/s")
                print(f"  F_avg = {np.mean(force_avg[z_core & valid]):.2f} kJ/(mol·nm)")
    
    print("\n" + "="*70)
    print("✓ ANALYSIS COMPLETE")
    print("="*70)
    
    return z_centers, force_avg, D_cm2s

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python analyze_rnemd_minimal.py pullf.xvg pullx.xvg")
        sys.exit(1)
    
    analyze_rnemd_minimal(sys.argv[1], sys.argv[2])
