## Molecular simulation of nonfacilitated membrane permeation☆

## Ernest Awoonor-Williams, Christopher N. Rowley⁎

Department of Chemistry, Memorial University of Newfoundland, St. John's, NL, A1B 3X7 Canada

## article info abstract

Article history:
Received 13 October 2015
Received in revised form 5 December 2015
Accepted 9 December 2015
Available online 17 December 2015

```
This is a review.
Non-electrolytic compounds typically cross cell membranes by passive diffusion. The rate of permeation is de-
pendent on the chemical properties of the solute and the composition of the lipid bilayer membrane. Predicting
the permeability coefficient of a solute is important in pharmaceutical chemistry and toxicology. Molecular
simulation has proven to be a valuable tool for modeling permeation of solutes through a lipid bilayer. In partic-
ular, the solubility-diffusion model has allowed for the quantitative calculation of permeability coefficients. The
underlying theory and computational methods used to calculate membrane permeability are reviewed. We also
discuss applications of these methods to examine the permeability of solutes and the effect of membrane
composition on permeability. The application of coarse grain and polarizable models is discussed. This article is
part of a Special Issue entitled: Membrane Proteins edited by J.C. Gumbart and Sergei Noskov.
© 2015 Elsevier B.V. All rights reserved.
```
Keywords:
Review
Membrane
Lipid bilayer
Permeation
Non-facilitated
Solubility-diffusion model
Molecular dynamics
Diffusion
PMF
Potential of mean force
Polarizable
Coarse grain

1. Introduction

One function of a biological membrane is to serve as a barrier be-
tween the cytosol and extracellular environment[1–3]. Intracellular
compartments like mitochondria, the nucleus, etc., are also enclosed
by membranes. The primary component of these membranes is am-
phiphilic lipids. Theselipids consist of a polar or ionic headgroup
and a tail that is comprised of one or more hydrocarbon chains.
The hydrophilicity of the headgroups and the hydrophobicity of
the tails cause the lipids to spontaneously self-assemble into planar
bilayers where the headgroups face the solution and the tails form a
hydrophobic interior layer.
Solutes crossing the membrane must pass through the nonpolar
lipid tail region of the membrane. Compounds that are more soluble
in bulk water than they are in the nonpolar membrane interior will
tend not to partition into the membrane. This simple mechanism allows
these thin bilayers (~40-50 Å thick) to provide an effective barrier for
highly water-soluble compounds like ions and sugars. In pure lipid bi-
layers, the rates of permeation of these species are very low. In

```
biological membranes, rapid permeation of these compounds can be fa-
cilitated by membrane proteins like channels or transporters[4–6].
Two distinct mechanisms have been proposed for permeation in the
absence of a protein facilitator: passage through a transient water pore
and direct permeation through the membrane[7]. Rarefluctuations in
the bilayer structure can form transient water pores that allow ionic
compounds to cross the bilayer while still solvated by water. This avoids
the high thermodynamic penalty for dehydrating the ion. The second
mechanism applies to non-electrolytic solutes, which can permeate di-
rectly through the membrane. This review will focus on molecular sim-
ulations of this second mechanism.
Many non-electrolytic compounds can permeate directly through
the membrane because there is a significant probability for them to par-
tition into the interior of the membrane. These compounds are general-
ly only moderately soluble in aqueous solutions due to thelack of strong
electrostatic interactions with water molecules. The London dispersion
attractions between these solutes and the lipid tails can be competitive
to their interactions with water, so the thermodynamic penalty for
these compounds to enter the interior of the membrane is attenuated
or even eliminated. To varying degrees, these compounds can undergo
direct permeation without facilitation by a transmembrane protein.
The rate of permeation of a solute across a membrane is defined by
itsflux (J), which gives the number of molecules that cross a unit area
of the membrane per unit time (e.g.,μmol/s/cm^2 ). Theflux is the
```
```
Biochimica et Biophysica Acta 1858 (2016) 1672– 1687
```
☆This article is part of a Special Issue entitled: Membrane Proteins edited by
J.C. Gumbart and Sergei Noskov.
⁎Corresponding author.
E-mail address:crowley@mun.ca(C.N. Rowley).

[http://dx.doi.org/10.1016/j.bbamem.2015.12.](http://dx.doi.org/10.1016/j.bbamem.2015.12.)
0005-2736/© 2015 Elsevier B.V. All rights reserved.

```
Contents lists available atScienceDirect
```
# Biochimica et Biophysica Acta

```
journal homepage:www.elsevier.com/locate/bbamem
```

product of the concentration gradient of the solute across the mem-
brane (ΔC) and the permeability coefficient (Pm),

J¼PmΔC: ð 1 Þ

Pmdepends on the type of permeating solute, the membrane
composition, and the conditions of permeation that occurs under
e.g., temperature. It has units of distance per unit time and is commonly
reported in cm/s. For a constant set of conditions and membrane compo-
sition, the permeability coefficient provides a measure of the intrinsic
membrane permeability of a solute.Pmis therefore the standard experi-
mental and computational measure of the permeability of a solute.

1.1. Experimental determination of permeability

A variety of experimental techniques are used to determine perme-
ability coefficients. One of the most general techniques uses a planar bi-
layer separating two cells. A concentration gradient is created between
the two cells and the change in concentration is measured after a time
interval. Several techniques have been used to measure the solution
concentrations, including radiolabeling[8],UV–vis spectroscopy[9],
and LC–MS[10].
The concentration of electrochemically-active species can be mea-
sured by selective microelectrodes near the surface of the membrane.
In some cases, the electrode measures the permeating species directly
(e.g., the permeation of K+[11]). Weak acids and bases typically
permeate in their neutral, conjugate form, but their permeation
can be measured by microelectrodes that detect the ionic forms
that are formed in the solution at the surface of the membrane. For
example, the permeability of ammonia has been measured by am-
monium-selective electrodes[12]. Similarly, the permeation of
many weak acids has been measured by pH-sensitive microelec-
trodes that detect the small changes in pH at the surface of the
membrane[13,14].H 2 O 2 permeability has been determined by an
O 2 -selective electrode by measuring concentrations of O 2 formed
by the reduction of H 2 O 2 inside the cell[15,16].
Magnetic resonance techniques can be used to study the permeabil-
ity of certain solutes. Electron paramagnetic resonance (EPR) can be
used to measure the permeability of solutes with unpaired electrons,
such asNO[17–19]and O 2 [20,21]. This technique is particularly power-
ful because the rate of diffusion at different depths within the mem-
brane can be measured.^1 Hand^17 O nuclear magnetic resonance
(NMR) has also been used to measure the rate of water permeation.
Water molecules that permeate into a liposome containing paramag-
netic metal complexes (e.g., Mn(II), Ln(III), or Gd(III)) will undergo a
rapid spin relaxation, allowing the rate at which water molecules
cross the membrane to be determined[22].
Fluorescence spectroscopy can be used to measure the perme-
ability of solutes that affectfluorophores loaded inside liposomes.
The transmembrane permeation of protons was measured by
the change influorescence of pyranine, a pH-sensitive dye[11].
Water permeability has been calculated from the increase in self-
quenching of carboxyfluorescein as the volume of the liposome de-
creases in response to osmotic pressure[23].Thepermeationof
thefluorophore itself can also be measured if thefluorescence is af-
fected by the contents of the liposome. For example, the permeation
of tetracyclines was measured by the observation of the enhanced
fluorescence of a Tet-repressor-bound tetracycline inside a liposome
[24]. The rate of permeation of aromatic-containing acids, like
salicylic acid, into liposomes has been measured by monitoring the
fluorescence of Tb3+-carboxylate complexes[25].
One limitation to permeability measurements using liposomes
is that stopped-flow devices are often used to create the concentra-
tion gradient between the solution and the interior of the liposome.
Pohl and coworkers noted that the mixing time associated with this

```
technique means that they cannot be used to study very fast rates
of permeation and are restricted to solutes wherePmb 10 -2cm/s
[26].
These techniques have a range of capabilities and limitations. Simple
planar-bilayer cells can be used across a range of solutes, provided that
permeation is slower than the solution mixing time. Liposomes loaded
withfluorescent reporters can also be used with slowly-permeating
solutes that can be measured byfluorescence spectroscopy. Microelec-
trode methods can be used when the concentration of the solute can
be measured electrochemically or can be measured indirectly by a
change in an equilibrium (e.g. pH), although this can involve compli-
cated kinetic models dueto multi-species equilibria and unstirredlayers
at the membrane–water interface[27,13,28].Magneticresonance
methods, like EPR and NMR, can only be used for select solutes.
The challenges associated with experimental permeability measure-
ments have encouraged the development of molecular simulation
methods that can support experimental results and provide insight
into trends in permeability.
```
```
1.2. Permeability models
```
```
Understanding the relationship between the chemical properties of
the solute and its permeability is important for predicting the toxicity
and pharmacokinetics of a compound[29–31]. Models for predicting
membrane permeability date back well over 100 years; publications
by Meyer in 1899 and Overton in 1901 established the relationship
between high rates of nonfacilitated membrane permeation and the
hydrophobicity of the solute[32,33]. Walter and Gutknecht quantified
this observation by showing that there is strong linear correlation be-
tween the log of the permeability coefficient and the log of water–alkane
partition coefficients for a wide range of neutral solutes[34].Thissup-
ports the Meyer–Overton rule that the rate of permeation is proportional
to the relative solubility of the solute in the apolar membrane interior vs
an aqueous solution.
Several experimental and theoretical models have been devel-
oped to predict permeability[35–37,29,30], with varying degrees
of success, but the advent of computer simulations have led to the
most significant developments. Molecular simulation methods for
lipid bilayers have made it possible to study the permeation of
solutes without direct empirical inputs. These simulations have pro-
vided atomic-scale interpretations of these data and quantitative
interpretations of permeability trends in terms of the solution ther-
modynamics and dynamics. Empirically-based principles of perme-
ation like the Meyer–Overton rule can now be interpreted within a
rigorous physical framework. This review presents some of the re-
search on the simulation of nonfacilitated permeation over the last
20 years. Interested readers may also be interested in a recent re-
view by MacCallum and Tieleman on simulations of small molecules
interacting with lipid bilayers[38]and a review by Orsi and Essex on
modeling permeability[39].
```
2. Development of the solubility-diffusion model

```
To develop a quantitative theory for nonfacilitated permeation, the
membrane is described asafluid environment that the permeant passes
through by Brownian motion. This model is consistent with direct mo-
lecular dynamics simulations of membrane permeation.Fig. 1shows
the trajectory of a O 2 molecule permeating through a DPPC bilayer.
The solute undergoesaneffectively randomwalk alongthez-axis before
exiting the opposite side of the membrane. The solute also undergoes
significant lateral motion inside the bilayer in thexyplane, but a rate
theory can be developed based on the netflux (J) of the solute along
thez-axis alone.
The dynamics of the solute are complicated by the inhomogeneity of
the bilayer, which varies in chemical composition and density along the
transmembrane axis,z. In the inhomogeneous solubility-diffusion
```

model, both the solute diffusivity (D(z)) and potential of mean force
(PMF,w(z)) vary as a function of the position of the solute along the
zaxis.w(z)isrelatedtothesolubilityofthesoluteatz,K(z)=
exp(−w(z)/kBT), so this model is commonly referred to as the
solubility-diffusion model.
The one-dimensional Nernst–Planck equation for a neutral solute in
an inhomogeneous medium[40,41]provides an expression for theflux
through a unit area of the membrane at depthz(J(z)),

```
JzðÞ¼−DzðÞ
```
```
dCzðÞ
dz
−CzðÞDzðÞ
```
```
dðÞwzðÞ=kBT
dz
; ð 2 Þ
```
whereC(z) is the concentration of the solute.
Multiplying both sides of the equation byew(z)/kBT/D(z)gives,

```
JzðÞewzðÞ=kBT
DzðÞ
¼−ewzðÞ=kBT
```
```
dCzðÞ
dz
−ewzðÞ=kBTCzðÞ
```
```
dðÞwzðÞ=kBT
dz
: ð 3 Þ
```
```
The right hand side of this equation can be combined into a single
differential,
```
```
JzðÞewzðÞ=kBT
DzðÞ
```
### ¼−

```
d
dz
```
```
CzðÞewzðÞ=kBT
```
### 

```
: ð 4 Þ
```
```
To determine theflux across the entire bilayer, this equation is
integrated with respect tozover the interval [−L/2,L/2] whereLis
the width of a bilayer centered atz=0,
ZL= 2
```
```
−L= 2
```
```
JzðÞewzðÞ=kBT
DzðÞ
dz¼−
```
### ZL= 2

```
−L= 2
```
```
d
dz
CzðÞewzðÞ=kBT
```
### 

```
dz: ð 5 Þ
```
```
Under steady-state conditions, theflux at any value ofzwill be con-
stant, soJcan be factored out of the integral. Through rearrangement
and simplification, the equation becomes,
```
### J

### ZL= 2

```
−L= 2
```
```
ewzðÞ=kBT
DzðÞ
```
```
dz¼−CzðÞewzðÞ=kBT
```
```
hiL= 2
−L= 2
: ð 6 Þ
```
```
IsolatingJon the left hand side and evaluating the bounds on the
integral on the right hand side gives,
```
### J¼−

### 1

### ZL= 2

```
−L= 2
```
```
ewzðÞ=kBT
DzðÞ
dz
```
```
CLðÞ= 2 ewLðÞ=^2 =kBT−CðÞ−L= 2 ewðÞ−L=^2 =kBT
```
```
hi
: ð 7 Þ
```
```
By definition,w(z)iszerointhesolutionoutsidethebilayer,so
w(L/2)=w(−L/2)=0. This gives thefinal form of the equation for
theflux,
```
### J¼−

### 1

### ZL= 2

```
−L= 2
```
```
ewzðÞ=kBT
DzðÞ
```
```
dz
```
```
½CLðÞ= 2 −CðÞ−L= 2 : ð 8 Þ
```
```
C(−L/2)−C(L/2) is the concentration difference across the bilayer
in the direction of the positiveflux,ΔC. By comparison to Eq.(1), the
permeability coefficient is,
```
```
1
Pm
```
### ¼

### ZL= 2

```
−L= 2
```
```
ewzðÞ=kBT
DzðÞ
dz: ð 9 Þ
```
```
Alternative derivations are available in Diamond and Katz[42]and
Marrink and Berendsen[43,44]. An elaboration that includes the orien-
tational degrees of freedom of the solute is presented in Ref.[45].
Several assumptions are made in this derivation. Theflux is assumed
to be under steady state conditions with a negligible concentration gra-
dient across the membrane. The membrane must be sufficiently lateral-
ly homogeneous so that meaningful averages ofw(z) andD(z) can be
determined. For example, a permeability rate that is governed by the
formation of a water-pore that allows passage of the solute would not
be well described by this model[7,46]. The solute dynamics are de-
scribed by Brownian motion, which is only valid for individual solute
molecules moving through high-friction environments on a reasonably
flat free energy surface. The permeation of a solute with a variable num-
ber of associated water molecules would also be affected by the rates of
hydration/dehydration inside the membrane and is not entirely consis-
tent with this model.
To calculatePmusing this theory,D(z)andw(z) must be determined
for the full width of the membrane. These data can then be used to eval-
uate the integral in Eq.(9)numerically. The bounds of the integration
are also ambiguous because the membrane interface is diffuse;w(z)
andD(z) must be calculated over a broad range so that the bounds on
the integral can be determined based on when these values plateau to
their bulk solution values. The practical aspects of calculating these pro-
files are presented in the following sections.
```
Fig. 1.2D representations of a 300 ps trajectory of an O 2 molecule permeating from the
lower interface (z= -20 Å) to the upper interface (z=20 Å) of a DPPC bilayer. Thez
axis corresponds to permeation across the bilayer, while thexandyaxes are in the
plane of the bilayer–water interface. The trajectory plotted in (a) and (b) show
permeation consistent with Brownian motion, with the solute moving back and forth
along thezaxis before reaching the opposite interface. Plot (c) shows that there is
significant lateral diffusion of the solute in thexy-plane during permeation.


3. Practical aspects

3.1. Simulation systems

Simulations of membrane permeability are typically performed with
periodic unit cells. A planar bilayer is constructed in the cell to form a la-
mellar system. Water layers are added above and below the bilayer. By
convention, the bilayer interface extends along thexyplane and thez-
axis corresponds to the transmembrane axis (a.k.a., the bilayer normal).
Recent simulations commonly include 60–200 lipids[47–49].Thewater
layers must be sufficiently thick so that periodic membrane–membrane
interactions are minimized and soD(z)andw(z) can be calculated at dis-
tances that are sufficiently far from the water–lipid interface to establish a
reference (i.e.,w(zbulk)=0). Studies have used simulation cells with var-
ious sizes, but bilayer surface areas in the (40–60)^2 Å^2 range and cell
heights of 80–110 Å in thezdimension are common. A typical simulation
cell is shown inFig. 2.
A wide range of forcefields have been used in recent permeation
simulations. The TIP3P[50]and TIP4P[51]water models are both pop-
ular. The Berger[52]and CHARMM36[53]lipid models have both been
used successfully. The permeating solutes have been described using
specificforcefields or generalized forcefields like GAFF[54],OPLS
[55], or CGenFF[56]. Polarizable and coarse grain models are also avail-
able. These are discussed inSections 5.1 and 5.2.

3.2. Calculation of the potential of mean force

The potential of mean force of the permeation of the solute along the
z-axis (w(z)) can be calculated using a range of free energy methods.
Thefirst PMFs calculated by Marrink and Berendsen used[43],

wzðÞ¼−

```
Zz
```
```
−L
```
```
hiFzðÞz^0 z 0 dz^0 ð 10 Þ
```
```
whereFz(z′) is the force on the solute along thez-axis when the solute is
constrained atz′.
To sample the ensemble average ofFz(z′), (〈Fz〉z′), the equations of
motion must be modified so that the solute is constrained to a value
ofz′. Thez-component of the force on the solute by the environment
are averaged over long MD simulations at a series of positions spanning
the membrane. The integral is numerically integrated to yieldw(z).
Most recent permeability simulations use umbrella sampling to
calculatew(z)[57,58]. In this method, a series of simulations are
performed with the solute restrained relative to the center of mass of
the membrane using a harmonic potential,
```
```
uiðÞ¼z
```
### 1

### 2

```
kz−z 0 ;i
```
###  2

```
; ð 11 Þ
```
```
whereui(z) is the potential energy of the restraint for simulationi,kis
the force constant of the restraint, andz0,iis the reference position
along thezaxis the simulation is biased to sample near.
These simulations are performed with values ofz0,iseparated by
regular intervals, such that a solute is simulated extensively at every
point spanning the membrane. The optimal choices of window spacing
and force constant (k) depends on the membrane composition, temper-
ature, and solute. Recent studies have used window spacings that vary
between 0.25 and 1.0 Å separations and force constants in thek=1.
to 7.2 kJ mol–^1 Å–^2 range[47,48,59]. In systems where the PMF varies
sharply withz, sections of the PMF may require more extensive sam-
pling[60], so additional windows at smaller spacings and stronger
force constants can be added in these regions[59].w(z) can be con-
structed from thedistributionssampled in thesesimulationsusingtech-
niques like Weighted Histogram Analysis Method (WHAM)[61–63]or
the multistate Bennett acceptance ratio estimator (MBAR)[63].
Neale et al. showed that umbrella sampling simulations for the
partitioning of arginine and isoleucine side chain models into a bilayer
required very extensive simulations to achieve sub-kcal convergence
[60]. This was particularly serious for the charged arginine group,
which required a 125 ns equilibration andμs length sampling per um-
brella sampling window to eliminate systematic errors. This was attrib-
uted to distortions in the bilayer that occur over long timescales. Even
the calculation of permeation PMFs of small nonpolar solutes requires
equilibration simulations that are several nanoseconds long and a sam-
pling period greater than 10 ns. Performing several independent simu-
lations from different initial configurations can help identify if the PMF
has reached convergence.
The slow convergence of permeation umbrella sampling simulations
can be addressed by enhanced sampling techniques. Hamiltonian-
exchange molecular dynamics allows neighboring windows of an um-
brella sampling simulation to periodically exchange coordinates[58,
64]. This can be applied to the calculation of membrane permeation
PMFs by allowing exchanges of neighboring umbrella sampling win-
dows along thezaxis. For example, exchanges are periodically
attempted between the simulation wherez 0 =4 Å and the simulation
wherez 0 =5 Å. Neale et al.[47]developed a Hamiltonian exchange
method for membrane permeation PMFs based on the virtual replica
exchange method of Rauscher et al.[65]. This method was found to
have 300% better sampling efficiency than conventional umbrella
sampling simulations.
Huang andGarcia applied theReplicaExchange with Solute Temper-
ing (REST) enhanced sampling method to the simulation of lipid bilay-
ers[66]. In this technique, the simulation of the bilayer is allowed to
undergo exchanges with simulations where the solute and bilayer are
coupled to different thermostats and lipid–lipid interactions are biased.
This allows rapid lateral diffusion of the lipids and could improve the
samplingof theconfigurational space of the permeatingsolutes. Jaäbeck
and Lyubartsev have found that metadynamics can help sample solute
conformational degrees of freedom, which allows better sampling of
the PMF of permeation[67].
```
Fig. 2.An example simulation cell used to simulate membrane permeation. A bilayer
section with a 62 Å × 62 Å surface area and containing 128 1,2-dimyristoyl-sn-glycero-
3-phosphocholine (DMPC) lipids is oriented in thexyplane of the cell. Lipid tails are
rendered in gray. Lipid heads are rendered in blue (choline) and orange (phosphate).
The bilayer is surrounded by water layers (red and white). A permeating molecule of
urea is at the center of the bilayer (magenta).


The permeation of large amphiphilic solutes is complicated by
the dynamics of secondary degrees of freedom. Even for small am-
phiphiles, like alcohols, the solute must undergo a“flip-flop”transi-
tion, where the hydrophilic head reorients to be directed towards
the opposing membrane interface when it passes through the bilay-
er interior. The transitions between these orientations can require
time scales greater than nanoseconds, so a conventional umbrella
sampling simulation along thezaxis may not provide an accurate
description of the permeation.
This samplingissue with amphiphilic solutes can be addressed by bi-
asing the simulation to sample the orientational degrees of freedom of
the solute. Jo et al. calculated the PMF for the transition of cholesterol
from one bilayer leaflet to the other by a 2D umbrella sampling simula-
tionof position of center of mass alongthez-axis and the tilt angle of the
solute with respect to the plane of the bilayer[68]. Comer et al. devel-
oped a method that incorporates the dynamics of the solute alongz
and its orientation with respect to thexyplane of the membrane
[69]. Similarly, Parisio et al. developed an extension to the solubility-
diffusion model where the rotation of the solute is explicitly included
[45]. Based on this model, Pariso, Sperotto, and Ferrarini concluded that
the predominant pathway for the permeation of a steroid involved its re-
orientation while in the top leaflet so that its headgroup points towards
the opposite side of the bilayer, then permeation along the z axis to
enterthelowerleaflet[70].

3.3. Calculation of the diffusivity profile

The solubility-diffusion model requires the calculation of the diffu-
sion coefficient of the solute as a function of the position of the solute
along thez-axis (D(z)). The Einstein equation allows the diffusion of
the solute to be calculated by performing an MD simulation and calcu-
lating the mean square displacement of the solute along thez-axis[71],

Dz¼

### 1

```
2 t
jjztðÞ−zðÞ 02
```
### DE

```
: ð 12 Þ
```
Alternatively, the Green–Kubo relation allows diffusion coeffi-
cients to be calculated from the integral of the velocity autocorrela-
tion function[72],

Dz¼

### Z∞

```
0
```
```
hivzðÞ 0 vzðÞt dt: ð 13 Þ
```
The inhomogeneity of a lipid bilayer makes it difficult to apply these
methods to the calculation ofD(z).These methods are not appropriate
for calculatingD(z) because they assume the solution is homogeneous,
so they cannot capture the variation ofDwith the position of the solute
alongz.
Hummer developed a method tocalculate position-dependentdiffu-
sion coefficients by sampling the frequency of transitions between posi-
tions along a coordinate in an equilibrium MD simulation[73].The
variation of solubility of the solute in the bilayer is a challenge for this
method. If the solubility of the solute is low at any point of the profile
(i.e.,w(z) is large), transitions across this part of the profile in an equi-
librium MD simulation will be rare. Very extensive MD simulations
would be needed to directly sample diffusion across the full bilayer ex-
cept for the most permeable solutes.
One direct method of calculatingD(z)usesarelationfrom
fluctuation–dissipation theory to calculateD(z)usingtheautocorre-
lation function (ACF) of the force on the solute when it is constrained at
positionzalong the axis[72],

DzðÞ¼^0

```
ðÞRT^2
Z∞
```
```
0
```
```
hiδFzðÞz^0 ; 0 δFzðz^0 ;tÞdt
```
```
: ð 14 Þ
```
```
Here,δFz(z′,t) is the deviation of the force on the solute along thez
axis at positionz′from the average force (δFz(z,t)=Fz(z,t)−〈Fz(z′)〉).
In practice, these calculations make use of the same type of simula-
tions that can be used to calculate the PMF from the integral of the av-
erage force (Eq.(10)). The drawback of this method is that most MD
codes would have to be modified in order to do these calculations. The
equations of motion of the MD integration algorithm must be modified
to constrain the solute to a particular value ofz[74]. Most standard sim-
ulation codes must also be modified to output the time series of the
force on a single molecule.
Alternative techniques for calculatingD(z) are provided by solutions
to the Generalized Langevin Equation (GLE) for a harmonic oscillator.
Consider a simulation where the permeant is restrained at some value
ofzalong the transmembrane axis using a harmonic potential
(i.e., Eq.(11)). The motion of the solute can be modeled as a har-
monic oscillator where the rest of the system serves at its frictional
bath. The GLE expression for the dynamics of this oscillator is,
```
```
m€z¼−kz−z 0 ;i
```
### 

```
−m
```
```
Zt
```
```
0
```
```
z_ðÞτMtðÞ−τdτþRtðÞ ð 15 Þ
```
```
whereR(t) is the random force that originates from the degrees of
freedom orthogonal toz.M(t)isthememorykernel,whichreflects the
frictional forces on the solute. Beginning from this equation, Woolf and
Roux derived an expression for the diffusion coefficient at〈z〉iin terms
of the Laplace transform of the velocity ACF (^Cðs;ziÞ)[75–77].
```
```
Dzi¼hizi
```
### 

```
¼lim
s→ 0
```
```
−Cs^ðÞ;zi δz^2
iz_
```
```
2
```
### DE

```
i
Cs^ðÞ;zi shiδz^2 iþhiz_i=s
```
### 	

```
−hiδz^2 iz_^2
```
### DE

```
i
```
```
: ð 16 Þ
```
```
Because this equation has a singularity ats=0, the limit cannot be taken
directly. Instead, the Laplace transform must be performed numerically
for a series of values ofsand then the value ofs=0 must be extrapolated
from these points.
Hummer derived a simpler expression based on this theory that re-
latesD(z) to the variance ofzand the correlation time (τ)[73],
```
```
Dzi¼hizi
```
### 

### ¼

```
varðÞz^2
τ
: ð 17 Þ
```
```
τis calculated from the integral of the position ACF (Czz(t)).
```
```
τ¼
```
### Z∞

```
0
```
```
CzzðÞtdt ð 18 Þ
```
```
Czzcan be calculated by direct summation of pairs over the time series
[78],
```
```
CzzðÞ¼t hi¼δz0ðÞδzðÞt
```
### 1

```
nsamples
```
```
nsamplesX
```
```
i¼ 0
```
```
δzðÞiδzðÞtþi ð 19 Þ
```
```
whereδz(t)=z(t)−〈z〉.
Zhu and Hummer presented a further simplification that avoids cal-
culation of a correlation function[79]. In this method,τis calculated
from the variance of the mean value (z) and the interval of the time se-
ries data points (Δt),
```
```
τ≈
```
```
nvarðÞz
varðÞz
```
### − 1

### 

```
Δt
2
: ð 20 Þ
```
```
zcan be calculated using the block averaging method of Flyvbjerg
Petersen[80]. This provides perhaps thesimplestmethod for calculating
D(z) from time series data, although the analysis of the time series to
calculateD(z) using any of these methods is small in comparison to
the cost of performing the MD simulations to generate the time series.
```

A key advantage of these methods is that they only require that the
solute be restrained at a point alongzwith a harmonic potential with a
reference position relative to the center of mass of the bilayer. This type
of restraint is simple to implement and is available in most molecular
dynamics codes. The diffusivity profile of a solute can be calculated by
performing a series of MD simulations where the solute is restrained
to positions at regular intervals along thezaxis (e.g., 1 Å apart). This
procedure is directly analogous to the umbrella sampling simulations
using harmonic restraints that are used to calculatew(z). In principle,
both properties could be calculated from the same simulations. A
time-series of thezposition of this solute is collected from each simula-
tion, which is then used to calculate the ACF.
In practice, the calculation ofD(z) is highly sensitive to the equilibra-
tion of the system and the length of sampling. Multiple simulations that
are several nanoseconds long are needed to calculate well-converged
ACFs. The spring constants of the harmonic potential (k) can affect the
results because the description of the system with the GLE is based on
the system acting as a harmonic oscillator in a frictional bath. Deviations
away from this harmonic-oscillator model due to the effect of a rough
underlying free energy surface can introduce biases. Hummer also
showed thatD(z) varies with the length of the interval the ACF is inte-
grated over[73]. Lastly, irregularities in the bilayer structure and the
formation of water clusters around the solute can lead to large varia-
tions inD(z). Improved methods for calculating position-dependent dif-
fusivity profiles are an active subject of investigation[81,82].

4. The solubility-diffusion model in practice

4.1. Interpreting permeation profiles

4.1.1. Bilayer regions
The diffusion and PMF profiles calculated by Marrink and Berendsen
illustrated how the bilayer environment varies with depth[43,83].The
bilayer was divided into four overlapping regions that have different
structural and chemical interactions with solutes, so the solutes will dif-
fuse at different rates and have different solubility in these regions. The
center of the bilayer is used as the point of reference (z=0).Thegiven
ranges ofzare approximate values for the DPPC bilayer example used in
this review.

- Region I: |z|N25 Å. The bulk solution. This region is primarily liquid
    water, with a small component of lipid headgroups.
- Region II: 17 Åb|z|b25 Å. The lipid headgroups. These are typically
    solvated by water molecules.
- Region III: 10 Åb|z|b17 Å. The upper portions of the lipid tails, acyl
    groups, and lower portions of the head groups.
- Region IV: |z|b10 Å. The interface of the lipid tails of the two opposing
    monolayers at the center of the bilayer.

These regions will be used to describe sections of the potential of
mean force and diffusivity profiles discussed in the following sections.
Marrink and Berendsen compared the PMFs of O 2 and H 2 Oastheproto-
typical examples of hydrophobic and hydrophilic permeants, respec-
tively[83]. These calculations were reproduced here using current
models and simulation lengths (Fig. 3). The technical details of these
simulations are included inAppendix A.

4.1.2. Potential of mean force
The PMF,w(z)(a.k.a.,ΔG(z)), is the reversible work needed to move
the solute from solution to the positionzon the transmembrane axis.
The PMF corresponds to the relative solubility of the permeant in solu-
tion vs the membrane interior; a positive PMF indicates that the solute
is less soluble at this point in the membrane than it is in bulk solution,
while a negative PMF indicates that it is more soluble. A highly positive
PMF inside the membrane results in a small permeability coefficient,

```
consistent with a low probability of the solute partitioning inside the bi-
layer to this position.
Hydrophobic solutes like O 2 have a small increase in the PMF at the
water–lipid interface. The PMF drops once the solute reaches the ester/
tail regions (Regions III & IV). For many hydrophobic solutes, the PMF
reaches a minimum atz=0 Å, indicating that these hydrophobic com-
pounds will concentrate at the center of the bilayer. The thermodynam-
ic driving force for this effect was investigated by MacCallum et al. by
decomposing the PMF of hexane permeation into enthalpy and entropy
components[59]. Although the PMF across the bilayer was broad and
flat, with a minimum at the center, the entropy and enthalpy compo-
nents of the PMF varied significantly as the solute moved across the bi-
layer. The enthalpy component disfavors partitioning of hexane at the
center of the bilayer where it has weaker intermolecular interactions
with the lower-density lipid tails, but this is counteracted by a more fa-
vorable entropy term because the solute has greater configurational
freedom in thefluid-like bilayer center.
The PMF of water is typical for the permeation of a polar solute. The
PMF of permeation for hydrophilic solutes do not show large changes in
```
```
Fig. 3.The diffusivity (D(z), top) and potential of mean force (w(z), bottom) of H 2 OandO 2
permeating through a DPPC bilayer.The curves forH 2 O are shownin blue while the curves
for O 2 are shown in red. Simulations were performed at 323 K. The CHARMM36 lipid
model and TIP3P water models were used. The PMF profiles were calculated from
20 ns H-REMD umbrella sampling simulations. The diffusivity profiles were calculated
from the average of six 4 ns MD simulations using Eq.(17).
```

the headgroup or ester regions. These regions are easily accessible by
the solvent, so the solutes are largely hydrated in these regions and
can have stabilizing interactions with the head groups. The PMF
increases abruptly when the solute enters the lipid chain region of the
membrane (Region III). The PMF reaches a maximum in the lipid tail re-
gion (Region IV) that extends over 10 Å.
Permeation of charged and hydrogen-bonding solutes shows the most
distinct PMFs, with a sharp peak at the center of the bilayer. These com-
pounds remain partially hydrated by afinger of water molecules that
extends from the headgroups into Regions III & IV. In permeation simula-
tions of ionic compounds like Na+,Cl–[84], methylammonium[85],and
methylguanidinium[60,86,87], the solute remains hydrated by a cluster
of water molecules even at the center of the bilayer. Sampling the PMF
is particularly challenging because various hydration states must be sam-
pled. Because of this variable hydration, the motion of the solute cannot
be reliably described as Brownian motion of a single particle, so the
solubility-diffusion model is not necessarily a valid means to calculate a
permeability coefficient. Nevertheless, the PMF can still be interpretively
useful.
In one of the most extensive studies of nonfacilitated ion perme-
ation, Vorobyov et al. used simulation and electrophysiological experi-
ments to explore the permeation mechanisms of Na+,K+,Cl–,and
GuanH+[88]. The PMFs were largely similar despite differences in size
and charge, yielding similar membrane permeabilities that agree semi-
quantitatively with experiments in terms of magnitude and selectivity.
The hydration of the ions inside the membrane negates the differences
in the ion solvation energy that would be dominant in a traditional
solubility-diffusion permeation mechanism. This led them to propose
that permeation of ionic compounds occurs through a distinct, ion-
induced permeation mechanism, where the ion induces a deforma-
tion in the membrane that allows the ion to permeate without
being desolvated.

4.2. Connection to partition coefficients and the Meyer–Overton rule

A central tenet of the solubility-diffusion model is the concentration
at a given point,z, is determined by the equilibrium between the solute
partitioning to the positionzin the bilayer layer and the solution.

wzðÞ¼−RTlnKeqðÞz: ð 21 Þ

Due to the exponential dependence onw(z) and the tendency for
w(z) to have a broad plateau at the center of the membrane, the perme-
ability coefficient of a solute is largely determined by the value where
w(z) is a maximum. This suggests a proportionality between the log of
the permeability coefficient and the equilibrium constant for the solute,

```
logPm∝lnKeqðÞzcenter: ð 22 Þ
```
As a solvation environment, the interior of the membrane is similar
to a liquid alkane, so the equilibrium constant between the solvent and
the center of the membrane will in turn be proportional to the alkane/
water partition coefficient (P),

KeqðÞzcenter∝Palkane=water¼
½solutealkane
½solutewater

```
: ð 23 Þ
```
Notethedifference betweenthepermeability coefficient,Pm, andthe
partition coefficient,P.Pmgives the rate offlux of a solute across the
membrane through Eq(1)and has units of distance per unit time. The
partition coefficient is a measure of the relative concentration of the
solute in two phases and is dimensionless.
The octanol/water and hexane/water partition coefficients are com-
monly used as measures for the degree to which a solute will partition
into the membrane interior. It has been suggested that the octanol/
water partition coefficient is a better measure for partitioning into

```
the lipid headgroups than the membrane interior[89].Walterand
Gutknecht showed that the hexadecane/water partition coefficient has
the strongest correlation to membrane permeability, with a correlation
coefficient ofr=0.950[34]. Based on this, the permeability coefficient
and the alkane/water partition coefficients are closely related
(i.e. logPm∝logPhexadecane/water), which provides a theoretical basis
for the Meyer–Overton rule.
```
```
4.2.1. Diffusivity profiles
The diffusivity profiles of solutes follow some general trends. The
diffusivity is high at the center of the membrane where the lipid tails
are disordered andfluid-like. The diffusivity drops significantly in
Region III, where the lipid tails are ordered and undergo slow rear-
rangements[90]. The diffusivity remains at a depressed value in
the headgroup/water interface region, but increases again when
the solute enters the solution (Region I). It should be noted that
the diffusivity in the solution region will generally be overestimated
by a factor of 2–3 when the TIP3P water model is used because this
model has an erroneously low viscosity[91].
The diffusivity of larger permeants tends to be smaller than for
smaller permeants. InFig. 3, the diffusivity of the diatomic O 2 is system-
atically smaller than for H 2 O, which has only one non-hydrogen atom.
This can be interpreted using the Stokes–Einstein equation[71],
```
### D¼

```
kBT
6 πηr
; ð 24 Þ
```
```
which predicts that the diffusion coefficient of a solute in solution is in-
versely proportional to the molecular radius,r.TheStokes–Einstein dif-
fusion coefficient also has an inverse dependence on the viscosity of the
solvent (η), which predicts that solutes would diffuse more rapidly in
low-friction regions of the bilayer.
Broadly speaking, the diffusivity of a solute varies by a factor of 5– 6
across the bilayer. While this is a significant difference, the solubility-
diffusion model permeability coefficient is only linearly dependent on
theD(z). As a result, the permeability of a solute is less sensitive to
D(z)thanitistow(z), which has an exponential dependence. Further-
more, the high diffusivity in Region IV largely cancels the low diffusivity
in Regions II & III. This generally supports the strategy of many re-
searchers who have interpreted trends in permeability based only on
thePMF;however, quantitative comparison to experimentalpermeabil-
ity coefficients still require accurate calculations of the diffusivity
profiles.
```
```
4.3. Applications of the solubility-diffusion model
```
```
The 1994 paper by Marrink and Berendsen on the calculation of per-
meability coefficients from molecular simulation has been cited more
than 500 times as of 2015[43]. The model has been used to describe
the permeation of solutes ranging from gases to nanoparticles.Table A.
inAppendix Asummarizes 88 papers where membrane permeability is
studied using molecular simulation.
Although many studies have focused on qualitative analysis of mem-
brane permeability, there are many examples of quantitative calcula-
tions using the solubility-diffusion model. Orsi and Essex reported one
successful example where the permeability ofβ-blocker drugs was cal-
culated[92]. A dual-resolution model was used to calculate permeabil-
ity rankings of alprenolol, atenolol, pindolol, progesterone, and
testosterone through DMPC lipid bilayers. In general, the permeability
coefficients were predicted within an order of magnitude.
Another study by Riahi and Rowley employed the solubility-
diffusion model to explain the high membrane permeability of hydro-
gen sulfide (H 2 S). In this study, the authors employed all-atom polariz-
able molecular dynamics simulations to compute the permeability of
H 2 O and H 2 S through a DPPC lipid bilayer. The calculated membrane
```

permeability coefficients for both permeants were in good agreement
with the experimental values.
Holland and coworkers studied the permeability of molecular oxy-
gen and trace amine p-tyramine (charged and neutral) through model
phosphatidylcholine(PC) lipid bilayers[93]. Thepermeability of oxygen
was studied at two temperatures, 323 K and 350 K, while that of p-
tyramine was studied at 310 K. The PMF and diffusion coefficient,
D(z), for the permeants were obtained using non-equilibrium work
methods, which in turn were used to calculate the permeability coeffi-
cient of the permeants using the solubility-diffusion model. The cal-
culated permeability coefficients for the selected permeants were
in good agreement with experimental permeability of similar lipid
bilayers.

4.4. Effect of cholesterol content

One of the most significant contributions of the solubility-diffusion
model has been in understandingthe effect of cholesterol on membrane
permeability. Cholesterol is a major component of eukaryotic cell mem-
branes and has a large effect on membrane permeability. Generally, sol-
utes permeate membranes with higher cholesterol content at lower
rates[94–96].
One of the earliest simulation studies on the effect of cholesterol
content on membrane permeability was reported by Jedlovszky and
Mezei[97]. Simulations of 8 solutes (H 2 O, O 2 ,CO,CO 2 ,NO,NH 3 ,CHCl 3 ,
and formamide) through DMPC bilayers with varying cholesterol con-
centrations indicated that changes in the PMF led to lower rates of per-
meation. A later study by Hub et al. found that the PMF for the
permeation of ammonia and carbon dioxide was increased when the
cholesterol contentof themembrane washigh[98]. The effectof choles-
terol on the permeation of drug molecules has also been studied.
Eriksson and Eriksson investigated the influence of cholesterol on the
membrane permeability properties of the photodynamic drug,
hypericin, and its mono- and tetra-brominated derivatives. The authors
found that the calculated rate of permeation was lower at high choles-
terol content due to higher PMF barriers[99].
Several simulation studies have examined the effect of bilayer cho-
lesterol content on water permeation, which also decreases at high cho-
lesterol content[23]. Saito and Shinoda explored the effect of
cholesterol content on the water-permeation PMFs of DPPC and PSM
lipid bilayers[100]. They found that with increasing cholesterol concen-
tration, both DPPC and PSM lipid membranes displayed an increased
PMF for water permeability; although the effect was more prominent
in thePSM bilayers with 30mol% of cholesterol content. Similarly, Issack
and Peslherbe examined the influence of cholesterol on the PMF and
diffusivity profiles for transmembrane water permeation[101]. They
found that the PMF in Region III was significantly increased when the
cholesterol content was high. A small decrease in diffusivity in Region
IV had a secondary contribution.
Wennberg et al. reported a comprehensive study of the effect of cho-
lesterol on permeation[48]. The PMFs for solute permeation across 20
different lipid membranes containing oneof four types of phospholipids
(i.e., DMPC, DPPC, POPC, POPE) and cholesterol content that varied from
0 to 50 mol% were computed. The general trend from this study was
that thePMFs for solute permeationwereincreasedwhen thecholester-
ol content was high, particularly in Region III, where the ring structure
of cholesterol preferentially partitioned. Cholesterol is relatively rigid
and packs tightly into the lipid tails, resulting in strong London disper-
sion interactions between the lipids and the cholesterol. A permeating
solute disrupts these interactions and is generally unable to pack into
the lipid tails as tightly as can cholesterol. As a result, the PMF for a sol-
ute permeating through Region III of a cholesterol-containing bilayer is
increased, which decreases the rate of permeation. A subsequent study
by Zocher et al. found the diffusivity of permeating solutes were gener-
ally independent of cholesterol content and changes in the PMF were
the dominant effect on permeation rates[102].

```
4.4.1. Lipid composition
The effect of lipid composition of permeation has also been studied
computationally. These studies have primarily used model amino acid
side chains as the solutes because the partitioning of side chains into
the interior of a membrane is relevant to membrane protein structure
and function.
One notable study by Li et al. investigated the role of membrane
thickness in saturated phosphatidylcholine (PC) lipid bilayers[85].
The authors calculated the PMFs for the permeation of arginine side
chain analog MguanH+ across PC lipid bilayers with increasing thick-
ness (DSPC, DPPC, DMPC, DLPC, and DDPC). The authors proposed that
an ion-induced defect mechanism is the principal means of arginine
translocation within lipid bilayers with lipid tails up to 18-carbons in
length (e.g. DSPC). For thicker bilayers, the solubility-diffusion mecha-
nism is preferred.
Theresults for protonated methylguanidinum (MguanH+), a model
for an arginine side chain, were particularly significant. For all lipid bi-
layers used in the study, similar membrane deformations were ob-
served for MguanH+ translocation; where water and lipid head
groups are drawn into the hydrophobic core of the bilayer. The free en-
ergy barrier for MguanH+ translocation in lipid bilayers display a sys-
tematic dependence on membrane thickness with predictable shifts
between bilayers of increasing thickness. Narrow transmembrane
pores and corresponding plateaus in free energy profiles are observed
for MguanH+ translocation acrossthinmembranes(DDPC,DLPC)sug-
gesting an unfavorable energetic cost for burying an arginine residue
into a thin bilayer; afinding that is consistent with experimental mea-
surements[103]. This work indicates that membrane thickness plays an
important role in the membrane partitioning of charged amino acid
side chains.
The effect of lipid headgroup and tail length of side chain partitioning
was also studied by Johannson and Lindahl using molecular simulation
[104]. The PMFs for permeation of 8 side chain models (Asp, Glu, Arg,
Lys, Ser, Trp, Leu, and Phe) was calculated for six different types of bilayer
(DMPC, DOPC, DOTAP, POPC, POPE, and POPG) with different head and
tail groups. The PMF barriers of polar and charged groups were higher
and broader for thicker membranes, but PMF barriers for hydrophobic
groups were lower. The charge of the lipid head group had a large effect
on the permeation of charged compounds. The barriers for Glu and Arg
side chains increased as the lipids were changed from cationic, to zwitter-
ionic, to anionic headgroups.
```
5. Innovations in modeling permeation

```
5.1. Polarizable models
```
```
Permeating solutes pass from the polar aqueous phase through the
nonpolar membrane interior. In the course of permeation, the dielectric
constant changes fromє=78 in bulk water toє=2 in the lipid tail re-
gion. Polarizable solutes can experience a large induced polarization
when dissolved in liquid water. This polarization effectively disappears
when the solute moves to the nonpolar membrane interior. For solutes
that can hydrogen-bond with water, this change in polarization is even
more significant because the solutes experience a large electricfield
from the water molecules. Most simulations to date usefixed atomic
charges to describe electrostatic interactions, so they are incapable of
describing the effects of induced polarization.
Forcefields that include the effects of induced polarization are grad-
ually becoming available. A variety of polarizable models for biomole-
cules have been developed, including the Drude[105,106], CHarge
EQuilibration Method (CHEQ)[107], and the Atomic Multipole Opti-
mized Energetics for Biomolecular Simulation (AMOEBA) models
[108]. Drude models are attractive for bilayer simulations because of
their efficiency; polarizability is incorporated by tethering charged
“Drude”particles to non-hydrogen atoms and propagating their
```

positions dynamically (seeFig. 4), so there is noadditional iterative pro-
cess to calculate the charge distribution.
To date, only a handful of polarizable forcefields for lipids are avail-
able. Davis et al. reported a CHEQ polarizable model for DPPC lipids
[109]. Separately, Robinson has developed a Drude model forcefield
for cholesterol and sphingomyelin[110]. Harder et al. developed a
Drude polarizable model for DPPC to model the lipid monolayer–air in-
terface[111]. Chowdhary et al. refined this model to describe DPPC bi-
layers[112]. It should be noted that this Drude DPPC model is actually
less accurate in describing the lipid head group area and order parame-
ters than the nonpolarizable CHARMM36 model[112], although this
can likely be addressed by further refinement of the forcefield
parameters.
A simulation of water permeation through a DMPC bilayer using a
CHEQ model was reported by Bauer et al., who found the barrier in the
PMF using various CHEQ polarizable models to be in the 19–23 kJ/mol
range[113]. This barrier is somewhat lower than the 26–30 kJ/mol bar-
riers reported in other simulations[113]. The permeability coefficient
was not calculated in this study, so this result cannot be directly tested
by comparison to the experimental value. There was a large change in po-
larization of the permeating water molecule; the dipole moment of water
dropped from 2.6 D in bulk water to 1.88 D at the bilayer center.
Riahi and Rowley simulated the permeation of H 2 O and H 2 Sthrough
a DPPC bilayer using the Drude polarizable model[49].Theaveragedi-
pole moment of H 2 O decreased from 2.5 D to 1.9 D when it crossed into
the center of the membrane interior, but the average dipole moment of
H 2 S only decreased from 1.2 D to 1.0 D. This is contrary to the trend in
solute polarizability, as H 2 S has a polarizability of 3.6 Å^3 , while water
has a polarizability of 1.45 Å^3 (Fig. 5). Counter-intuitively, molecules
that are highly polarizable will not necessarily be strongly polarized in
liquid water because high polarizability correlates to larger molecular
radii. In the case of H 2 S, the modest polarity and large radius of the sul-
fur atom precludes hydrogen bonding or other kinds of close-range po-
larizing interactions with water. Induced polarization is most significant
in molecules that have a large static dipole moment and form hydrogen
bonds with water molecules.
Although the rigorous inclusion of induced polarization is desirable
conceptually, the results from simulations using polarizable models
are not necessarily more accurate. For instance, the water-permeation

```
PMF calculated using the Drude model is very similar to that calculated
using many nonpolarizable models. Nonpolarizable forcefields are
often parameterized to reproduce the experimental solvation free ener-
gies of solutes. These energies correspond to the change in Gibbs energy
when the solute is transferred from the gas phase to liquid water, which
involves a similar change in solute polarization to what occurs during
membrane permeation. These nonpolarizable models will have the ef-
fect of induced polarization“baked in”through the parameterization,
so the PMF barrier will be similar despite the neglect of induced polari-
zation. For example, the permanent dipole moments of molecules de-
scribed with the nonpolarizable GAFF model are systematically larger
than the experimental gas phase values because of a systematic bias in
the quantum chemical method used to assign the atomic charges[54,
114]. In effect, this method of parameterization mimics the effect of in-
duced polarization, although the physical basis for this is not entirely re-
alistic.Likewise,the accuracy of a polarizablemodel is only asgood asits
parameterization.
Polarizable forcefields can provide some other advantages for
modeling permeation. Because of the larger parameter space and
more physically realistic description of the system, they can be parame-
terized to describe a greater range of properties with greater accuracy.
For instance, the SWM4-NDP Drude polarizable water model provides
good descriptions of the dielectric constant and diffusion coefficients
of water[115]. Some popular nonpolarizable water models, like TIP3P,
are significantly in error for the calculation of these properties. The
water permeation rate calculated by Riahi and Rowley using the
Drude model was in quantitative agreement with the experimental per-
meability rates,suggestingthat the solubility-diffusion model combined
with a Drude polarizable forcefield is an effective method for modeling
permeation[49]. Developing lipid models for use with more accurate
nonpolarizable water models, like TIP4P/2005[116,117], would address
some of these limitations without requiring the use of polarizable
models. Future development of both polarizable and nonpolarizable
models for membrane permeation would benefit from being validated
against the solvation energies and diffusion coefficients of the solutes
in water and the liquid alkanes used to parameterize the lipid tails.
There are also several drawbacks associated with the use of polariz-
able force fields. The number of molecules that have been
```
Fig. 4.A schematic of the SWM4-NDP Drude polarizable water molecule. Each water
is comprised of three atomic centers (an oxygen and two hydrogens), a massless
“lone-pair”particle is constrained to a position along the H–O–Hbisector,andanegatively
charged“Drude”particle that is tethered to the oxygen atom with a harmonic potential (red).

```
Fig. 5.The dipole moments of H 2 O (blue) and H 2 S (green) solutes permeating across a
DPPC bilayer. The average dipole of H 2 O is high in solution (〈μ〉=2.5 D) but drops to a
value equal to its gas-phase dipole moment (μ 0 =1.8 D) at the center of the bilayer. H 2 S
experiences a much smaller change (〈μ〉=1.2→1.0 D) The values are averaged from the
umbrella sampling windows, calculated with a Drude polarizable model. Data from Ref.
[49].
```

parameterized for simulations using polarizable forcefields still lags be-
hind established nonpolarizable forcefields. The computational cost of
polarizable models is greater than nonpolarizable forcefields due to
the need to calculate additional forcefield terms. Depending on the
size and composition of the system, this can range from a factor of 4
for the Drude model to a factor of 20 for the AMOEBA model. Standard
dual-Lagrangian implementations of the Drude model are also incom-
patible with replica exchange methods. As a result, the benefits of using
a polarizable model must be weighed against increased statistical error
because the configurational sampling is more limited.
Simulations of membrane permeation using polarizable models are
now possible for select solutes and lipids. The development of polariz-
able models for additional solutes and lipids will extend this further in
the coming years. These models will make it possible to quantitatively
examine the role of polarization in membrane permeation and could
allow a greater level of accuracy in cases where induced polarization
is significant. The choice between a nonpolarizable or a polarizable
model depends on the availability and accuracy of the forcefields and
whether sufficient sampling can be performed using the polarizable
model.

5.2. Coarse grain models

Coarse grain models have also been used to simulate membrane per-
meation. These models reduce the computational expense of the simu-
lation by using a simplified description of intermolecular interactions
and grouping atoms into“bead”particles. The MARTINI model for lipids
has been notably successful in describing many of the physical proper-
ties of bilayers[118,119]. Groups of atoms of a bilayer system are trans-
formed into bead particles. Each bead represents 3–4 non-hydrogen
atoms of the lipid or solvent (Fig. 6). The nonbonded interaction poten-
tials of the various types of bead particles are parameterized to repro-
duce the partitioning of solutes between various solvents (e.g. water–
octanol). From this basic design, the surfactant properties of the bilayer
arise intrinsically.
Through coarse graining, much of the atomic-scale resolution of the
system is lost. Despite this, the description of many bilayer physical and
dynamic properties relevant to permeation is remarkably good. For
example, the viscosity coefficient of MARTINI water is 7×10−^4 Pa·s
(at 323 K), in fairly good agreement with the experimental value of
5.5×10−^4 Pa·s[120]. The self-diffusion coefficients predicted by this
model are more variable; the rate of diffusion of water and alkanes are

```
in good agreement with this experiment, but alcohols and lipids diffuse
at rates up to 20 times faster than this experiment[121]. The water per-
meability of a MARTINI DPPC bilayer was estimated by direct simulation
to be 1.5×10−^3 cm/s, which is a reasonable value giventhe simplicity of
the model[118].
Coarse grain models have been used to study many of the same sol-
utes that have been studied usingall atom models, including H 2 O, gases,
ions, and small organic molecules. Coarse grain models are particularly
suitable for modeling permeation of nano-scale solutes that would be
difficult to simulate at an appropriate scale with an atomistic model.
These studies have included the permeation and partitioning of fuller-
enes and nanoparticles. These studies are summarized inTable 1.
For molecules that are too small to be coarse grained without losing
significant aspects of their chemical properties, multiscale models may
be effective. Orsi and Essex developed a model where the permeant
was described by an all-atom model but the solution and bilayer were
coarse grain[92]. This model was generally effective at reproducing
the permeability coefficients predicted by all-atom models.
Coarse grain models can be more computationally efficient than all
atoms models by multiple orders of magnitude. Consequently, coarse
grain simulations of permeation commonly include hundreds of lipids
and simulations that are hundreds of nanoseconds long are routine.
This is particularly significant when modeling large solutes that require
large simulation cells and extensive sampling to calculate accuratew(z)
andD(z) profiles. This advantage must be weighed against the loss of
atomic detail in the model and quality of the coarse grain model used.
```
6. Conclusions

```
Molecular simulation has contributed significantly to the study of
nonfacilitated membrane permeability. These simulations provide
atomistic-scale insight into why solutes cross membranes at different
rates and why the composition of the membrane affects permeability.
The solubility-diffusion model has provided a method for the quantita-
tive calculation of permeability coefficients from the potential of mean
force and diffusivity profiles of the solutes on the transmembrane axis.
Although accurate calculation of these profiles can be challenging,
there are established computational strategies for computing them.
More sophisticated molecular mechanical forcefields will improve the
accuracy of the underlying models. More representative configurational
sampling through improvements in computing hardware and more ef-
ficient simulation algorithms will reduce statistical error. Coarse grain
and polarizable forcefields have promise in addressing the sampling is-
sues and accuracy of permeation simulations, respectively. Experimen-
tal permeability measurements often rely on complex models and can
involve complex bilayer compositions, so direct comparisons to this ex-
perimental data are not always straightforward. Once these issues are
resolved, the quantitative accuracy of the underlying solubility-
diffusion model can also be assessed.
There are many interesting subjects in nonfacilitated membrane
permeation that remain unexplored. The success of molecular simula-
tion in describing the effect of cholesterol content on permeability sug-
gests that these techniques could be used to understand the effects of
other aspects of membrane composition on permeability. Notably,
most studies to date have used pure DPPC bilayers as a membrane
model and simulations using mixed-lipid bilayers that are more repre-
sentative of biological cell membranes have not been reported yet. Sim-
ulationsmayalsobeable to help resolve the controversyover purported
exceptions to the Meyer–Overton rule[25,26,132–134].
Cell membranes are remarkable structures that emerge from the
amphiphilic properties of the constituent lipids. The selective perme-
ability of lipid bilayers is ultimately a simple phase partitioning effect
that arises from complex intermolecular interactions. Appropriately,
the solubility-diffusion model is a simple but effective theory for under-
standing the complex process of permeability. Marrink and Berendsen's
1994 paper thatfirst demonstrated that permeability coefficients could
```
Fig. 6.An all-atom POPC model bilayer (left) vs a MARTINI coarse grain model (right).
Groups of 3–4 non-hydrogen atoms and the hydrogens bound to them are combined
into a single“bead”particle in the coarse grain model.


be calculated quantitatively using molecular dynamics simulations has
been cited over 500 times in the last 21 years and is undoubtedly a land-
mark paper in computational biophysics[43].

Transparency document

TheTransparency documentassociated with this article can be
found in the online version.

```
Acknowledgements
```
```
We thank NSERC of Canada for funding through the Discovery Grant
program (Application 418505-2012). EAW thanks ACEnet and Memori-
al University for funding. Computational resources were provided by
Compute Canada (RAPI: djk-615-ab) through the Calcul Quebec and
ACEnet consortia. We thank Dr. Chris Neale and the reviewers for help-
ful comments.
```
Appendix A. Summary of membrane permeability simulations

Table A.
Papers using molecular simulation to model nonfacilitated membrane permeation.

```
Year Ref. Subject Lipid
1994 [43] Permeation of H 2 O DPPC
1996 [83] Permeation of O 2 ,NH 3 , and Lennard–Jones spheres DPPC
1996 [135] Permeation of Na+and Cl– GMO
1998 [136] Effects of halothane on lipid bilayer structure DPPC
2000 [137] Permeability of H 2 O, O 2 , CO, CO 2 , NO, CHCl 3 DMPC
2001 [138] Permeation of ubiquinone DPPC
2002 [139] Permeability of organic molecules (antipyrine, caffeine, ganciclovir,α-D-glucose) Dodecane chains
2003 [140] Permeation of valproic acid DPPC
2003 [97] Effect of cholesterol on the permeability of small molecules (H 2 O, O 2 , CO, CO 2 , NO, NH 3 , CHCl 3 , and CH 3 NO) DMPC
2003 [141] Permeation of oxygen DMPC
2004 [90] Permeation of small organic molecules DPPC
2004 [142] Interactions of water molecules with lipid membranes PCs/PEs
2004 [90] Permeation of small organic molecules (acetamide, acetic acid, benzene, ethane, methanol, methyl acetate,
methylamine, water)
```
```
DPPC
```
```
2004 [143] Effects of chain branching on water and neutral solute permeability DPPC/DPhPC
2004 [144] Permeation and effects of pentachlorophenol (PCP) POPE/POPC
2004 [145] Effects of ether- and ester-linked lipid bilayers on solute (H 2 O and O 2 ) permeability Ether-DPhPC/ester-DPhPC
2005 [146] Permeation and interaction of pyrene POPC
2005 [147] Permeation of small solutes (acetic acid, benzene, ethane, methanol, methyl acetate, methylamine, water) and
large drugs (alprenolol, atenolol, pindolol)
```
```
DPPC
```
```
2005 [148] Effects of lipid hydrocarbon chain length on oxygen, water and nitric oxide permeability DLPC/DMPC/DPPC
2005 [149] Influence of different drug transport routes Caco-2, 2/4/A1, hexadecane membrane models
2006 [59] Permeation of hexane DOPC
2006 [150] Localization and orientation of indole and benzene POPC
2007 [151] Permeation of water POPC/DOPC/DMPC/DLPC/diC22:1PC/DOPS/DLPE
2008 [123] Permeation of fullerene and effects on membrane properties DOPC/DPPC
2008 [152] Permeation of amino acids DOPC
2008 [153] Permeability of water POPC/DOPC/DMPC/DLPC/diC22:1PC
2008 [154] Permeation of water 8-Carbon alkyl-phenol polyoxyethylene/oleate
2008 [155] Permeability and behavioral effects of 5-aminolevulunic acid and its ester derivatives DPPC
2008 [156] Permeation of water DPhPC
2008 [157] Permeation of O 2 and CO 2 POPE
2008 [158] Effects of halothane as a function of pressure in different membrane depths DMPC
2009 [84] Permeation of Na+and Cl– DMPC
2009 [159] Permeability of water DMPC
2009 [160] Permeation of ribose, aribinose and xylose POPC
2009 [161] Permeation of water CER2 bilayer
2009 [162] Permeation of sulfur mustard and heptane DPPC
2009 [163] Permeation of NO PC/PE
2009 [164] Effects of carbon nanoparticles on lipid membranes DPPC/DMPC
2010 [165] Permeation of drugs (alprenolol, atenolol, pindolol) and hormones (progesterone, testosterone) DMPC
```
Table 1
Papers using coarse grain models to simulate membrane permeation.

```
Year Ref. Subject Lipid
2007 [122] Effect of bilayer stretching on water permeation DPPC
2008 [123] Permeation of fullerene DPPC
2009 [124] Permeability of Xe, O 2 , and CO 2 DCPC, DMPC, and DPPC
2009 [74] Permeability of acetamide, acetic acid, benzene, ethane, methanol, methylacetate, methylamine water DMPC
2009 [125] Permeation of fullerene and fullerene derivatives DPPC
2010 [126] Permeation of Na+and K+ DPPC
2010 [127] Permeation of water DPPC and MPPC
2010 [92] Pharmaceuticals (alprenolol, atenolol, and pindolol) and hormones (progesterone and testosterone) DMPC
2012 [128] Permeation of nanoparticle and nanoparticle with hydrophobic coating DPPC
2012 [129] Effect of nanoparticle size and velocity on membrane during permeation DPPC
2013 [130] Nanoparticle with hydrophobic and hydrophilic coating DPPC
2015 [131] Effect of surface functionalization of nanoparticles on permeation DPPC
```

Table A.2(continued)

```
Year Ref. Subject Lipid
2010 [166] Permeation of aspirin and ibuprofen DPPC
2010 [167] Permeation of buckyball-sized nanoparticles DMPC
2010 [98] Permeation of NH 3 and CO 2 POPE/3:1 POPE:POPG/1:1 POPE:POPC/POPC
2011 [168] Predictive modeling of skin permeation Ceramide class of lipids
2011 [169] Permeation of nanoparticles with mixed hydrophobic/hydrophilic surface functionalization Hydrophilic/hydrophobic beads
2011 [100] Effect of cholesterol on water permeability DPPC/PSM
2011 [99] Influence of cholesterol on the permeability of hypericin and its brominated derivatives DPPC
2011 [165] Permeation of triclocarbon and triclosan DOPC
2011 [113] Permeation of water DMPC
2011 [170] Permeation of nucleosides POPC
2011 [171] Permeation of benzo[b]-thiophene-2-boronic acid (BZB) POPC
2012 [48] Effect of cholesterol on partitioning of ethanol, ammonia, nitric oxide, propane, benzene, and pentane POPE/POPC/DMPC/DPPC
2012 [172] Partitioning of couramin DOPC
2012 [173] Permeation of tryptophan DOPC
2012 [174] Permeation of ethanol molecules POPC
2012 [175] Permeation and structural influence of ibubrofen DOPC
2012 [176] Effect of DMSO on water permeability DMPC
2012 [177] Permeation of methane and water molecules SDS micelles
2012 [178] Effect of anesthetic molecules on lipid membrane properties DPPC
2012 [179] Permeation of water DPPC
2013 [180] Permeation and chemical approaches of molecules in breaching skin lipid barrier Ceramide skin lipid
2013 [47] Permeation of n-propylguanidinium POPC
2013 [181] Permeability of cytochrome P450 substrates (caffeine, chlorzaxazone, couramin, ibuprofen, debrisoquine) and
metabolites (paraxanthine, 6-hydroxychlorzoxazone, 7-hydroxycoumarin, 3-hydroxyibuprofen,
4-hydroxydebrisoquine)
```
```
DOPC/POPG
```
```
2013 [182] Permeation of fullerene-like nanoparticles DPPC
2013 [130] Permeation of nanoparticles with hydrophobic-hydrophilic surface patterns DPPC
2013 [183] Permeability prediction of candidate drug compounds DMPC
2013 [184] Permeation of N-acetyl-L-tryptophanamide (NATA) DOPC
2013 [185] Permeation of argenteane and 3,3′-dimethoxy-1,1′-biphenyl-2,2′-diol DOPC/PLPC
2013 [186] Permeability analysis of selected molecules Egg lecithin/DMPC
2013 [187] Permeation of water DOPC/DPPC/DOPS/9:1 DOPC:DPPC/3:
POPG:POPE
2013 [188] Permeation and structural diversity of warfarin DOPC
2013 [189] Permeation of water DPPC/DLPS
2013 [102] Effect of cholesterol on solute (NH 3 , pyridine, TEA, NO) permeability DOPE/DOPC/PLE
2013 [190] Permeation of polystyrene nanoparticles DPPC
2014 [49] Permeation of H 2 S and H 2 O DPPC
2014 [191] Interaction and permeation properties of paclitaxel POPC
2014 [192] Permeation of methyldopa POPC
2014 [193] Interactions and permeation properties of neurotransmitters (GABA, GLY, ACH, GLU) DPPC
2014 [69] Permeation of water/ethanol POPC
2014 [194] Permeability of reactive oxygen species (O 2 , singlet oxygen, O 2 – ,H 2 O 2 , HO, HO 2 ) POPC
2014 [195] Influence of cholesterol on ibuprofen permeation DMPC
2015 [93] Permeation of O 2 and p-tyramine DPPC/PC bilayers
2015 [196] Permeation of tryptophan molecule DOPC
2015 [197] Permeation and effect of circumin in lipid bilayers DMPG/DPPC
2015 [101] Effect of cholesterol on water permeability DPPC
2015 [198] Effect of lipid phase composition on particle permeation Model system (a group of neutralfive-site
molecules)
2015 [199] Effect of ethanol on water transport properties of CER2 bilayers CER
2015 [200] Permeation of dioxin DPPC
```
DPPC: 1,2-dipalmitoyl-sn-glycero-3-phosphocholine, POPC: 1-palmitoyl-2-oleoyl-sn-glycero-3-phosphocholine, DMPC: 1,2-dimyristoyl-d54-sn-glycero-3-phosphocholine, CER2:
N-lignoceroyl-D-erythro-sphingosine, DOPC: 1,2-dioleoyl-sn-glycero-3-phosphocholine, POPE: 1-palmitoyl-2-oleoyl-sn-glycero-3-phosphoethanolamine, DLPC: 1,2-didodecanoyl-sn-
glycero-3-phosphocholine, DMPG: 1,2-dimyristoyl-sn-glycero-3-phospho-(1′-rac-glycerol), DLPS: 1,2-dilauroyl-sn-glycero-3-phospho-L-serine, POPG: 1-palmitoyl-2-oleoyl-sn-
glycero-3-phospho-(1′-rac-glycerol)

Appendix B. Technical details

The simulations of H 2 OandO 2 permeation were performed using NAMD 2.10[201]. The CHARMM36 lipid forcefield was used to represent the DPPC lipids
[53]. The TIP3P model was used to represent the water molecules[50]. The Fischer–Santiago model was used for O 2. The bilayer model was comprised of 4551
water molecules and 64 DPPC lipids. All bonds containing a hydrogen atom were constrained using the SHAKE algorithm[202].A2fstimestepwasused.
The trajectory of O 2 permeation was calculated from an equilibriated system where the O 2 molecule was in solution. An 10 ns NVE simulation was
initiated. The 300 ps section where the O 2 molecule permeates the membrane is presented inFig. 1.
The PMFs (w(z)) presented inFig. 3were calculated from 20 ns replica exchange umbrella sampling simulation. Each replica corresponded to a NPT simu-
lation of the system where the position of the solute along thez-axis was restrained using a harmonic potential (Eq.(11)). The replicas were at 1 Å intervals along
thezaxis over the rangez=[−40 Å, 40 Å] for a total of 81 replicas. A force constant ofk=5kcalÅ−^2 was used for all windows. Exchanges between neighboring
replicas were attempted every 1000 time steps.w(z) was calculated from the probability distributions of these profiles using the weighted histogram analysis
method (WHAM)[61,62]. The diffusivity profiles were calculated from the average of six 4 ns MD simulations using Eq.(17).


References

```
[1] M. Edidin, Lipids on the frontier: a century of cell-membrane bilayers, Nat. Rev.
Mol. Cell Biol. 4 (5) (2003) 414–418,http://dx.doi.org/10.1038/nrm1102.
[2] G. van Meer, D.R. Voelker, G.W. Feigenson, Membrane lipids: where they are and
how they behave, Nat. Rev. Mol. Cell Biol. 9 (2) (2008) 112–124,http://dx.doi.
org/10.1038/nrm2330.
[3]N. Ridgway, R. McLeod, Functional roles of lipids in membranes, Biochemistry of
Lipids, Lipoproteins and Membranes, Elsevier Science 2015, pp. 1–39.
[4]B. Hille, Ion Channels of Excitable Membranes (3rd Edition), third ed.2001– 07
Sinauer Associates Inc., 2001
[5]M. Luckey, Membrane Structural Biology: With Biochemical and Biophysical Foun-
dations, Cambridge University Press, 2008.
[6] B. Roux, S. Bernèche, B. Egwolf, B. Lev, S.Y. Noskov, C.N. Rowley, H. Yu, Ion selectiv-
ity in channels and transporters, J. Gen. Physiol. 137 (5) (2011) 415–426,http://dx.
doi.org/10.1085/jgp.201010577.
[7] A. Volkov, S. Paula, D. Deamer, Two mechanisms of permeation of small neutral
molecules and hydrated ions across phospholipid bilayers, Bioelectrochem. Bioenerg.
42 (2) (1997) 153–160,http://dx.doi.org/10.1016/S0302-4598(96)05097-0(13th
International Symposium on Bioelectrochemistry and Bioenergetics).
[8] G. Camenisch, J. Alsenz, H. van de Waterbeemd, G. Folkers, Estimation of permeability
by passive diffusion through caco-2 cell monolayers using the drugs' lipophilicity and
molecular weight, Eur. J. Pharm. Sci. 6 (4) (1998) 313–319,http://dx.doi.org/10.1016/
S0928-0987(97)10019– 7.
[9] M. Kansy, F. Senner, K. Gubernator, Physicochemical high throughput screening:
parallel artificial membrane permeation assay in the description of passive absorp-
tion processes, J. Med. Chem. 41 (7) (1998) 1007–1010,http://dx.doi.org/10.1021/
jm970530e.
[10]H. Liu, C. Sabus, G. Carter, C. Du, A. Avdeef, M. Tischler, In vitro permeability of
poorly aqueous soluble compounds using different solubilizers in the pampa
assay with liquid chromatography/mass spectrometry detection, Pharm. Res. 20
(11) (2003) 1820–1826.
[11] S. Paula, A.G. Volkov, A.N.V. Hoek, T.H. Haines, D.W. Deamer, Permeation of pro-
tons, potassium ions, and small polar molecules through phospholipid bilayers as
a function of membrane thickness, Biophys. J. 70 (1) (1996) 339–348,http://dx.
doi.org/10.1016/S0006-3495(96)79575– 9.
[12] Y. Antonenko, P. Pohl, G. Denisov, Permeation of ammonia across bilayer lipid
membranes studied by ammonium ion selective microelectrodes, Biophys. J. 72
(5) (1997) 2187–2195,http://dx.doi.org/10.1016/S0006-3495(97)78862– 3.
[13] Y. Antonenko, G. Denisov, P. Pohl, Weak acid transport across bilayer lipid mem-
brane in the presence of buffers. Theoretical and experimental ph profiles in the
unstirred layers, Biophys. J. 64 (6) (1993) 1701–1710,http://dx.doi.org/10.1016/
S0006-3495(93)81542-X.
[14] J.C.Mathai,A.Missner,P.K”ugler, S.M. Saparov, M.L. Zeidel, J.K. Lee, P. Pohl, No
facilitator required for membrane transport of hydrogen sulfide, Proc. Natl.
Acad. Sci. U. S. A. 106 (39) (2009) 16633–16638,http://dx.doi.org/10.1073/
pnas.0902952106.
[15] F. Antunes, E. Cadenas, Estimation of H 2 O 2 gradients across biomembranes, FEBS
Lett. 475 (2) (2000) 121–126,http://dx.doi.org/10.1016/S0014-5793(00)01638– 0.
[16] G.P. Bienert, J.K. Schjoerring, T.P. Jahn, Membrane transport of hydrogen peroxide,
Biochim. Biophys. Acta Biomembr. 1758 (8) (2006) 994–1003,http://dx.doi.org/
10.1016/j.bbamem.2006.02.015.
[17] W.K. Subczynski, M. Lomnicka, J.S. Hyde, Permeability of nitric oxide through lipid
bilayer membranes, Free Radic. Res. 24 (5) (1996) 343–349,http://dx.doi.org/10.
3109/10715769609088032.
[18] S. Nedeianu, T. Páli, D. Marsh, Membrane penetration of nitric oxide and its donor
s-nitroso-n-acetylpenicillamine: a spin-label electron paramagnetic resonance
spectroscopic study, Biochim. Biophys. Acta Biomembr. 1661 (2) (2004)
135 – 143,http://dx.doi.org/10.1016/j.bbamem.2003.12.008.
[19] J. Widomska, M. Raguz, W.K. Subczynski, Oxygen permeability of the lipid bilayer
membrane made of calf lens lipids, Biochim. Biophys. Acta Biomembr. 1768 (10)
(2007) 2635–2645,http://dx.doi.org/10.1016/j.bbamem.2007.06.018.
[20]W.K. Subczynski, J.S. Hyde, A. Kusumi, Oxygen permeability of
phosphatidylcholine–cholesterol membranes, Proc. Natl. Acad. Sci. U. S. A. 86
(12) (1989) 4474–4478.
[21] M.S. Al-Abdul-Wahid, C.-H. Yu, I. Batruch, F. Evanics, R. Pomès, R.S. Prosser, A com-
bined NMR and molecular dynamics study of the transmembrane solubility and
diffusion rate profile of dioxygen in lipid bilayers, Biochemistry 45 (35) (2006)
10719 – 10728,http://dx.doi.org/10.1021/bi060270f.
[22] E. Terreno, A. Sanino, C. Carrera, D.D. Castelli, G.B. Giovenzana, A. Lombardi, R.
Mazzon, L. Milone, M. Visigalli, S. Aime, Determination of water permeability
of paramagnetic liposomes of interest in {MRI}field, J. Inorg. Biochem. 102
(5–6) (2008) 1112–1119,http://dx.doi.org/10.1016/j.jinorgbio.2008.01.025.
[23] J.C. Mathai, S. Tristram-Nagle, J.F. Nagle, M.L. Zeidel, Structural determinants of
water permeability through the lipid membrane, J. Gen. Physiol. 131 (1) (2008)
69 – 76,http://dx.doi.org/10.1085/jgp.200709848.
[24] A. Sigler, P. Schubert, W. Hillen, M. Niederweis, Permeation of tetracyclines
through membranes of liposomes andEscherichia coli, Eur. J. Biochem. 267 (2)
(2000) 527–534,http://dx.doi.org/10.1046/j.1432–1327.2000.01026.x.
[25] A.V. Thomae, H. Wunderli-Allenspach, S.D. Krämer, Permeation of aromatic
carboxylic acids across lipid bilayers: the ph-partition hypothesis revisited,
Biophys. J. 89 (3) (2005) 1802–1811,http://dx.doi.org/10.1529/biophysj.
105.060871.
[26] A. Missner, P. Pohl, 110 years of the Meyer–Overton rule: predicting mem-
brane permeability of gases and other small compounds, ChemPhysChem 10
(9–10) (2009) 1405–1414,http://dx.doi.org/10.1002/cphc.200900270.
```
```
[27] J. Gutknecht, D.C. Tosteson, Diffusion of weak acids across lipid bilayer mem-
branes: effects of chemical reactions in the unstirred layers, Science 182 (4118)
(1973) 1258–1261,http://dx.doi.org/10.1126/science.182.4118.1258.
[28]P. Pohl, S.M. Saparov, Y.N. Antonenko, The size of the unstirred layer as a function
of the solute diffusion coefficient, Biophys. J. 75 (3) (1998) 1403–1409.
[29] S. Mitragotri, M.E. Johnson, D. Blankschtein, R. Langer, An analysis of the
size selectivity of solute partitioning,diffusion, and permeation across lipid
bilayers, Biophys. J. 77 (3) (1999) 1268–1283,http://dx.doi.org/10.1016/
S0006-3495(99)76978-X.
[30] A. Mälkiä, L. Murtomäki, A. Urtti, K. Kontturi, Drug permeation in biomembranes:
in vitro and in silico prediction and influence of physicochemical properties, Eur.
J. Pharm. Sci. 23 (1) (2004) 13–47,http://dx.doi.org/10.1016/j.ejps.2004.05.009.
[31]B. Faller, Artificial membrane assays to assess permeability, Curr. Drug Metab. 9
(2008) 886–892.
[32] H. Meyer, Zur theorie der alkoholnarkose, Arch. Exp. Pathol. Pharmakol. 42 (2–4)
(1899) 109–118,http://dx.doi.org/10.1007/BF01834479.
[33]C.E. Overton, Studien über die Narkose; zugleich ein Beitrag zur allgemeinen
Pharmakologie, Jena, Fischer, 1901.
[34] A. Walter, J. Gutknecht, Permeability of small nonelectrolytes through lipid bilayer
membranes, J. Membr. Biol. 90 (3) (1986) 207–217,http://dx.doi.org/10.
1007/BF01870127.
[35] I. Bloch, A theory of membrane permeability: I, Bull. Math. Biophys. 6 (3) (1944)
85 – 92,http://dx.doi.org/10.1007/BF02478238.
[36] H. Träuble, The movement of molecules across lipid membranes: a molecular the-
ory, J. Memb. Biol. 4 (1) (1971) 193–208,http://dx.doi.org/10.1007/BF02431971.
[37]A. Finkelstein, Water and nonelectrolyte permeability of lipid bilayer membranes,
J. Gen. Physiol. 68 (1976) 127–135.
[38] J.L. MacCallum, D.P. Tieleman, Chapter 8 interactions between small molecules and
lipid bilayers, in: S.E. Feller (Ed.), Computational Modeling of Membrane Bilayers,
Vol. 60 of Current Topics in Membranes, Academic Press 2008, pp. 227–256,http://
dx.doi.org/10.1016/S1063-5823(08)00008– 2.
[39] M. Orsi, J.W. Essex, Chapter 4 passive permeation across lipid bilayers: a literature
review, Molecular Simulations and Biomembranes: From Biophysics to Function,
The Royal Society of Chemistry 2010, pp. 76–90.,http://dx.doi.org/10.1039/
9781849732154 – 00076.
[40] D.G. Levitt, Interpretation of biological ion channelflux data–reaction-rate versus
continuum theory, Annu. Rev. Biophys. Biophys. Chem. 15 (1) (1986) 29–57,
http://dx.doi.org/10.1146/annurev.bb.15.060186.000333.
[41] T.W. Allen, O.S. Andersen, B. Roux, Energetics of ion conduction through the gram-
icidin channel, Proc. Natl. Acad. Sci. U. S. A. 101 (1) (2004) 117–122,http://dx.doi.
org/10.1073/pnas.2635314100.
[42] J.M. Diamond, Y. Katz, Interpretation of nonelectrolyte partition coefficients
between dimyristoyl lecithin and water, J. Membr. Biol. 17 (1) (1974) 121–154,
http://dx.doi.org/10.1007/BF01870176.
[43]S.J. Marrink, H.J.C. Berendsen, Simulation of water transport through a lipid mem-
brane, J. Phys. Chem. 98 (1994) 4155–4168.
[44] H.J.C. Berendsen, S.-J. Marrink, Molecular dynamics of water transport through
membranes: water from solvent to solute, Pure Appl. Chem. 65 (1993)
2513 – 2520,http://dx.doi.org/10.1351/pac199365122513.
[45] G. Parisio, M. Stocchero, A. Ferrarini, Passive membrane permeability: beyond the
standard solubility-diffusion model, J. Comp. Theory Comput. 9 (12) (2013)
5236 – 5246,http://dx.doi.org/10.1021/ct400690t.
[46] W.F.D. Bennett, D.P. Tieleman, The importance of membrane defects—lessons
from simulations, Acc. Chem. Res. 47 (8) (2014) 2244–2251,http://dx.doi.org/10.
1021/ar4002729.
[47] C. Neale, C. Madill, S. Rauscher, R. Pomès, Accelerating convergence in molecular
dynamics simulations of solutes in lipid membranes by conducting a random
walk along the bilayer normal, J. Chem. Theory Comput. 9 (8) (2013) 3686–3703,
http://dx.doi.org/10.1021/ct301005b.
[48] C.L. Wennberg, D. van der Spoel, J.S. Hub, Large influence of cholesterol on solute
partitioning into lipid membranes, J. Am. Chem. Soc. 134 (11) (2012) 5351–5361,
http://dx.doi.org/10.1021/ja211929h.
[49] S. Riahi, C.N. Rowley, Why can hydrogen sulfide permeate cell membranes? J. Am.
Chem. Soc. 136 (43) (2014) 15111–15113,http://dx.doi.org/10.1021/ja508063s.
[50] W.L. Jorgensen, J. Chandrasekhar, J.D. Madura, R.W. Impey, M.L. Klein, Comparison
of simple potential functions for simulating liquid water, J. Chem. Phys. 79 (2)
(1983) 926–935,http://dx.doi.org/10.1063/1.445869.
[51] W.L. Jorgensen, J.D. Madura, Temperature and size dependence for Monte Carlo
simulations of tip4p water, Mol. Phys. 56 (6) (1985) 1381–1392,http://dx.doi.
org/10.1080/00268978500103111.
[52] O. Berger, O. Edholm, F. Jähnig, Molecular dynamics simulations of afluid bilayer of
dipalmitoylphosphatidylcholine at full hydration, constant pressure, and constant
temperature, Biophys. J. 72 (5) (1997) 2002–2013,http://dx.doi.org/10.1016/
S0006-3495(97)78845– 3.
[53]J.B. Klauda, R.M. Venable, J.A. Freites, J.W. O'Connor, D.J. Tobias, C. Mondragon-
Ramirez, I. Vorobyov, A.D. MacKerell Jr., R.W. Pastor, Update of the CHARMM all-
atom additive forcefield for lipids: validation on six lipid types, J. Phys. Chem. B
114 (2010) 7830–7843.
[54] J. Wang, R.M. Wolf, J.W. Caldwell, P.A. Kollman, D.A. Case, Development and testing
of a general amber forcefield, J. Comput. Chem. 25 (9) (2004) 1157–1174,http://
dx.doi.org/10.1002/jcc.20035.
[55] W.L. Jorgensen, J. Tirado-Rives, Potential energy functions for atomic-level simula-
tions of water and organic and biomolecular systems, Proc. Natl. Acad. Sci. U. S. A.
102 (19) (2005) 6665–6670,http://dx.doi.org/10.1073/pnas.0408037102.
[56] K. Vanommeslaeghe, E. Hatcher, C. Acharya, S. Kundu, S. Zhong, J. Shim, E. Darian,
O. Guvench, P. Lopes, I. Vorobyov, A.D. Mackerell Jr., CHARMM general forcefield:
```

aforcefield for drug-like molecules compatible with the CHARMM all-atom addi-
tive biological forcefields, J. Comput. Chem. 31 (4) (2010) 671–690,http://dx.doi.
org/10.1002/jcc.21367.
[57]G.M. Torrie, J.P. Valleau, Nonphysical sampling distributions in Monte Carlo free-
energy estimation: umbrella sampling, J. Comput. Phys. 23 (1977) 187–199.
[58] J. Kästner, Umbrella sampling, Wiley Interdiscip, Rev. Comput. Mol. Sci. 1 (6)
(2011) 932–942,http://dx.doi.org/10.1002/wcms.66.
[59] J.L. MacCallum, D.P. Tieleman, Computer simulation of the distribution of
hexane in a lipid bilayer: spatially resolved free energy, entropy, and enthalpy
profiles, J. Am. Chem. Soc. 128 (1) (2006) 125–130,http://dx.doi.org/10.1021/
ja0535099.
[60]C. Neale, W.D. Bennett, D.P. Tieleman, R. Pomès, Statistical convergence of equilib-
rium properties in simulations of molecular solutes embedded in lipid bilayers, J.
Chem. Theory Comput. 7 (2011) 4175–4188.
[61]S. Kumar, D. Bouzida, R. Swendsen, P. Kollman, J. Rosenberg, The Weighted Histo-
gram Analysis Method for free-energy calculations on biomolecules. I. The method,
J. Comput. Chem. 13 (1992) 1011–1021.
[62] B. Roux, The calculation of the potential of mean force using computer simulations,
Comput. Phys. Commun. 91 (1–3) (1995) 275–282,http://dx.doi.org/10.1016/
0010 – 4655(95)00053-I.
[63] M.R. Shirts, J.D. Chodera, Statistically optimal analysis of samples from multiple
equilibrium states, J. Chem. Phys. 129 (12) (2008) 124105,http://dx.doi.org/10.
1063/1.2978177.
[64] Y. Sugita, A. Kitao, Y. Okamoto, Multidimensional replica-exchange method for
free-energy calculations, J. Chem. Phys. 113 (15) (2000) 6042–6051,http://dx.
doi.org/10.1063/1.1308516.
[65] S. Rauscher, C. Neale, R. Pomès, Simulated tempering distributed replica sampling,
virtual replica exchange, and other generalized-ensemble methods for conforma-
tional sampling, J. Chem. Theory Comput. 5 (10) (2009) 2640–2662,http://dx.
doi.org/10.1021/ct900302n.
[66] K. Huang, A.E. García, Acceleration of lateral equilibration in mixed lipid bilayers
using replica exchange with solute tempering, J. Chem. Theory Comput. 10 (10)
(2014) 4264–4272,http://dx.doi.org/10.1021/ct500305u.
[67] J.P.M. Jämbeck, A.P. Lyubartsev, Exploring the free energy landscape of solutes em-
bedded in lipid bilayers, J. Phys. Chem. Lett. 4 (11) (2013) 1781–1787,http://dx.
doi.org/10.1021/jz4007993.
[68] S. Jo, H. Rui, J.B. Lim, J.B. Klauda, W. Im, Cholesterolflip-flop: insights from free en-
ergy simulation studies, J. Phys. Chem. B 114 (42) (2010) 13342–13348,http://dx.
doi.org/10.1021/jp108166k.
[69]J. Comer, K. Schulten, C. Chipot, Diffusive models of membrane permeation
with explicit orientational freedom, J. Chem. Theory Comput. 10 (2014)
2710 – 2718.
[70] G. Parisio, M.M. Sperotto, A. Ferrarini, Flip-flop of steroids in phospholipid bilayers:
effects of the chemical structure on transbilayer diffusion, J. Am. Chem. Soc. 134
(29) (2012) 12198–12208,http://dx.doi.org/10.1021/ja304007t.
[71]A. Einstein, Investigations on the theory of the Brownian movement, Dover Books
on Physics Series, Dover Publications, 1956.
[72]R. Kubo, Thefluctuation-dissipation theorem, Rep. Prog. Phys. 29 (1) (1966) 255.
[73]G. Hummer, Position-dependent diffusion coefficients and free energies from
Bayesian analysis of equilibrium and replica molecular dynamics simulations,
New J. Phys. 7 (2005) 34.
[74] M. Orsi, W.E. Sanderson, J.W. Essex, Permeability of small molecules through a lipid
bilayer: a multiscale simulation study, J. Phys. Chem. B 113 (35) (2009)
12019 – 12029,http://dx.doi.org/10.1021/jp903248s.
[75]T.B. Woolf, B. Roux, Molecular dynamics simulation of the gramicidin channel in a
phospholipid bilayer, Proc. Natl. Acad. Sci. U. S. A. 91 (1994) 11631–11635.
[76] S. Crouzy, T. Woolf, B. Roux, A molecular dynamics study of gating in dioxolane-
linked gramicidin a channels, Biophys. J. 67 (4) (1994) 1370–1386,http://dx.doi.
org/10.1016/S0006-3495(94)80618– 6.
[77] M.F. Schumaker, R. Pomès, B. Roux, A combined molecular dynamics and diffusion
model of single proton conduction through gramicidin, Biophys. J. 79 (6) (2000)
2840 – 2857,http://dx.doi.org/10.1016/S0006-3495(00)76522– 2.
[78]M. Allen, D. Tildesley, Computer Simulation of Liquids, Oxford Science Publications,
Clarendon Press, Oxford, 1989.
[79] F. Zhu, G. Hummer, Theory and simulation of ion conduction in the pentameric glic
channel, J. Chem. Theory Comput. 8 (10) (2012) 3759–3768,http://dx.doi.org/10.
1021/ct2009279.
[80] H. Flyvbjerg, H.G. Petersen, Error estimates on averages of correlated data, J. Chem.
Phys 91 (1) (1989) 461–466,http://dx.doi.org/10.1063/1.457480.
[81] M.L. Mugnai, R. Elber, Extracting the diffusion tensor from molecular dynamics
simulation with milestoning, J. Chem. Phys 142 (1) (2015) 014105,http://dx.doi.
org/10.1063/1.4904882.
[82] J. Comer, C. Chipot, F.D. González-Nilo, Calculating position-dependent diffusivity
in biased molecular dynamics simulations, J. Chem. Theory Comput. 9 (2) (2013)
876 – 882,http://dx.doi.org/10.1021/ct300867e.
[83] S.J. Marrink, H.J.C. Berendsen, Permeation process of small molecules across lipid
membranes studied by molecular dynamics simulations, J. Phys. Chem 100 (41)
(1996) 16729–16738,http://dx.doi.org/10.1021/jp952956f.
[84] I.V. Khavrutskii, A.A. Gorfe, B. Lu, J.A. McCammon, Free energy for the permeation
of Na+and Cl−ions and their ion-pair through a zwitterionic dimyristoyl phos-
phatidylcholine lipid bilayer by umbrella integration with harmonic Fourier
beads, J. Am. Chem. Soc. 131 (5) (2009) 1706–1716,http://dx.doi.org/10.1021/
ja8081704.
[85] L. Li, I. Vorobyov, T.W. Allen, The different interactions of lysine and arginine side
chains with lipid membranes, J. Phys. Chem. B 117 (40) (2013) 11906–11920,
[http://dx.doi.org/10.1021/jp405418y.](http://dx.doi.org/10.1021/jp405418y.)

```
[86] J.L. MacCallum, W.D. Bennett, D.P. Tieleman, Transfer of arginine into lipid bilayers
is nonadditive, Biophys. J. 101 (1) (2011) 110–117,http://dx.doi.org/10.1016/j.bpj.
2011.05.038.
[87] D. Sun, J. Forsman, C.E. Woodward, Evaluating forcefields for the computational
prediction of ionized arginine and lysine side-chains partitioning into lipid bilayers
and octanol, J. Chem. Theory Comput. 11 (4) (2015) 1775–1791,http://dx.doi.org/
10.1021/ct501063a.
[88] I. Vorobyov, T.E. Olson, J.H. Kim, R.E. Koeppe II, O.S. Andersen, T.W. Allen, Ion in-
duced defect permeation of lipid membranes, Biophys. J. 106 (3) (2014)
586 – 597,http://dx.doi.org/10.1016/j.bpj.2013.12.027.
[89] B. Roux, Lonely arginine seeks friendly environment, J. Gen. Physiol. 130 (2) (2007)
233 – 236,http://dx.doi.org/10.1085/jgp.200709819(URLhttp://jgp.rupress.org/
content/130/2/233.short).
[90]D.Bemporad,J.Essex,C.Luttmann,Permeationofsmallmoleculesthrough
a lipid bilayer: a computer simulation study, J. Phys. Chem. B 108 (2004)
4875 – 4884.
[91] Y. Mao, Y. Zhang, Thermal conductivity, shear viscosity and specific heat of rigid
water models, Chem. Phys. Lett. 542 (2012) 37–41,http://dx.doi.org/10.1016/j.
cplett.2012.05.044.
[92]M. Orsi, J. Michel, J.W. Essex, Coarse-grain modelling of DMPC and DOPC lipid bi-
layers, J. Phys. Condens. Matter 22 (15) (2010) 155106.
[93] B.W. Holland, M.D. Berry, C.G. Gray, B. Tomberli, A permeability study of O 2 and the
trace amine p-tyramine through model phosphatidylcholine bilayers, PLoS ONE 10
(6) (2015), e0122468http://dx.doi.org/10.1371/journal.pone.0122468.
[94] D. Papahadjopoulos, M. Cowden, H. Kimelberg, Role of cholesterol in membranes
effects on phospholipid-protein interactions, membrane permeability and enzy-
matic activity, Biochim. Biophys. Acta Biomembr. 330 (1) (1973) 8–26,http://dx.
doi.org/10.1016/0005–2736(73)90280– 0.
[95] L.R.D. Young, K.A. Dill, Solute partitioning into lipid bilayer membranes, Biochem-
istry 27 (14) (1988) 5281–5289,http://dx.doi.org/10.1021/bi00414a050.
[96] E.C. Yan, K.B. Eisenthal, Effect of cholesterol on molecular transport of organic cat-
ions across liposome bilayers probed by second harmonic generation, Biophys. J.
79 (2) (2000) 898–903,http://dx.doi.org/10.1016/S0006-3495(00)76345– 4.
[97] P. Jedlovszky, M. Mezei, Effect of cholesterol on the properties of phospholipid
membranes. 2. Free energy profile of small molecules, J. Phys. Chem. B 107 (22)
(2003) 5322–5332,http://dx.doi.org/10.1021/jp021951x.
[98] J.S. Hub, F.K. Winkler, M. Merrick, B.L. de Groot, Potentials of mean force and per-
meabilities for carbon dioxide, ammonia, and waterflux across a rhesus protein
channel and lipid membranes, J. Am. Chem. Soc. 132 (38) (2010) 13251–13263,
http://dx.doi.org/10.1021/ja102133x.
[99] E.S.E. Eriksson, L.A. Eriksson, The influence of cholesterol on the properties and
permeability of hypericin derivatives in lipid membranes, J. Chem. Theory Comput.
7(3)(2011)560–574,http://dx.doi.org/10.1021/ct100528u.
[100] H. Saito, W. Shinoda, Cholesterol effect on water permeability through DPPC and
PSM lipid bilayers: a molecular dynamics study, J. Phys. Chem. B 115 (51) (2011)
15241 – 15250,http://dx.doi.org/10.1021/jp201611p.
[101] B.B. Issack, G.H. Peslherbe, Effects of cholesterol on the thermodynamics and kinet-
ics of passive transport of water through lipid membranes, J. Phys. Chem. B 119
(29) (2015) 9391–9400,http://dx.doi.org/10.1021/jp510497r.
[102] F. Zocher, D. van der Spoel, P. Pohl, J. Hub, Local partition coefficients govern solute
permeability of cholesterol-containing membranes, Biophys. J. 105 (12) (2013)
2760 – 2770,http://dx.doi.org/10.1016/j.bpj.2013.11.003.
[103] C.P. Moon, K.G. Fleming, Side-chain hydrophobicity scale derived from transmem-
brane protein folding into lipid bilayers, Proc. Natl. Acad. Sci. U. S. A. 108 (25)
(2011) 10174–10177,http://dx.doi.org/10.1073/pnas.1103979108.
[104] A.C.V. Johansson, E. Lindahl, The role of lipid composition for insertion and
stabilization of amino acids in membranes, J. Chem. Phys. 130 (18) (2009)
185101,http://dx.doi.org/10.1063/1.3129863.
[105] G. Lamoureux, B. Roux, Modeling induced polarization with classical drude oscilla-
tors: theory and molecular dynamics simulation algorithm, J. Chem. Phys. 119 (6)
(2003) 3025–3039,http://dx.doi.org/10.1063/1.1589749.
[106]P. Lopes, B. Roux, A. MacKerell Jr., Molecular modeling and dynamics studies with
explicit inclusion of electronic polarizability: theory and applications, Theor. Chem.
Accounts 124 (2009) 11–28.
[107] S. Patel, C.L. Brooks III, Fluctuating charge forcefields: recent developments and ap-
plications from small molecules to macromolecular biological systems, Mol. Simul.
32 (3–4) (2006) 231–249,http://dx.doi.org/10.1080/08927020600726708.
[108] J.W.Ponder,C.Wu,P.Ren,V.S.Pande,J.D.Chodera,M.J.Schnieders,I.Haque,
D.L. Mobley, D.S. Lambrecht, J. Robert,A.DiStasio,M.Head-Gordon,G.N.I.
Clark, M.E. Johnson, T. Head-Gordon,Current status of the AMOEBA polariz-
able forcefield, J. Phys. Chem. B 114 (8) (2010) 2549–2564,http://dx.doi.
org/10.1021/jp910674d.
[109] J.E. Davis, S. Patel, Charge equilibration forcefields for lipid environments: applica-
tions to fully hydrated DPPC bilayers and DMPC-embedded gramicidin A, J. Phys.
Chem. B 113 (27) (2009) 9183–9196,http://dx.doi.org/10.1021/jp901088g.
[110] D. Robinson, A polarizable force-field for cholesterol and sphingomyelin, J. Chem.
Theory Comput. 9 (5) (2013) 2498–2503,http://dx.doi.org/10.1021/ct400103e.
[111] E. Harder, A.D. MacKerell Jr., B. Roux, Many-body polarization effects and the mem-
brane dipole potential, J. Am. Chem. Soc. 131 (8) (2009) 2760–2761,http://dx.doi.
org/10.1021/ja806825g.
[112] J. Chowdhary, E. Harder, P.E.M. Lopes, L. Huang, A.D. MacKerell Jr., B. Roux, A polar-
izable forcefield of dipalmitoylphosphatidylcholine based on the classical drude
model for molecular dynamics simulations of lipids, J. Phys. Chem. B 117 (31)
(2013) 9142–9160,http://dx.doi.org/10.1021/jp402860e.
[113] B.A. Bauer, T.R. Lucas, D.J. Meninger, S. Patel, Water permeation through DMPC
lipid bilayers using polarizable charge equilibration forcefields, Chem.
```

Phys. Lett. 508 (4–6) (2011) 289–294,http://dx.doi.org/10.1016/j.cplett.2011.
04.052.
[114] A.L. Hickey, C.N. Rowley, Benchmarking quantum chemical methods for the calcu-
lation of molecular dipole moments and polarizabilities, J. Chem. Phys. A 118 (20)
(2014) 3678–3687,http://dx.doi.org/10.1021/jp502475e.
[115] G. Lamoureux, E. Harder, I.V. Vorobyov, B. Roux, A.D. MacKerell Jr., A polarizable
model of water for molecular dynamics simulations of biomolecules, Chem.
Phys. Lett. 418 (13) (2006) 245–249,http://dx.doi.org/10.1016/j.cplett.2005.10.
135.
[116] J.L.F. Abascal, C. Vega, A general purpose model for the condensed phases of water:
TIP4P/2005, J. Chem. Phys. 123 (23) (2005) 234505,http://dx.doi.org/10.1063/1.
2121687.
[117] D. Rozmanov, P.G. Kusalik, Transport coefficients of the TIP4P-2005 water model, J.
Chem. Phys 136 (4) (2012) 044507,http://dx.doi.org/10.1063/1.3677196.
[118] S.J. Marrink, A.H. de Vries, A.E. Mark, Coarse grained model for semiquantitative
lipid simulations, J. Phys. Chem. B 108 (2) (2004) 750–760,http://dx.doi.org/10.
1021/jp036508g.
[119] S.J. Marrink, D.P. Tieleman, Perspective on the Martini model, Chem. Soc. Rev. 42
(2013) 6801–6822,http://dx.doi.org/10.1039/C3CS60093A.
[120] W. den Otter, S. Shkulipa, Intermonolayer friction and surface shear viscosity of
lipid bilayer membranes, Biophys. J. 93 (2) (2007) 423–433,http://dx.doi.org/10.
1529/biophysj.107.105395.
[121]D.H. de Jong, A Molecular View on the Organizational Complexity of Proteins in
Membranes(Ph.D. thesis) University of Groningen, 2013.
[122] A. Gauthier, B. Joós, Stretching effects on the permeability of water molecules
across a lipid bilayer, J. Chem. Phys. 127 (10) (2007)http://dx.doi.org/10.1063/1.
2764079.
[123] J.Wong-Ekkabut,S.Baoukina,W.Triampo,I.-M.Tang,D.P.Tieleman,L.
Monticelli, Computer simulation study of fullerene translocation through
lipid membranes, Nat. Nanotechnol. 3 (6) (2008) 363–368,http://dx.doi.
org/10.1038/nnano.2008.130.
[124] H. Yuan, C.J. Jameson, S. Murad, Exploring gas permeability of lipid membranes
using coarse-grained molecular dynamics, Mol. Simul. 35 (10–11) (2009)
953 – 961,http://dx.doi.org/10.1080/08927020902763839.
[125]R.S.G. D'Rozario, C.L. Wee, E.J. Wallace, M.S.P. Sansom, The interaction of C60 and
its derivatives with a lipid bilayer via molecular dynamics simulations, Nanotech-
nology 20 (11) (2009) 115102.
[126] S.O. Yesylevskyy, L.V. Schäfer, D. Sengupta, S.J. Marrink, Polarizable water model
for the coarse-grained martini forcefield, PLoS Comput. Biol. 6 (6) (2010),
e1000810.http://dx.doi.org/10.1371/journal.pcbi.1000810.
[127] N.D. Winter, G.C. Schatz, Coarse-grained molecular dynamics study of permeability
enhancement in DPPC bilayers by incorporation of lysolipid, J. Phys. Chem B 114
(15) (2010) 5053–5060,http://dx.doi.org/10.1021/jp911309s.
[128] B. Song, H. Yuan, C.J. Jameson, S. Murad, Role of surface ligands in nanoparticle per-
meation through a model membrane: a coarse-grained molecular dynamics simu-
lations study, Mol. Phys. 110 (18) (2012) 2181–2195,http://dx.doi.org/10.1080/
00268976.2012.668964.
[129] B. Song, H. Yuan, S.V. Pham, C.J. Jameson, S. Murad, Nanoparticle permeation in-
duces water penetration, ion transport, and lipidflip-flop, Langmuir 28 (49)
(2012) 16989–17000,http://dx.doi.org/10.1021/la302879r.
[130] P. Gkeka, L. Sarkisov, P. Angelikopoulos, Homogeneous hydrophobic–hydrophilic
surface patterns enhance permeation of nanoparticles through lipid membranes,
J. Phys. Chem. Lett. 4 (11) (2013) 1907–1912,http://dx.doi.org/10.1021/
jz400679z.
[131] P.A. Oroskar, C.J. Jameson, S. Murad, Surface-functionalized nanoparticle perme-
ation triggers lipid displacement and water and ion leakage, Langmuir 31 (3)
(2015) 1074–1085,http://dx.doi.org/10.1021/la503934c.
[132] S.M. Saparov, Y.N. Antonenko, P. Pohl, A new model of weak acid permeation
through membranes revisited: does overton still rule? Biophys. J. 90 (11) (2006)
L86–L88,http://dx.doi.org/10.1529/biophysj.106.084343.
[133] J.M.A. Grime, M.A. Edwards, N.C. Rudd, P.R. Unwin, Quantitative visualization of
passive transport across bilayer lipid membranes, Proc. Natl. Acad. Sci. U. S. A.
105 (38) (2008) 14277–14282,http://dx.doi.org/10.1073/pnas.0803720105.
[134] A. Missner, P. Kügler, Y.N. Antonenko, P. Pohl, Passive transport across bilayer lipid
membranes: Overton continues to rule, Proc. Natl. Acad. Sci. U. S. A. 105 (52)
(2008), E123.http://dx.doi.org/10.1073/pnas.0809606106.
[135] M.A. Wilson, A. Pohorille, Mechanism of unassisted ion transport across membrane
bilayers, J. Am. Chem. Soc. 118 (28) (1996) 6580–6587,http://dx.doi.org/10.1021/
ja9540381.
[136] K. Tu, M. Tarek, M.L. Klein, D. Scharf, Effects of anesthetics on the structure of a
phospholipid bilayer: molecular dynamics investigation of halothane in the hy-
drated liquid crystal phase of dipalmitoylphosphatidylcholine, Biophys. J. 75 (5)
(1998) 2123–2134,http://dx.doi.org/10.1016/s0006-3495(98)77655– 6.
[137] P. Jedlovszky, M. Mezei, Calculation of the free energy profile of H 2 O, O 2 ,CO,CO 2 ,
NO, and CHCl 3 in a lipid bilayer with a cavity insertion variant of the Widom meth-
od, J. Am. Chem. Soc. 122 (21) (2000) 5125–5131,http://dx.doi.org/10.1021/
ja000156z.
[138] J.A. Söderhäll, A. Laaksonen, Molecular dynamics simulations of ubiquinone inside
a lipid bilayer, J. Phys. Chem. B 105 (38) (2001) 9308–9315,http://dx.doi.org/10.
1021/jp011001w.
[139] D. Bas, D. Dorison-Duval, S. Moreau, P. Bruneau, C. Chipot, Rational determination
of transfer free energies of small drugs across the water–oil interface, J. Med. Chem.
45 (1) (2002) 151–159,http://dx.doi.org/10.1021/jm010289a.
[140] J. Ulander, A. Haymet, Permeation across hydrated DPPC lipid bilayers: simulation
of the titrable amphiphilic drug valproic acid, Biophys. J. 85 (6) (2003) 3475–3484,
[http://dx.doi.org/10.1016/s0006-3495(03)74768–](http://dx.doi.org/10.1016/s0006-3495(03)74768–) 7.

```
[141] B.G. Dzikovski, V.A. Livshits, D. Marsh, Oxygen permeation profile in lipid mem-
branes: comparison with transmembrane polarity profile, Biophys. J. 85 (2)
(2003) 1005–1012,http://dx.doi.org/10.1016/s0006-3495(03)74539– 1.
[142] J. Milhaud, New insights into water–phospholipid model membrane interactions,
Biochim. Biophys. Acta Biomembr. 1663 (1–2) (2004) 19–51,http://dx.doi.org/
10.1016/j.bbamem.2004.02.003.
[143] W. Shinoda, M. Mikami, T. Baba, M. Hato, Molecular dynamics study on the ef-
fects of chain branching on the physical properties of lipid bilayers:? 2. Perme-
ability, J. Phys. Chem B 108 (26) (2004) 9346–9356,http://dx.doi.org/10.
1021/jp035998 +.
[144] P. Mukhopadhyay, H.J. Vogel, D.P. Tieleman, Distribution of pentachlorophenol in
phospholipid bilayers: a molecular dynamics study, Biophys. J. 86 (1) (2004)
337 – 345,http://dx.doi.org/10.1016/s0006-3495(04)74109– 0.
[145] K. Shinoda, W. Shinoda, T. Baba, M. Mikami, Comparative molecular dynamics
study of ether- and ester-linked phospholipid bilayers, J. Chem. Phys. 121 (19)
(2004) 9648,http://dx.doi.org/10.1063/1.1806791.
[146] B. Hoff, E. Strandberg, A.S. Ulrich, D.P. Tieleman, C. Posten, 2H-NMR study and mo-
lecular dynamics simulation of the location, alignment, and mobility of pyrene in
POPC bilayers, Biophys. J. 88 (3) (2005) 1818–1827,http://dx.doi.org/10.1529/
biophysj.104.052399.
[147] D. Bemporad, C. Luttmann, J. Essex, Behaviour of small solutes and large drugs in a
lipid bilayer from computer simulations, Biochim. Biophys. Acta Biomembr. 1718
(1–2) (2005) 1–21,http://dx.doi.org/10.1016/j.bbamem.2005.07.009.
[148] T. Sugii, S. Takagi, Y. Matsumoto, A molecular-dynamics study of lipid bilayers: ef-
fects of the hydrocarbon chain length on permeability, J. Chem. Phys. 123 (18)
(2005) 184714,http://dx.doi.org/10.1063/1.2102900.
[149] P. Matsson, C.A.S. Bergström, N. Nagahara, S. Tavelin, U. Norinder, P. Artursson, Ex-
ploring the role of different drug transport routes in permeability screening, J. Med.
Chem. 48 (2) (2005) 604–613,http://dx.doi.org/10.1021/jm049711o.
[150] K.E. Norman, H. Nymeyer, Indole localization in lipid membranes revealed by mo-
lecular simulation, Biophys. J. 91 (6) (2006) 2046–2054,http://dx.doi.org/10.1529/
biophysj.105.080275.
[151] J.C. Mathai, S. Tristram-Nagle, J.F. Nagle, M.L. Zeidel, Structural determinants of
water permeability through the lipid membrane, J. Gen. Physiol. 131 (1) (2007)
69 – 76,http://dx.doi.org/10.1085/jgp.200709848.
[152] J.L. MacCallum, W.F.D. Bennett, D.P. Tieleman, Distribution of amino acids in a lipid
bilayer from computer simulations, Biophys. J. 94 (9) (2008) 3393–3404,http://dx.
doi.org/10.1529/biophysj.107.112805.
[153] J.F. Nagle, J.C. Mathai, M.L. Zeidel, S. Tristram-Nagle, Theory of passive permeability
through lipid bilayers, J. Gen. Physiol. 131 (1) (2007) 77–85,http://dx.doi.org/10.
1085/jgp.200709849.
[154] E.R. McCarney, B.D. Armstrong, R. Kausik, S. Han, Dynamic nuclear polarization
enhanced nuclear magnetic resonance and electron spin resonance studies of hy-
dration and local water dynamics in micelle and vesicle assemblies, Langmuir 24
(18) (2008) 10062–10072,http://dx.doi.org/10.1021/la800334k.
[155] E. Erdtman, D.J. dos Santos, L. Lögren, L.A. Eriksson, Modelling the behavior of 5-
aminolevulinic acid and its alkyl esters in a lipid bilayer, Chem. Phys. Lett. 463
(1–3) (2008) 178–182,http://dx.doi.org/10.1016/j.cplett.2008.08.021.
[156] K. Shinoda, W. Shinoda, M. Mikami, Efficient free energy calculation of water across
lipid membranes, J. Comput. Chem. 29 (12) (2008) 1912–1918,http://dx.doi.org/
10.1002/jcc.20956.
[157] Y. Wang, Y.Z. Ohkubo, E. Tajkhorshid, Gas conduction of lipid bilayers and
membrane channels, Computational Modeling of Membrane Bilayers 2008,
pp. 343–367,http://dx.doi.org/10.1016/s1063-5823(08)00012– 4 (Chapter 12).
[158] P.-L. Chau, K.-M. Tu, K. Liang, S. Chan, N. Matubayasi, Free-energy change of
inserting halothane into different depths of a hydrated DMPC bilayer, Chem.
Phys. Lett. 462 (1–3) (2008) 112–115,http://dx.doi.org/10.1016/j.cplett.
2008.07.037.
[159] J.E. Davis, O. Rahaman, S. Patel, Molecular dynamics simulations of a DMPC bilayer
using nonadditive interaction models, Biophys. J. 96 (2) (2009) 385–402,http://dx.
doi.org/10.1016/j.bpj.2008.09.048.
[160] C. Wei, A. Pohorille, Permeation of membranes by ribose and its diastereomers,
J. Am. Chem. Soc. 131 (29) (2009) 10237–10245,http://dx.doi.org/10.1021/
ja902531k.
[161] C. Das, P.D. Olmsted, M.G. Noro, Water permeation through stratum corneum lipid
bilayers from atomistic simulations, Soft Matter 5 (22) (2009) 4549,http://dx.doi.
org/10.1039/b911257j.
[162] T.J. Müller, F. Müller-Plathe, A comparison of sulfur mustard and heptane penetrat-
ing a dipalmitoylphosphatidylcholine bilayer membrane, J. Hazard. Mater. 168 (1)
(2009) 13–24,http://dx.doi.org/10.1016/j.jhazmat.2009.01.140.
[163] A.A. Mamonov, V.E. Stefanov, B.F. Shchegolev, Molecular dynamics investigation of
nitric oxide (ii) interaction with a model biological membrane, Biochemistry
(Moscow) Supplement Series A, Membr. Cell Biol. 3 (2) (2009) 231–238,http://
dx.doi.org/10.1134/s1990747809020172.
[164] L. Monticelli, E. Salonen, P.C. Ke, I. Vattulainen, Effects of carbon nanoparticles on
lipid membranes: a molecular simulation perspective, Soft Matter 5 (22) (2009)
4433,http://dx.doi.org/10.1039/b912310e.
[165] M. Orsi, J.W. Essex, Permeability of drugs and hormones through a lipid bilayer: in-
sights from dual-resolution molecular dynamics, Soft Matter 6 (16) (2010) 3797,
http://dx.doi.org/10.1039/c0sm00136h.
[166] M.B. Boggara, R. Krishnamoorti, Partitioning of nonsteroidal antiinflammatory
drugs in lipid membranes: a molecular dynamics simulation study, Biophys. J. 98
(4) (2010) 586–595,http://dx.doi.org/10.1016/j.bpj.2009.10.046.
[167] S.L. Fiedler, A. Violi, Simulation of nanoparticle permeation through a lipid
membrane, Biophys. J. 99 (1) (2010) 144–152,http://dx.doi.org/10.1016/j.
bpj.2010.03.039.
```

[168] S. Mitragotri, Y.G. Anissimov, A.L. Bunge, H.F. Frasch, R.H. Guy, J. Hadgraft, G.B.
Kasting, M.E. Lane, M.S. Roberts, Mathematical models of skin permeability:
an overview, Int. J. Pharm. 418 (1) (2011) 115–129,http://dx.doi.org/10.1016/j.
ijpharm.2011.02.023.
[169] R.C. Van Lehn, A. Alexander-Katz, Penetration of lipid bilayers by nanoparticles
with environmentally-responsive surfaces: simulations and theory, Soft Matter 7
(24) (2011) 11392,http://dx.doi.org/10.1039/c1sm06405c.
[170] C. Wei, A. Pohorille, Permeation of nucleosides through lipid bilayers, J. Phys.
Chem. B 115 (13) (2011) 3681–3688,http://dx.doi.org/10.1021/jp112104r.
[171] M. Minozzi, G. Lattanzi, R. Benz, M.P. Costi, A. Venturelli, P. Carloni, Permeation
through the cell membrane of a boron-basedβ-lactamase inhibitor, PLoS ONE 6
(8) (2011), e23187http://dx.doi.org/10.1371/journal.pone.0023187.
[172] M. Paloncýová, K. Berka, M. Otyepka, Convergence of free energy profile of couma-
rin in lipid bilayer, J. Chem. Theory Comput. 8 (4) (2012) 1200–1211,http://dx.doi.
org/10.1021/ct2009208.
[173] A.E. Cardenas, G.S. Jas, K.Y. DeLeon, W.A. Hegefeld, K. Kuczera, R. Elber, Unassisted
transport of n-acetyl-L-tryptophanamide through membrane: experiment and
simulation of kinetics, J. Phys. Chem. B 116 (9) (2012) 2739–2750,http://dx.doi.
org/10.1021/jp2102447.
[174] Z. Ghaemi, M. Minozzi, P. Carloni, A. Laio, A novel approach to the investigation of
passive molecular permeation through lipid bilayers from atomistic simulations, J.
Phys. Chem. B 116 (29) (2012) 8714–8721,http://dx.doi.org/10.1021/jp301083h.
[175] M.B. Boggara, M. Mihailescu, R. Krishnamoorti, Structural association of nonsteroi-
dal anti-inflammatory drugs with lipid membranes, J. Am. Chem. Soc. 134 (48)
(2012) 19669–19676,http://dx.doi.org/10.1021/ja3064342.
[176] J. Lin, B. Novak, D. Moldovan, Molecular dynamics simulation study of the effect of
DMSO on structural and permeation properties of DMPC lipid bilayers, J. Phys.
Chem. B 116 (4) (2012) 1299–1308,http://dx.doi.org/10.1021/jp208145b.
[177] K. Fujimoto, N. Yoshii, S. Okazaki, Free energy profiles for penetration of methane
and water molecules into spherical sodium dodecyl sulfate micelles obtained
using the thermodynamic integration method combined with molecular dynamics
calculations, J. Chem. Phys. 136 (1) (2012) 014511,http://dx.doi.org/10.1063/1.
3671997.
[178] M. Darvas, P.N.M. Hoang, S. Picaud, M. Sega, P. Jedlovszky, Anesthetic molecules
embedded in a lipid membrane: a computer simulation study, Phys. Chem.
Chem. Phys. 14 (37) (2012) 12956,http://dx.doi.org/10.1039/c2cp41581j.
[179] B.W. Holland, C.G. Gray, B. Tomberli, Calculating diffusion and permeability coeffi-
cients with the oscillating forward-reverse method, Phys. Rev. E86 (3)
(2012)http://dx.doi.org/10.1103/physreve.86.036707.
[180] R. Notman, J. Anwar, Breaching the skin barrier—insights from molecular simula-
tion of model membranes, Adv. Drug Deliv. Rev. 65 (2) (2013) 237–250,http://dx.
doi.org/10.1016/j.addr.2012.02.011.
[181] M. Paloncýová, K. Berka, M. Otyepka, Molecular insight into affinities of drugs and
their metabolites to lipid bilayers, J. Phys. Chem. B 117 (8) (2013) 2403–2410,
[http://dx.doi.org/10.1021/jp311802x.](http://dx.doi.org/10.1021/jp311802x.)
[182] D.I. Kopelevich, One-dimensional potential of mean force underestimates activa-
tion barrier for transport acrossflexible lipid membranes, J. Chem. Phys. 139
(13) (2013) 134906,http://dx.doi.org/10.1063/1.4823500.
[183] R.V. Swift, R.E. Amaro, Back to the future: can physical models of passive mem-
brane permeability help reduce drug candidate attrition and move us beyond
QSPR? Chem. Biol. Drug Des. 81 (1) (2012) 61–71,http://dx.doi.org/10.1111/
cbdd.12074.
[184] A.E. Cardenas, R. Elber, Computational study of peptide permeation through
membrane: searching for hidden slow variables, Mol. Phys. 111 (22–23) (2013)
3565 – 3578,http://dx.doi.org/10.1080/00268976.2013.842010.
[185] P. Podloucká, K. Berka, G. Fabre, M. Paloncýová, J.-L. Duroux, M. Otyepka, P.
Trouillas, Lipid bilayer membrane affinity rationalizes inhibition of lipid peroxida-
tion by a natural lignan antioxidant, J. Phys. Chem. B 117 (17) (2013) 5043–5049,
[http://dx.doi.org/10.1021/jp3127829.](http://dx.doi.org/10.1021/jp3127829.)

```
[186] J.M. Nitsche, G.B. Kasting, Permeability offluid-phase phospholipid bilayers:
assessment and useful correlations for permeability screening and other applica-
tions, J. Pharm. Sci. 102 (6) (2013) 2005–2032,http://dx.doi.org/10.1002/jps.
23471.
[187] N.A. Krylov, V.M. Pentkovsky, R.G. Efremov, Nontrivial behavior of water in the
vicinity and inside lipid bilayers as probed by molecular dynamics simulations,
ACS Nano 7 (10) (2013) 9428–9442,http://dx.doi.org/10.1021/nn4042392.
[188] B.C.G. Karlsson, G.D. Olsson, R. Friedman, A.M. Rosengren, H. Henschel, I.A. Nicholls,
How warfarin's structural diversity influences its phospholipid bilayer membrane
permeation, J. Phys. Chem. B 117 (8) (2013) 2384–2395,http://dx.doi.org/10.
1021/jp400264x.
[189] B. Qiao, M. Olvera de la Cruz, Driving force for water permeation across lipid mem-
branes, J. Phys. Chem. Lett. 4 (19) (2013) 3233–3237,http://dx.doi.org/10.1021/
jz401730s.
[190] T.H.F. Thake, J.R. Webb, A. Nash, J.Z. Rappoport, R. Notman, Permeation of polysty-
rene nanoparticles across model lipid bilayer membranes, Soft Matter 9 (43)
(2013) 10265,http://dx.doi.org/10.1039/c3sm51225h.
[191] M. Kang, S.M. Loverde, Molecular simulation of the concentration-dependent
interaction of hydrophobic drugs with model cellular membranes, J. Phys. Chem.
B 118 (41) (2014) 11965–11972,http://dx.doi.org/10.1021/jp5047613.
[192] F.-Y. Bian, J.-W. Zhang, D. Wang, S.-C. Xu, Molecular dynamics simulation of the
permeation of methyldopa through POPC phospholipid bilayer membrane, Acta
Phys. -Chim. Sin. 30 (10) (2014) 1947–1956,http://dx.doi.org/10.3866/PKU.
WHXB201408271.
[193] G.H. Peters, M. Werge, M.N. Elf-Lind, J.J. Madsen, G.F. Velardez, P. Westh, Interac-
tion of neurotransmitters with a phospholipid bilayer: a molecular dynamics study,
Chem. Phys. Lipids 184 (2014) 7–17,http://dx.doi.org/10.1016/j.chemphyslip.2014.
08.003.
[194] R.M. Cordeiro, Reactive oxygen species at phospholipid bilayers: distribution, mo-
bility and permeation, Biochim. Biophys. Acta Biomembr. 1838 (1) (2014)
438 – 444,http://dx.doi.org/10.1016/j.bbamem.2013.09.016.
[195] A. Khajeh, H. Modarress, The influence of cholesterol on interactions and dynamics
of ibuprofen in a lipid bilayer, Biochim. Biophys. Acta Biomembr. 1838 (10) (2014)
2431 – 2438,http://dx.doi.org/10.1016/j.bbamem.2014.05.029.
[196] A.E. Cardenas, R. Shrestha, L.J. Webb, R. Elber, Membrane permeation of a peptide:
it is better to be positive, J. Phys. Chem. B 119 (21) (2015) 6412–6420,http://dx.
doi.org/10.1021/acs.jpcb.5b02122.
[197] S. Jalili, M. Saeedi, Study of curcumin behavior in two different lipid bilayer models
of liposomal curcumin using molecular dynamics simulation, J. Biomol. Struct. Dyn.
14 (2015) 1,http://dx.doi.org/10.1080/07391102.2015.1030692.
[198] L. Yang, J.T. Kindt, Simulation study of the permeability of a model lipid membrane
at thefluid–solid phase transition, Langmuir 31 (7) (2015) 2187–2195,http://dx.
doi.org/10.1021/la504269t.
[199] R. Thind, D.W. O'Neill, A. Del Regno, R. Notman, Ethanol induces the formation of
water-permeable defects in model bilayers of skin lipids, Chem. Commun. 51
(25) (2015) 5406–5409,http://dx.doi.org/10.1039/c4cc08527b.
[200] M. Casalegno, G. Raos, G. Sello, Hydrophobic aggregation and collective absorption
of dioxin into lipid membranes: insights from atomistic simulations, Phys. Chem.
Chem. Phys. 17 (4) (2015) 2344–2348,http://dx.doi.org/10.1039/c4cp05466k.
[201] J.C. Phillips, R. Braun, W. Wang, J. Gumbart, E. Tajkhorshid, E. Villa, C. Chipot, R.D.
Skeel, L. Kalé, K. Schulten, Scalable molecular dynamics with NAMD, J. Comput.
Chem. 26 (16) (2005) 1781–1802,http://dx.doi.org/10.1002/jcc.20289.
[202] J.-P. Ryckaert, G. Ciccotti, H.J. Berendsen, Numerical integration of the Cartesian
equations of motion of a system with constraints: molecular dynamics of
n-alkanes, J. Comput. Phys. 23 (3) (1977) 327–341,http://dx.doi.org/10.1016/
0021 – 9991(77)90098– 5.
```

