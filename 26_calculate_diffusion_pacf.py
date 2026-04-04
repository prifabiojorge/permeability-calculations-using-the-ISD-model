#!/usr/bin/env python3
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
"""
26_calculate_diffusion_pacf.py
==============================
Calculate D_perp(z) via Position Autocorrelation Function (PACF)
with bi-exponential fitting.

Method (Hummer 2005, New J. Phys. 7, 34):
    For each umbrella window centered at z_i:
      1. Compute PACF: C(t) = <delta_z(0) * delta_z(t)>
         where delta_z = z - <z>
      2. Normalize: C_norm(t) = C(t) / C(0)
      3. Fit C_norm(t) to bi-exponential:
         C_norm(t) = A1*exp(-t/tau1) + (1-A1)*exp(-t/tau2)
      4. Analytical correlation time:
         tau_corr = A1*tau1 + (1-A1)*tau2
      5. D = var(z) / tau_corr  = C(0) / tau_corr

Theory:
    In an umbrella potential V(z) = k/2 * (z-z0)^2, the overdamped
    Langevin dynamics give PACF = (kBT/k)*exp(-k*D*t/kBT).
    Multi-exponential captures complex relaxation (membrane heterogeneity,
    coupling to lipid dynamics, etc.).

    Key advantage over simple var/tau_corr with numerical integration:
    - Fitting avoids tau_max truncation bias
    - Filtering of noise at long lags
    - Analytical integration removes integration error

    Key advantage over MSD:
    - Works within umbrella confinement (no plateau artifact)
    - Captures diffusive regime even with strong k

Unit conversion:
    D from fit: nm^2/ps
    To cm^2/s:  1 nm^2/ps = 1e-2 cm^2/s
    To 10^-5 cm^2/s: multiply by 1e7

Output:
    diffusion_profile_pacf.dat
    Format: z(nm)  D_mean(10-5cm2/s)  D_std

References:
    [1] Hummer, G. (2005) New J. Phys. 7, 34.
    [2] Woolf, T.B. & Roux, B. (1994) PNAS 91, 11631.
    [3] Marrink, S.J. & Berendsen, H.J.C. (1994) J. Phys. Chem. 98, 4155.

Run on COARACI from the project root:
    python 26_calculate_diffusion_pacf.py

Author: jferreir
Date: 2026-02-15
"""

import numpy as np
import os
import sys
import glob
from scipy.optimize import curve_fit

# ============================================================================
# PARAMETERS
# ============================================================================
T = 310.15                # Temperature, K
kBT_kJ = 0.008314462 * T # kBT in kJ/mol
SKIP_EQUIL_PS = 2000      # Skip first 2 ns equilibration
Z_BIN_WIDTH = 0.045       # nm, bin width for final profile

# PACF fitting parameters
TAU_MAX_LAG_PS = 500.0    # Maximum lag for PACF computation (ps)
FIT_MAX_PS = 200.0        # Maximum lag used in fitting (ps)
MIN_FRAMES = 500          # Minimum frames after equilibration skip

# Unit conversion
# 1 nm = 10^-9 m, so 1 nm^2 = 10^-18 m^2
# 1 ps = 10^-12 s
# 1 nm^2/ps = 10^-18/10^-12 m^2/s = 10^-6 m^2/s = 10^-2 cm^2/s
# In units of 10^-5 cm^2/s: 10^-2 / 10^-5 = 10^3
NM2PS_TO_1E5CM2S = 1e3    # nm^2/ps -> 10^-5 cm^2/s  [FIXED: was 1e7]
NM2PS_TO_CM2S = 1e-2      # nm^2/ps -> cm^2/s


# ============================================================================
# DATA LOADING (same as other scripts)
# ============================================================================
def parse_pullx_xvg(filename):
    """Parse a pullx XVG file. Returns: time (ps), z-coordinate (nm)."""
    time, z_vals = [], []
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#') or line.startswith('@'):
                continue
            parts = line.split()
            if len(parts) >= 2:
                try:
                    time.append(float(parts[0]))
                    z_vals.append(float(parts[1]))
                except ValueError:
                    continue
    return np.array(time), np.array(z_vals)


def find_pullx_files(replica_dir):
    """Find all pullx files for a replica. Prefers _full files."""
    files = {}
    for f in sorted(glob.glob(os.path.join(replica_dir, 'umbrella_prod_*_pullx_full.xvg'))):
        basename = os.path.basename(f)
        try:
            win = int(basename.split('umbrella_prod_')[1].split('_pullx')[0])
            files[win] = f
        except (IndexError, ValueError):
            continue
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
# PACF COMPUTATION
# ============================================================================
def compute_pacf(z, dt_ps, max_lag_ps):
    """
    Compute Position Autocorrelation Function.

    C(tau) = <delta_z(0) * delta_z(tau)>
    where delta_z = z - <z>

    Returns: lag_times (ps), C (nm^2), C_normalized (dimensionless)
    """
    n = len(z)
    max_lag = min(int(max_lag_ps / dt_ps), n // 4)

    z_fluct = z - np.mean(z)
    var_z = np.var(z)

    if var_z < 1e-20:
        return np.array([]), np.array([]), np.array([])

    lag_times = np.arange(0, max_lag + 1) * dt_ps
    pacf = np.zeros(max_lag + 1)
    pacf[0] = var_z  # C(0) = variance

    for lag in range(1, max_lag + 1):
        if lag >= n:
            break
        pacf[lag] = np.mean(z_fluct[:n - lag] * z_fluct[lag:n])

    pacf_norm = pacf / pacf[0]

    return lag_times, pacf, pacf_norm


# ============================================================================
# FITTING MODELS
# ============================================================================
def mono_exp(t, tau):
    """Single exponential: exp(-t/tau)"""
    return np.exp(-t / tau)


def bi_exp(t, A1, tau1, tau2):
    """Bi-exponential: A1*exp(-t/tau1) + (1-A1)*exp(-t/tau2)"""
    return A1 * np.exp(-t / tau1) + (1.0 - A1) * np.exp(-t / tau2)


def fit_pacf(lag_times, pacf_norm, fit_max_ps):
    """
    Fit normalized PACF to mono- and bi-exponential models.

    Returns:
        tau_corr: correlation time (ps)
        fit_type: 'mono' or 'bi'
        fit_params: dict of fitted parameters
        r_squared: R^2 of best fit
    """
    # Select fit region
    mask = (lag_times > 0) & (lag_times <= fit_max_ps)
    if mask.sum() < 5:
        return np.nan, 'failed', {}, 0.0

    t_fit = lag_times[mask]
    c_fit = pacf_norm[mask]

    # Remove any NaN/inf
    valid = np.isfinite(c_fit)
    t_fit = t_fit[valid]
    c_fit = c_fit[valid]

    if len(t_fit) < 5:
        return np.nan, 'failed', {}, 0.0

    results = []

    # --- Mono-exponential fit ---
    try:
        popt, pcov = curve_fit(
            mono_exp, t_fit, c_fit,
            p0=[10.0],           # initial guess: tau=10 ps
            bounds=([0.1], [1e5]),
            maxfev=5000
        )
        tau = popt[0]
        c_pred = mono_exp(t_fit, tau)
        ss_res = np.sum((c_fit - c_pred) ** 2)
        ss_tot = np.sum((c_fit - np.mean(c_fit)) ** 2)
        r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0

        tau_corr = tau  # integral of exp(-t/tau) from 0 to inf = tau
        results.append(('mono', tau_corr, {'tau': tau}, r2))
    except Exception:
        pass

    # --- Bi-exponential fit ---
    try:
        popt, pcov = curve_fit(
            bi_exp, t_fit, c_fit,
            p0=[0.7, 5.0, 50.0],   # A1, tau1 (fast), tau2 (slow)
            bounds=([0.01, 0.1, 0.1], [0.99, 1e5, 1e5]),
            maxfev=10000
        )
        A1, tau1, tau2 = popt
        c_pred = bi_exp(t_fit, A1, tau1, tau2)
        ss_res = np.sum((c_fit - c_pred) ** 2)
        ss_tot = np.sum((c_fit - np.mean(c_fit)) ** 2)
        r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0

        # Analytical integral: tau_corr = A1*tau1 + (1-A1)*tau2
        tau_corr = A1 * tau1 + (1.0 - A1) * tau2
        results.append(('bi', tau_corr, {'A1': A1, 'tau1': tau1, 'tau2': tau2}, r2))
    except Exception:
        pass

    if not results:
        return np.nan, 'failed', {}, 0.0

    # Pick best fit (highest R^2)
    best = max(results, key=lambda x: x[3])
    return best[1], best[0], best[2], best[3]


# ============================================================================
# D FROM PACF
# ============================================================================
def diffusion_from_window_pacf(time, z, skip_ps, tau_max, fit_max):
    """
    Calculate D from a single umbrella window via PACF fitting.

    Returns:
        D (nm^2/ps), z_mean (nm), tau_corr (ps),
        fit_type (str), r_squared (float), var_z (nm^2)
    """
    mask = time >= skip_ps
    if mask.sum() < MIN_FRAMES:
        return np.nan, np.nan, np.nan, 'skip', 0.0, 0.0

    z_eq = z[mask]
    dt_ps = np.median(np.diff(time[mask]))
    z_mean = np.mean(z_eq)
    var_z = np.var(z_eq)

    # Compute PACF
    lag_times, pacf, pacf_norm = compute_pacf(z_eq, dt_ps, tau_max)

    if len(lag_times) < 5:
        return np.nan, z_mean, np.nan, 'insufficient', 0.0, var_z

    # Fit PACF
    tau_corr, fit_type, fit_params, r2 = fit_pacf(lag_times, pacf_norm, fit_max)

    if np.isnan(tau_corr) or tau_corr <= 0:
        return np.nan, z_mean, np.nan, 'failed', 0.0, var_z

    # D = var(z) / tau_corr
    D = var_z / tau_corr  # nm^2/ps

    return D, z_mean, tau_corr, fit_type, r2, var_z


# ============================================================================
# MAIN PIPELINE
# ============================================================================
if __name__ == '__main__':
    print("=" * 70)
    print("  DIFFUSION PROFILE: PACF (Position Autocorrelation Function)")
    print("  Method: D = var(z) / tau_corr  [Hummer 2005]")
    print("  PACF fitted to mono/bi-exponential (analytical integration)")
    print("=" * 70)
    print(f"  T = {T} K,  kBT = {kBT_kJ:.4f} kJ/mol")
    print(f"  Equilibration skip: {SKIP_EQUIL_PS} ps")
    print(f"  PACF max lag: {TAU_MAX_LAG_PS} ps")
    print(f"  Fit max: {FIT_MAX_PS} ps")
    print(f"  Bin width: {Z_BIN_WIDTH} nm")
    print("=" * 70)

    basedir = os.getcwd()

    all_z = []
    all_D = []
    all_tau = []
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
        rep_z, rep_D = [], []

        for win_id in sorted(pullx_files.keys()):
            fname = pullx_files[win_id]
            time, z = parse_pullx_xvg(fname)

            if len(time) < MIN_FRAMES:
                print(f"  Win {win_id:3d}: too few data ({len(time)} frames)")
                continue

            D, z_mean, tau_corr, fit_type, r2, var_z = diffusion_from_window_pacf(
                time, z, SKIP_EQUIL_PS,
                TAU_MAX_LAG_PS, FIT_MAX_PS
            )

            if not np.isnan(D) and D > 0:
                all_z.append(z_mean)
                all_D.append(D)
                all_tau.append(tau_corr)
                all_r2.append(r2)
                rep_z.append(z_mean)
                rep_D.append(D)

                D_cm2s = D * NM2PS_TO_CM2S
                flag = '  ' if r2 > 0.95 else ' *' if r2 > 0.85 else ' !'
                print(f"  Win {win_id:3d}: z={z_mean:.3f}  "
                      f"D={D_cm2s:.2e} cm2/s  "
                      f"tau={tau_corr:.1f}ps  "
                      f"var={var_z:.4e}  "
                      f"{fit_type:4s} R2={r2:.3f}{flag}")
            else:
                print(f"  Win {win_id:3d}: z={z_mean:.3f}  "
                      f"PACF fit {fit_type} (var={var_z:.4e})")

        per_replica[repnum] = (np.array(rep_z), np.array(rep_D))

    if len(all_z) < 5:
        print("\n[ERROR] Not enough data points for profile!")
        sys.exit(1)

    all_z = np.array(all_z)
    all_D = np.array(all_D)
    all_tau = np.array(all_tau)
    all_r2 = np.array(all_r2)

    print(f"\n  Total valid windows: {len(all_z)}")
    print(f"  Mean R^2: {all_r2.mean():.3f} (min={all_r2.min():.3f})")
    print(f"  Mean tau_corr: {all_tau.mean():.1f} ps "
          f"(range: {all_tau.min():.1f} - {all_tau.max():.1f})")

    # ------------------------------------------------------------------
    # Bin the data
    # ------------------------------------------------------------------
    print(f"\n--- Binning into profile ---")
    z_min = np.floor(all_z.min() / Z_BIN_WIDTH) * Z_BIN_WIDTH
    z_max = np.ceil(all_z.max() / Z_BIN_WIDTH) * Z_BIN_WIDTH
    z_bins = np.arange(z_min, z_max + Z_BIN_WIDTH, Z_BIN_WIDTH)

    z_centers, D_means, D_stds = [], [], []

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
    # Write output (SAME FORMAT as diffusion_profile.dat)
    # ------------------------------------------------------------------
    outfile = 'diffusion_profile_pacf.dat'
    print(f"\n--- Writing {outfile} ---")

    with open(outfile, 'w') as f:
        f.write("# z(nm)  D_mean(10-5cm2/s)  D_std\n")
        f.write("# Method: PACF bi-exponential fit (Hummer 2005)\n")
        f.write(f"# PACF fit max: {FIT_MAX_PS} ps\n")
        f.write(f"# Replicas: {','.join(str(k) for k in sorted(per_replica.keys()))}\n")
        f.write(f"# Equilibration skip: {SKIP_EQUIL_PS} ps\n")
        f.write(f"# D = var(z) / tau_corr\n")
        f.write(f"# tau_corr = integral of fitted PACF\n")
        f.write(f"# Units: D in 10^-5 cm^2/s (multiply by 1e-5 to get cm^2/s)\n")
        for z_c, D_m, D_s in zip(z_centers, D_means, D_stds):
            f.write(f"{z_c:.4f}  {D_m:.4f}  {D_s:.4f}\n")

    print(f"  Written {len(z_centers)} bins to {outfile}")
    print(f"  z range: {z_centers[0]:.3f} - {z_centers[-1]:.3f} nm")
    print(f"  D range: {D_means.min():.4f} - {D_means.max():.4f} (10^-5 cm^2/s)")
    print(f"  D range: {D_means.min()*1e-5:.2e} - {D_means.max()*1e-5:.2e} cm^2/s")

    # Per-replica files
    for repnum in sorted(per_replica.keys()):
        rz, rD = per_replica[repnum]
        rep_outfile = f'diffusion_profile_pacf_rep{repnum}.dat'
        with open(rep_outfile, 'w') as f:
            f.write(f"# z(nm)  D(10-5cm2/s)\n")
            f.write(f"# Replica {repnum} only — PACF method\n")
            sort_idx = np.argsort(rz)
            for idx in sort_idx:
                f.write(f"{rz[idx]:.4f}  {rD[idx]*NM2PS_TO_1E5CM2S:.4f}\n")
        print(f"  Per-replica: {rep_outfile} ({len(rz)} points)")

    # ------------------------------------------------------------------
    # Summary by region
    # ------------------------------------------------------------------
    print(f"\n--- Summary by region ---")
    for region, zlo, zhi in [
        ('Core (z<0.5)',        0.0, 0.5),
        ('Acyl (0.5-1.5)',      0.5, 1.5),
        ('Headgroup (1.5-2.5)', 1.5, 2.5),
        ('Water (2.5-3.5)',     2.5, 3.5),
        ('Bulk (>3.5)',         3.5, 5.0),
    ]:
        mask = (z_centers >= zlo) & (z_centers < zhi)
        if mask.sum() > 0:
            D_reg = D_means[mask] * 1e-5  # cm^2/s
            print(f"  {region:25s}: D_avg={np.mean(D_reg):.2e}, "
                  f"D_min={D_reg.min():.2e}, D_max={D_reg.max():.2e} cm^2/s")
        else:
            print(f"  {region:25s}: no data")

    # ------------------------------------------------------------------
    # Comparison with other methods
    # ------------------------------------------------------------------
    for comp_file, comp_name in [
        ('diffusion_profile.dat', 'Hummer(var/tau)'),
        ('diffusion_profile_msd.dat', 'MSD'),
    ]:
        if os.path.exists(comp_file):
            print(f"\n--- Comparison: PACF vs {comp_name} ---")
            comp_data = []
            with open(comp_file) as f:
                for line in f:
                    if line.startswith('#'): continue
                    parts = line.split()
                    if len(parts) >= 2:
                        comp_data.append((float(parts[0]), float(parts[1])))
            comp_data = np.array(comp_data)

            for region, zlo, zhi in [
                ('Core (z<0.5)',  0.0, 0.5),
                ('Min D (z~2.2)', 2.0, 2.4),
                ('Bulk (>3.5)',   3.5, 5.0),
            ]:
                mask_pacf = (z_centers >= zlo) & (z_centers < zhi)
                mask_comp = (comp_data[:, 0] >= zlo) & (comp_data[:, 0] < zhi)
                if mask_pacf.sum() > 0 and mask_comp.sum() > 0:
                    D_pacf = np.mean(D_means[mask_pacf])
                    D_comp = np.mean(comp_data[mask_comp, 1])
                    ratio = D_pacf / D_comp if D_comp > 0 else np.inf
                    print(f"  {region:20s}: PACF={D_pacf:.4f}  "
                          f"{comp_name}={D_comp:.4f}  "
                          f"ratio={ratio:.2f}")

    # ------------------------------------------------------------------
    # Quick P_eff estimate
    # ------------------------------------------------------------------
    print(f"\n--- Quick P_eff estimate (combined PMF + PACF D) ---")
    try:
        from scipy.interpolate import interp1d

        pmf_files = sorted(glob.glob('pmf_replica*_full.xvg'))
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
                if bulk.sum() > 0: fp -= np.mean(fp[bulk])
                all_pmf.append(fp)
                if z_pmf is None: z_pmf = zp

            pmf_mean = np.mean(all_pmf, axis=0)

            RT = kBT_kJ
            beta = 1.0 / RT
            NM_TO_CM = 1e-7

            zmin = max(z_pmf.min(), z_centers.min())
            zmax = min(z_pmf.max(), z_centers.max())
            zg = np.linspace(zmin, zmax, int((zmax - zmin) / 0.01) + 1)

            fg = interp1d(z_pmf, pmf_mean, fill_value='extrapolate')(zg)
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

            # Sanity checks
            D_water = np.mean(D_means[z_centers > 4.0]) * 1e-5 if np.any(z_centers > 4.0) else np.nan
            print(f"\n  D_water (z>4, PACF) = {D_water:.2e} cm^2/s")
            print(f"  Expected (CNFD in TIP3P): ~5e-6 cm^2/s")
            if not np.isnan(D_water):
                ratio = D_water / 5e-6
                print(f"  Ratio PACF/expected = {ratio:.1f}x")
                if 0.1 < ratio < 10:
                    print(f"  >>> D_water is REASONABLE")
                elif ratio > 10:
                    print(f"  >>> WARNING: D_water too HIGH")
                else:
                    print(f"  >>> WARNING: D_water too LOW")
        else:
            print("  [WARN] No PMF files found")

    except ImportError:
        print("  [WARN] scipy not available — skipping P_eff estimate")

    print(f"\n{'=' * 70}")
    print("  PACF DIFFUSION PROFILE COMPLETE")
    print(f"{'=' * 70}")
    print(f"\n  Output: {outfile}")
    print(f"  To use with P_eff: python 30_calculate_peff.py")
