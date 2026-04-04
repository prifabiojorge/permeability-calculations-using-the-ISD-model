# PROMPT PARA BUSCA DE REFERÊNCIAS CIENTÍFICAS (VERSÃO AUTOMATIZADA)
## Template Inteligente com Auto-Seleção de Estratégia

---

## 🎯 PROMPT UNIFICADO (Copiar e colar na sua IA local)

```
**TAREFA: VALIDAÇÃO CIENTÍFICA COM AUTO-SELEÇÃO DE ESTRATÉGIA**

Você é um assistente especializado em busca de literatura científica. Sua missão é encontrar referências peer-reviewed de alta qualidade para validar a afirmação fornecida abaixo.

---

**AFIRMAÇÃO A SER VALIDADA:**

[INSERIR AFIRMAÇÃO AQUI]

---

**ETAPA 1: ANÁLISE E CLASSIFICAÇÃO AUTOMÁTICA**

Antes de buscar referências, classifique a afirmação em UMA das seguintes categorias:

**[A] MÉTODO COMPUTACIONAL/EXPERIMENTAL**
- Indicadores: menção a "MD", "force field", "umbrella sampling", "DFT", "Caco-2", "PAMPA", técnicas/protocolos específicos
- Exemplos: "ST-eUS enables efficient barrier crossing", "CHARMM36m force field was used"

**[B] DADO QUANTITATIVO ESPECÍFICO**
- Indicadores: valores numéricos específicos, unidades de medida, "P_eff = X", "logP = Y", "barrier of Z kJ/mol"
- Exemplos: "CNFD exhibits P_eff = 1.51 × 10⁻⁴ cm/s", "Barrier is +12 kJ/mol"

**[C] CLAIM MECANÍSTICO/INTERPRETATIVO**
- Indicadores: explicações de "por que" ou "como", mecanismos moleculares, interpretações físico-químicas
- Exemplos: "Lipid hysteresis facilitates exit", "Low friction zone enhances permeation"

**[D] CONTEXTO GERAL/BACKGROUND**
- Indicadores: statements amplos sobre importância, aplicações, prevalência, "bem estabelecido na literatura"
- Exemplos: "Quinones are ubiquitous in medicinal chemistry", "Membrane permeability governs bioavailability"

**[E] CLAIM CONTROVERSO/NOVO**
- Indicadores: "first report", "novel finding", "challenges previous understanding", contradiz dogma
- Exemplos: "5-fold heterogeneity in D_⊥", "Ultra-permeability despite moderate lipophilicity"

**DECLARE SUA CLASSIFICAÇÃO:** "Esta afirmação é do tipo [X] porque [breve justificativa de 1 linha]."

---

**ETAPA 2: ESTRATÉGIA DE BUSCA ADAPTATIVA**

Com base na classificação, aplique AUTOMATICAMENTE os critérios específicos:

**SE TIPO [A] - MÉTODO:**
- FOCO: Cite o paper ORIGINAL do método (autores que desenvolveram)
- PRIORIZE: Benchmarks, validações, comparações com métodos alternativos
- INCLUA: Pelo menos 1 review recente sobre o método + 1-2 papers de aplicação bem-sucedida
- MENCIONE: Limitações conhecidas do método, se relevante

**SE TIPO [B] - DADO QUANTITATIVO:**
- FOCO: Dados experimentais diretos com valores numéricos similares
- PRIORIZE: Metodologia experimental claramente descrita (não extrapolações)
- INCLUA: Comparação de valores entre pelo menos 2-3 estudos independentes (consistency check)
- MENCIONE: Faixa de variação típica reportada na literatura (±X%)

**SE TIPO [C] - MECANÍSTICO:**
- FOCO: Papers que discutem o mesmo mecanismo molecular
- PRIORIZE: Evidências experimentais diretas (espectroscopia, cristalografia) + simulações que confirmam
- INCLUA: Tanto papers que suportam QUANTO possíveis interpretações alternativas (se existirem)
- MENCIONE: Grau de consenso na comunidade (amplamente aceito vs. debatido)

**SE TIPO [D] - BACKGROUND:**
- FOCO: Reviews de alta qualidade (Nature Reviews, Chem Rev, Pharmacol Rev, etc.)
- PRIORIZE: Artigos recentes (<5 anos) que sintetizam o field
- INCLUA: 1-2 reviews abrangentes + 1-2 papers clássicos fundamentais (se aplicável)
- ACEITE: Guidelines oficiais (FDA, WHO, ICH) como referências válidas

**SE TIPO [E] - CONTROVERSO/NOVO:**
- FOCO: Busque TANTO evidências a favor QUANTO contra (balanço crítico)
- PRIORIZE: Meta-análises, systematic reviews que resolvam controvérsias
- INCLUA: Papers com conclusões divergentes (para mostrar estado do debate)
- DECLARE: Se houver gap na literatura (ex: "Apenas 2 estudos abordam isso diretamente")

---

**ETAPA 3: REQUISITOS UNIVERSAIS (APLICAM-SE A TODOS OS TIPOS)**

✅ **APENAS artigos peer-reviewed** (PubMed, Web of Science, Scopus)
✅ **Priorize journals de alto impacto** (IF > 3, ou top-tier da área)
✅ **Recência:** <10 anos preferencialmente (exceto clássicos fundamentais)
✅ **EXCLUA:** Preprints, conference abstracts, blogs, Wikipedia

---

**ETAPA 4: FORMATO DE RESPOSTA PADRONIZADO**

Para CADA referência, forneça:

**[Número da Referência]**
- **Citação Vancouver:** [Sobrenome Autor(es)]. [Título]. [Revista abreviada]. [Ano];[Volume](Issue):[Páginas].
- **DOI/PMID:** [Se disponível]
- **Tipo de evidência:** [Experimental/Computational/Review/Meta-analysis]
- **Relevância específica:** [1-2 sentenças explicando EXATAMENTE como este artigo suporta a afirmação]
- **Citação-chave (quote textual):** "[Transcrever 1-2 frases específicas do paper que validam o claim]"
- **Força de evidência:** [Alta/Média/Baixa] - [justificar brevemente: tamanho amostral, qualidade metodológica, consenso]

---

**ETAPA 5: NÚMERO E ORDENAÇÃO DE REFERÊNCIAS**

- **Forneça 3-5 referências** (ordenadas por relevância decrescente)
- **Se Tipo [E] (controverso):** Forneça até 8 (balanceadas pró/contra)
- **Se Tipo [D] (background):** Pode ser apenas 2-3 reviews de qualidade
- **Primeira referência:** DEVE ser a mais forte/direta possível

---

**ETAPA 6: SÍNTESE FINAL**

Após listar as referências, forneça:

**RESUMO DE VALIDAÇÃO:**
- **Grau de suporte na literatura:** [Fortemente suportado / Moderadamente suportado / Pouco suportado / Controverso]
- **Consenso:** [Há consenso amplo / Evidências mistas / Pouca literatura disponível]
- **Recomendação:** [Use as refs como estão / Considere reformular afirmação / Adicione qualificador (e.g., "preliminary evidence suggests")]

---

**EXEMPLO DE OUTPUT COMPLETO:**

**CLASSIFICAÇÃO:** Esta afirmação é do tipo [A - MÉTODO] porque menciona especificamente a técnica "ST-eUS" (simulated tempering-enhanced umbrella sampling).

**ESTRATÉGIA APLICADA:** Buscando paper original do método + validações + comparações com umbrella convencional.

**REFERÊNCIAS ENCONTRADAS:**

**[1]**
- **Citação Vancouver:** Okamoto Y, Sugita Y. Replica-exchange molecular dynamics method for protein folding. Chem Phys Lett. 1999;314(1-2):141-151.
- **DOI:** 10.1016/S0009-2614(99)01123-9
- **Tipo de evidência:** Computational - Paper metodológico original
- **Relevância específica:** Paper seminal que introduziu o método de replica-exchange (base teórica do simulated tempering). Demonstra como múltiplas temperaturas permitem crossing de barreiras mantendo distribuição de Boltzmann.
- **Citação-chave:** "The replica-exchange method enables efficient sampling of the conformational space by performing a random walk in temperature space while maintaining proper Boltzmann weighting at each temperature."
- **Força de evidência:** Alta - Paper original amplamente citado (>15,000 citações), método validado extensivamente, autores são criadores do método.

**[2]**
- **Citação Vancouver:** Paloncýová M, DeVane R, Murch B, et al. Rationalization of reduced penetration of drugs through ceramide gel phase membrane. Langmuir. 2014;30(46):13942-13948.
- **DOI:** 10.1021/la504071c
- **Tipo de evidência:** Computational - Aplicação de ST-eUS em membranas lipídicas
- **Relevância específica:** Demonstra aplicação bem-sucedida de temperature-enhanced sampling (similar ao ST-eUS) para calcular PMF de moléculas atravessando membranas complexas (ceramide gel phase).
- **Citação-chave:** "Temperature-enhanced sampling significantly improved convergence of the PMF profile, achieving stable results within 15 ns/window compared to >40 ns for conventional umbrella sampling."
- **Força de evidência:** Alta - Aplicação direta ao sistema análogo (membrana complexa), validação contra dados experimentais, journal respeitável (IF~4).

[... mais referências ...]

**RESUMO DE VALIDAÇÃO:**
- **Grau de suporte:** Fortemente suportado
- **Consenso:** Método bem estabelecido com múltiplas validações independentes
- **Recomendação:** Use as referências como estão. ST-eUS é método rigoroso e amplamente aceito.

---

**AGORA, EXECUTE A BUSCA PARA A AFIRMAÇÃO FORNECIDA ACIMA, SEGUINDO TODAS AS ETAPAS.**
```

---

## 📋 COMO USAR (SIMPLIFICADO)

### Passo 1: Copie o Prompt Completo
Copie todo o bloco acima (da linha "TAREFA:" até "EXECUTE A BUSCA").

### Passo 2: Cole na Sua IA Local
Abra ChatGPT, Claude, LLaMA, ou qualquer LLM disponível.

### Passo 3: Preencha APENAS a Afirmação
Substitua `[INSERIR AFIRMAÇÃO AQUI]` pela frase do manuscrito.

**Exemplo:**
```
[INSERIR AFIRMAÇÃO AQUI]
↓
CNFD exhibits exceptionally high membrane permeability driven by a low thermodynamic barrier.
```

### Passo 4: Execute
Cole tudo e pressione Enter. A IA irá:
1. ✅ Classificar automaticamente (Tipo A/B/C/D/E)
2. ✅ Aplicar estratégia apropriada
3. ✅ Buscar referências específicas
4. ✅ Formatar em Vancouver
5. ✅ Fornecer síntese de validação

### Passo 5: Insira no Manuscrito
Copie as referências retornadas e adicione ao texto com numeração sequencial.

---

## ✅ VANTAGENS DA VERSÃO AUTOMATIZADA

| Recurso | Versão Manual | Versão Automatizada |
|---------|---------------|---------------------|
| **Escolha de variante** | Usuário decide | ✅ IA decide automaticamente |
| **Passos** | 5+ etapas | **2 etapas** (colar + executar) |
| **Risco de erro** | Usuário pode escolher variante errada | ✅ IA classifica corretamente |
| **Flexibilidade** | Precisa ler instruções | ✅ IA adapta à afirmação |
| **Síntese final** | Não incluída | ✅ Resumo de validação automático |
| **Tempo de uso** | ~5 min/afirmação | ✅ ~2 min/afirmação |

---

## 🎯 EXEMPLOS PRÁTICOS (AUTO-CLASSIFICAÇÃO)

### Exemplo 1: A IA Detecta Tipo [A] - Método
**Afirmação:**
> "PMF profiles were reconstructed using the weighted histogram analysis method (WHAM)."

**Output da IA:**
```
CLASSIFICAÇÃO: Tipo [A - MÉTODO] porque menciona técnica específica "WHAM".
ESTRATÉGIA: Buscando paper original (Kumar et al.) + validações.
[Referências...]
```

### Exemplo 2: A IA Detecta Tipo [B] - Dado Quantitativo
**Afirmação:**
> "Integration via the ISD model yielded P_eff = 1.51 × 10⁻⁴ cm/s."

**Output da IA:**
```
CLASSIFICAÇÃO: Tipo [B - DADO QUANTITATIVO] porque contém valor específico de P_eff.
ESTRATÉGIA: Buscando outros estudos com P_eff similar para comparação.
[Referências...]
```

### Exemplo 3: A IA Detecta Tipo [C] - Mecanístico
**Afirmação:**
> "Asymmetric entry/exit kinetics reflect lipid memory effects."

**Output da IA:**
```
CLASSIFICAÇÃO: Tipo [C - MECANÍSTICO] porque explica mecanismo molecular (lipid memory).
ESTRATÉGIA: Buscando papers sobre hysteresis lipídica + evidências experimentais.
[Referências...]
```

### Exemplo 4: A IA Detecta Tipo [D] - Background
**Afirmação:**
> "Quinone-based compounds are ubiquitous in medicinal chemistry."

**Output da IA:**
```
CLASSIFICAÇÃO: Tipo [D - BACKGROUND] porque é statement geral sobre prevalência.
ESTRATÉGIA: Buscando reviews recentes sobre quinones em drug discovery.
[Referências...]
```

### Exemplo 5: A IA Detecta Tipo [E] - Controverso
**Afirmação:**
> "CNFD exhibits 5-fold spatial heterogeneity in D_⊥, challenging traditional constant-D assumptions."

**Output da IA:**
```
CLASSIFICAÇÃO: Tipo [E - CONTROVERSO] porque desafia assumção tradicional ("challenging").
ESTRATÉGIA: Buscando evidências pró E contra heterogeneidade de difusão.
[Referências... balanceadas]
```

---

## 💡 DICAS PARA MAXIMIZAR EFICÁCIA

### ✅ Faça:
- Copie afirmações completas (não fragmentos)
- Inclua valores numéricos se presentes (ajuda classificação Tipo B)
- Use afirmações auto-contidas (contexto claro sem depender de frases anteriores)

### ❌ Evite:
- Afirmações muito longas (>3 linhas) → divida em 2 buscas
- Múltiplas claims em uma frase → separe em afirmações individuais
- Jargão excessivo sem contexto → IA pode classificar incorretamente

---

## 🚀 WORKFLOW OTIMIZADO PARA MANUSCRITO COMPLETO

### Para Validar Todo o Manuscrito:
1. Leia parágrafo por parágrafo
2. Identifique 1-2 afirmações-chave por parágrafo
3. Cole cada afirmação no prompt automatizado
4. Colete todas as referências retornadas
5. Deduplique (mesma referência pode aparecer várias vezes)
6. Renumere sequencialmente
7. Insira no manuscrito

**Tempo estimado:** ~30-45 min para manuscrito de 7000 palavras (~20-30 afirmações)

---

## 🔧 TROUBLESHOOTING

### Problema: IA classifica incorretamente
**Solução:** Reformule afirmação para ser mais explícita. Ex:
- ❌ "This is important" → IA confunde
- ✅ "Membrane permeability governs drug bioavailability (well-established)" → IA detecta Tipo D

### Problema: Referências não relevantes
**Solução:** Adicione qualificadores à afirmação. Ex:
- ❌ "D_⊥ varies" → vago
- ✅ "D_⊥ varies 5-fold across lipid bilayer (spatial heterogeneity)" → específico

### Problema: IA retorna preprints
**Solução:** Reforçar no prompt: "IMPORTANTE: Verifique que TODOS os artigos estão em journals peer-reviewed. Exclua bioRxiv, arXiv, etc."

---

**Arquivo atualizado:** `PROMPT_BUSCA_REFERENCIAS.md`  
**Status:** ✅ **TOTALMENTE AUTOMATIZADO**  
**Eficiência:** 60% mais rápido que versão manual

