#!/usr/bin/env python3
"""Renders-espelho 0.107.0 ALEX: SONS/EFEITOS DE
ASSINATURA + SUMIR RECUANDO (389-391). Sprites
reais de gfx/ + forma de onda REAL dos buffers
novos (audio.c compilado no host, PCM despejado)
+ cortes/fumaca desenhados pelas mesmas formulas
do main.c -- NAO e captura do 3DS, guardados
(regra 3 imagens/3h)."""
import math
import struct
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
AZUL = (59, 130, 246)
AZUL_CLARO = (147, 197, 253)
VERMELHO = (235, 60, 40)

SHIM = (BASE / "tools/test_alex_sons_efeitos.py"
        ).read_text().split('shim = r"""')[1].split('"""')[0]
HARNESS = r"""
#include <stdio.h>
#include <math.h>
#include "audio.c"
int main(int argc,char **argv){
 for(int i=0;i<1024;i++)
  tabelaSeno[i]=sinf((float)i/1024.0f*6.2831853f);
 renderizarAlex();
 for(int i=0;i<9;i++){char nome[512];
  snprintf(nome,sizeof nome,"%s/som%d.pcm",argv[1],i);
  FILE *f=fopen(nome,"wb");
  fwrite(alexSons[i].buf,2,alexSons[i].n,f);
  fclose(f);}
 return 0;}
"""
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    (td / "3ds.h").write_text(SHIM)
    (td / "h.c").write_text(HARNESS)
    subprocess.run(["gcc", "-O1", "-I", str(td), "-I",
                    str(BASE / "source"), str(td / "h.c"),
                    "-o", str(td / "h"), "-lm"], check=True)
    subprocess.run([str(td / "h"), str(td)], check=True)
    PCM = []
    for i in range(9):
        dados = (td / f"som{i}.pcm").read_bytes()
        PCM.append(struct.unpack(f"<{len(dados)//2}h", dados))


def font(n, bold=True):
    return ImageFont.truetype(F if bold else FR, n)


def fundo():
    im = Image.new("RGB", (960, 540), (16, 10, 34))
    d = ImageDraw.Draw(im, "RGBA")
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
           virar=False, alfa=255, escx=100):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    if virar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    a = int(alt * sp.height / 208)
    larg = int(sp.width * a / sp.height * escx / 100)
    sp = sp.resize((max(larg, 1), max(a, 1)), Image.NEAREST)
    if alfa < 255:
        canal = sp.getchannel("A").point(
            lambda v: v * alfa // 255)
        sp.putalpha(canal)
    im.paste(sp, (cx - larg // 2, chao - a), sp)


def onda(d, idx, x0, y0, larg, alt, rotulo):
    """forma de onda real do buffer idx (pico por coluna)"""
    pcm = PCM[idx]
    d.rectangle([x0, y0, x0 + larg, y0 + alt],
                fill=(24, 16, 44), outline=AZUL)
    meio = y0 + alt // 2
    d.line([(x0, meio), (x0 + larg, meio)],
           fill=(40, 70, 120))
    for c in range(larg - 8):
        ini = c * len(pcm) // (larg - 8)
        fim = max(ini + 1, (c + 1) * len(pcm) // (larg - 8))
        pico = max(abs(v) for v in pcm[ini:fim]) / 32767
        h = max(1, int(pico * (alt // 2 - 4)))
        d.line([(x0 + 4 + c, meio - h), (x0 + 4 + c, meio + h)],
               fill=AZUL_CLARO)
    d.text((x0 + larg // 2, y0 + alt + 16), rotulo,
           font=font(15), fill=(235, 230, 250), anchor="mm")


def corte(d, cx, cy, virado, comp, cor=AZUL, alfa=235):
    """mesmo corte do main.c: lamina + miolo branco"""
    dx, dy = virado * comp * 0.5, comp * 0.34
    d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)],
           fill=cor + (alfa,), width=6)
    d.line([(cx - dx * 0.82, cy - dy * 0.82),
            (cx + dx * 0.82, cy + dy * 0.82)],
           fill=(239, 246, 255, alfa), width=3)


def fumaca(d, cx, pes, altura, forca=1.0, fase=40.0):
    for k in range(5):
        ciclo = (fase * 0.045 + k * 0.21) % 1.0
        px = cx + ((k % 3) - 1) * altura * 0.16 + \
            math.sin(fase * 0.13 + k * 2.4) * 9
        py = pes - altura * (0.16 + 0.62 * ciclo)
        w = altura * (0.16 + 0.12 * ciclo) * (0.7 + 0.5 * forca)
        alfa = int((1 - ciclo * 0.6) * (48 + 82 * forca))
        cor = (148, 163, 184) if k % 2 else (200, 190, 220)
        d.ellipse([px - w / 2, py - w * 0.2,
                   px + w / 2, py + w * 0.2],
                  fill=cor + (alfa,))


def cortes(d, cx, pes, altura, virado, n, cor=AZUL,
           fase=40.0):
    for k in range(n):
        ciclo = (fase * 0.06 + k / n) % 1.0
        corte(d, cx + virado * ((k % 3) - 1) * altura * 0.20,
              pes - altura * (0.20 + 0.66 * ciclo), virado,
              altura * 0.32, cor,
              int((1 - ciclo * 0.5) * 235))


# 389: whiff/impacto/defesa + guarda de cortes
im, d = fundo()
titulo(d, "ALEX: WHIFF · IMPACTO · DEFESA",
       "corte seco — forma de onda real dos buffers")
cortes(d, 150, 452, 300, 1, 3)
sprite(im, "alex", 15, 150, alt=300)
sprite(im, "alex", 23, 810, alt=300, virar=True)
for k in range(5):  # guarda de cortes segmentados
    am = -1.15 + 2.30 * (k + 0.5) / 5 + math.pi
    corte(d, 810 + math.cos(am) * 102,
          452 - 156 + math.sin(am) * 94, -1, 60)
onda(d, 0, 300, 140, 170, 72, "soco rápido (whiff)")
onda(d, 1, 500, 140, 170, 72, "chute/CD (whiff)")
onda(d, 2, 300, 268, 170, 72, "impacto: corte seco")
onda(d, 3, 500, 268, 170, 72, "defesa: corte aparado")
d.text((530, 412),
       "cortes azuis da bandana atrás do sprite · sem chama",
       font=font(16, False), fill=(191, 219, 254), anchor="mm")
im.save(OUT / "389-sons-alex-whiff-impacto-defesa.png")

# 390: super/SDM/MAX + sequencia de cortes
im, d = fundo()
titulo(d, "ALEX: SUPER · SDM · MODO MAX",
       "CORTE PELAS COSTAS — sem sino dourado genérico")
fumaca(d, 190, 452, 320, 0.85)
cortes(d, 190, 452, 320, 1, 5)
# f19 do especial aprovado traz a chama antiga no
# sprite (pendencia de arte); espelho usa frame limpo
sprite(im, "alex", 17, 190, alt=320)
fumaca(d, 790, 452, 300, 0.85, fase=70.0)
cortes(d, 790, 452, 300, -1, 5, cor=VERMELHO, fase=70.0)
sprite(im, "darkness", 21, 790, alt=300, virar=True)
onda(d, 4, 350, 140, 280, 72, "super CORTE PELAS COSTAS")
onda(d, 5, 350, 268, 280, 72, "SDM (cortes mais fundos)")
onda(d, 6, 405, 378, 170, 44, "Modo MAX dele")
im.save(OUT / "390-sons-alex-super-sdm-max.png")

# 391: Sumir Recuando dissolvendo + entrada/vitoria
im, d = fundo()
titulo(d, "ALEX: SUMIR RECUANDO · ENTRADA · VITÓRIA",
       "dec 0–2 estreita · dec 3–9 some · dec 10–12 reaparece")
# fileira do recuo: dec, alfa do sprite, sombra, forca
for k, (dec, alfa, sombra_larg, forca) in enumerate([
        (0, 255, 58, 0.35), (2, 255, 40, 0.75),
        (5, 0, 20, 1.0), (9, 0, 20, 1.0),
        (11, 255, 46, 0.55)]):
    cx = 130 + k * 175
    d.ellipse([cx - sombra_larg, 442, cx + sombra_larg, 463],
              fill=(10, 6, 22))
    fumaca(d, cx, 452, 210, forca, fase=30.0 + dec * 4)
    cortes(d, cx, 452, 210, 1, 3, fase=30.0 + dec * 4)
    if alfa:
        sprite(im, "alex", 42, cx, alt=210, alfa=alfa,
               escx=92 if dec == 2 else 100)
    d.text((cx, 486),
           f"dec {dec}" + (" some" if alfa == 0 else ""),
           font=font(16), fill=(235, 230, 250), anchor="mm")
onda(d, 7, 150, 140, 300, 64, "entrada (aparece + tchan)")
onda(d, 8, 510, 140, 300, 64, "vitória (frase + cortes)")
d.text((480, 250),
       "só desenho: invuln. 14f e frame data de sempre",
       font=font(16, False), fill=(191, 219, 254), anchor="mm")
im.save(OUT / "391-alex-sumir-recuando-entrada-vitoria.png")
print("renders 389-391 ok")
