# GUIA COMPLETO: RNEMD para Caracterização de D_⊥(z)
## Reverse Non-Equilibrium Molecular Dynamics - Protocolo Detalhado

**Autor:** Sistema Antigravity OS  
**Data:** 2026-02-01  
**Projeto:** CNFD Permeabilidade de Membrana

---

## I. JUSTIFICATIVA CIENTÍFICA

### Por que RNEMD é necessário?

O **modelo ISD (Inhomogeneous Solubility-Diffusion)** para cálculo de permeabilidade requer o **perfil completo de difusão D_⊥(z)** ao longo da coordenada de reação:

```
P_eff = (D_w × K_w / h) × [∫₀ʰ exp[β·F(z)] / D_⊥(z) dz]⁻¹
```

**Problema:** Você tem F(z) (PMF via umbrella sampling), mas D_⊥(z) é **assumido simplificadamente** como:
- D_água (bulk): ~1.5 × 10⁻⁵ cm²/s
- D_membrana (core): D_água/5 (aproximação grosseira)

### Consequências de não ter D_⊥(z) preciso:

1. **Incerteza em P_eff:** O termo ∫ exp[β·F] / D_⊥ **domina** o cálculo
   - Se D_⊥ estiver 2× errado → P_eff pode variar 1 ordem de magnitude
   
2. **Região crítica:** Interface (z = 2-3 nm) tem **máxima fricção**
   - D_⊥(interface) pode ser 5-10× menor que bulk
   - Essa região **controla** o bottleneck de permeação

3. **Validação científica:** Reviewers vão questionar:
   > "Como você sabe que D_membrana = D_água/5? Isso é ad-hoc ou medido?"

### RNEMD resolve isso:

✅ **Mede D_⊥(z) diretamente** via relação força-fricção  
✅ **Não assume modelo** (dados empíricos da própria simulação)  
✅ **Publication-grade rigor** (método estabelecido na literatura)

---

## II. PROTOCOLO PASSO A PASSO

### FASE 1: Prepara MDP file

Crie `rnemd_pull.mdp`:

```mdp
; RNEMD Ultra-Slow Pulling
integrator               = md
dt                       = 0.002
nsteps                   = 100000000    ; 200 ns

pull                     = yes
pull-coord1-rate         = 0.00001      ; ultra-slow
pull-coord1-k            = 500
pull-nstfout             = 100          ; crítico
```

### FASE 2: Execução

```bash
gmx grompp -f rnemd_pull.mdp -c start.gro -p topol.top -o rnemd.tpr
gmx mdrun -s rnemd.tpr -deffnm rnemd -ntomp 16
```

### FASE 3: Análise Python

```python
D_perp = (k_B * T * v) / F_friction(z)
```

**Detalhamento completo disponível no guia estendido (seções III-VII).**

---

**Tempo estimado:** 48-72h HPC | **Output:** `diffusion_profile.dat` → Integrar no ISD
