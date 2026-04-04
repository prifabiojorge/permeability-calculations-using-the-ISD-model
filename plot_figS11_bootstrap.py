#!/usr/bin/env python3
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
import numpy as np
import matplotlib.pyplot as plt

def load_bsprofs(filename):
    """
    Parses a combined bootstrap profile XVG file where each block of data
    (& separated) corresponds to one bootstrap sample.
    Returns:
        z (1D array), profiles (2D array, shape = [n_samples, n_z])
    """
    profiles = []
    current_z = []
    current_f = []
    z_saved = False
    
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('#') or line.startswith('@'):
                continue
            
            line = line.strip()
            if line == '&':
                if len(current_z) > 0:
                    profiles.append(current_f)
                    if not z_saved:
                        z_grid = np.array(current_z)
                        z_saved = True
                    current_z = []
                    current_f = []
                continue
            
            try:
                parts = line.split()
                if len(parts) >= 2:
                    current_z.append(float(parts[0]))
                    current_f.append(float(parts[1]))
            except ValueError:
                pass
                
    # Add last block if not empty and no trailing &
    if len(current_f) > 0:
        profiles.append(current_f)

    if not profiles:
        raise ValueError("No bootstrap profiles found in file.")
        
    z = np.array(current_z) if 'z_saved' not in locals() else z_grid
    
    # Pad or trim profiles to make matrix uniform just in case
    min_len = min(len(p) for p in profiles)
    z = z[:min_len]
    prof_arr = np.array([p[:min_len] for p in profiles])
    
    return z, prof_arr

def plot_bootstrap_ci(z, profiles, output_file='Figure_S11_Bootstrap.png'):
    # Normalize bulk water to 0 for all profiles
    bulk_mask = z > 3.5
    if np.any(bulk_mask):
        for i in range(len(profiles)):
            profiles[i] -= np.mean(profiles[i][bulk_mask])
            
    mean_pmf = np.mean(profiles, axis=0)
    std_pmf = np.std(profiles, axis=0)
    
    ci_lower = np.percentile(profiles, 2.5, axis=0)
    ci_upper = np.percentile(profiles, 97.5, axis=0)

    fig, ax = plt.subplots(figsize=(10, 6))

    # Plot all individual bootstrap profiles with low opacity
    for p in profiles:
        ax.plot(z, p, color='gray', alpha=0.1, linewidth=0.5)

    # Plot 95% CI envelope
    ax.fill_between(z, ci_lower, ci_upper, color='red', alpha=0.3, label='95% Confidence Interval')
    
    # Plot Mean
    ax.plot(z, mean_pmf, color='black', linewidth=2.5, label='Mean PMF (n=50)')

    ax.set_xlabel('Reaction coordinate z (nm)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Potential of Mean Force (kJ/mol)', fontsize=14, fontweight='bold')
    ax.set_title('Bootstrap Resampling Analysis (95% CI)', fontsize=16, fontweight='bold', pad=15)
    
    ax.axhline(y=0, color='k', linestyle=':', alpha=0.3, linewidth=1)
    
    # Max error calculation for textbox
    max_ci_width = np.max((ci_upper - ci_lower) / 2)
    stats_text = f"Sample size (n) = {len(profiles)}\nMax 95% CI half-width = {max_ci_width:.2f} kJ/mol"
    
    ax.text(0.05, 0.95, stats_text, transform=ax.transAxes,
           verticalalignment='top', fontsize=12,
           bbox=dict(boxstyle='round,pad=0.5', facecolor='white', alpha=0.9, edgecolor='black'))

    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(loc='lower right', fontsize=12)
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    print(f"✓ Figure saved: {output_file}")
    plt.close()

if __name__ == '__main__':
    z, profs = load_bsprofs('bsProfs.xvg')
    print(f"Loaded {len(profs)} bootstrap profiles.")
    plot_bootstrap_ci(z, profs)
