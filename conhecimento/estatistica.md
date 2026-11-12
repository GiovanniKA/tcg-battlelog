# Estatística aplicada ao Pokémon TCG

Atualizado em 2026-11-12. Base de conhecimento para os analistas do tcghelper.

Este arquivo dá as **fórmulas e as contas prontas** que os analistas precisam: abertura, chance de ter uma carta até um turno, inferência sobre a lista do oponente, tamanho de amostra, moedas e quando um sinal justifica mudar a lista. O raciocínio de decisão que usa esses números está em `teoria-de-jogo.md`. A tabela de chance de prize está em `fundamentos.md` §2.4 e não é repetida aqui.

**Reprodutibilidade.** Toda conta foi feita com `python3` (biblioteca padrão: `math.comb`, `statistics.NormalDist`) e, nos casos com buscas e mulligan, com simulação de Monte Carlo de 200.000 mãos. A hipergeométrica simples pode ser conferida no app:

```
python3 -m tcghelper chance N K n
# N = cartas no deck, K = cópias que servem, n = cartas vistas
# exemplo: python3 -m tcghelper chance 60 4 8  ->  Pelo menos 1: 44.5%
```

**Lista usada nos exemplos:** `decks/kangaskhan-crustle.txt`. São 60 cartas com **8 Básicos** (4 Mega Kangaskhan ex, 3 Dwebble, 1 Azurill), 3 Crustle, 12 Energias, 17 Apoiadores (4 Lillie's, 4 Boss's Orders, 4 Petrel, 2 Hilda, 1 Eri, 1 Xerosic, 1 Zinnia's Trust), 3 Pokégear 3.0, 1 Buddy-Buddy Poffin e 1 Ultra Ball.

## Fontes

- **E1** [B] Patrick Roberts (TheMathTCG), "The Probabilities Behind the Opening Hand", SixPrizes, 13/01/2013. Tabela de mulligan por número de Básicos. https://sixprizes.com/2013/01/13/themathtcg-the-probabilities-behind/
- **E2** [B] JustInBasil, "Appendix IV: Some Deck Math" (sem data). Tabelas de mulligan e de compra do topo. https://justinbasil.com/guide/appendix4
- **E3** [B] Frank Karsten, "How Many Lands Do You Need to Consistently Hit Your Land Drops?", ChannelFireball, cerca de maio de 2017. Só consegui ler uma cópia em PDF com texto parcial: https://www.orkerhulen.dk/onewebmedia/How%20Many%20Lands%20Do%20You%20Need%20to%20Consistently%20Hit%20Your%20Land%20Drops.pdf. Também a série "How Many Sources Do You Need to Consistently Cast Your Spells?" (atualizada em 2022), resumida em https://magic.wizards.com/en/news/feature/cc-problem-2017-01-12. A ideia central: escolher a contagem de cartas para atingir uma **meta de consistência** (cerca de 90%) num turno definido, usando hipergeométrica e simulação.
- **E4** [B] Allen Wu, "Using Hypergeometric Distribution to Improve Your Decisions", Hareruya, 07/01/2019. https://article.hareruyamtg.com/article/18357/?lang=en
- **E5** [B] Allen Wu, "Using Monte Carlo Simulation to Improve Your Manabases", Hareruya, 17/10/2018. Quando a hipergeométrica simples não basta, simule e valide contra a conta exata. https://article.hareruyamtg.com/article/article_en_405/?lang=en
- **E6** [B] Ross Merriam, "The Role of Math in Magic", StarCityGames, 06/12/2017. Escolher hipóteses simples e checar várias perguntas. https://articles.starcitygames.com/articles/the-role-of-math-in-magic/
- **E7** [B] Robert Lee, "Trade Secrets", MTG Arena Zone, 18/06/2021. Exemplo de amostra pequena: três jogos sem terreno não justificam mudar a lista. https://mtgazone.com/required-reading-the-secrets-to-pros-success/
- **E8** [C] "CI?! What is a Confidence Interval?", explicação comunitária de intervalos para win rate de decks. https://llorr-stats.netlify.app/analysis/ci · Discussão do 17Lands sobre esconder win rate com menos de 200 jogos e usar média bayesiana: https://github.com/bstaple1/MTGA_Draft_17Lands/issues/5
- **E9** [A] Referências matemáticas: distribuição hipergeométrica https://en.wikipedia.org/wiki/Hypergeometric_distribution · intervalo de Wilson https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval#Wilson_score_interval · teorema de Bayes https://en.wikipedia.org/wiki/Bayes%27_theorem · distribuição geométrica https://en.wikipedia.org/wiki/Geometric_distribution · poder estatístico https://en.wikipedia.org/wiki/Power_(statistics)
- **Projeto:** `regras.md` (R), `fundamentos.md` (F), `teoria-de-jogo.md` (TJ), `decks/mega-kangaskhan-crustle.md` (D), `cartas/*.md` para o texto das cartas.

---

## 1. Hipergeométrica: a ferramenta básica

### Fórmula
Num deck de **N** cartas com **K** cartas que servem, a chance de ver **exatamente i** delas em **n** cartas é:

```
P(X = i) = C(K, i) · C(N − K, n − i) / C(N, n)
```

`C(a, b)` é o número de combinações ("a escolhe b").

- **Pelo menos 1** (o caso mais comum) usa o complemento:
  `P(X ≥ 1) = 1 − C(N − K, n) / C(N, n)`
- **Pelo menos k:** some `P(X = i)` de i = k até K. Ou faça `1 − P(X ≤ k − 1)`.
- **Duas cartas diferentes ao mesmo tempo** (A e B): use inclusão-exclusão:
  `P(A e B) = 1 − P(sem A) − P(sem B) + P(sem A e sem B)`

### Por que não é "cópias / deck × compras"
A conta ingênua `4/60 × 8 = 53%` está errada porque ignora que as compras são **sem reposição** e que duas cópias podem vir juntas. A conta certa dá **44,5%**. O erro cresce com mais compras: a conta ingênua passa de 100% com 15 compras.

### Quando a hipergeométrica simples não basta
Ela supõe que você só compra. Na prática há **mulligan, buscas e cartas que olham o topo**. Nesses casos, simule (E5): embaralhe muitas vezes, aplique as regras e conte. Valide a simulação comparando um caso simples com a conta exata. Isso foi feito aqui: a simulação reproduz os 28% de "pelo menos 1 Crustle nos prizes" de F §2.4.

## 2. Abertura: Básico e mulligan

### Chance de mulligan
Mulligan acontece quando a mão de 7 não tem nenhum Básico (R §2):

```
P(mulligan) = C(60 − B, 7) / C(60, 7)        B = número de Básicos
```

| Básicos | P(mulligan) | Mulligans esperados por partida | P(2 ou mais seguidos) |
|---|---|---|---|
| 7 | 39,9% | 0,66 | 15,9% |
| **8 (lista do projeto)** | **34,6%** | **0,53** | **12,0%** |
| 9 | 30,0% | 0,43 | 9,0% |
| 10 | 25,9% | 0,35 | 6,7% |

- Os números conferem com E1 (7 Básicos: 60,09% de mão sem mulligan) e E2.
- **Mulligans esperados** = p / (1 − p), porque o número de mulligans segue uma distribuição geométrica.
- **O Azurill da lista** sobe de 7 para 8 Básicos e corta o mulligan de 39,9% para 34,6%, ou **5,3 pontos**. Em mulligans esperados, cai de 0,66 para 0,53 por partida: cerca de 1 mulligan a menos a cada 7 ou 8 partidas. É parte do motivo de ele aparecer em várias listas do Delta Reign (D §2b). O custo é ser um 1-prizer fácil.
- **O mulligan custa pouco ao próprio jogador, mas dá cartas ao oponente:** ele pode comprar 1 carta extra por mulligan a mais (R §2).

### O que vem na mão (dado que não houve mulligan)
"Dado que não houve mulligan" significa dividir pela chance de ter Básico (65,4%):

| Evento na mão de 7 | Sem condição | Dado que tem Básico |
|---|---|---|
| Pelo menos 1 Mega Kangaskhan ex | 40,0% | **61,1%** |
| Pelo menos 1 Dwebble | 31,5% | **48,3%** |
| Kangaskhan **e** Dwebble | 11,4% | **17,5%** |
| 2 ou mais Básicos | 23,2% | **35,5%** |

**Leitura:** a mão ideal descrita em D §3 (Kangaskhan e Dwebble) vem em menos de 1 a cada 5 partidas. O deck precisa funcionar a partir de mãos com só um dos dois. Por isso as buscas importam (§3.3).

### Efeito do mulligan nas outras cartas
Condicionar a mão a ter Básico reduz um pouco a chance das cartas **não Básicas**: elas competem pelos mesmos 7 lugares.
- **Exemplo:** chance de ter Boss's Orders nas 8 primeiras cartas (mão + compra do turno 1).
  - Hipergeométrica pura: 44,5%.
  - Simulação com mulligan: **42,1%**.
- A diferença é pequena (2–3 pontos). Para conta de mesa, a hipergeométrica pura serve. Para afirmar números num relatório, diga qual das duas foi usada.

## 3. Chance de ter uma carta até o turno T

### 3.1 Quantas cartas você vê
- **Os dois jogadores compram no turno 1**, inclusive quem joga primeiro (R §3).
- Até o **seu** turno T, você viu **7 + T** cartas, jogando primeiro ou segundo.
- **Somam-se:** Run Errand (+2 por turno com o Kangaskhan no Ativo), Apoiadores de compra (Lillie's Determination embaralha a mão e compra 6, ou 8 com 6 prizes) e buscas.
- **A diferença entre ir primeiro e segundo não está nas compras.** Está em quem age antes, e em quem pode atacar e jogar Apoiador no turno 1 (R §3).

### 3.2 Tabela de referência (60 cartas, só compras)
| Cartas vistas | Situação típica | Boss's Orders (4) | Carta de 1 cópia | Energia (12), ≥ 1 | Energia (12), ≥ 2 |
|---|---|---|---|---|---|
| 8 | Turno 1 | 44,5% | 13,3% | 85,3% | 50,7% |
| 10 | Turno 3 | 52,8% | 16,7% | 91,3% | 64,6% |
| 12 | Turno 1 com Run Errand + 2 turnos | 60,1% | 20,0% | 95,0% | 75,6% |
| 14 | Turno 3 com 2 Run Errand | 66,5% | 23,3% | 97,2% | 83,9% |
| 16 | Turno 3 com 3 Run Errand | 72,2% | 26,7% | 98,5% | 89,7% |

**Atalho para 1 cópia:** a chance de ver uma carta de 1 cópia em n cartas é exatamente **n / 60**.

**A meta de consistência de Karsten (E3) aplicada:** a pergunta "quantas cópias preciso para ter X no turno T com 90%?" se responde com esta tabela. Com 12 Energias, a chance de ter pelo menos 1 Energia no turno 1 é 85%. Ter 2 Energias no turno 3 sem Run Errand fica em 65%. Por isso o deck depende de buscas de Energia (Hilda, Azurill).

### 3.3 Com buscas e prizes (simulação)
**Pergunta:** indo em segundo, qual a chance de ter, no turno 1, um Dwebble acessível **e** uma Energia na mão?
- "Acessível" conta: Dwebble na mão, Buddy-Buddy Poffin (busca Básicos de 70 HP ou menos, como o Dwebble), Petrel (busca o Poffin) ou Ultra Ball.
- Simulação: mulligan até ter Básico, separa 6 prizes, compra 1. São 200.000 mãos.

| Evento (8 cartas, dado que não houve mulligan) | Chance |
|---|---|
| Dwebble na mão | 51,3% |
| Dwebble acessível (mão + buscas) | **79,5%** |
| Pelo menos 1 Energia | 83,0% |
| Dwebble na mão **e** Energia | 41,9% |
| Dwebble acessível **e** Energia | **64,8%** |

**Leitura:** as 6 buscas (1 Poffin, 4 Petrel, 1 Ultra Ball) acrescentam **28 pontos** à chance de ter o Dwebble. Esse é o valor real delas na abertura. Ressalva: o Poffin põe o Dwebble no Banco, e a Ascension precisa do Dwebble no Ativo (D §3). Então "acessível" não quer dizer "Ascension no turno 1".

### 3.4 Prizes: quando importam e quando não
- **Antes de você ver os prizes, eles não mudam a chance de comprar uma carta.** Os prizes são 6 cartas aleatórias, como as próximas compras. A chance de uma carta de 1 cópia estar nas suas próximas n compras continua n / 60.
  - Exemplo: a simulação dá a mesma chance de Boss's Orders com ou sem prizes separados.
- **O que os prizes mudam:**
  1. **O teto.** Uma carta nos prizes não sai até você pegar aquele prize. Em jogo longo, isso pesa.
  2. **A chance condicional.** Se a carta de 1 cópia não está na sua mão de 7, a chance de ela estar nos prizes é 6/53 = **11,3%**, um pouco acima dos 10% sem condição.
  3. **Depois da primeira busca, você sabe.** Aí o deck tem um tamanho e um conteúdo conhecidos, e a conta passa a ser exata (F §2.4).
- **Todas as cópias nos prizes:** para os 3 Dwebble, a chance é de 0,06%. A simulação dá 0,04%, dentro do ruído.

### 3.5 Contagem de outs no meio do jogo
Depois da primeira busca, use o deck **real**: N = cartas restantes no deck, K = cópias que restam no deck (fora mão, descarte e prizes conhecidos).

**Exemplo:** 30 cartas no deck, 2 Boss's Orders restantes.
| Cartas vistas | Como | Chance de ≥ 1 Boss |
|---|---|---|
| 1 | Só a compra do turno | 6,7% |
| 3 | Compra + Run Errand | 19,3% |
| 3 + Pokégear (7 de 27) | Compra + Run Errand, depois Pokégear se não veio | **56,3%** |

Cálculo da última linha: `P = P(3 compras) + (1 − P(3 compras)) × P(Pokégear acha Boss em 7 de 27)`
= 0,193 + 0,807 × 0,451 = 0,563.

**Pokégear em geral:** ela acha **algum** Apoiador com 95,5% (15 Apoiadores em 45 cartas) ou 67,7% (4 em 30). Ela acha um Apoiador **específico** com chance bem menor. Separe as duas perguntas.

## 4. Inferência bayesiana sobre a lista do oponente

### Fórmula
```
P(H | E) = P(E | H) · P(H) / P(E)
P(E) = soma, sobre todas as hipóteses H', de P(E | H') · P(H')
```
- **H:** a hipótese (o arquétipo, o número de cópias, "ele tem Boss na mão").
- **E:** a evidência (a carta vista, a jogada que ele não fez).
- **P(H):** o **prior**, o que você acreditava antes. Vem do meta: taxa de uso do arquétipo e médias de cópias nas listas da Limitless.
- **P(E | H):** a **verossimilhança**, a chance de ver aquela evidência se a hipótese fosse verdadeira.

### 4.1 Qual é o arquétipo
**Números ilustrativos:** o meta tem 30% de Dragapult, 15% de Gardevoir e 55% de outros. O oponente abre com Dreepy no Ativo.
- P(Dreepy visível no turno 1 | Dragapult) ≈ 0,80. Ilustrativo: Dragapult roda 4 Dreepy e busca com Poffin.
- P(Dreepy | Gardevoir) = 0.
- P(Dreepy | outros) ≈ 0,03. Por exemplo, um deck menos comum que também use Dreepy.

Resultado: P(Dragapult | Dreepy) = 0,30 × 0,80 / (0,30 × 0,80 + 0,55 × 0,03) = **93,6%**.

**Lição:** uma carta "assinatura" identifica o arquétipo quase sozinha. Uma carta genérica (Boss's Orders, Ultra Ball) quase não informa.

### 4.2 Quantas cópias ele joga
**Pergunta:** quantas cópias de uma carta técnica (por exemplo, um Pokémon de 1 prize que causa dano ao Crustle) o oponente roda?
- **Prior ilustrativo** a partir das listas: 0 cópias 10%, 1 cópia 30%, 2 cópias 40%, 3 cópias 15%, 4 cópias 5%.
- **Evidência:** ele viu n cartas **compradas ao acaso** e nenhuma era essa.
- **Verossimilhança:** P(0 em n | c cópias) = C(60 − c, n) / C(60, n).

| Cartas vistas sem a carta | P(0) | P(1) | P(2) | P(3) | P(4) | Média de cópias |
|---|---|---|---|---|---|---|
| 0 (prior) | 10% | 30% | 40% | 15% | 5% | 1,75 |
| 10 | 13,6% | 34,0% | 37,6% | 11,7% | 3,2% | 1,57 |
| 20 | 18,9% | 37,8% | 33,3% | 8,2% | 1,8% | 1,36 |
| 30 | 27,1% | 40,7% | 26,6% | 4,8% | 0,8% | 1,11 |

**Leitura:** não ver a carta em 30 cartas **reduz** a estimativa, mas **não elimina**. Ainda há 73% de chance de ele ter pelo menos 1 cópia. Ausência de evidência é evidência fraca quando a carta tem poucas cópias.

**Cuidado com o viés de seleção.** Só conte cartas que ele **comprou ao acaso**. Cartas que ele **buscou** (Ultra Ball, Poffin, Petrel) foram escolhidas, e o fato de ele buscar outra coisa diz algo diferente: talvez a carta-alvo esteja nos prizes ou ele não precise dela agora. Na prática, como você não vê a mão dele, conte "cartas que ele já pôs em jogo ou no descarte e que vieram de compra". É uma aproximação grosseira. Use para dar a ordem de grandeza, não um número exato.

### 4.3 O que significa ele NÃO ter jogado Boss's Orders
Esta é a conta de TJ §9.
- **Prior:** 2 Boss's Orders entre as 35 cartas que você não viu (mão + deck + prizes). A mão dele tem 6 cartas. P(tem ≥ 1 Boss na mão) = hipergeométrica(35, 2, 6) = **31,8%**.
- **Evidência:** havia um nocaute com Boss que valia muito e ele não jogou.
- **Verossimilhança:** se tem Boss, a chance de não jogar é a taxa de "erro ou guardar", chamada m. Se não tem, a chance de não jogar é 1.

`P(tem | não jogou) = 0,318 × m / (0,318 × m + 0,682)`

| m (chance de segurar o Boss tendo) | P(tem Boss) depois |
|---|---|
| 5% (jogador forte, jogada óbvia) | **2,3%** |
| 15% | **6,5%** |
| 30% (jogador fraco ou jogada discutível) | **12,3%** |

**Leitura:** quanto mais óbvia era a jogada, mais forte a inferência. Se a jogada era discutível (ele tinha motivo para guardar, como em S2 e S10), m sobe e a inferência enfraquece.

**Atualize depois:** se ele comprar 6 cartas com Lillie's Determination no turno seguinte, a mão é nova. Refaça o prior com o deck atual, sem herdar a conclusão antiga (TJ §9).

## 5. Amostra pequena: o que os seus números dizem e o que não dizem

### 5.1 Intervalo de confiança do win rate
Use o **intervalo de Wilson** (E9). Ele funciona melhor que o "p ± 1,96·√(p(1−p)/n)" com amostras pequenas e win rates longe de 50%:

```
p̂ = vitórias / n,  z = 1,96 (95%)
centro = (p̂ + z²/(2n)) / (1 + z²/n)
meia-largura = z · √( p̂(1−p̂)/n + z²/(4n²) ) / (1 + z²/n)
```

| Registro | Win rate observado | Intervalo de 95% (Wilson) | Largura |
|---|---|---|---|
| 5–3 (8 partidas) | 62,5% | **30,6% a 86,3%** | 56 pontos |
| 6–2 (8 partidas) | 75,0% | **40,9% a 92,9%** | 52 pontos |
| 12–8 (20 partidas) | 60,0% | **38,7% a 78,1%** | 39 pontos |
| 30–20 (50 partidas) | 60,0% | **46,2% a 72,4%** | 26 pontos |
| 60–40 (100 partidas) | 60,0% | **50,2% a 69,1%** | 19 pontos |

**Leitura:**
- **Com 8 partidas, você não sabe quase nada.** Um 6–2 é compatível com um deck que vence 41% das vezes.
- **Com 20,** ainda não dá para dizer se o deck está acima de 50%.
- **Com 50,** um 60% começa a sugerir vantagem, mas o intervalo ainda inclui 50%.
- **Só perto de 100 partidas** um 60% observado exclui o empate técnico, por pouco.
- A margem cai com a **raiz quadrada** de n: para cortar a margem pela metade, são necessárias 4 vezes mais partidas (E8).

### 5.2 Média bayesiana (encolhimento)
Uma alternativa ao intervalo é **puxar a estimativa para 50%** com um prior. É o que o 17Lands discute para cartas com poucos jogos (E8).
- Com prior Beta(10, 10), que equivale a "20 partidas imaginárias, metade vencidas":
  `estimativa = (vitórias + 10) / (partidas + 20)`
- **Resultados:**
  - 5–3 → 53,6%.
  - 12–8 → 55,0%.
  - 30–20 → 57,1%.
- **Uso:** para **comparar** versões de deck ou matchups no app. Reportar 53,6% em vez de 62,5% evita conclusões exageradas com amostra pequena.

### 5.3 Quantas partidas para detectar uma diferença de 10 pontos
Critério usual: 95% de confiança (α = 0,05, bilateral) e 80% de poder.

| Pergunta | Partidas necessárias |
|---|---|
| "O meu deck vence mais que 50%?" Verdade de 60% contra 50% fixo | **≈ 194** |
| "A versão B (60%) é melhor que a versão A (50%)?" | **≈ 387 por versão** (≈ 774 no total) |
| Medir o win rate com margem de ±10 pontos | ≈ 96 |
| Medir o win rate com margem de ±5 pontos | ≈ 384 |

Fórmulas (aproximação normal):

```
uma amostra:   n = [ z_α/2·√(p0(1−p0)) + z_β·√(p1(1−p1)) ]² / (p1 − p0)²
duas amostras: n = [ z_α/2·√(2·p̄(1−p̄)) + z_β·√(p0(1−p0) + p1(1−p1)) ]² / (p1 − p0)²   (por grupo)
margem m:      n = (z_α/2 · 0,5 / m)²
z_α/2 = 1,96 ; z_β = 0,84 ; p̄ = (p0 + p1)/2
```

**Poder com amostras reais.** Suponha que o deck realmente vença 60%. A chance de um teste a 95% detectar que ele está acima de 50% é:
- 8%, com 8 partidas;
- 14%, com 20 partidas;
- 29%, com 50 partidas;
- 52%, com 100 partidas;
- 80%, com 194 partidas.

**Consequência prática:** um jogador sozinho, com algumas dezenas de partidas por versão, **não consegue medir** diferenças de 10 pontos pelo win rate. Ele precisa de outros sinais: frequência de eventos dentro da partida (§5.4), dados de torneio da Limitless (milhares de partidas, D §1) e raciocínio sobre a carta.

### 5.4 "0 jogadas em 7 partidas" de uma carta de 1 cópia
A pergunta certa é: **se a carta fosse boa, com que frequência ela seria jogada?**

**Passo 1: chance de ver a carta numa partida.** Com n cartas vistas por partida, a chance de ver uma carta de 1 cópia é n / 60.
| Cartas vistas na partida | P(ver a carta de 1 cópia) |
|---|---|
| 15 | 25% |
| 20 | 33% |
| 25 | 42% |

Buscas aumentam isso. A Petrel busca qualquer Treinador, então uma carta de Treinador de 1 cópia é mais acessível que um Pokémon de 1 cópia.

**Passo 2: chance de jogar quando vê.** Uma carta situacional, como a Zinnia's Trust, só é jogada quando a situação aparece. Se a situação aparece em metade das partidas em que a carta é vista, a chance por partida fica em torno de 1/3 × 1/2 = **1/6**.

**Passo 3: chance de 0 jogadas em k partidas.** A fórmula é `(1 − p)^k`, com p = chance de jogar a carta numa partida.

| p por partida | 0 jogadas em 7 | 0 jogadas em 15 | Partidas para "0 jogadas" ficar abaixo de 5% |
|---|---|---|---|
| 1/3 | 5,9% | 0,2% | 8 |
| 1/4 | 13,3% | 1,3% | 11 |
| **1/6** | **27,9%** | **6,5%** | **17** |
| 1/8 | 39,3% | 13,5% | 23 |

**Leitura:**
- Para uma carta situacional de 1 cópia (p ≈ 1/6), **0 jogadas em 7 partidas acontece 28% das vezes mesmo que a carta seja boa.** É ruído.
- Com 15 partidas, cai para 6,5%. Isso é suspeito, mas ainda não conclusivo. `fundamentos.md` §6 trata 15 partidas como evidência. A conta mostra que isso vale para cartas vistas com frequência (p ≥ 1/4), e só **no limite** para cartas situacionais.
- **"Não foi jogada" é diferente de "não fez falta".** Antes de cortar, olhe as partidas em que a carta **estava na mão** e não foi usada (sinal de que é fraca) e as partidas em que a situação apareceu e a carta **não estava** (sinal de que faz falta).

### 5.5 Dois cuidados que valem para tudo
- **Comparações múltiplas.** Se você testar 20 cartas ao mesmo tempo, em média 1 vai parecer "significativa" a 5% por puro acaso. Desconfie da carta que "se destaca" num relatório que olhou todas.
- **Amostras não são independentes do jogador.** O jogador melhora com o tempo, o meta muda com novas coleções (o Delta Reign saiu em 06/11/2026, D) e a escada do Ranked muda os oponentes. Compare versões de deck jogadas no **mesmo período** sempre que possível.

## 6. Variância de moedas: Rapid-Fire Combo

### Distribuição
O Rapid-Fire Combo causa 200 + 50 por cara, jogando moedas até sair coroa (`cartas/Mega Kangaskhan ex.md`). O número de caras H segue uma **distribuição geométrica** com p = 1/2:

```
P(H = k) = (1/2)^(k+1)
P(H ≥ k) = (1/2)^k
E[H] = 1   →   dano médio = 250
Var[H] = 2  →   desvio-padrão do dano ≈ 71
```

| Caras | Dano | P(exatamente) | P(pelo menos esse dano) |
|---|---|---|---|
| 0 | 200 | 50,0% | 100% |
| 1 | 250 | 25,0% | 50,0% |
| 2 | 300 | 12,5% | 25,0% |
| 3 | 350 | 6,25% | 12,5% |
| 4 | 400 | 3,1% | 6,25% |
| 5 | 450 | 1,6% | 3,1% |

**Regra de bolso:** cada 50 de dano a mais que 200 **corta a chance pela metade**. Exemplos:
- alvo de 220–250 HP: 50%;
- alvo de 260–300 HP: 25%;
- alvo de 310–350 HP: 12,5%.

### Várias tentativas
- **Pelo menos um ataque com 2+ caras em 3 ataques:** 1 − 0,75³ = **57,8%**.
- **Três ataques seguidos sem nenhuma cara:** 0,5³ = **12,5%**. Acontece em 1 a cada 8 sequências: não é "azar absurdo".
- **Total de caras em 3 ataques** (binomial negativa, `P(T = k) = C(k+2, 2)·(1/2)^(k+3)`):

| Total de caras | 0 | 1 | 2 | 3 | 4 | 5 | 6+ |
|---|---|---|---|---|---|---|---|
| Chance | 12,5% | 18,8% | 18,8% | 15,6% | 11,7% | 8,2% | 14,5% |

### Uso na análise
- **Planejamento:** conte com **200** garantidos. Trate cada 50 a mais como bônus com chance que cai pela metade. O plano de dois turnos (TJ §7) não pode depender de 2 caras sem que isso esteja dito.
- **Avaliação:** "perdeu porque deu coroa na primeira" só é azar se a linha escolhida era a melhor **sabendo** que a chance de coroa era 50% (TJ §5).
- **Falácia do jogador:** moedas não têm memória. Depois de três coroas, a próxima moeda continua 50% (TJ §12).

## 7. Guia: quando um sinal dos dados justifica mudar a lista

A regra do projeto exige **pelo menos 5 partidas da versão do deck** antes de sugerir mudança (agente analista-deck). As contas acima mostram que 5 partidas é o **mínimo para conversar**, não para concluir. Use a força do sinal:

### Níveis de evidência
| Nível | O que é | Exemplo | Ação |
|---|---|---|---|
| **0. Anedota** | 1 a 3 partidas, ou "lembro que..." | "Perdi 2 seguidas sem achar Energia" | Não mude nada. Anote como hipótese (E7: três jogos ruins não justificam mudar terreno) |
| **1. Sinal fraco** | Padrão em 5 a 10 partidas, sem conta | "A Zinnia's Trust não foi jogada em 7 partidas" (§5.4: 28% de chance por acaso) | Mudança só se houver **também** motivo teórico forte e custo baixo de trocar. Diga a incerteza |
| **2. Sinal moderado** | Evento que deveria ser frequente e falha numa conta com chance < 5% de ser acaso | Carta vista na mão em 8 partidas e nunca jogada, com a situação presente | Mudança razoável, marcada como **teste**: reavaliar após mais 10 partidas |
| **3. Sinal forte** | Dados de torneio (centenas ou milhares de partidas) ou de consistência calculados com hipergeométrica | Taxa de mulligan; chance de ter Energia no turno 2; média de cópias em 74 listas (D §2c) | Mudança justificada |

### Checklist antes de recomendar uma mudança
1. **Qual é a hipótese?** Escreva antes de olhar os números: "a carta X é fraca porque..."
2. **Qual evento a testa?** Prefira eventos frequentes dentro da partida a win rate. Exemplos: "tinha Energia no turno 2?", "a carta estava na mão e foi usada?". Eles acumulam muitas observações por partida.
3. **Qual a chance de o padrão ser acaso?** Faça a conta (§5.4) ou use o intervalo de Wilson (§5.1). Se for maior que 10–20%, é ruído.
4. **O que a teoria diz?** Hipergeométrica de consistência (§3, E3) e o papel da carta no plano (D, TJ §1). Um sinal fraco com teoria forte vale mais que um sinal fraco sozinho.
5. **O que os bons jogadores fazem?** As médias de cópias na Limitless (D §2c) são uma amostra muito maior que a do jogador. Desviar delas exige motivo específico.
6. **A mudança é reversível e barata?** Trocar 1 cópia de carta situacional é barato. Mexer no número de Básicos ou de Energias muda a consistência de todas as partidas: calcule antes (§2, §3).
7. **Uma mudança por vez.** Com duas mudanças juntas, não dá para saber qual causou o efeito.
8. **Defina quando reavaliar.** Por exemplo: "depois de 15 partidas com a versão nova, olhar de novo o evento Y."

### Frases que o analista deve evitar
- "A carta nunca foi usada, então corte." Diga antes a chance de isso ser acaso.
- "O deck está 6–2, então a lista nova é melhor." O intervalo é de 41% a 93%.
- "Perdi para Dragapult 3 vezes, preciso de mais tech." Com 3 partidas, o win rate real do matchup pode ser qualquer coisa entre ~0% e ~56%.

### Frases boas
- "Em 8 partidas, a Energia faltou no turno 2 em 3. A hipergeométrica dá 35% de não ter 2 Energias até o turno 3 sem Run Errand (§3.2). O observado está dentro do esperado: não é motivo para mudar."
- "A carta X ficou na mão sem uso em 6 das 7 partidas em que foi comprada, com a situação dela presente em 5. Se ela fosse jogável em metade dessas, a chance de esse padrão ser acaso fica abaixo de 5%. Sugiro testar a troca por Y por 10 partidas."
