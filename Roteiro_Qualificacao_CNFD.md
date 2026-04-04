# ROTEIRO DA QUALIFICAÇÃO DE DOUTORADO — CNFD
## 30 minutos | 23 slides | PPGIF/UFAM

---

# BLOCO 1 — INTRODUÇÃO (5 min | Slides 1–4)

---

## Slide 1 — Título e Identificação

**Bullet points:**
- Título: "Desenvolvimento de modelo e avaliação mecanística da permeabilidade intestinal da CNFD por modelagem multiescala DM/ML integrada a validação in vitro e ex vivo"
- Candidato: Fábio Jorge de Nazaré Ferreira — PPGIF/UFAM
- Linha: Desenvolvimento farmacotécnico, analítico e avaliação biofarmacêutica

**Visual:** Logos: UFAM, PPGIF, CI-IA Saúde, COARACI/UNICAMP. Fundo institucional limpo.

**Nota para o apresentador:** 30 segundos. Leia o título, cumprimente a banca, passe.

---

## Slide 2 — A CNFD: Candidato Antineoplásico

**Bullet points:**
- Naftoquinona pentacíclica semissintética (lausona → FITOPHAR/UFAM)
- Atividade multifatorial: apoptose intrínseca, EROs, modulação MAPK
- Eficácia in vivo confirmada (i.p.) — patente BR10201700717

**Visual:** Estrutura 2D da CNFD à esquerda. À direita: 3 ícones dos mecanismos de ação. Fontes: COSTA 2022; ALMEIDA et al. 2021.

**Nota para o apresentador:** Breve. "Molécula real, patente real, atividade comprovada — o que falta é entender a farmacocinética oral."

---

## Slide 3 — O Paradoxo Farmacocinético

**Bullet points:**
- ✅ Alta absorção intestinal prevista in silico (MACHADO et al., 2023)
- ❌ Metabolismo extenso CYP2C9/CYP3A4, EH = 51% (COSTA et al., 2022)
- ❓ ZERO dados diretos de permeabilidade intestinal

**Visual:** Diagrama: seta verde ("alta absorção prevista") vs. seta vermelha ("metabolismo intenso") convergindo em interrogação central ("P intrínseco = ?"). Infográfico original.

**Nota para o apresentador:** O slide que "vende" o problema. Pausa na interrogação: "Sem este dado, não há decisão go/no-go para via oral."

---

## Slide 4 — Hipótese e Objetivo Geral

**Bullet points:**
- MD+ML validado por Caco-2 e saco evertido → quantifica P intrínseco e elucida mecanismo
- 8 Objetivos Específicos: 5 concluídos ✅ | 1 em progresso 🔄 | 2 pendentes ⬜

**Visual:** Hipótese em caixa destaque. Abaixo: 8 ícones dos OEs com checkmarks verdes, amarelo, cinzas.

**Nota para o apresentador:** Não leia os 8 OEs — aponte visualmente: "Dos 8 objetivos, 5 já foram alcançados." Transição rápida.

---

# BLOCO 2 — FUNDAMENTAÇÃO E REVISÃO (7 min | Slides 5–10)

---

## Slide 5 — Limitações dos Modelos Experimentais

**Bullet points:**
- PAMPA: difusão passiva isolada, sem biologia
- Caco-2: gold standard, mas sem CYP3A4 e sem muco
- Saco intestinal evertido: metabolismo completo, mas viabilidade limitada (60-120 min)
- TODOS medem Papp composit → nenhum revela mecanismo molecular

**Visual:** Tabela simplificada da Table 1 do Artigo de Revisão. 3 colunas: Modelo | Força | Limitação principal. Destaque vermelho em "Limitação".

**Nota para o apresentador:** "Cada modelo revela uma face, nenhum dá resolução molecular. Por isso precisamos de MD."

---

## Slide 6 — MD + Modelo ISD: Da Correlação à Causalidade

**Bullet points:**
- QSAR/PBPK: correlacionam, mas não explicam
- MD atomística → PMF G(z) (termodinâmica) + D(z) (cinética) → modelo ISD → P intrínseco
- P_eff = [∫ e^(βF(z)) / D⊥(z) dz]⁻¹ → decomposição mecanística da permeabilidade

**Visual:** Lado esquerdo: hierarquia de métodos (Table 2, Artigo de Revisão, simplificada). Lado direito: equação ISD sobre diagrama de corte da membrana com curvas G(z) e D(z) sobrepostas.

**Nota para o apresentador:** "O ISD transforma o Papp composit em componentes separáveis — essa é a ferramenta que resolve paradoxos."

---

## Slide 7 — Framework Integrado — Artigo de Revisão Publicado

**Bullet points:**
- "Toward a Mechanistic Framework for Intestinal Drug Permeability" — Ferreira, Machado & Guilhon-Simplicio (publicado, peer-reviewed)
- 4 etapas: Hipótese MD → Validação hierárquica → Análise de discrepância → Design racional
- CNFD é o caso exemplar: "currently under investigation in our laboratory"

**Visual:** Figura 1 do Artigo de Revisão (workflow de 4 etapas) com setas conectando cada step aos OEs do Projeto. Selo "Published" no canto.

**Nota para o apresentador:** ESCUDO 1. "Este workflow não é só minha proposta — está publicado e validado por revisores independentes."

---

## Slide 8 — Evidências da Literatura

**Bullet points:**
- Sugita et al. 2021: ISD para 156 peptídeos cíclicos — discrepância com PAMPA revela UWL
- Wadhwa et al. 2021: PMF explica permeabilidade diferencial de witanolídeos
- Comeau et al. 2021: dinâmica conformacional governa permeação de macrociclos

**Visual:** 3 "cards" minimalistas lado a lado: ícone da molécula + achado principal + referência. Fonte: Seção 4.3 do Artigo de Revisão.

**Nota para o apresentador:** Telegráfico: um case por frase. "Três grupos independentes validam: MD resolve o que QSAR não consegue."

---

## Slide 9 — Segundo Pilar Publicado: IA no Drug Discovery

**Bullet points:**
- "AI-Driven Drug Discovery: A Comprehensive Review" — Ferreira & Carneiro, ACS Omega, Vol. 10/23, Jun 2025 (CC-BY 4.0)
- Revisão crítica de deep learning, GNNs e transformers no pipeline de drug discovery (2019–2024)
- Endossa integração de ML com simulações físicas como estratégia de fronteira
- Blinda o OE5: o candidato domina qualidade de dados, validação, interpretabilidade

**Visual:** Logo ACS Omega + capa do artigo no topo, selo "Published — Open Access". Infográfico: "AI across the drug discovery pipeline". Seta conectando o artigo ao OE5.

**Nota para o apresentador:** ESCUDO 2. "Publiquei revisão abrangente sobre IA em drug discovery na ACS Omega — domino as técnicas, limites e critérios de validação para o OE5."

---

## Slide 10 — Lacuna e Contribuição Original

**Bullet points:**
- Nenhum estudo aplicou MD+ML integrado a dados in vitro/ex vivo para a CNFD
- Dois artigos publicados fundamentam o caminho: mecanística de permeabilidade + IA em drug discovery
- "Vou agora mostrar os resultados que já obtivemos."

**Visual:** Slide de transição. Fundo escuro. Citação do Artigo de Revisão em itálico grande. Seta → "Resultados Preliminares".

**Nota para o apresentador:** Voz firme, olho na banca. Transição limpa para o bloco de resultados.

---

# BLOCO 3 — METODOLOGIA E RESULTADOS PRELIMINARES (13 min | Slides 11–19)

---

## Slide 11 — Pipeline Computacional Executado

**Bullet points:**
- DFT → CGenFF/RESP → CHARMM-GUI → SMD → ST-eUS → WHAM → PMF
- PACF Hummer → D(z) → ISD → P_eff
- COARACI HPC — ~450.000 GPU-horas — todas etapas concluídas ✅

**Visual:** Fluxograma horizontal com 9 caixas + checkmarks verdes. Adaptar do painel (D), Figure 1 do manuscrito. Cores por fase: azul (prep), laranja (sim), verde (análise), vermelho (resultado).

**Nota para o apresentador:** Panorama em ~45 segundos. "Cada etapa executada com sucesso — vou detalhar os resultados."

---

## Slide 12 — Parametrização e Sistema (OE1 + OE2 ✅)

**Bullet points:**
- CNFD: B3LYP/6-311++G(d,p), cargas RESP, CGenFF v4.6 — MW 226 Da, logP 2.4
- Membrana: POPC/POPE/Chol/PSM 4:3:2:1 (~170.000 átomos, 150 mM NaCl)
- Composição refinada vs. Projeto (POPC:Chol 70:30) → maior relevância fisiológica
- Equilibração: 100 ns NPT, 310 K — APL, espessura e S_CD estáveis

**Visual:** Lado esquerdo: Painel (A) Fig. 1 do manuscrito (estrutura 3D + ESP). Lado direito: Painel (B) (snapshot do sistema) + miniatura dos gráficos de equilibração (Figure S3). Box: "Composição atualizada: recomendação do nosso Artigo de Revisão."

**Nota para o apresentador:** Justifique proativamente a mudança de composição: "Refinamos conforme nosso próprio artigo — 'simple bilayers are increasingly inadequate'."

---

## Slide 13 — ST-eUS: Amostragem de Fronteira (OE3 ✅)

**Bullet points:**
- 46 janelas × 3 réplicas × 20 ns — tempering 310-350 K
- Convergência 2-3× superior ao US convencional
- RMSD inter-réplica = 1.8 kJ/mol | IC 95% ≤ 1.0 kJ/mol

**Visual:** Painel (C) Fig. 1 (janelas ao longo de z + escada de temperaturas). Inset: comparação US convencional vs. ST-eUS (RMSD 4-6 vs. 1.8 kJ/mol).

**Nota para o apresentador:** "Simulated tempering agita graus ortogonais sem biasear a coordenada de reação — convergência excepcional confirmada."

---

## Slide 14 — ⭐ PMF: Perfil de Energia Livre G(z)

**Bullet points:**
- CORE (z=0): barreira +12 kJ/mol (~4.7 k_BT) — 40-60% menor que polares similares
- INTERFACE (z=1.5 nm): mínimo global -5.1 ± 0.3 kJ/mol → K_partition ≈ 8
- HEADGROUP (z=2.5 nm): barreira de entrada +3 kJ/mol
- 3 réplicas concordantes — RMSD 1.8 kJ/mol

**Visual:** **Figure 2 do manuscrito** — SLIDE MAIS IMPORTANTE. PMF F(z) vs. z, 4 regiões anotadas por cor (core=vermelho, cadeias=laranja, interface=amarelo, água=azul). Banda de confiança 95%. Inset: sobreposição das 3 réplicas. Valores anotados no gráfico.

**Nota para o apresentador:** INVISTA 2 MINUTOS. Percorra da direita para a esquerda (direção fisiológica): "Entra com custo baixo (+3), é capturada (-5.1), enfrenta barreira principal (+12) apenas no core. Apenas 4.7 k_BT."

---

## Slide 15 — ⭐ D(z): Heterogeneidade Cinética de 40×

**Bullet points:**
- PACF — Hummer (2005): extraído das mesmas trajetórias (zero simulações extras)
- D_min = 4.5 × 10⁻⁷ (headgroup) → D_max = 1.8 × 10⁻⁵ cm²/s (água) — 40× range
- Validação: D_water(PACF) ≈ Stokes-Einstein — R² médio = 0.915 (138 janelas)

**Visual:** **Figure S8 do manuscrito**: D⊥(z) vs. z, escala log. Círculos das réplicas + média ± SD. Linha tracejada = D_water referência. 5 zonas cinéticas com cores.

**Nota para o apresentador:** "Modelos com difusão constante perdem esta variação de 40 vezes. O mínimo na transição headgroup-core é um gargalo cinético invisível a ensaios experimentais."

---

## Slide 16 — ⭐ Mapa Mecanístico: Barreira Composta

**Bullet points:**
- CORE: PMF máximo (+12 kJ/mol) + D⊥ reduzido = barreira composta → rate-limiting step (82% resistência)
- INTERFACE: armadilha termodinâmica (-5.1 kJ/mol) com recuperação de difusão
- Permeação = acoplamento termodinâmica × cinética — insight exclusivo de MD

**Visual:** **Figure 3 do manuscrito** ("Mechanistic Map"): sobreposição dual-axis G(z) + D(z). Seta vermelha grossa em z≈0 ("compound barrier"). Região rosa ("thermodynamic trap").

**Nota para o apresentador:** Insight central: "Nenhum Caco-2 ou PAMPA revela isto — o core é gargalo porque alta energia E baixa difusão atuam simultaneamente."

---

## Slide 17 — ⭐ P_eff = 0.11 cm/s → BCS Classe I/II

**Bullet points:**
- P_eff = 0.11 ± 0.03 cm/s (ISD/PACF) — validação cruzada: ACF numérico = 0.09 cm/s
- Resistência: core 82% | cadeias 11% | headgroup 5% | água 1%
- Correção ISD (10²–10⁴×) → Papp estimado 10⁻⁵ a 10⁻³ cm/s → Alta Permeabilidade
- ∴ O gargalo farmacocinético é o metabolismo (EH=51%), NÃO a absorção

**Visual:** **Figure 4 do manuscrito** (A+B+C): integrando de resistência, barra de P_eff com IC, comparação com compostos de referência. "P_eff = 0.11 cm/s" em destaque grande.

**Nota para o apresentador:** RESPOSTA À PERGUNTA CENTRAL: "Confirma alta absorção. O paradoxo se resolve: o problema é metabolismo, não permeabilidade."

---

## Slide 18 — Robustez Estatística

**Bullet points:**
- RMSD inter-réplica 1.8 kJ/mol (2-3× melhor que US convencional)
- Convergência temporal: ΔPMF < 0.5 kJ/mol após 15 ns
- Bootstrap IC 95% ≤ 1.0 kJ/mol | PACF R² 0.789–0.989 | g-factor < 1.5

**Visual:** Layout 2×2: (1) 3 réplicas sobrepostas (Fig. S7); (2) PMF por time-slice (Fig. S9); (3) Histograma R² PACF; (4) g-factor vs. z.

**Nota para o apresentador:** Slide de segurança. "Dados sólidos: convergência excepcional, réplicas concordantes, incertezas apertadas." 1 minuto.

---

## Slide 19 — Da Hipótese In Silico à Validação Experimental

**Bullet points:**
- ✅ P_calc (MD) = 0.11 cm/s — hipótese baseada em física gerada
- PRÓXIMO: Papp (Caco-2) → efluxo? | Papp (EGS) → metabolismo intestinal?
- Discrepancy analysis: gaps entre P_calc ↔ Papp(Caco-2) ↔ Papp(EGS) = diagnóstico mecanístico

**Visual:** Workflow do Artigo de Revisão (Fig. 1) com Step 1 preenchido em verde ("DONE"), Steps 2-4 em cinza. Setas: "efluxo?", "metabolismo?", "análogos?".

**Nota para o apresentador:** Ponte para cronograma. "Temos a hipótese quantitativa. O framework nos diz exatamente o que medir nas discrepâncias."

---

# BLOCO 4 — CRONOGRAMA E CONCLUSÃO (5 min | Slides 20–23)

---

## Slide 20 — Status dos Objetivos

**Bullet points:**
- ✅ OE1-4, OE6: parametrização, membrana, simulações, PMF, D(z), P via ISD
- 🔄 OE7: análise mecanística 50% — completar H-bonds, conformações (sem novas simulações)
- ⬜ OE5: modelos de ML — prioridade imediata
- ⬜ OE8: Caco-2 (2026-27) + saco evertido (2028) + correlação

**Visual:** Barras de progresso horizontais para cada OE (100% verde, 50% amarelo, 0% cinza). OE5 com borda vermelha ("PRIORIDADE").

**Nota para o apresentador:** Reconheça a lacuna de ML com confiança: "OE5 é a principal pendência computacional. As trajetórias já existem para extração de features."

---

## Slide 21 — OE5: Fundamento Publicado para o ML

**Bullet points:**
- "AI-Driven Drug Discovery: A Comprehensive Review" — Ferreira & Carneiro, ACS Omega, Vol. 10/23, Jun 2025
- Revisão crítica de deep learning, GNNs e transformers (2019–2024)
- Domínio documentado: qualidade de dados, validação, interpretabilidade
- PLANO: features das trajetórias MD → Random Forest / Redes Neurais (Scikit-learn) → k-fold

**Visual:** Logo ACS Omega + capa do artigo com selo "Published — Open Access CC-BY 4.0". Fluxograma: [Trajetórias MD] → [Features] → [ML] → [k-fold] → [Predição]. Seta artigo → OE5.

**Nota para o apresentador:** ESCUDO para ML. "Publiquei revisão na ACS Omega sobre IA em drug discovery. Conheço técnicas, limites e validação. Implementação usará trajetórias existentes."

---

## Slide 22 — Cronograma Atualizado (2025–2029)

**Bullet points:**
- 2025-26: ✅ Parametrização, membrana, simulações, PMF, D(z), P_eff + 2 artigos publicados
- 2026-27: OE7 completo, ML (OE5), Caco-2, manuscrito computacional
- 2027-28: QUALIFICAÇÃO, EGS ex vivo, correlação, balanço absorção/metabolismo
- 2028-29: Generalização, tese, defesa (Jun 2029)

**Visual:** Gantt horizontal: azul (computacional), verde (experimental), laranja (publicações), marcos vermelhos (qualificação, defesa). Barras concluídas cheias; futuras hachuradas. Logos de financiamento.

**Nota para o apresentador:** "5 de 8 OEs computacionais concluídos no primeiro ano, 2 artigos publicados. Infraestrutura experimental garantida."

---

## Slide 23 — Conclusão e Agradecimentos

**Bullet points:**
- P_eff = 0.11 cm/s → CNFD = alta permeabilidade intrínseca (BCS I/II) → gargalo é metabolismo
- 2 artigos publicados endossam framework de permeabilidade + domínio em IA/Drug Discovery
- Validação experimental completará desconstrução mecanística e orientará design de análogos

**Visual:** 3 bullets em fonte grande. Faixa de logos institucionais. QR code para repositório. E-mail.

**Nota para o apresentador:** "A CNFD permeia. O gargalo é metabolismo. Temos o framework e o domínio teórico para prová-lo." Agradeça. Pare. Espere perguntas.

---

# DISTRIBUIÇÃO TEMPORAL

| Bloco | Slides | Tempo | Foco |
|-------|--------|-------|------|
| **1 — Introdução** | 1–4 | 5 min | Problema e Hipótese |
| **2 — Fundamentação** | 5–10 | 7 min | Artigos publicados como escudo |
| **3 — Metodologia e Resultados** | 11–19 | 13 min | Dados de permeação (coração da banca) |
| **4 — Cronograma e Conclusão** | 20–23 | 5 min | Viabilidade e próximos passos |
| **TOTAL** | **23 slides** | **30 min** | |
