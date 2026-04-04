#!/usr/bin/env python3
"""
25_calculate_diffusion_msd.py
=============================
Calculate D_perp(z) via MSD (Mean Squared Displacement) per umbrella window.

Method:
    For each umbrella sampling window centered at z_i:
      1. Extract z(t) timeseries (post-equilibration)
      2. Compute MSD(tau) = <(z(t+tau) - z(t))^2>  (1D, along z)
      3. Fit MSD = 2 * D * tau in the linear regime
      4. Record D_perp(z_i)

    This is the direct Einstein relation for 1D perpendicular diffusion.
    The umbrella potential confines the molecule near z_i, but the
    short-time fluctuations reflect true local diffusion kinetics.

Theory:
    In the diffusive regime, MSD(tau) = 2*D*tau (1D).
    The umbrella potential causes MSD to plateau at long tau:
      MSD_plateau ~ 2*k_BT/k_spring  (in nm^2)
    We therefore fit ONLY the linear (ballistic→diffusive) regime:
      tau_fit_min to tau_fit_max (default: 2–20 ps)

Unit conversion:
    D from fit: nm^2/ps
    To cm^2/s:  1 nm^2/ps = 1e-14 cm^2 / 1e-12 s = 1e-2 cm^2/s
    To 10^-5 cm^2/s:  multiply by 1e7

Output:
    diffusion_profile_msd.dat
    Format: z(nm)  D_mean(10-5cm2/s)  D_std

Run on COARACI from the project root:
    python 25_calculate_diffusion_msd.py

Author: jferreir
Date: 2026-02-15
"""

import numpy as np
import os
import sys
import glob

# ============================================================================
# PARAMETERS
# ============================================================================
T = 310.15                # Temperature, K
SKIP_EQUIL_PS = 2000      # Skip first 2 ns equilibration
Z_BIN_WIDTH = 0.045       # nm, bin width for final profile

# MSD fitting parameters
TAU_FIT_MIN_PS = 2.0      # Start of linear regime (ps)
TAU_FIT_MAX_PS = 20.0     # End of linear regime (ps) — before plateau
MSD_MAX_LAG_PS = 50.0     # Maximum lag to compute for diagnostics
MIN_POINTS_FIT = 3        # Minimum points in fit region

# Unit conversion: nm^2/ps -> 10^-5 cm^2/s
# 1 nm = 10^-9 m, so 1 nm^2 = 10^-18 m^2
# 1 ps = 10^-12 s
# 1 nm^2/ps = 10^-18/10^-12 = 10^-6 m^2/s = 10^-2 cm^2/s
# In units of 10^-5 cm^2/s: 10^-2/10^-5 = 10^3
NM2PS_TO_1E5CM2S = 1e3    # [FIXED: was 1e7 — nm was confused with 10^-7 m]
NM2PS_TO_CM2S = 1e-2


# ============================================================================
# DATA LOADING (same as 20_calculate_diffusion_hummer_full.py)
# ============================================================================
def parse_pullx_xvg(filename):
    """Parse a pullx XVG file.
    Returns: time (ps), z-coordinate (nm)."""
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
    """Find all pullx files for a replica.
    Prefers _full (concatenated) files, falls back to original."""
    files = {}

    # Try full files first
    for f in sorted(glob.glob(os.path.join(replica_dir, 'umbrella_prod_*_pullx_full.xvg'))):
        basename = os.path.basename(f)
        try:
            win = int(basename.split('umbrella_prod_')[1].split('_pullx')[0])
            files[win] = f
        except (IndexError, ValueError):
            continue

    # Fall back to original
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
# MSD CALCULATION
# ============================================================================
def compute_msd_1d(z, dt_ps, max_lag_ps):
    """
    Compute 1D MSD along z:  MSD(tau) = <(z(t+tau) - z(t))^2>

    Parameters
    ----------
    z : array, nm — z-coordinate timeseries
    dt_ps : float — timestep (ps)
    max_lag_ps : float — maximum lag time (ps)

    Returns
    -------
    lag_times : array, ps
    msd : array, nm^2
    """
    n = len(z)
    max_lag = min(int(max_lag_ps / dt_ps), n // 4)  # Don't use more than 25%

    lag_times = np.arange(1, max_lag + 1) * dt_ps
    msd = np.zeros(max_lag)

    for lag in range(1, max_lag + 1):
        dz = z[lag:] - z[:-lag]
        msd[lag - 1] = np.mean(dz ** 2)

    return lag_times, msd


def fit_msd_for_D(lag_times, msd, tau_min_ps, tau_max_ps):
    """
    Fit MSD = 2*D*tau in the linear regime.

    Parameters
    ----------
    lag_times : array, ps
    msd : array, nm^2
    tau_min_ps, tau_max_ps : float — fitting window (ps)

    Returns
    -------
    D : float, nm^2/ps
    D_err : float, nm^2/ps (from fit uncertainty)
    r_squared : float — quality of linear fit
    n_fit : int — number of points in fit
    """
    # Select fitting region
    mask = (lag_times >= tau_min_ps) & (lag_times <= tau_max_ps)
    n_fit = mask.sum()

    if n_fit < MIN_POINTS_FIT:
        return np.nan, np.nan, 0.0, n_fit

    t_fit = lag_times[mask]
    msd_fit = msd[mask]

    # Linear fit through origin: MSD = 2*D*tau
    # Least squares: D = sum(t*msd) / (2 * sum(t^2))
    D = np.sum(t_fit * msd_fit) / (2.0 * np.sum(t_fit ** 2))

    # R-squared
    msd_pred = 2.0 * D * t_fit
    ss_res = np.sum((msd_fit - msd_pred) ** 2)
    ss_tot = np.sum((msd_fit - np.mean(msd_fit)) ** 2)
    r_squared = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0

    # Error estimate: split fit into first/second half
    if n_fit >= 6:
        half = n_fit // 2
        D1 = np.sum(t_fit[:half] * msd_fit[:half]) / (2.0 * np.sum(t_fit[:half] ** 2))
        D2 = np.sum(t_fit[half:] * msd_fit[half:]) / (2.0 * np.sum(t_fit[half:] ** 2))
        D_err = abs(D1 - D2) / 2.0
    else:
        D_err = D * 0.1  # rough estimate

    return D, D_err, r_squared, n_fit


def diffusion_from_window_msd(time, z, skip_ps, tau_min, tau_max, tau_max_lag):
    """
    Calculate D_perp from a single umbrella window via MSD.

    Returns:
        D (nm^2/ps), z_mean (nm), r_squared, n_fit
    """
    # Skip equilibration
    mask = time >= skip_ps
    if mask.sum() < 200:
        return np.nan, np.nan, 0.0, 0

    z_eq = z[mask]
    dt_ps = np.median(np.diff(time[mask]))
    z_mean = np.mean(z_eq)

    # Compute MSD
    lag_times, msd = compute_msd_1d(z_eq, dt_ps, tau_max_lag)

    # Fit for D
    D, D_err, r2, n_fit = fit_msd_for_D(lag_times, msd, tau_min, tau_max)

    return D, z_mean, r2, n_fit


# ============================================================================
# MAIN PIPELINE
# ============================================================================
if __name__ == '__main__':
    print("=" * 60)
    print("DIFFUSION PROFILE: MSD PER UMBRELLA WINDOW")
    print("Method: D = MSD(tau) / (2*tau)  [1D Einstein]")
    print("=" * 60)
    print(f"  T = {T} K")
    print(f"  Equilibration skip: {SKIP_EQUIL_PS} ps")
    print(f"  MSD fit window: {TAU_FIT_MIN_PS}–{TAU_FIT_MAX_PS} ps")
    print(f"  Bin width: {Z_BIN_WIDTH} nm")
    print("=" * 60)

    basedir = os.getcwd()

    # Collect D(z) from all replicas
    all_z = []
    all_D = []
    all_r2 = []
    per_replica = {}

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
        rep_z = []
        rep_D = []

        for win_id in sorted(pullx_files.keys()):
            fname = pullx_files[win_id]
            time, z = parse_pullx_xvg(fname)

            if len(time) < 200:
                print(f"  Window {win_id}: too few data ({len(time)} frames)")
                continue

            D, z_mean, r2, n_fit = diffusion_from_window_msd(
                time, z, SKIP_EQUIL_PS,
                TAU_FIT_MIN_PS, TAU_FIT_MAX_PS, MSD_MAX_LAG_PS
            )

            if not np.isnan(D) and D > 0:
                all_z.append(z_mean)
                all_D.append(D)
                all_r2.append(r2)
                rep_z.append(z_mean)
                rep_D.append(D)

                D_cgs = D * NM2PS_TO_1E5CM2S
                D_cm2s = D * NM2PS_TO_CM2S
                flag = '  ' if r2 > 0.9 else ' *' if r2 > 0.7 else ' !'
                print(f"  Win {win_id:3d}: z={z_mean:.3f} nm  "
                      f"D={D_cm2s:.2e} cm2/s  "
                      f"R2={r2:.3f}{flag}")
            else:
                print(f"  Win {win_id:3d}: MSD fit failed")

        per_replica[repnum] = (np.array(rep_z), np.array(rep_D))

    if len(all_z) < 5:
        print("\n[ERROR] Not enough data points for profile!")
        sys.exit(1)

    all_z = np.array(all_z)
    all_D = np.array(all_D)
    all_r2 = np.array(all_r2)

    print(f"\n  Total valid windows: {len(all_z)}")
    print(f"  Mean R^2: {all_r2.mean():.3f} (min={all_r2.min():.3f})")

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
        mask = (all_z >= z_bins[i]) & (all_z < z_bins[i + 1])
        if mask.sum() >= 1:
            D_bin = all_D[mask]
            z_c = (z_bins[i] + z_bins[i + 1]) / 2
            D_mean_cgs = np.mean(D_bin) * NM2PS_TO_1E5CM2S
            D_std_cgs = np.std(D_bin) * NM2PS_TO_1E5CM2S if len(D_bin) > 1 else 0.0

            z_centers.append(z_c)
            D_means.append(D_mean_cgs)
            D_stds.append(D_std_cgs)

    z_centers = np.array(z_centers)
    D_means = np.array(D_means)
    D_stds = np.array(D_stds)

    # ------------------------------------------------------------------
    # Write output (SAME FORMAT as diffusion_profile.dat for compatibility)
    # ------------------------------------------------------------------
    outfile = 'diffusion_profile_msd.dat'
    print(f"\n--- Writing {outfile} ---")

    with open(outfile, 'w') as f:
        f.write("# z(nm)  D_mean(10-5cm2/s)  D_std\n")
        f.write("# Method: MSD per umbrella window (Einstein relation)\n")
        f.write(f"# MSD fit: tau = {TAU_FIT_MIN_PS}-{TAU_FIT_MAX_PS} ps\n")
        f.write(f"# Replicas used: {','.join(str(k) for k in sorted(per_replica.keys()))}\n")
        f.write(f"# Equilibration skip: {SKIP_EQUIL_PS} ps\n")
        f.write(f"# D = MSD(tau)/(2*tau), 1D along z\n")
        f.write(f"# Units: D in 10^-5 cm^2/s (multiply by 1e-5 to get cm^2/s)\n")
        for z_c, D_m, D_s in zip(z_centers, D_means, D_stds):
            f.write(f"{z_c:.4f}  {D_m:.4f}  {D_s:.4f}\n")

    print(f"  Written {len(z_centers)} bins to {outfile}")
    print(f"  z range: {z_centers[0]:.3f} - {z_centers[-1]:.3f} nm")
    print(f"  D range: {D_means.min():.4f} - {D_means.max():.4f} (10^-5 cm^2/s)")
    print(f"  D range: {D_means.min()*1e-5:.2e} - {D_means.max()*1e-5:.2e} cm^2/s")

    # Also save per-replica profiles
    for repnum in sorted(per_replica.keys()):
        rz, rD = per_replica[repnum]
        rep_outfile = f'diffusion_profile_msd_rep{repnum}.dat'
        with open(rep_outfile, 'w') as f:
            f.write(f"# z(nm)  D(10-5cm2/s)\n")
            f.write(f"# Replica {repnum} only\n")
            sort_idx = np.argsort(rz)
            for idx in sort_idx:
                f.write(f"{rz[idx]:.4f}  {rD[idx]*NM2PS_TO_1E5CM2S:.4f}\n")
        print(f"  Per-replica: {rep_outfile} ({len(rz)} points)")

    # ------------------------------------------------------------------
    # Summary statistics
    # ------------------------------------------------------------------
    print(f"\n--- Summary ---")
    for region, zlo, zhi in [
        ('Core (z<0.5)',        0.0, 0.5),
        ('Acyl (0.5-1.5)',      0.5, 1.5),
        ('Headgroup (1.5-2.5)', 1.5, 2.5),
        ('Water (2.5-3.5)',     2.5, 3.5),
        ('Bulk (>3.5)',         3.5, 5.0),
    ]:
        mask = (z_centers >= zlo) & (z_centers < zhi)
        if mask.sum() > 0:
            D_reg = D_means[mask]
            D_cm2s = D_reg * 1e-5
            print(f"  {region:25s}: D_avg={np.mean(D_cm2s):.2e}, "
                  f"D_min={D_cm2s.min():.2e}, D_max={D_cm2s.max():.2e} cm^2/s")
        else:
            print(f"  {region:25s}: no data")

    # ------------------------------------------------------------------
    # Comparison with Hummer profile
    # ------------------------------------------------------------------
    hummer_file = 'diffusion_profile.dat'
    if os.path.exists(hummer_file):
        print(f"\n--- Comparison: MSD vs Hummer ---")
        hum_data = []
        with open(hummer_file) as f:
            for line in f:
                if line.startswith('#'): continue
                parts = line.split()
                if len(parts) >= 2:
                    hum_data.append((float(parts[0]), float(parts[1])))
        hum_data = np.array(hum_data)

        for region, zlo, zhi in [
            ('Core (z<0.5)',    0.0, 0.5),
            ('Min D (z~2.2)',   2.0, 2.4),
            ('Bulk (>3.5)',     3.5, 5.0),
        ]:
            mask_msd = (z_centers >= zlo) & (z_centers < zhi)
            mask_hum = (hum_data[:, 0] >= zlo) & (hum_data[:, 0] < zhi)
            if mask_msd.sum() > 0 and mask_hum.sum() > 0:
                D_msd_avg = np.mean(D_means[mask_msd])
                D_hum_avg = np.mean(hum_data[mask_hum, 1])
                ratio = D_msd_avg / D_hum_avg if D_hum_avg > 0 else np.inf
                print(f"  {region:20s}: MSD={D_msd_avg:.4f}  "
                      f"Hummer={D_hum_avg:.4f}  "
                      f"ratio={ratio:.2f}")

    # ------------------------------------------------------------------
    # Immediate P_eff estimate
    # ------------------------------------------------------------------
    print(f"\n--- Quick P_eff estimate (combined PMF + MSD D) ---")
    try:
        from scipy.interpolate import interp1d

        # Load combined PMF
        pmf_files = sorted(glob.glob('pmf_replica*_full.xvg'))
        if not pmf_files:
            pmf_files = sorted(glob.glob('analise_wham_full/pmf_replica*_full.xvg'))
        if not pmf_files:
            pmf_files = sorted(glob.glob('pmf_replica*.xvg'))

        if pmf_files:
            all_pmf = []
            z_pmf = None
            for pf in pmf_files:
                zp, fp = [], []
                with open(pf) as fh:
                    for line in fh:
                        if line.startswith(('#', '@')): continue
                        parts = line.split()
                        if len(parts) >= 2:
                            zp.append(float(parts[0]))
                            fp.append(float(parts[1]))
                zp, fp = np.array(zp), np.array(fp)
                bulk = zp > 3.5
                if bulk.sum() > 0:
                    fp -= np.mean(fp[bulk])
                all_pmf.append(fp)
                if z_pmf is None:
                    z_pmf = zp

            pmf_mean = np.mean(all_pmf, axis=0)

            # Compute P_eff
            R_T = 0.008314462 * T
            beta = 1.0 / R_T
            NM_TO_CM = 1e-7

            zmin = max(z_pmf.min(), z_centers.min())
            zmax = min(z_pmf.max(), z_centers.max())
            zg = np.linspace(zmin, zmax, int((zmax - zmin) / 0.01) + 1)

            fg = interp1d(z_pmf, pmf_mean, fill_value='extrapolate')(zg)
            # D in cm^2/s (from 10^-5 units)
            dg = interp1d(z_centers, D_means * 1e-5, fill_value='extrapolate')(zg)
            dg = np.maximum(dg, dg[dg > 0].min() * 0.1)

            integrand = np.exp(beta * fg) / dg
            R_total = np.trapz(integrand, zg * NM_TO_CM)
            P_eff = 1.0 / R_total

            print(f"  PMF files: {len(pmf_files)} replicas")
            print(f"  Integration: z=[{zg[0]:.3f}, {zg[-1]:.3f}] nm")
            print(f"  R_total = {R_total:.4e} s/cm")
            print(f"  P_eff   = {P_eff:.4e} cm/s")
            print(f"  log10(P_eff) = {np.log10(P_eff):.2f}")
        else:
            print("  [WARN] No PMF files found — skipping P_eff estimate")

    except ImportError:
        print("  [WARN] scipy not available — skipping P_eff estimate")

    print(f"\n{'=' * 60}")
    print("MSD DIFFUSION PROFILE COMPLETE")
    print(f"{'=' * 60}")
    print(f"\nOutput: {outfile}")
    print(f"To use with P_eff calculation:")
    print(f"  python 30_calculate_peff.py")
