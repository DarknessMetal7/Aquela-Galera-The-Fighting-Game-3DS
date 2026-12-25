#!/usr/bin/env python3
"""Renders-espelho 193-195 (0.44.0 INTRO E TELAS FINAIS, NAO
sao capturas do 3DS): espelham pracaNoiteM/balaoM/intro,
desenharComandosTopo (2 paginas) e a vitoria com raios/
confete deterministicos, com sprites e logo reais do gfx/.
193 intro (POW + balao do Darkness), 194 comandos 1/2 e 2/2,
195 vitoria campeao com confete."""
import math
from contextlib import contextmanager
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source" / "main.c").read_text()
assert '#define VERSAO_JOGO "0.44.0"' in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
ROXO = (168, 85, 247)
VERM = (220, 38, 38)
LAV = (216, 180, 254)


@contextmanager
def camada(tela):
    ov = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    yield ImageDraw.Draw(ov, "RGBA")
    tela.alpha_composite(ov)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def texto(d, s, x, y, tam, cor, ancora="ma"):
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora,
           stroke_width=2 if tam >= 26 else 0,
           stroke_fill=(20, 8, 40, 255))


def sprite(nome, fnum, altura, virado=1):
    im = Image.open(GFX / f"{nome}_f{fnum:02d}.png").convert("RGBA")
    esc = altura / im.height
    im = im.resize((max(1, round(im.width * esc)), altura),
                   Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im


def colar(tela, im, cx, pes):
    tela.alpha_composite(im, (round(cx - im.width / 2),
                              round(pes - im.height)))


def placa(d, x, y, w, h, sel=True):
    incl = min(26, h * 0.42)
    corte = x + w * 0.62
    d.polygon([(x + incl + 5, y + 6), (x + w + 5, y + 6),
               (x + w - incl + 5, y + h + 6), (x + 5, y + h + 6)],
              fill=(0, 0, 0, 125))
    d.polygon([(x + incl, y), (corte, y),
               (corte - incl * 0.4, y + h), (x, y + h)],
              fill=(109, 40, 217, 244) if sel else (17, 11, 36, 224))
    d.polygon([(corte, y), (x + w, y), (x + w - incl, y + h),
               (corte - incl * 0.4, y + h)],
              fill=(185, 28, 28, 244) if sel else (30, 13, 38, 224))
    d.line([(x + incl, y), (x + w, y)], fill=OURO + (255,), width=2)
    d.line([(x, y + h), (x + w - incl, y + h)],
           fill=OURO + (255,), width=2)


def corte_diagonal(d, y, alfa=90):
    d.polygon([(0, y), (960, y - 64), (960, y - 40)],
              fill=(109, 40, 217, alfa // 3))
    d.polygon([(0, y), (960, y - 40), (960, y - 16)],
              fill=(185, 28, 28, alfa // 3))
    d.line([(0, y), (960, y - 64)], fill=OURO + (alfa,), width=2)
    d.line([(0, y + 3), (960, y - 61)], fill=ROXO + (alfa * 2 // 3,),
           width=2)


def confete(d, n=36, frame=120):
    cores = [OURO, (196, 132, 255), (248, 113, 113),
             (74, 222, 128), (125, 211, 252)]
    for i in range(n):
        x = (i * 173.3 + (i * 37) % 61) % 940 + 10
        y = (i * 97.7 + frame * (1.1 + (i % 5) * 0.22)) % 560 - 10
        g = (i % 3) * 2
        c = cores[i % 5] + (225,)
        d.polygon([(x, y), (x + 9 - g, y + 3), (x + 2, y + 8)], fill=c)
        d.polygon([(x + 9 - g, y + 3), (x + 11 - g, y + 9),
                   (x + 2, y + 8)], fill=c)


def rotulo(d, n, titulo):
    d.rectangle((0, 0, 430, 26), fill=(5, 3, 16, 220))
    texto(d, f"RENDER-ESPELHO {n} · {titulo} · não é captura",
          10, 5, 14, OURO + (255,), "la")


def fundo_menu(tela):
    with camada(tela) as d:
        for yy in range(0, 540, 20):
            t = yy / 540
            d.rectangle((0, yy, 960, yy + 21),
                        fill=(10 + int(30 * t * t), 6 + int(5 * t),
                              36 - int(14 * t), 255))
        for i in range(64):
            sx, sy = (i * 173.3) % 960, (i * 97.7) % 340
            d.ellipse((sx - 1, sy - 1, sx + 1, sy + 1),
                      fill=(225, 220, 255, 120))
        d.ellipse((54, 16, 246, 208), fill=(139, 92, 246, 30))
        d.ellipse((104, 66, 196, 158), fill=(196, 164, 250, 255))
        alt = [86, 140, 64, 112, 52, 150, 74, 96, 58, 128, 68, 104,
               80, 146]
        for i, a in enumerate(alt):
            x = i * 72 - 14
            d.rectangle((x, 452 - a * 0.8, x + 52, 452),
                        fill=(8, 5, 20, 205))
        d.rectangle((0, 452, 960, 540), fill=(9, 5, 20, 238))
        d.line([(0, 452), (960, 452)], fill=VERM + (150,), width=2)


# ---------- 193 INTRO ----------
def render193():
    tela = Image.new("RGBA", (960, 540), (6, 8, 34, 255))
    with camada(tela) as d:
        for i in range(18):
            f = i / 18
            d.rectangle((0, i * 30, 960, i * 30 + 31),
                        fill=(6 + int(14 * f), 8 + int(10 * f),
                              34 - int(16 * f), 255))
        for i in range(90):
            sx, sy = (i * 173.3) % 960, (i * 97.7) % 330
            d.ellipse((sx - 1, sy - 1, sx + 1, sy + 1),
                      fill=(230, 235, 255, 170))
        d.ellipse((656, 26, 840, 210), fill=(220, 230, 255, 46))
        d.ellipse((702, 72, 794, 164), fill=(238, 242, 250, 255))
        # palco (cones de luz atras do letreiro no espelho)
        for i in range(5):
            fx = 290 + i * 95
            d.polygon([(fx - 12, 138), (fx + 12, 138),
                       (fx + 80, 468), (fx - 80, 468)],
                      fill=(255, 220, 160, 20))
        d.rectangle((300, 150, 660, 212), fill=(16, 8, 34, 235),
                    outline=(239, 68, 68, 255), width=2)
        texto(d, "SHOW DE METAL", 480, 168, 34, OURO + (255,))
        for i in range(5):
            fx = 290 + i * 95
            d.ellipse((fx - 8, 128, fx + 8, 144),
                      fill=(255, 235, 190, 255))
        for lado in range(2):
            bx = 742 if lado else 150
            for j in range(3):
                by = 216 + j * 62
                d.rectangle((bx, by, bx + 68, by + 56),
                            fill=(18, 18, 26, 255),
                            outline=(70, 70, 90, 255))
                d.ellipse((bx + 17, by + 11, bx + 51, by + 45),
                          fill=(52, 52, 68, 255))
        for lado in range(2):
            tx = 898 if lado else 62
            d.rectangle((tx - 7, 300, tx + 7, 468),
                        fill=(16, 26, 20, 255))
            d.ellipse((tx - 58, 204, tx + 58, 320),
                      fill=(16, 26, 20, 255))
            px = 832 if lado else 128
            d.rectangle((px - 3, 252, px + 3, 468),
                        fill=(40, 42, 54, 255))
            d.ellipse((px - 22, 222, px + 22, 266),
                      fill=(255, 220, 150, 60))
            d.ellipse((px - 10, 234, px + 10, 254),
                      fill=(255, 226, 160, 255))
        d.rectangle((0, 468, 960, 540), fill=(30, 32, 46, 255))
        for gx in range(-7, 8):
            d.line([(480 + gx * 64, 468), (480 + gx * 160, 540)],
                   fill=(170, 185, 220, 70))
        # plateia silhueta (0.44.0)
        for i in range(14):
            px = 36 + i * 68
            bob = 3 if i % 4 == 1 else -2 if i % 4 == 3 else 0
            d.ellipse((px - 24, 512 + bob, px + 24, 542 + bob),
                      fill=(8, 6, 18, 255))
            d.ellipse((px - 13, 489 + bob, px + 13, 515 + bob),
                      fill=(8, 6, 18, 255))
            if i % 3 == 0:
                d.line([(px - 16, 516 + bob), (px - 26, 486 + bob)],
                       fill=(8, 6, 18, 255), width=5)
                d.line([(px + 16, 516 + bob), (px + 26, 484 + bob)],
                       fill=(8, 6, 18, 255), width=5)
    # amigos + Alex x Mushi
    colar(tela, sprite("darkness", 31, 196, 1), 104, 472)
    colar(tela, sprite("batuta", 22, 196, 1), 238, 472)
    colar(tela, sprite("nuscas", 44, 196, -1), 722, 472)
    colar(tela, sprite("piu", 40, 196, -1), 856, 472)
    colar(tela, sprite("alex", 15, 242, 1), 418, 472)
    colar(tela, sprite("mushi", 40, 242, -1), 612, 472)
    with camada(tela) as d:
        # POW estrela
        ix, iy = 554, 250
        for i in range(8):
            ang = i * 0.7854 + 0.4
            r1 = 52 if i % 2 == 0 else 38
            d.polygon([(ix + math.cos(ang - 0.16) * 12,
                        iy + math.sin(ang - 0.16) * 12),
                       (ix + math.cos(ang) * r1,
                        iy + math.sin(ang) * r1),
                       (ix + math.cos(ang + 0.16) * 12,
                        iy + math.sin(ang + 0.16) * 12)],
                      fill=OURO + (235,))
        d.ellipse((ix - 15, iy - 15, ix + 15, iy + 15),
                  fill=(255, 248, 220, 255))
        texto(d, "POW!", ix + 92, iy - 52, 34, OURO + (255,))
        # balao do Darkness com nome
        bx, by = 104, 226
        d.rectangle((bx - 78, by - 34, bx + 78, by + 10),
                    fill=(245, 245, 250, 240),
                    outline=(30, 27, 45, 255), width=2)
        d.rectangle((bx - 78, by - 34, bx + 78, by - 19),
                    fill=(109, 40, 217, 255))
        d.polygon([(bx - 78, by - 19), (bx + 78, by - 34),
                   (bx + 78, by - 19)], fill=(185, 28, 28, 120))
        texto(d, "DARKNESS", bx, by - 33, 11, (255, 255, 255, 255))
        d.polygon([(bx - 8, by + 10), (bx + 10, by + 10),
                   (bx, by + 26)], fill=(245, 245, 250, 240))
        texto(d, "Alex, calma!", bx, by - 14, 17, (30, 27, 45, 255))
        placa(d, 318, 18, 324, 58, sel=False)
        texto(d, "ALEX x MUSHI", 480, 30, 30, (255, 255, 255, 255))
        texto(d, "na praça, no show de metal", 480, 84, 17,
              LAV + (255,))
        corte_diagonal(d, 540, 90)
        rotulo(d, 193, "intro")
    tela.convert("RGB").save(OUT / "193-intro-praca-pow-balao.png")


# ---------- 194 COMANDOS ----------
PAG1 = ["Trás defende alto/médio · baixo+trás defende baixo",
        "Defesa perfeita: defender até 6f antes = sem chip",
        "Quebra de guarda: defender drena a barra fina",
        "Zerou: GUARDA QUEBRADA! tonto ~1s · regen. ~2s",
        "Frente, frente + segurar = corrida (soltar derrapa)",
        "Corrida + cima = pulo longo · trás, trás = dash",
        "A soco · B chute · X especial · Y provocação",
        "Baixo+X golpe forte (50) · Baixo+Y MODO MAX (50)",
        "MODO MAX: +15% de dano por 8s, aura dourada",
        "A+B EMPURRÃO CD: derruba e joga longe",
        "No blockstun, X cancela a defesa (30 de energia)",
        "Contra-ataque: acertar na preparação = +20%",
        "Punição: acertar na recuperação = PUNIU! +10%",
        "Ataque cruzado: defenda longe do oponente"]
PAG2 = ["X: Batuta Punho Sísmico · Nuscas giro · Mushi tremor",
        "Cima+X golpe único (tela de baixo mostra o seu)",
        "Darkness Teleporte (20) · Batuta Agarrão Potente",
        "Nuscas Agarrão Giratório (20) · Piu Rima atrapalhada",
        "Mushi Arremesso de Judô (25) · Alex Golpe nas Costas",
        "Frente+X / Trás+X golpe direcional (20 cada)",
        "Darkness Garra x3 · Batuta Prensa/Guarda Potente",
        "Nuscas Chute/Recuo Giratório · Piu Pandeiro/Trompete",
        "Mushi Agarrão/Postura de Judô · Alex Sumiço/Recuar",
        "Escape de agarrão: A defendendo ou no blockstun",
        "Rolamento: derrubado, aperte B caído pra rolar",
        "Reversal: derrubado, aperte X pra levantar atacando",
        "Recuperação aérea: caindo no ar, aperte B (1x/voo)",
        "Assombrado: X alterna a silhueta e usa o poder dela"]


def painel_comandos(tela, x0, pag, linhas):
    with camada(tela) as d:
        d.rectangle((x0, 30, x0 + 452, 510),
                    fill=(14, 7, 30, 242), outline=OURO + (255,),
                    width=2)
        texto(d, "COMANDOS", x0 + 226, 44, 30, OURO + (255,))
        texto(d, "1/2 · BÁSICO E DEFESA" if pag == 1
              else "2/2 · GOLPES E RESPOSTAS",
              x0 + 226, 84, 15, LAV + (255,))
        for i, l in enumerate(linhas):
            y = 118 + i * 23
            if i % 2 == 0:
                d.rectangle((x0 + 14, y - 2, x0 + 438, y + 20),
                            fill=(255, 255, 255, 12))
            cor = (255, 255, 255, 255)
            if pag == 1 and i in (2, 3):
                cor = (255, 150, 90, 255)
            if pag == 1 and i == 8:
                cor = (255, 210, 60, 255)
            if pag == 2 and 1 <= i <= 8:
                cor = LAV + (255,)
            # fonte do espelho menor p/ caber no painel metade
            texto(d, l, x0 + 226, y, 13, cor)
        placa(d, x0 + 66, 458, 320, 42)
        texto(d, "< página · VOLTAR (B) · página >",
              x0 + 226, 468, 15, (255, 255, 255, 255))


def render194():
    tela = Image.new("RGBA", (960, 540), (8, 5, 20, 255))
    fundo_menu(tela)
    with camada(tela) as d:
        d.rectangle((0, 0, 960, 540), fill=(0, 0, 0, 120))
    painel_comandos(tela, 16, 1, PAG1)
    painel_comandos(tela, 492, 2, PAG2)
    with camada(tela) as d:
        rotulo(d, 194, "comandos 2 páginas")
    tela.convert("RGB").save(OUT / "194-comandos-duas-paginas.png")


# ---------- 195 VITORIA ----------
def render195():
    tela = Image.new("RGBA", (960, 540), (8, 5, 20, 255))
    fundo_menu(tela)
    with camada(tela) as d:
        d.rectangle((0, 0, 960, 540), fill=(0, 0, 0, 110))
        for i in range(10):
            a = -2.75 + i * 0.61
            d.polygon([(250, 260),
                       (250 + math.cos(a) * 330,
                        260 + math.sin(a) * 330),
                       (250 + math.cos(a + 0.10) * 330,
                        260 + math.sin(a + 0.10) * 330)],
                      fill=(OURO if i % 2 else ROXO) + (17,))
        confete(d)
        corte_diagonal(d, 540, 80)
    colar(tela, sprite("darkness", 28, 323, 1), 250, 488)
    with camada(tela) as d:
        texto(d, "CAMPEÃO!", 655, 66, 46, OURO + (255,))
        texto(d, "DARKNESS OF THE MOON", 655, 124, 32,
              (255, 255, 255, 255))
        texto(d, "VOCÊ DERROTOU O ASSOMBRADO!", 655, 168, 19,
              LAV + (255,))
        texto(d, "PONTOS: 012340", 655, 308, 22, OURO + (255,))
        d.rectangle((430, 356, 880, 420), fill=(109, 40, 217, 255),
                    outline=OURO + (255,), width=2)
        d.polygon([(430, 420), (880, 356), (880, 420)],
                  fill=(185, 28, 28, 90))
        texto(d, "VER O FINAL (A)", 655, 372, 32,
              (255, 255, 255, 255))
        d.rectangle((500, 432, 810, 486), fill=(20, 10, 38, 220),
                    outline=(139, 92, 246, 255), width=2)
        texto(d, "MENU (B)", 655, 446, 30, (255, 255, 255, 255))
        rotulo(d, 195, "vitória do campeão")
    tela.convert("RGB").save(OUT / "195-vitoria-campeao-confete.png")


if __name__ == "__main__":
    render193()
    render194()
    render195()
    print("renders 193-195 gerados (espelho, nao captura)")
