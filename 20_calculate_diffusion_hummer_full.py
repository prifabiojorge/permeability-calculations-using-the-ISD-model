#!/usr/bin/env python3
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
"""
20_calculate_diffusion_hummer_full.py
=====================================================
Calculate D_perp(z) using the Hummer (2005) method from
umbrella sampling z-coordinate timeseries.

Uses the CONCATENATED (part1+part2) pullx data.

Method:
    D(z_i) = var(z_i) / tau_corr(z_i)

where var(z_i) is the variance of z within bin i, and
tau_corr is the autocorrelation time.

This is a position-dependent diffusion coefficient extracted
from the equilibrium fluctuations within each umbrella window.

Output:
    diffusion_profile_full.dat
    Format: z(nm)  D_mean(10-5cm2/s)  D_std

Run on COARACI from the project root:
    python 20_calculate_diffusion_hummer_full.py

Author: jferreir / Antigravity OS
Date: 2026-02-15
"""

import numpy as np
import os
import sys
import glob

# ============================================================================
# PARAMETERS
# ============================================================================
k_B = 1.380649e-23       # J/K
T = 310.15               # K
k_BT_kJ = 0.008314 * T   # kJ/mol
dt = 2.0                 # ps (output interval from pullx files)
SKIP_EQUIL_PS = 2000     # Skip first 2 ns equilibration
Z_BIN_WIDTH = 0.045      # nm, bin width for profile
TAU_MAX_PS = 50          # ps, max lag for autocorrelation

# Conversion: nm^2/ps -> 10^-5 cm^2/s
# 1 nm = 10^-9 m -> 1 nm^2 = 10^-18 m^2
# 1 ps = 10^-12 s
# 1 nm^2/ps = 10^-18/10^-12 = 10^-6 m^2/s = 10^-2 cm^2/s
# In units of 10^-5: 10^-2 / 10^-5 = 10^3
NM2PS_TO_1E5CM2S = 1e3    # [FIXED: was 1e7 — bug: used nm=10^-7m instead of 10^-9m]


# ============================================================================
# DATA LOADING
# ============================================================================
def parse_pullx_xvg(filename):
    """
    Parse a pullx XVG file.
    Returns: time (ps), z-coordinate (nm)
    """
    time = []
    z_vals = []
    
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#') or line.startswith('@'):
                continue
            parts = line.split()
            if len(parts) >= 2:
                try:
                    t = float(parts[0])
                    z = float(parts[1])
                    time.append(t)
                    z_vals.append(z)
                except ValueError:
                    continue
    
    return np.array(time), np.array(z_vals)


def find_pullx_files(replica_dir):
    """
    Find all pullx files for a replica.
    Prefers _full (concatenated) files, falls back to original.
    """
    files = {}
    
    # Try full files first
    for f in sorted(glob.glob(os.path.join(replica_dir, 'umbrella_prod_*_pullx_full.xvg'))):
        basename = os.path.basename(f)
        # Extract window number
        try:
            win = int(basename.split('umbrella_prod_')[1].split('_pullx')[0])
            files[win] = f
        except (IndexError, ValueError):
            continue
    
    # Fall back to original if no full files
    if not files:
        for f in sorted(glob.glob(os.path.join(replica_dir, 'umbrella_prod_*_pullx.xvg'))):
            basename = os.path.basename(f)
            if 'part2' in basename or 'combined' in basename or 'full' in basename:
                continue
            try:
                win = int(basename.split('umbrella_prod_')[1].split('_pullx')[0])
                files[win] = f
            except (IndexError, ValueError):
                continue
    
    return files


# ============================================================================
# DIFFUSION CALCULATION (Hummer 2005)
# ============================================================================
def autocorrelation_function(z, max_lag):
    """
    Compute normalized autocorrelation function C(tau).
    """
    n = len(z)
    z_mean = np.mean(z)
    z_fluct = z - z_mean
    var = np.var(z_fluct)
    
    if var < 1e-20:
        return np.zeros(max_lag + 1)
    
    acf = np.zeros(max_lag + 1)
    for lag in range(max_lag + 1):
        if lag >= n:
            break
        acf[lag] = np.mean(z_fluct[:n-lag] * z_fluct[lag:n]) / var
    
    return acf


def integrate_acf_for_tau(acf, dt_ps):
    """
    Integrate ACF to get correlation time tau.
    Integrate until ACF first crosses zero or reaches max lag.
    """
    # Find first zero crossing
    n_integrate = len(acf)
    for i in range(1, len(acf)):
        if acf[i] < 0:
            n_integrate = i
            break
    
    # Trapezoidal integration
    tau = np.trapz(acf[:n_integrate], dx=dt_ps)
    
    return max(tau, dt_ps)  # Floor at one timestep


def diffusion_from_window(time, z, skip_ps):
    """
    Calculate D from a single umbrella window using Hummer method.
    
    D = var(z) / tau_corr
    
    Returns D in nm^2/ps
    """
    # Skip equilibration
    mask = time >= skip_ps
    if mask.sum() < 100:
        return np.nan, np.nan, np.nan
    
    z_eq = z[mask]
    dt_ps = np.median(np.diff(time[mask]))
    
    # Variance of z
    z_var = np.var(z_eq)  # nm^2
    z_mean = np.mean(z_eq)  # nm
    
    # Autocorrelation and tau
    max_lag = int(TAU_MAX_PS / dt_ps)
    acf = autocorrelation_function(z_eq, max_lag)
    tau = integrate_acf_for_tau(acf, dt_ps)
    
    # D = var(z) / tau
    if tau > 0:
        D = z_var / tau  # nm^2/ps
    else:
        D = np.nan
    
    return D, z_mean, z_var


# ============================================================================
# MAIN PIPELINE
# ============================================================================
if __name__ == '__main__':
    print("=" * 60)
    print("DIFFUSION PROFILE CALCULATION (Hummer 2005)")
    print("Using FULL (part1+part2) data")
    print("=" * 60)
    
    basedir = os.getcwd()
    
    # Collect D(z) from all replicas
    all_z = []
    all_D = []
    
    for repnum in [1, 2, 3]:
        rep_dir = f'replica{repnum}'
        print(f"\n--- Replica {repnum} ({rep_dir}) ---")
        
        if not os.path.isdir(rep_dir):
            print(f"  [WARN] {rep_dir} not found, skipping")
            continue
        
        pullx_files = find_pullx_files(rep_dir)
        
        if not pullx_files:
            print(f"  [WARN] No pullx files found in {rep_dir}")
            continue
        
        print(f"  Found {len(pullx_files)} windows")
        
        for win_id in sorted(pullx_files.keys()):
            fname = pullx_files[win_id]
            time, z = parse_pullx_xvg(fname)
            
            if len(time) < 100:
                print(f"  Window {win_id}: too few data points ({len(time)})")
                continue
            
            D, z_mean, z_var = diffusion_from_window(time, z, SKIP_EQUIL_PS)
            
            if not np.isnan(D) and D > 0:
                all_z.append(z_mean)
                all_D.append(D)
                
                D_cgs = D * NM2PS_TO_1E5CM2S  # convert to 10^-5 cm^2/s
                print(f"  Window {win_id:3d}: z={z_mean:.3f} nm, "
                      f"var={z_var:.4e} nm^2, "
                      f"D={D_cgs:.4f} (10^-5 cm^2/s)")
            else:
                print(f"  Window {win_id:3d}: D calculation failed")
    
    if len(all_z) < 5:
        print("\n[ERROR] Not enough data points for profile!")
        sys.exit(1)
    
    all_z = np.array(all_z)
    all_D = np.array(all_D)
    
    # ------------------------------------------------------------------
    # Bin the data to create a smooth profile
    # ------------------------------------------------------------------
    print(f"\n--- Binning into profile ---")
    z_min = np.floor(all_z.min() / Z_BIN_WIDTH) * Z_BIN_WIDTH
    z_max = np.ceil(all_z.max() / Z_BIN_WIDTH) * Z_BIN_WIDTH
    z_bins = np.arange(z_min, z_max + Z_BIN_WIDTH, Z_BIN_WIDTH)
    
    z_centers = []
    D_means = []
    D_stds = []
    
    for i in range(len(z_bins) - 1):
        mask = (all_z >= z_bins[i]) & (all_z < z_bins[i+1])
        if mask.sum() >= 1:
            D_bin = all_D[mask]
            z_c = (z_bins[i] + z_bins[i+1]) / 2
            D_mean_cgs = np.mean(D_bin) * NM2PS_TO_1E5CM2S
            D_std_cgs = np.std(D_bin) * NM2PS_TO_1E5CM2S if len(D_bin) > 1 else 0.0
            
            z_centers.append(z_c)
            D_means.append(D_mean_cgs)
            D_stds.append(D_std_cgs)
    
    z_centers = np.array(z_centers)
    D_means = np.array(D_means)
    D_stds = np.array(D_stds)
    
    # ------------------------------------------------------------------
    # Write output
    # ------------------------------------------------------------------
    outfile = 'diffusion_profile_full.dat'
    print(f"\n--- Writing {outfile} ---")
    
    with open(outfile, 'w') as f:
        f.write("# z(nm)  D_mean(10-5cm2/s)  D_std\n")
        f.write(f"# Generated from FULL (part1+part2) data\n")
        f.write(f"# Method: Hummer (2005) - var(z)/tau_corr per window\n")
        f.write(f"# Replicas used: 1,2,3\n")
        f.write(f"# Equilibration skip: {SKIP_EQUIL_PS} ps\n")
        for z_c, D_m, D_s in zip(z_centers, D_means, D_stds):
            f.write(f"{z_c:.4f}  {D_m:.4f}  {D_s:.4f}\n")
    
    print(f"  Written {len(z_centers)} bins to {outfile}")
    print(f"  z range: {z_centers[0]:.3f} - {z_centers[-1]:.3f} nm")
    print(f"  D range: {D_means.min():.4f} - {D_means.max():.4f} (10^-5 cm^2/s)")
    print(f"  D range: {D_means.min()*1e-5:.2e} - {D_means.max()*1e-5:.2e} cm^2/s")
    
    # ------------------------------------------------------------------
    # Summary statistics
    # ------------------------------------------------------------------
    print(f"\n--- Summary ---")
    for region, zlo, zhi in [
        ('Core (z<0.5)',      0.0, 0.5),
        ('Acyl (0.5-1.5)',    0.5, 1.5),
        ('Headgroup (1.5-2.5)', 1.5, 2.5),
        ('Water (2.5-3.5)',   2.5, 3.5),
        ('Bulk (>3.5)',       3.5, 5.0),
    ]:
        mask = (z_centers >= zlo) & (z_centers < zhi)
        if mask.sum() > 0:
            D_reg = D_means[mask]
            print(f"  {region:25s}: D_avg={np.mean(D_reg):.4f}, "
                  f"D_min={D_reg.min():.4f}, D_max={D_reg.max():.4f} "
                  f"(10^-5 cm^2/s)")
    
    print(f"\n{'='*60}")
    print("DIFFUSION PROFILE COMPLETE")
    print(f"{'='*60}")
    print(f"\nTo download results:")
    print(f"  scp coaraci:~/.../cnfd/{outfile} .")
    print(f"  scp coaraci:~/.../cnfd/analise_wham_full/pmf_replica*_full.xvg .")
