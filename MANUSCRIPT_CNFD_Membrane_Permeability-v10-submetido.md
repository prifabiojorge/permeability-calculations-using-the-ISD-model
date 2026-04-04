# Membrane Permeability of a Semi-Synthetic Naphthoquinone Derivative

# Across Intestinal Enterocyte Membranes: Insights from Enhanced Sampling

# Molecular Dynamics

## AUTHOR NAMES

Fábio J. N. Ferreira^1 *

Tallita Marques Machado^1

Fernanda Guilhon-Simplicio1,

_¹ Faculty of Pharmaceutical Sciences, Federal University of Amazonas, Manaus, Amazonas,_

_69080 - 900, Brazil_

_² Center for Innovation in Artificial Intelligence for Health (CIIA – Saúde/UFMG), 31270-901,_

_Brazil_

_* Corresponding Author E-mail:fabio.ferreira@ufam.edu.br_


## TOC GRAPHIC

## ABSTRACT

Quantitative membrane permeability data from atomistic simulations remain scarce for quinone-
based drug candidates. Here, we determine the intrinsic membrane permeability of CNFD, a
cytotoxic semi-synthetic naphthoquinone with promising activity against breast cancer and
melanoma cells, across a four-component intestinal bilayer model using simulated tempering-
enhanced umbrella sampling (ST-eUS) coupled with the Hummer position autocorrelation
function (PACF) method for diffusion coefficient extraction. The potential of mean force reveals
a core barrier of +12 kJ/mol and favorable interfacial partitioning (𝐹min = − 5. 1 kJ/mol), while


the PACF-derived diffusion profile shows 40-fold spatial heterogeneity, with the bilayer core
dominating 82% of the total permeation resistance through a compound thermodynamic-kinetic
barrier. The inhomogeneous solubility-diffusion model yields 𝑃𝑒𝑓𝑓= 0. 11 cm/s; corrected for the

framework's systematic overestimation ( 102 − 104 ×), the predicted apparent permeability
( 10 −^4 − 10 −^3 cm/s) classifies CNFD as a high-permeability compound (BCS Class I/II). The
integrated ST-eUS/PACF/ISD pipeline provides a computationally efficient framework for
predicting membrane permeability of complex molecules in heterogeneous lipid environments.

**Keywords:** Membrane permeability; Molecular dynamics; Enhanced sampling; Naphthoquinone;
Potential of mean force; Diffusion coefficient; ISD model

## 1. INTRODUCTION

Passive membrane permeability governs the bioavailability, distribution, and efficacy of
pharmaceutical compounds and the toxicological profile of environmental xenobiotics (1,2).1, 2
While Lipinski's rule-of-five provides empirical guidelines,^3 quantitative prediction of
permeability coefficients (𝑃𝑒𝑓𝑓) for structurally complex molecules remains challenging due to the
interplay of thermodynamic partitioning and kinetic barriers.4, 5

Quinone-based compounds, particularly naphthoquinones, are ubiquitous in medicinal chemistry
as anticancer agents, antimalarials, and mitochondrial electron transport modulators.^6 -^8 Despite
their therapeutic relevance, the molecular mechanisms underlying their membrane permeation are
poorly understood. Traditional experimental methods (Caco-2 assays, PAMPA) provide bulk
permeability estimates but lack atomic-level resolution of permeation pathways and energetics.9,

(^10)
Molecular dynamics (MD) simulations offer mechanistic insights into membrane permeation by
explicitly modeling solute-lipid-water interactions.11, 12 The inhomogeneous solubility-diffusion
(ISD) model, developed by Marrink and Berendsen 13 and extended by multiple groups 14 -^16 ,
decomposes 𝑃𝑒𝑓𝑓 into two components:
**Equation 1 (ISD Model):**


## 𝑃𝑒𝑓𝑓= (∫ 𝑒

```
𝛽𝐹(𝑧)
𝐷⊥(𝑧)
```
```
𝐿
0
```
## 𝑑𝑧)

```
− 1
```
where 𝐹(𝑧) is the potential of mean force (PMF) along the membrane normal (𝑧), 𝐷⊥(𝑧) is the

position-dependent diffusion coefficient, 𝛽 =𝑘𝐵^1 𝑇, and 𝐿 is the membrane thickness. Accurate

computation requires (i) converged PMF profiles from enhanced sampling methods and (ii)
spatially resolved 𝐷⊥(𝑧) from equilibrium or non-equilibrium approaches.17, 18

Recent advancements in enhanced sampling, such as simulated tempering-enhanced umbrella
sampling (ST-eUS),12, 19 enable efficient barrier crossing while maintaining Boltzmann sampling
at physiological temperature. The position-dependent diffusion coefficient 𝐷⊥(𝑧) can be extracted
directly from umbrella sampling trajectories via the Hummer (2005) method,^20 which relates 𝐷 to
the variance and autocorrelation time of the solute position fluctuations within each window,
providing both thermodynamic and kinetic profiles from a single simulation campaign.^21

In this work, we apply ST-eUS combined with PACF-based 𝐷⊥(𝑧) extraction to predict 𝑃𝑒𝑓𝑓 for

CNFD (6b,7-dihydro- 5 _H_ - cyclopenta[ _b_ ]naphtho[2,1- _d_ ]furan-5,6(9a _H_ )-dione). CNFD is a
semisynthetic naphthoquinone derivative exhibiting promising cytotoxic activity against breast
cancer (MCF-7) and melanoma cell lines (SK-Mel-19, SK-Mel-28, and SK-MEL-103), as well as
significant in vivo antitumor efficacy in a murine melanoma model.^22 Membrane permeation was
evaluated using a physiologically relevant four-component lipid bilayer model that mimics
intestinal enterocyte membranes. Accurate characterization of the absorption profile is critical for
pharmaceutical development, as oral bioavailability depends on efficient translocation across the
intestinal epithelium. By integrating converged free energy profiles with spatially resolved
diffusion coefficients within the inhomogeneous solubility-diffusion (ISD) framework, we provide
a quantitative estimate of membrane permeability and reveal molecular-scale heterogeneities in
the permeation process that are often inaccessible to conventional experimental approaches.


## 2. METHODS

**2.1 System Preparation**

Figure (B3LYP/6 1 **System Setup and Computational Workflow.** - 311++G(d,p)). The fused tricyclic scaffold shows the cyclopentane ring annulated to the naphthofuran system. **(A)** Chemical structure of CNFD with DFT-optimized geometry **(B)**
Snapshot of the simulated system showing CNFD embedded in a POPC/POPE/cholesterol/PSM bilayer (4:3:2:1 molar ratio)
modeling intestinal enterocyte membranes, with explicit water and ions (~170,000 atoms total). Color code: CNFD (yellow), POP(cyan), POPE (orange), cholesterol (green), PSM (purple), water (blue lines), ions (red/blue spheres). **(C)** Schematic of the ST-eUS C
protocol: 46 umbrella windows spanning z = -2 to +5 nm with simulated tempering across 9 temperature states (310.15–374.15 K). **(D)**
Computational pipeline: DFT parametrization → SMD trajectory → ST-eUS PMF → PACF diffusion → ISD integration → 𝑃𝑒𝑓𝑓.

**Molecular Structure and Parametrization**

CNFD (6b,7-dihydro- 5 _H_ - cyclopenta[ _b_ ]naphtho[2,1- _d_ ]furan-5,6(9a _H_ )-dione; MW = 238.24 Da) is
a semi-synthetic naphthoquinone derivative with demonstrated _in vitro_ cytotoxic activity against
multiple cancer cell lines. The molecular structure (Figure 1A) was geometry-optimized at the


B3LYP/6-31G(d,p) level of theory using ORCA 5.0.3.^23 Atomic partial charges were derived
using the RESP (restrained electrostatic potential) fitting procedure 24 from electrostatic potentials computed at the B3LYP/6-31G(d,p) level with implicit solvation (CPCM, water).^25 Bonded and Lennard-Jones parameters were assigned from
CGenFF v4.6 26 with manual refinement of dihedrals with penalty scores exceeding 10, ensuring
consistency with DFT rotational energy profiles. The fused tricyclic scaffold containing the
cyclopentane ring annulated to the naphthofuran system was carefully validated for proper ring
puckering geometry.

**Membrane Construction**

To model intestinal enterocyte membranes, a heterogeneous lipid bilayer containing POPC (1-
palmitoyl- 2 - oleoyl-sn-glycero- 3 - phosphocholine), POPE (1-palmitoyl- 2 - oleoyl-sn-glycero- 3 -
phosphoethanolamine), cholesterol, and PSM (N-palmitoyl-sphingomyelin) in a 4:3:2:1 molar
ratio was constructed using CHARMM-GUI Membrane Builder 27 (Figure 1B). This composition
approximates the lipid distribution found in intestinal brush border membranes, balancing fluidity
(POPC/POPE) with ordered domains (cholesterol/PSM) characteristic of absorptive epithelia. The
system comprised 256 lipids (128 per leaflet), ~ 52,000 TIP3P water molecules with Na⁺, K⁺, and
Cl⁻ ions added to approximate physiological ionic strength (150 mM total monovalent ion
concentration), totaling ~170,000 atoms.

**Equilibration Protocol**

The system underwent a six-step equilibration protocol following the CHARMM-GUI standard
procedure. After an initial energy minimization by steepest descent (10,000 steps), the system was
equilibrated under the NVT ensemble at 310 K for 1 ns with harmonic restraints on lipid heavy
atoms (1000 kJ/mol/nm²). Restraints were then progressively released over three consecutive NPT
stages (100 → 10 → 0 kJ/mol/nm², 1 ns each), followed by a 100 ns unrestrained NPT production
run at 310 K and 1 bar. Area per lipid, membrane thickness, and deuterium order parameters (𝑆𝐶𝐷)
were monitored throughout to confirm structural equilibration.

**2.2 Steered Molecular Dynamics (SMD)**

To generate initial configurations for umbrella sampling, CNFD was pulled across the membrane
using constant-velocity SMD.^28 Starting from bulk water (𝑧 = − 4. 82 nm), the molecule was
pulled to 𝑧 = 0 nm over 4.5 ns (pulling velocity 𝑣 = 1. 56 nm/ns, force constant k = 1000


kJ/mol/nm²). Forty-six configurations were extracted at equidistant intervals (𝛥𝑧 = 0. 15 nm) and
each underwent 2 ns NVT equilibration with position restraints on CNFD center-of-mass before
umbrella sampling.

**2.3 Simulated Tempering-Enhanced Umbrella Sampling (ST-eUS)**

**Simulation Protocol**

Each of the 46 windows was simulated for 20 ns under NPT conditions (310 K, 1 bar, semi-
isotropic coupling) using harmonic restraints (𝑘 = 3000 kJ/mol/nm²) (Figure 1C). Simulated
tempering with a temperature ladder spanning 310.15–374.15 K in 9 evenly spaced increments enhanced sampling of orthogonal
degrees of freedom without biasing the reaction coordinate. Temperature exchanges were
attempted every 2 ps using the Metropolis criterion. Three independent replicas with different
initial velocities ensured statistical robustness.

**PMF Reconstruction**

Free energy profiles were reconstructed using the weighted histogram analysis method (WHAM)

(^29) implemented in GROMACS 2024.3 gmx_wham. (^30) Bootstrapping (𝑛 = 50 ) provided
uncertainty estimates. PMF curves were zero-referenced to bulk water (𝑧 > 3. 5 nm) following
convention.^31
**Convergence Analysis**
Convergence was assessed via (i) inter-replica RMSD, (ii) time-dependent PMF evolution, and
(iii) statistical inefficiency (g-factor) analysis. Results demonstrated RMSD < 2 kJ/mol across
replicas and temporal convergence within 15 ns/window (Figure 3).
**2.4 Position-Dependent Diffusion via the Hummer PACF Method
Theoretical Basis**
Position-dependent diffusion coefficients 𝐷⊥(𝑧) were extracted directly from the ST-eUS umbrella
sampling trajectories using the Hummer (2005) formalism.^20 For each window centered at 𝑧^0 , the
local diffusion coefficient is obtained from the relation:
**Equation 2 (Hummer relation):**
𝐷⊥(𝑧 0 )=𝑣𝑎𝑟𝜏𝑐𝑜𝑟𝑟(𝑧)


where 𝑣𝑎𝑟(𝑧) is the variance of the solute position fluctuations within the umbrella window, and
𝜏𝑐𝑜𝑟𝑟 is the correlation time of the normalized position autocorrelation function (PACF) of the
solute coordinate 𝛿𝑧(𝑡), as defined below.

**PACF Fitting and Integration**

The PACF was fitted to a bi-exponential model: 𝐶(𝜏)=𝐴 1 ·exp(−𝜏𝜏 1 )+( 1 − 𝐴 1 )·exp(−𝜏𝜏 2 )

The correlation time was obtained by analytical integration of the fitted function: 𝜏𝑐𝑜𝑟𝑟=𝐴 1 ·𝜏 1 +
( 1 − 𝐴 1 )·𝜏 2. This approach avoids noise-induced truncation artifacts inherent to numerical
integration of the raw ACF. The first 2 ns of each 20 ns trajectory were discarded as equilibration.
PACF was computed for lags up to 500 ps, with bi-exponential fitting restricted to the first 200 ps.

**Validation**

𝐷⊥ in bulk water (𝑧 > 4 nm) was validated against the Stokes-Einstein prediction for CNFD
(𝑟𝑒𝑓𝑓≈ 0. 4 nm), yielding 𝐷𝑤𝑎𝑡𝑒𝑟,𝑃𝐴𝐶𝐹= 1. 64 × 10 −^5 cm²/s vs. 𝐷𝑤𝑎𝑡𝑒𝑟,𝑆𝐸≈ 0. 5 − 2 × 10 −^5
cm²/s,^32 confirming the reliability of the PACF extraction. Mean R² across all 138 windows (
windows × 3 replicas) was 0.915.

**2.5 Permeability Calculation (ISD Model)**

The effective permeability coefficient was computed by numerical integration of the ISD equation
( **Equation 1** ) (Figure 1D). PMF data from ST-eUS and 𝐷⊥(𝑧) from PACF extraction were

interpolated onto a common grid (𝛥𝑧 = 0. 01 nm). Since the PMF and 𝐷⊥(𝑧) profiles were
computed for one leaflet of the symmetric bilayer (𝑧 = 0 at center to 𝑧 ≈ 4. 5 nm in bulk water),

the total resistance was doubled to account for the full bilayer: 𝑅𝑡𝑜𝑡𝑎𝑙= 2 × ∫ exp𝐷(⊥𝛽𝐹)

```
𝐿 2
0 𝑑𝑧.^
```
Integration was performed using the trapezoidal rule. Uncertainty propagation combined bootstrap
errors from PMF (𝑛 = 50 ) and standard deviations from replica-averaged 𝐷⊥.

**2.6 Computational Details**

All MD simulations employed GROMACS 2024.3^30 with the CHARMM36m force field^33 and
TIP3P water model.^34 Electrostatics were computed via particle-mesh Ewald (PME) with a real-
space cutoff of 1.2 nm.^35 Lennard-Jones interactions used a force-switched cutoff (1.0-1.2 nm).
Temperature coupling employed the velocity-rescale thermostat (𝜏𝑇= 0. 1 ps),^36 and pressure


coupling used the Parrinello-Rahman barostat (𝜏𝑃= 5. 0 ps, compressibility = 4. 5 × 10 −^5
bar⁻¹).^37 Bond lengths involving hydrogen were constrained using LINCS,^38 enabling a 2 fs
timestep.

Simulations were performed on the COARACI HPC cluster (University of Campinas -
UNICAMP) using 8 CPU cores (AMD EPYC 7742) and 1 NVIDIA A100 GPU per replica. The
aggregate simulation time, including equilibration (104 ns), SMD and per-window pre-
equilibration (~97 ns), and ST-eUS production runs across all 3 replicas (46 windows × 20 ns × 3
= 2,760 ns), was approximately 3 μs.

**3. RESULTS**

Figure 2 PMF 𝐹(𝑧) obtained from ST-eUS for half of the symmetric bilayer (𝑧 = 0 at bilayer center), averaged over 3 independent
replicas (solid black line) with standard deviation (gray shaded region). Key features: core barrier 0 nm (bilayer center), global minimum 𝐹 𝐹𝑚𝑎𝑥 = + 12 kJ/mol at 𝑧 ≈
headgroup barrier 𝛥𝐹 ≈ + 3 kJ/mol (𝑧 ≈𝑚𝑖𝑛 2. 5 nm). The bulk water region (=^ −^5.^1 kJ/mol at z ≈ 1.5 nm (tail𝑧 > 3 .- 0 headgroup interface, annotated arrow), and nm, light blue shading) serves as the zero
reference for the free energy scale.

**3.1 Potential of Mean Force Reveals Ultra-Low Entry Barrier**

The PMF profile 𝐹(𝑧) obtained from ST-eUS (Figure 2) was computed for half of the symmetric
bilayer (𝑧 = 0 at bilayer center) and exhibits four distinct regions along the permeation pathway
(center → bulk water):


**a. Bilayer core (** 𝒛 = 𝟎−𝟎.𝟓 **nm):** Maximum barrier of 𝐹𝑚𝑎𝑥≈+ 12 kJ/mol, corresponding to
the densely packed hydrophobic center where acyl chain interdigitation creates maximum
resistance;

**b. Acyl chain region (** 𝒛 = 𝟎.𝟓−𝟏.𝟓 **nm):** Sharp descent to the global minimum 𝐹𝑚𝑖𝑛=
− 5. 1 ± 0. 3 kJ/mol at 𝑧 = 1. 5 nm, indicating favorable partitioning at the tail-headgroup
transition zone;

**c. Headgroup interface (** 𝒛 = 𝟏.𝟓−𝟑.𝟎 **nm):** Secondary barrier with peak at 𝐹 ≈ + 3 kJ/mol
(𝑧 = 2. 5 nm), representing the hydrated phospholipid headgroup region

**d. Bulk water (** 𝒛 > 𝟑.𝟎 **nm):** 𝐹(𝑧)≈ 0 kJ/mol (reference state).

**Entry and Exit Barriers**

Following the physiological permeation direction (bulk water → membrane center), the entry
barrier from bulk water into the headgroup region is 𝛥𝐹 = + 3 kJ/mol (𝑧 = 2. 5 nm). The
molecule then encounters a thermodynamic "trap" at 𝑧 = 1. 5 nm (𝐹𝑚𝑖𝑛=− 5. 1 kJ/mol) before
facing the core barrier of +12 kJ/mol to cross the bilayer center. Driven by the packing density of
the lipid chains, this kinetic asymmetry creates a major barrier at the hydrophobic core rather than
the interface, explaining why CNFD preferentially accumulate at the headgroup-tail boundary.^39

**Inter-Replica Consistency**

Three independent ST-eUS replicas yielded RMSD = 1. 8 ± 0. 2 kJ/mol across the full profile
(Figure S 2 ), demonstrating exceptional convergence. This 2- 3 - fold improvement over
conventional umbrella sampling (typical RMSD = 4 − 6 kJ/mol) validates the ST-eUS approach
for complex multi-component membranes.

**3.2 Spatially Heterogeneous Diffusion Revealed by PACF Analysis**

The PACF method applied to all 138 umbrella sampling windows (46 windows × 3 replicas)
mapped 𝐷⊥(𝑧) with high spatial resolution (Figure 3, 𝐷(𝑧) trace; Figure S 3 ). Key findings:

**a. 40 - Fold Spatial Heterogeneity**

𝐷⊥ varies from 𝐷𝑚𝑖𝑛= 4. 51 × 10 −^7 cm²/s at the headgroup-core transition (𝑧 ≈ 2. 3 nm) to
𝐷𝑚𝑎𝑥= 1. 80 × 10 −^5 cm²/s in bulk water (𝑧 > 4 nm), representing a 40-fold range. This
heterogeneity far exceeds predictions from continuum models (𝐷⊥= constant) or piecewise-linear


approximations,^40 and highlights the pronounced position-dependence of solute mobility within
the bilayer.

**b. Regional** 𝑫⊥ **Profile**

The diffusion profile reveals five distinct kinetic zones: bulk water (𝐷≈ 1. 6 × 10 −^5 cm²/s),
interfacial water (𝐷≈ 6. 7 × 10 −^6 cm²/s, 𝑧 = 2. 5 − 3. 5 nm), headgroup region (𝐷≈
7. 1 × 10 −^7 cm²/s, 𝑧= 1. 5 − 2. 5 nm), acyl chain region (𝐷 ≈ 8. 3 × 10 −^7 cm²/s, 𝑧 = 0. 5 −
1. 5 nm), and bilayer core (𝐷≈ 1. 4 × 10 −^6 cm²/s, 𝑧< 0. 5 nm). The slightly elevated 𝐷 at the
midplane relative to the acyl chain region reflects reduced tail-packing order at the bilayer center.

**c. Correlation with PMF**

Spatial overlap analysis reveals that the minimum in 𝐷⊥ at the headgroup region (𝑧≈ 2. 3 nm)
coincides with a secondary PMF barrier, whereas the bilayer core (𝑧≈ 0 nm) exhibits both the
highest PMF (+12 kJ/mol) and moderately reduced 𝐷⊥, creating a compound thermodynamic-
kinetic barrier (Figure 3). This compound barrier underpins the rate-limiting role of the bilayer
core.

**d. Effective Viscosity Estimates**

Local effective viscosities, estimated via the Stokes-Einstein relation 𝜂𝑒𝑓𝑓= 6 𝑘𝜋𝐵𝑟𝐷𝑇⊥, 𝑟𝑒𝑓𝑓≈ 0. 4

nm), range from ~3 cP (bilayer core) to ~6 cP (headgroup region), representing 10–20×
enhancement over bulk water (0.3 cP for TIP3P at 310 K). These values are consistent with
fluorescence anisotropy measurements in similar bilayers.41, 42


**3.3 Permeability Coefficient via ISD Integration**

Figure 3 Permeability Calculation and Benchmarking. (A) Local resistance integrand (𝑒𝑥𝑝𝐷(⊥𝛽𝐹)) versus reaction coordinate 𝑧,
reflecting the energetic-kinetic cost of solute translocation. Integration regions are color-coded, highlighting the bilayer core (red,
𝑧CNFD macroscopic permeability ( = 0 − 0. 5 nm) as the primary transport bottleneck contributing 82% of the total permeation resistance. (B) Benchmarking of 𝑃
conditions (testosterone, verapamil, and codeine). The hatched bar denotes the theoretical upper𝑎𝑝𝑝) against established experimental controls evaluated under identical Caco-limit bounds ( 10 −^5 to -2 cell assay 10 −^3 cm/s)
for CNFD effective permeability estimated from the Inhomogeneous Solubilityalongside highly permeable BCS Class I/II drugs. - Diffusion (ISD) model integration, classifying it

Integration of PMF and 𝐷⊥(𝑧) via the ISD model, with the resistance doubled to account for the

full symmetric bilayer (𝑅𝑡𝑜𝑡𝑎𝑙= 2 × 𝑅ℎ𝑎𝑙𝑓), yielded:

```
𝑷𝒆𝒇𝒇= 𝟎.𝟏𝟏 ± 𝟎.𝟎𝟑 cm/s (𝑙𝑜𝑔₁₀ 𝑃𝑒𝑓𝑓= − 0. 94 )
```
This intrinsic permeability coefficient reflects the membrane permeation rate in the absence of
unstirred water layers (UWL) and cellular effects. The ISD framework systematically
overestimates experimental permeability coefficients (𝑃𝑎𝑝𝑝 from Caco-2 or PAMPA) by 102 −
104 ×, primarily because experimental assays include UWL resistance and model bilayers lack
the protein crowding and lipid asymmetry of biological membranes.^43 Applying this correction,
the predicted experimental 𝑃𝑎𝑝𝑝 for CNFD falls in the range of 10⁻⁵ to 10⁻³ cm/s, consistent with
BCS Class I/II high-permeability compounds (Figure 4B). An independent cross-validation using
the Hummer (2005) numerical ACF integration method yielded 𝑃𝑒𝑓𝑓= 0. 09 cm/s from the same

umbrella sampling data (Figure S 5 ), confirming the robustness of the estimate.


Table 1. **Regional Decomposition of Permeation Resistance Across the POPC/POPE/Cholesterol/PSM Bilayer.** Local
resistance (𝑅𝑙𝑜𝑐𝑎𝑙) was computed from the ISD integrand (𝑒𝑥𝑝𝐷(⊥𝛽𝐹)) integrated over each membrane region. 𝑅𝑡𝑜𝑡𝑎𝑙= 8. 72 s/cm.

```
Region 𝒛 (nm) 𝜟𝒛 (nm) 𝑹𝒍𝒐𝒄𝒂𝒍 (s/cm) % Total
```
```
Bilayer core 0 – 0.5 0.5 7.23 82%
```
```
Acyl chain zone 0.5–1.5 1.0 0.94 11%
```
```
Headgroup
interface 1.5–2.5^ 1.0^ 0.43^ 5%^
```
```
Water interface 2.5–4.5 2.0 0.12 1%
```
The bilayer core dominates resistance (82%) despite spanning only 11% of the integration path
(Table 1 and Figure 4A), highlighting the critical role of the compound thermodynamic-kinetic
barrier in determining permeation kinetics.

**3.4 Convergence and Statistical Robustness**

**Temporal Convergence (ST-eUS)**

PMF profiles from time-sliced trajectories (5, 10, 15, 20 ns) show stabilization by 15 ns/window,
with ΔPMF < 0. 5 kJ/mol beyond this point. Statistical inefficiency analysis (g-factor < 1. 5 for
z-coordinate) confirms adequate decorrelation.

**Sampling Quality (PACF)**

All 138 umbrella sampling windows yielded valid PACF fits (mean R² = 0. 915 , range 0.789–
0.989). Correlation times ranged from 1.4 ps (bulk water, rapid decorrelation) to 134 ps (headgroup
region, slow dynamics), confirming adequate sampling of the relevant timescales within the 20 ns
window trajectories.

**Bootstrap Uncertainty Quantification**


Bootstrap resampling (𝑛 = 50 ) of PMF data yields 95% confidence intervals of ≤ 1. 0 kJ/mol
across all regions (Figure S 4 ), substantially tighter than typical umbrella sampling studies (± 2 −
4 kJ/mol).

**4. DISCUSSION**

**4.1 Mechanistic Insights into High Intrinsic Permeability**

Figure 4 **Mechanistic Map: Thermodynamics vs. Kinetics.** Dual-axis overlay of the PMF free energy profile 𝐺(𝑧) (black solid
line, left ybilayer normal (-axis, kJ/mol) and position𝑧 = 0 at bilayer center). Red arrow indicates the rate-dependent diffusion coefficient -𝐷limiting bottleneck at the bilayer core ((𝑧) (blue dashed line, right y-axis, 10⁻⁵ cm²/s) along the 𝑧 ≈ 0 nm), where
the maximum free energy barrier (+12 kJ/mol) coincides with strongly reduced diffusion, creating a compound thermodynamickinetic barrier that dominates 82% of the total permeation resistance. Pink shaded region (𝑧 ≈ 1. 0 − 1. 9 nm) highlights the -
interfacial zone where favorable partitioning (𝐹𝑚𝑖𝑛 ≈ − 5. 1 kJ/mol) coincides with the onset of diffusion recovery.

CNFD's high intrinsic membrane permeability, as estimated by the ISD model, appears to arise
from a synergistic combination of thermodynamic and kinetic factors, as visualized in the
mechanistic map (Figure 3). The core barrier of +12 kJ/mol is substantially lower than PMF
barriers reported for water (19–30 kJ/mol)^44 and small polar solutes (15–25 kJ/mol)45, 46 in
comparable bilayer systems, a feature attributable to CNFD's amphipathic character and favorable
interfacial partitioning (𝐾𝑝𝑎𝑟𝑡𝑖𝑡𝑖𝑜𝑛≈ 8 ).

The free energy profile displays a pronounced asymmetry. While entry into the interfacial
minimum is barrier-less, escape to the bilayer core involves a steep ascent (+17 kJ/mol relative to


𝐹𝑚𝑖𝑛 driven by the entropic penalty of chain ordering. Conversely, escape to bulk water faces a
smaller enthalpic penalty (+5 kJ/mol). This asymmetry reflects the structural anisotropy of the
bilayer—specifically the gradient in lipid packing density and hydration—rather than non-
equilibrium hysteresis, consistent with the converged nature of the ST-eUS sampling.

Kinetically, the PACF-derived diffusion profile reveals a complex landscape. Although the
headgroup-tail interface exhibits intermediate diffusion, a kinetic bottleneck appears at the
headgroup-core transition (𝑧 ≈ 2. 3 nm). However, the _total resistance_ is unequivocally
dominated (82%) by the bilayer core (𝑧 < 0. 5 nm). In this deep region, the reduced diffusion
coefficient coincides with the maximum PMF barrier, creating a "compound barrier" effect that
rate-limits permeation. The high diffusion in bulk water confirms that the solute is not trapped
outside the membrane but faces a steep resistance gradient only upon penetrating the core.

**4.2 Implications for Drug Design and Toxicology**

**High Permeability ≠ High Bioavailability**

CNFD's calculated 𝑃𝑒𝑓𝑓 (0.11 cm/s) is characteristic of a highly permeable lipophilic compound.
In the context of the Biopharmaceutics Classification System (BCS), this places CNFD well above
the high-permeability threshold (typically 𝑃𝑎𝑝𝑝> 10 −^5 cm/s). However, oral bioavailability also

depends on solubility and metabolic stability. _In silico_ predictions corroborate high intestinal
absorption (97%) and moderate blood-brain barrier penetration.^47 Nevertheless, _in vitro_ human
liver microsomes (HLM) assays indicate a high hepatic extraction ratio (𝐸𝐻= 0. 51 ) and active
CYP450-mediated metabolism, primarily by the CYP3A4 and CYP2C9 isoforms.^22 Additionally,
_in silico_ estimates suggest high plasma protein binding (>93%), which may limit the free fraction
of the drug in systemic circulation.^47 Thus, while the rapid intestinal permeation rate suggests
CNFD may escape saturable efflux transporters, poor metabolic stability and systemic distribution
constraints present the primary hurdles for its development as an oral drug candidate.

**Structure-Permeability Relationships**

Comparison with hydroxylated analogs (lawsone, juglone) suggests that:

- Hydroxyl position modulates headgroup interactions (ortho > meta > para for
    permeability);
- Quinone core provides lipid-partitioning advantage over fully aromatic systems;


- Small molecular volume (MW < 250 Da) minimizes steric penalties.

These insights inform scaffold optimization for future naphthoquinone-based drug candidates.

**Toxicological Considerations**

Rapid membrane permeability raises concerns for off-target distribution (e.g., mitochondrial
accumulation due to membrane potential-driven uptake) and potential hemolysis. However, the
moderate lipophilicity (𝑙𝑜𝑔𝑃𝑜𝑐𝑡= 2. 4 ) suggests lower risk of non-specific membrane disruption
compared to highly lipophilic quinones (𝑙𝑜𝑔𝑃 > 4 ).

**4.3 Methodological Advances: ST-eUS + PACF + ISD Pipeline**

**Advantages Over Traditional Approaches**

**a. ST-eUS vs. Standard Umbrella:** 2 - 3× improved convergence (RMSD = 1.8 vs. 4-6 kJ/mol)
enables confident PMF determination in heterogeneous membranes.

**b. Hummer PACF vs. RNEMD/MSD:** The Hummer PACF method extracts 𝐷⊥(𝑧) directly from
the umbrella sampling trajectories used for PMF, requiring zero additional simulation time—a
massive efficiency gain over RNEMD (which requires separate non-equilibrium trajectories) or
MSD (which requires long equilibrium sampling per window). Furthermore, PACF avoids the
potential for non-linear response artifacts present in high-force RNEMD or noise issues in MSD
at short timescales.

**c. Full ISD vs. Simplified Models:** Position-dependent 𝐷⊥ reveals 40-fold heterogeneity missed
by constant-D approximations. Our results show that assuming a constant D (e.g., 10⁻⁶ cm²/s)
would drastically underestimate the resistance of the core region and overestimate the resistance
of the water phase.

**Benchmarking** 𝑷𝒆𝒇𝒇 **Against Independent Approaches**

The magnitude of 𝑃𝑒𝑓𝑓= 0. 11 cm/s is consistent with ISD predictions for small lipophilic
molecules with comparable PMF barriers (10–15 kJ/mol): Bemporad et al. (2004) reported 𝑃𝑒𝑓𝑓=

10 −^4 − 10 −^2 cm/s for small neutral solutes in DPPC,^46 and for molecules with barriers in the few
𝑘𝐵𝑇 range, effective permeabilities from atomistic MD can reach 0.1–0.3 cm/s.^48 This convergence
across independent studies reinforces the robustness of the ISD framework for solutes with low-
to-moderate thermodynamic barriers.


**Limitations and Future Directions**

Despite these advances, several limitations warrant discussion. The CHARMM36m force field,
while well-validated for lipid phase behavior,^49 may not fully capture naphthoquinone-specific
electronic effects such as π-electron delocalization and keto-enol tautomerization; polarizable
models (AMOEBA, Drude) could improve the description of these subtle interactions.^50
Furthermore, the present 1D reaction coordinate averages over lateral heterogeneity and rotational
dynamics, and future 2D or 3D PMF calculations may reveal domain-specific permeation
pathways that are invisible in the current framework. On the experimental side, orthogonal
validation through Caco-2 permeability assays, PAMPA measurements, and isothermal titration
calorimetry for partition coefficients remains essential to bridge the gap between the computed
intrinsic permeability and the effective permeability observed in biological systems.

**4.4 Comparison with Experimental Permeability Data**

Since ISDM-derived intrinsic permeabilities (𝑃𝑒𝑓𝑓) systematically overestimate experimental
apparent permeabilities (𝑃𝑎𝑝𝑝) by 2–4 orders of magnitude,20, 44 direct numerical comparison

requires context.

Table permeability coefficients ( 2. Comparison of CNFD Intrinsic Permeability with Experimental Caco𝑃 -2 Data for Reference Compounds. Intrinsic
coefficients (𝑃 𝑒𝑓𝑓) were obtained from MD simulations using the ISD model; experimental apparent permeability
the empirically calibrated ISD correction factor (100𝑎𝑝𝑝) were measured in Caco-2 cell monolayers under stirred conditions. The –1000×) to the computed 𝑃 𝑃𝑎𝑝𝑝^ for CNFD is estimated by applying
partition coefficient. BCS classification follows FDA guidance. Abbreviations: PACF, position autocorrelation function; ISD, 𝑒𝑓𝑓. logP values refer to the intrinsic octanol-water
inhomogeneous solubility-diffusion model; est, estimated.

```
Compound MW (Da) logP 𝑷𝒆𝒇𝒇 cm/s)^ (MD, 𝑷𝒂𝒑𝒑 cm/s)^ (Caco -^2 , Class Ref
```
```
CNFD 226 2.4 0.11 (PACF) ~10⁻^5 – 10⁻^3 (est) High -
```
```
Water 18 - ~0.01–0.1 ~0.003–0.01 High 13
```
```
Codeine 299 1.1 ~0.01 (ISD) ~2 × 10⁻^5 High 14
```
```
Testosterone 288 3.3 - 5 .2 × 10⁻^5 High 51
```

```
Compound MW (Da) logP
```
```
𝑷𝒆𝒇𝒇 (MD,
cm/s)
```
```
𝑷𝒂𝒑𝒑 (Caco- 2 ,
cm/s) Class^ Ref^
```
```
Verapamil 455 3.8 - 3.8 × 10⁻^5 High 51
```
```
Mannitol 182 - 3.1 < 10⁻^5 (ISD) 1.8 × 10⁻^7 Low 9
```
CNFD's intrinsic 𝑃𝑒𝑓𝑓 (0.11 cm/s) exceeds the Caco- 2 𝑃𝑎𝑝𝑝 of all reference compounds by 3– 4
orders of magnitude (Table 1), consistent with the well-documented systematic overestimation of
the ISD framework. When correcting for the typical 100–1000× bias—attributed to the absence of
the unstirred water layer and the simplified membrane composition in MD—the predicted
experimental P_app falls in the range of 10⁻^5 to 10⁻^3 cm/s, comparable to testosterone (5.2 × 10⁻⁵)
and verapamil (3.8 × 10⁻⁵) and well above the BCS high-permeability threshold (>1 × 10⁻⁶ cm/s).

**Cross-Methodological Validation of Systematic Overestimation**

The systematic overestimation of simulated vs. experimental permeabilities is not an artifact of the
ISD framework. Using a fundamentally different approach—direct translocation counting from
unbiased atomistic MD—Jorgensen et al. (2022) showed that simulated permeabilities at 310 K
exceeded _in vitro_ and _in vivo_ values by up to 3–5 orders of magnitude.^48 Although their study
employed a brain microvascular endothelial cell (BMEC) bilayer rather than an intestinal
membrane, the overestimation arises from the same fundamental sources (absence of UWL,
membrane idealization, lack of active efflux), making the magnitude of the discrepancy
transferable as a first approximation.

Critically, the magnitude of the discrepancy depended on the free-energy surface (FES) topology:
solutes with a dominant central barrier (Group 1, analogous to CNFD's PMF profile with 𝛥𝐺𝑐𝑜𝑟𝑒=
+ 12 kJ/mol ≈ 4. 7 𝑘𝐵𝑇) showed ~3,000× overestimation, while double-well FES solutes (Group
2) showed ~15× overestimation. CNFD's FES—characterized by a dominant central barrier and
moderate interfacial partitioning—is topologically consistent with Groups 1–2, for which the
simulation-to-experiment ratio spans 15–3,000×. Applying this empirically calibrated range to
𝑃𝑒𝑓𝑓= 0. 11 cm/s yields 𝑃𝑎𝑝𝑝≈ 4 × 10 −^5 to 7 × 10 −^3 cm/s, bracketing the ISD-corrected


estimate and reinforcing CNFD's classification as a high-permeability compound. Collectively,
these findings recontextualize the computed 𝑃𝑒𝑓𝑓 as a measure of the intrinsic passive diffusion
ceiling—the maximum rate achievable in the absence of unstirred water layers, efflux transport,
glycocalyx sequestration, and enzymatic degradation—rather than a direct prediction of apparent
experimental permeability.

**5. CONCLUSIONS**

This study establishes a comprehensive mechanistic characterization of CNFD membrane
permeation through atomistic molecular dynamics simulations. The integrated ST-eUS/PACF/ISD
pipeline yielded an intrinsic permeability coefficient 𝑃𝑒𝑓𝑓= 0. 11 cm/s, which, when corrected

for the well-documented systematic overestimation of the ISD framework ( 102 − 104 ×), predicts
an experimental 𝑃𝑎𝑝𝑝 in the range of 10 −^4 to 10 −^3 cm/s—comparable to established high-

permeability reference compounds such as testosterone ( 5. 2 × 10 −^5 cm/s) and verapamil
( 3. 8 × 10 −^5 cm/s) and firmly above the BCS Class I/II threshold.

The permeation mechanism is governed by three synergistic factors. A relatively low
thermodynamic barrier (+12 kJ/mol, ~ 4. 7 𝑘𝐵𝑇) facilitates entry into the bilayer, driven by CNFD's
amphipathic tricyclic scaffold that enables favorable interactions with both lipid headgroups and
acyl chains. The free energy landscape exhibits a pronounced asymmetry that reflects the structural
anisotropy of the bilayer rather than non-equilibrium hysteresis, consistent with the converged
nature of the ST-eUS sampling. Most critically, the bilayer core dominates the total permeation
resistance (82%) through a compound thermodynamic-kinetic barrier where reduced diffusion
coincides with the maximum PMF, creating a rate-limiting bottleneck that cannot be captured by
constant-diffusion approximations.

The 40-fold spatial heterogeneity in diffusion coefficients revealed by the PACF method
underscores the necessity of position-dependent kinetic profiles for accurate permeability
prediction. This finding, combined with the cross-methodological validation against independent
translocation-counting simulations, demonstrates that the computed 𝑃𝑒𝑓𝑓 represents an intrinsic
passive diffusion ceiling—the maximum permeation rate achievable in the absence of unstirred
water layers, active efflux, and enzymatic degradation—rather than a direct prediction of apparent
experimental permeability. The ST-eUS/PACF/ISD pipeline, which extracts both thermodynamic
and kinetic information from the same umbrella sampling trajectories without additional


simulation cost, provides a rigorous and transferable framework for predicting membrane
permeability of complex molecules in heterogeneous lipid environments, and is readily applicable
to structural analogs of CNFD and other drug candidates of pharmacological interest.

**Funding**

This study was funded by resources from the Center for Innovation and Artificial Intelligence for

Health (CI-IA Saúde), in part with resources from the Fundação de Amparo à Pesquisa do Estado

de São Paulo (FAPESP) Process No. 2020/09866-4 and No. 2024/1483 6 - 8, the Fundação de

Amparo à Pesquisa de Minas Gerais (FAPEMIG) Process No. PPE- 00030 - 21 and UNIMED Belo

Horizonte.

**Acknowledgement**

We thank the Fundação de Amparo à Pesquisa do Estado de São Paulo (FAPESP) Process No.
2024/14836-8 for granting the scholarship and we thank the Coordenação de Aperfeiçoamento de
Pessoal de Nível Superior (CAPES) for the financial support for this research in the form of
payment of publication fees. The Coaraci Supercomputer for computer time (Fapesp grant
#2019/17874-0) and the Center for Computing in Engineering and Sciences at Unicamp (Fapesp
grant #2013/08293-7). TOC graphic created using Canva with AI-assisted tools.

## SUPPLEMENTARY MATERIAL

Supplementary Figures S1–S5 are provided as Supporting Information.

## Data and Software Availability

The molecular structure of CNFD 
(6b,7-dihydro-5H-cyclopenta[b]naphtho[2,1-d]furan-5,6(9aH)-dione) 
is provided as SMILES 
(c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2) and in 
machine-readable MOL2 and SDF formats in the Supporting Information.

All computational data and analysis scripts supporting this study are 
publicly available via Zenodo at 
https://doi.org/10.5281/zenodo.[DOI_PENDING]. The repository includes: 
(i) potential of mean force profiles and position-dependent diffusion 
coefficients; (ii) GROMACS input files (.mdp) for equilibrium MD, 
simulated tempering, and umbrella sampling simulations, including 
temperature ladder weights; (iii) CHARMM36m/CGenFF force field 
parameters for CNFD; (iv) Python scripts for inhomogeneous 
solubility–diffusion model calculations and figure generation; and 
(v) initial system coordinates (.gro) and topology files (.top).

Simulations were performed with GROMACS 2024.3. Analysis scripts 
require Python >= 3.11 with NumPy, SciPy, and Matplotlib. No 
proprietary data or software were used in this study.

## References

(1) Lipinski, C. A.; Lombardo, F.; Dominy, B. W.; Feeney, P. J. Experimental and computational
approaches to estimate solubility and permeability in drug discovery and development settings.
_Advanced drug delivery reviews_ **1997** , _23_ (1-3), 3-25.
(2) Sugano, K.; Kansy, M.; Artursson, P.; Avdeef, A.; Bendels, S.; Di, L.; Ecker, G. F.; Faller, B.;
Fischer, H.; Gerebtzoff, G. Coexistence of passive and carrier-mediated processes in drug
transport. _Nature reviews Drug discovery_ **2010** , _9_ (8), 597-614.
(3) Lipinski, C. A. Lead- and drug-like compounds: the rule-of-five revolution. _Drug Discov Today
Technol_ **2004** , _1_ (4), 337-341. DOI: 10.1016/j.ddtec.2004.11.007 From NLM.
(4) Bennion, B. J.; Be, N. A.; McNerney, M. W.; Lao, V.; Carlson, E. M.; Valdez, C. A.; Malfatti, M.
A.; Nguyen, T. H.; Lightstone, F. C.; Carpenter, T. S. Predicting a drug’s membrane permeability:
A computational model validated with in vitro permeability assay data. _The Journal of Physical
Chemistry B_ **2017** , _121_ (20), 5228-5237. DOI: 10.1021/acs.jpcb.7b02342.
(5) Dickson, C. J.; Hornak, V.; Pearlstein, R. A.; Duca, J. S. Structure–kinetic relationships of
passive membrane permeation from multiscale modeling. _Journal of the American Chemical
Society_ **2017** , _139_ (1), 442-452.
(6) O. Salas, C.; Faúndez, M.; Morello, A.; Diego Maya, J.; A. Tapia, R. Natural and synthetic
naphthoquinones active against Trypanosoma cruzi: an initial step towards new drugs for Chagas
disease. _Current medicinal chemistry_ **2011** , _18_ (1), 144-161.
(7) Navarro-Tovar, G.; Vega-Rodríguez, S.; Leyva, E.; Loredo-Carrillo, S.; de Loera, D.; López-
López, L. I. The relevance and insights on 1, 4-naphthoquinones as antimicrobial and antitumoral
molecules: A systematic review. _Pharmaceuticals_ **2023** , _16_ (4), 496.
(8) Kumar, S. P.; Mallya, P.; Jain, V. Naphthoquinones in the Treatment of Cancer. _Journal of
Pharmaceutical Sciences and Research_ **2020** , _12_ (4), 587-590.
(9) Hubatsch, I.; Ragnarsson, E. G.; Artursson, P. Determination of drug permeability and
prediction of drug absorption in Caco-2 monolayers. **2007** , _2_ (9), 2111-2119. From NLM.
(10) Kansy, M.; Senner, F.; Gubernator, K. Physicochemical high throughput screening: parallel
artificial membrane permeation assay in the description of passive absorption processes. _Journal
of medicinal chemistry_ **1998** , _41_ (7), 1007-1010.
(11) Ajao, F.; de Jong-Hoogland, D.; Ulmschneider, J. P.; Ulmschneider, M. B.; Lambden, E. In
Silico Prediction and Validation of the Permeability of Small Molecules Across the Blood–Brain
Barrier. _International Journal of Molecular Sciences_ **2026** , _27_ (3), 1427.
(12) Sousa, C. F.; Becker, R. A.; Lehr, C.-M.; Kalinina, O. V.; Hub, J. S. Simulated tempering-
enhanced umbrella sampling improves convergence of free energy calculations of drug
membrane permeation. _Journal of Chemical Theory and Computation_ **2023** , _19_ (6), 1898-1907.
DOI: https://doi.org/10.1021/acs.jctc.2c01162.
(13) Marrink, S. J.; Berendsen, H. J. Simulation of water transport through a lipid membrane.
**1994** , _98_ (15), 4155-4168. From NLM.
(14) Lee, C. T.; Comer, J.; Herndon, C.; Leung, N.; Pavlova, A.; Swift, R. V.; Tung, C.; Rowley,
C. N.; Amaro, R. E.; Chipot, C. Simulation-based approaches for determining membrane
permeability of small compounds. _Journal of chemical information and modeling_ **2016** , _56_ (4),
721 - 733.
(15) Votapka, L. W.; Lee, C. T.; Amaro, R. E. Two relations to estimate membrane permeability
using milestoning. _The Journal of Physical Chemistry B_ **2016** , _120_ (33), 8606-8616.
(16) Ribeiro, R. P.; Coimbra, J. T.; Ramos, M. J.; Fernandes, P. A. Diffusion of the small, very
polar, drug piracetam through a lipid bilayer: an MD simulation study. _Theoretical Chemistry
Accounts_ **2017** , _136_ (4), 46.
(17) Hub, J. S.; De Groot, B. L.; Grubmüller, H.; Groenhof, G. Quantifying artifacts in Ewald
simulations of inhomogeneous systems with a net charge. _Journal of chemical theory and
computation_ **2014** , _10_ (1), 381-390.
(18) Comer, J.; Schulten, K.; Chipot, C. Calculation of lipid-bilayer permeabilities using an average
force. _Journal of chemical theory and computation_ **2014** , _10_ (2), 554-564.


(19) Lapierre, J.; Hub, J. S. Converging PMF calculations of antibiotic permeation across an outer
membrane porin with subkilocalorie per mole accuracy. _Journal of Chemical Information and
Modeling_ **2023** , _63_ (16), 5319-5330.
(20) Hummer, G. Position-dependent diffusion coefficients and free energies from Bayesian
analysis of equilibrium and replica molecular dynamics simulations. **2005** , _7_ (1), 34. From NLM.
(21) Neale, C.; Bennett, W. F.; Tieleman, D. P.; Pomès, R. Statistical convergence of equilibrium
properties in simulations of molecular systems. **2011** , _7_ (12), 4175-4188. From NLM.
(22) Costa, E. M.; Carrão, D. B.; Bucci, J. L.; Oliveira, A. R.; Machado, T. M.; Ferreira, V. F.; Lima,
É. S.; Vasconcellos, M. C.; Magalhães, I. R. CYP450 Metabolism of a Semisynthetic
Naphthoquinone, an Anticancer Drug Candidate, by Human Liver Microsomes. _Journal of the
Brazilian Chemical Society_ **2022** , _33_ (10), 1145-1153.
(23) Neese, F. Software update: The ORCA program system—Version 5.0. _Wiley Interdisciplinary
Reviews: Computational Molecular Science_ **2022** , _12_ (5), e1606. DOI:
https://doi.org/10.1002/wcms.1606.
(24) Bayly, C. I.; Cieplak, P.; Cornell, W.; Kollman, P. A. A well-behaved electrostatic potential
based method using charge restraints for deriving atomic charges: the RESP model. _The Journal
of Physical Chemistry_ **1993** , _97_ (40), 10269-10280.
(25) Wang, J.; Wolf, R. M.; Caldwell, J. W.; Kollman, P. A.; Case, D. A. Development and testing
of a general amber force field. _Journal of computational chemistry_ **2004** , _25_ (9), 1157-1174.
(26) Vanommeslaeghe, K.; Hatcher, E.; Acharya, C.; Kundu, S.; Zhong, S.; Shim, J.; Darian, E.;
Guvench, O.; Lopes, P.; Vorobyov, I. CHARMM general force field: A force field for drug‐like
molecules compatible with the CHARMM all‐atom additive biological force fields. _Journal of
computational chemistry_ **2010** , _31_ (4), 671-690.
(27) Jo, S.; Kim, T.; Iyer, V. G.; Im, W. CHARMM‐GUI: a web‐based graphical user interface for
CHARMM. _Journal of computational chemistry_ **2008** , _29_ (11), 1859-1865.
(28) Izrailev, S.; Stepaniants, S.; Isralewitz, B.; Kosztin, D.; Lu, H.; Molnar, F.; Wriggers, W.;
Schulten, K. Steered molecular dynamics. In _Computational Molecular Dynamics: Challenges,
Methods, Ideas: Proceedings of the 2nd International Symposium on Algorithms for
Macromolecular Modelling, Berlin, May 21–24, 1997_ , 1999; Springer: pp 39-65.
(29) Kumar, S.; Rosenberg, J. M.; Bouzida, D.; Swendsen, R. H.; Kollman, P. A. The weighted
histogram analysis method for free‐energy calculations on biomolecules. I. The method. _Journal
of computational chemistry_ **1992** , _13_ (8), 1011-1021. DOI: https://doi.org/10.1002/jcc.540130812.
(30) Abraham, M. J.; Murtola, T.; Schulz, R.; Páll, S.; Smith, J. C.; Hess, B.; Lindahl, E.
GROMACS: High performance molecular simulations through multi-level parallelism from laptops
to supercomputers. _SoftwareX_ **2015** , _1_ , 19-25. DOI: 10.1016/j.softx.2015.06.001 From NLM.
(31) Neale, C.; Pomès, R. Sampling errors in free energy simulations of small molecules in lipid
bilayers. _Biochimica et Biophysica Acta (BBA)-Biomembranes_ **2016** , _1858_ (10), 2539-2548.
(32) Mills, R. Self-diffusion in normal and heavy water in the range 1-45. deg. _The Journal of
Physical Chemistry_ **1973** , _77_ (5), 685-688.
(33) Huang, J.; Rauscher, S.; Nawrocki, G.; Ran, T.; Feig, M.; De Groot, B. L.; Grubmüller, H.;
MacKerell Jr, A. D. CHARMM36m: an improved force field for folded and intrinsically disordered
proteins. _Nature methods_ **2017** , _14_ (1), 71-73. DOI: https://doi.org/10.1038/nmeth.4067.
(34) Jorgensen, W. L.; Chandrasekhar, J.; Madura, J. D.; Impey, R. W.; Klein, M. L. Comparison
of simple potential functions for simulating liquid water. _The Journal of chemical physics_ **1983** , _79_
(2), 926-935. DOI: https://doi.org/10.1063/1.445869.
(35) Darden, T.; York, D.; Pedersen, L. Particle mesh Ewald: An N log (N) method for Ewald sums
in large systems. _Journal of chemical physics_ **1993** , _98_ , 10089-10089.
(36) Bussi, G.; Donadio, D.; Parrinello, M. Canonical sampling through velocity rescaling. _The
Journal of chemical physics_ **2007** , _126_ (1). DOI: https://doi.org/10.1063/1.2408420.


(37) Parrinello, M.; Rahman, A. Polymorphic transitions in single crystals: A new molecular
dynamics method. _Journal of Applied physics_ **1981** , _52_ (12), 7182-7190. DOI:
https://doi.org/10.1063/1.328693.
(38) Hess, B.; Bekker, H.; Berendsen, H. J.; Fraaije, J. G. LINCS: A linear constraint solver for
molecular simulations. _Journal of computational chemistry_ **1997** , _18_ (12), 1463-1472.
(39) Cardenas, A. E.; Elber, R. Computational study of peptide permeation through membrane:
searching for hidden slow variables. _Molecular physics_ **2013** , _111_ (22-23), 3565-3578.
(40) Nitschke, N.; Atkovska, K.; Hub, J. S. Accelerating potential of mean force calculations for
lipid membrane permeation: System size, reaction coordinate, solute-solute distance, and cutoffs.
_The Journal of Chemical Physics_ **2016** , _145_ (12).
(41) Skaug, M. J.; Longo, M. L.; Faller, R. The impact of Texas Red on lipid bilayer properties.
_The Journal of Physical Chemistry B_ **2011** , _115_ (26), 8500-8505.
(42) Kinosita, K.; Kawato, S.; Ikegami, A. A theory of fluorescence polarization decay in
membranes. _Biophysical journal_ **1977** , _20_ (3), 289-305.
(43) Varma, M. V.; Steyn, S. J.; Allerton, C.; El-Kattan, A. F. Predicting Clearance Mechanism in
Drug Discovery: Extended Clearance Classification System (ECCS) Varma, Steyn, Allerton and
El-Kattan. _Pharmaceutical research_ **2015** , _32_ (12), 3785-3802.
(44) Awoonor-Williams, E.; Rowley, C. N. Molecular simulation of nonfacilitated membrane
permeation. _Biochimica et Biophysica Acta (BBA)-Biomembranes_ **2016** , _1858_ (7), 1672-1687.
(45) Sun, R.; Dama, J. F.; Tan, J. S.; Rose, J. P.; Voth, G. A. Transition-tempered metadynamics
is a promising tool for studying the permeation of drug-like molecules through membranes.
_Journal of chemical theory and computation_ **2016** , _12_ (10), 5157-5169.
(46) Bemporad, D.; Essex, J. W.; Luttmann, C. Permeation of small molecules through a lipid
bilayer: a computer simulation study. **2004** , _108_ (15), 4875-4884. From NLM.
(47) Machado, T. M. Otimização e Proposta de um Nanocarreador da Naftoquinona 6B,7-Dihidro-
5H-Ciclopenta[B]Nafto [2,1-D] Furano-5,6 (9AH)-Diona e Avaliação de seu Potencial
Farmacológico In Silico e In Vitro. Universidade Federal do Amazonas, Manaus, 2023.
(48) Jorgensen, C.; Ulmschneider, M. B.; Searson, P. C. Atomistic model of solute transport
across the blood–brain barrier. _ACS omega_ **2021** , _7_ (1), 1100-1112.
(49) Klauda, J. B.; Venable, R. M.; Freites, J. A.; O’Connor, J. W.; Tobias, D. J.; Mondragon-
Ramirez, C.; Vorobyov, I.; MacKerell Jr, A. D.; Pastor, R. W. Update of the CHARMM all-atom
additive force field for lipids: validation on six lipid types. _The journal of physical chemistry B_ **2010** ,
_114_ (23), 7830-7843.
(50) Lemkul, J. A.; Huang, J.; Roux, B.; MacKerell Jr, A. D. An empirical polarizable force field
based on the classical drude oscillator model: development history and recent applications.
_Chemical reviews_ **2016** , _116_ (9), 4983-5013.
(51) Artursson, P.; Karlsson, J. Correlation between oral drug absorption in humans and apparent
drug permeability coefficients in human intestinal epithelial (Caco‐2) cells. **1991** , _175_ (3), 880-

885. From NLM.


