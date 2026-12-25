#!/usr/bin/env python3
"""Renders-espelho 0.74.0 BLINDAGEM (290-292).
Paineis desenhados por codigo explicando a blindagem
com sprites reais de gfx/ (aprovados) -- NAO e captura
do 3DS, guardados (regra 3 imagens/3h)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(n, bold=True):
    return ImageFont.truetype(F if bold else FR, n)


def fundo():
    im = Image.new("RGB", (960, 540), (16, 10, 34))
    d = ImageDraw.Draw(im)
    for i in range(18):
        f = i / 17
        d.rectangle([0, i * 30, 960, i * 30 + 31],
                    fill=(16 + int(30 * f), 10,
                          34 + int(40 * (1 - f))))
    d.polygon([(0, 540), (420, 540), (240, 380),
               (0, 380)], fill=(60, 16, 40))
    return im, d


def titulo(d, txt, sub):
    d.text((480, 52), txt, font=font(40),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 96), sub, font=font(20, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 118, 780, 122], fill=(147, 82, 255))


def caixa(d, x, y, w, h, cab, linhas, cor):
    d.rounded_rectangle([x, y, x + w, y + h], 14,
                        fill=(24, 16, 48),
                        outline=cor, width=3)
    d.text((x + w // 2, y + 30), cab, font=font(23),
           fill=cor, anchor="mm")
    for i, ln in enumerate(linhas):
        d.text((x + 22, y + 72 + i * 34), ln,
               font=font(19, False),
               fill=(235, 230, 250), anchor="lm")


def sprite(im, nome, x, y, alt=300, espelho=False):
    sp = Image.open(BASE / "gfx" / nome).convert("RGBA")
    larg = int(sp.width * alt / sp.height)
    sp = sp.resize((larg, alt), Image.NEAREST)
    if espelho:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (x, y), sp)


def rodape(d, txt):
    d.text((480, 512), txt, font=font(17, False),
           fill=(170, 155, 205), anchor="mm")


# 290 save atomico
im, d = fundo()
titulo(d, "BLINDAGEM 0.74.0 — SAVE",
       "paridade Mobile 0.81.0 · nenhum arquivo bom se perde")
caixa(d, 40, 150, 400, 210, "ANTES (furo)",
      ["caminho atômico falhava e o",
       "fallback truncava o principal",
       "bom direto — bateria caindo aí",
       "perdia placar e opções"],
      (235, 90, 90))
caixa(d, 520, 150, 400, 210, "AGORA",
      [".tmp conferido → gira .bak →",
       "renomeia; falhou, restaura e",
       "não toca no principal bom.",
       "Direto só se ele nem existe"],
      (82, 230, 142))
caixa(d, 40, 385, 880, 95, "5 ARQUIVOS, 1 CAMINHO SÓ",
      ["RFPT3 · RFDS1 desafios · RFBG1 boneco · RFSV1 recorde · RFAC1 acessib."],
      (255, 196, 48))
rodape(d, "render-espelho guardado · não é captura do 3DS")
im.save(OUT / "290-blindagem-save-atomico.png")

# 291 pvp flood
im, d = fundo()
titulo(d, "BLINDAGEM 0.74.0 — PvP",
       "flood de pacotes não trava mais o quadro")
sprite(im, "darkness_f00.png", 60, 210, 280)
sprite(im, "alex_f00.png", 790, 210, 280, espelho=True)
caixa(d, 265, 145, 430, 230, "TETO POR QUADRO",
      ["legítimo: ~2 pacotes/quadro",
       "(input + snapshot a 60fps)",
       "teto novo: 24/quadro no TCP",
       "(UDS já tinha 16) — o resto",
       "espera no buffer de 4 KB"],
      (147, 82, 255))
caixa(d, 265, 385, 430, 95, "PROTOCOLO v3 INTACTO",
      ["amigo em versão antiga continua jogando"],
      (82, 230, 142))
rodape(d, "render-espelho guardado · não é captura do 3DS")
im.save(OUT / "291-blindagem-pvp-flood.png")

# 292 replay + parser
im, d = fundo()
titulo(d, "BLINDAGEM 0.74.0 — REPLAY E LEITURA",
       "número gigante no SD não é mais comportamento indefinido")
caixa(d, 40, 150, 430, 230, "LEITURA SEM sscanf",
      ["parser próprio com teto de",
       "dígitos nos 5 arquivos:",
       "99999999999999999999 é",
       "recusado inteiro → .bak ou",
       "padrão, nunca meio arquivo"],
      (255, 196, 48))
caixa(d, 490, 150, 430, 230, "REPLAY CLAMPADO",
      ["buscar/aplicar quadro com",
       "índice preso na faixa;",
       "sem memória pro principal,",
       "tenta o .bak menor em vez",
       "de desistir do replay"],
      (82, 230, 142))
sprite(im, "mushi_f00.png", 445, 388, 105)
rodape(d, "render-espelho guardado · não é captura do 3DS")
im.save(OUT / "292-blindagem-replay-parser.png")
print("renders 290-292 gerados")
