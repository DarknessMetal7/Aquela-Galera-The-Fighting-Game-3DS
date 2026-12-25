#!/usr/bin/env python3
"""Darkness 3DS -- quadros intermediarios editados a mao
(2026-12-21, Nova Regra padrao profissional integral;
decisao do Guigo: completar os que faltam, um personagem
de cada vez, sem refazer os aprovados).

Sem pose nova e sem mudar o personagem aprovado (folha D):
rosto e maos em garra ficam intactos; o que se desenha e
movimento secundario -- mechas do cabelao cacheado roxo e
dobras/barra do casaco -- sobre as poses D aprovadas.

1) Slots existentes sem uso nos clips reaproveitados (zero
   PNG novo, zero area de atlas nova, mesmo canvas):
   - darkness_f19.png (211x202, FR_D_GARRAS_AGACH_MAO): intermediario
     garras->agachado a partir do f68 (FR_D_MEIO_GARRAS_
     AGACH), sem o efeito roxo antigo do slot.
   - darkness_f39.png (178x208, FR_D_CRUZADO2_MAO): intermediario do
     cruzado2 a partir do f65 (FR_D_CRUZADO2), sem a esfera
     roxa antiga do slot. Nunca projetil roxo, nunca punho
     fechado, magrinho, uma skin.
   Os tokens novos so entram nos clips proprios
   do Darkness (estilo 0); os f19/f39 dos outros lutadores
   nao sao tocados e nenhum clip deles le esses tokens.
2) Meios D existentes editados no lugar (mesmo canvas):
   f66/f67/f68/f71 ganham mechas/dobras desenhadas, para o
   intermediario nao ser so deformacao da folha.

Backup previo em mobile/tools/backup-darkness-completar-
2026-12-21/3ds/. Rodar de novo sobre os originais do backup
reproduz os mesmos PNGs (deterministico).
"""
from pathlib import Path

from PIL import Image, ImageDraw

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BACKUP = (BASE.parent / "mobile" / "tools" /
          "backup-darkness-completar-2026-12-21" / "3ds")

CABELO_CLARO = (112, 72, 152, 255)
CABELO_MEDIO = (78, 44, 116, 255)
CABELO_ESCURO = (48, 24, 76, 255)
CASACO_LUZ = (72, 64, 92, 255)
CASACO_SOMBRA = (22, 18, 34, 255)


def curva(d, p0, p1, p2, cor, largura=2):
    """Traco curvo desenhado ponto a ponto (bezier quadratica)."""
    ant = None
    for i in range(41):
        t = i / 40.0
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        if ant:
            d.line([ant, (x, y)], fill=cor, width=largura)
        ant = (x, y)


def mechas_e_dobras(im, esc=1.0, dx=0.0, dy=0.0, forte=False):
    """Mechas do cabelao (massa a esquerda, y 0-58 na fonte
    168) e dobras da cauda do casaco (esquerda, y 82-138).
    Nao toca rosto (x>58,y<38) nem maos."""
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    w = 2 if forte else 2

    def P(x, y):
        return (dx + x * esc, dy + y * esc)

    # mechas claras acompanhando o cacheado, pontas pra tras
    curva(d, P(52, 6), P(30, 10), P(16, 26), CABELO_CLARO, w)
    curva(d, P(48, 16), P(26, 22), P(14, 40), CABELO_MEDIO, w)
    curva(d, P(50, 28), P(30, 36), P(20, 54), CABELO_CLARO, w)
    curva(d, P(44, 40), P(28, 48), P(24, 62), CABELO_ESCURO, w)
    if forte:
        # pontas soltas do cabelao voando pra tras (secundario)
        curva(d, P(22, 30), P(8, 34), P(2, 46), CABELO_MEDIO, w)
        curva(d, P(26, 46), P(12, 52), P(6, 64), CABELO_ESCURO, w)
        curva(d, P(56, 4), P(40, 2), P(28, 8), CABELO_CLARO, w)
    # dobras da cauda do casaco
    curva(d, P(46, 84), P(32, 104), P(18, 126), CASACO_LUZ, w)
    curva(d, P(54, 88), P(42, 108), P(32, 130), CASACO_SOMBRA, w)
    curva(d, P(38, 92), P(26, 110), P(12, 128), CASACO_SOMBRA, w)
    if forte:
        curva(d, P(60, 92), P(50, 112), P(44, 134), CASACO_LUZ, w)
        curva(d, P(30, 100), P(18, 116), P(6, 132), CASACO_LUZ, w)
    # traco so dentro da silhueta aprovada: nada flutuando
    alfa = im.getchannel("A")
    overlay.putalpha(overlay.getchannel("A").point(
        lambda a: a))
    from PIL import ImageChops
    overlay.putalpha(ImageChops.multiply(
        overlay.getchannel("A"), alfa))
    im.alpha_composite(overlay)
    return im


def slot(novo, fonte, canvas):
    """Pose D aprovada no canvas do slot sem uso, centrada,
    pes na base, + mechas/dobras desenhadas."""
    origem = BACKUP / fonte
    im = Image.open(origem if origem.exists()
                    else GFX / fonte).convert("RGBA")
    esc = canvas[1] / im.height
    im = im.resize((round(im.width * esc), canvas[1]),
                   Image.LANCZOS)
    fundo = Image.new("RGBA", canvas, (0, 0, 0, 0))
    dx = (canvas[0] - im.width) / 2.0
    fundo.alpha_composite(im, (round(dx), 0))
    mechas_e_dobras(fundo, esc=esc, dx=dx, forte=True)
    # limpa respingo isolado da escala (componente <10px)
    alfa = fundo.getchannel("A")
    px = alfa.load()
    vistos, pilha = set(), []
    for y in range(fundo.height):
        for x in range(fundo.width):
            if px[x, y] > 10 and (x, y) not in vistos:
                comp, pilha = [], [(x, y)]
                vistos.add((x, y))
                while pilha:
                    cx, cy = pilha.pop()
                    comp.append((cx, cy))
                    for viz in ((cx+1, cy), (cx-1, cy),
                                (cx, cy+1), (cx, cy-1)):
                        if (0 <= viz[0] < fundo.width
                                and 0 <= viz[1] < fundo.height
                                and viz not in vistos
                                and px[viz] > 10):
                            vistos.add(viz)
                            pilha.append(viz)
                if len(comp) < 10:
                    for cx, cy in comp:
                        fundo.putpixel((cx, cy), (0, 0, 0, 0))
    fundo.save(GFX / novo)
    print(novo, fundo.size, "de", fonte)


def meio_editado(nome):
    """Edita o meio D no lugar a partir do backup (idempotente)."""
    origem = BACKUP / nome
    im = Image.open(origem if origem.exists()
                    else GFX / nome).convert("RGBA")
    mechas_e_dobras(im, forte=False)
    im.save(GFX / nome)
    print(nome, im.size, "mechas/dobras")


if __name__ == "__main__":
    slot("darkness_f19.png", "darkness_f68.png", (211, 202))
    slot("darkness_f39.png", "darkness_f65.png", (178, 208))
    for nome in ("darkness_f66.png", "darkness_f67.png",
                 "darkness_f68.png", "darkness_f71.png"):
        meio_editado(nome)
