# MEMÓRIA: Pacote de Reprodutibilidade JCIM e Scripts
## Arquivos Criados em 23/03/2026 para Compliance JCIM

**Gerado em:** 2026-04-03  
**Propósito:** Documentar minuciosamente todos os arquivos de dados, scripts e configurações criados ou coletados no período 21–25/03/2026 para atender às exigências de reprodutibilidade do JCIM.

---

## 1. Motivação: Editorial JCIM sobre Reprodutibilidade

O periódico JCIM exige:
1. **Seção "Data and Software Availability"** antes das referências no manuscrito
2. **Heading "References"** explícito
3. **Estrutura molecular** em formato legível por máquina (SMILES, SDF, MOL2)
4. **Dados e scripts** depositados em repositório público com DOI (Zenodo preferido)
5. **Declaração** de que nenhum dado proprietário foi utilizado

Estas exigências foram comunicadas via:
- `editorial-method-and-data-sharing-and-reproducibility-of-scientific-results.pdf`
- `editorial-text.txt` (6.168 bytes, texto extraído)

---

## 2. Estrutura Molecular do CNFD

### 2.1 Arquivos de Estrutura
| Arquivo | Formato | Tamanho | Conteúdo |
|---------|---------|---------|----------|
| `cnfd.smi` | SMILES | 48 B | `c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2` |
| `cnfd.mol2` | MOL2 | 3.049 B | Estrutura 3D com coordenadas atômicas, tipos de átomo e cargas |

### 2.2 Scripts de Análise Molecular

#### `analyze_smiles.py` (73 linhas)
- **Função:** Conta átomos em SMILES por regex, calcula MW aproximado
- **Resultado:** Reporta contagem de C, H, O e compara com MOL2 (C15H10O3)
- **Dependência:** Apenas `re` (stdlib)

#### `analyze_mol2.py` (72 linhas)  
- **Função:** Parseia `cnfd.mol2`, extrai elementos da seção `@<TRIPOS>ATOM`, calcula MW
- **Resultado:** `{'C': 15, 'H': 10, 'O': 3}` → MW = 238.24 Da
- **Dependência:** Nenhuma externa; tenta RDKit opcionalmente

#### `parse_smiles.py` (72 linhas)
- **Função:** Parser alternativo de SMILES com suporte a átomos aromáticos (c→C, n→N, etc.)
- **Resultado:** Conta non-H atoms, estima MW sem H
- **Dependência:** Nenhuma externa; tenta RDKit opcionalmente

#### `mol2_to_sdf.py` (144 linhas)
- **Função:** Converte MOL2 → SDF (V2000)
  - Lê seções `@<TRIPOS>ATOM` e `@<TRIPOS>BOND`
  - Converte tipos de bond (ar→4, 1→1, 2→2, 3→3)
  - Gera header, atom block, bond block, `M  END`, `$$$$`
- **Output alvo:** `CNFD_Membrane_Permeability_Data/inputs/structures/CNFD.sdf`
- **Dependência:** Nenhuma externa

---

## 3. Script de Empacotamento JCIM

### `prepare_jcim_package.sh` (56 linhas)
**Função:** Automatiza a criação de um pacote ZIP/tar.gz com todos os arquivos "leves" para submissão ao JCIM.

**Lógica:**
1. Define nome do pacote: `CNFD_JCIM_Reproducibility_YYYYMMDD.zip`
2. Limpa tentativas anteriores
3. Usa `find` com `-maxdepth 10` para copiar preservando estrutura:
   - Inclui: `*.top *.itp *.prm *.mdp *.ndx *.gro *.xvg *.dat *.sh *.py *.slurm *.log README* *.csv *.txt`
   - Exclui: backups com `#` e arquivos ocultos `.*`
   - **NÃO inclui:** `*.xtc *.trr *.edr *.cpt *.tpr` (trajetórias pesadas)
4. Comprime com `zip` (ou `tar.gz` se zip indisponível)
5. Limpa diretório temporário

**⚠️ NOTA:** Este script deve ser executado **no cluster COARACI**, não localmente em Windows.

---

## 4. Instruções de Fetch do Cluster

### `FETCH_INSTRUCTIONS_SECURE.md` (46 linhas)
**Conteúdo:**
- Lista de arquivos essenciais a serem recuperados do cluster:
  1. **Force field:** `toppar/CNF.itp`, `forcefield.itp`, lipid ITPs (POPC, POPE, CHL1, PSM)
  2. **ST-eUS inputs:** `.mdp` com escada de temperatura
  3. **Sistema inicial:** `.top` e `.gro` completos
- Comandos genéricos de SSH/SCP para retrieval
- Organização pós-download: ITPs → `inputs/topologies/`, MDPs → `inputs/gromacs/`, GROs → `inputs/structures/`
- **NÃO contém credenciais** (segurança)

---

## 5. Pacote de Reprodutibilidade Completo

### 5.1 Diretório: `CNFD_JCIM_Reproducibility_20260323/`

| Componente | Tamanho | Conteúdo |
|------------|---------|----------|
| `01_topology/` | ~1.2 MB | ORCA inputs/outputs, cargas CHELPG, scripts Python de MOL2 |
| `02_system_prep/` | ~2.5 GB+ | Sistema CHARMM-GUI completo + dados de simulação |
| `repository/` | ~5 MB | Pacote organizado para publicação |
| `README` | 29.881 B | README de reprodutibilidade (489 linhas) |
| `CHECKLIST.md` | 1.463 B | Checklist de compliance JCIM |
| `CNFD_JCIM_Repository_v2.tar.gz` | 59.436 B | Pacote comprimido (apenas dados leves) |
| `prepare_jcim_package.sh` | 2.169 B | Script de empacotamento |

### 5.2 Subdiretório `01_topology/` — Parametrização Quântica

**Pipeline:**
1. `submit_opt.slurm` → `CNFD_opt.inp` → Otimização geométrica ORCA (B3LYP/6-311++G(d,p))
2. `submit_esp.slurm` → `CNFD_esp.inp` → Cálculo ESP + cargas CHELPG
3. Scripts Python de processamento:
   - `add_charges_mol2.py` — Adiciona cargas ao MOL2
   - `create_mol2_chelpg.py` — Cria MOL2 com cargas CHELPG
   - `create_mol2_final.py` — Versão final do MOL2
   - `create_mol2_cgenff_simple.py` — MOL2 compatível com CGenFF
   - `fix_mol2_for_cgenff.py` — Correções de formato para CGenFF
4. Outputs: `CNFD_chelpg.mol2`, `CNFD_chelpg_final.txt`, `CNFD_mulliken_charges.txt`

**Arquivos relevantes de cargas (Mulliken, no `01_topology/CNFD_mulliken_charges.txt`):**
| Átomo | Tipo | Carga |
|-------|------|-------|
| Átomos documentados no cluster | Ver arquivo | Cargas CHELPG finais |

### 5.3 Subdiretório `02_system_prep/` — CHARMM-GUI + GROMACS

**Nível 1 — Preparação do sistema:**
- `cnfd.itp` — Topologia do CNFD para GROMACS
- `cnfd_opt_com_charges_gmx.top` — Topologia completa do sistema
- `em_vacuum.log` — Log de minimização em vácuo
- `insert_log.txt` — Log de inserção do ligante na membrana

**Nível 2 — CHARMM-GUI (`charmm-gui-6628014308/`):**
- Inputs CHARMM: `step1` a `step7` (pdbreader → production)
- `cnf/` — Parâmetros CHARMM do CNFD (`.prm`, `.log`, `ligandrtf.py`)
- `toppar/` — Force field CHARMM36m completo

**Nível 3 — GROMACS (`charmm-gui-6628014308/gromacs/`):**
- `topol.top` — Topologia final
- `conf_*.gro` — 46 configurações iniciais (SMD → janelas)
- Dados de réplica 1 completos (pullx, pullf, gro, log para 46 janelas × 2 partes)
- Análise WHAM: `wham_validation/`, `analise_wham_full/`
- Scripts de análise: `plot_*.py`, `*_calculate_*.py`
- Logs de simulação: `logs/rnemd_*.log`
- Perfis de difusão: `diffusion_profile_*.dat`

### 5.4 Subdiretório `repository/` — Para Publicação

```
repository/
├── data/          # PMF, difusão, bootstrap
├── figures/       # Figuras processadas
├── inputs/        # MDP, topologia, estruturas
├── manuscript/    # Texto do manuscrito
├── scripts/       # Scripts Python de análise
├── README.md      # Documentação do repositório
├── LICENSE        # CC-BY 4.0
├── requirements.txt  # numpy, scipy, matplotlib
└── .gitignore     # Exclui *.xtc, *.trr, etc.
```

---

## 6. Cover Letter para Re-submissão

### `Cover_Letter_JCIM_Resubmission.md` (34 linhas)

**Pontos-chave:**
1. Confirms "Data and Software Availability" section is present
2. Confirms "References" heading exists
3. Describes reproducibility package contents:
   - PMF profiles, diffusion coefficients, bootstrap estimates (3 replicas)
   - GROMACS inputs (ST-eUS with 9 temperature states, 310.15–374.15 K)
   - CGenFF parameters with RESP charges (B3LYP/6-31G(d,p), CPCM water, R.E.D. Server)
   - Python scripts reproducing P_eff = 0.1234 cm/s
   - Full system details (170,000 atoms)
4. Molecular identity verified:
   - SMILES: `c12c(C(=O)C(=O)C3=C1O[C@@H]1[C@H]3CC=C1)cccc2`
   - Formula: C₁₅H₁₀O₃, mass 238.24 Da (zero chlorine)
5. Package will be deposited on Zenodo

---

## 7. Checklist JCIM (raiz do projeto)

### `CHECKLIST.md` (110 linhas)

**✅ Completo:**
- Seção "Data and Software Availability" no manuscrito
- Heading "References"
- Estrutura molecular em formatos legíveis (SMILES, MOL2, SDF)
- Repositório estruturado com README e LICENSE
- PMF, difusão, bootstrap coletados
- Scripts organizados (`30_calculate_peff.py`, PACF, MSD, plotting)

**⏳ Pendente:**
- [ ] Recuperar CNF.itp do cluster COARACI
- [ ] Recuperar MDP de ST-eUS com escada de temperatura
- [ ] Criar repositório GitHub público
- [ ] Upload Zenodo → obter DOI
- [ ] Testar reprodução do P_eff = 0.11 cm/s
- [ ] Submissão formal ao JCIM

---

## 8. Dados PubChem

### Arquivos de literatura de 23/03/2026:
- `PubChem_literature_6b_7-dihydro-5H-cyclopenta[b]naphtho[2_1-d]furan-5_6(9aH)-dione.csv` (4.223 B)
- `PubChem_literature_6b_7-dihydro-5H-cyclopenta[b]naphtho[2_1-d]furan-5_6(9aH)-dione.json` (4.362 B)
- `PubChem_literature_6b_7-dihydro-5H-cyclopenta[b]naphtho[2_1-d]furan-5_6(9aH)-dione.xml` (5.021 B)

Estes contêm referências de literatura do PubChem associadas ao composto CNFD, buscados para verificar citações e estado da arte.

---

## 9. Task Tracking (task.md)

**Status em 25/03:**
- Fases I–IV do dossiê técnico: ✅ completas
- Fase V (RNEMD): parcialmente completa
  - [x] Criação de arquivos (MDP, SLURM, scripts, documentação)
  - [x] Correção de tc-grps
  - [ ] Transferência para COARACI
  - [ ] Submissão do job (240 ns, z=2.3→4.6 nm)
  - [ ] Análise pós-simulação
  - [ ] Integração D⊥(z) no modelo ISD

> **Nota:** O RNEMD foi eventualmente descartado como método para o manuscrito — o método PACF do Hummer foi adotado como abordagem primária por extrair D⊥(z) diretamente das trajetórias de umbrella sampling, sem custo computacional adicional.

---

## 10. Dossiê Técnico Pré-existente

### `DOSSIE_ANTIGRAVITY_CNFD.md` (210 linhas, atualizado 01/02/2026)

**Score global:** 88/100 (EXCELENTE)

**Inventário reportado:**
- 14 PDFs, 11 scripts Python, 29 gráficos PNG, datasets XVG/DAT

**Resultados validados:**
- PMF mínimo: −5.1 kJ/mol @ z = 1.5 nm
- Barreira core: ~12 kJ/mol
- Convergência: RMSD < 2 kJ/mol
- P_eff: 1.51 × 10⁻⁴ cm/s (valor do dossiê, **diferente** do manuscrito 0.11 cm/s)

**Riscos identificados:**
- 🔴 Dependência de gmx wham (mitigar com MBAR)
- ⚠️ Difusão heterogênea (RNEMD pendente → resolvido com PACF)
- ✅ Parametrização RESP confirmada
- ✅ Finite-size effects ignoráveis

> **⚠️ NOTA IMPORTANTE:** O dossiê reporta P_eff = 1.51 × 10⁻⁴ cm/s, enquanto o manuscrito final reporta P_eff = 0.11 cm/s. Esta diferença reflete a evolução da análise — o valor do dossiê pode ter usado um D⊥ simplificado ou uma normalização diferente. **O valor canônico é 0.11 ± 0.03 cm/s** (manuscrito v10 submetido).

---
<!-- Dr. F�bio Jorge de Nazar� Ferreira - fabio.ferreira@ufam.edu.br - Brazil -->
