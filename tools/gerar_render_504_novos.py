#!/usr/bin/env python3
"""Render-espelho 504: 5 novos lutadores (provisorios)
na mesma altura, idle/assinatura + soco + taunt.
Nao e captura do 3DS nem arte aprovada."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
NOVOS = [("joao", "JOÃO SEQUELA"), ("jonathan", "JONATHAN"),
         ("rafael", "RAFAEL"), ("gil", "GIL MARVILA"),
         ("pv", "PV")]
W, H = 1400, 820
im = Image.new("RGB", (W, H), (16, 10, 34))
d = ImageDraw.Draw(im)
try:
    fonte = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    fonte2 = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
except OSError:
    fonte = fonte2 = ImageFont.load_default()
d.text((W // 2, 34), "NOVOS LUTADORES — SPRITES PROVISÓRIOS",
       font=fonte, fill=(250, 204, 21), anchor="mm")
d.text((W // 2, 72), "aguardando folha A-E e veredito do Guigo · "
       "mesma altura · render-espelho, não é captura do 3DS",
       font=fonte2, fill=(216, 180, 254), anchor="mm")
for i, (slug, nome) in enumerate(NOVOS):
    cx = 150 + i * 275
    for j, (frame, rotulo) in enumerate(
            [(60, "assinatura"), (15, "soco"), (27, "taunt")]):
        sp = Image.open(BASE / "gfx" / f"{slug}_f{frame:02d}.png")
        alt = 190
        larg = max(1, round(sp.width * alt / sp.height))
        sp = sp.resize((larg, alt), Image.LANCZOS)
        chao = 300 + j * 215
        d.line([(cx - 120, chao), (cx + 120, chao)],
               fill=(139, 92, 246), width=3)
        im.paste(sp, (cx - larg // 2, chao - alt), sp)
        d.text((cx, chao + 14), rotulo, font=fonte2,
               fill=(190, 181, 220), anchor="mm")
    d.text((cx, 108), nome, font=fonte2,
           fill=(255, 255, 255), anchor="mm")
out = BASE / "renders/504-novos-lutadores-provisorios.png"
im.save(out)
print(out)
