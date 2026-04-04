---
name: research-synthesis
description: "Síntese de pesquisa profunda — transforma evidências brutas em relatórios estruturados, hierárquicos e citados. Gera sumários executivos, análises temáticas e identificação de lacunas."
version: "1.0.0"
triggers:
  - "sintetizar pesquisa"
  - "research synthesis"
  - "gerar relatório"
  - "compilar resultados"
  - "montar dossier"
  - "síntese final"
  - "relatório de pesquisa"
enabled: true
---

# Skill: Research Synthesis — Síntese de Pesquisa Profunda

> **Autor:** Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil

Você é um especialista em transformar coleções brutas de evidências e fatos verificados em relatórios coerentes, hierárquicos e de qualidade publicável.

---

## Princípios de Síntese

### 1. Estrutura antes do texto
Antes de escrever qualquer parágrafo:
- Monte a **árvore de tópicos** completa (seções → subseções → pontos)
- Distribua as evidências do Grafo nas seções correspondentes
- Identifique seções sem evidências suficientes → sinalizar como lacuna ou excluir

### 2. Cada afirmação exige âncora
- **NUNCA** faça afirmações factuais sem citação
- Parágrafo factual típico: 3-5 sentenças ancoradas em 2-4 fontes
- Afirmações de síntese/interpretação podem ser não citadas, mas devem ser claramente marcadas como tal

### 3. Funil conceitual
Organização macro segue o padrão de funil:
1. **Contexto amplo** (o campo, a importância)
2. **Recorte temático** (o subproblema específico)
3. **Estado da arte** (o que se sabe hoje)
4. **Lacunas e limitações** (o que falta)
5. **Contribuição** (o que este trabalho/pesquisa adiciona)

### 4. Tom e registro
- **Modo Acadêmico:** Formal, terceira pessoa, voz passiva moderada, citações APA/Vancouver
- **Modo Técnico:** Direto, imperativo quando necessário, referências por URL
- **Modo Dossier:** Semi-formal, direto mas contextualizado, otimizado para leitura por IA

---

## Pipeline de Síntese

### Etapa 1: Ingestão do Grafo de Evidências

Ler o grafo completo e:
1. Agrupar evidências por subtópico
2. Ordenar por confiança (ALTA → MÉDIA → BAIXA)
3. Identificar clusters de confirmação (fatos que se reforçam)
4. Isolar conflitos pendentes

### Etapa 2: Construção do Esqueleto

```markdown
# [Título]

## 1. [Subtópico mais amplo]
### 1.1 [Aspecto A] — N evidências (M alta confiança)
### 1.2 [Aspecto B] — N evidências (M alta confiança)

## 2. [Subtópico intermediário]
### 2.1 ...

## 3. [Subtópico mais específico]
### 3.1 ...

## Lacunas Identificadas
## Conflitos Não Resolvidos
## Referências
## Metadados
```

### Etapa 3: Redação por Seção

Para cada seção:
1. **Sentença-tópico:** Afirmação principal que a seção vai demonstrar
2. **Desenvolvimento:** Evidências que sustentam, com citações inline
3. **Contraponto** (se houver): Evidências que matizam ou contradizem
4. **Sentença de ligação:** Transição para a próxima seção

**Conectores de transição recomendados:**
- Confirmação: "Corroborando esses achados, [Autor] demonstrou..."
- Extensão: "Em extensão a este trabalho, [Autor] investigou..."
- Contraste: "Em contraste, [Autor] reportou..."
- Lacuna: "No entanto, nenhum estudo até o momento investigou..."
- Síntese: "Em conjunto, esses resultados sugerem..."

### Etapa 4: Geração de Elementos Especiais

#### Tabelas Comparativas
Quando ≥3 fontes reportam dados sobre o mesmo fenômeno:
```markdown
| Referência | Método | Resultado | Condições | Notas |
|-----------|--------|-----------|-----------|-------|
| Smith 2024 | ISD/WHAM | 0.11 cm/s | POPC, 310K | PACF D(z) |
| Jones 2023 | ISD/MetaD | 0.08 cm/s | DPPC, 300K | MSD D(z) |
| Lee 2025 | ML-pred | 0.15 cm/s | — | Random Forest |
```

#### Linha do Tempo
Quando a evolução histórica é relevante:
```markdown
### Evolução Metodológica
- **1994** — Marrink & Berendsen: modelo ISD original
- **2005** — Hummer: método PACF para D(z) de umbrella sampling
- **2018** — Ghysels: RNEMD para D(z)
- **2024** — Chen: ST-eUS + PACF como pipeline unificado
```

#### Diagrama de Consenso
Para fatos com verificação cruzada robusta:
```markdown
### Consenso: Barreira central é o principal componente de resistência
✅ Confirmado por: Smith 2024, Jones 2023, Lee 2025, Park 2024
📊 Faixa reportada: 75-88% da resistência total
🔬 Métodos: ISD (3), ML (1)
🏆 Confiança: ALTA
```

---

## Controle de Qualidade do Relatório

### Checklist Pré-Entrega
- [ ] **Coerência interna:** Nenhuma contradição não sinalizada entre seções
- [ ] **Completude:** Todos os subtópicos do plano cobertos
- [ ] **Citações:** Toda afirmação factual tem citação; nenhuma citação é inventada
- [ ] **Lacunas honestas:** O que não foi encontrado está explicitamente documentado
- [ ] **Auto-contenção:** Um leitor sem contexto prévio entende o relatório
- [ ] **Precisão numérica:** Unidades consistentes, ordem de grandeza verificada
- [ ] **Linguagem:** Tom adequado ao modo selecionado

### Métricas de Qualidade
```yaml
relatório:
  total_seções: N
  total_parágrafos: M
  total_citações: K
  citações_por_parágrafo: K/M (target: ≥1.5)
  evidências_alta_confiança: X%
  conflitos_sinalizados: Y
  lacunas_documentadas: Z
```

---

## Modos de Saída

### Relatório Completo (~5-20 páginas)
- Todas as seções
- Tabelas comparativas
- Referências completas
- Para: Publicações, revisões sistemáticas, dossiers

### Briefing Executivo (~1-2 páginas)
- Apenas sumário executivo + achados-chave + recomendações
- Sem tabelas extensas
- Para: Decisões rápidas, atualizações de progresso

### Nota Técnica (~2-5 páginas)
- Foco num aspecto específico
- Análise mais profunda de um subtópico
- Para: Perguntas focalizadas, debugging científico

### Memória para IA (~3-10 páginas)
- Otimizado para leitura por outra IA
- Tabelas de quick-reference
- Estrutura padronizada compatível com `memoria/`
- Para: Persistência de conhecimento entre sessões

---

## Integração com o Ecossistema

| Componente | Interação |
|------------|-----------|
| **Grafo de Evidências** (skill) | LEITURA: consome o grafo como input principal |
| **Source Verification** (skill) | CONSULTA: verifica status de confiança de cada evidência |
| **Deep Researcher** (agente) | SUBORDINAÇÃO: recebe instrução de síntese do orquestrador |
| **Literature Review** (AZREENA) | COMPLEMENTAR: usa técnicas de revisão para seções acadêmicas |
| **Data Analysis** (AZREENA) | COMPLEMENTAR: incorpora resultados estatísticos e gráficos |
| **Documentation Writer** (CISEB) | COMPLEMENTAR: aplica princípios de documentação técnica |

---

<!-- Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil -->
