```
PEER REVIEW, Vol. 5 , Nº 13 , 2023
DOI: 10.53660/539.prw
ISSN: 1541 - 1389
```
```
Recebido: 02 /0 5 /2023 | Aceito: 10 /0 6 /2023 | Publicado: 15 /0 6 /
```
# Predição in silico do metabolismo de fase 1 da 6b,7-dihidro-5H-

# ciclopenta[b]nafto[2,1-d]furano-5,6 (9aH)-diona

```
In silico prediction of phase 1 metabolism of 6b,7-dihydro-5H-
```
cyclopenta[b]naphtho[2,1-d]furan-5,6(9aH)-dione^

```
ORCID: Tallita Marques Machadohttps://orcid.org/0000- 0003 - 3452 - 5756
Universidade Federal do Amazonas, BrasilE-mail: tallita.machado@yahoo.com.br
Thayza Viana Torres
ORCID: Universidade Federal do Amazonas, Brasil https://orcid.org/0009- 0000 - 7904 - 5890
E-mail: thayzaviana.t@gmail.com
Fernanda Guilhon-Simplicio
ORCID: Universidade Federal do Amazonas, Brasilhttps://orcid.org/0000- 0001 - 9528 - 746X
E-mail: fgsfarmaceutica@gmail.com
ORCID: Marne Carvalho de Vasconcelloshttps://orcid.org/0000- 0001 - 7785 - 4029
Universidade Federal do Amazonas, BE-mail: marne@ufam.edu.br rasil
```
RESUMO
O desenvolvimento de um medicamento é um processo desafiador e caro que requer a avaliação das
propriedades farmacocinéticas, toxicológicas e moleculares dos candidatos a medicamentos para obter
sucesso. Nesse sentido, modelos de metabolismo de drogas in silico são utilizados como ferramentas para
avaliar os mecanismos envolvidos no metabolismo de candidatos a fármacos, como 6b,7-dihidro-5H-
ciclopenta[b]nafto[2,1-d]furan-5,6(9aH)-diona (CNFD), uma naftoquinona semissintética com
propriedades antitumorais promissoras contra células de câncer de mama e melanoma. Este estudo explora
os parâmetros farmacocinéticos e as vias de metabolização da CNFD usando métodos in silico. O software
de previsão in silico é usado para avaliar a especificidade do citocromo P450 e os locais de metabolismo,
bem como modelos de docking molecular via autodock vina. Os resultados revelam que o CNFD tem uma
alta taxa de absorção intestinal (97%) e forte ligação às proteínas plasmáticas (93%) sem inibir a
glicoproteína-P. Além disso, exibiu especificidade e complementaridade na inibição de CYP1A2, 2C19 e
2C9, e é provável que sofra reações de metabolismo de fase 1, particularmente no carbono 13..
Palavras-chave: Triagem virtual; Ancoragem molecular; Citocromo P

ABSTRACT
Developing a drug is a challenging and expensive process that requires evaluating the pharmacokinetic,
toxicological, and molecular properties of drug candidates to achieve success. In this regard, in silico drug
metabolism models are utilized as tools to assess the mechanisms involved in drug candidate metabolism,
such as 6b,7-dihydro-5H-cyclopenta[b]naphtho[2,1-d]furan-5,6(9aH)-dione (CNFD), a semi-synthetic
naphthoquinone with promising antitumor properties against breast cancer and melanoma cells. This study
explores the pharmacokinetic parameters and metabolization pathways of CNFD using in silico
methodologies. The in silico prediction software is used to evaluate cytochrome P450 specificity and


metabolism sites, as well as molecular docking models via autodock vina. The results reveal that CNFD
has a high intestinal absorption rate (97%) and strong binding to plasma proteins (93%) without inhibiting
P-glycoprotein. Furthermore, it exhibited specificity and complementarity in inhibiting CYP1A2, 2C19,
and 2C9, and is likely to undergo phase 1 metabolism reactions, particularly at carbon 13.

Keywords: Virtual screening; Molecular docking; Cytochrome P450.


## INTRODUÇÃO

O desenvolvimento de fármacos é um processo complexo, que se inicia com a
identificação de uma molécula com alta afinidade por um alvo terapêutico, seguida por
análises para avaliar suas propriedades farmacológicas, farmacocinéticas e toxicológicas,
tanto in silico, in vitro como in vivo. Sendo esta etapa denominada de pré-clínica e
determinante para a continuidade do processo (ANDRADE et al., 2016; HUGHES et al.,
2011).
Uma vez os candidatos a fármacos sejam avaliados nos estudos pré-clínicos, os
mesmos seguem para os estudos clínicos, que correspondem à pesquisa conduzida em
seres humanos, para avaliação da eficácia e segurança terapêutica (CHEN et al., 2018).
Neste contexto, as propriedades farmacocinéticas desempenham papel
importante. Pois, cerca de 80 a 90% dos candidatos a fármacos não alcançam os estudos
clínicos, sendo as inadequações das propriedades farmacocinéticas uma das causas mais
proeminentes dessas falhas. Assim, observa-se a necessidade de se realizar estudos
farmacocinéticos nos estágios iniciais do processo de desenvolvimento de fármacos
(MOHS; GREIG, 2017; NUNES, 2015).
Dentro das propriedades farmacocinéticas, o metabolismo mostra-se relevante,
pois é composto por reações enzimáticas capazes de provocar alterações estruturais nos
fármacos, podendo ocorrer em duas fases: a fase I, que envolve reações de oxidação,
redução e hidrólise; e a fase II, caracterizada por reações de conjugação (ISSA et al.,
2017). As reações de fase I são realizadas, principalmente, pelo citocromo P450 (CYP),
que é uma superfamília de monooxigenases contendo o grupo heme, sendo capazes de
catalisar a biotransformação oxidativa da maioria dos fármacos e outros xenobióticos
lipofílicos (WÓJCIKOWSKI et al., 2020).
As enzimas CYPs são encontradas na superfície do retículo endoplasmático liso
de células do trato gastrointestinal, principalmente no fígado e na parede do intestino
(ISSA et al., 2017). Estas enzimas apresentam diversas isoformas com base na estrutura,
especificidade de substrato ou sensibilidade a agentes inibidores e indutores. As
principais isoformas da CYP são a CYP1A2, 3A4, 2C9, 2C19 e 2D6, que são
responsáveis pelas reações de fase I de cerca de 80% dos fármacos existentes
(BANERJEE et al., 2020). Sendo assim, alvos importantes para o estudo do metabolismo
de candidatos a fármacos.


Nas últimas décadas, diversas abordagens foram desenvolvidas para avaliar a
relação dos candidatos a fármacos com as CYPs. Entre essas abordagens, estão os ensaios
in silico que surgiram a partir do avanço da tecnologia computacional e da concepção e
entendimento das enzimas, seus sítios metabólitos e de técnicas moleculares (NEMBRI
et al., 2016; VAVOUGIOS et al., 2018).
Existem várias ferramentas in silico para predizer o metabolismo de fármacos.
Dentre as abordagens in silico, destaca-se a ancoragem molecular, que é um dos métodos
mais utilizados devido sua capacidade de prever, por meio da conformação, tipo e energia
da interação intermolecular envolvida, a afinidade de uma molécula por um receptor
biológico com um grau substancial de precisão (MENG et al, 2011). Em estudos de
metabolismo, é capaz de predizer a conformação e orientação do substrato, revelando
grupos chaves ou átomos para a ligação no complexo CYP (PINZI; RASTELLI, 2019).
Nesse sentido, estas ferramentas tornam-se uma poderosa abordagem para o
estudo do metabolismo de novos candidatos a fármaco, como é o caso da CNFD (6b,7-
dihidro-5H-ciclopenta[b]nafto[2,1-d]furano-5,6 (9aH)-diona), que é uma
piranaftoquinona semissintética derivada da lausona, naftoquinona de origem natural
(FREIRE et al., 2010), que apresentou ação citotóxica em diferentes linhagens tumorais,
além de uma potente atividade antitumoral em estudos in vivo utilizando o modelo murino
de melanoma (ALMEIDA et al., 2021). Apesar da CNFD ser uma molécula promissora,
somente um estudo foi realizado quanto suas características farmacocinéticas, onde foi
observado que esta molécula apresenta o metabolismo hepático como principal via de
eliminação por meio de avaliação com microssomas hepáticos (COSTA et al., 2022).
Por todo o exposto, este estudo visou aplicar modelos de ancoragem molecular
para avaliação das CYPs in silico para que pudessem ser empregados na avaliação do
metabolismo de fase 1 in vitro da CNFD, contribuindo assim com o estudo de suas
propriedades farmacocinéticas, tendo em vista seu potencial farmacológico.

MATERIAIS E MÉTODOS

Obtenção da substância teste
A CNFD, obtida sinteticamente a partir da 2-hidroxi-1,4-naftoquinona conforme
protocolo modificado de Freire e colaboradores (2010), foi fornecida pelos grupos de
pesquisa FITOPHAR e BIOPHAR da Universidade Federal do Amazonas.


Análise dos parâmetros farmacocinéticos
Os parâmetros farmacocinéticos foram calculados utilizando os softwares:
SwissADME®, preADMET® e admetSAR® (DAINA; MICHIELIN; ZOETE, 2017)
para predição da especificidade de CYP e parâmetros farmacocinéticos; SMARTCyp® e
Way2Drug® (RUDIK et al., 2015; RIDDER; WAGENER, 2008) para predição de locais
de metabolismo e possíveis metabólitos.

Triagem virtual por ancoragem molecular
Seleção e preparo dos alvos biológicos
Foram selecionadas as enzimas do Citocromo P450 disponíveis no Banco de
Dados de Proteínas (PDB), em boa resolução (abaixo de 2,5 Å) e, preferencialmente,
cocristalizadas com moléculas inibidoras. As moléculas de água e artefatos de
cristalização não necessários à atividade catalítica foram retiradas da estrutura utilizando
o programa PyMOL®, e o ligante cocristalizado foi separado da estrutura da proteína e
utilizado para localização do sítio ativo.

Preparo do ligante
A CNFD teve sua estrutura desenhada no formato bidimensional e tridimensional
no programa Chemdraw®, onde teve sua estrutura otimizada e a energia conformacional
minimizada pelo método Merck Molecular Force Field (campo de força MMFF94).

Ancoragem molecular
O estudo de ancoragem molecular foi realizado utilizando o software Autodock
Vina® (TROTT; OLSON, 2010). O receptor foi mantido rígido, enquanto que os ligantes
foram flexíveis para girar e explorar as poses mais prováveis. Todas as ligações torcionais
dos ligantes foram liberadas pelo módulo ligante no software AutoDock Tools®. O Grid,
grade que delimita o sítio ativo, foi posicionado na região ativa do receptor, englobando
todos os resíduos de aminoácidos presentes no sítio ativo das enzimas de modo a
proporcionar uma região de busca conformacional adequada para a realização da
ancoragem molecular. Os parâmetros foram salvos e o intervalo de busca entre os pontos
do grid fixados em 1 Å, aplicando-se o algoritmo genético Lamarckiano para a análise
das interações.


A validação da metodologia foi realizada por redocking, onde o desvio de
deslocamento entre o ligante cocristalizado e o mesmo ligante após a ancoragem
molecular foi avaliado.
Os resultados foram visualizados no AutoDock Tools® e as interações foram
avaliadas em termos de energia de afinidade de ligação (Kcal/mol), número de ligações
de hidrogênio e outras interações formadas entre os resíduos do sítio ativo da
macromolécula e o ligante. As imagens 2D e 3D dos resultados moleculares de
acoplamento serão obtidas usando o software Discovery Studio Visualizer 4.0®.

MATERIAIS E MÉTODOS

Predição dos parâmetros farmacocinéticos in silico
A análise dos parâmetros farmacocinéticos da CNFD que foram realizados
utilizando plataformas in silico estão dispostos na Quadro 1 e 2.

```
Quadro 1. Avaliação dos parâmetros farmacocinéticos da CNFD.
```
```
Software
```
```
Parâmetros farmacocinéticos
BBB
(Ccérebro/
Csangue)
```
```
Permeabilidade
Caco- 2
(nm/sec)
```
```
Absorção
intestinal
humana
```
```
Inibidor da
glicoproteína-
P
```
```
Ligação a
proteínas
plasmáticas
SwissADME® Positivo 50,0538 Alta Negativo -
preADMET® Positivo 24,9604 98,11% Negativo 93,
AdmetSAR ® Positivo - 97,71% Negativo -
```
```
Quadro 2. Avaliação dos parâmetros farmacocinéticos de metabolismo da CNFD.
```
```
Software
```
```
Parâmetros farmacocinéticos - Metabolismo
Inibidor de
CYP1A
```
```
Inibidor
CYP2C
```
```
Inibidor
CYP2C
```
```
Inibidor
CYP2D
```
```
Inibidor de
CYP3A
SwissADME® Positivo Positivo Negativo Negativo Negativo
preADMET® - Positivo Positivo Negativo Positivo
AdmetSAR ® Positivo Positivo Positivo Negativo Negativo
```
A partir dos resultados obtidos, em todos os programas analisados, observou-se
que a CNFD apresenta absorção pela barreira hematoencefálica (BHE), o que dependendo
dessa intensidade pode gerar alguns efeitos colaterais como menor biodisponibilidade do


fármaco e toxicidade a nível de sistema nervoso central. No que se refere à classificação
da passagem de moléculas pela BHE, tem-se os seguintes valores: >2,0,entre 0,1 e 2,0 e
<0,1, sendo estes respectivamente denominados como: atravessa livremente, atravessa de
forma moderada e atravessa de forma reduzida ou não atravessa (DOLABELA et al.,
2018). Somente na plataforma preADMET®, pode-se observar um valor de 1,
compatível com esta classificação, indicando que a CNFD pode apresentar passagem
moderada pela BHE.
Ao investigar os parâmetros de absorção foi analisada a permeabilidade cutânea e
em células epiteliais Caco-2. As células Caco-2 são originadas de adenocarcinoma do
intestino grosso humano e ao longo dos anos estas células estão sendo extensivamente
utilizadas em ensaios para avaliação de absorção e permeabilidade de substâncias,
podendo mensurar a capacidade de absorção in vivo (OHTA et al., 2020). Estudos
farmacocinéticos preconizam a seguinte classificação quanto à permeabilidade em células
Caco2: > 70 nm/sec: alta permeabilidade, 4-70 nm/sec: média permeabilidade, > 4nm/sec:
baixa permeabilidade (DOLABELA et al., 2018), assim conforme observado no quadro
1, a CNFD apresentou uma predição de média permeabilidade nas células Caco-2, tanto
no programa preADMET® como no SwissADME®.
Para identificar possíveis candidatos a medicamentos é importante prever sua
absorção intestinal. Os valores obtidos e relação a absorção intestinal são a soma da
biodisponibilidade e absorção avaliadas a partir da razão de excreção ou excreção
cumulativa na urina, bile e fezes (ZHAO et al, 2001). Na análise de predição da absorção
intestinal, utilizou o pH 7,4, para mimetizar as condições in vivo. A partir dos resultados
obtidos, observou-se que a CNFD apresenta alta absorção segundo a escala de Yee
(1997).
Ainda conforme os parâmetros analisados no quadro 1, observou-se que a CNFD
apresenta uma ligação forte em relação às proteínas plasmáticas, apresentando valor
superior a 90%, o que infere que esta molécula por ser mais lipofílica, necessita se ligar
as proteínas plasmáticas para que possa ser transportada. Além disso, quando a ligação à
proteína ocorre fortemente, ela pode diminuir a intensidade máxima de ação de uma dose
única de um fármaco, por diminuir a concentração máxima atingida no receptor,
alterando, assim sua resposta clínica. Visto que o grau de ligação às proteínas plasmáticas
de um fármaco influencia na sua distribuição, ação e eficácia, pois somente o fármaco


livre é o que está disponível para se difundir para os locais extravasculares ou teciduais
onde ocorrerá o efeito farmacológico (TESSEROMATIS; ALEVIZOU, 2008).
Em relação aos parâmetros farmacocinéticos quanto ao metabolismo de fase 1,
que estão dispostos no quadro 2, observou-se que a CNFD apresenta uma predição quanto
a inibição da CYP1A2, 2C9 e 2C19.
Na análise de metabolismo, pode-se observar algumas divergências nas respostas
obtidas, o que pode estar relacionada ao fato de que tais programas utilizam algoritmos
de busca diferentes, além de serem plataformas de banco de dados que comparam a
estrutura analisada versus estruturas de fármacos que possuam sua farmacocinética
totalmente conhecida.
O SwissADME® é um dos programas utilizados em triagem virtual, o qual
apresenta modelos químicos de forma simplista, com propriedades físico-químicas,
farmacocinéticas e apresenta possíveis semelhanças com outros fármacos, além de uma
interpretação fácil e eficiente (DAINA; MICHIELIN, 2017). Já o programa AdmetSAR
® é um website com mais de 210.000 dados experimentais de compostos químicos e 27
modelos computacionais, o programa tem como objetivo de proporcionar informações
químicas e biológicas de uma determinada estrutura ou fármaco em questão e prever as
propriedades farmacocinéticas da molécula investigada (Hongbin Yan, 2019). Os dados
oferecidos pelo AdmetSAR® são reunidos em propriedades, aos quais são classificadas
como “pontuação ADMET”, que prevê a pontuação de cada categoria e as classifica como
“positivo/ benéficos” são para propriedades que dispuseram de pontuações iguais a 1, e
as categorias que foram catalogadas como “negativas/ maléficas”, são as que obtiveram
pontuações iguais a zero (GUAN, 2018).
O preADMET® é um programa que tem a funcionalidade de determinar as
atividades farmacocinéticas e farmacodinâmicas de um determinado fármaco, como a
absorção do intestino, ligação da proteína plasmática e coeficiente de partição do mesmo,
avaliar o metabolismo e toxicidade (CHAGAS, 2020).

Predição dos locais de metabolismo da CNFD in silico
A predição dos possíveis sítios de metabolimo (SOMs, site of metabolismo) é uma
das principais etapas durante o processo de investigação molecular. Ela possibilita a
detecção de possíveis “hot spots” (pontos quentes) onde o metabolismo tem grandes
chances de ocorrer, os quais também variam para cada enzima do complexo CYP450. Da


mesma forma, estes “hot spots” da molécula podem ser modificados para obter um
composto mais estável metabolicamente (RUDIK et al., 2015).
O Way2Drug® é um programa que prevê o local em que ocorre o metabolismo
na estrutura em que se está sendo estudada, essa previsão é baseada na relação estrutura-
local do metabolismo, visto que são analisados os possíveis das isoformas 1A2, 2C9, 2D
e 3A4 do citocromo P450 (FILIMONOV, 2014). A partir da análise da CNFD (figura 1),
foi possível observar os possíveis locais de metabolização que estão descritos no quadro
3.

```
Figura 1. Estrutura química 2D da CNFD com a contagem de carbonos.
```
```
Quadro 3. SOMs da CNFD obtidos no programa Way2Drug®.
Isoformas do
citocromo P450 Número do átomo que ocorre o metabolismo^
```
```
Probabilidade
(%)
```
```
CYP3A4 Átomo 14Átomo 6 70,936,^
```
```
CYP2D6 Átomo 1Átomo 2^ 32,820,^
```
CYP2C19 (^) Átomo 14Átomo 5^ 22,917,^
CYP2C9 Átomo 5Átomo 6^ 19,14,
CYP1A2 Átomo 14Átomo 6 56,91,^
Os resultados obtidos a partir do uso da plataforma Way2Drug® revelaram que
os átomos a molécula CNFD com maior probabilidade de sofrerem o metabolismo são os
átomos localizados na posição 14.


Atualmente existem muitos métodos para a realização de previsão do local do
metabolismo que são baseados em cálculos semi-empíricos dos substratos
(HENNEMANN et al.,2009), os resultados mais precisos devem ser alcançados incluindo
explicitamente a reatividade de cada local em um substrato. Até o momento, os modelos
de reatividade para CYPs foram restritos a cálculos semi-empíricos da estabilidade de
intermediários (JONES et al., 2002). Estudos posteriores mostraram que energia de
ativação mais precisa para CYPs podem ser calculadas realizando cálculos de estado de
transição de teoria funcional de densidade. O SMARTCyp® é um programa baseado na
teoria funcional da densidade que determina as energias de ativação das moléculas em
que estão sendo analisadas e identifica na estrutura o local de metabolismo mais provável
(OLSEN, 2019). Assim, neste método, as energias de ativação das CYPs que reagem com
fragmentos de um ligante são usadas como referência da reatividade de um dado
fragmento (RYDBERG et al., 2010; PIECHOTA et al., 2013).
Os resultados obtidos na análise com o SMARTCyp® estão dispostos no quadro
4 e figura 2.

```
Quadro 4. SOMs da CNFD obtidos no programa SMARTCyp®.
Isoformas do citocromo
P450 Átomo^ Pontuação^ Energia^
```
```
CYP3A4 Átomo 13Átomo 12^ 39,855,7^ 46,262,^
```
```
CYP2D6 Átomo 13Átomo 15^ 59,264,2^ 46,265,^
```
```
CYP2C9 Átomo 15Átomo 13^ 81,987,1^ 65,646,^
```
```
Figura 2. Principais sítios de metabolismo da CNFD obtidos a partir do SMARTCyp®.
Em vermelho o átomo com maior probabilidade, em laranja o segundo e em amarelo o terceiro.
```
CYP3A4 CYP2D6 (^) CYP2C


Os resultados obtidos a partir do uso da plataforma SMARTCyp® e Way2Drug®
indicam que o átomo da molécula CNFD com maior probabilidade de sofrer o
metabolismo para CYP3A4 e 2D6 é o C13, já os locais de média e baixíssima chance de
metabolização foram divergentes conforme o tipo de enzima do complexo enzimático do
citocromo P450.
Os programas SMARTCyp® e Way2Drug® são duas metodologias, gratuitas e
de livre acesso, para a predição de sítios de metabolismo. As divergências observadas
podem ser justificadas devido o SMARTCyp®, em contraste com Way2Drug®, não
depende de dados já existentes na literatura e, por isso, tem uma menor tendenciosidade
nos resultados. Outra vantagem é que esse software prevê o local de metabolismo
diretamente da estrutura 2D de uma molécula, sem exigir cálculo de propriedades
eletrônicas ou geração de estruturas 3D (RYDBERG et al., 2010).

Ancoragem molecular
Para a realização da ancoragem molecular, o grid box foi construído para cada
uma das enzimas de acordo com as dimensões dispostas no Quadro 5, e posteriormente
validada por meio da análise do redocking utilizando o grid box elaborado.

Quadro 5. Validação do método in silico de ancoragem molecular pelo método do
redocking.

Enzima Ligante PDB (^) do Dimensão grid box Energia do Ligante (Kcal/ mol) RMSD (Å)
CYP1A2 BHF 2HI4 8 x 8 x 8 - 14,3 0,
CYP2C9 XI1 5A5I 8 x 14 x 6 - 8,0 1,
CYP2C19 OX1 4GQS 8 x 10 x 6 - 8,8 0,
CYP3A4 PK9 4D75 6 x 8 x 8 - 6,8 0,
CYP2D6 QI9 4WNV 8 x 10 x 8 - 7,9 1,
O acoplamento molecular é um instrumento importante na biologia molecular e
no design de novos fármacos analisados pelo computador, o alvo do acoplamento da
proteína e do ligante é prever o modo de ligação predominante de um ligante com uma


proteína de estrutura tridimensional conhecida. Os métodos de acoplamento pesquisam
espaços de alta dimensão e usam uma função de pontuação que classifica corretamente
os acoplamentos dos candidatos (MORRIS, 2008).
A partir da análise do redocking, pode-se observar que em todos os métodos
desenvolvidos, o valor do desvio entre a posição da molécula cocristalizada e a após o
processo de ancoragem foi inferior a 2 Å, o que confere um alto grau de superposição e
orientação relativa da conformação na estrutura cristalográfica, o que valida as condições
utilizadas para as análises de ancoragem molecular (GRANCHI et al., 2015).
Foi realizado o docking com as 5 enzimas e os valores de energia de afinidade de
ligação com a CNFD estão dispostos no quadro 6 e as interações intermoleculares ligante-
receptor na figura 3.

```
Quadro 6. Energia de interação (Kcal/mol) da CNFD com as enzimas avaliadas.
```
Molécula (^) CYP1A2 CYP2C9 CYP2C19Enzimas^ CYP3A4 CYP2D
CNFD - 11,1 - 8,4 - 8,8 - 7,4 - 9,
Figura 3. Análise das interações da CNFD com CYPs avaliadas: CYP1A2 (A), CYP2C
(B), CYP2C19 (C), CYP2D6 (D) e CYP3A4 (E).
A formação e estabilidade de um complexo ligante-receptor são determinadas
pelas interações eletrostáticas (ligações de hidrogênio, contatos iônicos) e interações
hidrofóbicas contabilizadas por variações de entalpia, bem como fenômenos de
solvatação/dessolvatação e mudanças de liberdade conformacional (BRAVO, 2009).
Essas contribuições levam a uma variação da energia livre que caracteriza a afinidade de


ligação entre o ligante e o alvo, sendo que quanto menor for a energia de ligação, maior
será a afinidade com o receptor (PANTSAR; POSO, 2018).
De acordo com Sansen (2007), a CYP1A2 possui duas principais interações de
hidrogênio, ambas interações aconteceram com aminoácido THR118 e 124, porém, a
interação mais provável de acontecer no aminoácido THR124, no qual, podemos
constatar esta informação com a ligação de hidrogênio realizada entre a CNFD e a
CYP1A2 neste aminoácido, caracterizando uma especificidade e afinidade com o sítio
ativo (figura 3A). O mesmo nível de complementariedade foi observado com a CYP2C9,
onde a CNFD apresentou interação de hidrogênio com o aminoácido ASN204, importante
resíduo na interação de inibição desta enzima (REYNALD et al., 2012).
Nas CYP2C19, CYP2D6 e CYP3A4 não se observou a presença de ligações
específicas como nas outras CYPs analisadas, apresentando somente interações de van
der Waals que permitiram o processo de reconhecimento molecular do fármaco pelo sítio
receptor, uma vez que, normalmente, se caracterizam por interações múltiplas que,
somadas, acarretam contribuições energéticas significativas.

CONCLUSÃO

A partir dos resultados obtidos neste trabalho, pode-se concluir que a CNFD
apresenta uma alta absorção intestinal, bem como apresenta passagem via membrana
hematoencefálica e que se liga fortemente as proteínas plasmáticas conforme s modelos
in silico de utilizados. Além de apresentar uma predição quanto a inibição da CYP1A2,
2C9 e 2C19, bem como apresentou uma complementariedade e especificidade de
interação para a CYP1A2 e 2C9 por meio da análise de ancoragem molecular, bem como
apresenta maior probabilidade de sofrer o metabolismo pela CYP1A2, 3A4 e 2D
segundo os métodos in silico.

REFERÊNCIAS

ALMEIDA, P. D. O. et al. A new synthetic antitumor naphthoquinone induces ROS-
mediated apoptosis with activation of the JNK and p38 signaling pathways. Chemico-
Biological Interactions, v. 30, n. 343, 2021. https://doi.org/10.1016/j.cbi.2021.

ANDRADE, E. L. et al. Non-clinical studies in the process of new drug development -
Part II: Good laboratory practice, metabolism, pharmacokinetics, safety and dose
translation to clinical studies. Brazilian Journal of Medical and Biological Research,


v. 49, n. 12, 12 dez. 2016. https://doi.org/10.1590/1414-431X

BANERJEE, P. et al. SuperCYPsPred-a web server for the prediction of cytochrome
activity. Nucleic acids research, v. 48, n. W1, p. W580–W585, 2020.
https://doi.org/10.1093/nar/gkaa

CHAGAS, F. P. DE A. Computational analysis of eugenol inhibitory activity in
lipoxygenase and cyclooxygenase pathways. Scientific Reports, v. 10, n. 1, p. 16204,

2020. https://doi.org/10.1038/s41598- 020 - 73203 - z

CHEN, J. et al. Drug discovery and drug marketing with the critical roles of modern
administration. American Journal of Translational Research, v. 10, n. 12, p. 4302–
4312, 2018. https://pubmed.ncbi.nlm.nih.gov/30662672/

CHENG, F. et al. admetSAR: a comprehensive source and free tool for assessment of
chemical ADMET properties. Journal of Chemical Information and Modeling, v. 52,
n. 11, p. 3099-3105, 2012. https://doi.org/10.1021/ci300367a

COSTA, E. M. A. et al. CYP450 Metabolism of a Semisynthetic Naphthoquinone, an
Anticancer Drug Candidate, by Human Liver Microsomes. Journal of the Brazilian
Chemical Society, v. 33, n. 10, 2022. https://doi.org/10.21577/0103-5053.

DAINA, A.; MICHIELIN, O.; ZOETE, V. SwissADME: a free web tool to evaluate
pharmacokinetics, drug-likeness and medicinal chemistry friendliness of small
molecules. Scienific Reports, v. 3, n.7, p. 42717, 2017.
https://doi.org/10.1038/srep

DOLABELLA, M. F. et al. Estudo in silico das atividades de triterpenos e iridoides
isolados de Himatanthus articulatus (Vahl) Woodson. Revista Fitos, v. 12, n. 3, 2018.
[http://revistafitos.far.fiocruz.br/index.php/revista-fitos/article/view/](http://revistafitos.far.fiocruz.br/index.php/revista-fitos/article/view/)

DU, X. et al. Insights into Protein–Ligand Interactions: Mechanisms, Models, and
Methods. International Journal of Molecular Sciences, v. 17, n. 2, 2016.
https://doi.org/10.3390/ijms

FILIMONOV, D. A. et al. Computer-aided estimation of biological activity profiles of
drug-like compounds taking into account their metabolism in human body.
International Journal of Molecular Sciences, v. 21, n. 20, 2020.
https://doi.org/10.3390/ijms

FREIRE, C. P. V. et al. Synthesis and biological evaluation of substituted α- and β-2,3-
dihydrofuran naphthoquinones as potent anticandidal agents. MedChemComm, v. 1, n.
3, p. 229, 2010. https://doi.org/10.1039/C0MD00074D

GUAN, L. et al. ADMET-score – a comprehensive scoring function for evaluation of
chemical drug-likeness. Medchemcomm, v. 10, n. 1, p. 148-157, 2019.
https://doi.org/10.1039%2Fc8md00472b


HENNEMANN, M. et al. CypScore: Quantitative prediction of reactivity for
cytochromes P450 based on semi-empirical molecular orbital theory. ChemMedChem,
v.4, n. 4, p. 657-669, 2009. https://doi.org/10.1002/cmdc.

ISSA, N. T. et al. Drug Metabolism in Preclinical Drug Development: A Survey of the
Discovery Process, Toxicology, and Computational Tools. Current Drug Metabolism,
v. 18, n. 6, p. 556, 2017. https://doi.org/10.2174%2F

JONES, J. P. et al. Computational models for cytochrome P450: a predictive electronic
model for aromatic oxidation and hydrogen atom abstraction. Drug Metabolism &
Disposition, v. 30, n. 1, p. 7-12, 2002. https://doi.org/10.1124/dmd.30.1.

JUVONEN, R. O. et al. Substrate Selectivity of Coumarin Derivatives by Human CYP
Enzymes: In Vitro Enzyme Kinetics and In Silico Modeling. ACS Omega, v. 6, n. 17,
p. 11286-11296, 2021. https://doi.org/10.1021/acsomega.1c

MAIA, W. M. N. et al. Antidepressant activity of rose oxide essential oil: possible
involvement of serotonergic transmission. Heliyon, v. 7, n. 4, 2021.
https://doi.org/10.1016%2Fj.heliyon.2021.e

MOHS, R. C.; GREIG, N. H. Drug discovery and development: Role of basic biological
research. **Alzheimer’s and De** mentia: Translational Research and Clinical
Interventions, v. 3, n. 4, p. 651-657, 2017.
https://doi.org/10.1016%2Fj.trci.2017.10.

NEMBRI, S. et al. In silico prediction of cytochrome P450-drug interaction: QSARs for
CYP3A4 and CYP2C9. International Journal of Molecular Sciences, v. 6, n. 17, p.
914, 2016. https://doi.org/10.3390/ijms

OLSEN, L. et al. SMARTCyp 3.0: Enhanced Cytochrome P450 Metabolism Site
Prediction Server. Bioinformatics, v. 35, n. 17, p. 3174-3175, 2019.
https://doi.org/10.1093/bioinformatics/btz

PANTALEÃO, S. Q. et al. Recent Advances in the Prediction of Pharmacokinetics
Properties in Drug Design Studies: A Review. ChemMedChem, v. 17, n. 1, 2022.
https://doi.org/10.1002/cmdc.

PANTSAR, T.; POSO, A. Binding affinity via docking: fact and fiction. Molecules, v.
23, n. 8, 2018. https://doi.org/10.3390/molecules

PARIKH, S. J. et al. Structure of Cytochrome P450 2C9*2 in Complex with Losartan:
Insights into the Effect of Genetic Polymorphism. Molecular Pharmacology, v. 98, n.
5, p. 529-539, 2020. https://doi.org/10.1124/molpharm.120.

PINZI, L.; RASTELLI, G. Molecular docking: shifting paradigms in drug discovery.
International Journal of Molecular Sciences, v. 20, n. 18, p. 4331, 2019.
https://doi.org/10.3390/ijms

PIRES, C. L. et al. Re-Use of Caco-2 Monolayers in Permeability Assays-Validation
Regarding Cell Monolayer Integrity. Pharmaceutics, v. 13, n. 10, p. 1563, 2021.


https://doi.org/10.3390%2Fpharmaceutics

POTEGA, A. Glutathione-Mediated Conjugation of Anticancer Drugs: An Overview of
Reaction Mechanisms and Biological Significance for Drug Detoxification and
Bioactivation. Molecules, v. 27, n. 16, 2022.
https://doi.org/10.3390/molecules
RYDBERG, P. et al. SMARTCyp: A 2D Method for prediction of Cytochrome P450-
mediated drug metabolism. ACS Medicinal Chemistry Letters, v. 1, n. 3, p. 96-100,

2010. https://doi.org/10.1021%2Fml100016x

RUDIK, A. et al. SOMP: Web server for in silico prediction of sites of metabolism for
drug-like compounds. Bioinformatics, v. 31, n. 12, p. 2046–2048, 2015.
https://doi.org/10.1093/bioinformatics/btv

SANSEN, S. et al. Adaptations for the Oxidation of Polycyclic Aromatic Hydrocarbons
Exhibited by the Structure of Human P450 1A2. Journal of Biological Chemistry, v.
282, n. 19, p. 14348-14355, 2007. https://doi.org/10.1074/jbc.M

SHIVANIKA, C. et al. Molecular docking, validation, dynamics simulations, and
pharmacokinetic prediction of natural compounds against the SARS-CoV-2 main-
protease. Journal of Biomolecular Structure and Dynamics, p. 1-27, 2020.
https://doi.org/10.1080%2F07391102.2020.

SUN, D. et al. Why 90% of clinical drug development fails and how to improve it?
Acta Pharmaceutica Sinica B, v. 12, n. 7, p. 3049-3062, 2022.
https://doi.org/10.1016/j.apsb.2022.02.

TESSEROMATIS, C.; ALEVIZOU, A. The role of the protein-binding on the mode of
drug action as well the interactions with other drugs. European Journal of Drug
Metabolism and Pharmacokinetics, v. 33, n. 4, p. 225-230, 2008.
https://doi.org/10.1007/bf

TROTT, O.; OLSON, A. J. AutoDock Vina: improving the speed and accuracy of
docking with a new scoring function, efficient optimization, and multithreading.
Journal of computational chemistry, v. 31, n. 2, p. 455–461, 2010.
https://doi.org/10.1002%2Fjcc.

VAVOUGIOS, G. D. et al. Novel candidate genes of the PARK7 interactome as
mediators of apoptosis and acetylation in multiple sclerosis: An in silico analysis.
Multiple Sclerosis and Related Disorders, v. 18, p. 8-14, 2018.
https://doi.org/10.1016/j.msard.2017.10.

YEE, S. In vitro permeability across Caco-2 cells (colonic) can predict in vivo (small
intestinal) absorption of man-fact or myth. Pharmaceutical Research, v. 14, n. 6, p.
763 - 766, 1997. https://doi.org/10.1023/a:

WÓJCIKOWSKI, J. et al. In vitro inhibition of human cytochrome P450 enzymes by
the novel atypical antipsychotic drug asenapine: a prediction of possible drug–drug
interactions. Pharmacological Reports, v. 72, n. 3, p. 612–621, 2020.
https://doi.org/10.1007/s43440- 020 - 00089 - z


ZHAO, Y. H. et al. Evaluation of human intestinal absorption data and subsequent
derivation of a quantitative structure-activity relationship (QSAR) with the Abraham
descriptors. Journal of Pharmaceutical Sciences, v. 90, n. 6, p. 749-784, 2001.
https://doi.org/10.1002/jps.

ZHANG, B. et al. Molecular docking-based computational platform for high-throughput
virtual screening. CCF Transactions on High Performance Computing, v. 4, p. 63-
74, 2022. https://doi.org/10.1007/s42514- 021 - 00086 - 5


