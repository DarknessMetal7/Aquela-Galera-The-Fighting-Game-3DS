#!/usr/bin/env python3
"""Renders-espelho 0.73.0 PRACA DA TURMA (287-289).
Espelho desenhado por codigo nas mesmas coordenadas
virtuais 960x540 do desenharPracaLutaM -- NAO e
captura do 3DS. Sprites reais de gfx/ (aprovados)."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(n):
    return ImageFont.truetype(F, n)


def txt(d, s, x, y, n, cor, anc="mm"):
    d.text((x, y), s, font=font(n), fill=cor, anchor=anc)


def praca(d, frame=300):
    # ceu do entardecer
    for i in range(14):
        f = i / 13
        d.rectangle([-60, i * 34, 1020, i * 34 + 35],
                    fill=(26 + int(96 * f * f),
                          16 + int(34 * f), 58 - int(8 * f)))
    for i in range(24):  # estrelas
        sx, sy = (i * 173.3) % 960, (i * 97.7) % 220
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2],
                  fill=(235, 238, 255))
    d.ellipse([792, 104, 880, 192], fill=(150, 100, 210))
    d.ellipse([806, 118, 866, 178], fill=(216, 180, 254))
    d.ellipse([824, 114, 876, 166], fill=(64, 36, 84))
    alt = [210, 262, 182, 300, 232, 272, 196]
    for i in range(7):  # predios + janelas
        bx = -46 + i * 145
        d.rectangle([bx, 452 - alt[i], bx + 112, 452],
                    fill=(34, 24, 56) if i % 2 else (28, 20, 50))
        for j in range(4):
            acesa = (i * 7 + j) % 4 != 0
            wx = bx + 16 + (j % 2) * 52
            wy = 452 - alt[i] + 26 + (j // 2) * 58
            d.rectangle([wx, wy, wx + 20, wy + 28],
                        fill=(255, 205, 120) if acesa
                        else (70, 60, 110))
    tx = 138  # torre do relogio
    d.rectangle([tx - 30, 214, tx + 30, 452], fill=(64, 40, 54))
    d.rectangle([tx - 30, 214, tx - 14, 452], fill=(84, 54, 70))
    d.polygon([(tx - 42, 216), (tx + 42, 216), (tx, 158)],
              fill=(88, 34, 110))
    d.ellipse([tx - 7, 151, tx + 7, 165], fill=(250, 204, 21))
    d.ellipse([tx - 29, 223, tx + 29, 281], fill=(46, 28, 62))
    d.ellipse([tx - 25, 227, tx + 25, 277], fill=(245, 238, 220))
    d.line([(tx, 252), (tx + 9, 243)], fill=(40, 30, 60), width=4)
    d.line([(tx, 252), (tx - 14, 238)], fill=(40, 30, 60), width=3)
    d.ellipse([tx - 4, 248, tx + 4, 256], fill=(185, 28, 28))
    d.ellipse([tx - 15, 404, tx + 15, 452], fill=(30, 20, 40))
    cx = 480  # coreto
    d.rectangle([cx - 176, 254, cx + 176, 404], fill=(24, 16, 44))
    d.rectangle([cx - 192, 404, cx + 192, 452], fill=(52, 44, 66))
    d.rectangle([cx - 210, 436, cx + 210, 452], fill=(66, 56, 82))
    for i in range(4):
        d.rectangle([cx - 162 + i * 108, 258,
                     cx - 150 + i * 108, 406], fill=(120, 96, 140))
    d.polygon([(cx - 218, 260), (cx + 218, 260), (cx, 196)],
              fill=(120, 26, 44))
    d.polygon([(cx - 150, 232), (cx + 150, 232), (cx, 188)],
              fill=(150, 36, 56))
    d.ellipse([cx - 8, 176, cx + 8, 192], fill=(250, 204, 21))
    d.rounded_rectangle([cx - 150, 264, cx + 150, 298], 6,
                        fill=(24, 10, 44), outline=(250, 204, 21),
                        width=3)
    txt(d, "PRAÇA DA TURMA", cx, 281, 24, (250, 204, 21))
    for i in range(4):  # banda em silhueta
        bx = cx - 122 + i * 82
        bob = math.sin(frame / 9 + i * 1.57) * 3
        d.ellipse([bx - 13, 337 + bob, bx + 13, 363 + bob],
                  fill=(16, 10, 30))
        d.rectangle([bx - 17, 362 + bob, bx + 17, 406 + bob],
                    fill=(16, 10, 30))
        d.line([(bx - 20, 392 + bob), (bx + 24, 366 + bob)],
               fill=(16, 10, 30), width=5)
    for lado in range(2):  # postes + cordoes perseguindo
        px = 864 if lado else 96
        d.rectangle([px - 3, 300, px + 3, 452], fill=(44, 46, 60))
        d.ellipse([px - 24, 268, px + 24, 316], fill=(120, 96, 60))
        d.ellipse([px - 9, 283, px + 9, 301], fill=(255, 230, 170))
        x0, y0 = px, 296
        x1, y1 = 480 + (205 if lado else -205), 246
        ax, ay = x0, y0
        for i in range(1, 11):
            t = i / 10
            lx = x0 + (x1 - x0) * t
            ly = y0 + (y1 - y0) * t + math.sin(t * math.pi) * 38
            d.line([(ax, ay), (lx, ly)], fill=(20, 16, 36), width=2)
            ax, ay = lx, ly
            cor = [(250, 204, 21), (255, 90, 180),
                   (80, 220, 255)][(i + frame // 6) % 3]
            d.ellipse([lx - 5, ly, lx + 5, ly + 10], fill=cor)
    for lado in range(2):  # arvores com luzinhas
        tx = 752 if lado else 208
        d.rectangle([tx - 7, 344, tx + 7, 452], fill=(34, 26, 30))
        for (ox, oy, r, cor) in [(0, 302, 54, (22, 44, 36)),
                                 (-42, 330, 40, (18, 38, 32)),
                                 (42, 330, 40, (26, 50, 40))]:
            d.ellipse([tx + ox - r, oy - r, tx + ox + r, oy + r],
                      fill=cor)
        for i in range(6):
            cor = [(250, 204, 21), (255, 90, 180),
                   (80, 220, 255)][(i + lado) % 3]
            lx, ly = tx - 36 + (i % 3) * 36, 286 + (i // 3) * 44
            d.ellipse([lx - 3, ly - 3, lx + 3, ly + 3], fill=cor)
    fx = 128  # fonte
    d.ellipse([fx - 74, 430, fx + 74, 452], fill=(70, 100, 150))
    d.ellipse([fx - 68, 416, fx + 68, 446], fill=(70, 76, 102))
    d.ellipse([fx - 58, 420, fx + 58, 440], fill=(110, 180, 240))
    d.rectangle([fx - 7, 378, fx + 7, 422], fill=(70, 76, 102))
    d.ellipse([fx - 34, 366, fx + 34, 384], fill=(84, 90, 118))
    for i in range(8):
        t = (frame / 26 + i / 8) % 1.0
        dir_ = 1 if i % 2 else -1
        jx, jy = fx + dir_ * t * 52, 362 - 64 * t + 92 * t * t
        d.ellipse([jx - 3, jy - 3, jx + 3, jy + 3],
                  fill=(170, 220, 255))
    bx = 812  # barraca de churrasco
    for i in range(6):
        d.polygon([(bx - 84 + i * 28, 364), (bx - 56 + i * 28, 364),
                   (bx - 70 + i * 28, 330)],
                  fill=(240, 235, 225) if i % 2 else (185, 28, 28))
    d.rectangle([bx - 80, 364, bx - 74, 452], fill=(60, 48, 44))
    d.rectangle([bx + 74, 364, bx + 80, 452], fill=(60, 48, 44))
    d.rectangle([bx - 78, 398, bx + 78, 452], fill=(74, 52, 44))
    d.rounded_rectangle([bx - 70, 366, bx + 70, 391], 5,
                        fill=(24, 10, 44), outline=(255, 150, 60),
                        width=2)
    txt(d, "CHURRASCO", bx, 379, 17, (255, 190, 90))
    d.rectangle([bx - 54, 404, bx + 54, 417], fill=(240, 110, 30))
    for i in range(6):
        d.rectangle([bx - 48 + i * 18, 406, bx - 41 + i * 18, 411],
                    fill=(255, 190, 80))
    for i in range(2):
        ex = bx - 30 + i * 60
        d.line([(ex, 402), (ex, 372)], fill=(200, 205, 220), width=2)
        for j in range(3):
            d.ellipse([ex - 6, 374 + j * 9, ex + 6, 386 + j * 9],
                      fill=(150, 84, 50) if j % 2 else (190, 110, 64))
    for i in range(4):  # fumaca
        t = (frame * 0.35 + i * 23) % 92
        r = 7 + t * 0.14
        sx = bx + 42 + math.sin(frame / 17 + i * 2.1) * 10
        d.ellipse([sx - r, 396 - t - r, sx + r, 396 - t + r],
                  fill=(150, 145, 165))
    for i in range(10):  # plateia atras da grade
        px = 48 + i * 96
        bob = abs(math.sin(frame / 13 - i * 0.62)) * 7
        d.ellipse([px - 26, 436 - bob, px + 26, 462 - bob],
                  fill=(14, 10, 28))
        d.ellipse([px - 14, 414 - bob, px + 14, 442 - bob],
                  fill=(14, 10, 28))
    d.rectangle([-80, 422, 1040, 426], fill=(96, 100, 124))
    d.rectangle([-80, 448, 1040, 452], fill=(96, 100, 124))
    for i in range(17):
        d.rectangle([-40 + i * 64, 422, -36 + i * 64, 452],
                    fill=(80, 84, 108))
    d.rectangle([-60, 452, 1020, 540], fill=(40, 36, 56))
    d.ellipse([305, 462, 655, 520], fill=(86, 72, 52))
    d.ellipse([360, 470, 600, 512], fill=(96, 80, 54))
    d.ellipse([120, 486, 310, 516], fill=(84, 70, 110))
    d.ellipse([660, 494, 860, 522], fill=(110, 84, 62))
    for i in range(10):  # vagalumes
        vx = (i * 211 + frame * 0.3) % 960
        vy = 300 + (i * 67) % 120 + math.sin(frame / 19 + i) * 9
        d.ellipse([vx - 2, vy - 2, vx + 2, vy + 2],
                  fill=(190, 255, 150))


def lutador(img, nome, cx, pes=452, alt=300, espelho=False):
    sp = Image.open(BASE / "gfx" / f"{nome}_f00.png")
    larg = int(sp.width * alt / sp.height)
    sp = sp.resize((larg, alt), Image.NEAREST)
    if espelho:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    img.paste(sp, (int(cx - larg / 2), pes - alt), sp)


def hud(d, nome1, nome2):
    d.rectangle([0, 0, 960, 96], fill=(10, 5, 24))
    for (x, frac, cor) in [(28, 0.87, (62, 205, 105)),
                           (532, 0.64, (62, 205, 105))]:
        d.rectangle([x, 16, x + 400, 52], fill=(0, 0, 0),
                    outline=(255, 255, 255), width=2)
        fw = 400 * frac
        fx = x if x < 480 else x + 400 - fw
        d.rectangle([fx, 18, fx + fw, 50], fill=cor)
    d.rounded_rectangle([436, 8, 524, 82], 8, fill=(8, 6, 20),
                        outline=(250, 204, 21), width=3)
    txt(d, "60", 480, 45, 40, (255, 255, 255))
    txt(d, nome1, 28, 74, 20, (255, 255, 255), "lm")
    txt(d, nome2, 932, 74, 20, (255, 255, 255), "rm")
    txt(d, "PRAÇA DA TURMA", 480, 522, 16, (255, 255, 255))


# 287: luta na praca (Darkness garra x Alex)
img = Image.new("RGB", (960, 540))
d = ImageDraw.Draw(img)
praca(d)
lutador(img, "darkness", 262)
lutador(img, "alex", 698, espelho=True)
d = ImageDraw.Draw(img)
hud(d, "DARKNESS", "ALEX FREIRE")
img.save(OUT / "287-praca-luta-darkness-alex.png")

# 288: opcoes cenario praca + VS anuncia
img = Image.new("RGB", (960, 540), (16, 8, 34))
d = ImageDraw.Draw(img)
d.rounded_rectangle([30, 24, 460, 516], 14, fill=(12, 6, 28),
                    outline=(139, 92, 246), width=3)
txt(d, "OPÇÕES", 245, 62, 38, (255, 255, 255))
txt(d, "JOGO · 1/3", 245, 100, 17, (216, 180, 254))
linhas = [("Tempo do round", "60 seg"),
          ("Dificuldade da CPU", "Normal"),
          ("Som", "Ligado"), ("Música", "Ligada"),
          ("Cenário", "Praça da Turma"),
          ("Hitbox no treino", "Desligada")]
for i, (rot, val) in enumerate(linhas):
    y = 148 + i * 54
    if i == 4:
        d.polygon([(52, y - 24), (438, y - 24), (424, y + 24),
                   (38, y + 24)], fill=(76, 18, 120))
    txt(d, rot, 66, y, 21, (255, 255, 255), "lm")
    txt(d, val, 424, y, 20, (250, 204, 21), "rm")
txt(d, "onde a luta acontece · salvo no SD", 245, 490, 15,
    (255, 238, 238))
# metade direita: VS na praca
sub = Image.new("RGB", (960, 540))
sd = ImageDraw.Draw(sub)
praca(sd, frame=420)
sub = sub.crop((250, 40, 710, 532))
img.paste(sub, (490, 24))
lutador(img, "mushi", 620, pes=470, alt=260)
lutador(img, "batuta", 830, pes=470, alt=260, espelho=True)
d = ImageDraw.Draw(img)
d.rounded_rectangle([490, 24, 950, 516], 14, outline=(250, 204, 21),
                    width=3)
d.rectangle([490, 24, 950, 120], fill=(10, 5, 24))
txt(d, "VS CPU 1 VS 1", 720, 58, 30, (250, 204, 21))
txt(d, "PRAÇA DA TURMA", 720, 96, 20, (216, 180, 254))
img.save(OUT / "288-praca-opcoes-vs.png")

# 289: identidade do Arcade + Sobrevivencia alterna
img = Image.new("RGB", (960, 540), (16, 8, 34))
d = ImageDraw.Draw(img)
txt(d, "ALEATÓRIO COM IDENTIDADE", 480, 46, 32, (255, 255, 255))
txt(d, "opção fixa nas OPÇÕES sempre manda", 480, 80, 18,
    (216, 180, 254))
txt(d, "ARCADE", 480, 122, 24, (250, 204, 21))
etapas = [("amigos", "sorteia\n1..4", (90, 70, 130)),
          ("amigos", "sorteia\n1..4", (90, 70, 130)),
          ("DARKNESS\npenúltimo", "PRAÇA\nDA TURMA",
           (185, 28, 28)),
          ("ASSOMBRADO\nchefão", "USINA\nDO METAL",
           (120, 20, 30))]
for i, (quem, palco, cor) in enumerate(etapas):
    x = 60 + i * 220
    d.rounded_rectangle([x, 146, x + 200, 300], 12,
                        fill=(24, 12, 46), outline=cor, width=3)
    for j, linha in enumerate(quem.split("\n")):
        txt(d, linha, x + 100, 182 + j * 26, 21, (255, 255, 255))
    d.line([(x + 20, 228), (x + 180, 228)], fill=cor, width=2)
    for j, linha in enumerate(palco.split("\n")):
        txt(d, linha, x + 100, 252 + j * 26, 21, (250, 204, 21))
    if i < 3:
        txt(d, ">", x + 210, 223, 30, (255, 255, 255))
txt(d, "SOBREVIVÊNCIA: alterna a cada onda vencida", 480, 344,
    23, (250, 204, 21))
for i in range(6):
    x = 90 + i * 135
    praca_ = i % 2 == 0
    d.rounded_rectangle([x, 372, x + 120, 452], 10,
                        fill=(24, 12, 46),
                        outline=(185, 28, 28) if praca_
                        else (255, 90, 180), width=3)
    txt(d, f"ONDA {i + 1}", x + 60, 396, 18, (255, 255, 255))
    txt(d, "PRAÇA" if praca_ else "USINA", x + 60, 428, 21,
        (250, 204, 21))
txt(d, "VS · Treino · Desafios · PvP: sorteiam entre os 4 palcos",
    480, 496, 19, (255, 238, 238))
img.save(OUT / "289-praca-arcade-sobrevivencia.png")
print("renders 287-289 ok")
