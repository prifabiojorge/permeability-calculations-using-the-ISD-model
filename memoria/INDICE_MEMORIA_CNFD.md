# 🧠 ÍNDICE DE MEMÓRIA — Projeto CNFD
## Guia de Contexto Rápido para IAs

**Última atualização:** 2026-04-03  
**Período coberto:** 2026-03-21 a 2026-03-25  
**Pasta base do projeto:** `E:\Documents\DEGOO\CNFD\`

---

## O QUE É ESTE PROJETO

Estudo computacional de **permeabilidade de membrana** da molécula CNFD (naftoquinona semi-sintética anticâncer) através de membrana intestinal enterocitária modelada por dinâmica molecular. Manuscrito em submissão ao **Journal of Chemical Information and Modeling (JCIM)**.

### TL;DR dos Resultados
- **Método:** Simulated Tempering-Enhanced Umbrella Sampling (ST-eUS) + PACF + ISD
- **P_eff = 0.11 ± 0.03 cm/s** → classificado como **alta permeabilidade** (BCS Class I/II)
- **82% da resistência** concentrada no core da bicamada
- **Pipeline completo:** DFT(ORCA) → CHARMM-GUI → GROMACS 2024.3 → WHAM → ISD
- **Tempo de simulação total:** ~3 μs (2.760 ns de produção)
- **Hardware:** COARACI HPC (UNICAMP), AMD EPYC 7742 + NVIDIA A100

---

## ARQUIVOS DE MEMÓRIA DISPONÍVEIS

| # | Arquivo | Conteúdo | Linhas |
|---|---------|----------|--------|
| 1 | `2026-03-21_a_25_CRONOLOGIA_SUBMISSAO_JCIM.md` | **Linha do tempo**: o que foi feito cada dia, status de completude, pendências | ~140 |
| 2 | `2026-03-21_a_25_MANUSCRITO_V10_CONTEUDO.md` | **Ciência completa**: métodos, resultados, figuras, benchmarking, discussão | ~230 |
| 3 | `2026-03-21_a_25_REPRODUTIBILIDADE_JCIM_SCRIPTS.md` | **Dados e scripts**: pacote JCIM, scripts Python, checklist, cover letter | ~260 |
| 4 | `AGENTES_E_SKILLS_DISPONIVEIS.md` | **Agentes e Skills**: Recursos externos de autonomia e ciência | ~40 |
| 5 | `INDICE_MEMORIA_CNFD.md` (este arquivo) | Índice de navegação rápida | ~120 |

---

## COMO USAR ESTA MEMÓRIA

### Se precisa entender "o que foi feito":
→ Leia `2026-03-21_a_25_CRONOLOGIA_SUBMISSAO_JCIM.md`

### Se precisa entender a ciência:
→ Leia `2026-03-21_a_25_MANUSCRITO_V10_CONTEUDO.md`

### Se precisa trabalhar com scripts/dados:
→ Leia `2026-03-21_a_25_REPRODUTIBILIDADE_JCIM_SCRIPTS.md`

### Se precisa de suporte técnico ou científico (Agentes/Skills):
→ Leia `AGENTES_E_SKILLS_DISPONIVEIS.md`

### Se precisa de um número específico:
→ Consulte a tabela abaixo

---

## NÚMEROS-CHAVE (Quick Reference)

### Molécula
| Propriedade | Valor |
|-------------|-------|
| Nome | CNFD (6b,7-dihydro-5H-cyclopenta[b]naphtho[2,1-d]furan-5,6(9aH)-dione) |
| SMILES | `c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2` |
| Fórmula | **C₁₅H₁₀O₃** (238.24 Da) ⚠️ Manuscrito diz C₁₄H₁₀O₃/226.23 |
| logP | 2.4 |

### Simulação
| Parâmetro | Valor |
|-----------|-------|
| Software | GROMACS 2024.3 |
| Force field | CHARMM36m + TIP3P |
| Lipídios | POPC:POPE:CHL:PSM = 4:3:2:1 |
| Átomos totais | ~170.000 |
| Janelas US | 46 (Δz = 0.15 nm) |
| Tempo/janela | 20 ns |
| Réplicas | 3 |
| Temperatura | 310 K (+ tempering 310–350 K) |
| k (restraint) | 3000 kJ/mol/nm² |

### Resultados
| Métrica | Valor |
|---------|-------|
| P_eff (ISD) | **0.11 ± 0.03 cm/s** |
| log₁₀ P_eff | −0.94 |
| P_app estimada | 10⁻⁵ a 10⁻³ cm/s |
| PMF max (core) | +12 kJ/mol |
| PMF min (interface) | −5.1 kJ/mol |
| Inter-replica RMSD | 1.8 ± 0.2 kJ/mol |
| D⊥ range | 4.51×10⁻⁷ a 1.80×10⁻⁵ cm²/s (40×) |
| Core resistance | 82% do total |

---

## PENDÊNCIAS CONHECIDAS (até 25/03)

1. ⏳ Resolver discrepância de fórmula molecular (C₁₄ vs C₁₅)
2. ⏳ Criar repositório GitHub público
3. ⏳ Upload Zenodo → DOI real (substituir `[DOI_PENDING]`)
4. ⏳ Testar reprodução de P_eff com dados do pacote
5. ⏳ Submissão formal ao JCIM
6. ⏳ Recuperar arquivos ITP/MDP do cluster COARACI

---

## MAPA DE ARQUIVOS CRÍTICOS DO PROJETO

```
E:\Documents\DEGOO\CNFD\
├── MANUSCRIPT_CNFD_Membrane_Permeability-v10.docx    # Manuscrito principal
├── MANUSCRIPT_CNFD_Membrane_Permeability-v10.pdf     # PDF final
├── MANUSCRIPT_CNFD_Membrane_Permeability-v10 submetido.txt  # Texto limpo
├── MANUSCRIPT_CNFD_Membrane_Permeability-vSuplemmentar.docx # Material suplementar
├── Cover_Letter_JCIM_Resubmission.md                 # Cover letter
├── CHECKLIST.md                                       # Checklist JCIM
├── figures/                                           # Figuras TIF para submissão
│   ├── 1 - Figure1_System_Methodology_v3.tif
│   ├── 2 - Fig_Final_PMF_Publication_bulk_corrected_v4_clean.tif
│   ├── 3 - Figure4_Peff_Benchmarking_Validated.tif
│   ├── 4 - Fig_Mechanistic_Insight.tif
│   └── FigS1_SMD_trajectory_replica1.tif
├── cnfd.smi / cnfd.mol2                               # Estrutura molecular
├── mol2_to_sdf.py / analyze_*.py / parse_smiles.py   # Scripts de análise
├── prepare_jcim_package.sh                            # Script de empacotamento
├── FETCH_INSTRUCTIONS_SECURE.md                       # Instruções de fetch
├── CNFD_JCIM_Reproducibility_20260323/                # Pacote completo de reprodutibilidade
│   ├── 01_topology/                                   # DFT + cargas
│   ├── 02_system_prep/                                # CHARMM-GUI + GROMACS
│   ├── repository/                                    # Pacote organizado
│   ├── README (489 linhas)                            # Reprodutibilidade
│   └── CNFD_JCIM_Repository_v2.tar.gz                # Pacote comprimido
├── DOSSIE_ANTIGRAVITY_CNFD.md                         # Dossiê técnico
├── task.md                                            # Task tracking
└── memoria/                                           # ESTA PASTA
    ├── INDICE_MEMORIA_CNFD.md                         # (este arquivo)
    ├── AGENTES_E_SKILLS_DISPONIVEIS.md                # Extensões do projeto
    ├── 2026-03-21_a_25_CRONOLOGIA_SUBMISSAO_JCIM.md
    ├── 2026-03-21_a_25_MANUSCRITO_V10_CONTEUDO.md
    └── 2026-03-21_a_25_REPRODUTIBILIDADE_JCIM_SCRIPTS.md
```

---

## CONVERSA RELEVANTE

- **Conversation ID:** `572ef55b-8129-4395-be9a-a92470f6eb39` — "RNEMD Analysis Validation / JCIM Submission Requirements" (criada em 2026-02-01, última modificação 2026-03-23). Esta é a conversa principal onde o pacote de reprodutibilidade JCIM foi construído e a preparação para submissão foi discutida em detalhe.

---
<!-- Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil -->
