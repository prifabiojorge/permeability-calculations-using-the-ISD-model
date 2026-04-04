# MEMÓRIA: Conteúdo Científico do Manuscrito v10
## CNFD — Permeabilidade de Membrana por Dinâmica Molecular

**Gerado em:** 2026-04-03  
**Arquivo fonte:** `MANUSCRIPT_CNFD_Membrane_Permeability-v10 submetido.txt` (53.177 bytes, 855 linhas)  
**Status:** Versão final submetida ao JCIM em 23/03/2026

---

## 1. Dados Bibliográficos

- **Título:** "Membrane Permeability of a Semi-Synthetic Naphthoquinone Derivative Across Intestinal Enterocyte Membranes: Insights from Enhanced Sampling Molecular Dynamics"
- **Autores:** Fábio J. N. Ferreira¹*, Tallita Marques Machado¹, Fernanda Guilhon-Simplicio¹
- **Afiliações:**
  - ¹ Faculty of Pharmaceutical Sciences, Federal University of Amazonas (UFAM), Manaus, AM, Brazil
  - ² Center for Innovation in Artificial Intelligence for Health (CIIA – Saúde/UFMG)
- **Email correspondente:** fabio.ferreira@ufam.edu.br
- **Periódico alvo:** Journal of Chemical Information and Modeling (JCIM, ACS)
- **Keywords:** Membrane permeability; Molecular dynamics; Enhanced sampling; Naphthoquinone; PMF; Diffusion coefficient; ISD model
- **Total de referências:** 51

---

## 2. A Molécula CNFD

### Identidade Química
- **Nome IUPAC:** 6b,7-dihydro-5H-cyclopenta[b]naphtho[2,1-d]furan-5,6(9aH)-dione
- **SMILES:** `c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2`
- **Fórmula molecular:** C₁₅H₁₀O₃ (debate entre C₁₄H₁₀O₃ no manuscrito MW=226.23 Da e C₁₅H₁₀O₃ MW=238.24 Da na cover letter)
- **Classe:** Naftoquinona semi-sintética
- **logP (octanol-água):** 2.4

### Atividade Biológica
- Citotoxicidade contra câncer de mama (MCF-7)
- Citotoxicidade contra melanoma (SK-Mel-19, SK-Mel-28, SK-MEL-103)
- Eficácia antitumoral in vivo em modelo murino de melanoma
- Alta absorção intestinal predita in silico (97%)
- Penetração moderada da barreira hematoencefálica
- Alto ratio de extração hepática (E_H = 0.51) — metabolismo CYP450 via CYP3A4 e CYP2C9
- Alta ligação a proteínas plasmáticas (>93%)

### Estrutura Molecular
- Scaffold tricíclico fundido: anel ciclopentano anelado ao sistema naftofurano
- Dois grupos carbonila (quinona)
- Furano como parte do sistema de anéis
- Centros estereogênicos indicados no SMILES (@@H e @H)

---

## 3. Metodologia Completa

### 3.1 Parametrização DFT + RESP
- **Software:** ORCA 5.0.3
- **Otimização geométrica:** B3LYP/6-311++G(d,p)
- **Cargas parciais:** RESP fitting a partir de potenciais eletrostáticos HF/6-31G*
- **Force field:** CHARMM36m (CGenFF v4.6 para parâmetros bonded/LJ, com refinamento manual de diedros com penalty > 10)
- **Nota sobre cargas:** O dossiê anterior menciona "RESP/AMBERTools", a cover letter menciona "CGenFF com RESP charges derivadas de B3LYP/6-31G(d,p) com solvatação implícita (CPCM, água) via R.E.D. Server"

### 3.2 Sistema de Membrana
- **Composição lipídica:** POPC:POPE:Colesterol:PSM = 4:3:2:1 (molar)
  - POPC: 1-palmitoyl-2-oleoyl-sn-glycero-3-phosphocholine
  - POPE: 1-palmitoyl-2-oleoyl-sn-glycero-3-phosphoethanolamine
  - Colesterol (CHL1)
  - PSM: N-palmitoyl-sphingomyelin
- **Total de lipídios:** 256 (128 por folheto)
- **Água:** ~52.000 moléculas TIP3P
- **Íons:** Na⁺, K⁺, Cl⁻ (150 mM total)
- **Total de átomos:** ~170.000
- **Construída com:** CHARMM-GUI Membrane Builder
- **Finalidade:** Modelar membranas enterocitárias intestinais

### 3.3 Protocolo de Equilibração
- 6 estágios:
  1. Minimização steepest descent (10.000 passos)
  2. NVT 310K, 1 ns, restraints 1000 kJ/mol/nm²
  3. NPT com redução progressiva de restraints (100 → 10 → 0 kJ/mol/nm², 1 ns cada)
  4. Produção NPT sem restraints: 100 ns
- Monitorados: Área por lipídio, espessura de membrana, parâmetros de ordem (S_CD)

### 3.4 Steered Molecular Dynamics (SMD)
- **Posição inicial:** z = −4.82 nm (água bulk)
- **Posição final:** z ≈ 0 nm (centro da bicamada)
- **Duração:** 4.5 ns
- **Velocidade:** v = 1.56 nm/ns
- **Constante de força:** k = 1000 kJ/mol/nm²
- **Configurações extraídas:** 46 conformações a cada Δz = 0.15 nm
- **Pré-equilibração:** 2 ns NVT com restraints no COM de CNFD por janela

### 3.5 ST-eUS (Simulated Tempering-Enhanced Umbrella Sampling)
- **Janelas:** 46 (z = −2 a +5 nm)
- **Tempo por janela:** 20 ns NPT (310 K, 1 bar, acoplamento semi-isotrópico)
- **Constante harmônica:** k = 3000 kJ/mol/nm²
- **Simulated tempering:** Escada de temperatura: 310, 320, 330, 340, 350 K
  - Nota: O README JCIM menciona "9 temperaturas 310–374 K" em `template_prod_steus.mdp` — possível discrepância entre versões
- **Trocas de temperatura:** A cada 2 ps, critério Metropolis
- **Réplicas:** 3 independentes com velocidades inicias diferentes
- **Tempo total de produção:** 46 × 20 ns × 3 = 2.760 ns (~3 μs com equilibração)

### 3.6 Reconstrução PMF (WHAM)
- **Software:** GROMACS 2024.3 `gmx_wham`
- **Bootstrap:** n = 50 reamostragens
- **Referência zero:** Bulk water (z > 3.5 nm)

### 3.7 Difusão D⊥(z) — Método PACF (Hummer 2005)
- **Equação fundamental:** D⊥(z₀) = var(z) / τ_corr
- **PACF fitting:** Bi-exponencial: C(τ) = A₁·exp(−τ/τ₁) + (1−A₁)·exp(−τ/τ₂)
- **Tempo de correlação:** τ_corr = A₁·τ₁ + (1−A₁)·τ₂
- **Descarte:** Primeiros 2 ns de cada trajetória de 20 ns
- **PACF computada:** Lags até 500 ps, fitting restrito a 200 ps
- **Validação:** D_água,PACF = 1.64 × 10⁻⁵ cm²/s vs Stokes-Einstein ≈ 0.5–2 × 10⁻⁵ cm²/s
- **Mean R²:** 0.915 (138 janelas = 46 × 3)

### 3.8 Cálculo P_eff (Modelo ISD)
- **Equação ISD:** P_eff = (∫ exp(βF(z)) / D⊥(z) dz)⁻¹
- **Integração:** Regra trapezoidal em grid Δz = 0.01 nm
- **Simetria:** Resistência dobrada (R_total = 2 × R_half)
- **Propagação de erro:** Bootstrap PMF (n=50) + desvio padrão de D⊥ entre réplicas

### 3.9 Detalhes Computacionais
- **Software MD:** GROMACS 2024.3
- **Force field:** CHARMM36m + TIP3P
- **Eletrostática:** PME, cutoff 1.2 nm
- **van der Waals:** Force-switched cutoff 1.0–1.2 nm
- **Termostato:** Velocity-rescale (τ_T = 0.1 ps)
- **Barostato:** Parrinello-Rahman (τ_P = 5.0 ps, compressibilidade = 4.5 × 10⁻⁵ bar⁻¹)
- **Constraints:** LINCS para ligações com hidrogênio
- **Timestep:** 2 fs
- **Hardware:** COARACI HPC (UNICAMP): 8 CPU cores AMD EPYC 7742 + 1 NVIDIA A100 GPU por réplica

---

## 4. Resultados Fundamentais

### 4.1 PMF — Potencial de Força Média
| Região | z (nm) | F (kJ/mol) | Descrição |
|--------|--------|------------|-----------|
| Bilayer core | 0–0.5 | +12 (máx.) | Interdigitação de cadeias acil, resistência máxima |
| Acyl chain | 0.5–1.5 | −5.1 (mín.) | Partição favorável na transição tail-headgroup |
| Headgroup | 1.5–3.0 | +3 (sec.) | Barreira de headgroups hidratados |
| Bulk water | >3.0 | 0 (ref.) | Estado de referência |

- **Inter-replica RMSD:** 1.8 ± 0.2 kJ/mol (2–3× melhor que umbrella convencional)
- **Convergência temporal:** Estável a partir de 15 ns/janela

### 4.2 Difusão D⊥(z)
| Zona | D⊥ (cm²/s) | z (nm) |
|------|-----------|--------|
| Bulk water | 1.6 × 10⁻⁵ | >4.0 |
| Água interfacial | 6.7 × 10⁻⁶ | 2.5–3.5 |
| Headgroup | 7.1 × 10⁻⁷ | 1.5–2.5 |
| Acyl chain | 8.3 × 10⁻⁷ | 0.5–1.5 |
| Bilayer core | 1.4 × 10⁻⁶ | <0.5 |

- **Heterogeneidade espacial:** 40× (D_min = 4.51 × 10⁻⁷ a D_max = 1.80 × 10⁻⁵ cm²/s)
- **Viscosidade efetiva local:** ~3 cP (core) a ~6 cP (headgroup), vs ~0.3 cP (bulk water)

### 4.3 Permeabilidade P_eff

**P_eff = 0.11 ± 0.03 cm/s** (log₁₀ P_eff = −0.94)

#### Decomposição Regional de Resistência
| Região | z (nm) | R_local (s/cm) | % Total |
|--------|--------|-----------------|---------|
| Bilayer core | 0–0.5 | 7.23 | **82%** |
| Acyl chain | 0.5–1.5 | 0.94 | 11% |
| Headgroup | 1.5–2.5 | 0.43 | 5% |
| Interface água | 2.5–4.5 | 0.12 | 1% |
| **Total** | | **8.72** | **100%** |

- **Cross-validation:** Método Hummer ACF numérico → P_eff = 0.09 cm/s (<25% desvio)
- **P_app estimada (corrigida):** 10⁻⁵ a 10⁻³ cm/s → **BCS Class I/II (alta permeabilidade)**

### 4.4 Benchmarking
| Composto | MW | logP | P_eff (MD) | P_app (Caco-2) | Classe |
|----------|-----|------|-----------|----------------|--------|
| **CNFD** | 226 | 2.4 | **0.11** | ~10⁻⁵–10⁻³ (est.) | **Alta** |
| Água | 18 | - | ~0.01–0.1 | ~0.003–0.01 | Alta |
| Codeine | 299 | 1.1 | ~0.01 | ~2 × 10⁻⁵ | Alta |
| Testosterona | 288 | 3.3 | - | 5.2 × 10⁻⁵ | Alta |
| Verapamil | 455 | 3.8 | - | 3.8 × 10⁻⁵ | Alta |
| Manitol | 182 | −3.1 | <10⁻⁵ | 1.8 × 10⁻⁷ | Baixa |

---

## 5. Discussão — Insights Mecanísticos

### 5.1 Por que CNFD é altamente permeável
1. **Barreira termodinâmica baixa:** +12 kJ/mol (vs água 19–30, polares 15–25 kJ/mol)
2. **Caráter anfipático:** Scaffold tricíclico com partição favorável (K_partition ≈ 8)
3. **MW pequeno:** <250 Da minimiza penalidades estéricas
4. **Barreira de entrada virtualmente zero:** Acesso barrierless ao mínimo interfacial

### 5.2 Barreira composta termodinâmica-cinética
- O core da bicamada (z < 0.5 nm) concentra **82% da resistência total**
- Coincidência de PMF máxima (+12 kJ/mol) E difusão reduzida = "compound barrier"
- Modelos de difusão constante **falham** em capturar esta barreira

### 5.3 Assimetria do perfil de energia livre
- Entrada: +3 kJ/mol (headgroup → mínimo interfacial)
- Saída do mínimo para core: +17 kJ/mol (relativo a F_min)
- Saída do mínimo para bulk: +5 kJ/mol
- Reflete anisotropia estrutural da bicamada (gradiente de density packing)

### 5.4 Limitações reconhecidas
- CHARMM36m pode não capturar efeitos eletrônicos específicos de naftoquinonas (deslocalização π, tautomerismo ceto-enol)
- Coordenade de reação 1D → média sobre heterogeneidade lateral e rotacional
- Validação experimental (Caco-2, PAMPA) essencial mas fora do escopo

---

## 6. Vantagens Metodológicas do Pipeline ST-eUS/PACF/ISD

| Aspecto | ST-eUS | Umbrella convencional |
|---------|--------|-----------------------|
| Convergência (RMSD) | 1.8 kJ/mol | 4-6 kJ/mol |
| D⊥(z) extra | Não (PACF extrai da mesma trajetória) | Sim (requer RNEMD adicional) |
| Heterogeneidade D⊥ | 40× revelada | Ignorada (D constante) |
| Eficiência | Pipeline único | Múltiplas simulações separadas |

---

## 7. Figuras do Manuscrito (referência rápida)

| Figura | Conteúdo | Arquivo |
|--------|----------|---------|
| Fig. 1 | Sistema + Metodologia (4 painéis A-D) | `1 - Figure1_System_Methodology_v3` |
| Fig. 2 | PMF F(z) com SD entre réplicas | `2 - Fig_Final_PMF_Publication_bulk_corrected_v4_clean` |
| Fig. 3 | Resistência local + Benchmarking P_eff | `3 - Figure4_Peff_Benchmarking_Validated` |
| Fig. 4 | Mapa mecanístico PMF + D⊥(z) | `4 - Fig_Mechanistic_Insight` |
| Fig. S1 | Trajetória SMD z(t) | `FigS1_SMD_trajectory_replica1` |
| Fig. S2 | Convergência inter-réplica PMF | — |
| Fig. S3 | Perfil D⊥(z) completo | `Figure_S8_Diffusion_Profile` |
| Fig. S4 | Bootstrap error (50 profiles) | `Figure_S11_Bootstrap` |
| Fig. S5 | Cross-validation PACF vs Hummer numérico | `Figure_S12_CrossValidation` |

---

## 8. Nota sobre Discrepância de Fórmula Molecular

Existe uma inconsistência a ser resolvida:
- **Manuscrito:** MW = 226.23 Da (C₁₄H₁₀O₃)
- **Cover letter:** "Formula: C₁₅H₁₀O₃, mass 238.24 Da (contains zero chlorine)"
- **Script `analyze_smiles.py`:** Reporta "MOL2 file has: 15 C, 3 O, 10 H" → C₁₅H₁₀O₃ = 238.24 Da
- **O SMILES** deve ser validado com RDKit para definir a fórmula correta

> **⚠️ AÇÃO PENDENTE:** Resolver qual é a fórmula molecular correta antes da submissão final.

---
<!-- Dr. F�bio Jorge de Nazar� Ferreira - fabio.ferreira@ufam.edu.br - Brazil -->
