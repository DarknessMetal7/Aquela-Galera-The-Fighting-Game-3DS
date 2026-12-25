#!/usr/bin/env python3
# Aquela Galera The Fighting Game 3DS: icon.png e banner.wav
# (banner/logo novos: tools/gerar_logo.py, 0.9.0).
# Arte: opcao 2 escolhida pelo Guigo (2026-12-16) — logo REAL FIGHTERS
# em chamas vermelhas com caveira e "By DarknessMetal7".
import math
import random
import struct
import wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

raiz = Path(__file__).resolve().parent.parent
opcao = (raiz.parent / "opcoes" /
         "media-generation-banner-real-fighters-by-darkne-0-"
         "c7428be6-9056-4d9a-9514-3aa8789d737b.webp")
arte = Image.open(opcao).convert("RGB")
w, h = arte.size

# Banner 256x128: recorte central 2:1 (logo inteiro, sem esticar)
larg = h * 2
x0 = (w - larg) // 2
banner = arte.crop((x0, 0, x0 + larg, h)).resize((256, 128), Image.LANCZOS)
banner = ImageEnhance.Contrast(banner).enhance(1.05)
banner = banner.filter(ImageFilter.UnsharpMask(radius=1.2, percent=80))
banner.save(raiz / "banner.png")
print("banner.png", banner.size)

# Icone 48x48: caveira de olhos vermelhos do centro da arte
cx, cy, lado = w // 2, int(h * 0.13), int(h * 0.26)
icone = arte.crop((cx - lado // 2, max(0, cy - lado // 2),
                   cx + lado // 2, max(0, cy - lado // 2) + lado))
icone = icone.resize((48, 48), Image.LANCZOS)
icone = ImageEnhance.Contrast(icone).enhance(1.08)
icone = icone.filter(ImageFilter.UnsharpMask(radius=1, percent=90))
icone.save(raiz / "icon.png")
print("icon.png", icone.size)

# Som do banner: original, metal sombrio — dois acordes de potencia
# distorcidos com sopro de chamas, stereo 44100 Hz, 2.8s (<=3s).
taxa, dur = 44100, 2.8
n = int(taxa * dur)
rng = random.Random(7)
frames = bytearray()
ruido = 0.0
for i in range(n):
    t = i / taxa
    ruido = ruido * 0.92 + rng.uniform(-1, 1) * 0.08  # chama filtrada
    v = ruido * 0.55 * math.exp(-t * 1.1) * min(1.0, t * 18)
    for inicio, freqs, decai in [
            (0.0, [82.4, 123.5, 164.8, 329.6], 1.5),    # E grave
            (1.35, [110.0, 164.8, 220.0, 440.0], 2.0)]:  # A mais agudo
        if t >= inicio:
            tt = t - inicio
            env = min(1.0, tt * 40) * math.exp(-tt * decai)
            s = sum(a * math.sin(2 * math.pi * f * tt)
                    for f, a in zip(freqs, [0.5, 0.34, 0.28, 0.14]))
            v += env * math.tanh(s * 1.8) * 0.75  # distorcao suave
    esq = int(max(-1.0, min(1.0, v)) * 32767)
    dir_ = int(max(-1.0, min(1.0, v * 0.94 + ruido * 0.05)) * 32767)
    frames += struct.pack("<hh", esq, dir_)
with wave.open(str(raiz / "banner.wav"), "wb") as arq:
    arq.setnchannels(2)
    arq.setsampwidth(2)
    arq.setframerate(taxa)
    arq.writeframes(bytes(frames))
print("banner.wav stereo 44100", dur, "s")

# Render de conferencia: banner e icone ampliados (nearest, tamanho real
# marcado) — resultado fiel aos arquivos, nao captura do aparelho.
folha = Image.new("RGB", (800, 580), (14, 8, 22))
d = ImageDraw.Draw(folha)
d.text((24, 16), "REAL FIGHTERS 3DS - BANNER E ICONE (opcao 2)",
       fill=(255, 220, 160))
folha.paste(banner.resize((768, 384), Image.NEAREST), (16, 48))
d.rectangle([16, 48, 784, 432], outline=(200, 40, 40), width=2)
folha.paste(banner, (24, 452))
folha.paste(icone.resize((96, 96), Image.NEAREST), (320, 452))
folha.paste(icone, (440, 500))
d.text((24, 440), "256x128 real", fill=(220, 200, 255))
d.text((320, 436), "icone 48x48 (x2 e real)", fill=(220, 200, 255))
folha.save(raiz / "renders" / "12-banner-icone.png")
print("renders/12-banner-icone.png", folha.size)
