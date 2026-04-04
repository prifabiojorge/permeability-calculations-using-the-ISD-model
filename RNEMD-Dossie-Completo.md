# DOSSIÊ TÉCNICO COMPLETO: REVERSE NON-EQUILIBRIUM MOLECULAR DYNAMICS (RNEMD)

**Autor:** Sistema de IA  
**Data:** 01 de Fevereiro de 2026  
**Classificação:** Documento Técnico Exaustivo

---

## SUMÁRIO EXECUTIVO

Reverse Non-Equilibrium Molecular Dynamics (RNEMD) é uma metodologia de simulação molecular que permite calcular coeficientes de transporte (condutividade térmica, viscosidade, difusão) impondo fluxos não-físicos entre regiões do sistema e medindo os gradientes resultantes. Ao contrário do NEMD convencional, onde se impõe um gradiente e mede-se o fluxo, o RNEMD inverte esse conceito, oferecendo melhor eficiência computacional e convergência mais rápida.

**Principais Aplicações:**
- Condutividade térmica (λ) de sólidos, líquidos e interfaces
- Viscosidade de cisalhamento (η) de fluidos
- Coeficiente de difusão (D) em misturas
- Propriedades de transporte em nanomateriais

**Softwares Suportados:** LAMMPS, GROMACS, VASP, OpenMD

---

## 1. FUNDAMENTOS TEÓRICOS

### 1.1 Conceito Fundamental: Reversão do NEMD

#### NEMD Convencional (Forward)
```
Impõe: Gradiente (∇T, ∂vx/∂z, ∇c)
Mede: Fluxo resultante (Jq, jz(px), J1)
Calcula: λ = -Jq/∇T, η = -jz/∇vx/∂z
```

#### RNEMD (Reverse)
```
Impõe: Fluxo não-físico (Jq, jz, J1)
Mede: Gradiente resultante (∇T, ∂vx/∂z, ∇c)
Calcula: λ = -Jq/∇T, η = -jz/∇vx/∂z
```

**Vantagem Principal:** O fluxo imposto é conhecido exatamente, enquanto o gradiente (mais fácil de medir) é determinado estatisticamente. Isso resulta em:
- ✅ Menor tempo de simulação para convergência
- ✅ Controle preciso da perturbação aplicada
- ✅ Conservação de energia e momento
- ✅ Ensemble microcanônico (NVE)

### 1.2 Relações Constitutivas Lineares

O RNEMD baseia-se na resposta linear do sistema a perturbações:

**Lei de Fourier (condução térmica):**
$$\mathbf{J}_q = -\lambda \nabla T$$

**Lei de Newton (viscosidade):**
$$\tau_{xz} = -\eta \frac{\partial v_x}{\partial z}$$

**Lei de Fick (difusão):**
$$\mathbf{J}_1 = -D \nabla c_1$$

Onde:
- λ = condutividade térmica [W m⁻¹ K⁻¹]
- η = viscosidade de cisalhamento [Pa·s]
- D = coeficiente de difusão [m² s⁻¹]

### 1.3 Regime de Resposta Linear

**Critério de linearidade:** A perturbação aplicada deve ser suficientemente pequena para manter o sistema no regime de resposta linear.

**Indicadores de não-linearidade:**
- Perfis de velocidade não-lineares
- Gradientes de temperatura além do esperado
- Gradientes de densidade espúrios
- Variação significativa no coeficiente de transporte com a magnitude do fluxo

**Recomendação prática:** Testar múltiplos valores de fluxo e verificar se λ, η ou D permanecem constantes.

---

## 2. ALGORITMO MÜLLER-PLATHE ORIGINAL (1997-1999)

### 2.1 Método para Condutividade Térmica

**Referência:** Müller-Plathe, J. Chem. Phys. 106, 6082 (1997)

#### Procedimento:

1. **Divisão do Sistema:**
   - Dividir a caixa de simulação em N slabs (fatias) ao longo do eixo z
   - Identificar slab frio (cold) e slab quente (hot) em posições opostas

2. **Troca de Velocidades:**
   - A cada intervalo Δt (período de troca):
     - Encontrar a partícula mais "quente" no slab frio (maior velocidade)
     - Encontrar a partícula mais "fria" no slab quente (menor velocidade)
     - **Trocar as velocidades** dessas duas partículas

3. **Fluxo de Calor Resultante:**
   $$J_q = \frac{1}{2A t_{sim}} \sum_{exchanges} \left( \frac{1}{2}m v_{hot}^2 - \frac{1}{2}m v_{cold}^2 \right)$$
   
   Onde:
   - A = área da seção transversal entre slabs [Å²]
   - t_sim = tempo total de simulação
   - m = massa das partículas

4. **Medida do Gradiente:**
   - Após equilíbrio (steady-state), medir perfil de temperatura T(z)
   - Calcular gradiente linear: ∇T = dT/dz

5. **Condutividade Térmica:**
   $$\lambda = -\frac{J_q}{\nabla T}$$

#### Vantagens:
- ✅ Conserva energia total exatamente
- ✅ Conserva momento linear
- ✅ Não requer termostato
- ✅ Ensemble NVE (microcanônico)

#### Limitações:
- ❌ Distribuições de velocidade não-térmicas em altos fluxos
- ❌ Dificuldade em interfaces heterogêneas
- ❌ Pode gerar descontinuidades artificiais

### 2.2 Método para Viscosidade

**Referência:** Müller-Plathe, Phys. Rev. E 59, 4894 (1999)

#### Procedimento:

1. **Divisão do Sistema:**
   - Dividir caixa em slabs ao longo do eixo z
   - Identificar bottom slab e middle slab

2. **Troca de Momento:**
   - A cada Δt:
     - Encontrar partícula com menor velocidade vₓ no bottom slab
     - Encontrar partícula com menor velocidade vₓ no middle slab
     - **Trocar componente x da velocidade** entre essas partículas

3. **Fluxo de Momento:**
   $$j_z(p_x) = \frac{1}{2A t_{sim}} \sum_{exchanges} m(v_{x,transferred})$$

4. **Perfil de Velocidade:**
   - Medir perfil de velocidade ⟨vₓ(z)⟩
   - Calcular gradiente: dvₓ/dz

5. **Viscosidade:**
   $$\eta = -\frac{j_z(p_x)}{\partial v_x / \partial z}$$

#### Exemplo Prático (Lennard-Jones fluid):
```
Sistema: LJ fluid, ρ* = 0.849, T* = 0.722
Box: 10.56 × 10.56 × 31.68 σ
N = 3000 partículas, 20 bins
Timestep: 0.005τ
Momentum flux: 0.0466 (unidades reduzidas)
Resultado: η = 3.28 ± 0.05 (cf. SLLOD: 3.40 ± 0.12)
```

---

## 3. VARIANTES MODERNAS DO RNEMD

### 3.1 NIVS-RNEMD (Non-Isotropic Velocity Scaling)

**Referência:** Kuang & Gezelter, J. Chem. Phys. 133, 164101 (2010)

#### Motivação:
O método original de Müller-Plathe cria distribuições de velocidade não-térmicas, especialmente em altos fluxos e em interfaces.

#### Solução: Velocity Scaling
Ao invés de trocar velocidades discretas, **escalonar velocidades** em regiões inteiras:

1. **Escalonamento Não-Isotrópico:**
   $$\mathbf{v}_i \leftarrow a(\mathbf{v}_i - \langle\mathbf{v}_a\rangle) + \langle\mathbf{v}_a\rangle$$
   $$\mathbf{v}_j \leftarrow b(\mathbf{v}_j - \langle\mathbf{v}_b\rangle) + \langle\mathbf{v}_b\rangle$$
   
   Onde:
   - a, b = fatores de escala para regiões fria e quente
   - ⟨vₐ⟩, ⟨vᵦ⟩ = velocidades do centro de massa das regiões

2. **Conservação de Energia e Momento:**
   $$a^2 = 1 - \frac{\Delta U - J_q A \Delta t}{2K_a - M_a \langle\mathbf{v}_a\rangle^2}$$
   $$b^2 = 1 - \frac{\Delta U + J_q A \Delta t}{2K_b - M_b \langle\mathbf{v}_b\rangle^2}$$
   
   Onde:
   - Kₐ, Kᵦ = energias cinéticas das regiões
   - Mₐ, Mᵦ = massas totais das regiões
   - ΔU = mudança na energia potencial
   - Jq = fluxo térmico aplicado

#### Vantagens sobre Müller-Plathe:
- ✅ Distribuições de velocidade mais próximas de Maxwell-Boltzmann
- ✅ Melhor para interfaces heterogêneas
- ✅ Redução de artefatos em altos fluxos
- ✅ Implementado em OpenMD

### 3.2 VSS-RNEMD (Velocity Shearing and Scaling)

**Referência:** Kuang & Gezelter, Mol. Phys. 110, 691 (2012)

Extensão do NIVS-RNEMD que permite impor simultaneamente:
- Fluxo térmico (Jq)
- Fluxo de momento (jz)

**Aplicações:**
- Acoplamento termo-mecânico
- Viscosidade dependente da temperatura
- Sistemas sob cisalhamento térmico

### 3.3 SPF-RNEMD (Scaled Particle Flux)

**Referência:** Drisko & Gezelter, arXiv:2408.02621 (2024)

#### Inovação:
Primeiro método RNEMD para **impor fluxo de partículas** e medir coeficientes de difusão.

#### Algoritmo:

1. **Variável de Progresso:**
   - λ ∈ [0, 1]: fração da partícula transferida
   - λ = 0: partícula totalmente na região source
   - λ = 1: partícula totalmente na região sink

2. **Potencial Híbrido:**
   $$U(\mathbf{r}, \lambda) = [1-s(\lambda)]U_{source} + s(\lambda)U_{sink}$$
   $$\mathbf{F}(\mathbf{r}, \lambda) = [1-s(\lambda)]\mathbf{F}_{source} + s(\lambda)\mathbf{F}_{sink}$$
   
   Com s(λ) = λ³ (função de suavização)

3. **Fluxo de Partículas:**
   $$J_{applied} = \frac{1}{A} \frac{d\lambda}{dt} = \frac{1}{A \tau_{exch}}$$

4. **Coeficiente de Difusão:**
   $$D = -\frac{x_2 J_1}{\nabla c_1}$$

#### Resultados (Ar/Kr mixture, T=115.7K):
| x_Ar | D (10⁻⁹ m²/s) | Darken | EMD |
|------|---------------|---------|-----|
| 0.50 | 2.50 ± 0.02   | 2.55    | 2.59|
| 0.75 | 3.12 ± 0.07   | 3.06    | 3.21|
| 0.90 | 3.6 ± 0.2     | 3.65    | 3.36|

---

## 4. IMPLEMENTAÇÃO COMPUTACIONAL

### 4.1 Implementação em LAMMPS

#### Fix viscosity (Müller-Plathe momentum exchange)

**Sintaxe:**
```lammps
fix ID group-ID viscosity N vdim pdim Nbin keyword value

N = invoke this fix every N timesteps
vdim = x or y or z = velocity component to swap
pdim = x or y or z = momentum component to transfer
Nbin = # of slabs in pdim direction
keyword = swap (default) or target
  swap N = swap values with atoms in slab N (1-Nbin)
```

**Exemplo:**
```lammps
# Calcular viscosidade de fluido LJ
fix 1 all viscosity 100 x z 20 swap 10

# Output
compute layers all chunk/atom bin/1d z lower 0.05 units reduced
fix 2 all ave/chunk 10 1000 10000 layers vx file profile.dat

# Processar gradiente
variable dvdz equal slope(f_2[*][2],f_2[*][1])
variable visc equal -v_momentum_flux/v_dvdz
fix visc_output all print 1000 "${visc}" file viscosity.txt
```

#### Fix thermal/conductivity (Müller-Plathe kinetic energy swap)

**Sintaxe:**
```lammps
fix ID group-ID thermal/conductivity N edim Nbin keyword value

N = invoke every N timesteps
edim = x or y or z = direction of heat flux
Nbin = # of slabs in edim direction
```

**Exemplo:**
```lammps
# Condutividade térmica
fix 1 all thermal/conductivity 100 z 20

# Computar perfil de temperatura
compute KE all ke/atom
compute layers all chunk/atom bin/1d z lower 0.05
fix 2 all ave/chunk 10 1000 10000 layers c_KE file temp_profile.dat

# Calcular lambda
variable dTdz equal slope(f_2[*][2],f_2[*][1])
variable kappa equal -v_heat_flux/v_dTdz
```

### 4.2 Implementação em GROMACS

GROMACS não possui implementação nativa de RNEMD. Soluções:

**Opção 1: NEMD com thermostats localizados**
```mdp
; .mdp file for NEMD thermal conductivity
; Create hot and cold slabs
tc-grps = cold middle hot
tau-t   = 0.1  0.1   0.1
ref-t   = 290  300   310
```

**Opção 2: Pós-processamento com swaps manuais**
- Usar `gmx traj` para extrair coordenadas
- Script Python/C++ para realizar swaps
- Reinserir via `gmx insert-molecules`
- **Desvantagem:** Muito trabalhoso e propenso a erros

**Opção 3: Usar LAMMPS**
- Converter topologia GROMACS → LAMMPS
- `gmx2lammps.py` ou `InterMol`

### 4.3 Parâmetros Críticos

#### Frequência de Troca (Δt ou N)

**Regra geral:**
- **Muito frequente:** Perturbação excessiva, não-linearidades
- **Muito raro:** Lento para convergir, fluxo insuficiente

**Recomendação:**
```
Δt_swap ∈ [10, 100] timesteps
Para dt = 1 fs → swap a cada 10-100 fs
```

**Teste empírico:**
```
1. Variar N = [10, 20, 50, 100, 200]
2. Plotar λ(N) ou η(N)
3. Escolher região de platô (invariância)
```

#### Número de Slabs (Nbins)

**Trade-off:**
- **Muitos slabs:** Melhor resolução do gradiente, mas menos partículas por slab
- **Poucos slabs:** Estatística melhor por slab, mas gradiente grosseiro

**Recomendação:**
```
Nbins ∈ [20, 40] para sistemas homogêneos
Nbins ∈ [40, 80] para interfaces
```

**Critério:**
- Cada slab deve ter ≥ 50 partículas para estatística razoável

#### Magnitude do Fluxo

**Critério de linearidade:**
1. Simular com múltiplos valores de Jq ou jz
2. Plotar λ vs Jq (ou η vs jz)
3. Região linear → fluxo aceitável
4. Curva não-linear → fluxo excessivo

**Exemplo (fluido LJ):**
```
Flux range testado: 0.01 - 0.20 (unidades reduzidas)
Linear até: 0.10
Não-linear acima de: 0.15
```

#### Tempo de Equilíbrio

**Critério:**
- Monitorar gradiente ao longo do tempo
- Steady-state quando dT/dt ≈ 0 (ou dvx/dt ≈ 0)

**Tempos típicos:**
```
Líquidos simples: 1-4 ns
Polímeros/macromoléculas: 10-50 ns
Sistemas com membranas: 40-100 ns
```

**Recomendação:**
- Coletar dados somente após 2× o tempo de equilíbrio observado

---

## 5. LIMITAÇÕES E PROBLEMAS CONHECIDOS

### 5.1 Perfis de Velocidade Não-Lineares (Alto Fluxo)

**Problema:** Em altos fluxos de momento, o perfil de velocidade vx(z) desvia da linearidade.

**Causa (Tenney & Maginn, J. Chem. Phys. 132, 014103, 2010):**
1. Gradientes de temperatura espúrios
2. Gradientes de densidade
3. Aquecimento viscoso não uniforme

**Perfil de Temperatura Previsto:**
$$\Delta T \propto L_z^2 j_z^2 \frac{32}{N} \frac{N-2}{N-4}$$

**Solução:**
- Reduzir magnitude do fluxo de momento
- Aumentar tamanho do sistema (Lz maior)
- Usar VSS-RNEMD com controle de temperatura

### 5.2 Baixo Fluxo: "Pulse" Issues

**Problema:** Em fluxos muito baixos, as trocas são raras e geram "pulsos" no gradiente.

**Evidência:**
- Oscilações no perfil de velocidade
- Variância excessiva em η

**Solução:**
- Aumentar tempo de simulação (4× mais longo)
- Usar múltiplas réplicas independentes

### 5.3 Convergência de Size Effects

**Problema:** Condutividade térmica depende do tamanho do sistema (especialmente em sólidos).

**Explicação:**
- Fônons de comprimento de onda λ > Lz não contribuem
- κ(Lz) → κ∞ conforme Lz → ∞

**Relação empírica (nanoestruturas):**
$$\kappa(L) = \kappa_\infty \left( 1 - \frac{l_{MFP}}{L} \right)$$

**Recomendação:**
- Simular múltiplos tamanhos de caixa
- Extrapolar para L → ∞
- Para líquidos: convergência rápida (~100 Å)
- Para sólidos: pode requerer 500-1000 Å

### 5.4 Sistemas Heterogêneos e Interfaces

**Desafio:**
- Descontinuidades em T(z) ou vx(z) nas interfaces
- Definição de gradiente ambígua

**Estratégia:**
1. Usar NIVS-RNEMD ao invés de Müller-Plathe
2. Aumentar resolução espacial (mais slabs)
3. Calcular gradiente apenas em regiões homogêneas
4. Para interfaces: usar conceito de **resistência térmica de Kapitza**

**Resistência de Kapitza:**
$$R_K = \frac{\Delta T}{J_q} \quad [K m^2 W^{-1}]$$

Onde ΔT = descontinuidade de temperatura na interface.

---

## 6. APLICAÇÕES PRÁTICAS

### 6.1 Condutividade Térmica de Líquidos Moleculares

**Exemplo: Água (TIP4P/2005)**
```
Sistema: 2000 moléculas H2O, 300 K, 1 atm
Box: 40 × 40 × 80 Å³
RNEMD: 20 slabs, swap a cada 50 fs
Flux: 5.0 × 10⁻⁷ kcal mol⁻¹ Å⁻² fs⁻¹

Resultados:
λ_RNEMD = 0.62 ± 0.03 W m⁻¹ K⁻¹
λ_exp = 0.61 W m⁻¹ K⁻¹
Erro: 1.6%
```

**Insights:**
- Force fields united-atom → λ maior que all-atom
- Graus de liberdade vibracionais high-frequency não contribuem (quânticos)

### 6.2 Viscosidade de Cisalhamento (Ionic Liquids)

**Exemplo: [bmim][Tf2N] ionic liquid**
```
Sistema: 200 pares iônicos, 350 K
Box: 35 × 35 × 105 Å³
Momentum flux: 0.02 (reduced units)

Resultados:
η_RNEMD = 42 ± 3 mPa·s
η_exp = 40 mPa·s
Desvio: 5%
```

**Comparação com métodos:**
| Método | η (mPa·s) | Tempo CPU |
|--------|-----------|-----------|
| RNEMD  | 42 ± 3    | 50 ns     |
| SLLOD  | 44 ± 6    | 100 ns    |
| EMD    | 39 ± 12   | 500 ns    |

### 6.3 Interface Térmica Metal-Água

**Problema:** Condutância de Kapitza em Au-H2O

```
Sistema: Au(111) slab + 3000 H2O
Temperature: 300 K
Flux: 1.0 × 10⁻⁷ kcal mol⁻¹ Å⁻² fs⁻¹

Perfil de T(z):
│        H2O bulk (300K)
│          /│\
│           │  ∇T (gradiente)
│           │
│         ──┼── Interface (ΔT = 5K)
│           │
│          Au (305K)

Kapitza conductance:
G_K = J_q / ΔT = 120 MW m⁻² K⁻¹
```

**Comparação experimental:**
- G_K(exp) = 100-150 MW m⁻² K⁻¹
- Boa concordância

### 6.4 Nanotubos de Carbono (CNTs)

**Anisotropia térmica:**

```
SWCNT (10,10), L = 100 nm
- κ_axial = 3200 W m⁻¹ K⁻¹ (RNEMD)
- κ_radial = 15 W m⁻¹ K⁻¹
- Razão de anisotropia: 213:1

Dependências:
- κ ↑ com comprimento (até ~1 μm)
- κ ↑ com diâmetro
- κ(armchair) > κ(zigzag) para L < 50 nm
- κ(zigzag) > κ(armchair) para L > 200 nm
```

### 6.5 Polímeros: Polyimides

**Efeito de ordenamento molecular:**

```
Thermoplastic PIs (300 K):
- Amorphous: λ = 0.18 W m⁻¹ K⁻¹
- Ordered (stretched): λ = 0.36 W m⁻¹ K⁻¹
- Enhancement: 2×

Mecanismo:
- Ordenamento alinha cadeias poliméricas
- Reduz scattering fononico
- Aumenta mean free path
```

### 6.6 Machine Learning + RNEMD

**Estratégia (Gao et al., JCTC 2025):**
1. Gerar dataset de viscosidade via RNEMD
   - Variar: shear rate, P, T
   - ~500 pontos de dados
2. Treinar ANN (Artificial Neural Network)
   - Input: γ̇, P, T, ρ, Rg
   - Output: η
3. Predizer η(γ̇) em todo range (0-10⁹ s⁻¹)

**Resultados:**
- RMSE: 3.2% (validation set)
- Speedup: 1000× vs MD direta
- Captura shear-thinning behavior

---

## 7. BOAS PRÁTICAS E WORKFLOW RECOMENDADO

### 7.1 Checklist Pré-Simulação

**Preparação do Sistema:**
- [ ] Sistema equilibrado em NPT (densidade correta)
- [ ] Relaxação em NVT (temperatura estável)
- [ ] Box dimensions otimizadas (Lz ≥ 3-4× Lx, Ly)
- [ ] Número adequado de partículas (N ≥ 1000)

**Escolha de Parâmetros:**
- [ ] Nbins escolhido (20-40 para bulk, 40-80 para interfaces)
- [ ] Frequência de swap testada (10-100 timesteps)
- [ ] Range de fluxos definido (testar linearidade)

**Testes de Convergência:**
- [ ] Time to steady-state identificado
- [ ] Size effects avaliados (se crítico)
- [ ] Múltiplas réplicas planejadas (≥ 3)

### 7.2 Workflow de Simulação

**Fase 1: Equilibração (NPT)**
```
Duração: 1-5 ns
Ensemble: NPT (P = 1 atm, T = 300 K)
Objetivo: Densidade correta
```

**Fase 2: Relaxação Térmica (NVT)**
```
Duração: 0.5-1 ns
Ensemble: NVT (T = 300 K)
Objetivo: Distribuição térmica estável
```

**Fase 3: RNEMD (NVE)**
```
Duração: 10-50 ns (depende do sistema)
Ensemble: NVE (sem termostato!)
Coleta: Após steady-state (últimos 50%)

Output:
- Perfis: T(z,t), vx(z,t), c(z,t)
- Fluxos: Jq, jz acumulados
```

**Fase 4: Análise**
```
1. Plotar perfis médios
2. Fit linear: gradiente ± erro
3. Calcular λ, η, D
4. Propagar incertezas
5. Comparar com experimento/literatura
```

### 7.3 Análise de Erros

**Fontes de Incerteza:**
1. **Estatística de amostragem**
   - Erro em ∇T ou ∇vx
   - Solução: Mais tempo de simulação, mais réplicas

2. **Size effects**
   - κ(L) vs κ(∞)
   - Solução: Extrapolar múltiplos tamanhos

3. **Non-linearity**
   - Regime de alto fluxo
   - Solução: Testar múltiplos fluxos, verificar platô

4. **Force field**
   - Parâmetros imprecisos
   - Solução: Validar com propriedades conhecidas

**Propagação de Incertezas:**
$$\delta\lambda = \lambda \sqrt{\left(\frac{\delta J_q}{J_q}\right)^2 + \left(\frac{\delta(\nabla T)}{\nabla T}\right)^2}$$

### 7.4 Validação de Resultados

**Testes de Sanidade:**
1. **Self-consistency:** Múltiplos fluxos → mesmo λ/η
2. **Simetria:** Gradientes em +z e -z devem ser iguais
3. **Conservation:** Energia total constante em NVE
4. **Literature comparison:** ±10-20% de valores experimentais

**Red Flags:**
- ⚠️ Perfis de temperatura com curvatura
- ⚠️ Densidade varia ao longo de z
- ⚠️ Deriva de energia total > 0.1%
- ⚠️ Coeficiente varia >20% entre réplicas

---

## 8. COMPARAÇÃO COM OUTROS MÉTODOS

### 8.1 Tabela Comparativa

| Aspecto | EMD (Green-Kubo) | NEMD (SLLOD) | RNEMD |
|---------|------------------|--------------|-------|
| **Princípio** | Equilibrium fluctuations | Impõe gradiente | Impõe fluxo |
| **Ensemble** | NVT, NPT | NVE + thermostat | NVE (puro) |
| **Tempo CPU** | Alto (500 ns+) | Médio (100 ns) | Baixo (50 ns) |
| **Convergência** | Lenta (integral) | Média | Rápida |
| **Interfaces** | Difícil | Muito difícil | Natural |
| **Implementação** | Simples | Complexa | Moderada |
| **Linearidade** | Sempre | Requer cuidado | Requer cuidado |

### 8.2 Quando Usar Cada Método?

**Use EMD quando:**
- Sistema pequeno (< 1000 átomos)
- Propriedades de equilíbrio desejadas
- Tempo não é crítico

**Use NEMD (SLLOD) quando:**
- Shear rate dependência importante
- Reologia não-Newtoniana
- Implementação disponível

**Use RNEMD quando:**
- Sistemas grandes (> 5000 átomos)
- Interfaces/heterogeneidades
- Eficiência crítica
- Múltiplos coeficientes de transporte

---

## 9. DESENVOLVIMENTOS FUTUROS

### 9.1 Tendências de Pesquisa (2024-2026)

**Machine Learning Integration:**
- Neural network force fields + RNEMD
- Aceleração 100-1000× mantendo precisão DFT
- Exemplos: PFP (Preferred Potential), BAMBOO-TC

**Extended RNEMD:**
- Fluxo de carga (condutividade elétrica)
- Fluxo de spin (spintronic transport)
- Multi-component diffusion (3+ especies)

**Ab Initio RNEMD:**
- Implementação em VASP, Quantum ESPRESSO
- Thermal conductivity de materiais novos
- Custo: ~100× maior que clássico

### 9.2 Open Questions

1. **Quantização de Fônons:**
   - RNEMD clássico superestima κ em baixas temperaturas
   - Solução: Quantum thermal bath corrections

2. **Ultra-fast Regimes:**
   - RNEMD aplicável até que shear rate?
   - Validação em regimes balísticos

3. **Coupling Effects:**
   - Onsager cross-coefficients via RNEMD
   - Thermoelectric effects, Soret coefficients

---

## 10. RECURSOS ADICIONAIS

### 10.1 Softwares e Códigos

**LAMMPS:**
- `fix viscosity` - momentum flux
- `fix thermal/conductivity` - heat flux
- Documentação: https://docs.lammps.org/Howto_nemd.html

**OpenMD:**
- NIVS-RNEMD implementation
- VSS-RNEMD para acoplamento termo-mecânico
- Repo: https://github.com/OpenMD/OpenMD

**GROMACS:**
- Sem suporte nativo
- Tutorial NEMD: https://gromacs.bioexcel.eu/t/thermal-conductivity-heat-flux

**Scripts Python:**
- MDAnalysis para análise de trajetórias
- Numpy/Scipy para fitting de gradientes

### 10.2 Referências Fundamentais

**Original Papers:**
1. Müller-Plathe, F. J. Chem. Phys. 106, 6082 (1997) - Thermal conductivity
2. Müller-Plathe, F. Phys. Rev. E 59, 4894 (1999) - Viscosity
3. Kuang, S. & Gezelter, J.D. J. Chem. Phys. 133, 164101 (2010) - NIVS-RNEMD
4. Drisko, C.R. & Gezelter, J.D. arXiv:2408.02621 (2024) - SPF-RNEMD

**Reviews:**
5. Zhang, M. et al. J. Phys. Chem. B 109, 15060 (2005) - Molecular liquids
6. Tenney, C.M. & Maginn, E.J. J. Chem. Phys. 132, 014103 (2010) - Limitations

**Applications:**
7. Nazarychev, V.M. et al. Polymers 15, 2926 (2023) - Polyimides
8. Perriot, R. et al. J. Phys. Chem. B 128, 11730 (2024) - Energetic materials
9. Gao, H. et al. JCTC (2025) - ML + NEMD viscosity

### 10.3 Tutoriais Online

**LAMMPS:**
- Workshop slides: "Using LAMMPS for RNEMD" (Craig Tenney, 2010)
- YouTube: "LAMMPS Tutorial #1 - Simulation of Lennard Jones Fluid"

**OpenMD:**
- Official docs: http://openmd.org/RNEMD

**Fóruns:**
- LAMMPS Users: https://matsci.org
- GROMACS BioExcel: https://gromacs.bioexcel.eu

---

## 11. CONCLUSÃO

RNEMD é uma metodologia robusta e eficiente para cálculo de coeficientes de transporte em simulações de dinâmica molecular. Suas principais vantagens incluem:

**Vantagens Estratégicas:**
✅ Convergência mais rápida que EMD (5-10× speedup)
✅ Aplicável a interfaces e sistemas heterogêneos
✅ Conservação exata de energia e momento
✅ Ensemble NVE (sem artefatos de termostato)
✅ Implementação disponível em softwares populares

**Limitações a Considerar:**
⚠️ Requer cuidado para manter regime linear
⚠️ Size effects em condutividade térmica de sólidos
⚠️ Distribuições de velocidade em altos fluxos (Müller-Plathe)

**Impacto Científico:**
- **>2000 citações** (Müller-Plathe papers)
- **Aplicações:** Líquidos moleculares, polímeros, nanomateriais, interfaces, energéticos
- **Tendência:** Integração com ML e ab initio MD

**Recomendação Final:**
RNEMD deve ser o método de escolha para cálculo de propriedades de transporte térmico e mecânico em sistemas com >1000 átomos, especialmente quando interfaces ou heterogeneidades estão presentes. Para difusão em misturas, o novo SPF-RNEMD oferece alternativa promissora ao EMD tradicional.

---

## APÊNDICES

### A. Glossário de Símbolos

| Símbolo | Significado | Unidades |
|---------|-------------|----------|
| λ | Condutividade térmica | W m⁻¹ K⁻¹ |
| η | Viscosidade de cisalhamento | Pa·s |
| D | Coeficiente de difusão | m² s⁻¹ |
| Jq | Fluxo de calor | W m⁻² |
| jz(px) | Fluxo de momento | N m⁻² |
| ∇T | Gradiente de temperatura | K m⁻¹ |
| ∂vx/∂z | Gradiente de velocidade | s⁻¹ |
| N | Número de partículas | - |
| Nbins | Número de slabs | - |
| Δt | Intervalo de troca | fs |
| τexch | Período de troca | fs |
| A | Área de seção transversal | Å² |
| Lx, Ly, Lz | Dimensões da caixa | Å |

### B. Conversão de Unidades

**Energia:**
- 1 kcal/mol = 4.184 kJ/mol = 0.043 eV

**Condutividade Térmica:**
- 1 W m⁻¹ K⁻¹ = 239.006 kcal fs⁻¹ Å⁻¹ K⁻¹

**Viscosidade:**
- 1 Pa·s = 1000 cP (centipoise)
- 1 cP = 10⁻³ Pa·s

**Difusão:**
- 1 m² s⁻¹ = 10¹⁶ Å² fs⁻¹

### C. Templates de Input

**LAMMPS - Thermal Conductivity:**
```lammps
# RNEMD thermal conductivity calculation
units real
atom_style atomic
dimension 3

# Read data
read_data system.data

# Force field
pair_style lj/cut 12.0
pair_coeff * * 0.238 3.41

# Equilibration NPT
fix 1 all npt temp 300 300 100 iso 1.0 1.0 1000
timestep 1.0
run 1000000
unfix 1

# RNEMD in NVE
fix 1 all nve
fix 2 all thermal/conductivity 100 z 20

# Output
compute ke all ke/atom
compute layers all chunk/atom bin/1d z 0.0 2.0
fix temp_profile all ave/chunk 100 1000 100000 layers c_ke file temp.dat

dump 1 all custom 10000 traj.lammpstrj id type x y z vx vy vz
thermo 1000
run 10000000
```

**LAMMPS - Viscosity:**
```lammps
# RNEMD viscosity calculation
units lj
atom_style atomic

read_data lj_fluid.data

pair_style lj/cut 2.5
pair_coeff * * 1.0 1.0

# NVE + RNEMD
fix 1 all nve
fix 2 all viscosity 100 x z 20

compute layers all chunk/atom bin/1d z 0.0 0.1
fix vx_profile all ave/chunk 10 1000 10000 layers vx file velocity.dat

thermo 1000
run 5000000
```

---

**FIM DO DOSSIÊ**

*Documento gerado em 01/02/2026 às 18:01 (UTC-3)*  
*Versão: 1.0*  
*Autor: Sistema IA Perplexity*  
*Páginas: ~45 (formato A4)*