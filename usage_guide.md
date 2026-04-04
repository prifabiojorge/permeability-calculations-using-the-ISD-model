# Diffusion Coefficient Calculator - Complete Usage Guide

## Overview

The `diffusion_coeff_hummer.py` script provides a Python implementation of the **Yeh-Hummer method** for calculating self-diffusion coefficients from molecular dynamics simulations using MDAnalysis. It includes finite-size corrections for periodic boundary conditions, which is essential for accurate results.

## Quick Start

```python
from diffusion_coeff_hummer import DiffusionCoefficientCalculator

# Initialize with GROMACS trajectory
calc = DiffusionCoefficientCalculator(
    'production.xtc',
    topology='system.gro',
    temperature=298.15
)

# Calculate with Hummer correction
results = calc.calculate_from_trajectory(
    selection='name OW',           # Water oxygen atoms
    viscosity=0.001,               # Pa·s (water at 298 K)
    box_length=5.0,                # nm (auto-detected if None)
    apply_hummer=True              # Apply finite-size correction
)

# Display results
calc.print_results(results)
```

## Key Features

### 1. **Einstein Relation**
- Calculates MSD (Mean Squared Displacement) from trajectory
- Extracts diffusion coefficient from linear region of MSD curve
- Automatically identifies optimal fitting region (default: 10%-90%)
- Error estimation based on slope differences

### 2. **Yeh-Hummer Finite-Size Correction**
- Corrects for periodic boundary condition artifacts
- Formula: D∞ = D_PBC + (2.837297 × k_B×T) / (6π×η×L)
- Where:
  - D_PBC = diffusion from simulation
  - k_B = Boltzmann constant
  - T = temperature (K)
  - η = solvent viscosity (Pa·s)
  - L = cubic box length (m)

### 3. **Multiple Output Units**
- Ų/ns (Angstrom squared per nanosecond)
- cm²/s (standard in literature)
- m²/s (SI units)

## Common Solvent Viscosities

```
Water (273 K): ~0.0019 Pa·s
Water (298 K): ~0.001 Pa·s (0.8895 cP)
Water (310 K): ~0.0007 Pa·s
Water (323 K): ~0.00055 Pa·s
Methanol (298 K): ~0.00056 Pa·s
Ethanol (298 K): ~0.001 Pa·s
```

## Workflow Examples

### Example 1: Water Diffusion in Bulk

```python
calc = DiffusionCoefficientCalculator(
    'water_100ns.xtc',
    topology='water.gro',
    temperature=298.15
)

# Calculate water oxygen diffusion
results = calc.calculate_from_trajectory(
    selection='name OW',
    viscosity=0.001,
    box_length=None,  # Auto-detect from trajectory
    fit_percent=0.1,  # Use middle 80% of MSD for fitting
    apply_hummer=True
)

print(f"D_water = {results['D_cm2_s']:.3e} cm²/s (simulated)")
print(f"D_water∞ = {results['D_cm2_s_corrected']:.3e} cm²/s (corrected)")
print(f"Correction: {results['correction_term']:.3e} cm²/s")
```

### Example 2: Protein/Membrane in Lipid Bilayer

```python
# For membrane systems, use center of mass
calc = DiffusionCoefficientCalculator(
    'membrane_1000ns.xtc',
    topology='membrane.tpr',
    temperature=310.15  # 37°C
)

# Calculate protein center-of-mass diffusion
results = calc.calculate_from_trajectory(
    selection='protein and name CA',  # Protein alpha carbons
    viscosity=0.0007,  # Water at 37°C
    apply_hummer=True
)

print(f"Protein D = {results['D_cm2_s_corrected']:.3e} m²/s")
```

### Example 3: Manual Control of Fitting Region

```python
calc = DiffusionCoefficientCalculator('traj.xtc', 'top.gro')

# Calculate MSD
msd_data = calc.calculate_msd(selection='name OW')

# Manual fitting with specific indices
results = calc.einstein_relation(
    msd_data,
    start_fit_idx=100,      # Start at frame 100
    end_fit_idx=800,        # End at frame 800
    fit_percent=None        # Override percentage-based selection
)

calc.print_results(results)
```

## Data Analysis Considerations

### Trajectory Requirements
- **Minimum length**: 100+ ns (preferably 1+ μs for small molecules)
- **Frame frequency**: Record every 0.1-1.0 ps
- **Format**: .xtc, .trr, .dcd, or other MDAnalysis-compatible formats
- **Periodic boundary conditions**: Required for Hummer correction

### GROMACS Preparation
```bash
# Extract production trajectory (skip equilibration)
gmx trjconv -f prod.trr -s prod.tpr -o prod.xtc -b 100000 -e -1

# Get topology as .gro file
gmx editconf -f prod.gro -o start.gro
```

### Fitting Region Selection
- **Default (10%-90%)**: Recommended for most systems
- **Too early (< 10%)**: Includes ballistic regime where particles haven't randomized
- **Too late (> 90%)**: Poor averaging due to limited data points
- **Visual inspection**: Check that fitted region appears linear in log-log plot

## Units and Conversions

```
Input (from simulation):  MSD in Å², time in ps
Einstein relation output: D in Å²/ns
Final conversions:
  D[cm²/s] = D[Å²/ns] × 1×10⁻⁷
  D[m²/s] = D[cm²/s] × 1×10⁻⁴
  D[nm²/ns] = D[Å²/ns] × 0.01
```

## Advanced Usage

### Custom Analysis Class
```python
from diffusion_coeff_hummer import DiffusionCoefficientCalculator

class ExtendedCalculator(DiffusionCoefficientCalculator):
    def calculate_multiple_selections(self, selections):
        \"\"\"Calculate D for multiple atom selections\"\"\"
        results = {}
        for sel_name, sel_string in selections.items():
            results[sel_name] = self.calculate_from_trajectory(
                selection=sel_string,
                apply_hummer=True
            )
        return results

# Usage
calc = ExtendedCalculator('traj.xtc', 'top.gro')
multi_results = calc.calculate_multiple_selections({
    'water': 'name OW',
    'protein': 'protein and name CA',
    'lipid_P': 'resname POPC and name P'
})
```

### Batch Processing
```python
import glob

trajectories = glob.glob('replica_*/prod.xtc')
topologies = glob.glob('replica_*/system.gro')

all_results = []
for traj, top in zip(trajectories, topologies):
    calc = DiffusionCoefficientCalculator(traj, top, temperature=298.15)
    results = calc.calculate_from_trajectory(
        selection='name OW',
        apply_hummer=True
    )
    all_results.append(results)

# Average results
avg_D = np.mean([r['D_cm2_s_corrected'] for r in all_results])
std_D = np.std([r['D_cm2_s_corrected'] for r in all_results])
print(f"D = {avg_D:.3e} ± {std_D:.3e} cm²/s")
```

## Validation Against Experimental Data

Common experimental values for reference:
```
Water (298 K): 2.3 × 10⁻⁵ cm²/s (experimental)
               2.0-2.5 × 10⁻⁵ cm²/s (typical simulation)
               
Lysozyme (298 K): 1.0-1.5 × 10⁻⁶ cm²/s
Myoglobin (298 K): 2.0-2.5 × 10⁻⁶ cm²/s
```

## Troubleshooting

### Problem: Non-linear MSD curve
**Solution**: Check trajectory length, ensure system is equilibrated, increase simulation time

### Problem: Large correction term
**Solution**: 
- Increase box size (Hummer correction scales as 1/L)
- Use smaller molecular selection (e.g., center of mass instead of all atoms)
- Check that viscosity value is correct

### Problem: High uncertainty in D
**Solution**:
- Increase trajectory length
- Reduce frame frequency (lower memory) to increase number of frames
- Use more replicas and average

### Problem: MDAnalysis compatibility
**Solution**: Update MDAnalysis: `pip install --upgrade MDAnalysis`

## References

1. **Yeh, I.C.; Hummer, G.** (2004)
   "System-Size Dependence of Diffusion Coefficients and Viscosities from Molecular Dynamics Simulations with Periodic Boundary Conditions"
   J. Phys. Chem. B 108, 15873-15879

2. **Hummer, G.** (2005)
   "From the Cover: Diffusion models of protein folding"
   New J. Phys. 7, 34

3. **Vögele, M.; Köfinger, J.; Hummer, G.** (2018)
   "Hydrodynamics of Diffusion in Lipid Membrane Simulations"
   Phys. Rev. Lett. 120, 268104

4. **Bullerjahn, J.T.; von Bülow, S.; Hummer, G.** (2020)
   "Optimal estimates of self-diffusion coefficients from molecular dynamics simulations"
   J. Chem. Phys. 153, 024116

5. **MDAnalysis Documentation**: https://www.mdanalysis.org/

## License

This implementation is provided as-is for academic and research use.

---

For questions or contributions, refer to the original Hummer group implementations:
- GitHub: bio-phys/memdiff
- GitHub: bio-phys/pydiffusion
