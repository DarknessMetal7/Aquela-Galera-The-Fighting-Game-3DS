#!/usr/bin/env python3
"""Renders-espelho 0.24.4 (NAO e captura do 3DS): HUD retrato
Opcao A do Guigo (2026-12-17) - retrato quadrado FIXO 80x80
virtuais abaixo da ponta externa da barra, moldura amarela
(esquerda)/vermelha (direita), fundo roxo escuro, nome ao
lado. Geometria exata do main.c, retratos reais
gfx/retrato_*.png (64x64) e sprites reais do gfx/."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import (GFX, BOLD, altura, palco, sombra,
                               salvar, colar)

ALT = altura(1.02)  # todos na proporcao do Darkness (0.24.3)
AMARELO = (250, 204, 21)
VERMELHO = (248, 113, 113)
ARQ = ("darkness", "batuta", "nuscas", "piu", "mushi", "alex")
NOMES = ("DARKNESS", "BATUTA", "NUSCAS", "PIU", "MUSHI", "ALEX")


def retrato(tela, quem, x, y, lado, moldura, esp=False):
    """Igual ao retratoM: moldura, fundo roxo escuro e o
    retrato 64x64 em contain (escala unica, sem esticar)."""
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([x - 3, y - 3, x + lado + 3, y + lado + 3],
                fill=moldura + (255,))
    d.rectangle([x - 1, y - 1, x + lado + 1, y + lado + 1],
                fill=(10, 5, 24, 255))
    d.rectangle([x, y, x + lado, y + lado], fill=(26, 12, 48, 255))
    if quem is None:  # Assombrado: busto da sombra por codigo
        cx = x + lado / 2
        vir = -1 if cx > 480 else 1
        d.ellipse([cx - lado * .36, y + lado * .06,
                   cx + lado * .36, y + lado * .94],
                  fill=(60, 10, 110, 58))
        d.polygon([(cx - lado * .46, y + lado),
                   (cx - lado * .18, y + lado * .58),
                   (cx + lado * .46, y + lado)], fill=(10, 6, 22, 255))
        d.polygon([(cx - lado * .18, y + lado * .58),
                   (cx + lado * .18, y + lado * .58),
                   (cx, y + lado * .82)], fill=(96, 32, 150, 120))
        d.polygon([(cx - vir * lado * .12, y + lado * .16),
                   (cx - vir * lado * .42, y + lado * .24),
                   (cx - vir * lado * .14, y + lado * .34)],
                  fill=(7, 4, 14, 255))
        d.ellipse([cx - lado * .21, y + lado * .05,
                   cx + lado * .21, y + lado * .57],
                  fill=(7, 4, 14, 255))
        ey = y + lado * .32
        d.line([cx + vir * 2, ey, cx + vir * lado * .16, ey - 3],
               fill=(255, 70, 70, 255), width=max(3, lado // 18))
        return
    im = Image.open(GFX / f"retrato_{ARQ[quem]}.png").convert("RGBA")
    inner = lado - 4
    im = im.resize((inner, inner), Image.LANCZOS)
    if esp:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    tela.alpha_composite(im, (int(x) + 2, int(y) + 2))


def barra(tela, lado, frac):
    """barraVidaM: x28/532 y16 w400 h40 inclinada 24."""
    d = ImageDraw.Draw(tela, "RGBA")
    x = 28 if lado == 0 else 532
    incl = 24 if lado == 0 else -24

    def para(px, py, pw, ph, pincl):
        return [(px + pincl, py), (px + pw, py),
                (px + pw - pincl, py + ph), (px, py + ph)] \
            if pincl >= 0 else \
            [(px, py), (px + pw + pincl, py),
             (px + pw, py + ph), (px - pincl, py + ph)]

    d.polygon(para(x - 4, 12, 408, 48, incl), fill=(178, 186, 205, 255))
    d.polygon(para(x - 2, 14, 404, 44, incl), fill=(40, 34, 58, 255))
    d.polygon(para(x, 16, 400, 40, incl), fill=(74, 12, 16, 255))
    fw = 400 * frac
    fx = x if lado == 0 else x + 400 - fw
    d.polygon(para(fx, 16, fw, 40, incl * frac), fill=(62, 205, 105, 255))
    for i in range(1, 10):
        d.rectangle([x + 40 * i - 1, 16, x + 40 * i + 1, 56],
                    fill=(0, 0, 0, 80))


def hud_a(tela, esq, dir_, nome_esq, nome_dir, hp=(1.0, 1.0),
          sub_esq="", sub_dir="", combo=None, timer="87"):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 70], fill=(3, 2, 12, 170))
    barra(tela, 0, hp[0]); barra(tela, 1, hp[1])
    d.rectangle([436, 8, 524, 82], fill=(8, 6, 20, 235),
                outline=AMARELO + (255,), width=3)
    d.text((480, 24), timer, font=ImageFont.truetype(BOLD, 46),
           fill="white", anchor="ma", stroke_width=2,
           stroke_fill=(60, 40, 0))
    # Opcao A: retrato 80x80 abaixo da ponta externa + nome ao lado
    retrato(tela, esq, 24, 62, 80, AMARELO)
    retrato(tela, dir_, 856, 62, 80, VERMELHO, esp=True)
    d.rectangle([110, 64, 388, 106], fill=(3, 2, 12, 178))
    d.rectangle([572, 64, 850, 106], fill=(3, 2, 12, 178))
    d.rectangle([110, 64, 388, 67], fill=AMARELO + (120,))
    d.rectangle([572, 64, 850, 67], fill=(235, 60, 60, 120))
    f = ImageFont.truetype(BOLD, 27)
    d.text((114, 72), nome_esq, font=f, fill="white",
           stroke_width=2, stroke_fill="black")
    d.text((846, 72), nome_dir, font=f, fill="white", anchor="ra",
           stroke_width=2, stroke_fill="black")
    fs = ImageFont.truetype(BOLD, 17)
    if sub_esq:
        d.text((114, 108), sub_esq, font=fs, fill=AMARELO,
               stroke_width=2, stroke_fill="black")
    if sub_dir:
        d.text((846, 108), sub_dir, font=fs, fill=AMARELO, anchor="ra",
               stroke_width=2, stroke_fill="black")
    if combo:
        d.text((150, 148), combo, font=ImageFont.truetype(BOLD, 36),
               fill=AMARELO, anchor="ma", stroke_width=3,
               stroke_fill=(90, 40, 0))
    # energia embaixo + pausa no centro (fora do retrato)
    for lado in (0, 1):
        ex = 24 if lado == 0 else 624
        d.rectangle([ex, 498, ex + 312, 526], fill=(8, 16, 34, 255),
                    outline=(150, 162, 190, 255), width=3)
        d.rectangle([ex + 4, 502, ex + 200, 522], fill=(56, 189, 248, 255))
        d.text((ex + 14 if lado == 0 else ex + 306, 502), "ENERGIA 64",
               font=ImageFont.truetype(BOLD, 17), fill=(190, 230, 255),
               anchor="la" if lado == 0 else "ra")
    d.rectangle([452, 486, 508, 526], fill=(20, 10, 38, 220),
                outline=(139, 92, 246, 255), width=2)
    d.text((480, 494), "II", font=ImageFont.truetype(BOLD, 24),
           fill="white", anchor="ma")


def rotulo(tela, texto):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 452, 960, 484], fill=(5, 3, 16, 200))
    d.text((480, 458), texto, font=ImageFont.truetype(BOLD, 20),
           fill=(216, 180, 254), anchor="ma")


def cena111():
    tela = palco()
    sombra(tela, 330, 77); sombra(tela, 640, 77)
    colar(tela, "darkness_f00.png", 330, ALT, 1, 1.0)
    colar(tela, "batuta_f00.png", 640, ALT, -1, 1.0)
    hud_a(tela, 0, 1, "DARKNESS", "BATUTA", hp=(0.82, 0.64),
          sub_esq="3 ACERTOS!", sub_dir="PONTOS 012500")
    rotulo(tela, "RENDER-ESPELHO 0.24.4 - HUD retrato Opcao A "
                 "(fixo, abaixo da barra)")
    salvar(tela, "111-hud-retrato-opcao-a.png")


def cena112():
    # elenco inteiro no quadrado Opcao A (incl. Assombrado)
    tela = palco("cenario_treino.png")
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 540], fill=(8, 4, 18, 120))
    for i in range(7):
        cx = 78 + i * 134
        moldura = AMARELO if i % 2 == 0 else VERMELHO
        retrato(tela, i if i < 6 else None, cx - 56, 150, 112,
                moldura, esp=i >= 4)
        nome = NOMES[i] if i < 6 else "ASSOMBRADO"
        d.text((cx, 282), nome, font=ImageFont.truetype(BOLD, 17),
               fill="white", anchor="ma", stroke_width=2,
               stroke_fill="black")
        # tamanho real do HUD (80 virtuais) embaixo, p/ conferir
        retrato(tela, i if i < 6 else None, cx - 40, 330, 80,
                moldura, esp=i >= 4)
    d.text((480, 70), "RETRATO FIXO DO HUD - OPCAO A",
           font=ImageFont.truetype(BOLD, 36), fill="white",
           anchor="ma", stroke_width=3, stroke_fill=(60, 30, 90))
    d.text((480, 112), "rosto/ombros 64x64 nativo, sem esticar, "
                       "sem animar - embaixo no tamanho do HUD",
           font=ImageFont.truetype(BOLD, 19), fill=(216, 180, 254),
           anchor="ma")
    rotulo(tela, "RENDER-ESPELHO 0.24.4 - elenco + Assombrado "
                 "no retrato Opcao A")
    salvar(tela, "112-retratos-elenco-assombrado.png")


def cena113():
    # 3 vs 3: chips abaixo do retrato (y150), Assombrado a direita
    tela = palco()
    sombra(tela, 320, 77); sombra(tela, 650, 77)
    colar(tela, "piu_f00.png", 320, ALT, 1, 1.0)
    colar(tela, "mushi_f20.png", 650, ALT, -1, 0.9375, flash=True)
    hud_a(tela, 3, None, "PIU", "ASSOMBRADO", hp=(0.9, 0.55),
          sub_esq="ARCADE 3 VS 3", sub_dir="O CHEFAO", timer="42")
    d = ImageDraw.Draw(tela, "RGBA")
    times = ((0, (3, 0, 2)), (1, (None, 4, 5)))
    larg = (324 - 8) / 3
    for lado, time in times:
        for k, quem in enumerate(time):
            x = (28 if lado == 0 else 608) + k * (larg + 4)
            moldura = AMARELO if lado == 0 else VERMELHO
            d.rectangle([x, 150, x + larg, 192],
                        fill=(12, 6, 28, 205),
                        outline=(moldura if k == 0 else (90, 70, 130))
                        + (255,), width=2)
            retrato(tela, quem, x + 3, 153, 34, moldura, esp=bool(lado))
            nome = NOMES[quem] if quem is not None else "ASSOMB."
            d.text((x + 40, 160), nome,
                   font=ImageFont.truetype(BOLD, 11), fill="white")
    rotulo(tela, "RENDER-ESPELHO 0.24.4 - 3 vs 3: chips abaixo "
                 "do retrato, Assombrado no quadrado")
    salvar(tela, "113-hud-3vs3-assombrado.png")


if __name__ == "__main__":
    cena111(); cena112(); cena113()
