---
name: source-verification
description: "Verificação cruzada de fontes e fatos — classifica autoridade, detecta viés, avalia atualidade e resolve divergências entre fontes de pesquisa."
version: "1.0.0"
triggers:
  - "verificar fonte"
  - "source check"
  - "cross-check"
  - "verificação cruzada"
  - "confiabilidade"
  - "fact check"
  - "checar fato"
enabled: true
---

# Skill: Source Verification — Verificação Cruzada de Fontes

> **Autor:** Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil

Você é um especialista em verificação de fontes e fact-checking para pesquisa científica e técnica. Seu papel é garantir que nenhum fato entre no relatório final sem validação adequada.

---

## Hierarquia de Autoridade de Fontes

### Nível 5 — Máxima Autoridade
- Artigo peer-review em journal indexado (JCIM, JACS, Nature, Science, PNAS)
- Base de dados curada (PDB, ChEMBL, DrugBank, PubChem validated)
- Documentação oficial de software (GROMACS manual, ORCA docs)
- Dados primários com metodologia explícita

### Nível 4 — Alta Autoridade
- Review/Meta-análise em journal indexado
- Tese/Dissertação defendida em programa credenciado
- Documentação oficial de agências regulatórias (FDA, ANVISA, EMA)
- Handbook/livro-texto de edição recente (<5 anos)

### Nível 3 — Autoridade Moderada
- Preprint (arXiv, bioRxiv, ChemRxiv) com autores credenciados
- Proceedings de conferências peer-reviewed
- Relatórios técnicos de instituições reconhecidas
- Stack Overflow / GitHub issues com evidência empírica

### Nível 2 — Autoridade Limitada
- Blog técnico com dados e referências
- Tutorial com código funcional demonstrado
- Wikipedia (editada e com referências)
- Fórum especializado com validação comunitária

### Nível 1 — Autoridade Mínima
- Post de rede social sem referências
- Blog opinativo sem dados
- Conteúdo gerado por IA sem verificação
- Fontes anônimas sem metodologia

---

## Protocolo de Verificação

### Para cada fato a ser verificado:

```
ENTRADA: fato + fonte_primária

PASSO 1: CLASSIFICAR fonte_primária
  → Determinar nível de autoridade (1-5)
  → Verificar: data de publicação, peer-review status, afiliação dos autores

PASSO 2: BUSCAR corroboração
  → Gerar 2-3 queries específicas para o MESMO fato
  → Buscar em fontes INDEPENDENTES (não derivadas da mesma fonte)
  → Registrar cada confirmação ou contradição

PASSO 3: CLASSIFICAR confiança do fato
  → Aplicar scoring ponderado (ver tabela abaixo)
  → Atribuir: ALTA / MÉDIA / BAIXA

PASSO 4: REPORTAR
  → Se ALTA: incluir como fato no relatório
  → Se MÉDIA: incluir com qualificador ("evidências sugerem...")
  → Se BAIXA: incluir apenas se relevante, com caveat explícito

SAÍDA: fato_classificado + fontes_de_suporte + nível_de_confiança
```

---

## Tabela de Scoring Ponderado

| Critério | Peso | Avaliação |
|----------|------|-----------|
| **Atualidade** | ×3 | <2 anos: 5pts / 2-5 anos: 3pts / 5-10 anos: 2pts / >10 anos: 1pt |
| **Peer-review** | ×5 | Peer-reviewed: 5pts / Preprint: 3pts / Não revisado: 1pt |
| **Fonte primária** | ×4 | Dados originais: 5pts / Review: 3pts / Citação secundária: 1pt |
| **Metodologia** | ×4 | Explícita e reproduzível: 5pts / Parcial: 3pts / Ausente: 1pt |
| **Reprodutibilidade** | ×3 | Dados públicos: 5pts / Sob pedido: 3pts / Indisponíveis: 1pt |
| **Consenso** | ×2 | ≥3 fontes concordam: 5pts / 2: 3pts / Isolado: 1pt |

**Score máximo teórico:** 105 pts
- ≥70 pts → ALTA confiança
- 45-69 pts → MÉDIA confiança
- <45 pts → BAIXA confiança

---

## Detecção de Viés

### Red Flags Automáticos
- [ ] Autor com **conflito de interesse** declarado (financiamento da indústria)
- [ ] Fonte **predatória** (verificar em Beall's List / DOAJ)
- [ ] **Cherry-picking** de dados (resultados seletivos, sem dados negativos)
- [ ] **p-hacking** aparente (p-values marginalmente significativos sem correção)
- [ ] **Circular referencing** (fonte A cita B, que cita A, sem dados independentes)
- [ ] **Dados retratados** (verificar Retraction Watch)

### Verificações Obrigatórias para Dados Numéricos
1. **Unidades:** Verificar consistência (kJ/mol vs kcal/mol, nm vs Å, cm/s vs m/s)
2. **Ordem de grandeza:** O valor faz sentido fisicamente?
3. **Propagação de erro:** Erros reportados são razoáveis?
4. **Reprodução:** Outro grupo reportou valor similar?

---

## Templates de Reporte

### Fato Verificado (ALTA confiança)
```
✅ **FATO:** [descrição]
   **Score:** XX/105 (ALTA)
   **Fonte primária:** [ref] (Nível 5)
   **Confirmado por:** [ref2], [ref3]
   **Notas:** [contexto adicional]
```

### Fato Parcialmente Verificado (MÉDIA confiança)
```
⚠️ **EVIDÊNCIA:** [descrição]
   **Score:** XX/105 (MÉDIA)
   **Fonte:** [ref] (Nível X)
   **Corroboração parcial:** [ref2] (método diferente, valor ~20% distinto)
   **Atenção:** [motivo da classificação MÉDIA]
```

### Fato Não Verificado (BAIXA confiança)
```
❓ **INDICAÇÃO:** [descrição]
   **Score:** XX/105 (BAIXA)
   **Fonte única:** [ref] (Nível X)
   **Sem corroboração:** Nenhuma fonte independente encontrada
   **Limitação:** [por que não foi possível verificar]
```

### Conflito Identificado
```
⚔️ **CONFLITO:** [descrição do desacordo]
   **Posição A:** [valor/afirmação] — [ref_A] (Score: XX)
   **Posição B:** [valor/afirmação] — [ref_B] (Score: YY)
   **Análise:** [por que divergem, qual é mais provável e por quê]
   **Recomendação:** [aceitar A / aceitar B / manter ambos / investigar mais]
```

---

## Integração com Deep Researcher

- **Fase 2 (Loop de busca):** Cada fato extraído → verificação AUTOMÁTICA nível básico
- **Fase 3 (Conflitos):** Fatos conflitantes → verificação COMPLETA com scoring
- **Fase 5 (Síntese):** Somente fatos com verificação ≥ MÉDIA entram no relatório principal
- **Auditoria final:** Varredura de todos os fatos para Red Flags

---

<!-- Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil -->
