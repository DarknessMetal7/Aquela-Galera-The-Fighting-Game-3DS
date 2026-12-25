#!/usr/bin/env python3
"""Renders-espelho 190-192 (0.43.0 CENARIOS VIVOS, NAO sao
capturas do 3DS): espelham as constantes/formulas do
desenharCenarioM (plateia com ola, barris, faiscas,
giroflex, reflexo neon no piso) com fundo e sprites reais
do gfx/. 190 Usina viva em excitacao, 191 detalhe
barris/faiscas/reflexo, 192 plateia em 3 tempos + Terror/
Pratica."""
import math
import re
from contextlib import contextmanager
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
src = (BASE / "source" / "main.c").read_text()
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LUT = ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]
ROSA = (255, 45, 149)
CIANO = (34, 211, 238)
OURO = (250, 204, 21)
VERDE = (74, 222, 128)

# constantes lidas do fonte (espelho fiel)
assert '#define VERSAO_JOGO "0.43.0"' in src
N_FAISCAS = int(re.search(r"USINA_FAISCAS_POR_CABO (\d+)",
                          src).group(1))
N_CONFETE = int(re.search(r"USINA_CONFETE_N (\d+)",
                          src).group(1))


@contextmanager
def camada(tela):
    """Desenho com alpha misturado (o Draw do PIL substitui
    o alpha em vez de misturar; sem isto o fundo some)."""
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    yield ImageDraw.Draw(ov, "RGBA")
    tela.alpha_composite(ov)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(nome, fnum, altura, virado=1, tint=None):
    im = Image.open(GFX / f"{nome}_f{fnum:02d}.png") \
        .convert("RGBA")
    esc = altura / im.height
    im = im.resize((max(1, round(im.width * esc)), altura),
                   Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if tint:  # mistura com a cor do veu da plateia
        cor, forca = tint
        camada = Image.new("RGBA", im.size, cor + (255,))
        camada.putalpha(im.getchannel("A"))
        im = Image.blend(im, camada, forca)
    return im


def colar(tela, im, cx, pes):
    tela.alpha_composite(im, (round(cx - im.width / 2),
                              round(pes - im.height)))


def fundo(nome):
    im = Image.open(GFX / nome).convert("RGBA")
    im = im.resize((1114, 627), Image.LANCZOS)  # zoom 1.16
    tela = im.crop((77, 54, 77 + 960, 54 + 540))
    with camada(tela) as d:
        d.rectangle((0, 0, 960, 540), fill=(4, 2, 12, 52))
        d.rectangle((0, 330, 960, 540), fill=(2, 1, 8, 36))
    return tela


def letreiro(tela, fc):
    letras = [("101", "101", "101", "101", "111"),
              ("111", "100", "111", "001", "111"),
              ("111", "010", "010", "010", "111"),
              ("101", "111", "111", "101", "101"),
              ("010", "101", "111", "101", "101")]
    bloco, x0, y0 = 18, 480 - (5 * 4 * 18 - 18) / 2, 58
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    falha = (fc // 26) % 23 == 0
    for li in range(5):
        for ln in range(5):
            for col in range(3):
                if letras[li][ln][col] == "1":
                    a = 40 if (falha and li == 1) else 215
                    x = x0 + (li * 4 + col) * bloco
                    y = y0 + ln * bloco
                    d.rectangle((x, y, x + bloco - 4,
                                 y + bloco - 4),
                                fill=(255, 90, 180, a))
    tela.alpha_composite(ov)


def tubos(tela, fc):
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    cores = [ROSA, CIANO, OURO]
    for lado in range(2):
        xb = 906 if lado else 54
        for i in range(3):
            cor = cores[(i + lado) % 3]
            for seg in range(4):
                falha = ((fc // 8 + lado * 3 + i * 2 + seg)
                         % 29) == 0
                a = 26 if falha else 150
                d.rectangle((xb - 6, 150 + i * 54 + seg * 12,
                             xb + 6, 159 + i * 54 + seg * 12),
                            fill=cor + (a,))
    tela.alpha_composite(ov)


def plateia(tela, fc, excit):
    for fileira in range(2):
        n = 11 if fileira else 13
        altura = 128 if fileira else 96
        pes = 586 if fileira else 560
        for i in range(n):
            px = (54 + i * 86) if fileira else (34 + i * 74)
            pulo = abs(math.sin(fc / (17 - (i % 4) * 2)
                                + i * 1.37 + fileira * 0.8)) \
                * (10 if fileira else 7) * excit
            ola = math.sin(fc / 13 - i * 0.62 + fileira * 1.1)
            if ola > 0:
                pulo += ola * ola * (13 if fileira else 9) \
                    * excit
            pulo = int(pulo / 3) * 3
            balanco = ((fc // 16 + i + fileira * 2) % 3 - 1) * 3
            fase = (i + fileira * 3 + fc // 42) % 5
            fnum = 27 if (excit > 1.8 and fase < 3) or \
                fase == 1 else 0
            im = sprite(LUT[i % 6], fnum, altura,
                        1 if px < 480 else -1,
                        tint=((24, 18, 44),
                              0.45 if fileira else 0.62))
            colar(tela, im, px + balanco, pes - pulo)
        with camada(tela) as d:
            d.rectangle((0, 424 if fileira else 408, 960, 564),
                        fill=(6, 4, 16,
                              122 if fileira else 100))


def piso_e_reflexos(tela, fc):
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    for i in range(8):
        d.rectangle((0, 452 + i * 11, 960, 463 + i * 11),
                    fill=(0, 0, 0, 8 + i * 5))
    d.rectangle((0, 450, 960, 454), fill=(255, 220, 150, 110))
    # piscinas de luz do giroflex
    for sinal, cor in ((0, ROSA), (math.pi, CIANO)):
        g = math.sin(fc / 46 + sinal)
        d.ellipse((480 + g * 330 - 150, 446,
                   480 + g * 330 + 150, 490), fill=cor + (17,))
    # reflexo do letreiro: colunas segmentadas
    for col in range(9):
        rx = 196 + col * 71
        for seg in range(3):
            ond = ((fc // 9 + col + seg * 2) % 3 - 1) * 3
            alfa = 86 - seg * 26
            cor = (255, 120, 40) if col % 3 == 2 else ROSA
            d.rectangle((rx + ond, 458 + seg * 22,
                         rx + ond + 34 - seg * 6,
                         465 + seg * 22), fill=cor + (alfa,))
    for lado in range(2):  # reflexo dos tubos
        rx = 906 if lado else 54
        cor = CIANO if lado else ROSA
        for seg in range(3):
            ond = ((fc // 8 + seg + lado) % 3 - 1) * 3
            d.rectangle((rx - 8 + ond, 458 + seg * 20,
                         rx + 8 - seg * 3 + ond,
                         464 + seg * 20),
                        fill=cor + (80 - seg * 24,))
    tela.alpha_composite(ov)


def barris(tela, fc):
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    for lado in range(2):
        for b in range(2):
            larg, alt = (46, 60) if b else (58, 76)
            bx = (884 - b * 52) if lado else (76 + b * 52)
            bx -= larg / 2
            by = 452 - alt + (-4 if b else 0)
            pulso = 0.5 + 0.5 * math.sin(fc / 14 + b * 1.9
                                         + lado)
            d.rectangle((bx, by, bx + larg, by + alt),
                        fill=(34, 40, 56, 255))
            d.rectangle((bx, by, bx + larg * 0.30, by + alt),
                        fill=(52, 60, 80, 255))
            d.rectangle((bx + larg * 0.78, by, bx + larg,
                         by + alt), fill=(14, 16, 26, 255))
            for banda in range(3):
                y = by + alt * (0.16 + banda * 0.34)
                d.rectangle((bx - 2, y, bx + larg + 2, y + 6),
                            fill=(78, 88, 112, 255))
            for faixa in range(4):
                x = bx + faixa * larg / 4
                y = by + alt * 0.52
                d.polygon([(x, y), (x + larg / 4, y),
                           (x, y + 12)],
                          fill=(OURO if faixa % 2
                                else (20, 18, 24)) + (255,))
            d.ellipse((bx, by - 7, bx + larg, by + 7),
                      fill=(44, 52, 72, 255))
            d.ellipse((bx + larg * 0.18, by - 5,
                       bx + larg * 0.82, by + 4),
                      fill=VERDE + (int(90 + pulso * 110),))
            cor = CIANO if lado else ROSA
            x = bx + larg - 3 if lado else bx
            d.rectangle((x, by, x + 3, by + alt),
                        fill=cor + (170,))
            for seg in range(3):  # reflexo no piso
                ond = ((fc // 10 + b + seg + lado) % 3 - 1) * 3
                d.rectangle((bx + 4 + ond, 456 + seg * 18,
                             bx + larg - 4 - seg * 8 + ond,
                             461 + seg * 18),
                            fill=VERDE + (44 - seg * 13,))
    tela.alpha_composite(ov)


def giroflex_e_faiscas(tela, fc):
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    for lado in range(2):
        gx, gy = (906 if lado else 54), 118
        varre = math.sin(fc / 46 + lado * math.pi) * 260
        cor = CIANO if lado else ROSA
        d.polygon([(gx, gy), (gx + varre - 120, 452),
                   (gx + varre + 120, 452)], fill=cor + (14,))
        d.rectangle((gx - 12, gy - 10, gx + 12, gy + 4),
                    fill=cor + (210,))
        d.rectangle((gx - 5, gy - 6, gx + 5, gy),
                    fill=(255, 255, 255, 220))
    for lado in range(2):  # rajadas alternadas
        ciclo = (fc + lado * 85) % 170
        if ciclo >= 46:
            continue
        ex, ey = (852 if lado else 108), 132
        d.rectangle((ex - 7, ey - 7, ex + 7, ey + 7),
                    fill=(255, 230, 160, 90))
        d.rectangle((ex - 3, ey - 3, ex + 3, ey + 3),
                    fill=(255, 255, 240, 240))
        for k in range(N_FAISCAS):
            t = ((ciclo * (0.9 + (k % 4) * 0.14) + k * 7.3)
                 % 46) / 46
            vx = (-1 if lado else 1) * (26 + (k * 37) % 70)
            fx = int((ex + vx * t * 2.2) / 3) * 3
            fy = int((ey - 34 * t + 150 * t * t) / 3) * 3
            tam = 6 if t < 0.4 else 4
            cor = (255, 250, 220) if t < 0.35 else \
                (255, 200, 80) if t < 0.7 else (255, 120, 40)
            d.rectangle((fx, fy, fx + tam, fy + tam),
                        fill=cor + (230,))
    for k in range(8):  # brasas dos barris
        sd = k * 131.7
        ey = 446 - (fc * (0.55 + (k % 3) * 0.16) + sd) % 120
        ex = (76 if k < 4 else 884) + ((k % 4) - 1.5) * 26 \
            + math.sin(fc / 11 + k * 2.3) * 7
        d.rectangle((ex, ey, ex + 3, ey + 3),
                    fill=(255, 170, 60, 150))
    tela.alpha_composite(ov)


def confete_e_flash(tela, fc, excit):
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    if excit > 1.8:
        for k in range(N_CONFETE):
            sd = k * 173.3
            cy = (fc * (1.1 + (k % 4) * 0.23) + sd) % 470
            cx = (sd * 3.7) % 920 + 20 \
                + math.sin(fc / 9 + k * 1.9) * 14
            cor = [ROSA, CIANO, OURO][k % 3]
            if (fc // 6 + k) % 2:
                d.rectangle((cx, cy, cx + 9, cy + 4),
                            fill=cor + (200,))
            else:
                d.rectangle((cx, cy, cx + 4, cy + 9),
                            fill=cor + (200,))
    for k in range(6):
        if ((fc // 7) + k * 11) % 31 != 0:
            continue
        fx, fy = 90 + k * 156, 452 if k % 2 else 428
        d.rectangle((fx - 9, fy - 9, fx + 9, fy + 9),
                    fill=(255, 255, 255, 52))
        d.rectangle((fx - 3, fy - 3, fx + 3, fy + 3),
                    fill=(255, 255, 255, 235))
    tela.alpha_composite(ov)


def lutador(tela, nome, fnum, cx, virado, fc, idx):
    altura, pes = 300, 452
    im = sprite(nome, fnum, altura, virado)
    refl = im.transpose(Image.FLIP_TOP_BOTTOM) \
        .resize((im.width, int(altura * 0.34)), Image.LANCZOS)
    camada = Image.new("RGBA", refl.size, (24, 18, 38, 255))
    camada.putalpha(refl.getchannel("A"))
    refl = Image.blend(refl, camada, 0.62)
    tela.alpha_composite(refl, (round(cx - refl.width / 2),
                                pes))
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    for v in range(3):  # ondulacao neon sobre o reflexo
        ond = ((fc // 9 + v + idx * 2) % 3 - 1) * 4
        cor = CIANO if v % 2 else ROSA
        d.rectangle((cx - altura * 0.34 + ond, 464 + v * 20,
                     cx + altura * 0.34 + ond, 467 + v * 20),
                    fill=cor + (30,))
    tela.alpha_composite(ov)
    colar(tela, im, cx, pes)


def cena_usina(fc, excit, lutadores=True):
    tela = fundo("cenario_bar.png")
    letreiro(tela, fc)
    tubos(tela, fc)
    piso_e_reflexos(tela, fc)
    barris(tela, fc)
    plateia(tela, fc, excit)
    giroflex_e_faiscas(tela, fc)
    confete_e_flash(tela, fc, excit)
    if lutadores:
        lutador(tela, "darkness", 0, 330, 1, fc, 0)
        lutador(tela, "alex", 0, 630, -1, fc, 1)
    with camada(tela) as d:  # vinheta
        for i in range(6):
            a = 86 - i * 14
            d.rectangle((i * 10, 0, i * 10 + 10, 540),
                        fill=(0, 0, 0, a))
            d.rectangle((960 - (i + 1) * 10, 0,
                         960 - i * 10, 540), fill=(0, 0, 0, a))
    return tela


def rotulo(tela, titulo, sub):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle((0, tela.height - 44, tela.width,
                 tela.height), fill=(10, 6, 24, 235))
    d.text((18, tela.height - 22), titulo, font=fonte(19),
           fill="white", anchor="lm")
    d.text((tela.width - 18, tela.height - 22), sub,
           font=fonte(14), fill=(190, 181, 220), anchor="rm")


def main():
    # 190 Usina viva em excitacao (combo): ola, confete,
    # flash, faiscas, barris, giroflex, reflexo neon
    tela = cena_usina(fc=210, excit=2.7)
    tela = tela.resize((960, 540))
    moldura = Image.new("RGBA", (960, 584), (16, 10, 32, 255))
    moldura.alpha_composite(tela, (0, 0))
    rotulo(moldura, "0.43.0 USINA DO METAL VIVA",
           "render-espelho 190 (nao e captura) - excitacao")
    moldura.save(BASE / "renders" /
                 "190-usina-viva-excitacao.png")

    # 191 detalhe: canto esquerdo ampliado (barris, faiscas,
    # reflexo) + canto direito
    cena = cena_usina(fc=28, excit=1.0, lutadores=False)
    tela = Image.new("RGBA", (960, 584), (16, 10, 32, 255))
    esq = cena.crop((0, 60, 320, 540)).resize((470, 540),
                                              Image.NEAREST)
    dir_ = cena.crop((640, 60, 960, 540)).resize((470, 540),
                                                 Image.NEAREST)
    tela.alpha_composite(esq, (6, 0))
    tela.alpha_composite(dir_, (484, 0))
    rotulo(tela, "0.43.0 BARRIS + FAISCAS + REFLEXO",
           "render-espelho 191 (nao e captura) - detalhe")
    tela.save(BASE / "renders" /
              "191-usina-barris-faiscas-reflexo.png")

    # 192 plateia em 3 tempos (ola viajando) + Terror/Pratica
    tela = Image.new("RGBA", (1220, 820), (16, 10, 32, 255))
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((610, 32), "0.43.0 PLATEIA COM OLA - 3 TEMPOS",
           font=fonte(28), fill="white", anchor="mm")
    for j, fc in enumerate((0, 26, 52)):
        cena = cena_usina(fc=fc, excit=2.0, lutadores=False)
        faixa = cena.crop((0, 390, 960, 540)) \
            .resize((1180, 160), Image.LANCZOS)
        tela.alpha_composite(faixa, (20, 64 + j * 168))
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((34, 88 + j * 168), f"t={fc}", font=fonte(18),
               fill=OURO + (255,))
    # Terror: poca + goteira; Pratica: grade + pilares
    terror = fundo("cenario_terror.png")
    ov = Image.new("RGBA", terror.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    d.ellipse((250, 452, 710, 504), fill=(150, 170, 220, 16))
    for g in range(3):
        gt = ((40 * 0.7 + g * 47) % 90) / 90
        gx, gy, r = 250 + g * 230, 472 + g * 16, 8 + gt * 46
        alfa = int(125 * (1 - gt))
        for k in range(10):
            a1, a2 = k * 6.2832 / 10, (k + 1) * 6.2832 / 10
            d.line((gx + math.cos(a1) * r,
                    gy + math.sin(a1) * r * 0.22,
                    gx + math.cos(a2) * r,
                    gy + math.sin(a2) * r * 0.22),
                   fill=(190, 205, 235, alfa), width=2)
    terror.alpha_composite(ov)
    pratica = fundo("cenario_treino.png")
    ov = Image.new("RGBA", pratica.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    for i in range(7):
        alfa = 42 + ((40 // 12 + i) % 3) * 26
        d.rectangle((60 + i * 140, 458 + (i % 2) * 26,
                     146 + i * 140, 462 + (i % 2) * 26),
                    fill=(56, 189, 248, alfa))
    for lado in range(2):
        px = 906 if lado else 54
        for seg in range(6):
            aceso = ((40 // 10) + seg + lado * 3) % 6 == 0
            d.rectangle((px - 9, 150 + seg * 48, px + 9,
                         184 + seg * 48),
                        fill=(56, 189, 248,
                              120 if aceso else 34))
    pratica.alpha_composite(ov)
    for j, (im, nome) in enumerate(((terror, "TERROR: "
                                     "goteira/reflexo"),
                                    (pratica, "PRATICA: "
                                     "grade/pilares"))):
        mini = im.resize((580, 196), Image.LANCZOS)
        tela.alpha_composite(mini, (20 + j * 600, 576))
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((34 + j * 600, 596), nome, font=fonte(17),
               fill=OURO + (255,))
    rotulo(tela, "0.43.0 CENARIOS VIVOS",
           "render-espelho 192 (nao e captura)")
    tela.save(BASE / "renders" /
              "192-plateia-ola-terror-pratica.png")
    print("renders 190-192 gerados")


if __name__ == "__main__":
    main()
