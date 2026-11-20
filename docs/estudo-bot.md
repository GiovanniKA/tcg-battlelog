# Estudo: como começar o bot (2026-11-19)

Para o dono decidir por onde começar o "jogar contra o bot" da visão de longo prazo ([PROXIMOS-PASSOS.md](../PROXIMOS-PASSOS.md)). Só estudo: nada aqui foi construído. As estimativas são palpites de ordem de grandeza, não promessas.

**Resumo em quatro linhas**
- O bot precisa de um **motor de regras**: um programa que sabe o estado da mesa, lista as jogadas legais e aplica cada uma. É a parte grande.
- Os efeitos de carta viram **dados**: blocos reutilizáveis ("compre 2", "busque 1 Apoiador", "previna dano de ex"), não código por carta.
- Começar pequeno: **o deck do dono no espelho** (25 cartas diferentes), depois contra um **Dragapult simplificado** (cerca de 40 no total).
- O bot sobe de nível aos poucos: aleatório, depois heurístico, depois busca. O motor roda no **servidor Python** que já existe.

---

## 1. O que o motor de regras precisa modelar

O motor guarda o estado completo (as duas mãos, os dois decks, os prizes) e entrega a cada jogador só a **visão** dele, como no jogo. Humano e bot conversam com o motor do mesmo jeito: o motor pergunta "o que você faz?" com a lista de opções legais, e o jogador escolhe uma.

Decisão de desenho que vale desde o começo: **toda escolha é uma pergunta do motor.** Não só "qual carta jogar", mas também as escolhas dentro de um efeito (qual Apoiador pegar no Pokégear, para onde vai o Pokémon, quantas cartas comprar no "up to"). Assim o mesmo laço serve para o site, para o bot e para os testes.

### Precisa estar no motor desde a primeira versão
Tudo vem de [conhecimento/regras.md](../conhecimento/regras.md) e [regras-avancadas.md](../conhecimento/regras-avancadas.md); as fontes oficiais estão lá.

| Parte | O que modelar |
|---|---|
| **Preparação** | Moeda, 7 cartas, Ativo e Banco escondidos, 6 prizes, mulligan até ter Básico, compra extra do oponente (opcional e parcial). |
| **Turno** | Comprar 1 (sem carta para comprar = derrota); ações em qualquer ordem; atacar encerra o turno; passar sem atacar. |
| **Primeiro turno** | Quem começa não ataca nem joga Apoiador; ninguém evolui no próprio primeiro turno. |
| **Limites por turno** | 1 Apoiador, 1 Estádio (nome diferente do que está em jogo), 1 Energia da mão, 1 recuo; Itens e Ferramentas à vontade (1 Ferramenta por Pokémon); Banco até 5. |
| **Jogada inútil é ilegal** | Não se joga carta que não muda nada. Importa muito para o bot: sem isso ele joga cartas à toa. |
| **Evolução** | Não evolui quem entrou neste turno nem quem já evoluiu; mantém Energia, Ferramenta e dano; perde Condições e efeitos de ataque. Mega ex segue a regra normal e não encerra o turno. |
| **Energia** | Tipos e custo de ataque (incluindo Colorless); Energias Especiais com texto próprio. |
| **Recuo e troca** | Custo de recuo; Switch não é recuo; Asleep e Paralyzed impedem só o recuo. |
| **Ataque e dano** | A ordem completa: moedas e Confusão, efeitos "antes do dano", cálculo (base, atacante, Fraqueza ×2, Resistência −30, defensor), outros efeitos, gatilhos de "recebeu dano" (Spiky), checagem de nocaute. |
| **Dano x contadores** | Contadores não são dano: não sofrem Fraqueza nem prevenção. Prevenir dano é diferente de prevenir efeitos (Crustle x Mist Energy). |
| **Banco** | Sem Fraqueza e Resistência no Banco. |
| **Nocaute e prizes** | 1, 2 (ex) ou 3 (Mega ex) prizes; nocaute duplo (quem joga o próximo turno pega e promove primeiro); novo Ativo escolhido pelo dono. |
| **Vitória** | Último prize, oponente sem Pokémon, deck-out; quem cumpre mais condições vence, empate se igual. |
| **Habilidades** | Ativas ("1x por turno", "se Ativo") e passivas (Mysterious Rock Inn está sempre ligada). |
| **Estádio** | Um só em jogo, efeito para os dois jogadores, "1x por turno de cada jogador" (Lumiose City, Team Rocket's Factory). |
| **Moedas e embaralhar** | Gerador aleatório com **semente**: a mesma semente repete a partida inteira (testes, replay, revisão). |

### Pode ficar de fora no começo
- **Condições Especiais:** o deck do dono não aplica nenhuma, e o Festival Grounds as impede. Entram junto com o primeiro deck que as usa (o Munkidori do Dragapult deixa Confuso). O Checkup entra junto.
- **Relógio, Bo3 e desempate de 6 prizes:** a partida contra o bot é uma só, sem tempo.
- **Ordem de gatilhos simultâneos:** no começo, ordem fixa; a escolha do jogador (regra de 02/2026) entra depois.
- **Tera, Pokémon de Treinador, regras raras:** só quando um deck do recorte precisar.
- **Validação de lista:** já existe em `regras.py` e é reaproveitada, não refeita.

O jogo guarda cada partida como **semente + lista de escolhas**, como o `historico.py` guarda o log bruto e reprocessa ao ler. Uma correção de regra reprocessa as partidas antigas sem perder nada.

---

## 2. Efeitos de carta como dados

Hoje os resumos em `cartas/` são texto livre em português, bom para gente e para o conselho, mas o motor não lê texto. Proposta: cada carta ganha um bloco de dados (JSON, que a biblioteca padrão lê) feito de **peças reutilizáveis**. O texto livre continua como está, para o professor explicar a carta.

Exemplos, com o formato a refinar:

```json
{"nome": "Crustle", "estagio": 1, "evolui_de": "Dwebble", "tipo": "G", "hp": 150,
 "fraqueza": "R", "recuo": 3, "prizes": 1,
 "habilidades": [{"nome": "Mysterious Rock Inn", "passiva": true,
   "efeito": [{"prevenir": "dano", "de": "ataque", "se_atacante": "ex"}]}],
 "ataques": [{"nome": "Superb Scissors", "custo": "GCC", "dano": 120,
   "efeito": [{"ignora_efeitos_no_defensor": true}]}]}

{"nome": "Pokégear 3.0", "tipo_carta": "Item",
 "efeito": [{"olhar_topo": 7, "pegar_ate": 1, "filtro": "Apoiador", "destino": "mao", "resto": "embaralhar"}]}

{"nome": "Spiky Energy", "tipo_carta": "Energia Especial", "fornece": "C",
 "gatilho": {"quando": "recebeu_dano_de_ataque", "se": "ativo",
   "efeito": [{"contadores": 2, "alvo": "atacante"}]}}
```

### Peças que o deck do dono exige (cerca de 20)
Contadas carta a carta em [decks/kangaskhan-crustle.txt](../decks/kangaskhan-crustle.txt):
- **Compra e mão:** comprar N (Run Errand, Factory); embaralhar a mão e comprar N, com N condicional (Lillie's: 6 ou 8); oponente descarta até ficar com N (Xerosic); revelar a mão do oponente e descartar até N Itens (Eri).
- **Busca:** buscar no deck com filtro e destino (Petrel, Hilda, Ultra Ball, Poffin com "HP até 70", Lumiose, Azurill, Ascension do Dwebble); olhar o topo e pegar com filtro (Pokégear).
- **Custos e condições:** descartar N da mão como custo (Ultra Ball); "se Ativo"; "1x por turno"; "o turno acaba" (Lumiose); "se jogou Apoiador com 'Team Rocket' no nome" (Factory).
- **Mesa:** trocar Ativo com Banco, do próprio lado ou do oponente (Switch, Boss's Orders, Zinnia's); mover Energia (Zinnia's, Handheld Fan); ligar Energia do deck (Azurill); evoluir por efeito (Ascension).
- **Dano e cura:** dano com moedas "até sair coroa" (Rapid-Fire Combo); curar o Ativo com condição (Jumbo Ice Cream: 3 Energias; Tasty Rice Ball: conta as outras no descarte); +HP fixo ou por tipo (Hero's Cape, Growing Grass).
- **Proteção:** prevenir dano de atacante ex (Rock Inn); prevenir efeitos de ataque (Mist); ignorar efeitos no defensor (Superb Scissors).
- **Gatilhos:** "ao receber dano de ataque no Ativo" (Spiky, Handheld Fan); Estádio que impede Condições (Festival Grounds).

### Quantas cartas cada recorte exige

| Recorte | Cartas diferentes | Peças novas | Observação |
|---|---|---|---|
| Decks de brinquedo (só Básicos, Energia básica, poucos Treinadores) | 10 a 15 | cerca de 8 | Valida o motor; não serve de treino |
| Espelho do deck do dono | 25 | cerca de 20 | 4 Pokémon, 18 Treinadores, 3 Energias |
| Dono x Dragapult simplificado | cerca de 40 | mais 8 a 10 | Lista P1 de [conhecimento/meta/dragapult.md](../conhecimento/meta/dragapult.md) sem a linha Dudunsparce, Fezandipiti, Meowth, Judge, Unfair Stamp e Crushing Hammer; 4 cartas já são do deck do dono (Lillie's, Boss, Poffin, Ultra Ball) |
| Dono x Dragapult completo | cerca de 46 | mais 5 a 6 | Entram compra depois de sofrer nocaute (Fezandipiti), moeda que descarta Energia (Crushing Hammer), Pokémon que volta para o deck (Dudunsparce), dano por ex em jogo |

Peças novas do Dragapult: contadores distribuídos no Banco (Phantom Dive), Tera no Banco, travar Itens no próximo turno (Budew), contadores ao pôr Básico no Banco (Risky Ruins), mover contadores (Munkidori), olhar 2 e guardar 1 (Recon Directive), condição "atrás nos prizes" (Rosa), Confusão.

**Regra de ouro:** uma carta sem dados é recusada na montagem do deck, com mensagem clara. Nunca joga com efeito pela metade.

---

## 3. Recortes iniciais

| Recorte | Prós | Contras |
|---|---|---|
| **A. Espelho do deck do dono** | Menor conjunto que já é jogo de verdade; o dono conhece cada carta e percebe erro de regra na hora; os textos já foram checados pelo conselho. | Matchup estranho (o Crustle bloqueia o ataque do Kangaskhan); treino pouco variado; não ensina o meta. |
| **B. Dono x Dragapult simplificado** | O arquétipo mais jogado do meta (cerca de 13,6% somando variantes); testa as armadilhas mais caras da análise (Phantom Dive passa contadores pelo Crustle, Mist bloqueia); treino útil logo. | Cerca de 60% mais cartas; Stage 2, Banco com contadores e Tera; a lista "simplificada" não é a real, então o plano de jogo muda um pouco. |
| **C. Decks de brinquedo** | Motor e bot ficam prontos para testar em poucos dias; quase nada de efeito. | Ninguém treina com isso. Serve como teste interno, não como produto. |

**Leitura:** C como teste interno do motor (não aparece no site), A como primeira versão jogável, B logo depois. O caminho A depois B reaproveita tudo: as 4 cartas em comum e as 20 peças.

---

## 4. Níveis de bot

O bot nunca vê o que está escondido. Ele recebe a mesma visão que um jogador teria, como manda o princípio da seção 3 do [PROJETO.md](../PROJETO.md) e o padrão "sem hindsight" das análises.

| Nível | Como joga | Custo | Serve para |
|---|---|---|---|
| **1. Aleatório legal** | Sorteia entre as jogadas legais (com um empurrão: ataca quando pode). | Quase zero: a lista de jogadas legais o motor já precisa ter. | Testar o motor jogando milhares de partidas sozinho e procurar travamentos. Dificuldade "iniciante". |
| **2. Heurístico** | Regras de prioridade escritas por deck: montar o Banco, ligar Energia no atacante certo, Boss no alvo que dá mais prizes, atacar quando nocauteia. As regras saem de [conhecimento/decks/](../conhecimento/decks/) e dos guias do meta. | Médio. Cada deck pede suas regras; uns poucos dias por deck. | Primeiro bot que dá vontade de jogar. Dificuldade por "ruído" (às vezes escolhe a segunda melhor). Os dois estilos de time (Faísca pressão, Aurora controle) viram duas personalidades do mesmo bot. |
| **3. Busca com informação oculta** | Para cada decisão: sorteia várias versões do que está escondido que batem com o que ele sabe (mão, deck e prizes do oponente), simula cada jogada até o fim várias vezes e escolhe a que mais vence. É o MCTS de informação oculta (ISMCTS). | Alto. O motor precisa ser rápido e copiável; em Python puro, espere centenas a poucos milhares de simulações por decisão em alguns segundos, o que dá um bot razoável, não forte. Ajustar leva semanas. | Bot forte e, principalmente, o "avaliador" da revisão (seção 6). Dificuldade pelo número de simulações. |

Dá para misturar: o nível 3 usa o nível 2 para simular o resto da partida, o que melhora muito a busca com pouco custo extra.

---

## 5. Onde roda e como conversa com o site

### Opções
| Onde | Prós | Contras |
|---|---|---|
| **Servidor Python (recomendado)** | Mesma linguagem, mesmos testes (`unittest`) e mesmo servidor (`web.py`); a parte escondida (mão do bot, deck, prizes) nunca sai do servidor, como o gabarito dos treinos hoje; reaproveita `regras.py` e o formato do `estado`. | Python é lento para a busca do nível 3; um site público pede hospedagem com processo rodando. |
| **Navegador (JavaScript)** | Roda sem servidor; fácil de publicar como página estática; rápido para a busca. | Segunda implementação das regras ou tradução de tudo; o estado completo fica no navegador (dá para espiar a mão do bot, o que estraga placar e ranking); perde os testes em Python. |

### Conversa com o site atual (proposta de API)
- `POST /api/jogos` com deck, deck do bot, dificuldade e semente opcional → id do jogo e a primeira pergunta.
- `GET /api/jogos/ID` → a **visão** do jogador: mesa, mão, contagens, descarte e a pergunta pendente com as opções numeradas.
- `POST /api/jogos/ID/escolha` com o número da opção → os eventos que aconteceram (inclusive as jogadas do bot) e a próxima pergunta.

O site **nunca decide o que é legal**: ele só mostra as opções que o servidor mandou. A mesa e a mão clicável do treino jogável já existem; a visão deve ter o mesmo formato das fotos de `/api/partidas/N/estado`, para a mesa atual desenhar sem reescrever. Os eventos seguem a linha do tempo do `exportar --json` que já está na fila ([estudo-battle-replay.md](estudo-battle-replay.md)), servindo também para a animação e para o Replay. As regras de segurança do servidor continuam (só `127.0.0.1`, token, corpo limitado, `textContent`).

**Bônus que vale planejar:** o motor também escreve a partida no **formato do Battle Log**. Assim o parser, o `estado`, o painel e o conselho (`/analisar`) funcionam com partidas contra o bot sem mudar nada.

---

## 6. Revisão turno a turno nas partidas contra o bot

A revisão estilo Chess.com (selos boa jogada, discutível, erro) já existe para partidas reais, alimentada pelo relatório do conselho. Contra o bot, ela melhora em dois pontos:
1. **Sem dedução:** o motor sabe exatamente o que o jogador via em cada decisão. Não há aviso de "contagem não fecha" como no `estado` montado a partir do log.
2. **Avaliador de verdade:** com o nível 3, cada decisão do jogador é comparada com as alternativas, simulando a partir do que **ele** sabia (nunca com a mão do bot revelada no fim). O selo sai da chance de vitória perdida:
   - **boa jogada:** perde pouco ou nada em relação à melhor;
   - **discutível:** as melhores opções ficam perto umas das outras (é onde entra o comentário de cada estilo de time);
   - **erro:** perde bem mais que a margem; os limites exatos se calibram depois, com partidas.

Antes do nível 3 existir, a revisão sai do caminho atual: o motor gera o Battle Log, o dono roda `/analisar`, e o conselho marca os selos como já faz. Os números do avaliador sempre vêm do motor, não do modelo, como as contas de hoje.

Efeito colateral útil: o motor gera **exercícios** sozinho. Uma posição de uma partida contra o bot, com a melhor resposta conferida pela busca, vira um treino novo.

---

## 7. Riscos

| Risco | Por que importa | Como reduzir |
|---|---|---|
| **Regra errada** | Um bot que joga com regra errada ensina errado, e isso fere o padrão inegociável das análises. | Um teste por regra e por carta; as 28 armadilhas de `regras-avancadas.md` viram testes; o bot aleatório joga milhares de partidas procurando travamento ou estado impossível; reproduzir as 8 partidas reais no motor e conferir que cada jogada do log é legal lá. Onde não há ruling, vale o comportamento do Live no log (já é a regra da base). |
| **Direitos de imagem e texto de carta** | Nomes, artes e textos são da The Pokémon Company. Um simulador jogável é mais exposto que uma ferramenta de análise; simuladores de fãs vivem sob risco de pedido de retirada. | Enquanto o uso for local e o repositório privado, o risco é baixo. Os efeitos ficam como dados e resumos próprios (nunca o texto oficial copiado); as cartas continuam desenhadas pelo site; a arte real segue a decisão pendente. **Antes de abrir o site ao público, decidir isso à parte** (talvez com orientação jurídica). |
| **Tamanho** | Cada coleção nova traz cartas e peças novas, e a rotação muda o meta a cada poucos meses. Sem limite, o motor nunca fica pronto. | Recortes fechados; carta sem dados é recusada; peças novas só com teste; medir quantas cartas do top 10 do meta já estão cobertas. |
| **Desempenho** | A busca do nível 3 em Python pode ser lenta demais. | Medir cedo, com o motor simples; o estado precisa ser copiável e barato. Só pensar em outra linguagem se a medição mandar. |
| **Bot sem graça** | Um bot fraco ou previsível desanima. | O nível 2 com os dois estilos já dá personalidade; a dificuldade vem de ruído e, depois, de simulações. |

### Estimativa de esforço por etapa
Em dias de trabalho com o Claude, com testes. É palpite: o primeiro passo serve justamente para calibrar.

| Etapa | Entrega | Esforço |
|---|---|---|
| 1. Núcleo do motor | Estado, visão por jogador, preparação, turno, jogadas legais, ataque e dano simples, nocaute, prizes, vitória; decks de brinquedo e bot aleatório jogando sozinho | 5 a 8 dias |
| 2. Peças de efeito e o deck do dono | As cerca de 20 peças e as 25 cartas em dados; testes das armadilhas | 5 a 8 dias |
| 3. Jogo no site | API, tela de partida reaproveitando a mesa e a mão clicável, eventos animados, Battle Log gerado | 5 a 10 dias |
| 4. Bot heurístico | Regras do espelho, dois estilos, dificuldade por ruído | 4 a 6 dias |
| 5. Dragapult simplificado | Cerca de 13 cartas novas, 8 a 10 peças, Confusão e Checkup, regras do bot para ele | 4 a 6 dias |
| 6. Busca e revisão com selos | ISMCTS, avaliação de cada decisão, selos e exercícios gerados | 8 a 15 dias |

Total até a revisão com selos: algo como **6 a 10 semanas** de trabalho. Até a primeira partida jogável no site (etapas 1 a 3): **3 a 5 semanas**.

---

## 8. Decisões para o dono

**1. Qual o primeiro recorte jogável?**
- A. Espelho do seu deck (25 cartas).
- B. Seu deck contra um Dragapult simplificado (cerca de 40 cartas).
- C. Decks de brinquedo no site.
- **Recomendação: A**, com os decks de brinquedo só como teste interno e o Dragapult logo em seguida. É o menor passo que já é Pokémon de verdade, e você confere as regras de cabeça.

**2. Onde o motor roda?**
- A. No servidor Python que já existe.
- B. No navegador, em JavaScript.
- C. Nos dois (Python para teste, JavaScript para o site).
- **Recomendação: A.** Uma implementação só, os mesmos testes, e a mão do bot nunca sai do servidor. Mudar depois só se a medição de velocidade mandar.

**3. Até onde vai a primeira entrega do bot?**
- A. Só o aleatório (o motor jogável é a entrega).
- B. Heurístico com os dois estilos de time, e a revisão por enquanto pelo conselho lendo o Battle Log gerado.
- C. Ir direto para a busca, com a revisão por selos do próprio motor.
- **Recomendação: B.** Dá um adversário com personalidade em poucas semanas, reaproveita o conselho para a revisão e deixa a busca (a parte mais cara e incerta) para quando o motor estiver firme.

Fora destas três, há uma decisão que pode esperar: **site público ou não**, por causa dos direitos (seção 7). Nada no plano acima depende dela enquanto tudo for local.

---

## 9. Decisões do dono (2026-11-20)
- **Recorte:** seis listas reais do meta tiradas da Limitless, não o espelho do deck do dono.
- **Bot primeiro, interface depois:** o foco é um bot próprio, com algoritmos e aprendizado de máquina, treinado fora do site, sempre jogando contra ele mesmo, com eficiência como prioridade.
- **Currículo:** o treino começa com menos prizes (partidas curtas) e vai subindo até as 6 de uma partida normal.
- **Onde roda:** nos dois lugares (Python e navegador).
- **Entrega:** vários níveis de dificuldade, criados e avaliados aos poucos.
