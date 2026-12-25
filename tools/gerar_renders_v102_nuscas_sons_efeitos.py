#!/usr/bin/env python3
"""Renders-espelho 0.102.0 NUSCAS: SONS/EFEITOS DE
ASSINATURA (374-376). Sprites reais de gfx/ + forma
de onda REAL dos buffers novos (audio.c compilado
no host, PCM despejado) + folhas desenhadas pelas
mesmas formulas do main.c -- NAO e captura do 3DS,
guardados (regra 3 imagens/3h)."""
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
VERDE = (74, 222, 128)
OUTONO = (249, 140, 50)

SHIM = (BASE / "tools/test_nuscas_sons_efeitos.py"
        ).read_text().split('shim = r"""')[1].split('"""')[0]
HARNESS = r"""
#include <stdio.h>
#include <math.h>
#include "audio.c"
int main(int argc,char **argv){
 for(int i=0;i<1024;i++)
  tabelaSeno[i]=sinf((float)i/1024.0f*6.2831853f);
 renderizarNuscas();
 for(int i=0;i<9;i++){char nome[512];
  snprintf(nome,sizeof nome,"%s/som%d.pcm",argv[1],i);
  FILE *f=fopen(nome,"wb");
  fwrite(nuscasSons[i].buf,2,nuscasSons[i].n,f);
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
    d = ImageDraw.Draw(im)
    for i in range(18):
        f = i / 17
        d.rectangle([0, i * 30, 960, i * 30 + 31],
                    fill=(16 + int(30 * f), 10,
                          34 + int(40 * (1 - f))))
    d.polygon([(0, 540), (960, 540), (960, 452), (0, 452)],
              fill=(38, 26, 58))
    d.line([(0, 452), (960, 452)], fill=(147, 82, 255),
           width=3)
    return im, d


def titulo(d, txt, sub):
    d.text((480, 42), txt, font=font(32),
           fill=(248, 246, 255), anchor="mm")
    d.text((480, 80), sub, font=font(18, False),
           fill=(216, 180, 254), anchor="mm")
    d.rectangle([180, 108, 780, 112], fill=(147, 82, 255))


def sprite(im, lut, frame, cx, chao=452, alt=300,
           virar=False):
    sp = Image.open(BASE / "gfx" /
                    ("%s_f%02d.png" % (lut, frame))
                    ).convert("RGBA")
    if virar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    a = int(alt * sp.height / 208)
    larg = int(sp.width * a / sp.height)
    sp = sp.resize((max(larg, 1), max(a, 1)), Image.NEAREST)
    im.paste(sp, (cx - larg // 2, chao - a), sp)


def onda(d, idx, x0, y0, larg, alt, rotulo):
    """forma de onda real do buffer idx (pico por coluna)"""
    pcm = PCM[idx]
    d.rectangle([x0, y0, x0 + larg, y0 + alt],
                fill=(24, 16, 44), outline=VERDE)
    meio = y0 + alt // 2
    d.line([(x0, meio), (x0 + larg, meio)],
           fill=(60, 110, 80))
    for c in range(larg - 8):
        ini = c * len(pcm) // (larg - 8)
        fim = max(ini + 1, (c + 1) * len(pcm) // (larg - 8))
        pico = max(abs(v) for v in pcm[ini:fim]) / 32767
        h = max(1, int(pico * (alt // 2 - 4)))
        d.line([(x0 + 4 + c, meio - h), (x0 + 4 + c, meio + h)],
               fill=VERDE)
    d.text((x0 + larg // 2, y0 + alt + 16), rotulo,
           font=font(15), fill=(235, 230, 250), anchor="mm")


def folha(d, cx, cy, ang, tam, cor):
    """mesma folha do main.c: lamina + veio"""
    dx, dy = math.cos(ang), math.sin(ang)
    px, py = -dy, dx
    d.polygon([(cx + dx * tam, cy + dy * tam),
               (cx - dx * tam * 0.7 + px * tam * 0.42,
                cy - dy * tam * 0.7 + py * tam * 0.42),
               (cx - dx * tam * 0.7 - px * tam * 0.42,
                cy - dy * tam * 0.7 - py * tam * 0.42)],
              fill=cor)
    d.line([(cx - dx * tam * 0.7, cy - dy * tam * 0.7),
            (cx + dx * tam, cy + dy * tam)],
           fill=(220, 252, 220), width=2)


def redemoinho(d, cx, pes, altura, n, cor, fase=40.0):
    for k in range(n):
        ciclo = (fase * 0.055 + k / n) % 1.0
        ang = fase * 0.16 + k * 6.2832 / n
        raio = altura * 0.40
        folha(d, cx + math.cos(ang) * raio,
              pes - altura * (0.12 + 0.72 * ciclo),
              ang + 1.57, 22, cor)


# 374: whiff/impacto/defesa + folhas da guarda
im, d = fundo()
titulo(d, "NUSCAS: WHIFF · IMPACTO · DEFESA",
       "giro/vento/folha — forma de onda real dos buffers")
redemoinho(d, 150, 452, 300, 6, VERDE)
sprite(im, "nuscas", 15, 150, alt=300)
sprite(im, "nuscas", 22, 810, alt=300, virar=True)
for k in range(5):  # guarda de folhas segmentadas
    am = -1.15 + 2.30 * (k + 0.5) / 5 + math.pi
    folha(d, 810 + math.cos(am) * 102,
          452 - 156 + math.sin(am) * 94, am + 1.57, 17, VERDE)
onda(d, 0, 300, 140, 170, 72, "soco girando (whiff)")
onda(d, 1, 500, 140, 170, 72, "chute/CD (whiff)")
onda(d, 2, 300, 268, 170, 72, "impacto folha/vento")
onda(d, 3, 500, 268, 170, 72, "defesa: folhas seguram")
d.text((480, 412), "folhas atrás do sprite · sem computador/erro",
       font=font(16, False), fill=(180, 240, 200), anchor="mm")
im.save(OUT / "374-sons-nuscas-whiff-impacto-defesa.png")

# 375: super/SDM/MAX + redemoinho
im, d = fundo()
titulo(d, "NUSCAS: SUPER · SDM · MODO MAX",
       "GIRO SAMAMBAIA TOTAL — sem sino dourado genérico")
redemoinho(d, 190, 452, 320, 8, VERDE)
sprite(im, "nuscas", 17, 190, alt=320)  # chute giratorio
# (f19/f39 do especial tem a janela verde do sprite
# aprovado; o espelho usa o frame limpo do giro)
redemoinho(d, 790, 452, 300, 8, OUTONO, fase=70.0)
sprite(im, "darkness", 21, 790, alt=300, virar=True)
onda(d, 4, 350, 140, 280, 72, "super GIRO SAMAMBAIA TOTAL")
onda(d, 5, 350, 268, 280, 72, "SDM (redemoinho mais fundo)")
onda(d, 6, 405, 378, 170, 44, "Modo MAX dele")
im.save(OUT / "375-sons-nuscas-super-sdm-max.png")

# 376: entrada/vitoria + folhas caindo
im, d = fundo()
titulo(d, "NUSCAS: ENTRADA · VITÓRIA",
       "assinatura junto do PRONTO e no lugar do jingle genérico")
redemoinho(d, 180, 452, 320, 6, VERDE, fase=25.0)
sprite(im, "nuscas", 27, 180, alt=320)
for n in range(8):  # folhas caindo na vitoria
    ciclo = (60 * 0.012 + n * 0.137) % 1.0
    folha(d, 790 + ((n % 4) - 1.5) * 66 +
          math.sin(60 * 0.09 + n * 2.3) * 14,
          452 - 300 * (1.02 - 0.92 * ciclo),
          60 * 0.11 + n * 1.7, 14, VERDE)
sprite(im, "nuscas", 45, 790, alt=320, virar=True)
onda(d, 7, 330, 170, 300, 80, "entrada (voltas calmas + folha)")
onda(d, 8, 330, 320, 300, 80, "vitória (frase + farfalhar)")
im.save(OUT / "376-sons-nuscas-entrada-vitoria.png")
print("renders 374-376 ok")
