# Companheiro de Partidas — Pokémon TCG Live

> Nome provisório. Projeto pessoal para registrar, rastrear e analisar minhas partidas de Pokémon TCG, começando pelo meu deck de Mega Kangaskhan ex / Crustle.

---

## 1. Visão geral

Um aplicativo desktop que acompanha minhas partidas no Pokémon TCG Live e faz três coisas:

1. **Registra** cada partida a partir do Battle Log do jogo.
2. **Rastreia** meu deck durante a partida: o que já saiu, o que resta, e quais cartas estão nos prizes quando eu olho o deck.
3. **Calcula** probabilidades em tempo real: chance de comprar uma carta, de ela estar nos prizes, e assim por diante.

Tudo isso alimenta um painel de análise que mostra, com dados, como o deck e eu estamos indo: matchups, cartas que nunca são usadas, desempenho começando ou indo em segundo, ritmo de prizes.

---

## 2. Por que estamos fazendo isso

### O problema
Hoje eu ajusto o deck com base em memória e sensação. Funciona, mas é lento e impreciso. Exemplos reais:

- **A Zinnia's Trust ficou 15 partidas no deck sem ser jogada uma única vez.** Só percebi depois de muito tempo. Com registro automático, isso apareceria em 2 ou 3 partidas.
- **Perdi partidas por tempo** (Bo3, jogo 2 sem terminar) e empatei um espelho por tempo com vitória garantida no turno seguinte. Não sei com precisão quantos turnos minhas partidas duram nem onde perco tempo.
- **Quando me perguntam contra quais decks perdi, eu não lembro exatamente.** Isso trava a próxima rodada de ajustes no deck.
- **Contar prizes e calcular chances de cabeça** a cada busca no deck é cansativo e sujeito a erro, principalmente no fim de rounds longos.

### O objetivo
Trocar memória por dados. Quero que cada ajuste no deck (tirar uma carta, colocar uma tech, mudar uma contagem) seja apoiado por números das minhas próprias partidas, não só por listas de outros jogadores.

### O que já existe e por que não basta
- **DeckProf, Training Court:** importam o Battle Log, mas exigem copiar e colar manualmente e não fazem rastreamento ao vivo.
- **PTCGL Prize Tracker:** mostra prizes ao vivo, mas é um mod que injeta no cliente, quebra a cada atualização do jogo e não guarda histórico.
- **Apps de registro (VS Log, PokeDuel):** registram resultado, mas tudo é digitado à mão, sem ligação com o que aconteceu dentro da partida.

Nenhuma ferramenta junta registro automático, rastreamento ao vivo e análise histórica num lugar só.

---

## 3. Princípio central: informação ao vivo, análise depois

**Durante a partida, o app nunca sugere jogadas.** Ele só organiza e mostra informação que eu já tenho direito de saber como jogador:

- A minha própria lista de deck
- As cartas que eu já vi (mão, descarte, busca no deck)
- O estado público da partida (o que está em jogo, prizes pegos, turnos)
- O log oficial da partida

**Depois da partida, a análise é livre:** um time de analistas (agentes do Claude Code) revisa as jogadas, as chances em cada momento, os matchups e a lista, e sugere mudanças. Ver o módulo M5.

**Fora do escopo, sempre:**
- Sugerir jogadas, alvos de Boss ou ordem de ataque **durante** a partida
- Acessar informação oculta do oponente (mão dele, deck dele, prizes dele)
- Automatizar qualquer ação dentro do jogo

---

## 4. Módulos

### M1 — Registro de partidas
- **Entrada:** Battle Log do Pokémon TCG Live.
- **Extrai:** deck do oponente (pelos Pokémon que ele jogou), quem começou, resultado, placar de prizes, número de turnos, cartas que eu joguei em cada turno.
- **Guarda:** histórico local de todas as partidas.

### M2 — Painel de análise
- Taxa de vitória por matchup e por começar / ir em segundo
- **Uso de cada carta:** quantas vezes foi jogada, quantas vezes ficou morta na mão, quantas vezes estava nos prizes
- Ritmo de prizes por turno e duração média das partidas
- Comparação entre versões do deck (antes e depois de cada mudança)
- Exportação dos dados em texto para eu levar para análise com o Claude

### M3 — Rastreador de deck e prizes
- Mantém a contagem do que resta no meu deck ao longo da partida.
- **Dedução de prizes:** quando eu olho o deck inteiro (busca), o app compara com a lista e mostra quais cartas estão nos prizes.
- Atualiza conforme eu pego prizes.

### M4 — Probabilidades em tempo real
Cálculo hipergeométrico com base no que resta no deck. Exemplos:
- Chance de comprar pelo menos 1 Crustle no próximo turno
- Chance de comprar uma Growing Grass Energy nos próximos 2 turnos
- Chance de uma carta específica estar nos prizes (antes de eu ver o deck)

Fórmula base, para referência:

```
P(pelo menos 1) = 1 - C(N - K, n) / C(N, n)

N = cartas restantes no deck
K = cópias da carta procurada ainda no deck
n = cartas que serão compradas
```

### M5 — Time de análise pós-partida
Agentes do Claude Code (`.claude/agents/`), coordenados pela skill `/analisar`:
- **Analista de jogadas:** revisa turno a turno, separa erro de azar, aponta linhas alternativas.
- **Analista de deck:** uso de cada carta no histórico, cartas mortas, prizes, sugestões de lista.
- **Analista de matchups:** como cada arquétipo me vence, plano de jogo por matchup.
- **Treinador-chefe:** junta tudo num relatório em `relatorios/`.

Os números (contagens, probabilidades) vêm do app, não do modelo.

### Protótipo: calculadora manual
Antes de automatizar, um protótipo onde eu marco as cartas à mão serve para **validar a matemática e a interface** de M3 e M4. Ele é cansativo de usar em partida real, e por isso não é o produto final: é um passo para garantir que os cálculos estão certos antes de ligá-los à captura automática.

---

## 5. Indo além: captura automática ao vivo

O grande salto é o app saber sozinho o que está acontecendo na partida, sem eu marcar nada. Existem três caminhos possíveis, do mais seguro ao mais arriscado:

| Caminho | Como funciona | Prós | Contras |
|---|---|---|---|
| **A. Arquivos locais do cliente** | Ler logs que o jogo grava no disco durante a partida, se existirem | Não mexe no jogo | Precisa investigar se esses arquivos existem e o que contêm |
| **B. Captura de tela + visão computacional** | Ler a tela do jogo e reconhecer cartas e eventos | Não modifica o cliente | Mais complexo; precisa lidar com resolução e animações |
| **C. Mod no cliente** | Injetar código no jogo (como o PTCGL Prize Tracker) | Dados mais precisos | Quebra a cada atualização; maior risco com os termos de uso |

**Decisão:** começar pela **Fase 0** (investigação) para descobrir se o caminho A é viável. Se não for, seguir para o B. O caminho C só entra se A e B falharem, e depois de checar os termos de uso.

---

## 6. Regras, riscos e cuidados

- **Termos de uso do Pokémon TCG Live:** verificar o que é permitido em relação a programas de terceiros antes de qualquer captura ao vivo.
- **Regras de torneio:** torneios online (Limitless) e presenciais (Play! Pokémon) podem proibir ajuda externa durante a partida, mesmo que seja só informação. Por isso:
  - **Modo Torneio:** um botão que desliga M3 e M4 ao vivo e deixa só o registro pós-partida (M1).
  - Os módulos ao vivo são pensados para **treino**, não para partidas oficiais, a menos que o torneio permita.
- **Atualizações do jogo:** qualquer leitura ao vivo pode quebrar. O parser do log e a lógica de cálculo devem ser independentes da forma de captura, para trocar o método sem refazer tudo.
- **Privacidade:** todos os dados ficam no meu computador.

---

## 7. Arquitetura sugerida (a discutir)

- **Núcleo independente:** parser do Battle Log, modelo de deck, motor de probabilidades. Testável sozinho, sem interface.
- **Camada de captura plugável:** colar log manualmente → ler arquivos locais → captura de tela. Cada método entrega os mesmos eventos para o núcleo.
- **Armazenamento local:** banco simples (por exemplo, SQLite) com partidas, versões de deck e eventos.
- **Interface:** janela leve sobreposta ao jogo para M3/M4, e um painel separado para M2.
- **Formato da lista de deck:** o mesmo formato de exportação do Pokémon TCG Live / Limitless (ex.: `4 Mega Kangaskhan ex MEG 182`).

---

## 8. Fases

| Fase | Entrega | Para que serve |
|---|---|---|
| **0. Investigação** | Formato exato do Battle Log; existência de arquivos locais do cliente | Decidir o caminho de captura |
| **1. Registro** | Parser do log + histórico de partidas | Parar de depender de memória |
| **2. Análise** | Painel com matchups e uso de cartas | Ajustar o deck com dados |
| **3. Protótipo** | Calculadora manual de prizes e probabilidades | Validar a matemática |
| **4. Ao vivo** | Captura automática ligada a M3 e M4 | O salto: rastreamento sem esforço |
| **5. Extras** | Comparação com o meta do Limitless; exportação para análise com o Claude | Contexto além das minhas partidas |

---

## 9. Critérios de sucesso

- Registrar uma partida leva menos de 10 segundos (idealmente zero, na Fase 4).
- Uma carta que nunca é jogada aparece no painel em até 5 partidas.
- A dedução de prizes acerta 100% das vezes quando a lista está correta.
- Consigo responder "contra quais decks eu perdi e por quê" com dados, não com memória.

---

## 10. Primeiro caso de teste: deck atual

Mega Kangaskhan ex / Crustle, formato Standard com Delta Reign.

```
Pokémon: 11
4 Mega Kangaskhan ex
3 Dwebble
3 Crustle
1 Azurill

Treinador: 37
4 Lillie's Determination
4 Boss's Orders
4 Team Rocket's Petrel
2 Hilda
1 Eri
1 Xerosic's Machinations
4 Jumbo Ice Cream
4 Tasty Rice Ball
3 Pokégear 3.0
2 Switch
1 Buddy-Buddy Poffin
1 Ultra Ball
1 Zinnia's Trust
1 Hero's Cape
1 Handheld Fan
1 Lumiose City
1 Team Rocket's Factory
1 Festival Grounds

Energia: 12
4 Mist Energy
4 Spiky Energy
4 Growing Grass Energy
```

> Sem o 3º Pokégear: 3 Hilda e 2 Pokégear.

**Perguntas que este deck quer responder:**
- A Zinnia's Trust (em teste de novo; a troca pelo Special Red Card não foi feita) está sendo usada? Em que turno?
- Com quantos Pokémon Básicos eu abro, e quantas vezes abro com o Azurill?
- Com que frequência as Growing Grass (única fonte de Grass do Crustle) vão para os prizes?
- Quantos turnos duram minhas partidas, e quantas chegam perto do limite de tempo?

---

## 11. Perguntas em aberto

- O Battle Log do Live tem informação suficiente para reconstruir a partida inteira, incluindo prizes e buscas no deck?
- O cliente grava algum arquivo local durante a partida?
- Qual linguagem e framework para a interface?
- Como identificar o deck do oponente de forma confiável (pelos Pokémon jogados, por nome de arquétipo do Limitless)?
- O que os termos de uso do Live dizem exatamente sobre programas de terceiros?
