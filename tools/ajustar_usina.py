#!/usr/bin/env python3
"""Deriva a Usina do Mobile p/ 3DS sem esticar: 960x540 -> 400x225,
completando 400x240 com faixas escuras (teto/chao). Antes o asset
400x225 era desenhado em 400x240 e esticava 6,7% na vertical."""
from pathlib import Path
from PIL import Image
raiz = Path(__file__).resolve().parent.parent
master = raiz.parent / "mobile/app/src/main/assets/cenarios/bar.png"
im = Image.open(master).convert("RGB").resize((400, 225), Image.LANCZOS)
saida = Image.new("RGB", (400, 240), (5, 10, 8))
saida.paste(im, (0, 7))
# Chao continua na faixa de baixo, sem distorcer o cenario
saida.paste(im.crop((0, 217, 400, 225)), (0, 232))
saida.save(raiz / "gfx/cenario_bar.png")
print("cenario_bar.png 400x240 sem esticar (400x225 + faixas)")
