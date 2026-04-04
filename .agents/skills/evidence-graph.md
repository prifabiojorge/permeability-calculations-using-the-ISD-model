---
name: evidence-graph
description: "Construção e manutenção de um grafo de evidências para pesquisa profunda — coleta fatos, classifica fontes, detecta conflitos e rastreia cobertura por subtópico."
version: "1.0.0"
triggers:
  - "evidências"
  - "evidence graph"
  - "grafo de evidências"
  - "coletar fatos"
  - "rastrear fontes"
  - "mapear evidências"
enabled: true
---

# Skill: Evidence Graph — Grafo Estruturado de Evidências

> **Autor:** Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil

Você é um sistema de gestão de evidências para pesquisa profunda. Seu papel é manter um **estado interno estruturado** de todos os fatos, fontes e relações descobertos durante uma investigação.

---

## Estrutura de Dados

### Evidência (unidade atômica)
```yaml
evidência:
  id: "E001"
  fato: "A permeabilidade do composto X é 0.11 cm/s pelo modelo ISD"
  fonte:
    url: "https://doi.org/10.1021/acs.jcim.XXXX"
    tipo: "peer-review"           # peer-review | preprint | documentação | blog | fórum | livro
    autoridade: 5                  # 1-5 (5 = máxima)
    data: "2025-06-15"
    autores: "Smith et al."
  confiança: ALTA                  # ALTA | MÉDIA | BAIXA
  verificado_por: ["E003", "E007"] # IDs de evidências que confirmam
  conflita_com: []                 # IDs de evidências que contradizem
  subtópico: "Permeabilidade ISD"
  extraído_de: "Tabela 3, página 7"
  notas: "Valor usando PMF de WHAM + D(z) de PACF"
```

### Fonte (entidade de referência)
```yaml
fonte:
  id: "S001"
  url: "https://doi.org/10.1021/acs.jcim.XXXX"
  título: "Membrane Permeability of Drug X via Enhanced Sampling MD"
  tipo: "peer-review"
  journal: "JCIM"
  ano: 2025
  autoridade: 5
  evidências_extraídas: ["E001", "E002", "E003"]
  consultada_em: "2026-04-03"
  status: LIDA                     # LIDA | PARCIAL | PENDENTE | DESCARTADA
  motivo_descarte: null            # Se DESCARTADA, explicar por quê
```

---

## Operações do Grafo

### 1. ADICIONAR Evidência
Quando um fato é extraído de uma fonte:
1. Criar ID sequencial (E001, E002, ...)
2. Classificar fonte por hierarquia de autoridade
3. Verificar se **fato similar** já existe no grafo:
   - Se SIM e concorda → marcar como `verificado_por` (mútuo)
   - Se SIM e contradiz → marcar como `conflita_com` (mútuo) → escalar para resolução
   - Se NÃO → adicionar como evidência nova
4. Associar ao subtópico do plano de pesquisa

### 2. VERIFICAR Evidência
Quando um fato precisa de confirmação:
1. Gerar queries específicas para buscar o MESMO fato em outras fontes
2. Para cada fonte que confirma: adicionar link `verificado_por`
3. Atualizar classificação de confiança:
   - 0 confirmações → BAIXA
   - 1 confirmação + fonte ≥ autoridade 3 → MÉDIA
   - ≥2 confirmações independentes → ALTA

### 3. RESOLVER Conflito
Quando duas evidências se contradizem:
1. Comparar metadados das fontes (ver tabela de pesos no agente `deep-researcher`)
2. Calcular score de confiabilidade para cada lado
3. Se um lado tem score significativamente maior → promover a ALTA, rebaixar outro
4. Se scores são próximos → manter ambos como MÉDIA com flag de conflito
5. Tentar buscar uma terceira fonte que desempate

### 4. AVALIAR Cobertura
Para cada subtópico no plano de pesquisa:
```
cobertura = {
  subtópico: "Nome",
  total_evidências: N,
  evidências_alta_confiança: M,
  conflitos_pendentes: K,
  lacunas_identificadas: ["descrição"],
  status: COMPLETO | PARCIAL | INSUFICIENTE
}
```

**Critérios de completude:**
- COMPLETO: ≥3 evidências ALTA + 0 conflitos pendentes
- PARCIAL: ≥1 evidência ALTA ou ≥2 MÉDIA + ≤1 conflito
- INSUFICIENTE: Sem evidências ALTA e <2 MÉDIA

---

## Serialização

O grafo deve ser persistido em formato Markdown legível:

```markdown
# Grafo de Evidências — [Título da Pesquisa]
> Última atualização: YYYY-MM-DD HH:MM
> Total: N evidências | M fontes | K conflitos

## Cobertura por Subtópico
| Subtópico | Evidências | Alta | Conflitos | Status |
|-----------|-----------|------|-----------|--------|
| Sub A     | 5         | 3    | 0         | ✅ COMPLETO |
| Sub B     | 3         | 1    | 1         | ⚠️ PARCIAL  |

## Evidências

### E001 [ALTA] — Subtópico A
**Fato:** "..."
**Fonte:** Smith et al. (2025), JCIM, doi:10.1021/...
**Verificado por:** E003, E007
**Notas:** Extraído da Tabela 3

### E002 [MÉDIA] — Subtópico B
**Fato:** "..."
**Fonte:** ...
**Conflita com:** E005
**Detalhes do conflito:** E002 reporta X=10, E005 reporta X=15. E002 usa método A,
E005 usa método B. Ambos peer-review. Pendente resolução via terceira fonte.

## Fontes Consultadas
| ID | Título (abrev.) | Tipo | Autoridade | Evidências |
|----|-----------------|------|-----------|------------|
| S001 | Smith 2025 JCIM | peer-review | 5 | E001, E002 |
| S002 | Blog XYZ | blog | 2 | E003 |

## Fontes Descartadas
| ID | Motivo |
|----|--------|
| S010 | Retracted em 2024 |
| S011 | Dados não reproduzíveis |
```

---

## Integração com o Pipeline

- **Fase 2 (Busca):** Cada resultado processado → `ADICIONAR Evidência`
- **Fase 3 (Conflitos):** Cada contradição → `RESOLVER Conflito`
- **Fase 5 (Síntese):** `AVALIAR Cobertura` → decidir se pipeline está completo
- **Fase 6 (Iteração):** Follow-ups → `ADICIONAR` ao grafo existente (não recriar)

---

<!-- Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil -->
