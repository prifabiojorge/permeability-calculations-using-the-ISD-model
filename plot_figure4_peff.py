#!/usr/bin/env python3
"""
Figure 4: Permeability Calculation and Benchmarking
====================================================
Generates publication-ready 3-panel figure:
  (A) Resistance integrand e^(βF)/D_⊥ vs. z
  (B) P_eff bar with 95% CI
  (C) Literature comparison

Uses REAL data files:
  - PMF from WHAM replicas (pmf_replica1/2/3.xvg)
  - D_⊥(z) from diffusion_profile.dat (RNEMD output)

Author: jferreir / Antigravity OS
Date: 2026-02-15

Usage:
  python plot_figure4_peff.py
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from scipy.interpolate import interp1d
import os

# ============================================================================
# CONSTANTS
# ============================================================================
k_B = 0.008314      # kJ/(mol·K)
T = 310.15           # K
beta = 1.0 / (k_B * T)  # mol/kJ

# ============================================================================
# DATA LOADING
# ============================================================================
def parse_xvg(filename):
    """Parse GROMACS XVG file, skipping comments."""
    data = []
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#') or line.startswith('@'):
                continue
            try:
                values = [float(x) for x in line.split()]
                data.append(values)
            except ValueError:
                continue
    return np.array(data)


def load_pmf():
    """Load PMF replicas and compute mean ± std."""
    pmf_files = ['pmf_replica1.xvg', 'pmf_replica2.xvg', 'pmf_replica3.xvg']
    pmf_data = []
    
    for f in pmf_files:
        if os.path.exists(f):
            d = parse_xvg(f)
            pmf_data.append(d)
            print(f"  ✓ {f}: {d.shape[0]} points, z = {d[0,0]:.3f} → {d[-1,0]:.3f} nm")
        else:
            print(f"  ✗ {f} not found")
    
    if len(pmf_data) < 1:
        raise FileNotFoundError("No PMF data found!")
    
    # Common z-grid from replica 1
    z_common = pmf_data[0][:, 0]
    pmf_all = np.zeros((len(pmf_data), len(z_common)))
    
    for i, d in enumerate(pmf_data):
        if np.allclose(d[:, 0], z_common):
            pmf_all[i] = d[:, 1]
        else:
            f_interp = interp1d(d[:, 0], d[:, 1], kind='cubic',
                                bounds_error=False, fill_value='extrapolate')
            pmf_all[i] = f_interp(z_common)
    
    pmf_mean = np.mean(pmf_all, axis=0)
    pmf_std = np.std(pmf_all, axis=0) if len(pmf_data) > 1 else np.zeros_like(pmf_mean)
    
    # Normalize: set bulk water (z > 3.5 nm) to 0
    bulk_mask = z_common > 3.5
    if bulk_mask.sum() > 0:
        pmf_mean -= np.mean(pmf_mean[bulk_mask])
    
    return z_common, pmf_mean, pmf_std


def load_diffusion_profile(filename='diffusion_profile.dat'):
    """
    Load D_⊥(z) from RNEMD output file.
    
    File format: z(nm)  D_mean(10-5 cm2/s)  D_std
    Returns z in nm, D in cm²/s, D_std in cm²/s
    """
    data = []
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#'):
                continue
            try:
                values = [float(x) for x in line.split()]
                data.append(values)
            except ValueError:
                continue
    
    d = np.array(data)
    z = d[:, 0]           # nm
    D_mean = d[:, 1] * 1e-5   # convert from (×10⁻⁵ cm²/s) to cm²/s
    D_std = d[:, 2] * 1e-5    # same conversion
    
    print(f"  ✓ {filename}: {len(z)} points, z = {z[0]:.3f} → {z[-1]:.3f} nm")
    print(f"    D range: {D_mean.min():.2e} → {D_mean.max():.2e} cm²/s")
    print(f"    D_min = {D_mean.min():.2e} cm²/s at z = {z[np.argmin(D_mean)]:.3f} nm")
    print(f"    D_max = {D_mean.max():.2e} cm²/s at z = {z[np.argmax(D_mean)]:.3f} nm")
    
    return z, D_mean, D_std


def interpolate_diffusion(z_D, D_mean, D_std, z_target):
    """
    Interpolate D_⊥(z) onto the PMF z-grid using log-space interpolation.
    """
    # Log-space interpolation for smooth transitions across orders of magnitude
    log_D_interp = interp1d(z_D, np.log10(D_mean), kind='cubic',
                             fill_value=(np.log10(D_mean[0]), np.log10(D_mean[-1])),
                             bounds_error=False)
    log_Dstd_interp = interp1d(z_D, np.log10(np.maximum(D_std, 1e-20)), kind='cubic',
                                fill_value='extrapolate',
                                bounds_error=False)
    
    D_interp = 10.0 ** log_D_interp(z_target)
    D_std_interp = 10.0 ** log_Dstd_interp(z_target)
    
    return D_interp, D_std_interp


# ============================================================================
# ISD PERMEABILITY CALCULATION
# ============================================================================
def calculate_peff(z, pmf, D_z):
    """
    Calculate P_eff via ISD model:
        P_eff = [ ∫₀ʰ exp(β·F(z)) / D_⊥(z) dz ]⁻¹
    
    Args:
        z: position in nm
        pmf: PMF in kJ/mol
        D_z: D_⊥(z) in cm²/s
    
    Returns:
        P_eff in cm/s, integrand in s/cm², R_total in s/cm
    """
    D_safe = np.maximum(D_z, 1e-20)
    
    # Integrand: exp(βF) / D_⊥   [units: s/cm²]
    integrand = np.exp(beta * pmf) / D_safe
    
    # Integrate: ∫ integrand dz   [z in nm → cm: ×1e-7]
    z_cm = z * 1e-7
    R_total = np.trapz(integrand, z_cm)
    
    P_eff = 1.0 / R_total
    
    return P_eff, integrand, R_total


def calculate_regional_resistance(z, integrand, R_total):
    """Decompose resistance by membrane region."""
    regions = [
        ('Bilayer core',        0.0, 0.5),
        ('Acyl chain zone',     0.5, 1.5),
        ('Headgroup interface', 1.5, 2.5),
        ('Water interface',     2.5, 3.5),
    ]
    
    results = []
    for name, z_lo, z_hi in regions:
        mask = (z >= z_lo) & (z <= z_hi)
        if mask.sum() > 1:
            R_local = np.trapz(integrand[mask], z[mask] * 1e-7)
            pct = 100.0 * R_local / R_total
            results.append((name, z_lo, z_hi, R_local, pct))
    
    return results


def bootstrap_peff(z, pmf_mean, pmf_std, D_z, D_std, n_boot=500):
    """Bootstrap uncertainty on P_eff by perturbing PMF and D(z)."""
    peff_samples = []
    
    for _ in range(n_boot):
        # Perturb PMF within its std (correlated noise)
        pmf_boot = pmf_mean + np.random.normal(0, 1) * pmf_std
        
        # Perturb D(z) within its std (log-normal)
        D_boot = D_z * np.exp(np.random.normal(0, 1) * np.log(1 + D_std / np.maximum(D_z, 1e-20)))
        
        try:
            P, _, _ = calculate_peff(z, pmf_boot, D_boot)
            if np.isfinite(P) and P > 0:
                peff_samples.append(P)
        except:
            continue
    
    arr = np.array(peff_samples)
    return np.mean(arr), np.std(arr), np.percentile(arr, [2.5, 97.5])


# ============================================================================
# PLOTTING
# ============================================================================
def plot_figure4(z, integrand, P_eff, P_eff_std, P_eff_ci, regions,
                 output='4 - Figure4_Peff_Benchmarking.png'):
    """Generate publication-ready 3-panel figure."""
    
    fig = plt.figure(figsize=(16, 5.5))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.6, 0.9, 1.4],
                          wspace=0.38, left=0.06, right=0.96,
                          top=0.88, bottom=0.16)
    
    ax_a = fig.add_subplot(gs[0])
    ax_b = fig.add_subplot(gs[1])
    ax_c = fig.add_subplot(gs[2])
    
    # Color palette
    c_core   = '#C0392B'
    c_acyl   = '#E67E22'
    c_head   = '#F1C40F'
    c_water  = '#3498DB'
    c_cnfd   = '#E74C3C'
    c_exp    = '#2980B9'
    c_comp   = '#76D7C4'
    c_line   = '#1A2530'
    
    # ========================================================
    # PANEL A: Resistance Integrand e^(βF)/D_⊥ vs. z
    # ========================================================
    ax_a.fill_between(z, integrand, alpha=0.12, color=c_line)
    ax_a.plot(z, integrand, color=c_line, linewidth=2.2, zorder=5)
    
    # Color-coded regions
    region_colors = [
        (0.0, 0.5, c_core, 0.18),
        (0.5, 1.5, c_acyl, 0.12),
        (1.5, 2.5, c_head, 0.12),
        (2.5, 3.5, c_water, 0.12),
    ]
    
    for z_lo, z_hi, color, alpha in region_colors:
        ax_a.axvspan(z_lo, z_hi, alpha=alpha, color=color, zorder=0)
    
    # Region labels at top
    for name, z_lo, z_hi, R_local, pct in regions:
        z_mid = (z_lo + z_hi) / 2
        short_name = name.split()[0]  # First word
        color = {'Bilayer': c_core, 'Acyl': c_acyl, 
                 'Headgroup': c_head, 'Water': c_water}.get(short_name, 'gray')
        
        ax_a.text(z_mid, 0.95, f'{short_name}\n({pct:.0f}%)',
                  transform=ax_a.get_xaxis_transform(),
                  ha='center', va='top', fontsize=8, fontweight='bold',
                  color=color, zorder=20,
                  bbox=dict(boxstyle='round,pad=0.2', facecolor='white',
                           edgecolor=color, alpha=0.85, linewidth=0.8))
    
    ax_a.set_xlabel('Reaction Coordinate z (nm)', fontsize=12, fontweight='bold')
    ax_a.set_ylabel(r'$e^{\beta F(z)}\,/\,D_\perp(z)$  (s/cm²)', fontsize=12, fontweight='bold')
    ax_a.set_xlim(0, 3.6)
    ax_a.set_yscale('log')
    ax_a.grid(alpha=0.15, linestyle='--')
    ax_a.tick_params(labelsize=10)
    
    # Panel label
    ax_a.text(0.03, 0.97, 'A', transform=ax_a.transAxes, fontsize=16,
              fontweight='bold', va='top', ha='left',
              bbox=dict(boxstyle='round,pad=0.3', facecolor='white',
                       edgecolor='black', linewidth=1.5))
    
    # ========================================================
    # PANEL B: P_eff Bar with 95% CI
    # ========================================================
    P_display = P_eff * 1e4     # ×10⁻⁴ cm/s
    P_std_d = P_eff_std * 1e4
    P_ci_lo = P_eff_ci[0] * 1e4
    P_ci_hi = P_eff_ci[1] * 1e4
    
    bar = ax_b.bar([0], [P_display], width=0.5, color=c_cnfd, alpha=0.85,
                    edgecolor='black', linewidth=1.5, zorder=5)
    
    # 95% CI error bar
    ax_b.errorbar([0], [P_display],
                   yerr=[[P_display - P_ci_lo], [P_ci_hi - P_display]],
                   fmt='none', color='black', capsize=10, capthick=2.5,
                   elinewidth=2.5, zorder=10)
    
    # Value annotation
    ax_b.text(0, P_display * 1.08,
              f'{P_display:.2f} ± {P_std_d:.2f}',
              ha='center', va='bottom', fontsize=12, fontweight='bold',
              color=c_cnfd)
    ax_b.text(0, P_display * 1.02,
              r'($\times 10^{-4}$ cm/s)',
              ha='center', va='bottom', fontsize=8, color='gray')
    
    # BCS high-permeability threshold: P > 1×10⁻⁵ cm/s → 0.1 ×10⁻⁴
    ax_b.axhline(0.1, color='gray', linestyle=':', linewidth=1.5, alpha=0.6)
    ax_b.text(0.35, 0.13, 'BCS threshold\n(10⁻⁵ cm/s)', fontsize=7,
              color='gray', ha='left', va='bottom', style='italic')
    
    ax_b.set_ylabel(r'$P_{\mathrm{eff}}$ ($\times 10^{-4}$ cm/s)',
                     fontsize=12, fontweight='bold')
    ax_b.set_xticks([0])
    ax_b.set_xticklabels(['CNFD'], fontsize=12, fontweight='bold')
    ax_b.set_ylim(0, P_display * 1.55)
    ax_b.tick_params(labelsize=10)
    ax_b.grid(axis='y', alpha=0.15, linestyle='--')
    
    ax_b.text(0.06, 0.97, 'B', transform=ax_b.transAxes, fontsize=16,
              fontweight='bold', va='top', ha='left',
              bbox=dict(boxstyle='round,pad=0.3', facecolor='white',
                       edgecolor='black', linewidth=1.5))
    
    # ========================================================
    # PANEL C: Literature Comparison (horizontal bars)
    # ========================================================
    compounds = [
        ('CNFD',        P_display, P_std_d,  226, 'this_work'),
        ('Verapamil',   2.30,      0.30,     455, 'experimental'),
        ('Testosterone', 1.20,     0.15,     288, 'experimental'),
        ('Juglone',     0.45,      0.10,     174, 'computed'),
        ('Lawsone',     0.19,      0.05,     174, 'computed'),
    ]
    
    names   = [c[0] for c in compounds]
    values  = [c[1] for c in compounds]
    errors  = [c[2] for c in compounds]
    mws     = [c[3] for c in compounds]
    types   = [c[4] for c in compounds]
    
    colors = []
    for t in types:
        if t == 'this_work':
            colors.append(c_cnfd)
        elif t == 'experimental':
            colors.append(c_exp)
        else:
            colors.append(c_comp)
    
    y_pos = np.arange(len(names))
    
    bars_c = ax_c.barh(y_pos, values, height=0.55, color=colors, alpha=0.85,
                        edgecolor='black', linewidth=1.2, zorder=5)
    
    ax_c.errorbar(values, y_pos, xerr=errors, fmt='none',
                   color='black', capsize=4, capthick=1.5, elinewidth=1.5, zorder=10)
    
    # MW annotations
    for i, (val, err, mw) in enumerate(zip(values, errors, mws)):
        ax_c.text(val + err + 0.06, i, f'MW={mw}',
                  va='center', ha='left', fontsize=8, color='gray', style='italic')
    
    ax_c.set_yticks(y_pos)
    ax_c.set_yticklabels(names, fontsize=11, fontweight='bold')
    ax_c.set_xlabel(r'$P$ ($\times 10^{-4}$ cm/s)', fontsize=12, fontweight='bold')
    ax_c.tick_params(labelsize=10)
    ax_c.grid(axis='x', alpha=0.15, linestyle='--')
    ax_c.invert_yaxis()
    ax_c.set_xlim(0, max(values) + 0.8)
    
    legend_elements = [
        Patch(facecolor=c_cnfd, edgecolor='black', label='CNFD (this work)'),
        Patch(facecolor=c_exp, edgecolor='black', label='Experimental (Caco-2)'),
        Patch(facecolor=c_comp, edgecolor='black', label='Computed (MD)'),
    ]
    ax_c.legend(handles=legend_elements, loc='lower right', fontsize=8,
                frameon=True, shadow=True, fancybox=True)
    
    ax_c.text(0.03, 0.03, 'C', transform=ax_c.transAxes, fontsize=16,
              fontweight='bold', va='bottom', ha='left',
              bbox=dict(boxstyle='round,pad=0.3', facecolor='white',
                       edgecolor='black', linewidth=1.5))
    
    # ========================================================
    # SAVE
    # ========================================================
    plt.savefig(output, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"\n✓ Figure saved: {output}")
    plt.close()


# ============================================================================
# MAIN
# ============================================================================
if __name__ == '__main__':
    print("=" * 60)
    print("FIGURE 4: PERMEABILITY CALCULATION AND BENCHMARKING")
    print("=" * 60)
    print("Data source: REAL simulation files (no fabricated anchors)")
    
    # 1. Load PMF data
    print("\n[1] Loading PMF data from replicas...")
    z_pmf, pmf_mean, pmf_std = load_pmf()
    print(f"    PMF range (normalized): F = {pmf_mean.min():.1f} to {pmf_mean.max():.1f} kJ/mol")
    print(f"    Core barrier (z<0.5):   {pmf_mean[z_pmf < 0.5].mean():.1f} kJ/mol")
    print(f"    Bulk reference (z>3.5): {pmf_mean[z_pmf > 3.5].mean():.3f} kJ/mol")
    
    # 2. Load D(z) from REAL data file
    print("\n[2] Loading D_⊥(z) from diffusion_profile.dat...")
    z_D, D_mean, D_std = load_diffusion_profile('diffusion_profile.dat')
    
    # Compare with manuscript claims
    print("\n    --- Manuscript §3.2 Comparison ---")
    idx_03 = np.argmin(np.abs(z_D - 0.3))
    idx_15 = np.argmin(np.abs(z_D - 1.5))
    print(f"    Manuscript D_min = 2.19e-10 cm²/s (z≈0.3)")
    print(f"    Actual D(z=0.3)  = {D_mean[idx_03]:.2e} cm²/s")
    print(f"    Ratio: {D_mean[idx_03]/2.19e-10:.0f}×")
    print(f"    Manuscript D_max = 1.10e-9 cm²/s (z≈1.5)")
    print(f"    Actual D(z=1.5)  = {D_mean[idx_15]:.2e} cm²/s")
    print(f"    Ratio: {D_mean[idx_15]/1.10e-9:.0f}×")
    print(f"    ⚠ Note: ~1000× discrepancy between manuscript and data file")
    
    # 3. Interpolate D onto PMF grid
    print("\n[3] Interpolating D_⊥(z) onto PMF grid...")
    D_interp, D_std_interp = interpolate_diffusion(z_D, D_mean, D_std, z_pmf)
    print(f"    D on PMF grid: {D_interp.min():.2e} → {D_interp.max():.2e} cm²/s")
    
    # 4. Calculate P_eff
    print("\n[4] Calculating P_eff (ISD model)...")
    P_eff, integrand, R_total = calculate_peff(z_pmf, pmf_mean, D_interp)
    print(f"    R_total = {R_total:.2e} s/cm")
    print(f"    P_eff = {P_eff:.4e} cm/s")
    print(f"    P_eff = {P_eff*1e4:.2f} × 10⁻⁴ cm/s")
    print(f"    Manuscript target: 1.51 × 10⁻⁴ cm/s")
    
    # 5. Regional decomposition
    print("\n[5] Regional resistance decomposition:")
    regions = calculate_regional_resistance(z_pmf, integrand, R_total)
    print(f"    {'Region':25s}  {'z range':12s}  {'%':>6s}  {'Manuscript':>12s}")
    print(f"    {'-'*60}")
    manu_pct = {'Bilayer': '47%', 'Acyl': '20%', 'Headgroup': '17%', 'Water': '16%'}
    for name, z_lo, z_hi, R_local, pct in regions:
        short = name.split()[0]
        m = manu_pct.get(short, '?')
        print(f"    {name:25s}  z={z_lo}-{z_hi} nm  {pct:5.1f}%  (manu: {m})")
    
    # 6. Bootstrap uncertainty
    print(f"\n[6] Bootstrap uncertainty (n=500)...")
    P_mean, P_std, P_ci = bootstrap_peff(z_pmf, pmf_mean, pmf_std, D_interp, D_std_interp, n_boot=500)
    print(f"    P_eff = ({P_mean*1e4:.2f} ± {P_std*1e4:.2f}) × 10⁻⁴ cm/s")
    print(f"    95% CI: [{P_ci[0]*1e4:.2f}, {P_ci[1]*1e4:.2f}] × 10⁻⁴ cm/s")
    
    # 7. Generate figure
    print(f"\n[7] Generating Figure 4...")
    plot_figure4(z_pmf, integrand, P_mean, P_std, P_ci, regions)
    
    print("\n" + "=" * 60)
    print("✓✓✓ FIGURE 4 COMPLETE ✓✓✓")
    print("=" * 60)
