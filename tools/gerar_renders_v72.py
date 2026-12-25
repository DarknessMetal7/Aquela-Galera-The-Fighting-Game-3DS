#!/usr/bin/env python3
"""Renders-espelho 0.72.0 ACESSIBILIDADE (284-286).
Espelho desenhado por codigo nas mesmas coordenadas
virtuais 960x540 do main.c -- NAO e captura do 3DS."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "renders"
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(n): return ImageFont.truetype(F, n)
def txt(d, s, x, y, n, cor, anc="mm"):
    d.text((x, y), s, font=font(n), fill=cor, anchor=anc)
def fundo(d):
    d.rectangle([0, 0, 960, 540], fill=(16, 8, 34))
    d.ellipse([760, 30, 900, 170], fill=(88, 40, 140))
    d.polygon([(0, 540), (960, 430), (960, 540)], fill=(30, 10, 50))
    d.line([(0, 540), (960, 430)], fill=(220, 38, 38), width=4)

# 284: OPCOES pagina 3 ACESSIBILIDADE
img = Image.new("RGB", (960, 540)); d = ImageDraw.Draw(img); fundo(d)
d.rounded_rectangle([150, 24, 810, 516], 14, fill=(12, 6, 28),
                    outline=(139, 92, 246), width=3)
txt(d, "OPÇÕES", 480, 62, 44, (255, 255, 255))
d.line([(300, 88), (660, 88)], fill=(220, 38, 38), width=3)
txt(d, "ACESSIBILIDADE · 3/3", 480, 108, 18, (216, 180, 254))
linhas = [("Flashes", "Reduzidos"), ("Tremor da câmera", "Reduzido"),
          ("Indicadores por forma", "Ligados"),
          ("Alto contraste do HUD", "Ligado"),
          ("Restaurar padrão", "Aperte A")]
for i, (rot, val) in enumerate(linhas):
    y = 140 + i * 48
    if i == 0:
        d.polygon([(182, y - 26), (600, y - 26), (584, y + 20),
                   (166, y + 20)], fill=(76, 18, 120))
    txt(d, rot, 250, y, 24, (255, 255, 255) if i == 0
        else (226, 216, 248), "lm")
    d.rounded_rectangle([600, y - 23, 800, y + 23], 8,
                        fill=(20, 10, 38),
                        outline=(250, 204, 21) if i == 0
                        else (139, 92, 246), width=2)
    if i == 0:
        txt(d, "<", 618, y, 24, (250, 204, 21))
        txt(d, ">", 782, y, 24, (250, 204, 21))
    txt(d, val, 700, y, 23, (250, 204, 21))
txt(d, "impacto e piscadas: normal, reduzidos ou desligados"
    " · salvo no SD", 480, 446, 16, (255, 238, 238))
d.rounded_rectangle([380, 456, 580, 504], 10, fill=(40, 16, 70),
                    outline=(139, 92, 246), width=2)
txt(d, "VOLTAR (B)", 480, 480, 24, (255, 255, 255))
img.save(OUT / "284-opcoes-acessibilidade.png")

# 285: HUD forma + % + alto contraste
img = Image.new("RGB", (960, 540)); d = ImageDraw.Draw(img); fundo(d)
d.rectangle([0, 440, 960, 540], fill=(24, 14, 44))
for idx, (x, frac, pct) in enumerate([(28, 0.87, "87%"),
                                      (532, 0.42, "42%")]):
    w, y, h = 400, 16, 40
    d.polygon([(x - 7, y - 7), (x + w + 7, y - 7),
               (x + w + 7, y + h + 7), (x - 7, y + h + 7)],
              fill=(255, 255, 255))
    d.rectangle([x, y, x + w, y + h], fill=(0, 0, 0))
    fw = w * frac; fx = x if idx == 0 else x + w - fw
    cor = (62, 205, 105) if frac > 0.5 else (245, 190, 32)
    d.rectangle([fx, y, fx + fw, y + h], fill=cor)
    for i in range(1, 10):
        d.rectangle([x + w * i / 10 - 1, y, x + w * i / 10 + 1, y + h],
                    fill=(0, 0, 0))
    if idx == 0:
        d.rectangle([x + 4, y + 8, x + 90, y + 32], fill=(3, 2, 12))
        d.polygon([(x + 16, y + 12), (x + 28, y + 28),
                   (x + 4, y + 28)], fill=(255, 255, 255))
        txt(d, pct, x + 34, y + 20, 19, (255, 255, 255), "lm")
    else:
        d.rectangle([x + w - 90, y + 8, x + w - 4, y + 32],
                    fill=(3, 2, 12))
        d.rectangle([x + w - 28, y + 13, x + w - 12, y + 29],
                    fill=(255, 255, 255))
        txt(d, pct, x + w - 34, y + 20, 19, (255, 255, 255), "rm")
d.rounded_rectangle([436, 8, 524, 82], 8, fill=(8, 6, 20),
                    outline=(250, 204, 21), width=3)
txt(d, "60", 480, 45, 40, (255, 255, 255))
txt(d, "▲ J1 · ■ J2 + % de vida — sem depender de cor",
    480, 120, 22, (255, 238, 238))
txt(d, "alto contraste: moldura branca grossa + fundo preto",
    480, 152, 20, (216, 180, 254))
txt(d, "retrato Opção A e layout intactos", 480, 500, 18,
    (170, 155, 205))
img.save(OUT / "285-hud-forma-contraste.png")

# 286: flash/tremor normal x reduzido x desligado
img = Image.new("RGB", (960, 540)); d = ImageDraw.Draw(img); fundo(d)
txt(d, "FLASHES E TREMOR", 480, 52, 36, (255, 255, 255))
paineis = [("NORMAL", 140, 6.5, (255, 240, 220)),
           ("REDUZIDO", 49, 2.3, (255, 240, 220)),
           ("DESLIGADO", 0, 0.0, (255, 240, 220))]
for i, (nome, alfa, tremor, cor) in enumerate(paineis):
    x = 40 + i * 310
    d.rounded_rectangle([x, 110, x + 280, 430], 12,
                        fill=(24, 12, 46), outline=(139, 92, 246),
                        width=2)
    base = Image.new("RGB", (260, 220), (40, 20, 70))
    bd = ImageDraw.Draw(base)
    bd.ellipse([70, 40, 190, 200], fill=(120, 60, 180))
    if alfa:
        veu = Image.new("RGB", (260, 220), cor)
        base = Image.blend(base, veu, alfa / 255)
    img.paste(base, (x + 10, 150))
    txt(d, nome, x + 140, 132, 22, (250, 204, 21))
    txt(d, f"flash alfa {alfa}", x + 140, 396, 19,
        (255, 255, 255))
    txt(d, f"tremor K.O. {tremor:.1f}".replace(".", ","),
        x + 140, 420, 19, (216, 180, 254))
txt(d, "só o desenho local muda — PvP/replay sem campo novo",
    480, 480, 20, (255, 238, 238))
img.save(OUT / "286-flash-tremor-niveis.png")
print("renders 284-286 ok")
