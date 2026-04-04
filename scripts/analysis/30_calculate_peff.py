#!/usr/bin/env python3
"""
30_calculate_peff.py
====================
Calculate P_eff via the ISD (Inhomogeneous Solubility-Diffusion) model.

Theory (Marrink & Berendsen, 1994; Hummer, 2005):
    1/P = integral_0^L  exp(beta * F(z)) / D(z)  dz

Where:
    F(z)  = PMF (potential of mean force) in kJ/mol
    D(z)  = position-dependent diffusion coefficient in cm^2/s
    beta  = 1/(R*T) in mol/kJ
    z     = position along membrane normal in cm
    L     = membrane thickness

Unit verification:
    [1/P] = integral of  [dimensionless] / [cm^2/s] * dz[cm]
          = [s/cm^2] * [cm]  = [s/cm]
    => P has units of cm/s  ✓

This script computes P_eff from TWO independent D(z) sources:
  (A) RNEMD friction-based D(z) from diffusion_profile_rnemd.dat
  (B) Hummer variance/autocorrelation D(z) from diffusion_profile.dat

and from THREE PMF replicas (+ replica-averaged PMF).

Outputs:
    peff_results.txt  — Full results summary

Run on COARACI from the project root:
    python 30_calculate_peff.py

Author: CNFD Research Team
Date: 2026-02-15
"""

import numpy as np
from scipy.interpolate import interp1d
import os
import sys

# NumPy 2.0 compatibility: np.trapz was renamed to np.trapezoid
if not hasattr(np, 'trapz'):
    np.trapz = np.trapezoid

# =============================================================================
# PHYSICAL CONSTANTS
# =============================================================================
R_kJmolK = 0.008314462    # Gas constant, kJ/(mol·K)
T         = 310.15         # Temperature, K
RT        = R_kJmolK * T   # 2.5787 kJ/mol
beta      = 1.0 / RT       # 0.3878 mol/kJ

# =============================================================================
# UNIT CONVERSION FACTORS
# =============================================================================
# PMF: kJ/mol → dimensionless via beta (mol/kJ)
# D:   see below per source
# z:   nm → cm = 1e-7

NM_TO_CM = 1.0e-7   # 1 nm = 1e-7 cm

# =============================================================================
# FILE PATHS  (adjust if your layout differs)
# =============================================================================
# Base directory relative to script location
BASE_DIR = os.path.join(os.path.dirname(__file__), '..', '..')
DATA_DIR = os.path.join(BASE_DIR, 'data')
PMF_DIR = os.path.join(DATA_DIR, 'pmf')
DIFF_DIR = os.path.join(DATA_DIR, 'diffusion')

PMF_FILES = {
    'replica1': os.path.join(PMF_DIR, 'pmf_replica1_full.xvg'),
    'replica2': os.path.join(PMF_DIR, 'pmf_replica2_full.xvg'),
    'replica3': os.path.join(PMF_DIR, 'pmf_replica3_full.xvg'),
}

# RNEMD diffusion profile — search multiple locations
RNEMD_CANDIDATES = [
    os.path.join(DIFF_DIR, 'diffusion_profile_rnemd.dat'),
    'diffusion_profile_rnemd.dat',                          # fallback current dir
    os.path.join('RNEMD', 'diffusion_profile_rnemd.dat'),   # fallback local subdir
]
RNEMD_DIFF_FILE = None
for _c in RNEMD_CANDIDATES:
    if os.path.exists(_c):
        RNEMD_DIFF_FILE = _c
        break

# Hummer diffusion profile (D in units of 10^-5 cm^2/s)
HUMMER_DIFF_FILE = os.path.join(DIFF_DIR, 'diffusion_profile.dat')

# MSD diffusion profile (D in units of 10^-5 cm^2/s — same format as Hummer)
MSD_DIFF_FILE = os.path.join(DIFF_DIR, 'diffusion_profile_msd.dat')

# PACF diffusion profile (D in units of 10^-5 cm^2/s — same format as Hummer)
PACF_DIFF_FILE = os.path.join(DIFF_DIR, 'diffusion_profile_pacf.dat')

# =============================================================================
# DATA LOADERS
# =============================================================================

def load_pmf_xvg(filename):
    """Load PMF from gmx wham .xvg output.
    Returns z (nm), F (kJ/mol)."""
    z_list, f_list = [], []
    with open(filename) as fh:
        for line in fh:
            if line.startswith(('#', '@')):
                continue
            parts = line.split()
            if len(parts) >= 2:
                z_list.append(float(parts[0]))
                f_list.append(float(parts[1]))
    return np.array(z_list), np.array(f_list)


def load_rnemd_diffusion(filename):
    """Load RNEMD diffusion profile.
    Returns z (nm), D (cm^2/s), D_err (cm^2/s).
    
    CRITICAL UNIT FIX:
    The original analyze_rnemd.py used conversion_factor = 1e-7 
    for nm^2/ps → m^2/s, but the correct factor is 1e-6.
    
    Proof:
        1 nm^2/ps = (1e-9 m)^2 / (1e-12 s) 
                   = 1e-18 / 1e-12 
                   = 1e-6 m^2/s
    
    The file values are therefore 10× too low. We apply a 10× correction.
    """
    z_list, d_list, d_err_list = [], [], []
    with open(filename) as fh:
        for line in fh:
            if line.startswith('#'):
                continue
            parts = line.split()
            if len(parts) >= 5:
                z_val = float(parts[0])
                d_val = parts[3]    # D_perp (cm^2/s)
                d_err = parts[4]    # D_perp_err
                if d_val == 'nan' or d_err == 'nan':
                    continue
                z_list.append(z_val)
                d_list.append(float(d_val) * 10.0)      # ← 10× correction
                d_err_list.append(float(d_err) * 10.0)   # ← 10× correction
    return np.array(z_list), np.array(d_list), np.array(d_err_list)


def load_hummer_diffusion(filename):
    """Load Hummer-method diffusion profile.
    Returns z (nm), D (cm^2/s), D_std (cm^2/s).
    
    File format: z(nm)  D_mean(10^-5 cm^2/s)  D_std(10^-5 cm^2/s)
    """
    z_list, d_list, d_err_list = [], [], []
    with open(filename) as fh:
        for line in fh:
            if line.startswith('#'):
                continue
            parts = line.split()
            if len(parts) >= 3:
                z_list.append(float(parts[0]))
                d_list.append(float(parts[1]) * 1e-5)      # 10^-5 cm^2/s → cm^2/s
                d_err_list.append(float(parts[2]) * 1e-5)
    return np.array(z_list), np.array(d_list), np.array(d_err_list)


# =============================================================================
# PMF NORMALIZATION
# =============================================================================

def normalize_pmf(z, f, z_bulk_min=3.5):
    """Normalize PMF so that F = 0 in bulk water (z > z_bulk_min)."""
    bulk_mask = z > z_bulk_min
    if bulk_mask.sum() > 0:
        f_ref = np.mean(f[bulk_mask])
    else:
        f_ref = f[-1]
    return f - f_ref


# =============================================================================
# P_eff CALCULATION (ISD)
# =============================================================================

def compute_peff(z_pmf, f_pmf, z_diff, d_diff, z_lo=None, z_hi=None):
    """
    Compute P_eff via ISD model:
        1/P = integral exp(beta*F(z)) / D(z)  dz
    
    Parameters
    ----------
    z_pmf : array, nm — PMF positions
    f_pmf : array, kJ/mol — PMF values (already normalized)
    z_diff : array, nm — diffusion positions
    d_diff : array, cm^2/s — diffusion values
    z_lo, z_hi : float, nm — integration limits (default: overlap range)
    
    Returns
    -------
    P_eff : float, cm/s
    R_total : float, s/cm — total resistance
    z_grid : array, nm — integration grid
    integrand : array, s/cm^2 — resistance density
    """
    # Determine integration range from overlap of PMF and D data
    z_min = max(z_pmf.min(), z_diff.min())
    z_max = min(z_pmf.max(), z_diff.max())
    
    if z_lo is not None:
        z_min = max(z_min, z_lo)
    if z_hi is not None:
        z_max = min(z_max, z_hi)
    
    # Create fine integration grid (0.01 nm spacing = 100 points/nm)
    n_points = int((z_max - z_min) / 0.01) + 1
    z_grid = np.linspace(z_min, z_max, n_points)
    
    # Interpolate PMF and D onto common grid
    f_interp = interp1d(z_pmf, f_pmf, kind='linear', fill_value='extrapolate')
    d_interp = interp1d(z_diff, d_diff, kind='linear', fill_value='extrapolate')
    
    f_on_grid = f_interp(z_grid)           # kJ/mol
    d_on_grid = d_interp(z_grid)           # cm^2/s
    
    # Ensure D > 0 (clip at minimum value to avoid division by zero)
    d_min_clip = np.min(d_on_grid[d_on_grid > 0]) * 0.1 if np.any(d_on_grid > 0) else 1e-15
    d_on_grid = np.maximum(d_on_grid, d_min_clip)
    
    # Compute integrand: exp(beta * F) / D
    # Units: [dimensionless] / [cm^2/s] = s/cm^2
    integrand = np.exp(beta * f_on_grid) / d_on_grid   # s/cm^2
    
    # Convert z from nm to cm for integration: dz in cm
    z_cm = z_grid * NM_TO_CM   # cm
    
    # Integrate: R = integral of integrand * dz  → s/cm
    R_total = np.trapz(integrand, z_cm)   # s/cm
    
    # P_eff = 1/R
    P_eff = 1.0 / R_total   # cm/s
    
    return P_eff, R_total, z_grid, integrand


def compute_regional_resistance(z_grid, integrand, regions):
    """Decompose resistance by membrane region.
    
    Parameters
    ----------
    z_grid : array, nm
    integrand : array, s/cm^2
    regions : list of (name, z_lo, z_hi)
    
    Returns
    -------
    list of (name, R_local, percent)
    """
    z_cm = z_grid * NM_TO_CM
    R_total = np.trapz(integrand, z_cm)
    
    results = []
    for name, zlo, zhi in regions:
        mask = (z_grid >= zlo) & (z_grid < zhi)
        if mask.sum() > 1:
            R_local = np.trapz(integrand[mask], z_cm[mask])
            pct = 100.0 * R_local / R_total if R_total > 0 else 0
            results.append((name, R_local, pct))
        else:
            results.append((name, 0.0, 0.0))
    return results


# =============================================================================
# MAIN
# =============================================================================

if __name__ == '__main__':
    print("=" * 70)
    print("  P_eff CALCULATION — ISD MODEL")
    print("  1/P = integral exp(beta*F(z)) / D(z) dz")
    print("=" * 70)
    print(f"  T     = {T} K")
    print(f"  RT    = {RT:.4f} kJ/mol")
    print(f"  beta  = {beta:.4f} mol/kJ")
    print("=" * 70)
    
    output_lines = []
    def log(msg=""):
        print(msg)
        output_lines.append(msg)
    
    # =========================================================================
    # 1. LOAD PMF DATA
    # =========================================================================
    log("\n" + "=" * 70)
    log("  SECTION 1: PMF DATA")
    log("=" * 70)
    
    pmf_data = {}
    all_z_pmf = None
    all_f_pmf = []
    
    for name, fname in sorted(PMF_FILES.items()):
        if os.path.exists(fname):
            z, f = load_pmf_xvg(fname)
            f_norm = normalize_pmf(z, f)
            pmf_data[name] = (z, f_norm)
            
            if all_z_pmf is None:
                all_z_pmf = z.copy()
            all_f_pmf.append(f_norm)
            
            f_max = f_norm.max()
            f_min = f_norm.min()
            log(f"  {name}: z=[{z[0]:.3f}, {z[-1]:.3f}] nm, "
                f"F_max={f_max:.2f}, F_min={f_min:.2f} kJ/mol")
        else:
            log(f"  {name}: FILE NOT FOUND ({fname})")
    
    # Combined (averaged) PMF
    if len(all_f_pmf) > 1:
        f_combined = np.mean(all_f_pmf, axis=0)
        pmf_data['combined'] = (all_z_pmf, f_combined)
        log(f"  combined: F_max={f_combined.max():.2f}, "
            f"F_min={f_combined.min():.2f} kJ/mol "
            f"(mean of {len(all_f_pmf)} replicas)")
    elif len(all_f_pmf) == 1:
        pmf_data['combined'] = pmf_data[list(pmf_data.keys())[0]]
        log(f"  combined: using single replica")
    
    # =========================================================================
    # 2. LOAD D(z) DATA
    # =========================================================================
    log("\n" + "=" * 70)
    log("  SECTION 2: DIFFUSION DATA")
    log("=" * 70)
    
    diff_sources = {}
    
    # (A) RNEMD
    if RNEMD_DIFF_FILE is not None and os.path.exists(RNEMD_DIFF_FILE):
        z_rnemd, d_rnemd, d_err_rnemd = load_rnemd_diffusion(RNEMD_DIFF_FILE)
        diff_sources['RNEMD'] = (z_rnemd, d_rnemd)
        
        d_min_idx = np.argmin(d_rnemd)
        d_max_idx = np.argmax(d_rnemd)
        d_water = np.mean(d_rnemd[z_rnemd > 4.0]) if np.any(z_rnemd > 4.0) else np.nan
        
        log(f"\n  [A] RNEMD ({RNEMD_DIFF_FILE}) — 10x CORRECTED")
        log(f"      z range: [{z_rnemd[0]:.3f}, {z_rnemd[-1]:.3f}] nm")
        log(f"      D_min  = {d_rnemd[d_min_idx]:.4e} cm^2/s at z = {z_rnemd[d_min_idx]:.3f} nm")
        log(f"      D_max  = {d_rnemd[d_max_idx]:.4e} cm^2/s at z = {z_rnemd[d_max_idx]:.3f} nm")
        log(f"      D_water (z>4 mean) = {d_water:.4e} cm^2/s")
        log(f"      Heterogeneity (max/min) = {d_rnemd[d_max_idx]/d_rnemd[d_min_idx]:.1f}x")
    else:
        _rn = RNEMD_DIFF_FILE if RNEMD_DIFF_FILE else 'diffusion_profile_rnemd.dat'
        log(f"\n  [A] RNEMD: FILE NOT FOUND ({_rn})")
    
    # (B) Hummer
    if os.path.exists(HUMMER_DIFF_FILE):
        z_hum, d_hum, d_err_hum = load_hummer_diffusion(HUMMER_DIFF_FILE)
        diff_sources['Hummer'] = (z_hum, d_hum)
        
        d_min_idx = np.argmin(d_hum)
        d_max_idx = np.argmax(d_hum)
        d_water = np.mean(d_hum[z_hum > 4.0]) if np.any(z_hum > 4.0) else np.nan
        
        log(f"\n  [B] Hummer ({HUMMER_DIFF_FILE})")
        log(f"      z range: [{z_hum[0]:.3f}, {z_hum[-1]:.3f}] nm")
        log(f"      D_min  = {d_hum[d_min_idx]:.4e} cm^2/s at z = {z_hum[d_min_idx]:.3f} nm")
        log(f"      D_max  = {d_hum[d_max_idx]:.4e} cm^2/s at z = {z_hum[d_max_idx]:.3f} nm")
        log(f"      D_water (z>4 mean) = {d_water:.4e} cm^2/s")
        log(f"      Heterogeneity (max/min) = {d_hum[d_max_idx]/d_hum[d_min_idx]:.1f}x")
    else:
        log(f"\n  [B] Hummer: FILE NOT FOUND ({HUMMER_DIFF_FILE})")
    
    # (C) MSD (same format as Hummer)
    if os.path.exists(MSD_DIFF_FILE):
        z_msd, d_msd, d_err_msd = load_hummer_diffusion(MSD_DIFF_FILE)
        diff_sources['MSD'] = (z_msd, d_msd)
        
        d_min_idx = np.argmin(d_msd)
        d_max_idx = np.argmax(d_msd)
        d_water = np.mean(d_msd[z_msd > 4.0]) if np.any(z_msd > 4.0) else np.nan
        
        log(f"\n  [C] MSD ({MSD_DIFF_FILE})")
        log(f"      z range: [{z_msd[0]:.3f}, {z_msd[-1]:.3f}] nm")
        log(f"      D_min  = {d_msd[d_min_idx]:.4e} cm^2/s at z = {z_msd[d_min_idx]:.3f} nm")
        log(f"      D_max  = {d_msd[d_max_idx]:.4e} cm^2/s at z = {z_msd[d_max_idx]:.3f} nm")
        log(f"      D_water (z>4 mean) = {d_water:.4e} cm^2/s")
        log(f"      Heterogeneity (max/min) = {d_msd[d_max_idx]/d_msd[d_min_idx]:.1f}x")
    else:
        log(f"\n  [C] MSD: FILE NOT FOUND ({MSD_DIFF_FILE})")
    
    # (D) PACF (same format as Hummer)
    if os.path.exists(PACF_DIFF_FILE):
        z_pacf, d_pacf, d_err_pacf = load_hummer_diffusion(PACF_DIFF_FILE)
        diff_sources['PACF'] = (z_pacf, d_pacf)
        
        d_min_idx = np.argmin(d_pacf)
        d_max_idx = np.argmax(d_pacf)
        d_water = np.mean(d_pacf[z_pacf > 4.0]) if np.any(z_pacf > 4.0) else np.nan
        
        log(f"\n  [D] PACF ({PACF_DIFF_FILE})")
        log(f"      z range: [{z_pacf[0]:.3f}, {z_pacf[-1]:.3f}] nm")
        log(f"      D_min  = {d_pacf[d_min_idx]:.4e} cm^2/s at z = {z_pacf[d_min_idx]:.3f} nm")
        log(f"      D_max  = {d_pacf[d_max_idx]:.4e} cm^2/s at z = {z_pacf[d_max_idx]:.3f} nm")
        log(f"      D_water (z>4 mean) = {d_water:.4e} cm^2/s")
        log(f"      Heterogeneity (max/min) = {d_pacf[d_max_idx]/d_pacf[d_min_idx]:.1f}x")
    else:
        log(f"\n  [D] PACF: FILE NOT FOUND ({PACF_DIFF_FILE})")
    
    # =========================================================================
    # 3. COMPUTE P_eff FOR ALL COMBINATIONS
    # =========================================================================
    log("\n" + "=" * 70)
    log("  SECTION 3: P_eff RESULTS")
    log("=" * 70)
    
    regions = [
        ('Bilayer core',       0.0, 0.5),
        ('Acyl chain zone',    0.5, 1.5),
        ('Headgroup interface', 1.5, 2.5),
        ('Water interface',    2.5, 4.5),
    ]
    
    all_results = []
    
    for diff_name, (z_d, d_d) in sorted(diff_sources.items()):
        log(f"\n  --- D(z) source: {diff_name} ---")
        
        for pmf_name in sorted(pmf_data.keys()):
            z_p, f_p = pmf_data[pmf_name]
            
            try:
                P_eff, R_total, z_grid, integrand = compute_peff(
                    z_p, f_p, z_d, d_d
                )
                
                log(f"\n  PMF={pmf_name:10s} | D={diff_name:8s}")
                log(f"    Integration range: z=[{z_grid[0]:.3f}, {z_grid[-1]:.3f}] nm")
                log(f"    R_total = {R_total:.4e} s/cm")
                log(f"    P_eff   = {P_eff:.4e} cm/s")
                log(f"    log10(P_eff) = {np.log10(P_eff):.2f}")
                
                # Regional decomposition
                reg_results = compute_regional_resistance(z_grid, integrand, regions)
                log(f"    {'Region':25s} {'R_local (s/cm)':>15s} {'%':>6s}")
                log(f"    {'-'*25} {'-'*15} {'-'*6}")
                for rname, r_loc, pct in reg_results:
                    if r_loc > 0:
                        log(f"    {rname:25s} {r_loc:15.4e} {pct:5.1f}%")
                
                all_results.append({
                    'pmf': pmf_name,
                    'diff': diff_name,
                    'P_eff': P_eff,
                    'R_total': R_total,
                })
            except Exception as e:
                log(f"  PMF={pmf_name} | D={diff_name}: ERROR — {e}")
    
    # =========================================================================
    # 4. SUMMARY TABLE
    # =========================================================================
    log("\n" + "=" * 70)
    log("  SECTION 4: SUMMARY TABLE")
    log("=" * 70)
    
    log(f"\n  {'D source':10s} {'PMF':12s} {'P_eff (cm/s)':>15s} {'log10(P)':>10s}")
    log(f"  {'-'*10} {'-'*12} {'-'*15} {'-'*10}")
    
    for res in all_results:
        log(f"  {res['diff']:10s} {res['pmf']:12s} "
            f"{res['P_eff']:15.4e} {np.log10(res['P_eff']):10.2f}")
    
    # Per-method statistics
    log("\n  --- Averages by D(z) method ---")
    for method in sorted(diff_sources.keys()):
        method_peffs = [r['P_eff'] for r in all_results 
                        if r['diff'] == method and r['pmf'] != 'combined']
        if method_peffs:
            mean_p = np.mean(method_peffs)
            std_p = np.std(method_peffs) if len(method_peffs) > 1 else 0
            log(f"  {method:10s}: P_eff = {mean_p:.4e} +/- {std_p:.4e} cm/s "
                f"(n={len(method_peffs)} replicas)")
    
    # =========================================================================
    # 5. PHYSICAL SANITY CHECKS
    # =========================================================================
    log("\n" + "=" * 70)
    log("  SECTION 5: PHYSICAL SANITY CHECKS")
    log("=" * 70)
    
    log("\n  Reference D_water values:")
    log("    TIP3P self-diffusion at 310K: ~5.5e-5 cm^2/s")
    log("    CNFD in water (Stokes-Einstein, r~0.4nm): ~5e-6 cm^2/s")
    log("")
    
    for diff_name, (z_d, d_d) in sorted(diff_sources.items()):
        d_water = np.mean(d_d[z_d > 4.0]) if np.any(z_d > 4.0) else np.nan
        log(f"    {diff_name:10s} D_water = {d_water:.4e} cm^2/s")
        
        if d_water < 1e-6:
            log(f"    *** WARNING: {diff_name} D_water << expected for CNFD in water")
            log(f"    *** This suggests methodological issues with the D(z) calculation")
        elif d_water > 1e-4:
            log(f"    *** WARNING: {diff_name} D_water >> expected for CNFD in water")
    
    log("\n  Reference P_eff values (literature):")
    log("    High permeability (BCS I):  > 2e-5 cm/s (Caco-2)")
    log("    Testosterone (Caco-2):        ~1.2e-4 cm/s")
    log("    Verapamil (Caco-2):           ~2.3e-4 cm/s")
    log("    Water through DPPC:           ~1e-2 cm/s (Marrink 1994)")
    log("    Small gas (O2) through DPPC:  ~1e+1 cm/s")
    
    # =========================================================================
    # 6. SAVE RESULTS
    # =========================================================================
    outfile = 'peff_results.txt'
    with open(outfile, 'w') as f:
        f.write('\n'.join(output_lines))
    
    log(f"\n  Results saved to: {outfile}")
    log("=" * 70)
    log("  DONE")
    log("=" * 70)

