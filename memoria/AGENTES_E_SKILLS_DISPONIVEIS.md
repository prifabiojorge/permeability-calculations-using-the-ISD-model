# 🤖 AGENTES E SKILLS DISPONÍVEIS
## Extensões de Autonomia e Conhecimento Científico

**Gerado em:** 2026-04-03  
**Propósito:** Documentar os recursos externos vinculados a este projeto que potencializam a execução de tarefas complexas e autonômas.

---

## 1. Atribuições de Agentes (CISEB 2026)
**Localização:** `E:\Documents\DEGOO\CISEB2026\cabo-de-guerra\.agent`

Estes agentes devem ser invocados para suporte em engenharia, arquitetura e automação:

- **Back-end Specialist:** Otimização de scripts de análise pesada e integração de dados.
- **Documentation Writer:** Manutenção e expansão desta base de memória.
- **Performance Optimizer:** Refinamento de loops de processamento XVG/DAT para maior velocidade.
- **Debugger:** Resolução de inconsistências em trajetórias ou kernels de análise.
- **Orchestrator:** Gestão de fluxos complexos (Ex: Pipeline completo da MD à Permeabilidade).

---

## 2. Skills Científicas e Operacionais (AZREENA)
**Localização:** `E:\Documents\DEGOO\AZREENA\project3\.opencode\skills`

Skills especializadas que devem ser usadas conforme o julgamento do agente no contexto científico:

- `computational-chemistry.md`: Protocolos de validação de force fields e análise de MD.
- `molecular-analysis.md`: Scripts e lógica para caracterização estrutural.
- `manuscript-reviewer.md`: Verificação de conformidade com normas da ACS/JCIM.
- `data-analysis.md`: Tratamento estatístico, erro de bootstrap e convergência.
- `cluster-operator.md`: Automação de submissão e monitoramento no cluster COARACI (Slurm).
- `scientific-writing.md`: Refinamento de tom acadêmico e clareza técnica.

---

## 3. Deep Researcher — Agente de Pesquisa Profunda (LOCAL)
**Localização:** `E:\Documents\DEGOO\CNFD\.agents`

Agente e skills criados localmente inspirados na arquitetura multi-agente do **Perplexity Deep Research**, adaptados ao contexto científico do projeto CNFD.

### Agente Principal
- **`deep-researcher`** (`.agents/agents/deep-researcher.md`): Orquestrador de pesquisa profunda multi-ciclo. Opera em 6 fases (Decomposição → Loop de Busca → Resolução de Conflitos → Código → Síntese → Iteração). Gerencia Grafo de Evidências e invoca sub-agentes CISEB e skills AZREENA conforme o contexto.

### Skills Dedicadas
| Skill | Arquivo | Função |
|-------|---------|--------|
| **Evidence Graph** | `.agents/skills/evidence-graph.md` | Coleta, classifica e rastreia fatos/fontes. Detecta conflitos e avalia cobertura por subtópico. |
| **Source Verification** | `.agents/skills/source-verification.md` | Hierarquia de autoridade (5 níveis), scoring ponderado de confiabilidade (105 pts), detecção de viés e red flags. |
| **Research Synthesis** | `.agents/skills/research-synthesis.md` | Transforma evidências brutas em relatórios hierárquicos, citados, no tom adequado (Acadêmico, Técnico, Dossier, Memória). |

### Modos de Operação
- **📚 Acadêmico:** Revisão de literatura peer-review → invoca `literature-review` + `manuscript-reviewer`
- **🔬 Científico-Computacional:** Validação de dados MD → invoca `computational-chemistry` + `data-analysis`
- **🏗️ Técnico:** Documentação e APIs → invoca `explorer-agent` + `architecture`
- **📋 Dossier:** Memória estruturada para IA → invoca `documentation-writer`

### Protocolo Anti-Alucinação
- NUNCA inventar citações ou URLs
- Fatos de ALTA confiança: ≥2 fontes independentes concordantes
- Distinguir: FATO (verificado) vs. INFERÊNCIA (lógica) vs. HIPÓTESE (especulação informada)
- Lacunas documentadas honestamente

---

## 4. Diretrizes de Uso
- **Invocação:** Sempre priorize o uso destas skills ao lidar com tarefas que exijam rigor acadêmico ou infraestrutura complexa.
- **Padrão de Autonomia:** Seguir a **Regra de Autonomia Global** (`SafeToAutoRun: true`) ao utilizar comandos derivados destas skills.
- **Sinergia:** O conhecimento destas extensões deve ser cruzado com a memória local (`E:\Documents\DEGOO\CNFD\memoria`) para garantir continuidade histórica.
- **Deep Research:** Para investigações que exijam ≥5 fontes ou cross-checking, invocar obrigatoriamente o `deep-researcher` com o modo de operação apropriado.

---

**Dr. Fábio Jorge de Nazaré Ferreira - fabio.ferreira@ufam.edu.br - Brazil**
