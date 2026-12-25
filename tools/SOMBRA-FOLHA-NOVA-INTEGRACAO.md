# Sombra — auditoria das animações atuais e integração da folha nova (3DS)

Estado em 2026-12-20, versão 0.146.0. A folha nova A–E do Sombra
(`opcoes/desenho-novo-sombra/opcoes-a-e-sombra-quadro-a-quadro.png`,
gerada em paralelo e conferida lá) ainda **NÃO foi
aprovada pelo Guigo** (falta ele escolher a letra A–E). Nenhuma arte nova
foi aplicada nesta leva; este documento prepara a integração pra
quando a letra for aprovada, sem redesenhar nada por conta própria.

## Como o Sombra anima hoje (auditoria no código)

Ele não tem sprite próprio: copia estilo e formas.

- **Identidade interna:** `IDX_ASSOMBRADO` (6) + flag `assombrado` no
  lutador; `quem` (0–5) é o estilo copiado no momento. Nome visível
  desde a 0.146.0: **SOMBRA** (ficha, HUD, VS, seleção, escada,
  ending, créditos, tela de baixo). Interno não mudou, pra save,
  PvP v3 e replay antigos continuarem valendo.
- **Forma padrão (fora do golpe):** silhueta procedural por código
  (`sombraChefaoM` → `sombraChefaoAuraM`, olhos vermelhos
  `olhosSombraM`, paleta fixa `SOMBRA_FIXA`: olho/brilho vermelhos,
  aura/borda roxas, tint quase preto). É a forma da seleção, do VS,
  do retrato (`retratoSombraM`), do HUD, do ending e da luta em
  guarda/andar/pular/apanhar/cair — sempre a mesma pessoa em guarda,
  com escX/escY/inclinação vindos do clip do estilo copiado.
- **No golpe (`sombraGolpe`: atacando e fora do fim de round):**
  vira a silhueta escura do dono do golpe — sprite do `quem` com
  tint 0,93, borda roxa em 4 offsets e olhos vermelhos por cima.
  Ou seja: os quadros do golpe são os do lutador copiado (incluindo
  os desenhos novos aprovados D/C/E dos seis), só escurecidos.
- **Clips/frame data/caixas/dano:** 100% os do estilo copiado
  (`FRAMES[quem]`, clips tick a tick, super de custo 70 e SDM do
  estilo). Troca de estilo a cada 480 frames (8 s) ou ao perder
  1/3 e 2/3 da vida (`atualizarAssombrados`), só quando livre e no
  chão, com taunt curto de 22f, aviso "SOMBRA COPIA: X!" por 170f,
  faíscas e som do estilo novo. Vida absoluta e energia ficam.
- **Exceções visuais dele:** sem fantasma de inbetween
  (`ghostAlpha` desligado pra sombra), smear só na silhueta do
  golpe, rastro/reflexo na forma padrão, esquiva sem giro de sprite
  (a forma padrão não gira). Sons/efeitos de assinatura são os do
  estilo copiado (herda pelo `quem`, como nas levas dos seis).
- **Chefão x jogável:** chefão final do Arcade tem vida x1,6 e
  dano +25% (`chefaoAtivo`, CPU difícil); jogável (depois de zerar,
  0.146.0) e oponente comum têm vida normal do estilo inicial.
  Darkness continua penúltimo adversário; Sombra fecha a escada.

## Plano de integração da folha aprovada (quando o Guigo escolher)

1. **Só com letra aprovada** e conferência de identidade quadro a
   quadro (olhos vermelhos, silhueta escura, sem rosto humano
   inventado, magrinho na proporção do Darkness, uma skin só, sem
   raposa) — mesmo rito das folhas dos seis.
2. **Frames:** gerar 12 quadros `sombra_f60-f71` (6 poses da folha:
   assinatura → preparo → golpe/forma → retorno → guarda + 6
   intermediários por deformação alinhada, fonte única), canvas
   168, como `tools/gerar_frames_<personagem>_<letra>.py` dos outros.
3. **Textura primeiro (o gargalo):** hoje ~30,8/32 MB empacotados
   (`tools/test_orcamento_textura.py`). Um atlas novo RGBA5551
   1024×512 (12 frames) custa +1,0 MB → ~31,8 MB, encostando no
   heap linear. Medir antes de aplicar e escolher com o Guigo:
   (a) atlas menor 1024×256 com 8 frames (+0,5 MB), (b) reduzir
   cenários/fundos mais um degrau sem degradar sprite aprovado, ou
   (c) substituir a forma procedural só nos slots da folha. Atlas
   carrega por último, com fallback pra forma procedural atual se
   faltar memória (sem crash, padrão `imgLut`).
4. **Onde a folha entra:** forma padrão (idle/guarda, entrada,
   taunt da troca de estilo, vitória, seleção, VS, ending) passa a
   desenhar o sprite da folha; **no golpe continua a silhueta do
   estilo copiado** — é a identidade dele (copia o golpe dos outros)
   e preserva frame data/caixas/leitura de todos os golpes. Retrato
   HUD/seleção recortado do frame de guarda da folha, mesmo recorte
   dos outros. Cadeado de bloqueado (0.146.0) continua por cima na
   seleção enquanto não zerar.
5. **Sem campo novo:** PvP v3 (`SNAP_TAM 201`) e replay já levam
   `assombrado` + `quem`; convidado/replay derivam a folha igual.
   Frame data/dano/caixas/balanceamento/super 70 intactos; ticks
   dos clips iguais aos de antes (provar contra backup, como nas
   levas dos seis).
6. **Teste novo** no padrão `test_<personagem>_desenho_<letra>.py`:
   frames conferidos, ticks/caixas idênticos, textura < 32 MB,
   `gfx.zip` íntegro, suíte completa, renders-espelho guardados
   (regra das 3 imagens a cada 3 h), sem upload/link antes da vez
   do Guigo testar.

## Aplicado na 0.150.0 (letra D aprovada em 2026-12-20)

Corpo inteiro, acima do plano de 12 frames: **27 frames
`sombra_f132-f158`** no atlas próprio `sombra` (guarda/
guarda2 da folha D, assinatura/meio, andar x3, correr x3,
pular subir/topo/cair, apanhar x2, cair x2/chão/deitado/
levantar/levantar2, agachar, bloquear, virar de costas,
tonto, garra/retorno D), das folhas de corpo na direção D
(`corpo-andar-pular-apanhar-cair.png`,
`corpo-correr-agachar-bloquear-assinatura.png` e o virar da
`corpo-correr-agachar-bloquear-guarda.png`), recorte por
gradiente em `tools/gerar_frames_sombra_d.py`. Forma padrão
e retrato novos pelo frame do estado
(`sombraFrameDoEstado`), fallback procedural sem o atlas,
golpe segue silhueta do estilo copiado. Textura: atlas
+2,0 MB estimado compensado dividindo `piu2`/`nuscas2`/
`alex2` após o f34 (`piu5`/`nuscas5`/`alex5`, mesmos PNGs):
empacotado estimado ~30,4/32 MB, `gfx.zip` 499. Frame
data/dano/caixas/super 70/PvP/save intactos. Teste
`tools/test_sombra_desenho_d.py`. Sem upload; CI + 3DS
real ainda pendentes — não é a vez do Guigo testar.
