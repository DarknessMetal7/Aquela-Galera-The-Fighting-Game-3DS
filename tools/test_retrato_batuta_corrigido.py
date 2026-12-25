#!/usr/bin/env python3
"""Regressao: retrato da direita encara o centro no 3DS.

O Guigo apontou o retrato do Batuta ao contrario no render
505. O retratoM do jogo ja recebia esp=1 no lado direito;
o render-espelho e que tinha esquecido o espelho.
"""
from pathlib import Path

from PIL import Image, ImageChops

BASE = Path(__file__).resolve().parent.parent
FONTE = (BASE / "source/main.c").read_text(encoding="utf-8")
GERADOR = (BASE / "tools/gerar_render_506_retrato_batuta_corrigido.py"
           ).read_text(encoding="utf-8")
falhas = []


def checa(cond, rotulo):
    print(("OK  " if cond else "FALHA ") + rotulo)
    if not cond:
        falhas.append(rotulo)


checa("else retratoM(lut[1].quem,lut[1].skin,856,62,80,80,1," in FONTE
      and "else C2D_DrawImageAt(img,dx+64.0f*esc,dy,0.65f,pt,-esc,esc);"
      in FONTE,
      "HUD 3DS espelha retrato do lado direito")
checa("QUADRO_INTERIOR = (859, 65, 934, 140)" in GERADOR
      and "transpose(Image.FLIP_LEFT_RIGHT)" in GERADOR,
      "gerador do render 506 espelha so o interior do quadro")

antes = Image.open(
    BASE / "renders/505-visual-fluido-darkness-batuta.png").convert("RGB")
depois = Image.open(
    BASE / "renders/506-retrato-batuta-corrigido.png").convert("RGB")
quadro = (859, 65, 934, 140)
esperado = antes.crop(quadro).transpose(Image.FLIP_LEFT_RIGHT)
checa(ImageChops.difference(
    esperado, depois.crop(quadro)).getbbox() is None,
    "506: interior do retrato e o espelho exato do 505")
fora_antes = antes.copy()
fora_depois = depois.copy()
for img in (fora_antes, fora_depois):
    img.paste((0, 0, 0), quadro)
checa(ImageChops.difference(fora_antes, fora_depois).getbbox() is None,
      "506: nada fora do retrato mudou")

if falhas:
    raise SystemExit(f"{len(falhas)} falha(s): {falhas}")
print("retrato Batuta 3DS: tudo verde")
