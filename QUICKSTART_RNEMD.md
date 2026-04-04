# INSTRUÇÕES RÁPIDAS - EXECUTAR RNEMD NO COARACI

## 🚀 PASSOS OBRIGATÓRIOS

### 1. Transferir arquivos para COARACI
```bash
scp rnemd_pull.mdp submit_rnemd.slurm analyze_rnemd.py prepare_rnemd.sh README_RNEMD.md \
    [USER]@[HOST]:~/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs/
```

### 2. Conectar ao COARACI e preparar
```bash
ssh [USER]@[HOST]
cd ~/projetos/cnfd_duplicata/02_system_prep/charmm-gui-6628014308/gromacs

# Executar script de preparação
chmod +x prepare_rnemd.sh
./prepare_rnemd.sh
```

**O script prepare_rnemd.sh fará:**
- ✓ Verificar arquivos necessários
- ✓ Criar grupos CNFD e Membrane_COM no index.ndx
- ✓ Atualizar submit_rnemd.slurm com configuração inicial
- ✓ Criar diretório logs/

### 3. Submeter job
```bash
sbatch submit_rnemd.slurm
```

### 4. Monitorar
```bash
# Ver status
squeue -u jferreir

# Acompanhar log
tail -f logs/rnemd_*.log
```

---

## ⏱️ EXPECTATIVAS

- **Configuração:** conf_23.gro (z=2.3 nm, interface/headgroups)
- **Cobertura:** z = 2.3 → 4.6 nm (interface → membrane core)
- **Tempo:** 60-84 horas (240 ns @ gpu-x)
- **Storage:** ~60-80 GB (trajetória + outputs)
- **Output crítico:** `rnemd_pull_pullf.xvg` e `rnemd_pull_pullx.xvg`
- **Região analisada:** Interface + core (zona de máxima heterogeneidade D_⊥)

---

## 📊 ANÁLISE (após conclusão)

```bash
# Executar análise Python
python analyze_rnemd.py rnemd_pull_pullf.xvg rnemd_pull_pullx.xvg

# Verificar outputs
ls -lh diffusion_profile_rnemd.dat rnemd_analysis.png

# Transferir resultados localmente
scp [USER]@[HOST]:~/projetos/cnfd_duplicata/.../gromacs/diffusion_profile_rnemd.dat .
scp [USER]@[HOST]:~/projetos/cnfd_duplicata/.../gromacs/rnemd_analysis.png .
```

---

## 🔧 TROUBLESHOOTING RÁPIDO

| Problema | Solução |
|----------|---------|
| Job não inicia | `sinfo` → verificar fila gpu-x |
| grompp falha | Verificar grupos em index.ndx |
| mdrun aborta | Verificar logs/rnemd_*.err |
| Análise falha | `pip install --user numpy matplotlib scipy` |

**Documentação completa:** Ver `README_RNEMD.md`

---

✅ **Setup pronto para execução no COARACI!**
