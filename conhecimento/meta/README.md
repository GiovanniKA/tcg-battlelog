# Meta atual: Standard com Delta Reign (DLR)

Levantamento feito em 2026-11-12. Formato Standard (marcas H, I, J). O DLR é legal no TCG Live desde 6/nov/2026.

**Como ler**
- **Online (DLR)** é a fonte principal, porque é o formato que o usuário joga no Live: https://play.limitlesstcg.com/decks?format=standard&rotation=2026&set=DLR (67 torneios, 4.022 jogadores, 8.851 partidas, de 6 a 12/nov/2026). Win% = V / partidas.
- **Presencial (30C, antes do DLR)** serve de contexto: https://limitlesstcg.com/decks (último mês, formato TEF-30C). Os torneios presenciais ainda não usam o DLR.
- **Ranking:** por uso online no DLR. As variantes de Dragapult foram somadas (Dragapult, Dragapult Dudunsparce, Dragapult Blaziken, Dragapult Dusknoir, Dragapult Alakazam, Dragapult Iron Thorns), porque o leitor reconhece o deck pelo Dreepy e pelo Phantom Dive.
- **Resultado recente de referência:** Championship of Doom TEN (online, 494 jogadores, 7/nov/2026), https://play.limitlesstcg.com/tournament/6a8723725a30714095575300/standings.

## Top 10

| # | Arquétipo (slug Limitless) | Uso online DLR | V-D-E online (win%) | Presencial 30C | Resultados recentes | Arquivo | Quem cobre |
|---|---|---|---|---|---|---|---|
| 1 | **Mega Rayquaza ex** (`mega-rayquaza-ex`) | 10,54% (424) | 900-925-11 (49,0%) | não aparece no top 25 | 1º (AzulGG, 14-3), 5º, 8º e 17º no CoD TEN | `mega-rayquaza.md` | parte 1 |
| 2 | **Dragapult ex** e variantes (`dragapult-ex` + 5 variantes) | 7,86% só o "Dragapult"; ≈13,6% somando variantes | 762-637-36 (53,1%); Dragapult Dudunsparce 292-222-13 (55,4%) | **1º, 36,5%** | 4º, 7º, 10º, 12º, 13º no CoD TEN | `dragapult.md` | parte 1 |
| 3 | **Basic Box** (`basic-box-m`) | 5,84% (235) | 548-496-30 (51,0%) | 2º, 8,9% | 2º (Pikarom1, 13-3-1) e 15º no CoD TEN | `basic-box.md` | parte 1 |
| 4 | **Slowking** (`slowking-scr`) | 4,92% (198) | 398-430-15 (47,2%) | 3º, 7,6% | 9º (HenryGao) no CoD TEN | `slowking.md` | parte 1 |
| 5 | **Ogerpon / Meganium / Hydrapple** (`ogerpon-meganium-hydrapple`) | 3,75% (151) | 355-316-6 (52,4%) | Hydrapple ex 7º (4,2%) | 22º no CoD TEN | `ogerpon-meganium-hydrapple.md` | parte 1 |
| 6 | **Alakazam / Dudunsparce** (`alakazam-dudunsparce`) | 3,65% (147) | 336-313-24 (49,9%) | 5º, 6,4% | 24º, 27º, 28º no CoD TEN | `alakazam-dudunsparce.md` | parte 2 (colega) |
| 7 | **Talonflame / Dusknoir** (`talonflame-dusknoir`) | 3,03% (122) | 262-279 (48,4%) | novo no DLR | 18º no CoD TEN | `talonflame-dusknoir.md` | parte 2 (colega) |
| 8 | **N's Zoroark ex** (`n-zoroark`) | 2,98% (120) | 270-242-15 (51,2%) | 4º, 7,3% | — | `n-zoroark.md` | parte 2 (colega) |
| 9 | **Dhelmise** (`dhelmise-pbl`) | 2,81% (113) | 227-244-13 (46,9%) | 8º, 4,0% | — | `dhelmise.md` | parte 2 (colega) |
| 10 | **Mega Excadrill ex** (`mega-excadrill-ex`) | 2,61% (105) | 233-240-6 (48,6%) | 11º, 2,4% | — | `mega-excadrill.md` | parte 2 (colega) |

**Fora do top 10, mas de olho**
- **Lopunny / Dudunsparce** (2,44%, 51,8%; 6º no CoD TEN) e **Mega Lopunny ex** (9º no presencial, 2,8%).
- **Mega Lucario ex** (2,19%, 51,5%; 3º e 29º no CoD TEN).
- **Festival Lead** (1,86% online, mas 6º no presencial com 5,7%).
- **Rocket's Honchkrow** (1,67%, 54,6%) e **Ogerpon / Meganium / Arboliva** (0,82%, 55,6%): poucos jogadores, conversão alta.
- **Crustle** (o deck do usuário): 14º online, 2,26%, 224-195-10 (52,2%); 19º, 20º, 23º e 30º no CoD TEN.

**Observações**
- O Mega Rayquaza é o mais jogado online, mas tem win% abaixo de 50%: muita gente joga, e poucos convertem fora do topo.
- O Dragapult domina o presencial e continua sendo o deck mais forte do Live quando se somam as variantes.
- "Other" (3,58%, 38,4%) foi ignorado.

## Divisão do trabalho
- **Parte 1 (arquétipos 1 a 5):** Mega Rayquaza, Dragapult, Basic Box, Slowking, Ogerpon/Meganium/Hydrapple.
- **Parte 2 (arquétipos 6 a 10), outro agente:** Alakazam/Dudunsparce, Talonflame/Dusknoir, N's Zoroark, Dhelmise, Mega Excadrill. Use os nomes de arquivo da tabela.
- **Formato de cada arquivo:** listas de referência, plano por fase, cartas que revelam o deck, motor, atacantes e contas, mapa de prizes, fraquezas, e o matchup contra Mega Kangaskhan ex / Crustle (`../decks/mega-kangaskhan-crustle.md`).
- **Textos de carta:** ficam em `cartas/<Nome>.md`. Não sobrescreva arquivos existentes.

## Achados da parte 1 que afetam o deck do usuário
- **Legendary Pyroduct (DLR):** é um Estádio de duas metades. Enquanto está em jogo, Pokémon de Evolução não têm Habilidades, e isso **desliga o Mysterious Rock Inn do Crustle**.
  - O Mega Rayquaza joga 2 montagens dele. Isso explica o 33-16 do Rayquaza contra o Crustle.
  - O `../decks/mega-kangaskhan-crustle.md` diz que "o Crustle bloqueia tudo" contra o Rayquaza. Isso vale só sem o Pyroduct em jogo.
  - Detalhes em `mega-rayquaza.md`.
- **Slowking:** todos os atacantes são não-ex. A Superb Scissors (120) nocauteia o Slowking (120) exatamente.
- **Basic Box:** a única resposta ao Crustle é o Passimian (não-ex, 20 por Básico, com Banco de 8 pela Area Zero).
- **Dragapult:** a ameaça é o Banco (contadores e Risky Ruins), não o Ativo.
- **Ogerpon/Meganium/Hydrapple:** a ameaça é o Tapu Bulu (Wood Hammer 220, não-ex).

- **Mega Golisopod ex / Dudunsparce / Munkidori** (fora do top 10: 1,23% de uso, 42,5% de vitória, online DLR em 2026-11-16): ver [mega-golisopod-dudunsparce.md](mega-golisopod-dudunsparce.md).
