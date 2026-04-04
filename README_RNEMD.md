# RNEMD SETUP COMPLETO - CNFD MEMBRANE PERMEABILITY
## Reverse Non-Equilibrium Molecular Dynamics para Caracterização de D_⊥(z)

**Autor:** [USER] / Antigravity OS  
**Data:** 2026-02-01  
**Diretório:** `/home/users/[USER]/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs`

---

## 📋 SUMÁRIO EXECUTIVO

Este setup permite executar **RNEMD (Reverse Non-Equilibrium Molecular Dynamics)** para caracterizar o perfil de difusão posicional **D_⊥(z)** do CNFD através da membrana lipídica. Os dados resultantes serão integrados no modelo **ISD (Inhomogeneous Solubility-Diffusion)** para refinar o cálculo de permeabilidade.

### Arquivos Fornecidos:
- ✅ `rnemd_pull.mdp` - Parâmetros GROMACS para pulling ultra-lento
- ✅ `submit_rnemd.slurm` - Script SLURM para COARACI (gpu-x, 72h)
- ✅ `analyze_rnemd.py` - Script Python para análise de D_⊥(z)
- ✅ `README_RNEMD.md` - Este documento (instruções completas)
- ✅ `prepare_rnemd.sh` - Script auxiliar de preparação

---

## 🚀 QUICK START

### 1. Preparação Inicial

```bash
# Navegue até o diretório de trabalho
cd /home/users/[USER]/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs

# Copie arquivos fornecidos para este diretório
# (assumindo que você os baixou localmente)
scp rnemd_pull.mdp submit_rnemd.slurm analyze_rnemd.py prepare_rnemd.sh [USER]@[HOST]

# Tornar scripts executáveis
chmod +x submit_rnemd.slurm prepare_rnemd.sh
```

### 2. Configurar Grupo de PULLING

Você precisa definir dois grupos no `index.ndx`:
- **CNFD** (molécula a ser puxada)
- **Membrane_COM** (centro de massa da membrana como referência)

```bash
# Criar/editar index.ndx
gmx make_ndx -f conf_23.gro -o index.ndx

# Comandos interativos:
> a CNFD           # Selecionar átomos do CNFD (ajuste conforme atomtype)
> name 20 CNFD     # Nomear grupo (número pode variar)

> a POPC | a POPE | a CHOL | a PSM
> name 21 Membrane_COM

> q                # Sair e salvar
```

**IMPORTANTE:** Verifique os nomes dos grupos criados e ajuste `rnemd_pull.mdp` se necessário (linhas `pull-group1-name` e `pull-group2-name`).

### 3. Escolher Configuração Inicial

Recomenda-se usar uma **configuração equilibrada** de umbrella sampling, preferencialmente do centro da membrana (z ≈ 2.3 nm):

```bash
# Opção 1: Usar configuração existente
# Se você já tem conf_23.gro (janela 23 do umbrella)
ls -lh conf_23.gro

# Opção 2: Extrair de trajetória umbrella
gmx trjconv -f umbrella_prod_23.xtc -s umbrella_prod_23.tpr \
    -o start_rnemd.gro -dump 20000  # último frame de 20 ns

# Edite submit_rnemd.slurm para apontar para o GRO correto
nano submit_rnemd.slurm
# Altere linha: readonly START_GRO="conf_23.gro"  # ou start_rnemd.gro
```

### 4. Criar Diretório de Logs

```bash
mkdir -p logs
```

### 5. Submeter Job

```bash
sbatch submit_rnemd.slurm
```

### 6. Monitorar Execução

```bash
# Verificar status do job
squeue -u [USER]

# Monitorar log em tempo real
tail -f logs/rnemd_*.log

# Verificar progresso (% completo)
grep "step" logs/rnemd_*.log | tail -n 5
```

**Tempo estimado:** 48-72 horas (200 ns @ gpu-x)

### 7. Análise Pós-Simulação

```bash
# Após conclusão, executar análise Python
python analyze_rnemd.py rnemd_pull_pullf.xvg rnemd_pull_pullx.xvg

# Verificar outputs
ls -lh diffusion_profile_rnemd.dat rnemd_analysis.png

# Visualizar perfil de difusão
xdg-open rnemd_analysis.png  # ou transferir localmente para visualização
```

---

## 📖 FUNDAMENTOS TEÓRICOS

### Por que RNEMD?

O modelo ISD requer o perfil de difusão **D_⊥(z)** para calcular permeabilidade:

```
P_eff = (D_w × K_w / h) × [∫₀ʰ exp[β·F(z)] / D_⊥(z) dz]⁻¹
```

- **Problema atual:** D_⊥(z) é assumido como piecewise-linear (D_água, D_membrana = D_água/5)
- **Solução RNEMD:** Medir D_⊥(z) empiricamente via relação força-fricção

### Princípio RNEMD:

**Relação de Stokes-Einstein:**
```
D_⊥(z) = k_B T / ζ(z)
```

Durante pulling ultra-lento (v → 0):
```
F_friction(z) = ζ(z) × v
```

Portanto:
```
D_⊥(z) = k_B T × v / F_friction(z)
```

### Parâmetros Críticos:

| Parâmetro | Valor | Justificativa |
|-----------|-------|---------------|
| **Velocidade (v)** | 0.00001 nm/ps | Ultra-lento → quasi-equilíbrio |
| **Constante de força (k)** | 500 kJ/(mol·nm²) | 2× mais suave que umbrella (k=1000) |
| **Tempo total** | 200 ns | Percorre ~2 nm com estatística adequada |
| **Temperatura** | 310 K | Consistente com umbrella sampling |

---

## 🔧 DETALHES TÉCNICOS

### Workflow Completo:

```
1. Equilibração NPT (já feito)
    ↓
2. Configuração inicial (janela umbrella central)
    ↓
3. RNEMD pulling (200 ns, v = 0.00001 nm/ps)
    ↓
4. Coletar pullf.xvg e pullx.xvg
    ↓
5. Análise Python → D_⊥(z)
    ↓
6. Integrar no modelo ISD → P_eff refinado
```

### Outputs Esperados:

#### Durante Simulação:
- `rnemd_pull.log` → Progresso e diagnósticos
- `rnemd_pull.edr` → Energias (verificar conservação)
- `rnemd_pull.xtc` → Trajetória comprimida (~50 GB)

#### Arquivos Críticos para Análise:
- `rnemd_pull_pullf.xvg` → Forças de fricção vs tempo
- `rnemd_pull_pullx.xvg` → Posição z vs tempo

#### Pós-Análise:
- `diffusion_profile_rnemd.dat` → D_⊥(z) tabulado
- `rnemd_analysis.png` → Gráfico publication-ready (2 painéis)

---

## 📊 ANÁLISE DE RESULTADOS

### Script Python: `analyze_rnemd.py`

**Uso básico:**
```bash
python analyze_rnemd.py rnemd_pull_pullf.xvg rnemd_pull_pullx.xvg
```

**Opções avançadas:**
```bash
python analyze_rnemd.py pullf.xvg pullx.xvg \
    --velocity 0.00001 \
    --temperature 310.15 \
    --bin-width 0.05 \
    --output-dat custom_profile.dat \
    --output-png custom_figure.png
```

### Interpretação dos Resultados:

#### 1. Perfil de Força de Fricção (Subplot 1):
- **Água bulk (z > 3.5 nm):** Força baixa (~50-100 kJ/(mol·nm))
- **Interface (z = 1.5-3.5 nm):** Força aumenta (fricção com headgroups)
- **Membrana core (z < 1.5 nm):** Força máxima (~200-500 kJ/(mol·nm))

#### 2. Perfil de Difusão D_⊥(z) (Subplot 2):
- **D_água:** ~1-2 × 10⁻⁵ cm²/s (próximo de bulk water)
- **D_interface:** ~0.5 × 10⁻⁵ cm²/s (fricção intermediária)
- **D_core:** ~0.1 × 10⁻⁵ cm²/s (máxima fricção)

**Heterogeneidade esperada:** D_água / D_core ~ 10-20×

### Validação de Qualidade:

✅ **BONS SINAIS:**
- Perfil de força é smooth (sem descontinuidades)
- D_⊥(água) ≈ 1.5 × 10⁻⁵ cm²/s (literatura)
- Erro relativo < 20% em cada bin
- Hetrogeneidade física (água > interface > core)

⚠️ **RED FLAGS:**
- D_⊥ negativo ou infinito → força muito ruidosa
- D_⊥ constante ao longo de z → heterogeneidade não capturada
- Erro > 50% → estatística insuficiente (aumentar tempo)

---

## 🔗 INTEGRAÇÃO COM MODELO ISD

### Passo 1: Interpolar D_⊥(z)

```python
import numpy as np
from scipy.interpolate import interp1d

# Ler dados RNEMD
z_rnemd, D_rnemd, D_err = np.loadtxt('diffusion_profile_rnemd.dat', unpack=True)

# Interpolar para mesh do PMF
D_interp = interp1d(z_rnemd, D_rnemd, kind='cubic', 
                     bounds_error=False, 
                     fill_value=(D_rnemd[0], D_rnemd[-1]))
```

### Passo 2: Recalcular P_eff

```python
# Parâmetros
k_B = 0.008314  # kJ/(mol·K)
T = 310.15      # K
beta = 1 / (k_B * T)

# Ler PMF (já calculado via WHAM)
z_pmf, F_pmf = np.loadtxt('pmf_bulk_corrected.xvg', unpack=True)

# Calcular integral de resistência
resistance_integral = np.trapz(
    np.exp(beta * F_pmf) / D_interp(z_pmf), 
    z_pmf
)

# P_eff atualizado
h = z_pmf[-1] - z_pmf[0]  # espessura da membrana
D_water = 1.5e-5  # cm²/s
K_w = np.exp(-beta * F_pmf[0])  # partition coefficient

P_eff_new = (D_water * K_w) / (h * 1e-7 * resistance_integral)  # cm/s

print(f"P_eff (modelo piecewise-linear): 1.51e-4 cm/s")
print(f"P_eff (RNEMD D_⊥(z) real):       {P_eff_new:.2e} cm/s")
print(f"Diferença relativa: {100*(P_eff_new - 1.51e-4)/1.51e-4:.1f}%")
```

**Resultado esperado:** ±20-50% de diferença (RNEMD é mais preciso)

---

## ⚠️ TROUBLESHOOTING

### Problema 1: Job não inicia

**Sintoma:** `squeue` mostra "PD" (pending)

**Soluções:**
```bash
# Verificar fila
sinfo

# Se gpu-x está cheia, tentar cpu partition (mais lento)
# Editar submit_rnemd.slurm:
# #SBATCH --partition=cpu
# Remover linhas de GPU
```

### Problema 2: gmx grompp falha

**Sintoma:** Erro ao criar TPR

**Soluções:**
```bash
# Verificar grupos de índice
gmx make_ndx -f conf_23.gro -n index.ndx

# Verificar topologia
head -n 50 topol.top

# Verificar MDP inconsistências
gmx check -f rnemd_pull.mdp 2>&1 | grep -i error
```

### Problema 3: gmx mdrun abor​ta

**Sintoma:** Simulação para no meio

**Soluções comuns:**
1. **LINCS warning:** Reduzir timestep de 2 → 1 fs
2. **Temperatura explode:** Verificar se pulling não é muito rápido
3. **GPU error:** Tentar sem GPU (remover flags `-nb gpu`)

```bash
# Reiniciar de checkpoint
gmx_mpi mdrun -s rnemd_pull.tpr -cpi rnemd_pull.cpt -deffnm rnemd_pull -append
```

### Problema 4: Análise Python falha

**Sintoma:** `analyze_rnemd.py` dá erro

**Soluções:**
```bash
# Instalar dependências
pip install --user numpy matplotlib scipy

# Se pullf.xvg está vazio ou corrompido
wc -l rnemd_pull_pullf.xvg
head rnemd_pull_pullf.xvg

# Verificar formato XVG
grep -v "^[@#]" rnemd_pull_pullf.xvg | head -n 5
```

### Problema 5: D_⊥(z) muito ruidoso

**Sintoma:** Erro > 50% em muitos bins

**Soluções:**
1. **Aumentar bin_width:** `--bin-width 0.1` (padrão: 0.05)
2. **Estender simulação:** 200 → 400 ns
3. **Reduzir velocidade:** v = 0.000005 nm/ps (2× mais lento)

---

## 📚 REFERÊNCIAS

### Metodologia RNEMD:
1. **Müller-Plathe (1997)** - J. Chem. Phys. 106, 6082 (Thermal conductivity)
2. **Kuang & Gezelter (2010)** - J. Chem. Phys. 133, 164101 (NIVS-RNEMD)
3. **Drisko & Gezelter (2024)** - arXiv:2408.02621 (SPF-RNEMD para difusão)

### Aplicação em Membranas:
4. **Vögele et al. (2018)** - PRL 120, 268104 (Hydrodynamics at interfaces)
5. **Venable et al. (2017)** - Chem. Rev. 117, 7641 (Lipid bilayer simulations)

### Modelo ISD:
6. **Marrink & Berendsen (1994)** - J. Phys. Chem. 98, 4155 (Original ISD)
7. **Bemporad et al. (2004)** - Biophy. J. 87, 1 (Permeability calculation)

---

## 📝 CHECKLIST FINAL

- [ ] Arquivos copiados para COARACI
- [ ] `index.ndx` criado com grupos CNFD e Membrane_COM
- [ ] `submit_rnemd.slurm` editado com configuração inicial correta
- [ ] Diretório `logs/` criado
- [ ] Job submetido: `sbatch submit_rnemd.slurm`
- [ ] Monitoramento iniciado: `tail -f logs/rnemd_*.log`
- [ ] Após conclusão: `python analyze_rnemd.py` executado
- [ ] D_⊥(z) integrado no modelo ISD
- [ ] P_eff recalculado e comparado com versão anterior

---

## 📞 CONTATO E SUPORTE

**Usuário:** [USER]  
**Cluster:** COARACI (NCC/UNESP)  
**Diretório:** `/home/users/[USER]/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs`

**Para questões técnicas:**
- Antigravity OS (sistema de análise IA)
- Dossiê técnico completo: `DOSSIE_ANTIGRAVITY_CNFD.md`

---

**Última atualização:** 2026-02-01  
**Status:** ✅ PRONTO PARA EXECUÇÃO
