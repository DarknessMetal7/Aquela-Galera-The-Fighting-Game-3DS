#!/usr/bin/env python3
"""Renders-espelho 0.80.0 MARCADOR DE ESPELHO J1/J2
(308-310). Desenha os sprites reais de gfx/ com o
selo na geometria do codigo (pilula 52x26 em y=458,
setinha ate y=448, J1 azul/J2 vermelho) -- NAO e
captura do 3DS, guardados (regra 3 imagens/3h)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
AZUL = (56, 189, 248)
VERM = (248, 113, 113)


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
    d.polygon([(0, 540), (960, 540), (960, 452), (0, 452)],
              fill=(38, 26, 58))
    d.line([(0, 452), (960, 452)], fill=(147, 82, 255),
           width=3)
    return im, d


def titulo(d, txt, sub):
    d.text((480, 42), txt, font=font(36),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 82), sub, font=font(18, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 102, 780, 106], fill=(147, 82, 255))


def sprite(im, nome, cx, chao=452, alt=300, espelho=False,
           sombra=False):
    sp = Image.open(BASE / "gfx" / nome).convert("RGBA")
    larg = int(sp.width * alt / sp.height)
    sp = sp.resize((larg, alt), Image.NEAREST)
    if espelho:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    if sombra:
        alfa = sp.getchannel("A")
        sil = Image.new("RGBA", sp.size, (7, 4, 14, 255))
        sil.putalpha(alfa)
        sp = sil
    im.paste(sp, (cx - larg // 2, chao - alt), sp)
    return larg


def selo(d, cx, rotulo, cor):
    """Geometria do desenharMarcadorEspelho (0.80.0)."""
    d.polygon([(cx - 9, 458), (cx + 9, 458), (cx, 448)],
              fill=cor)
    d.rectangle([cx - 26, 458, cx + 26, 484],
                fill=(8, 2, 20), outline=cor, width=3)
    d.text((cx, 471), rotulo, font=font(19),
           fill=cor, anchor="mm")


def sombra_chao(d, cx):
    d.ellipse([cx - 76, 442, cx + 76, 463],
              fill=(10, 6, 22))


# 308: espelho Darkness x Darkness cruzando de lado
im, d = fundo()
titulo(d, "ESPELHO: QUEM É QUEM?",
       "mesmo personagem dos dois lados ganha selo J1/J2")
sombra_chao(d, 330)
sombra_chao(d, 630)
sprite(im, "darkness_f30.png", 330, alt=310)
sprite(im, "darkness_f30.png", 630, alt=310, espelho=True)
selo(d, 330, "J1", AZUL)
selo(d, 630, "J2", VERM)
d.text((480, 518), "selo no chão sob os pés, seguindo o x "
       "mesmo no ar — sem palette swap", font=font(18, False),
       fill=(235, 230, 250), anchor="mm")
im.save(OUT / "308-marcador-espelho-darkness-j1-j2.png")

# 309: Assombrado x Assombrado (silhuetas iguais)
im, d = fundo()
titulo(d, "ASSOMBRADO × ASSOMBRADO",
       "silhueta contra silhueta também ganha selo")
sombra_chao(d, 330)
sombra_chao(d, 630)
sprite(im, "darkness_f30.png", 330, alt=310, sombra=True)
sprite(im, "darkness_f30.png", 630, alt=310, espelho=True,
       sombra=True)
# olhos vermelhos do Assombrado (aprox. do desenho)
for cx, s in ((330, 1), (630, -1)):
    for dx in (10, 24):
        d.ellipse([cx + s * dx - 3, 196, cx + s * dx + 3, 202],
                  fill=(255, 60, 60))
selo(d, 330, "J1", AZUL)
selo(d, 630, "J2", VERM)
d.text((480, 518), "Darkness × Assombrado não marca: "
       "a silhueta já distingue", font=font(18, False),
       fill=(235, 230, 250), anchor="mm")
im.save(OUT / "309-marcador-espelho-assombrado-j1-j2.png")

# 310: luta normal sem selo + tabela de casos
im, d = fundo()
titulo(d, "LUTA NORMAL: SEM SELO",
       "o marcador só aparece no espelho, sem poluir")
sombra_chao(d, 250)
sombra_chao(d, 710)
sprite(im, "darkness_f30.png", 250, alt=290)
sprite(im, "alex_f30.png", 710, alt=290, espelho=True)
casos = [("mesmo personagem", "MARCA", AZUL),
         ("sombra × sombra", "MARCA", AZUL),
         ("personagens diferentes", "não marca",
          (190, 180, 215)),
         ("Darkness × Assombrado", "não marca",
          (190, 180, 215)),
         ("Alex sumido", "não entrega", (190, 180, 215))]
d.rectangle([300, 150, 660, 150 + 34 * len(casos) + 16],
            fill=(8, 2, 20), outline=(147, 82, 255), width=2)
for k, (nome, veredito, cor) in enumerate(casos):
    y = 176 + k * 34
    d.text((320, y), nome, font=font(15, False),
           fill=(235, 230, 250), anchor="lm")
    d.text((640, y), veredito, font=font(15),
           fill=cor, anchor="rm")
d.text((480, 518), "só desenho: frame data, dano, caixas, "
       "PvP e replay intactos", font=font(18, False),
       fill=(235, 230, 250), anchor="mm")
im.save(OUT / "310-marcador-espelho-luta-normal-sem-selo.png")
print("renders 308-310 ok")
