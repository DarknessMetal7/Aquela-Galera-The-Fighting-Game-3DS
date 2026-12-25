#!/usr/bin/env python3
"""Renders-espelho 0.120.0 DARKNESS: CAIR/LEVANTAR
E REACOES COM LEITURA PROPRIA + SONS DE
ASSINATURA DE GARRA/LUA + REFLEXO DA ESQUIVA DO
BATUTA (425-427). Sprites reais de gfx/ + placas
com os numeros do main.c/audio.c -- NAO e captura
do 3DS, guardados (regra 3 imagens/3h)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
ROXO = (168, 85, 247)
OURO = (255, 220, 60)


def font(n, bold=True):
    return ImageFont.truetype(F if bold else FR, n)


def fundo():
    im = Image.new("RGB", (960, 540), (14, 8, 30))
    d = ImageDraw.Draw(im, "RGBA")
    for i in range(18):
        f = i / 17
        d.rectangle([0, i * 30, 960, i * 30 + 31],
                    fill=(14 + int(26 * f), 8,
                          30 + int(44 * (1 - f))))
    d.polygon([(0, 540), (960, 540), (960, 452),
               (0, 452)], fill=(34, 22, 54))
    d.line([(0, 452), (960, 452)], fill=ROXO, width=3)
    # lua cheia atras
    d.ellipse([800, 30, 910, 140], fill=(235, 230, 250))
    d.ellipse([828, 22, 922, 132], fill=(20, 12, 40))
    return im, d


def titulo(d, txt, sub):
    d.text((430, 42), txt, font=font(27),
           fill=(248, 246, 255), anchor="mm")
    d.text((430, 80), sub, font=font(17, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([140, 108, 720, 112], fill=ROXO)


def sprite(im, lut, frame, cx, chao=452, alt=280,
           virar=False, girar=0):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    if virar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    a = int(alt * sp.height / 208)
    larg = int(sp.width * a / sp.height)
    sp = sp.resize((max(larg, 1), max(a, 1)),
                   Image.NEAREST)
    if girar:
        sp = sp.rotate(girar, resample=Image.NEAREST,
                       expand=True)
        im.paste(sp, (cx - sp.width // 2,
                      chao - sp.height // 2 - 60), sp)
        return sp
    im.paste(sp, (cx - larg // 2, chao - a), sp)
    return sp


def reflexo(im, lut, frame, cx, chao=452, alt=280):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    a = int(alt * sp.height / 208)
    larg = int(sp.width * a / sp.height)
    sp = sp.resize((max(larg, 1), max(a, 1)),
                   Image.NEAREST)
    sp = sp.transpose(Image.FLIP_TOP_BOTTOM)
    sp = sp.resize((larg, max(int(a * 0.15), 1)),
                   Image.NEAREST)
    alpha = sp.split()[3].point(lambda v: v * 2 // 5)
    sp.putalpha(alpha)
    im.paste(sp, (cx - larg // 2, chao + 4), sp)


def rotulo(d, x, y, txt, cor=(235, 230, 250)):
    d.text((x, y), txt, font=font(15), fill=cor,
           anchor="mm")


def caixa(d, x0, y0, x1, y1, txt, cor=(250, 204, 21)):
    d.rounded_rectangle([x0, y0, x1, y1], 10,
                        fill=(22, 10, 42, 220),
                        outline=ROXO, width=2)
    d.text(((x0 + x1) // 2, (y0 + y1) // 2), txt,
           font=font(15), fill=cor, anchor="mm")


def rasgo(d, cx, cy, esc=1.0):
    for k in range(3):
        y = cy + (k - 1) * 26 * esc
        d.line([(cx - 60 * esc, y - 18 * esc),
                (cx + 60 * esc, y + 18 * esc)],
               fill=(192, 132, 252, 255),
               width=max(int(6 * esc), 2))


# 425: cair-chao/cair-K.O./levantar dele, 38/38/14
im, d = fundo()
titulo(d, "DARKNESS: CAIR E LEVANTAR DELE",
       "38 + 38 + 14 tempos · tomba fundo, levanta subindo leve")
for cx, fr, txt in [(150, 40, "apanhar 20t"),
                    (350, 43, "cair-chão 38t"),
                    (550, 25, "chão / K.O. 38t"),
                    (740, 26, "levantar 14t")]:
    sprite(im, "darkness", fr, cx, alt=250)
    rotulo(d, cx, 140, txt, (216, 180, 254))
caixa(d, 60, 462, 470, 502,
      "apanhar/bloquear dele: 20/20/16/16 tempos")
caixa(d, 490, 462, 900, 502,
      "caixa idêntica à base · sem sprite novo")
rotulo(d, 480, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "425-darkness-cair-levantar-dele.png")

# 426: sons de assinatura de garra/lua
im, d = fundo()
titulo(d, "SONS DO DARKNESS: GARRA E LUA",
       "9 buffers novos · entrada e vitória dele, sem genérico")
sprite(im, "darkness", 15, 250, alt=300)
rasgo(d, 420, 250, 1.1)
rotulo(d, 250, 140, "garra: rasgo de 3 riscos",
       (216, 180, 254))
sprite(im, "darkness", 45, 700, alt=300)
for k, h in enumerate([40, 70, 55, 95, 60, 110, 75]):
    x = 560 + k * 42
    d.rectangle([x, 452 - h, x + 22, 452],
                fill=(168, 85, 247, 200))
rotulo(d, 700, 140, "vitória: sinos da lua",
       (216, 180, 254))
caixa(d, 60, 462, 470, 502,
      "whiff/impacto/defesa/super/SDM/MAX dele")
caixa(d, 490, 462, 900, 502,
      "convidado/replay ouve igual · sem voz")
rotulo(d, 480, 524, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "426-sons-darkness-garra-lua.png")

# 427: reflexo da esquiva do Batuta corrigido
im, d = fundo()
titulo(d, "REFLEXO NO PISO: ESQUIVA SEM REFLETIR",
       "Batuta rolando não reflete girando · igual aos outros 5")
sprite(im, "darkness", 0, 270, alt=300)
reflexo(im, "darkness", 0, 270, alt=300)
rotulo(d, 195, 168, "em pé: reflexo normal",
       (216, 180, 254))
sprite(im, "batuta", 42, 690, alt=280, girar=-50)
rotulo(d, 690, 168, "Batuta rolando: sem reflexo",
       (216, 180, 254))
caixa(d, 60, 504, 900, 534,
      "antes: só a esquiva dele refletia girando · "
      "agora: os 6 sem reflexo no rolo")
rotulo(d, 480, 128, "render-espelho · não é captura do 3DS",
       (216, 180, 254))
im.save(OUT / "427-reflexo-esquiva-batuta.png")
print("renders 425-427 ok")
