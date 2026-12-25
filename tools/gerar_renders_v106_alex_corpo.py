#!/usr/bin/env python3
"""Renders-espelho 0.106.0 ALEX: CORPO, TRANSICOES
E ASSINATURA TICK A TICK (386-388). Sprites reais
de gfx/ nos frames/escalas/dy das tabelas novas
CLIP_ALEX_*_TICK_Q (lidas do gerador) -- NAO e
captura do 3DS, guardados (regra 3 imagens/3h).
Recombinacao sobre poses aprovadas, nao desenho
a mao KOF 2002."""
import importlib.util
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
D = (BASE / "source/main.c").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_alex_corpo_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
CLIPS = G.gerar()
# numero do frame no atlas pelo enum FR_* do main.c
enum = re.search(r"enum \{ FR_IDLE=0,(.*?)\n\};", D, re.S)
FRAMES = {"FR_IDLE": 0}
n = 1
for nome in re.findall(r"(FR_\w+)(?:=(\d+))?", enum.group(1)):
    if nome[1]:
        n = int(nome[1])
    FRAMES[nome[0]] = n
    n += 1


def font(n_, bold=True):
    return ImageFont.truetype(F if bold else FR, n_)


def fundo():
    im = Image.new("RGB", (960, 540), (16, 10, 34))
    d = ImageDraw.Draw(im)
    for i in range(18):
        f = i / 17
        d.rectangle([0, i * 30, 960, i * 30 + 31],
                    fill=(16 + int(30 * f), 10,
                          34 + int(40 * (1 - f))))
    d.polygon([(0, 540), (960, 540), (960, 452), (0, 452)],
              fill=(38, 26, 58))
    d.line([(0, 452), (960, 452)], fill=(255, 140, 60),
           width=3)
    return im, d


def titulo(d, txt, sub):
    d.text((480, 42), txt, font=font(32),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 80), sub, font=font(18, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 108, 780, 112], fill=(255, 140, 60))


def sprite(im, lut, frame, cx, chao=452, alt=300,
           escx=100, escy=100, dy=0, alfa=255, virar=False):
    # Alex recombina f56-f59 no imgLut (atlas sem
    # folga): agachar/taunt/vitoria-meio e tonto-meio
    frame = {56: 42, 57: 44, 58: 45, 59: 40}.get(
        frame, frame)
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    if virar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    a = int(alt * escy / 100 * sp.height / 208)
    larg = int(sp.width * a / sp.height * escx / 100)
    sp = sp.resize((max(larg, 1), max(a, 1)), Image.NEAREST)
    if alfa < 255:
        canal = sp.getchannel("A").point(
            lambda v: v * alfa // 255)
        sp.putalpha(canal)
    im.paste(sp, (cx - larg // 2, chao - a + dy * 3), sp)


def sombra(d, cx, chao, larg=58):
    d.ellipse([cx - larg, chao - 10, cx + larg, chao + 11],
              fill=(10, 6, 22))


def tempo(clip, qi):
    q = CLIPS[clip][0][qi]
    return (FRAMES[q["frame"]], q["tr"][2], q["tr"][3],
            q["tr"][1])


def fileira(im, d, itens, chao, alt=140, passo=152, x0=104):
    for k, (clip, qi, nome) in enumerate(itens):
        cx = x0 + k * passo
        fr, ex, ey, dy = tempo(clip, qi)
        sombra(d, cx, chao)
        sprite(im, "alex", fr, cx, chao=chao, alt=alt,
               escx=ex, escy=ey, dy=dy)
        d.text((cx, chao + 24), nome, font=font(14),
               fill=(235, 230, 250), anchor="mm")


# 386: corpo -- idle/andar/correr + pulo/pouso
im, d = fundo()
titulo(d, "ALEX: IDLE \u00b7 ANDAR \u00b7 CORRER",
       "tick a tick \u2014 r\u00e1pido, baixo e dram\u00e1tico, estreito, caixa igual")
fileira(im, d, [("CLIP_ALEX_IDLE_TICK_Q", 0, "idle q0"),
                ("CLIP_ALEX_IDLE_TICK_Q", 22, "q22 pico"),
                ("CLIP_ALEX_ANDAR_TICK_Q", 0, "andar q0"),
                ("CLIP_ALEX_ANDAR_TICK_Q", 15, "q15 passo"),
                ("CLIP_ALEX_CORRER_TICK_Q", 0, "correr q0"),
                ("CLIP_ALEX_CORRER_TICK_Q", 9, "q9 voo")], 268)
fileira(im, d, [("CLIP_ALEX_PULAR_TICK_Q", 1, "pulo q1 fundo"),
                ("CLIP_ALEX_PULAR_TICK_Q", 10, "q10 subida"),
                ("CLIP_ALEX_PULAR_TICK_Q", 24, "q24 queda"),
                ("CLIP_ALEX_POUSO_TICK_Q", 0, "pouso q0 afunda"),
                ("CLIP_ALEX_POUSO_TICK_Q", 4, "q4 assenta"),
                ("CLIP_ALEX_AGACHAR_TICK_Q", 26, "agachado q26")],
        478)
im.save(OUT / "386-corpo-alex-idle-andar-pulo.png")

# 387: transicoes e reacoes
im, d = fundo()
titulo(d, "ALEX: VIRAR \u00b7 DASH \u00b7 ESQUIVA \u00b7 REA\u00c7\u00d5ES",
       "giro fundo dissolve \u00b7 skid de 8 \u00b7 cair/levantar tick a tick")
fileira(im, d, [("CLIP_ALEX_VIRAR_TICK_Q", 2, "virar q2 fundo"),
                ("CLIP_ALEX_DASH_FRENTE_TICK_Q", 6, "dash q6"),
                ("CLIP_ALEX_SKID_TICK_Q", 2, "skid q2 freia"),
                ("CLIP_ALEX_ESQUIVA_TICK_Q", 13, "esquiva q13"),
                ("CLIP_ALEX_APANHAR_TICK_Q", 0, "apanhar q0!"),
                ("CLIP_ALEX_BLOQ_TROCA_TICK_Q", 3, "postura q3")],
        268)
fileira(im, d, [("CLIP_ALEX_TONTO_TICK_Q", 0, "tonto q0"),
                ("CLIP_ALEX_QUEDA_PEND_TICK_Q", 9, "queda q9"),
                ("CLIP_ALEX_CAIR_CHAO_TICK_Q", 20, "cair q20"),
                ("CLIP_ALEX_CAIR_KO_TICK_Q", 37, "K.O. q37"),
                ("CLIP_ALEX_LEVANTAR_TICK_Q", 7, "levantar q7"),
                ("CLIP_ALEX_MAX_TICK_Q", 10, "MAX q10")], 478)
im.save(OUT / "387-transicoes-alex-virar-cair.png")

# 388: assinatura -- entrada/taunt/vitoria
im, d = fundo()
titulo(d, "ALEX: ENTRADA \u00b7 TAUNT \u00b7 VIT\u00d3RIA",
       "assinatura tick a tick \u00b7 bandana azul \u00b7 poser \u00b7 painel alex-*-tick")
for cx, clip, qi, nome in [
        (200, "CLIP_ALEX_ENTRADA_TICK_Q", 40,
         "alex-entrada-tick q40/75"),
        (480, "CLIP_ALEX_TAUNT_TICK_Q", 14,
         "alex-taunt-tick q14/28"),
        (760, "CLIP_ALEX_VITORIA_TICK_Q", 10,
         "alex-vitoria-tick q10/27")]:
    sombra(d, cx, 452, 92)
    fr, ex, ey, dy = tempo(clip, qi)
    sprite(im, "alex", fr, cx, chao=452, alt=300,
           escx=ex, escy=ey, dy=dy)
    d.text((cx, 486), nome, font=font(16),
           fill=(235, 230, 250), anchor="mm")
im.save(OUT / "388-assinatura-alex-entrada-vitoria.png")
print("renders 386-388 ok")
