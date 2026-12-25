#!/usr/bin/env python3
"""Renders-espelho 202-208 (0.47.0 CUTSCENE DO FINAL DO
ARCADE, NAO sao capturas do 3DS): 202 cena 1 Usina com o
Assombrado caido se desfazendo e o Darkness comemorando;
203 cena 2 praca do show, turma reunida e 2o balao do Piu
(qua); 204 cena 3 comemoracao do Batuta com confete atras
dos sprites e frase final; 205 cena 4 lua/logo, VOCE
VENCEU! + Mushi + pontos; 206 cena 2 jogando de Assombrado
(sombra no centro, turma inteira); 207 cena 4 do Darkness
(lua/logo); 208 tela de baixo coerente (campeao + cena 3/4).
Sprites/logo/cenario reais do gfx/, layout espelhado do
desenharEndingTopo (960x540)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source" / "main.c").read_text()
assert '#define VERSAO_JOGO "0.47.0"' in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
VERM = (248, 113, 113)
LAV = (216, 180, 254)
NOMES = ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]
SLOTS = [85, 235, 385, 575, 725, 875]


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def camada(tela, desenhar):
    """Desenha com alfa misturado de verdade (ImageDraw nao
    mistura: substitui o pixel e o RGB final fica opaco)."""
    lay = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    desenhar(ImageDraw.Draw(lay, "RGBA"))
    tela.alpha_composite(lay)


def texto(d, s, x, y, tam, cor, ancora="mm", contorno=0):
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora,
           stroke_width=contorno, stroke_fill=(20, 8, 40, 255))


def sprite(nome, fnum, altura, virado=1, alfa=255, silhueta=False):
    im = Image.open(GFX / f"{nome}_f{fnum:02d}.png").convert("RGBA")
    esc = altura / im.height
    im = im.resize((max(1, round(im.width * esc)), altura),
                   Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if silhueta:  # sombra do Assombrado: preto com o alfa dela
        preto = Image.new("RGBA", im.size, (7, 4, 14, 255))
        preto.putalpha(im.getchannel("A"))
        im = preto
    if alfa < 255:
        a = im.getchannel("A").point(lambda v: v * alfa // 255)
        im.putalpha(a)
    return im


def colar(tela, im, cx, pes):
    tela.alpha_composite(im, (round(cx - im.width / 2),
                              round(pes - im.height)))


def sombra_chao(tela, cx, pes, larg=104):
    d = ImageDraw.Draw(tela, "RGBA")
    d.ellipse([cx - larg / 2, pes - 7, cx + larg / 2, pes + 7],
              fill=(0, 0, 0, 145))


def fundo_menu(tela):
    d = ImageDraw.Draw(tela, "RGBA")
    for y in range(540):
        t = y / 540
        d.line([(0, y), (960, y)],
               fill=(int(10 + 30 * t * t), int(6 + 5 * t),
                     int(36 - 14 * t), 255))
    for i in range(64):
        sx, sy = (i * 173.3) % 960, (i * 97.7) % 340
        d.ellipse([sx - 1.5, sy - 1.5, sx + 1.5, sy + 1.5],
                  fill=(225, 220, 255, 140))
    camada(tela, lambda dd: dd.ellipse(
        [150 - 96, 112 - 96, 150 + 96, 112 + 96],
        fill=(139, 92, 246, 26)))
    d.ellipse([150 - 46, 112 - 46, 150 + 46, 112 + 46],
              fill=(196, 164, 250, 255))
    d.ellipse([127, 91, 145, 109], fill=(150, 110, 220, 140))
    d.ellipse([157, 119, 171, 133], fill=(150, 110, 220, 120))
    alt = [86, 140, 64, 112, 52, 150, 74, 96, 58, 128, 68, 104,
           80, 146]
    for i, a in enumerate(alt):
        x = i * 72 - 14
        d.rectangle([x, 452 - a * 0.8, x + 52, 452],
                    fill=(8, 5, 20, 205))
    d.rectangle([0, 452, 960, 540], fill=(9, 5, 20, 238))
    d.line([(0, 452), (960, 452)], fill=(220, 38, 38, 150),
           width=2)
    return d


def legenda(tela, s):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([70, 472, 890, 530], fill=(5, 3, 16, 215))
    d.line([(70, 472), (890, 472)], fill=OURO + (160,), width=2)
    texto(d, s, 480, 491, 21, (240, 230, 255))
    texto(d, "A avança · B pula", 480, 516, 15, LAV)


def placa_topo(tela, s):
    d = ImageDraw.Draw(tela, "RGBA")
    d.polygon([(230 + 23, 18), (730, 18), (730 - 23, 72),
               (230, 72)], fill=(17, 11, 36, 224),
              outline=(139, 92, 246, 200))
    texto(d, s, 480, 46, 34, OURO, contorno=2)


def balao(tela, cx, nome, fala):
    bx = min(max(cx, 246), 714)
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([bx - 230, 48, bx + 230, 118],
                fill=(245, 245, 250, 242), outline=(30, 27, 45, 255),
                width=2)
    d.rectangle([bx - 230, 48, bx + 230, 68],
                fill=(109, 40, 217, 255))
    texto(d, nome, bx, 58, 15, (255, 255, 255))
    d.polygon([(cx - 10, 118), (cx + 12, 118), (cx, 136)],
              fill=(245, 245, 250, 242))
    texto(d, fala, bx, 93, 20, (30, 27, 45))


def praca(tela):
    d = ImageDraw.Draw(tela, "RGBA")
    for i in range(18):
        f = i / 18
        d.rectangle([0, i * 30, 960, i * 30 + 31],
                    fill=(int(6 + 14 * f), int(8 + 10 * f),
                          int(34 - 16 * f), 255))
    for i in range(90):
        sx, sy = (i * 173.3) % 960, (i * 97.7) % 330
        d.ellipse([sx - 1.3, sy - 1.3, sx + 1.3, sy + 1.3],
                  fill=(230, 235, 255, 170))
    d.ellipse([748 - 46, 118 - 46, 748 + 46, 118 + 46],
              fill=(238, 242, 250, 255))
    d.rectangle([300, 150, 660, 212], fill=(16, 8, 34, 235),
                outline=(239, 68, 68, 255), width=2)
    texto(d, "SHOW DE METAL", 480, 182, 36, OURO)
    for lado in range(2):
        bx = 742 if lado else 150
        for j in range(3):
            by = 216 + j * 62
            d.rectangle([bx, by, bx + 68, by + 56],
                        fill=(18, 18, 26, 255),
                        outline=(70, 70, 90, 255), width=2)
            d.ellipse([bx + 17, by + 11, bx + 51, by + 45],
                      fill=(52, 52, 68, 255))
    for lado in range(2):
        tx = 898 if lado else 62
        d.rectangle([tx - 7, 300, tx + 7, 468],
                    fill=(16, 26, 20, 255))
        d.ellipse([tx - 58, 204, tx + 58, 320],
                  fill=(16, 26, 20, 255))
    d.rectangle([0, 468, 960, 540], fill=(30, 32, 46, 255))
    for gx in range(-7, 8):
        d.line([(480 + gx * 64, 468), (480 + gx * 160, 540)],
               fill=(170, 185, 220, 70))
    camada(tela, lambda dd: dd.rectangle(
        [0, 120, 960, 310], fill=(5, 3, 16, 66)))
    return d


def turma(tela, vencedor, cena, timer=300):
    # amigos (sem duplicar o vencedor); cena 2 entrando
    for i, nome in enumerate(NOMES):
        if i == vencedor:
            continue
        slot = SLOTS[i]
        if cena == 2:
            q = min(max((timer - i * 7) / 70, 0), 1)
            suave = 1 - (1 - q) ** 3
            ini = -70 if slot < 480 else 1030
            x = ini + (slot - ini) * suave
            pose = [3, 33, 32, 33][(timer // 6 + i) % 4] \
                if q < 1 else 0
            pes = 462
        else:
            x, pes = slot, 448 - (7 if (timer // 9 + i) % 4 == 1
                                  else 0)
            pose = 27 if (timer // 22 + i) % 2 == 0 else 0
        sombra_chao(tela, x, 462 if cena == 2 else 448, 92)
        colar(tela, sprite(nome, pose, 238, 1 if slot < 480
                           else -1), x, pes)
    if cena == 2:
        cx = 480 if vencedor == 6 else SLOTS[vencedor]
        sombra_chao(tela, cx, 470)
        if vencedor == 6:
            camada(tela, lambda dd: dd.ellipse(
                [cx - 72, 470 - 312, cx + 72, 470],
                fill=(109, 40, 217, 70)))
            sil = sprite("darkness", 0, 312, 1, silhueta=True)
            roxo = Image.new("RGBA", sil.size, (96, 32, 150, 255))
            roxo.putalpha(sil.getchannel("A"))
            for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
                tela.alpha_composite(
                    roxo, (round(cx - sil.width / 2) + dx,
                           470 - sil.height + dy))
            colar(tela, sil, cx, 470)
            d = ImageDraw.Draw(tela, "RGBA")
            d.ellipse([cx + 6, 470 - 272, cx + 16, 470 - 264],
                      fill=(255, 70, 70, 255))
        else:
            colar(tela, sprite(NOMES[vencedor], 28, 300,
                               1 if cx < 480 else -1), cx, 470)
    else:
        sombra_chao(tela, 480, 472, 116)
        if vencedor == 6:
            colar(tela, sprite("darkness", 0, 338, 1,
                               silhueta=True), 480, 472)
        else:
            colar(tela, sprite(NOMES[vencedor], 28, 338, 1),
                  480, 472)


def confete(tela, frame=500, n=36):
    d = ImageDraw.Draw(tela, "RGBA")
    cores = [(250, 204, 21), (196, 132, 255), (248, 113, 113),
             (74, 222, 128), (125, 211, 252)]
    for i in range(n):
        x = (i * 173.3 + ((i * 37) % 61)) % 940 + 10
        y = (i * 97.7 + frame * (1.1 + (i % 5) * 0.22)) % 560 - 10
        g = (i % 3) * 2
        c = cores[i % 5] + (215,)
        d.polygon([(x, y), (x + 9 - g, y + 3), (x + 11 - g, y + 9),
                   (x + 2, y + 8)], fill=c)


# ---------- 202 cena 1: Usina, chefao caido ----------
tela = Image.open(GFX / "cenario_bar.png").convert("RGBA")
tela = tela.resize((960, 540), Image.NEAREST)
camada(tela, lambda dd: dd.rectangle(
    [0, 0, 960, 540], fill=(4, 2, 12, 52)))
d = ImageDraw.Draw(tela, "RGBA")
texto(d, "USINA", 480, 110, 64, (255, 90, 180), contorno=2)
for i in range(13):  # plateia silhueta da Usina viva
    px = 34 + i * 74
    d.ellipse([px - 24, 442, px + 24, 468], fill=(10, 6, 24, 255))
    d.ellipse([px - 13, 428, px + 13, 452], fill=(10, 6, 24, 255))
for bx in (48, 884):  # barris de metal
    d.rectangle([bx, 376, bx + 58, 452], fill=(34, 40, 56, 255))
    d.rectangle([bx, 376, bx + 17, 452], fill=(52, 60, 80, 255))
    d.ellipse([bx + 10, 371, bx + 48, 380], fill=(74, 222, 128, 200))
d.line([(0, 452), (960, 452)], fill=(255, 220, 150, 110),
       width=3)
# Assombrado caido se desfazendo (silhueta no chao, alfa caindo)
sombra_chao(tela, 665, 458, 240)
camada(tela, lambda dd: dd.ellipse(
    [665 - 130, 438, 665 + 130, 468], fill=(109, 40, 217, 80)))
caido = sprite("darkness", 25, 82, -1, alfa=175, silhueta=True)
roxo = Image.new("RGBA", caido.size, (96, 32, 150, 190))
roxo.putalpha(caido.getchannel("A"))
for dx, dy in ((-3, 0), (3, 0), (0, -3)):
    tela.alpha_composite(roxo, (round(665 - caido.width / 2) + dx,
                                 458 - caido.height + dy))
colar(tela, caido, 665, 458)
d = ImageDraw.Draw(tela, "RGBA")
d.ellipse([644, 388, 652, 396], fill=(255, 70, 70, 170))
d.ellipse([660, 386, 666, 392], fill=(255, 70, 70, 170))
for i in range(24):  # desintegracao deterministica
    px = 560 + ((i * 67) % 220)
    py = 452 - ((140 * (0.7 + (i % 4) * 0.25) + i * 37) % 190)
    tam = 4 + (i % 3) * 2
    cor = (235, 60, 60, 140) if i % 3 == 0 else (168, 85, 247, 150)
    d.rectangle([px, py, px + tam, py + tam], fill=cor)
sombra_chao(tela, 305, 456)
colar(tela, sprite("darkness", 28, 315, 1), 305, 456)
placa_topo(tela, "O CHEFÃO CAIU!")
legenda(tela, "O Assombrado caiu... e está se desfazendo.")
tela.convert("RGB").save(OUT / "202-ending-cena1-usina-chefao-caido.png")

# ---------- 203 cena 2: praca, balao do Piu ----------
tela = Image.new("RGBA", (960, 540), (8, 6, 26, 255))
praca(tela)
turma(tela, 3, 2, timer=300)
balao(tela, SLOTS[3], "PIU POI PANGUA",
      "Agora mordomia, sem pressa nenhuma.")
legenda(tela, "A turma veio comemorar na praça do show.")
tela.convert("RGB").save(OUT / "203-ending-cena2-praca-balao-piu.png")

# ---------- 204 cena 3: comemoracao do Batuta ----------
tela = Image.new("RGBA", (960, 540), (10, 5, 26, 255))
fundo_menu(tela)
import math
def _raios(dd):
    for i in range(10):  # raios atras, alfa baixo igual ao C
        a = -2.75 + i * 0.61
        dd.polygon([(480, 270),
                    (480 + math.cos(a) * 400,
                     270 + math.sin(a) * 400),
                    (480 + math.cos(a + 0.16) * 400,
                     270 + math.sin(a + 0.16) * 400)],
                   fill=(250, 204, 21, 30) if i % 2 else
                   (168, 85, 247, 30))
camada(tela, _raios)
confete(tela)  # ATRAS dos sprites
turma(tela, 1, 3, timer=150)
d = ImageDraw.Draw(tela, "RGBA")
texto(d, "CAMPEÃO!", 480, 48, 46, OURO, contorno=2)
legenda(tela, "Batuta, O Barbudo, brinda à vitória.")
tela.convert("RGB").save(OUT / "204-ending-cena3-comemoracao-batuta.png")

# ---------- 205/207 cena 4: lua/logo, VOCE VENCEU ----------
for num, quem, nome_completo, pontos in (
        (205, 4, "MUSHI SALES MUSHIMBA", "PONTOS FINAIS: 048500"),
        (207, 0, "DARKNESS OF THE MOON", "PONTOS FINAIS: 052000")):
    tela = Image.new("RGBA", (960, 540), (10, 5, 26, 255))
    fundo_menu(tela)
    sombra_chao(tela, 205, 478, 108)
    colar(tela, sprite(NOMES[quem], 28, 310, 1), 205, 478)
    logo = Image.open(GFX / "logo.png").convert("RGBA")
    larg = round(205 * 512 / 199)
    logo = logo.resize((larg, 205), Image.LANCZOS)
    tela.alpha_composite(logo, (625 - larg // 2, 148 - 102))
    d = ImageDraw.Draw(tela, "RGBA")
    texto(d, "VOCÊ VENCEU!", 625, 322, 52, OURO, contorno=2)
    texto(d, nome_completo, 625, 374, 30, (255, 255, 255))
    texto(d, pontos, 625, 418, 26, OURO)
    texto(d, "A avança · B pula · pontuações", 480, 516, 16, LAV)
    tela.convert("RGB").save(
        OUT / f"{num}-ending-cena4-voce-venceu-"
              f"{NOMES[quem]}.png")

# ---------- 206 cena 2 jogando de Assombrado ----------
tela = Image.new("RGBA", (960, 540), (8, 6, 26, 255))
praca(tela)
turma(tela, 6, 2, timer=300)
balao(tela, 480, "ASSOMBRADO, O CHEFÃO",
      "A sombra tomou o trono da Usina...")
legenda(tela, "A turma veio comemorar na praça do show.")
tela.convert("RGB").save(OUT / "206-ending-cena2-assombrado.png")

# ---------- 208 tela de baixo coerente (campeao, cena 3/4) --
tela = Image.new("RGBA", (960, 540), (12, 6, 28, 255))
d = ImageDraw.Draw(tela, "RGBA")
for yy in range(0, 540, 27):
    t = yy / 540
    d.rectangle([0, yy, 960, yy + 28],
                fill=(int(10 + 26 * t * t), int(6 + 8 * t),
                      int(34 - 12 * t), 255))
camada(tela, lambda dd: dd.ellipse(
    [820, 0, 960, 140], fill=(139, 92, 246, 60)))
d.line([(0, 144), (960, 144)], fill=(220, 38, 38, 255), width=4)
d.line([(0, 495), (960, 495)], fill=(139, 92, 246, 255), width=3)
d.rectangle([18, 14, 192, 132], fill=OURO + (255,))
d.rectangle([24, 20, 186, 126], fill=(24, 10, 46, 255))
retrato = Image.open(GFX / "retrato_batuta.png").convert("RGBA")
retrato = retrato.resize((100, 100), Image.NEAREST)
tela.alpha_composite(retrato, (55, 23))
d = ImageDraw.Draw(tela, "RGBA")
texto(d, "BATUTA, O BARBUDO", 210, 34, 34, (255, 255, 255), "la")
texto(d, "O Barbudo · Potência Death Metal Punk", 210, 74, 24,
      LAV, "la")
texto(d, "Estilo: potência, armadura e onda", 210, 110, 24,
      OURO, "la")
texto(d, "COMANDOS DELE:", 30, 162, 27, OURO, "la")
linhas = ["A soco  B chute (agachado = baixo)",
          "X  PUNHO SÍSMICO: onda que avança (forte 50)",
          "Cima+X  Agarrão Potente: não defende, lança",
          "Frente+X  Prensa Potente armadura (20)",
          "Trás+X  Guarda Potente postura (20)"]
for i, linha in enumerate(linhas):
    texto(d, linha, 30, 196 + i * 34, 26, (255, 255, 255), "la")
texto(d, "Final do Arcade · cena 3/4 · A avança · B pula",
      480, 517, 25, OURO)
tela.convert("RGB").save(OUT / "208-ending-tela-baixo-campeao.png")
print("renders 202-208 gerados (espelho, nao captura)")
