#!/usr/bin/env python3
"""Renders-espelho 0.24.1 (NAO e captura do 3DS): Punho
Sísmico do Batuta de volta -- X onda/projetil medio com
arcos laranja/vermelho (mesma geometria/cores do main.c,
dentro da hitbox 26x26), Prensa/Guarda/Agarrao Potente
mantidos, tela inferior do Batuta em pt-BR com o nome
novo. Sprites/cenario reais do gfx/, Batuta 1.06 x0.88
(tamanho do Mushi), expressoes por acao."""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import (GFX, BOLD, CHAO, altura, palco,
                               sombra, hud, salvar)
from gerar_renders_v22 import colar2, faixa, ESP
from gerar_renders_v23 import expressao

random.seed(241)
ALT = {q: altura(e) for q, e in
       enumerate((1.02, 1.06, 1.0, 0.88, 1.06, 1.04))}
ROSTO_X = (24, 26, 24, 20, 26, 24)
NEUTRO = (0, 0, 100, 100, 0)


def onda_sismica(tela, px, py, dirp=1):
    """Espelho do desenho quem==1 do main.c: nucleo claro
    alongado + 3 arcos abrindo pra frente (raios 34/24/15,
    centro px-6*dirp, angulos -1.05..1.05) + brasas atras."""
    d = ImageDraw.Draw(tela, "RGBA")
    for raio, cor, larg in ((34, (220, 60, 30, 225), 6),
                            (24, (249, 115, 22, 240), 7),
                            (15, (255, 180, 60, 245), 6)):
        pts = []
        for i in range(25):
            a = -1.05 + 2.10 * i / 24
            pts.append((px - dirp * 6 + dirp * math.cos(a) * raio,
                        py + math.sin(a) * raio * 0.92))
        d.line(pts, fill=cor, width=larg)
    d.polygon([(px + dirp * 24, py), (px - dirp * 16, py - 11),
               (px - dirp * 22, py)], fill=(255, 214, 130, 255))
    d.polygon([(px + dirp * 24, py), (px - dirp * 22, py),
               (px - dirp * 16, py + 11)], fill=(255, 190, 90, 255))
    d.polygon([(px + dirp * 13, py), (px - dirp * 8, py - 5),
               (px - dirp * 12, py)], fill=(255, 246, 220, 255))
    d.polygon([(px + dirp * 13, py), (px - dirp * 12, py),
               (px - dirp * 8, py + 5)], fill=(255, 246, 220, 255))
    for e2 in range(4):
        ex = px - dirp * (26 + e2 * 9)
        ey = py + math.sin(e2 * 1.9) * 13
        r = 3.0 - e2 * 0.5
        d.ellipse([ex - r, ey - r, ex + r, ey + r],
                  fill=(249, 140, 50, 160 - e2 * 32))


def cena101():
    # Batuta solta o Punho Sísmico: onda em voo na altura
    # do peito (py = 452-52*2.25, igual ao projetil medio),
    # Darkness em guarda esperando defender em pe
    tela = palco()
    sombra(tela, 340, 68); sombra(tela, 720)
    colar2(tela, "batuta_f19.png", 19, 340, ALT[1], ESP[2], larg=.88)
    colar2(tela, "darkness_f00.png", 0, 720, ALT[0], NEUTRO,
           virado=-1)
    expressao(tela, 340, ALT[1], ROSTO_X[1], "esforco")
    expressao(tela, 720, ALT[0], ROSTO_X[0], "tensao", virado=-1)
    onda_sismica(tela, 590, 452 - 52 * 2.25)
    hud(tela, "BATUTA", "DARKNESS",
        "RENDER-ESPELHO 0.24.1 - X Punho Sísmico: a onda de volta",
        hp=(1.0, 1.0))
    salvar(tela, "101-batuta-punho-sismico.png")


def cena102():
    # tela inferior do Batuta (textos iguais ao main.c)
    tela = Image.new("RGBA", (960, 540), (12, 7, 28, 255))
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([160, 30, 800, 510], fill=(16, 10, 36, 255),
                outline=(139, 92, 246, 255), width=3)
    retrato = Image.open(GFX / "batuta_f29.png").convert("RGBA")
    w, h = retrato.size
    retrato = retrato.crop((int(w * .12), 0, int(w * .88),
                            int(h * .36))).resize((104, 104))
    d.rectangle([172, 42, 284, 154], outline=(250, 204, 21, 255), width=4)
    tela.alpha_composite(retrato, (176, 46))
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((300, 52), "BATUTA, O BARBUDO",
           font=ImageFont.truetype(BOLD, 27), fill="white")
    d.text((300, 90), "O Barbudo - Potencia Death Metal Punk",
           font=ImageFont.truetype(BOLD, 21), fill=(216, 180, 254))
    d.text((300, 120), "Roupa: Classico",
           font=ImageFont.truetype(BOLD, 21), fill=(250, 204, 21))
    linhas = ["MOVIMENTOS DELE:",
              "A soco  B chute (agachado = baixo)",
              "X  PUNHO SÍSMICO: onda que avanca (forte 50)",
              "Cima+X  Agarrao Potente: nao defende, lanca",
              "Frente+X  Prensa Potente armadura (20)",
              "Tras+X  Guarda Potente postura (20)",
              "Baixo+X  Golpe forte (50)",
              "Y  Provocacao gutural (+energia, so provoca)",
              "Potente: Prensa/Agarrao com armadura, vida 130",
              "Tempos: soco 6/4/12 chute 10/4/18 esp 11/1/20"]
    for i, linha in enumerate(linhas):
        cor = (250, 204, 21) if i == 0 else \
            (74, 222, 128) if i == len(linhas) - 1 else \
            (255, 170, 80) if "SÍSMICO" in linha else \
            (216, 180, 254) if "Potente" in linha \
            else (255, 255, 255)
        tam = 20 if len(linha) > 44 else 22
        d.text((182, 176 + i * 32),
               font=ImageFont.truetype(BOLD, tam), fill=cor, text=linha)
    faixa(tela, "RENDER-ESPELHO 0.24.1 - tela inferior: "
                "comandos do Batuta em pt-BR")
    salvar(tela, "102-comandos-batuta-baixo.png")


if __name__ == "__main__":
    cena101(); cena102()
