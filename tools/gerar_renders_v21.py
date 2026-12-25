#!/usr/bin/env python3
"""Renders-espelho 0.21.0 (NAO e captura do 3DS): cenas novas
do mixup baixo/alto, varrida, barra fantasma+combo, agarrao
pesado e comandos novos. Sprites/cenarios reais do gfx/,
geometria virtual 960x540 do main.c, Batuta escala 1.06
largura x0.88, Darkness magrinho, sem bola roxa."""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX, OUT = BASE / "gfx", BASE / "renders"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHAO = 452
random.seed(21)

def altura(esc):
    return 350.0 * (1.0 + (esc - 1.0) * 0.55)

def palco(cenario="cenario_bar.png"):
    fundo = Image.open(GFX / cenario).convert("RGBA")
    tela = fundo.resize((960, 540), Image.NEAREST)
    tela.alpha_composite(Image.new("RGBA", (960, 540), (8, 4, 18, 82)))
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, CHAO, 960, 540], fill=(16, 9, 28, 238))
    d.line([0, CHAO, 960, CHAO], fill=(255, 220, 150, 150), width=3)
    return tela

def sombra(tela, cx, larg=76):
    camada = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    for i in range(4, -1, -1):
        w = larg * (55 + i * 13) // 100 * 2
        d.ellipse([cx - w // 2, CHAO + 2, cx + w // 2, CHAO + 16 + i * 3],
                  fill=(2, 0, 8, 40 + i * 22))
    tela.alpha_composite(camada)

def colar(tela, nome, cx, alt, virado=1, frac=1.0, larg=1.0,
          squash=1.0, flash=False, dy=0):
    im = Image.open(GFX / nome).convert("RGBA")
    h = int(alt * frac * squash)
    w = int(im.width * (alt * frac) / im.height * larg)
    im = im.resize((w, h), Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if flash:
        branco = Image.new("RGBA", im.size, (255, 255, 255, 255))
        branco.putalpha(im.getchannel("A"))
        im = Image.blend(im, branco, 0.32)
    x, y = int(cx - w / 2), int(CHAO - h + dy)
    sil = Image.new("RGBA", im.size, (6, 3, 12, 255))
    sil.putalpha(im.getchannel("A"))
    for dx, dyy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
        tela.alpha_composite(sil, (x + dx, y + dyy))
    tela.alpha_composite(im, (x, y))
    return x, y, w, h

def impacto(tela, x, y, dir_=1, forca=1.0, cor=(250, 204, 21)):
    d = ImageDraw.Draw(tela, "RGBA")
    # anel fino
    r = 34 * forca
    d.ellipse([x - r, y - r * 0.72, x + r, y + r * 0.72],
              outline=cor + (190,), width=3)
    # lascas triangulares em cone
    for _ in range(int(14 * forca)):
        ang = random.uniform(-0.95, 0.75)
        dist = random.uniform(16, 58) * forca
        px = x + dir_ * math.cos(ang) * dist
        py = y + math.sin(ang) * dist
        d.polygon([(px + dir_ * 16, py + 3), (px, py - 4), (px, py + 7)],
                  fill=(255, 255, 255, 235) if random.random() < .3
                  else cor + (235,))
    # nucleo alongado na direcao do golpe, miolo branco
    comp, alt = 46 * forca, 13 * forca
    d.polygon([(x + dir_ * comp, y), (x - dir_ * comp * .2, y - alt),
               (x - dir_ * comp * .65, y), (x - dir_ * comp * .2, y + alt)],
              fill=cor + (245,))
    d.polygon([(x + dir_ * comp * .58, y), (x, y - alt * .52),
               (x - dir_ * comp * .38, y), (x, y + alt * .52)],
              fill=(255, 255, 255, 255))

def hud(tela, esq, dir_, rotulo, hp=(1.0, 1.0), fantasma=None,
        combo=None):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 74], fill=(3, 2, 12, 195))
    for lado, frac in enumerate(hp):
        x = 28 if lado == 0 else 532
        d.rectangle([x, 14, x + 400, 52], fill=(74, 12, 16, 255),
                    outline=(178, 186, 205, 255), width=3)
        if fantasma and fantasma[lado] > frac:
            gw = 400 * fantasma[lado]
            gx = x if lado == 0 else x + 400 - gw
            d.rectangle([gx, 14, gx + gw, 52], fill=(255, 240, 210, 170))
        fw = 400 * frac
        fx = x if lado == 0 else x + 400 - fw
        cor = (62, 205, 105) if frac > .5 else (245, 190, 32) \
            if frac > .25 else (232, 52, 52)
        d.rectangle([fx, 14, fx + fw, 52], fill=cor + (255,))
    d.rectangle([436, 6, 524, 80], fill=(8, 6, 20, 240),
                outline=(250, 204, 21, 255), width=3)
    d.text((480, 16), "60", font=ImageFont.truetype(BOLD, 44),
           fill="white", anchor="ma")
    f = ImageFont.truetype(BOLD, 27)
    d.text((36, 82), esq, font=f, fill="white")
    d.text((924, 82), dir_, font=f, fill="white", anchor="ra")
    if combo:
        d.text((810, 150), combo, font=ImageFont.truetype(BOLD, 38),
               fill=(250, 204, 21), anchor="ma",
               stroke_width=3, stroke_fill=(90, 40, 0))
    d.rectangle([0, 498, 960, 540], fill=(5, 3, 16, 225))
    d.text((480, 506), rotulo, font=ImageFont.truetype(BOLD, 21),
           fill=(216, 180, 254), anchor="ma")

def salvar(tela, nome):
    tela.convert("RGB").save(OUT / nome)
    print(nome)

def cena71():
    # soco BAIXO do Darkness nas pernas; Alex defendeu em pe (errado)
    tela = palco("cenario_treino.png")
    sombra(tela, 320); sombra(tela, 478)
    colar(tela, "darkness_f15.png", 355, altura(1.02), 1, .9183,
          squash=.72)
    colar(tela, "alex_f20.png", 478, altura(1.04), -1, .9375,
          flash=True)
    d = ImageDraw.Draw(tela, "RGBA")
    # caixas do treino: vermelho baixo, verde corpo
    d.rectangle([400, CHAO - 152, 458, CHAO - 52],
                fill=(235, 60, 60, 70), outline=(235, 60, 60, 255), width=3)
    d.rectangle([442, CHAO - 300, 516, CHAO - 6],
                outline=(74, 222, 128, 220), width=3)
    impacto(tela, 448, CHAO - 112, 1, 1.0)
    hud(tela, "DARKNESS", "ALEX",
        "RENDER-ESPELHO 0.21.0 - soco baixo: so defende baixo+tras",
        hp=(1.0, .92))
    salvar(tela, "71-mixup-soco-baixo.png")

def cena72():
    # chute ALTO do Batuta; Nuscas defendeu agachado (errado)
    tela = palco()
    sombra(tela, 315, 70); sombra(tela, 505)
    colar(tela, "batuta_f17.png", 340, altura(1.06), 1, .9615, larg=.88)
    colar(tela, "nuscas_f23.png", 505, altura(1.0), -1, .7788,
          flash=True)
    impacto(tela, 442, CHAO - 232, 1, 1.0, (249, 115, 22))
    hud(tela, "BATUTA", "NUSCAS",
        "RENDER-ESPELHO 0.21.0 - chute alto: so defende em pe",
        hp=(1.0, .88))
    salvar(tela, "72-mixup-chute-alto.png")

def cena73():
    # varrida do Piu derrubando o Mushi
    tela = palco()
    sombra(tela, 330, 62); sombra(tela, 545, 92)
    colar(tela, "piu_f17.png", 330, altura(.88), 1, .9615, squash=.72)
    colar(tela, "mushi_f24.png", 545, altura(1.06), -1, .6587, dy=6)
    d = ImageDraw.Draw(tela, "RGBA")
    for i in range(16):  # poeira da queda
        x = 470 + random.uniform(-30, 150)
        y = CHAO - random.uniform(0, 26)
        r = random.uniform(8, 24)
        d.ellipse([x - r, y - r * .4, x + r, y + r * .4],
                  fill=(198, 178, 150, 95))
    impacto(tela, 402, CHAO - 158, 1, 1.25)
    hud(tela, "PIU", "MUSHI",
        "RENDER-ESPELHO 0.21.0 - varrida agachado+B derruba",
        hp=(.95, .74))
    salvar(tela, "73-varrida-derruba.png")

def cena74():
    # combo da CPU + barra fantasma escorrendo + timer certo
    tela = palco()
    sombra(tela, 350); sombra(tela, 492)
    colar(tela, "darkness_f20.png", 350, altura(1.02), 1, .9375,
          flash=True)
    colar(tela, "alex_f15.png", 492, altura(1.04), -1, .9183)
    impacto(tela, 352, CHAO - 262, -1, 1.1, (255, 90, 40))
    hud(tela, "DARKNESS", "ALEX",
        "RENDER-ESPELHO 0.21.0 - dano fantasma e combo dos dois lados",
        hp=(.45, .82), fantasma=(.68, .90), combo="4 ACERTOS!")
    salvar(tela, "74-fantasma-combo.png")

def cena75():
    # agarrao/ombrada do Batuta: impacto PESADO grande
    tela = palco()
    sombra(tela, 345, 70); sombra(tela, 510)
    colar(tela, "batuta_f19.png", 345, altura(1.06), 1, .9712, larg=.88)
    colar(tela, "mushi_f20.png", 510, altura(1.06), -1, .9375,
          flash=True)
    impacto(tela, 448, CHAO - 238, 1, 1.55, (249, 115, 22))
    hud(tela, "BATUTA", "MUSHI",
        "RENDER-ESPELHO 0.21.0 - agarrao pesado, impacto grande",
        hp=(.9, .68))
    salvar(tela, "75-agarrao-pesado.png")

def cena76():
    # comandos novos (pausa) em pt-BR
    tela = palco("cenario_treino.png")
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 540], fill=(0, 0, 0, 165))
    d.rectangle([90, 40, 870, 500], fill=(14, 7, 30, 242),
                outline=(250, 204, 21, 255), width=3)
    d.text((480, 58), "COMANDOS", font=ImageFont.truetype(BOLD, 42),
           fill=(250, 204, 21), anchor="ma")
    linhas = [
        "Tras defende alto/medio - baixo+tras defende baixo",
        "Agachado+A/B baixo - chute em pe alto - buffer 8f",
        "Frente frente + segurar = corrida - soltar derrapa",
        "Tras tras = recuo rapido invulneravel curto",
        "A soco - B chute - X esp. - Y provocacao",
        "Baixo+X golpe forte (50) - Cima+X golpe unico",
        "Frente+X / Tras+X golpe direcional (20 cada)",
        "DARKNESS chama/garra das trevas - BATUTA onda",
        "ASSOMBRADO: X alterna a silhueta e usa o poder dela",
    ]
    for i, ln in enumerate(linhas):
        d.text((480, 126 + i * 34), ln,
               font=ImageFont.truetype(BOLD, 23),
               fill=(216, 180, 254) if i >= 7 else (255, 255, 255),
               anchor="ma")
    d.rectangle([380, 442, 580, 490], fill=(109, 40, 217, 255),
                outline=(250, 204, 21, 255), width=3)
    d.text((480, 452), "VOLTAR (B)", font=ImageFont.truetype(BOLD, 26),
           fill="white", anchor="ma")
    d.text((480, 508), "RENDER-ESPELHO 0.21.0 - comandos em pt-BR",
           font=ImageFont.truetype(BOLD, 19),
           fill=(170, 155, 205), anchor="ma")
    salvar(tela, "76-comandos-novos.png")

if __name__ == "__main__":
    cena71(); cena72(); cena73(); cena74(); cena75(); cena76()
