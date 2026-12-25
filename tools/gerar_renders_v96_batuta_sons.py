#!/usr/bin/env python3
"""Renders-espelho 0.96.0 BATUTA: SONS DE ASSINATURA
(356-358). Sprites reais de gfx/ + forma de onda
REAL dos buffers novos (audio.c compilado no host,
PCM despejado e desenhado) -- NAO e captura do 3DS,
guardados (regra 3 imagens/3h)."""
import struct
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

SHIM = (BASE / "tools/test_batuta_sons_assinatura.py"
        ).read_text().split('shim = r"""')[1].split('"""')[0]
HARNESS = r"""
#include <stdio.h>
#include <math.h>
#include "audio.c"
int main(int argc,char **argv){
 for(int i=0;i<1024;i++)
  tabelaSeno[i]=sinf((float)i/1024.0f*6.2831853f);
 renderizarBatuta();
 for(int i=0;i<10;i++){char nome[512];
  snprintf(nome,sizeof nome,"%s/som%d.pcm",argv[1],i);
  FILE *f=fopen(nome,"wb");
  fwrite(batutaSons[i].buf,2,batutaSons[i].n,f);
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
    for i in range(10):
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


def sprite(im, lut, frame, cx, chao=452, alt=280,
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
                fill=(24, 16, 44), outline=(147, 82, 255))
    meio = y0 + alt // 2
    d.line([(x0, meio), (x0 + larg, meio)],
           fill=(90, 60, 140))
    for c in range(larg - 8):
        ini = c * len(pcm) // (larg - 8)
        fim = max(ini + 1, (c + 1) * len(pcm) // (larg - 8))
        pico = max(abs(v) for v in pcm[ini:fim]) / 32767
        h = max(1, int(pico * (alt // 2 - 4)))
        d.line([(x0 + 4 + c, meio - h), (x0 + 4 + c, meio + h)],
               fill=(255, 170, 60))
    d.text((x0 + larg // 2, y0 + alt + 16), rotulo,
           font=font(15), fill=(235, 230, 250), anchor="mm")


# 356: whiff/impacto/defesa/carga
im, d = fundo()
titulo(d, "BATUTA: WHIFF · IMPACTO · ARMADURA · CARGA",
       "sons de assinatura dele — forma de onda real dos buffers")
sprite(im, "batuta", 15, 150, alt=300)
sprite(im, "batuta", 17, 810, alt=300, virar=True)
onda(d, 0, 300, 140, 170, 72, "soco pesado (whiff)")
onda(d, 1, 500, 140, 170, 72, "chute/rasteira (whiff)")
onda(d, 2, 300, 268, 170, 72, "impacto sísmico")
onda(d, 3, 500, 268, 170, 72, "armadura/Guarda")
onda(d, 4, 400, 378, 170, 44, "carga do Punho Sísmico")
im.save(OUT / "356-sons-batuta-whiff-impacto-carga.png")

# 357: super/SDM/MAX
im, d = fundo()
titulo(d, "BATUTA: SUPER · SDM · MODO MAX",
       "Onda Sísmica Gigante com riff/gutural — sem sino genérico")
sprite(im, "batuta", 37, 190, alt=320)
sprite(im, "darkness", 21, 790, alt=300, virar=True)
onda(d, 5, 350, 140, 280, 72, "super Onda Sísmica Gigante")
onda(d, 6, 350, 268, 280, 72, "SDM (vida baixa, mais fundo)")
onda(d, 7, 405, 378, 170, 44, "Modo MAX dele")
im.save(OUT / "357-sons-batuta-super-sdm-max.png")

# 358: entrada/vitoria
im, d = fundo()
titulo(d, "BATUTA: ENTRADA · VITÓRIA",
       "assinatura junto do PRONTO e no lugar do jingle genérico")
sprite(im, "batuta", 40, 180, alt=320)
sprite(im, "batuta", 44, 790, alt=320, virar=True)
onda(d, 8, 330, 170, 300, 80, "entrada (rugido + acorde death)")
onda(d, 9, 330, 320, 300, 80, "vitória (riff descendo + acorde)")
im.save(OUT / "358-sons-batuta-entrada-vitoria.png")
print("renders 356-358 ok")
