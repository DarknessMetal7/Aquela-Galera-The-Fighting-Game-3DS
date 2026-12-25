#!/usr/bin/env python3
"""Renders-espelho 0.24.0 (NAO e captura do 3DS): estilos
KOF por mecanica sem copiar asset -- Batuta potente com
armadura (sem onda), Nuscas giratorio (sem computador/
erro), Piu atrapalhado, Mushi judo, Alex sumico pras
costas. Mesmos overlays/cores do main.c
(desenharEstiloM), sprites/cenario reais do gfx/,
expressoes por acao, Batuta 1.06 largura x0.88."""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import (GFX, BOLD, CHAO, altura, palco,
                               sombra, impacto, hud, salvar)
from gerar_renders_v22 import colar2, faixa, rotulo, SOCO, ESP, CHUTE
from gerar_renders_v23 import expressao, garras

random.seed(24)
ALT = {q: altura(e) for q, e in
       enumerate((1.02, 1.06, 1.0, 0.88, 1.06, 1.04))}
ROSTO_X = (24, 26, 24, 20, 26, 24)
NEUTRO = (0, 0, 100, 100, 0)


def placas(tela, cx, alt, virado=1):
    d = ImageDraw.Draw(tela, "RGBA")
    cy = CHAO - alt * 0.55
    for k in range(3):
        px, py = cx + virado * (34 + k * 10), cy - 62 + k * 40
        d.polygon([(px, py), (px + virado * 20, py + 18),
                   (px, py + 38)], fill=(249, 115, 22, 190))
        d.line([px, py, px + virado * 20, py + 18],
               fill=(255, 220, 130, 230), width=4)


def arcos_giro(tela, cx, alt, cy=None):
    d = ImageDraw.Draw(tela, "RGBA")
    cy = CHAO - alt * 0.55 if cy is None else cy
    for k in range(3):
        a0 = 0.8 + k * 2.09
        for raio, cor, larg in ((alt * 0.34, (74, 222, 128, 215), 6),
                                (alt * 0.27, (190, 242, 200, 180), 4)):
            pts = [(cx + math.cos(a0 + 1.25 * i / 12) * raio,
                    cy + math.sin(a0 + 1.25 * i / 12) * raio * 0.92)
                   for i in range(13)]
            d.line(pts, fill=cor, width=larg)


def arco_judo(tela, cx, alt, virado=1):
    d = ImageDraw.Draw(tela, "RGBA")
    cy = CHAO - alt * 0.55
    a0, a1 = (-1.0, 0.5) if virado > 0 else (2.14, 3.64)
    for raio, cor, larg in ((alt * 0.22, (255, 220, 60, 220), 7),
                            (alt * 0.16, (255, 255, 255, 170), 4)):
        pts = [(cx + virado * 72 + math.cos(a0 + (a1 - a0) * i / 16) * raio,
                cy + math.sin(a0 + (a1 - a0) * i / 16) * raio * 0.92)
               for i in range(17)]
        d.line(pts, fill=cor, width=larg)


def fumaca(tela, cx, alt):
    d = ImageDraw.Draw(tela, "RGBA")
    for k in range(5):
        px = cx + ((k % 3) - 1) * 30
        py = CHAO - alt * (0.30 + 0.14 * (k // 3) + 0.05 * (k % 3))
        d.ellipse([px - 26, py - 16, px + 26, py + 16],
                  fill=(200, 190, 220, 105 - k * 12))


def estrelas(tela, cx, alt):
    d = ImageDraw.Draw(tela, "RGBA")
    hy = CHAO - alt * 0.72
    for k in range(4):
        a = 0.6 + k * 1.57
        px, py = cx + math.cos(a) * 44, hy + math.sin(a) * 15
        d.line([px - 8, py, px + 8, py], fill=(250, 204, 21, 235), width=4)
        d.line([px, py - 8, px, py + 8], fill=(250, 204, 21, 235), width=4)


def cena94():
    # Batuta Punho Potente com armadura: Darkness acerta e
    # NAO interrompe (metade do dano); sem a onda naquela versao
    tela = palco()
    sombra(tela, 400, 68); sombra(tela, 620)
    colar2(tela, "batuta_f19.png", 19, 400, ALT[1], ESP[2], larg=.88)
    colar2(tela, "darkness_f15.png", 15, 620, ALT[0], SOCO[2],
           virado=-1, flash=True)
    placas(tela, 400, ALT[1])
    expressao(tela, 400, ALT[1], ROSTO_X[1], "esforco")
    expressao(tela, 620, ALT[0], ROSTO_X[0], "esforco", virado=-1)
    impacto(tela, 505, CHAO - 210, -1, 0.9, (255, 170, 60))
    hud(tela, "BATUTA", "DARKNESS",
        "RENDER-ESPELHO 0.24.0 - X Punho Potente: armadura, sem onda",
        hp=(0.97, 0.82))
    salvar(tela, "94-batuta-potente-armadura.png")


def cena95():
    # Nuscas Giro Samambaia quebra a chama do Darkness
    tela = palco()
    sombra(tela, 420); sombra(tela, 660)
    colar2(tela, "nuscas_f19.png", 19, 420, ALT[2], ESP[3])
    colar2(tela, "darkness_f19.png", 19, 660, ALT[0], ESP[2], virado=-1)
    arcos_giro(tela, 420, ALT[2])
    expressao(tela, 420, ALT[2], ROSTO_X[2], "esforco")
    expressao(tela, 660, ALT[0], ROSTO_X[0], "tensao", virado=-1)
    d = ImageDraw.Draw(tela, "RGBA")
    for k in range(4):  # chama das trevas quebrando no giro
        d.polygon([(560 + k * 16, 190 + k * 26),
                   (600 + k * 14, 205 + k * 24),
                   (566 + k * 16, 218 + k * 26)],
                  fill=(139, 92, 246, 210 - k * 35))
    impacto(tela, 540, CHAO - 215, 1, 0.85, (74, 222, 128))
    hud(tela, "NUSCAS", "DARKNESS",
        "RENDER-ESPELHO 0.24.0 - X Giro Samambaia quebra projetil",
        hp=(1.0, 0.9))
    salvar(tela, "95-nuscas-giro-quebra-projetil.png")


def cena96():
    # Piu atrapalhado: pandeiro critico e tropeco (cai,
    # estrelas na cabeca, suor do esforco)
    tela = palco("cenario_treino.png")
    sombra(tela, 340, 56); sombra(tela, 640, 68)
    colar2(tela, "piu_f25.png", 25, 340, ALT[3] * 0.60, NEUTRO)
    colar2(tela, "batuta_f20.png", 20, 640, ALT[1], NEUTRO,
           virado=-1, larg=.88, flash=True)
    estrelas(tela, 205, ALT[3] * 0.55)
    expressao(tela, 640, ALT[1], ROSTO_X[1], "dor", virado=-1)
    impacto(tela, 575, CHAO - 205, 1, 1.25, (250, 204, 21))
    rotulo(tela, 575, CHAO - 300, "CRITICO!", (250, 204, 21), 30)
    hud(tela, "PIU", "BATUTA",
        "RENDER-ESPELHO 0.24.0 - Piu atrapalhado: critico e tropeco",
        hp=(0.92, 0.8), combo="1 ACERTO!")
    salvar(tela, "96-piu-atrapalhado-tropeco.png")


def cena97():
    # Mushi Arremesso de Judo: Batuta lancado pra cima
    tela = palco()
    sombra(tela, 420); sombra(tela, 615, 52)
    colar2(tela, "mushi_f19.png", 19, 420, ALT[4], ESP[2])
    colar2(tela, "batuta_f20.png", 20, 625, ALT[1], NEUTRO,
           virado=-1, larg=.88, chao=CHAO - 44, flash=True)
    arco_judo(tela, 420, ALT[4])
    expressao(tela, 420, ALT[4], ROSTO_X[4], "esforco")
    impacto(tela, 545, CHAO - 255, 1, 1.15, (255, 220, 60))
    hud(tela, "MUSHI", "BATUTA",
        "RENDER-ESPELHO 0.24.0 - Cima+X Arremesso de Judo (25)",
        hp=(1.0, 0.78))
    salvar(tela, "97-mushi-arremesso-judo.png")


def cena98():
    # Alex Sumico pras Costas: fumaca onde estava, ele
    # atras do Darkness atacando
    tela = palco()
    sombra(tela, 280); sombra(tela, 545); sombra(tela, 765, 60)
    fumaca(tela, 280, ALT[5])
    colar2(tela, "darkness_f20.png", 20, 545, ALT[0], NEUTRO,
           flash=True)
    colar2(tela, "alex_f19.png", 19, 765, ALT[5], ESP[2], virado=-1)
    expressao(tela, 545, ALT[0], ROSTO_X[0], "dor")
    expressao(tela, 765, ALT[5], ROSTO_X[5], "esforco", virado=-1)
    impacto(tela, 635, CHAO - 215, -1, 1.05, (255, 140, 60))
    hud(tela, "DARKNESS", "ALEX",
        "RENDER-ESPELHO 0.24.0 - Frente+X Sumico pras Costas (20)",
        hp=(0.84, 1.0))
    salvar(tela, "98-alex-sumico-costas.png")


def cena99():
    # Mushi Tremor no Chao baixo: Darkness pula por cima
    tela = palco("cenario_treino.png")
    sombra(tela, 360); sombra(tela, 640, 56)
    colar2(tela, "mushi_f19.png", 19, 360, ALT[4], ESP[2])
    colar2(tela, "darkness_f11.png", 11, 640, ALT[0], NEUTRO,
           virado=-1, chao=CHAO - 52)
    expressao(tela, 360, ALT[4], ROSTO_X[4], "esforco")
    d = ImageDraw.Draw(tela, "RGBA")
    px = 520
    d.ellipse([px - 34, 430, px + 34, 450], fill=(198, 178, 150, 150))
    d.ellipse([px - 20, 422, px + 20, 437], fill=(226, 204, 170, 170))
    for k in range(3):
        raio = 32 + k * 28
        pts = [(px + math.cos(-0.9 + 1.8 * i / 12) * raio,
                440 + math.sin(-0.9 + 1.8 * i / 12) * raio * 0.30)
               for i in range(13)]
        d.line(pts, fill=(217, 164, 65, 225 - k * 55), width=5)
    hud(tela, "MUSHI", "DARKNESS",
        "RENDER-ESPELHO 0.24.0 - X Tremor no Chao: baixo, pula por cima",
        hp=(1.0, 1.0))
    salvar(tela, "99-mushi-tremor-chao.png")


def cena100():
    # tela inferior do Nuscas (textos iguais ao main.c)
    tela = Image.new("RGBA", (960, 540), (12, 7, 28, 255))
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([160, 30, 800, 510], fill=(16, 10, 36, 255),
                outline=(139, 92, 246, 255), width=3)
    retrato = Image.open(GFX / "nuscas_f29.png").convert("RGBA")
    w, h = retrato.size
    retrato = retrato.crop((int(w * .12), 0, int(w * .88),
                            int(h * .36))).resize((104, 104))
    d.rectangle([172, 42, 284, 154], outline=(250, 204, 21, 255), width=4)
    tela.alpha_composite(retrato, (176, 46))
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((300, 52), "NUSCAS SAMAMBAIA",
           font=ImageFont.truetype(BOLD, 27), fill="white")
    d.text((300, 90), "Samambaia - Giratorio Samambaia",
           font=ImageFont.truetype(BOLD, 21), fill=(216, 180, 254))
    d.text((300, 120), "Roupa: Camiseta Verde",
           font=ImageFont.truetype(BOLD, 21), fill=(250, 204, 21))
    linhas = ["MOVIMENTOS DELE:",
              "A soco  B chute (agachado = baixo)",
              "X  GIRO SAMAMBAIA: avanca girando, quebra projetil",
              "Cima+X  Agarrao Giratorio (20): gira e lanca",
              "Frente+X  Chute Giratorio alto (20)",
              "Tras+X  Recuo Giratorio invuln. (20)",
              "Baixo+X  Golpe forte (50)",
              "Y  Provocacao serio girando (+energia)",
              "Giratorio serio: giro quebra projetil",
              "Tempos: soco 4/3/8 chute 7/4/12 esp 8/8/12"]
    for i, linha in enumerate(linhas):
        cor = (250, 204, 21) if i == 0 else \
            (74, 222, 128) if i == len(linhas) - 1 else \
            (216, 180, 254) if "Giro" in linha or "Giratorio" in linha \
            else (255, 255, 255)
        tam = 20 if len(linha) > 44 else 22
        d.text((182, 176 + i * 32),
               font=ImageFont.truetype(BOLD, tam), fill=cor, text=linha)
    faixa(tela, "RENDER-ESPELHO 0.24.0 - tela inferior: "
                "comandos do Nuscas giratorio em pt-BR")
    salvar(tela, "100-comandos-nuscas-baixo.png")


if __name__ == "__main__":
    cena94(); cena95(); cena96(); cena97(); cena98(); cena99(); cena100()
