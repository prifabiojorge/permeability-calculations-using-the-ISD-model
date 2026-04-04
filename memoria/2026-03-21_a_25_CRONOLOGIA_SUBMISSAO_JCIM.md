# MEMÓRIA: Cronologia 21–25 de Março de 2026
## Projeto CNFD — Submissão e Pacote de Reprodutibilidade JCIM

**Gerado em:** 2026-04-03  
**Escopo temporal:** 2026-03-21 a 2026-03-25  
**Propósito:** Fornecer contexto completo a outra IA sobre o que foi feito neste período.

---

## Contexto Geral

O projeto CNFD é um estudo de dinâmica molecular (MD) computacional que investiga a **permeabilidade de membrana** do composto CNFD (6b,7-dihydro-5H-cyclopenta[b]naphtho[2,1-d]furan-5,6(9aH)-dione), uma naftoquinona semi-sintética com atividade citotóxica contra câncer de mama e melanoma. O manuscrito intitulado **"Membrane Permeability of a Semi-Synthetic Naphthoquinone Derivative Across Intestinal Enterocyte Membranes: Insights from Enhanced Sampling Molecular Dynamics"** foi preparado para submissão ao **Journal of Chemical Information and Modeling (JCIM)** da ACS.

Neste período de 5 dias, o foco foi a **finalização do manuscrito v10**, preparação de **figuras em formato TIF para submissão**, e a construção completa do **pacote de reprodutibilidade** exigido pelo JCIM.

---

## Linha do Tempo Detalhada

### 21/03/2026 (Sexta-feira) — Finalização do Manuscrito e Figuras

**Atividades:**
1. **Manuscrito v10 finalizado:**
   - `MANUSCRIPT_CNFD_Membrane_Permeability-v10.pdf` (12:38) — PDF final gerado
   - `MANUSCRIPT_CNFD_Membrane_Permeability-v10.docx` (13:05) — DOCX final salvo
   - O manuscrito contém 5 seções principais: Introduction, Methods, Results, Discussion, Conclusions
   - 51 referências bibliográficas
   - 4 figuras principais + 5 figuras suplementares (S1–S5)

2. **Figuras convertidas para TIF (exigência do periódico):**
   - `figures/1 - Figure1_System_Methodology_v3.tif` (14:16, ~8.3 MB) — Estrutura molecular, snapshot do sistema, protocolo ST-eUS, pipeline computacional
   - `figures/2 - Fig_Final_PMF_Publication_bulk_corrected_v4_clean.tif` (14:21, ~308 KB) — Perfil PMF ao longo da bicamada
   - `figures/3 - Figure4_Peff_Benchmarking_Validated.tif` (14:24, ~560 KB) — Integração ISD e benchmarking de permeabilidade
   - `figures/4 - Fig_Mechanistic_Insight.tif` (14:26, ~303 KB) — Sobreposição PMF + D⊥(z)
   - `figures/FigS1_SMD_trajectory_replica1.tif` (14:30, ~520 KB) — Trajetória SMD (suplementar)

3. **Manuscrito suplementar finalizado:**
   - `MANUSCRIPT_CNFD_Membrane_Permeability-vSuplemmentar.docx` (15:06)

### 23/03/2026 (Domingo) — Editorial JCIM + Pacote de Reprodutibilidade

**Atividades manhã (09:00–12:15):**
1. **Leitura do editorial JCIM sobre dados e reprodutibilidade:**
   - `editorial-method-and-data-sharing-and-reproducibility-of-scientific-results.pdf` (09:03)
   - `editorial-text.txt` (09:14) — Texto extraído do editorial para referência rápida
   - O editorial estabelece exigências de:
     - Seção "Data and Software Availability" antes das referências
     - Heading "References" explícito
     - Dados em formato legível por máquina
     - Repositório público (Zenodo/GitHub)

2. **Versão texto do manuscrito criada:**
   - `MANUSCRIPT_CNFD_Membrane_Permeability-v10.txt` (09:21)
   - `manuscript-v10.txt` (09:21) — Referência curta
   - `MANUSCRIPT_CNFD_Membrane_Permeability-v10 submetido.txt` (11:31) — Versão final submetida

3. **Busca de literatura PubChem para a molécula CNFD:**
   - `PubChem_literature_*.csv/.json/.xml` (11:44) — Dados de literatura do PubChem sobre o composto

4. **Arquivos de estrutura molecular criados:**
   - `cnfd.smi` (12:05) — SMILES: `c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2`
   - `cnfd.mol2` (12:14) — Estrutura 3D no formato MOL2

**Atividades tarde (13:00–14:04):**
5. **Scripts de análise molecular criados:**
   - `FETCH_INSTRUCTIONS_SECURE.md` (13:07) — Instruções para buscar arquivos essenciais do cluster COARACI (UNICAMP) via SSH, sem credenciais expostas
   - `mol2_to_sdf.py` (13:08) — Conversor MOL2→SDF (lê átomos e ligações, gera V2000 SDF)
   - `analyze_smiles.py` (13:10) — Parser de SMILES para contagem de átomos e estimativa de MW
   - `analyze_mol2.py` (13:13) — Parser de MOL2 para contagem de elementos e cálculo de MW
   - `parse_smiles.py` (13:14) — Parser alternativo de SMILES com suporte a átomos aromáticos
   - `prepare_jcim_package.sh` (13:33) — Script bash para empacotar dados leves (excluindo .xtc/.trr) para submissão ao JCIM/Zenodo

6. **Pacote de reprodutibilidade JCIM construído (14:00–14:04):**
   - Diretório completo: `CNFD_JCIM_Reproducibility_20260323/`
   - Estrutura:
     ```
     CNFD_JCIM_Reproducibility_20260323/
     ├── 01_topology/          # Otimização quântica + cargas CHELPG
     ├── 02_system_prep/       # CHARMM-GUI + GROMACS (completo com dados de simulação)
     │   └── charmm-gui-6628014308/
     │       ├── gromacs/      # Diretório principal de produção
     │       │   ├── replica1/ # Dados completos da réplica 1
     │       │   ├── wham_validation/
     │       │   ├── analise_wham_full/
     │       │   └── logs/
     │       ├── cnf/          # Parâmetros CHARMM do ligante
     │       └── toppar/       # Force field CHARMM36m
     ├── repository/           # Pacote organizado para publicação
     │   ├── data/
     │   ├── figures/
     │   ├── inputs/
     │   ├── manuscript/
     │   ├── scripts/
     │   ├── README.md
     │   ├── LICENSE (CC-BY 4.0)
     │   └── requirements.txt
     ├── README                # README completo de reprodutibilidade (489 linhas)
     ├── CHECKLIST.md           # Checklist de compliance JCIM
     ├── CNFD_JCIM_Repository_v2.tar.gz  # Pacote comprimido (~59 KB)
     └── prepare_jcim_package.sh
     ```
   - **~3.600 arquivos** foram empacotados, a maioria sendo dados de simulação da réplica 1 (.xvg, .gro, .log, .mdp)

### 24–25/03/2026 — Sem atividade significativa de modificação de arquivos

Nenhum arquivo novo foi criado ou modificado nestes dois dias no diretório CNFD.

---

## Status ao Final do Período

### ✅ Concluído
- Manuscrito v10 completo e "submetido" (versão texto extraída)
- 4 figuras principais + 1 suplementar em formato TIF
- Manuscrito suplementar docx
- Estrutura molecular em SMILES, MOL2 (SDF planejado mas não concluído)
- Scripts de análise molecular (4 scripts Python)
- Script de empacotamento JCIM (`prepare_jcim_package.sh`)
- Pacote de reprodutibilidade completo com README detalhado
- Checklist de compliance JCIM
- Cover letter para re-submissão (draft)

### ⏳ Pendente (ao final de 25/03)
- [ ] Criar repositório GitHub público
- [ ] Upload para Zenodo e obtenção de DOI
- [ ] Atualizar manuscrito com DOI real (placeholder `[DOI_PENDING]`)
- [ ] Testes finais de reprodutibilidade (executar scripts com dados fornecidos)
- [ ] Validar que P_eff = 0.11 cm/s é reproduzido
- [ ] Gerar .docx final com seção "Data and Software Availability"
- [ ] Submissão formal ao JCIM

---
<!-- Dr. F�bio Jorge de Nazar� Ferreira - fabio.ferreira@ufam.edu.br - Brazil -->
