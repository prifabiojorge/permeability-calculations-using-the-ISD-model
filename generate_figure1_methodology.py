#!/usr/bin/env python3
# Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil
"""
FIGURE 1 - Sistema e Metodologia (Manuscrito CNFD) - VERSÃO LIMPA
==================================================================
Author: jferreir / Antigravity OS
Date: 2026-02-02 (Revision 2 - Publication Quality)

Purpose:
    Generate high-quality Figure 1 for international journal submission.
    Clean layout, no overlapping text, maximum readability.

Output:
    - Figure1_System_Methodology_v2.png (600 DPI)
    - Figure1_System_Methodology_v2.pdf (vector)
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon
from matplotlib.gridspec import GridSpec
import numpy as np

# ============================================================================
# PUBLICATION-QUALITY CONFIGURATION
# ============================================================================
DPI = 600
FIGURE_WIDTH_MM = 170  # Double column (Nature/Science standard)
FIGURE_WIDTH_INCH = FIGURE_WIDTH_MM / 25.4
FIGURE_HEIGHT_INCH = FIGURE_WIDTH_INCH * 1.3  # Taller for better spacing

# Professional color palette (Nature-style)
COLOR_CNFD = '#D62828'      # Deep red
COLOR_LIPID = '#003049'     # Navy blue
COLOR_WATER = '#90E0EF'     # Light blue
COLOR_MEMBRANE = '#F77F00'  # Orange
COLOR_ARROW = '#2A9D8F'     # Teal
COLOR_HIGHLIGHT = '#FCBF49' # Gold

# Typography (readable at journal print size)
FONT_PANEL = 14  # Panel labels (A, B, C, D)
FONT_TITLE = 11  # Subplot titles
FONT_TEXT = 9    # Main text
FONT_SMALL = 7   # Small annotations

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = FONT_TEXT
plt.rcParams['axes.linewidth'] = 1.0

# ============================================================================
# PANEL A: CNFD STRUCTURE (CLEAN SCHEMATIC)
# ============================================================================

def draw_panel_a(ax):
    """Clean schematic of CNFD molecule."""
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Panel label
    ax.text(0.5, 9.5, 'A', fontsize=FONT_PANEL, fontweight='bold',
            bbox=dict(boxstyle='circle', facecolor='white', edgecolor='black', linewidth=2))
    
    # Title - CLEAR spacing
    ax.text(5, 9, 'CNFD Structure', fontsize=FONT_TITLE, 
            fontweight='bold', ha='center')
    
    # Naphthalene core (two fused rings)
    hex1 = mpatches.RegularPolygon((3, 5), 6, radius=1.2, 
                                    facecolor=COLOR_LIPID, edgecolor='black', linewidth=2.5)
    hex2 = mpatches.RegularPolygon((4.8, 5), 6, radius=1.2, 
                                    facecolor=COLOR_LIPID, edgecolor='black', linewidth=2.5)
    ax.add_patch(hex1)
    ax.add_patch(hex2)
    
    # Quinone oxygens (red circles)
    ax.plot(2, 6.3, 'o', color=COLOR_CNFD, markersize=15, markeredgecolor='black', markeredgewidth=2)
    ax.plot(5.8, 6.3, 'o', color=COLOR_CNFD, markersize=15, markeredgecolor='black', markeredgewidth=2)
    ax.text(2, 7.3, 'O', fontsize=FONT_TITLE, ha='center', fontweight='bold')
    ax.text(5.8, 7.3, 'O', fontsize=FONT_TITLE, ha='center', fontweight='bold')
    
    # Furan ring (orange)
    furan = mpatches.Circle((7.2, 4.5), 0.7, facecolor=COLOR_MEMBRANE, 
                             edgecolor='black', linewidth=2, alpha=0.8)
    ax.add_patch(furan)
    ax.text(7.2, 4.5, 'O', fontsize=FONT_TEXT, ha='center', va='center', fontweight='bold')
    
    # Dioxole ring (light blue)
    dioxole = mpatches.Ellipse((3.9, 2.8), width=1.2, height=0.9,
                                facecolor=COLOR_WATER, edgecolor='black', linewidth=2)
    ax.add_patch(dioxole)
    ax.text(3.9, 2.8, 'OCO', fontsize=FONT_SMALL, ha='center', va='center', fontweight='bold')
    
    # Chemical formula - CLEAR position
    ax.text(5, 1.2, r'$\mathbf{C_{16}H_8O_5}$', fontsize=FONT_TITLE, ha='center',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow', 
                      edgecolor='black', linewidth=1.5))


# ============================================================================
# PANEL B: SYSTEM OVERVIEW (SIMPLIFIED)
# ============================================================================

def draw_panel_b(ax):
    """Clean bilayer system schematic."""
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Panel label
    ax.text(0.5, 9.5, 'B', fontsize=FONT_PANEL, fontweight='bold',
            bbox=dict(boxstyle='circle', facecolor='white', edgecolor='black', linewidth=2))
    
    # Title
    ax.text(5, 9, 'Membrane System', fontsize=FONT_TITLE, 
            fontweight='bold', ha='center')
    
    # Water layers (top and bottom) - lighter color
    ax.fill_between([0, 10], 7.5, 8.5, color=COLOR_WATER, alpha=0.4, zorder=1)
    ax.fill_between([0, 10], 1.5, 2.5, color=COLOR_WATER, alpha=0.4, zorder=1)
    ax.text(1, 8, 'Water', fontsize=FONT_TEXT, fontweight='bold')
    ax.text(1, 2, 'Water', fontsize=FONT_TEXT, fontweight='bold')
    
    # Membrane core (hydrophobic)
    ax.fill_between([0, 10], 4.5, 5.5, color=COLOR_MEMBRANE, alpha=0.6, zorder=2)
    ax.text(5, 5, 'Hydrophobic\nCore', fontsize=FONT_TEXT, ha='center', 
            va='center', fontweight='bold', color='white')
    
    # Headgroups (interfaces)
    ax.fill_between([0, 10], 5.5, 7.5, color=COLOR_LIPID, alpha=0.3, zorder=1, 
                     edgecolor='black', linewidth=1.5)
    ax.fill_between([0, 10], 2.5, 4.5, color=COLOR_LIPID, alpha=0.3, zorder=1,
                     edgecolor='black', linewidth=1.5)
    
    # Representative lipids (simplified, no clutter)
    for x in [1.5, 3.5, 5.5, 8.5]:
        draw_simple_lipid(ax, x, 6.5, 'down')
        draw_simple_lipid(ax, x+0.5, 3.5, 'up')
    
    # CNFD molecule (prominent)
    cnfd = Circle((7, 5), 0.5, facecolor=COLOR_CNFD, edgecolor='black', 
                   linewidth=3, zorder=10)
    ax.add_patch(cnfd)
    ax.text(7, 5, 'CNFD', fontsize=FONT_SMALL, ha='center', va='center',
            color='white', fontweight='bold')
    
    # Lipid composition - CLEAR label box
    ax.text(9.2, 5, 'POPC\nPOPE\nCHOL\nPSM', fontsize=FONT_SMALL, ha='right', va='center',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='black', linewidth=1))
    
    # Z-dimension arrow - CLEAR
    ax.annotate('', xy=(0.5, 2.5), xytext=(0.5, 7.5),
                arrowprops=dict(arrowstyle='<->', lw=2, color='black'))
    ax.text(0.2, 5, '~9 nm', rotation=90, va='center', ha='center',
            fontsize=FONT_TEXT, fontweight='bold')


def draw_simple_lipid(ax, x, y, direction):
    """Minimal lipid representation."""
    if direction == 'down':
        # Head
        ax.plot(x, y, 'o', markersize=6, color=COLOR_LIPID, markeredgecolor='black', markeredgewidth=1)
        # Tails
        ax.plot([x-0.08, x-0.08], [y, y-1.5], color=COLOR_LIPID, linewidth=1.5, alpha=0.7)
        ax.plot([x+0.08, x+0.08], [y, y-1.5], color=COLOR_LIPID, linewidth=1.5, alpha=0.7)
    else:
        ax.plot(x, y, 'o', markersize=6, color=COLOR_LIPID, markeredgecolor='black', markeredgewidth=1)
        ax.plot([x-0.08, x-0.08], [y, y+1.5], color=COLOR_LIPID, linewidth=1.5, alpha=0.7)
        ax.plot([x+0.08, x+0.08], [y, y+1.5], color=COLOR_LIPID, linewidth=1.5, alpha=0.7)


# ============================================================================
# PANEL C: ST-EUS PROTOCOL (CLEAN SCHEMATIC)
# ============================================================================

def draw_panel_c(ax):
    """ST-eUS sampling scheme - MINIMAL text."""
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Panel label
    ax.text(0.5, 9.5, 'C', fontsize=FONT_PANEL, fontweight='bold',
            bbox=dict(boxstyle='circle', facecolor='white', edgecolor='black', linewidth=2))
    
    # Title
    ax.text(5, 9, 'ST-eUS Sampling', fontsize=FONT_TITLE, 
            fontweight='bold', ha='center')
    
    # Schematic PMF landscape (background)
    z = np.linspace(0.5, 9.5, 100)
    pmf = 12 * np.exp(-((z - 3)**2) / 4) - 3
    pmf_scaled = 5 + pmf * 0.25
    ax.plot(z, pmf_scaled, color='gray', linewidth=3, linestyle='--', alpha=0.5, label='PMF')
    ax.fill_between(z, 3, pmf_scaled, color='gray', alpha=0.15)
    
    # Representative umbrella potentials (fewer, clearer)
    z_windows = np.linspace(1, 9, 10)
    for i, z0 in enumerate(z_windows):
        z_pot = np.linspace(z0 - 0.6, z0 + 0.6, 40)
        U = 0.4 * ((z_pot - z0) / 0.4)**2
        U_scaled = 3.5 + U * 0.4
        color = plt.cm.viridis(i / 10)
        ax.plot(z_pot, U_scaled, color=color, linewidth=2, alpha=0.7)
    
    # Z-axis
    ax.plot([0.5, 9.5], [3, 3], 'k-', linewidth=2.5)
    ax.text(5, 2.3, 'Reaction Coordinate  z  (nm)', ha='center', 
            fontsize=FONT_TEXT, fontweight='bold')
    ax.text(0.3, 3.2, '0', fontsize=FONT_SMALL, ha='right')
    ax.text(9.7, 3.2, '4.6', fontsize=FONT_SMALL, ha='left')
    
    # Key parameters - ONE clear text box
    info_text = '46 windows\nΔz = 0.1 nm\n3 replicas\n20 ns each'
    ax.text(1.5, 7.5, info_text, fontsize=FONT_TEXT, ha='left', va='top',
            bbox=dict(boxstyle='round,pad=0.6', facecolor='lightyellow', 
                      edgecolor='black', linewidth=1.5))
    
    # Temperature ladder (compact inset)
    ax_inset = ax.inset_axes([0.68, 0.55, 0.28, 0.35])
    temps = [310, 320, 330, 345, 360, 380, 405, 435]
    colors = plt.cm.YlOrRd(np.linspace(0.3, 0.9, len(temps)))
    ax_inset.barh(range(len(temps)), temps, color=colors, edgecolor='black', linewidth=0.5)
    ax_inset.set_yticks(range(len(temps)))
    ax_inset.set_yticklabels([f'T{i}' for i in range(len(temps))], fontsize=FONT_SMALL-1)
    ax_inset.set_xlabel('Temperature (K)', fontsize=FONT_SMALL)
    ax_inset.set_title('ST Ladder', fontsize=FONT_TEXT, fontweight='bold', pad=3)
    ax_inset.tick_params(labelsize=FONT_SMALL-1)
    ax_inset.grid(axis='x', alpha=0.3, linewidth=0.5)


# ============================================================================
# PANEL D: WORKFLOW (ULTRA-CLEAN)
# ============================================================================

def draw_panel_d(ax):
    """Computational workflow - MINIMAL, LINEAR."""
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Panel label
    ax.text(0.5, 9.5, 'D', fontsize=FONT_PANEL, fontweight='bold',
            bbox=dict(boxstyle='circle', facecolor='white', edgecolor='black', linewidth=2))
    
    # Title
    ax.text(5, 9, 'Workflow', fontsize=FONT_TITLE, 
            fontweight='bold', ha='center')
    
    # Workflow steps (linear, vertical)
    steps = [
        ('DFT', 7.8, 'B3LYP/def2-TZVP'),
        ('RESP', 6.8, 'Charges'),
        ('SMD', 5.8, '46 configs'),
        ('ST-eUS', 4.8, '3 × 920 ns'),
        ('WHAM', 3.8, 'PMF'),
        ('ISD', 2.8, 'P_eff')
    ]
    
    box_width = 3.5
    box_height = 0.65
    
    for i, (name, y, detail) in enumerate(steps):
        # Box color gradient
        color = plt.cm.Blues(0.4 + i * 0.08)
        
        # Main box
        box = FancyBboxPatch((3.25, y - box_height/2), box_width, box_height,
                              boxstyle='round,pad=0.08', 
                              facecolor=color, edgecolor='black', linewidth=1.5)
        ax.add_patch(box)
        
        # Method name (left)
        ax.text(3.5, y, name, ha='left', va='center', 
                fontsize=FONT_TEXT, fontweight='bold')
        
        # Detail (right, lighter)
        ax.text(6.5, y, detail, ha='right', va='center', 
                fontsize=FONT_SMALL, style='italic', color='#333333')
        
        # Arrow to next
        if i < len(steps) - 1:
            arrow_y_start = y - box_height/2 - 0.1
            arrow_y_end = steps[i+1][1] + box_height/2 + 0.1
            arrow = FancyArrowPatch((5, arrow_y_start), (5, arrow_y_end),
                                     arrowstyle='->', mutation_scale=25, 
                                     linewidth=2.5, color=COLOR_ARROW)
            ax.add_patch(arrow)
    
    # Highlight core (ST-eUS → WHAM → ISD)
    highlight = Rectangle((3.1, 2.4), 3.8, 2.8, facecolor='none', 
                           edgecolor=COLOR_HIGHLIGHT, linewidth=3, linestyle='--', zorder=-1)
    ax.add_patch(highlight)
    ax.text(7.2, 4, 'Core', ha='center', va='center', 
            fontsize=FONT_SMALL, fontweight='bold', color=COLOR_HIGHLIGHT,
            bbox=dict(boxstyle='round,pad=0.25', facecolor='white', 
                      edgecolor=COLOR_HIGHLIGHT, linewidth=2))


# ============================================================================
# MAIN: GENERATE FIGURE 1 (CLEAN VERSION)
# ============================================================================

def generate_figure1_clean(output_png='Figure1_System_Methodology_v2.png',
                            output_pdf='Figure1_System_Methodology_v2.pdf'):
    """Generate publication-quality Figure 1."""
    print("="*70)
    print("GENERATING FIGURE 1 - PUBLICATION-QUALITY VERSION")
    print("="*70)
    
    # Create figure with EXTRA spacing
    fig = plt.figure(figsize=(FIGURE_WIDTH_INCH, FIGURE_HEIGHT_INCH), dpi=DPI)
    gs = GridSpec(2, 2, figure=fig, 
                  hspace=0.25, wspace=0.20,  # Increased spacing
                  left=0.03, right=0.97, top=0.96, bottom=0.04)
    
    # Panel A (top-left)
    ax_a = fig.add_subplot(gs[0, 0])
    draw_panel_a(ax_a)
    
    # Panel B (top-right)
    ax_b = fig.add_subplot(gs[0, 1])
    draw_panel_b(ax_b)
    
    # Panel C (bottom-left)
    ax_c = fig.add_subplot(gs[1, 0])
    draw_panel_c(ax_c)
    
    # Panel D (bottom-right)
    ax_d = fig.add_subplot(gs[1, 1])
    draw_panel_d(ax_d)
    
    # Save with tight layout
    print(f"\nSaving: {output_png} (600 DPI)")
    plt.savefig(output_png, dpi=DPI, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    
    print(f"Saving: {output_pdf} (vector)")
    plt.savefig(output_pdf, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    
    print(f"\n✓ Figure 1 (v2 - CLEAN) generated successfully!")
    print(f"  Resolution: {DPI} DPI")
    print(f"  Width: {FIGURE_WIDTH_MM} mm (double column)")
    print(f"  Quality: Publication-ready (Nature/Science standard)")
    print("="*70)


if __name__ == '__main__':
    generate_figure1_clean()
