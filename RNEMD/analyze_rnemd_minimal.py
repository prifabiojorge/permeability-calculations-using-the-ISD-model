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
    print("RNEMD ANALYSIS - D_perp(z) CALCULATION")
    print("="*70)
    
    # Load data
    print("\nLoading data...")
    pullf = parse_xvg(pullf_file)
    pullx = parse_xvg(pullx_file)
    
    time_f, force = pullf[:, 0], pullf[:, 1]
    time_x, z_pos = pullx[:, 0], pullx[:, 1]
    
    print("  pullf: %d frames" % len(time_f))
    print("  pullx: %d frames" % len(time_x))
    print("  Time range: %.1f - %.1f ps" % (time_f[0], time_f[-1]))
    print("  z range: %.3f - %.3f nm" % (z_pos.min(), z_pos.max()))
    
    # Remove initial transient (10%)
    n_skip = int(0.1 * len(time_f))
    force = force[n_skip:]
    z_pos = z_pos[n_skip:]
    
    print("\nAfter transient removal:")
    print("  Effective frames: %d" % len(force))
    print("  z range: %.3f - %.3f nm" % (z_pos.min(), z_pos.max()))
    
    # Create bins
    z_min, z_max = z_pos.min(), z_pos.max()
    bins = np.arange(z_min, z_max + bin_width, bin_width)
    z_centers = (bins[:-1] + bins[1:]) / 2
    
    print("\nBinning:")
    print("  Number of bins: %d" % len(z_centers))
    print("  Bin width: %.3f nm" % bin_width)
    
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
    print("  Valid bins: %d / %d" % (valid.sum(), len(z_centers)))
    print("  Samples/bin: min=%d, max=%d, avg=%.0f" % (counts[valid].min(), counts[valid].max(), counts[valid].mean()))
    
    # Calculate D_perp(z)
    print("\nCalculating D_perp(z)...")
    print("  Formula: D = k_B * T * v / F_friction")
    print("  k_B = %.6f kJ/(mol*K)" % k_B)
    print("  T = %.2f K" % T)
    print("  v = %.5f nm/ps" % v)
    
    D_gromacs = (k_B * T * v) / force_avg  # nm²/ps
    D_cm2s = D_gromacs * 1e-3  # convert to cm²/s (1 nm²/ps = 10^-3 cm²/s)
    D_err = D_cm2s * (force_std / force_avg)
    
    D_cm2s = np.where(np.isfinite(D_cm2s), D_cm2s, np.nan)
    D_err = np.where(np.isfinite(D_err), D_err, np.nan)
    
    # Save results
    output_file = 'diffusion_profile_rnemd.dat'
    print("\nSaving: %s" % output_file)
    header = "RNEMD Diffusion Profile D_perp(z)\n"
    header += "v=%.5f nm/ps, T=%.2f K\n" % (v, T)
    header += "z(nm)  Force(kJ/mol/nm)  Force_err  D_perp(cm2/s)  D_perp_err  counts"
    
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
        print("\nForce (friction):")
        print("  F_min = %.2f kJ/(mol*nm)" % np.nanmin(force_avg))
        print("  F_max = %.2f kJ/(mol*nm)" % np.nanmax(force_avg))
        print("  F_avg = %.2f kJ/(mol*nm)" % np.nanmean(force_avg))
        
        print("\nDiffusion coefficient:")
        print("  D_min = %.3e cm2/s" % np.nanmin(D_cm2s))
        print("  D_max = %.3e cm2/s" % np.nanmax(D_cm2s))
        print("  D_avg = %.3e cm2/s" % np.nanmean(D_cm2s))
        print("  Heterogeneity: %.1f fold" % (np.nanmax(D_cm2s)/np.nanmin(D_cm2s)))
        
        # Regional analysis
        z_interface = (z_centers >= 2.3) & (z_centers < 3.5)
        z_core = z_centers >= 3.5
        
        if z_interface.sum() > 0:
            D_interface = D_cm2s[z_interface & valid]
            if len(D_interface) > 0:
                print("\nInterface region (2.3-3.5 nm):")
                print("  D_avg = %.3e cm2/s" % np.mean(D_interface))
                print("  F_avg = %.2f kJ/(mol*nm)" % np.mean(force_avg[z_interface & valid]))
        
        if z_core.sum() > 0:
            D_core = D_cm2s[z_core & valid]
            if len(D_core) > 0:
                print("\nCore region (>3.5 nm):")
                print("  D_avg = %.3e cm2/s" % np.mean(D_core))
                print("  F_avg = %.2f kJ/(mol*nm)" % np.mean(force_avg[z_core & valid]))
    
    print("\n" + "="*70)
    print("ANALYSIS COMPLETE")
    print("="*70)
    
    return z_centers, force_avg, D_cm2s

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python analyze_rnemd_minimal.py pullf.xvg pullx.xvg")
        sys.exit(1)
    
    analyze_rnemd_minimal(sys.argv[1], sys.argv[2])
