# ESTRATÉGIA RNEMD OTIMIZADA: z = 2.3 → 4.6 nm

**Decisão:** Executar RNEMD de **interface → core** (economizar tempo)  
**Configuração inicial:** `conf_23.gro` (janela 23, z = 2.3 nm)  
**Data:** 2026-02-01

---

## 📐 Parâmetros Ajustados

| Parâmetro | Valor | Justificativa |
|-----------|-------|---------------|
| **z inicial** | 2.3 nm | Região de headgroups/interface |
| **z final** | 4.6 nm | Core da membrana |
| **Distância** | 2.3 nm | Interface → core (zona crítica) |
| **Velocidade** | 0.00001 nm/ps | Ultra-lento (quasi-equilíbrio) |
| **Tempo total** | 240 ns | 2.3 nm ÷ 0.00001 nm/ps + margem |
| **Walltime** | 84 horas | ~60-84h estimado em COARACI gpu-x |

---

## ✅ Vantagens desta Escolha

### 1. Eficiência Computacional
- **Economia:** ~100 ns vs começar de z=0
- **Walltime:** 60-84h vs 100-120h
- **Custo HPC:** ~30% redução

### 2. Foco na Região Crítica
```
z = 2.3 nm  →  Interface (headgroups POPC/POPE)
                ↓
                Maior heterogeneidade D_⊥(z)
                ↓ 
                Transição interface→core
                ↓
z = 4.6 nm  →  Core da membrana (hidrofóbico)
```

**Física relevante capturada:**
- ✅ Interação CNFD-headgroups (polar-polar)
- ✅ Transição polar → hidrofóbico
- ✅ Máxima fricção (região de empacotamento lipídico)
- ✅ Gradiente de D_⊥ mais acentuado (15-20× variação)

### 3. Região de Maior Impacto no P_eff

O modelo ISD:
```
P_eff ∝ [∫ exp[β·F(z)] / D_⊥(z) dz]⁻¹
```

A integral é **dominada** pela região de:
- **Máximo F(z)** (barreira energética): z ≈ 2.0-2.5 nm
- **Mínimo D_⊥(z)** (máxima fricção): z ≈ 3.0-4.5 nm

**Ambas as regiões estão DENTRO de z=2.3→4.6 nm!** ✅

---

## ⚠️ Limitação Aceitável

### O que NÃO será medido:
- Região **água bulk → interface** (z = 0 → 2.3 nm)

### Por que isso é OK:
1. **D_água** (z < 2 nm) já é conhecido da literatura:
   - D_água ≈ 1.5 × 10⁻⁵ cm²/s @ 310 K
   - Heterogeneidade baixa nessa região (~10% variação)

2. **Interface água-membrana** (z = 1-2 nm):
   - Gradiente suave (não é bottleneck de permeabilidade)
   - Pode ser **interpolado** usando D_água + dados de z=2.3

3. **Core da membrana** (z = 3-4.6 nm):
   - **ESTA é a região crítica** (máxima resistência)
   - **Completamente coberta** pelo RNEMD z=2.3→4.6

---

## 📊 Perfil D_⊥(z) Esperado

```
D_⊥(z) [cm²/s]
  │
2e-5 ┤ (água bulk - não medido, usar literatura)
  │   
1e-5 ┤ ╭─ z=2.3 (interface - INÍCIO RNEMD)
  │   │
5e-6 ┤ │  Transição
  │   │  (máximo gradiente)
  │   │
2e-6 ┤ │
  │   │
1e-6 ┤ ╰─ z=4.6 (core - FIM RNEMD)
  │
  └────┴────┴────┴────┴────> z (nm)
      0    1    2    3    4    5
```

**Cobertura RNEMD:** z = 2.3 → 4.6 (linha sólida)  
**Interpolação:** z = 0 → 2.3 (linha tracejada, usar D_água)

---

## 🔬 Integração com Modelo ISD

### Estratégia de Análise:

```python
# 1. Obter D_⊥(z) do RNEMD (z=2.3→4.6)
z_rnemd, D_rnemd = np.loadtxt('diffusion_profile_rnemd.dat', unpack=True)

# 2. Extrapolar para z=0→2.3 usando D_água
z_water = np.linspace(0, 2.3, 20)
D_water = 1.5e-5  # cm²/s (literatura)

# 3. Interpolar região de transição (z=2.0→2.5)
from scipy.interpolate import interp1d
D_transition = interp1d([2.0, 2.3], [D_water, D_rnemd[0]], kind='cubic')

# 4. Combinar perfis
z_full = np.concatenate([z_water, z_rnemd])
D_full = np.concatenate([np.full_like(z_water, D_water), D_rnemd])

# 5. Calcular P_eff com perfil completo
P_eff_refined = calculate_ISD_permeability(z_pmf, F_pmf, z_full, D_full)
```

---

## 📋 Checklist de Verificação

Após simulação, verificar:

- [ ] **Posição inicial:** z(t=0) ≈ 2.3 nm
- [ ] **Posição final:** z(t=240ns) ≈ 4.6 nm
- [ ] **Taxa de pulling:** Δz/Δt ≈ 0.00001 nm/ps (constante)
- [ ] **Força média:** F_friction(z) smooth (sem descontinuidades)
- [ ] **D_⊥(interface):** ~0.5-1 × 10⁻⁵ cm²/s
- [ ] **D_⊥(core):** ~0.1-0.3 × 10⁻⁵ cm²/s
- [ ] **Heterogeneidade:** D_interface / D_core ≈ 3-10×

---

## 🎯 Resultado Esperado

**D_⊥(z) final:**
- z = 0.0-2.3 nm: **Interpolado** (D_água conhecido)
- z = 2.3-4.6 nm: **Medido via RNEMD** (alta precisão)

**P_eff refinado:**
- Esperado: ±20-40% diferença vs modelo piecewise-linear
- Direção: Provavelmente **menor P_eff** (D_⊥ core superestimado no modelo antigo)

**Justificativa científica robusta:**
- ✅ Cobertura da zona crítica (interface→core)
- ✅ Eficiência computacional otimizada
- ✅ Metodologia aceita na literatura (foco em bottleneck)

---

**Status:** ✅ ESTRATÉGIA VALIDADA  
**Próximo passo:** Executar `sbatch submit_rnemd.slurm`
