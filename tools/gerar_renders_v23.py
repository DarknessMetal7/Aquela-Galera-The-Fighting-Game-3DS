#!/usr/bin/env python3
"""Renders-espelho 0.23.0 (NAO e captura do 3DS): Garras
das Trevas do Darkness em sequencia de 3 (rasgo, cruzado,
gancho lancador) com as MESMAS curvas de bezier, cores e
ancoras de expressao do main.c (desenharGarrasM /
desenharExpressaoM), sprites/cenario reais do gfx/.
Darkness magrinho cabelao roxo, Batuta 1.06 largura x0.88
(tamanho do Mushi), sem raposa, sem bola roxa, logo/
banner/icone intocados. Expressoes 83-88 ja conferidas."""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import (GFX, BOLD, CHAO, altura, palco,
                               sombra, impacto, hud, salvar)
from gerar_renders_v22 import colar2, faixa, rotulo, SOCO

random.seed(23)
ALT_D = altura(1.02)   # Darkness
ALT_B = altura(1.06)   # Batuta = Mushi
CURVA = [((-55, -52), (95, -42), (165, 48)),    # rasgo desce
         ((-60, 62), (100, 52), (160, -72)),    # cruzado sobe
         ((30, 82), (138, 2), (98, -128))]      # gancho vertical


def garras(tela, cx, alt, etapa, esc=1.0, virado=1, prog=1.0):
    """espelho de desenharGarrasM: 3 fitas curvas afunilando"""
    d = ImageDraw.Draw(tela, "RGBA")
    hx = cx + virado * alt * 0.14
    hy = CHAO - alt * (0.60 if etapa == 2 else 0.66)
    curva = CURVA[etapa - 1]
    for g in (-1, 0, 1):
        pts = []
        for seg in range(9):
            t = seg / 8.0
            if t > prog and seg > 0:
                break
            u = 1 - t
            bx = (u*u*curva[0][0] + 2*u*t*curva[1][0]
                  + t*t*curva[2][0]) * esc
            by = (u*u*curva[0][1] + 2*u*t*curva[1][1]
                  + t*t*curva[2][1]) * esc
            pts.append((hx + virado * bx + virado * g * 10 * esc,
                        hy + by + g * 27 * esc, t))
        for (x1, y1, t), (x2, y2, _) in zip(pts, pts[1:]):
            esp = (15 - 12 * t) * (1.15 if g == 0 else 0.9) * esc
            d.line([x1, y1, x2, y2], fill=(18, 6, 38, 180),
                   width=max(2, int(esp + 7 * esc)))
            d.line([x1, y1, x2, y2], fill=(139, 92, 246, 235),
                   width=max(2, int(esp)))
            d.line([x1, y1, x2, y2], fill=(233, 213, 255, 235),
                   width=max(1, int(esp * 0.42)))


def expressao(tela, cx, alt, quem_x, expr, virado=1):
    """espelho de desenharExpressaoM (ancoras do main.c)"""
    d = ImageDraw.Draw(tela, "RGBA")
    fx_off, olho_frac, boca_frac = quem_x, 0.862, 0.817
    if expr == "esforco":
        fx_off, olho_frac, boca_frac = quem_x - 7, 0.812, 0.760
    elif expr == "tensao":
        fx_off, olho_frac, boca_frac = quem_x - 4, 0.838, 0.795
    elif expr == "dor":
        fx_off, olho_frac, boca_frac = -(quem_x - 6), 0.848, 0.808
    fx = cx + virado * fx_off
    olho_y = CHAO - alt * olho_frac
    boca_y = CHAO - alt * boca_frac
    escuro = (46, 26, 18, 255)
    sob_y = olho_y - 14
    if expr == "sorriso":
        d.line([fx - virado*10, sob_y - 2, fx + virado*10,
                sob_y - 4], fill=escuro, width=4)
    elif expr == "serio":
        d.line([fx - virado*10, sob_y, fx + virado*10, sob_y + 1],
               fill=escuro, width=4)
    else:
        d.line([fx - virado*11, sob_y - 5, fx + virado*10,
                sob_y + 4], fill=escuro, width=5)
    if expr == "dor":
        d.line([fx - virado*8, olho_y - 3, fx + virado*9,
                olho_y + 3], fill=escuro, width=4)
    if expr == "sorriso":
        d.line([fx - virado*12, boca_y - 3, fx, boca_y + 5],
               fill=escuro, width=4)
        d.line([fx, boca_y + 5, fx + virado*13, boca_y - 5],
               fill=escuro, width=4)
    elif expr in ("esforco", "dor"):
        w, h = (18, 14) if expr == "dor" else (15, 11)
        d.ellipse([fx - w/2, boca_y - h/2, fx + w/2, boca_y + h/2],
                  fill=(96, 28, 26, 255))
        d.line([fx - w/2 + 2, boca_y - h/2 + 2, fx + w/2 - 2,
                boca_y - h/2 + 2], fill=(245, 240, 230, 255),
               width=3)
    elif expr == "tensao":
        d.rectangle([fx - 9, boca_y - 3, fx + 9, boca_y + 3],
                    fill=(240, 235, 225, 255))
        d.line([fx - 10, boca_y - 4, fx + 10, boca_y - 4],
               fill=escuro, width=3)
        d.line([fx - 10, boca_y + 4, fx + 10, boca_y + 4],
               fill=escuro, width=3)
    else:
        d.line([fx - virado*9, boca_y, fx + virado*10, boca_y + 1],
               fill=escuro, width=4)


def cena89():
    tela = palco()
    sombra(tela, 330)
    sombra(tela, 575, 68)
    colar2(tela, "darkness_f15.png", 15, 330, ALT_D, SOCO[2])
    colar2(tela, "batuta_f20.png", 20, 575, ALT_B, (0, 0, 100, 100, 0),
           virado=-1, larg=.88, flash=True)
    expressao(tela, 330, ALT_D, 24, "esforco")
    expressao(tela, 575, ALT_B, 26, "dor", virado=-1)
    garras(tela, 330, ALT_D, 1)
    impacto(tela, 540, CHAO - 215, 1, 1.0, (168, 85, 247))
    hud(tela, "DARKNESS", "BATUTA",
        "RENDER-ESPELHO 0.23.0 - garra 1 RASGO: Frente+X (20)",
        hp=(1.0, .94), combo="1 ACERTO!")
    salvar(tela, "89-garra-rasgo.png")


def cena90():
    tela = palco()
    sombra(tela, 345)
    sombra(tela, 590, 68)
    colar2(tela, "darkness_f15.png", 15, 345, ALT_D, SOCO[3])
    colar2(tela, "batuta_f21.png", 21, 590, ALT_B, (0, 0, 100, 100, 0),
           virado=-1, larg=.88, flash=True)
    expressao(tela, 345, ALT_D, 24, "esforco")
    expressao(tela, 590, ALT_B, 26, "dor", virado=-1)
    garras(tela, 345, ALT_D, 2)
    impacto(tela, 552, CHAO - 250, 1, 1.0, (168, 85, 247))
    hud(tela, "DARKNESS", "BATUTA",
        "RENDER-ESPELHO 0.23.0 - garra 2 CRUZADO: repete Frente+X",
        hp=(1.0, .88), combo="2 ACERTOS!")
    salvar(tela, "90-garra-cruzado.png")


def cena91():
    tela = palco()
    sombra(tela, 355)
    sombra(tela, 600, 52)
    colar2(tela, "darkness_f15.png", 15, 355, ALT_D, SOCO[3])
    # Batuta lancado pra cima pelo gancho (pes fora do chao)
    colar2(tela, "batuta_f20.png", 20, 610, ALT_B, (0, 0, 100, 100, 0),
           virado=-1, larg=.88, chao=CHAO - 68, flash=True)
    expressao(tela, 355, ALT_D, 24, "esforco")
    garras(tela, 355, ALT_D, 3)
    impacto(tela, 520, CHAO - 295, 1, 1.15, (168, 85, 247))
    hud(tela, "DARKNESS", "BATUTA",
        "RENDER-ESPELHO 0.23.0 - garra 3 GANCHO: lanca e derruba",
        hp=(1.0, .79), combo="3 ACERTOS!")
    salvar(tela, "91-garra-gancho-lancador.png")


def cena92():
    tela = palco("cenario_treino.png")
    nomes = ["1 RASGO 5/4/9", "2 CRUZADO 6/4/10",
             "3 GANCHO 7/5/14"]
    for i, cx in enumerate((175, 480, 785)):
        sombra(tela, cx, 52)
        colar2(tela, "darkness_f15.png", 15, cx, 252, SOCO[2 + (i > 0)])
        # ancora da expressao na altura do painel
        d = ImageDraw.Draw(tela, "RGBA")
        fx, olho_y = cx + 12, CHAO - 252 * 0.812
        boca_y = CHAO - 252 * 0.760
        d.line([fx - 8, olho_y - 18, fx + 7, olho_y - 11],
               fill=(46, 26, 18, 255), width=4)
        d.ellipse([fx - 6, boca_y - 5, fx + 6, boca_y + 5],
                  fill=(96, 28, 26, 255))
        garras(tela, cx, 252, i + 1, esc=0.62)
        rotulo(tela, cx, CHAO + 24, nomes[i], (216, 180, 254), 20)
        if i < 2:
            rotulo(tela, cx + 152, 250, ">", (250, 204, 21), 44)
    faixa(tela, "RENDER-ESPELHO 0.23.0 - sequencia da garra: "
                "tocou, repete Frente+X (buffer 8f)")
    salvar(tela, "92-garra-sequencia.png")


def cena93():
    # tela inferior 320x240 ampliada x2, textos iguais ao main.c
    tela = Image.new("RGBA", (960, 540), (12, 7, 28, 255))
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([160, 30, 800, 510], fill=(16, 10, 36, 255),
                outline=(139, 92, 246, 255), width=3)
    retrato = Image.open(GFX / "darkness_f29.png").convert("RGBA")
    w, h = retrato.size
    retrato = retrato.crop((int(w * .12), 0, int(w * .88),
                            int(h * .36))).resize((104, 104))
    d.rectangle([172, 42, 284, 154], outline=(250, 204, 21, 255),
                width=4)
    tela.alpha_composite(retrato, (176, 46))
    d = ImageDraw.Draw(tela, "RGBA")
    f1 = ImageFont.truetype(BOLD, 27)
    f2 = ImageFont.truetype(BOLD, 21)
    d.text((300, 52), "DARKNESS OF THE MOON", font=f1, fill="white")
    d.text((300, 90), "Of The Moon - Magia das Trevas", font=f2,
           fill=(216, 180, 254))
    d.text((300, 120), "Roupa: Trevas Profundas", font=f2,
           fill=(250, 204, 21))
    linhas = ["MOVIMENTOS DELE:",
              "A soco  B chute (agachado = baixo)",
              "X  TREVA: chama/garra das trevas (30)",
              "Cima+X  Teleporte das Trevas (20)",
              "Frente+X x3  Garra: rasgo>cruzado>gancho (20)",
              "Tras+X  Passo Sombrio invuln. (20)",
              "Baixo+X  Golpe forte (50)",
              "Y  Provocacao sombrio (+energia, provoca)",
              "Tocou? repete Frente+X p/ emendar a garra",
              "Garra tempos: rasgo 5/4/9 cruzado 6/4/10 gancho 7/5/14"]
    for i, linha in enumerate(linhas):
        cor = (250, 204, 21) if i == 0 else \
            (74, 222, 128) if i == len(linhas) - 1 else \
            (216, 180, 254) if "Garra" in linha or "Tocou" in linha \
            else (255, 255, 255)
        tam = 20 if len(linha) > 44 else 22
        d.text((182, 176 + i * 32), linha,
               font=ImageFont.truetype(BOLD, tam), fill=cor)
    faixa(tela, "RENDER-ESPELHO 0.23.0 - tela inferior: "
                "comandos da garra em pt-BR")
    salvar(tela, "93-comandos-garra-baixo.png")


if __name__ == "__main__":
    cena89(); cena90(); cena91(); cena92(); cena93()
