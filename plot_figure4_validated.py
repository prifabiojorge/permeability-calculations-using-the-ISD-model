import numpy as np
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from scipy.interpolate import interp1d
import os

# CONSTANTS
k_B = 0.008314      # kJ/(mol·K)
T = 310.15           # K
beta = 1.0 / (k_B * T)  # mol/kJ

def parse_xvg(filename):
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
    pmf_files = ['pmf_replica1.xvg', 'pmf_replica2.xvg', 'pmf_replica3.xvg']
    pmf_data = []
    for f in pmf_files:
        if os.path.exists(f):
            d = parse_xvg(f)
            pmf_data.append(d)
    
    if len(pmf_data) < 1:
        raise FileNotFoundError("No PMF data found!")
    
    z_common = pmf_data[0][:, 0]
    pmf_all = np.zeros((len(pmf_data), len(z_common)))
    for i, d in enumerate(pmf_data):
        if np.allclose(d[:, 0], z_common):
            pmf_all[i] = d[:, 1]
        else:
            f_interp = interp1d(d[:, 0], d[:, 1], kind='cubic', bounds_error=False, fill_value='extrapolate')
            pmf_all[i] = f_interp(z_common)
    
    pmf_mean = np.mean(pmf_all, axis=0)
    bulk_mask = z_common > 3.5
    if bulk_mask.sum() > 0:
        pmf_mean -= np.mean(pmf_mean[bulk_mask])
    return z_common, pmf_mean

def load_diffusion_profile(filename='diffusion_profile.dat'):
    data = []
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#'): continue
            try:
                values = [float(x) for x in line.split()]
                data.append(values)
            except ValueError:
                continue
    d = np.array(data)
    z = d[:, 0]
    D_mean = d[:, 1] * 1e-5
    return z, D_mean

def calculate_integrand(z_pmf, pmf_mean, z_D, D_mean):
    log_D_interp = interp1d(z_D, np.log10(D_mean), kind='cubic',
                             fill_value=(np.log10(D_mean[0]), np.log10(D_mean[-1])),
                             bounds_error=False)
    D_interp = 10.0 ** log_D_interp(z_pmf)
    D_safe = np.maximum(D_interp, 1e-20)
    integrand = np.exp(beta * pmf_mean) / D_safe
    return integrand

def plot_figure4(z, integrand, output='4 - Figure4_Peff_Benchmarking_Validated.png'):
    fig = plt.figure(figsize=(14, 6))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.3, 1.0], wspace=0.25)
    ax_a = fig.add_subplot(gs[0])
    ax_b = fig.add_subplot(gs[1])
    
    c_core   = '#C0392B'
    c_acyl   = '#E67E22'
    c_head   = '#F1C40F'
    c_water  = '#3498DB'
    c_cnfd   = '#E74C3C'
    c_exp    = '#2980B9'
    c_line   = '#1A2530'
    
    # ----------------------------------------------------
    # PANEL A: Integrand
    # ----------------------------------------------------
    ax_a.fill_between(z, integrand, alpha=0.12, color=c_line)
    ax_a.plot(z, integrand, color=c_line, linewidth=2.2, zorder=5)
    
    region_colors = [
        ('Core\n(82%)', 0.0, 0.5, c_core, 0.18),
        ('Acyl\n(11%)', 0.5, 1.5, c_acyl, 0.12),
        ('Headgroup\n(5%)', 1.5, 2.5, c_head, 0.12),
        ('Water\n(1%)', 2.5, 3.5, c_water, 0.12),
    ]
    
    for name, z_lo, z_hi, color, alpha in region_colors:
        ax_a.axvspan(z_lo, z_hi, alpha=alpha, color=color, zorder=0)
        z_mid = (z_lo + z_hi) / 2
        ax_a.text(z_mid, 0.95, name,
                  transform=ax_a.get_xaxis_transform(),
                  ha='center', va='top', fontsize=11, fontweight='bold',
                  color=color, zorder=20,
                  bbox=dict(boxstyle='round,pad=0.2', facecolor='white',
                           edgecolor=color, alpha=0.85, linewidth=0.8))
        
    ax_a.set_xlabel('Reaction Coordinate z (nm)', fontsize=13, fontweight='bold')
    ax_a.set_ylabel(r'$e^{\beta F(z)}\,/\,D_\perp(z)$  (s/cm²)', fontsize=13, fontweight='bold')
    ax_a.set_xlim(0, 3.6)
    ax_a.set_yscale('log')
    ax_a.grid(alpha=0.15, linestyle='--')
    ax_a.tick_params(labelsize=11)
    ax_a.text(-0.05, 1.05, 'A', transform=ax_a.transAxes, fontsize=18,
              fontweight='bold', va='bottom', ha='right',
              bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='black', linewidth=1.5))
              
    # ----------------------------------------------------
    # PANEL B: Benchmarking
    # ----------------------------------------------------
    compounds = [
        ('CNFD estimated\n(ISD model limit)', 0.1, 'cnfd_range'), 
        ('Testosterone\n(Caco-2)', 0.52, 'exp'),
        ('Verapamil\n(Caco-2)', 0.38, 'exp'),
        ('Codeine\n(Caco-2)', 0.21, 'exp')
    ]
    names = [c[0] for c in compounds]
    values = [c[1] for c in compounds]
    types = [c[2] for c in compounds]
    
    y_pos = np.arange(len(names))
    
    for i, (name, val, t) in enumerate(zip(names, values, types)):
        if t == 'cnfd_range':
            # Bar representing upper bound from ISD correlation
            ax_b.barh(i, 0, height=0.55, color='white', edgecolor=c_cnfd, hatch='////', linewidth=1.5, alpha=0.8, xerr=None, zorder=5)
            # Draw line for range 0.1 to 10
            ax_b.plot([0.1, 10], [i, i], color=c_cnfd, linewidth=3.5, zorder=10)
            ax_b.scatter([0.1, 10], [i, i], color=c_cnfd, marker='|', s=150, zorder=11, linewidth=2.5)
            # Annotate
            ax_b.text(5.0, i - 0.3, r"Estimated $10^{-5}$ to $10^{-3}$ cm/s", color=c_cnfd, fontsize=11, ha='center', fontweight='bold')
        else:
            ax_b.barh(i, val, height=0.55, color=c_exp, alpha=0.85, edgecolor='black', linewidth=1.2, zorder=5)
            ax_b.text(val + 0.15, i, f"{val:.2f}", va='center', fontsize=11, fontweight='bold')
            
    ax_b.set_yticks(y_pos)
    ax_b.set_yticklabels(names, fontsize=12, fontweight='bold')
    ax_b.set_xlabel(r'$P_{app}$ ($\times 10^{-4}$ cm/s)', fontsize=13, fontweight='bold')
    ax_b.tick_params(labelsize=11)
    ax_b.grid(axis='x', alpha=0.15, linestyle='--')
    ax_b.invert_yaxis()
    ax_b.set_xlim(0, 10.5)

    legend_elements = [
        Patch(facecolor='white', edgecolor=c_cnfd, hatch='////', label='CNFD (Expected Papp range)'),
        Patch(facecolor=c_exp, edgecolor='black', label='Experimental Benchmarks'),
    ]
    ax_b.legend(handles=legend_elements, loc='lower right', fontsize=11,
                frameon=True, shadow=True, fancybox=True)
                
    ax_b.text(-0.05, 1.05, 'B', transform=ax_b.transAxes, fontsize=18,
              fontweight='bold', va='bottom', ha='right',
              bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='black', linewidth=1.5))
              
    plt.tight_layout()
    plt.savefig(output, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"✓ Figure saved: {output}")
    plt.close()

if __name__ == '__main__':
    print("Loading data...")
    z_pmf, pmf_mean = load_pmf()
    z_D, D_mean = load_diffusion_profile()
    
    print("Calculating integrand...")
    integrand = calculate_integrand(z_pmf, pmf_mean, z_D, D_mean)
    
    print("Plotting figure...")
    plot_figure4(z_pmf, integrand)
    print("Done!")
