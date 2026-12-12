# Jogo de Luta de Plataforma 3DS — Conceito Inicial

> Pedido do Guigo (2026-12-11): jogo fluido igual ao Smash 64, jogabilidade/comandos/função e dano dos golpes equivalentes aos originais, balanceamento competitivo — mas **100% com personagens, artes, cenários, músicas e nomes nossos**. Nada da Nintendo: nenhum personagem, arte, nome, cenário, música ou asset original. Arquétipos genéricos de função substituídos por criações nossas.

## Como a jogabilidade fica "igual"

A sensação de jogo vem das **regras e comandos**, não da arte. O que replicamos (mecânicas genéricas do gênero):

- **Objetivo**: aumentar a **porcentagem (%)** do oponente; quanto maior a %, maior o **knockback** (empurrão). Saiu dos limites da arena = perde 1 **vida** (modo vidas) ou ponto (modo tempo).
- **Movimento**: andar/correr, pulo + pulo duplo, queda rápida, agachar, virar no ar, segurar na borda da plataforma e subir (com opção de ataque/rolamento ao subir).
- **Comandos (3DS)**: Circle Pad/D-pad move; **A** ataque normal; **B** especial; direção + A = ataque direcional; direção rápida + A = **smash** (carregável); no ar A + direção = **aéreo**; **L/R** escudo; escudo + direção = **esquiva/rolamento**; escudo + A (ou botão dedicado) = **agarrão**, depois arremesso por direção; **X/Y** pulo (configurável).
- **Especiais por direção** (cada lutador tem os 4, com função equivalente ao arquétipo):
  - **Neutro**: projétil, carga ou golpe característico.
  - **Frente**: avanço, projétil pesado ou golpe de aproximação.
  - **Cima**: recuperação vertical (voltar pra arena) que também acerta.
  - **Baixo**: golpe de controle, contra-ataque, armadilha ou transformação de estado.
- **Física**: gravidade, velocidade de queda e peso diferentes por lutador; hitstun proporcional ao dano; escudo que encolhe e pode quebrar; itens opcionais (ligar/desligar, como no competitivo desligado).

## Tabela de equivalência de função/dano por arquétipo

Valores de **referência genéricos** de balanceamento (dano em %, faixas típicas do gênero) — não é cópia de frame data proprietário; o ajuste fino é nosso, testando.

| Arquétipo (nosso) | Peso/velocidade | Jab | Smash | Aéreo forte | Especial neutro | Especial frente | Especial cima | Agarrão/arremesso |
|---|---|---|---|---|---|---|---|---|
| Kael — equilibrado de projétil | médio / média | 3–5% | 14–18% | 12–15% | projétil 6–10% | avanço 8–12% | recuperação 5–8% | 8–11% |
| Lina — espadachim rápida | leve / rápida | 2–4% (multi-hit) | 12–16% | 10–14% | lâmina de vento 5–8% | estocada 7–11% | corte ascendente 6–9% | 7–10% |
| Bruto — peso-pesado agarrador | pesado / lento | 5–7% | 20–26% | 16–20% | soco carregado 12–20% | ombrada 12–16% | salto pesado 10–14% | 12–16% |
| Nox — sombra furtiva | leve / muito rápida | 2–3% rápido | 13–17% | 11–14% | garra sombria 6–9% | teleporte curto + golpe 8% | salto sombrio 5% | 8–10% |
| Pirra — pirata do canhão | médio-pesado / lenta | 4–6% | 17–22% | 13–17% | tiro de canhão 10–16% | bomba rolante 9–13% | explosão propulsora 8–12% | 9–12% |
| Yara — maga elemental | leve / média | 3–5% | 15–20% | 12–16% | magia carregável 8–18% | onda elemental 9–13% | voo mágico 6–9% | 7–9% |
| Volt — robô elétrico | médio / média | 3–5% | 15–19% | 12–15% | choque contínuo 4–9% | descarga em área 9–12% | propulsão elétrica 7–10% | 9–12% (choque) |
| Flora — guardiã da floresta | médio / média | 3–5% (alcance) | 14–18% | 11–15% | semente explosiva 7–11% | chicote longo 8–12% | vinha que puxa 5–8% | 8–11% (alcance) |

Regra de balanceamento: quem é rápido e leve bate menos e voa mais longe; quem é pesado e lento bate mais e aguenta % maior. Nenhum golpe "grátis": todo especial forte tem recuperação (tempo vulnerável) proporcional.

## Meta de fluidez e viabilidade no 3DS (honesta)

- **60 fps como meta** em todos os modelos (Old 3DS, Old XL, New 3DS, New XL, 2DS, New 2DS XL), `SystemMode: 64MB`, sem efeito 3D obrigatório.
- **Sprites 2D desenhados por nós** (pixel-art própria, animações por quadros), cenários 2D em camadas — leve para o Old 3DS, bem mais leve que um jogo 3D de Nintendo 64. É assim que a fluidez "igual" é alcançável: o jogo original rodava a 60 fps com modelos 3D simples; o nosso, em 2D, tem folga de sobra.
- Assets embutidos no app, sem download; pt-BR em tudo; identidade preto+roxo do Guigo/DarknessMetal7 nos menus.
- **Limites honestos**: 4 lutadores simultâneos e IA são viáveis em 2D; online é fase distante (exige servidor e muito teste); som/música originais compostos por nós.

## Fases de construção

1. **Protótipo 1v1** (prova de fluidez): 2 lutadores (ex.: Kael × Lina), 1 arena (Ilha do Eclipse), física de %/knockback, comandos completos, vidas. Foto/vídeo do resultado antes de teste.
2. **Elenco**: os 8 lutadores das opções aprovadas, cada um com os 4 especiais e balanceamento da tabela.
3. **Modos**: versus contra IA (dificuldades), treino, torneio local, itens liga/desliga, 4 jogadores (IA/local).
4. **Polimento**: sons por lutador, música original, menus ilustrados estilo família, banner/ícone/som do banner.

## Opções para o Guigo escolher

- Personagens: `opcoes/personagens.png` — Kael, Lina, Bruto, Nox, Pirra, Yara, Volt, Flora.
- Cenários: `opcoes/cenarios.png` — Ilha do Eclipse, Porto Celeste, Floresta Viva.
- Decisões: quais lutadores entram primeiro; nome do jogo; arena do protótipo; vidas padrão (ex.: 4) e tempo.

## Smash Fighter — nome e lutador nº 1 (2026-12-11)

- **Nome do jogo: Smash Fighter** (definido pelo Guigo).
- **Guigo é o lutador nº 1**: cabelão cacheado roxo solto, magrinho, bigode com cavanhaque, olhos com sombra/lápis, estilo metal — desenhado a partir das fotos que ele mesmo mandou (desenho estilizado nosso; **as fotos são privadas e nunca vão para o repositório**).
- **Arquétipo: magia das trevas** (escolha dele) — equilibrado-rápido, projéteis de trevas roxos, teleporte/sombra como recuperação, golpes com aura roxa. Referência de balanceamento: jab 3–4%, smash 14–18%, especial neutro (orbe das trevas carregável) 7–16%, especial frente (avanço sombrio) 8–12%, especial cima (teleporte de sombra) 4–6%, especial baixo (onda de trevas/controle) 7–11%, agarrão 8–11%.
- Opções visuais dele: `opcoes/guigo-personagem.png` (1 camiseta metal, 2 colete metal com chifres \m/, 3 sobretudo trevas roxas) — aguardando ele escolher.
- **Amigos, família e parentes** entrarão como lutadores a partir de fotos (corpo inteiro em pé + rosto), sempre como desenho estilizado nosso; fotos nunca são copiadas para o projeto/repositório.
