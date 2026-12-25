#!/usr/bin/env python3
"""0.164.0 Guigo 2026-12-22 21:23: rosto mais centralizado
no quadro da tela de baixo do 3DS + tela de baixo propria
de todos os personagens. Trava: retratos 64x64 derivados
centrados (fonte f29/f00), geometria do quadro/desenho
centrada, nome/estilo/comandos proprios dos 12 no painel
de baixo, Sombra com busto proprio centrado, gfx.zip =
disco nos retratos, versao."""
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
SRC = (BASE / "source/main.c").read_text()
falhas = []


def check(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


PRINCIPAIS = (("darkness", 40), ("batuta", 32), ("nuscas", 30),
              ("piu", 35), ("mushi", 32), ("alex", 34))
NOVOS = (("joao", 4), ("jonathan", -14), ("rafael", -6),
         ("gil", -16), ("pv", -14))
FUNDO = (26, 12, 48, 255)

for nome, x in PRINCIPAIS:
    r = Image.open(GFX / f"retrato_{nome}.png").convert("RGBA")
    origem = Image.open(GFX / f"{nome}_f29.png").convert("RGBA")
    esperado = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    esperado.alpha_composite(origem.crop((x, 0, x + 64, 64)), (0, 4))
    check(r.size == (64, 64) and list(r.getdata())
          == list(esperado.getdata()),
          f"{nome} retrato centrado do f29 x={x} +4y")

for nome, dx in NOVOS:
    r = Image.open(GFX / f"retrato_{nome}.png").convert("RGBA")
    im = Image.open(GFX / f"{nome}_f00.png").convert("RGBA")
    lado = min(im.width, int(im.height * 0.62))
    x0 = max(0, im.width // 2 - lado // 2)
    base = Image.new("RGBA", (64, 64), FUNDO)
    base.alpha_composite(
        im.crop((x0, 0, x0 + lado, lado)).resize((64, 64),
                                                 Image.LANCZOS))
    esperado = Image.new("RGBA", (64, 64), FUNDO)
    esperado.alpha_composite(base, (dx, 4))
    check(r.size == (64, 64) and list(r.getdata())
          == list(esperado.getdata()),
          f"{nome} retrato provisorio centrado dx={dx} +4y")

t3s = (GFX / "retratos.t3s").read_text().splitlines()
check(t3s[1:] == [f"retrato_{n}.png" for n, _ in
                  PRINCIPAIS + NOVOS], "retratos.t3s 11 na ordem")

# geometria tela de baixo: quadro 6,6 58x58 (centro 35,35),
# retrato 64->50 desenhado em 10,10 (centro 35,35)
for trecho in ("C2D_DrawRectSolid(6,6,0.5f,58,58,COR(250,204,21))",
               "C2D_DrawRectSolid(8,8,0.52f,54,54,COR(24,10,46))",
               "C2D_DrawImageAt(img,10,10,0.6f,pt,50.0f/64.0f,50.0f/64.0f)",
               # Sombra: cabeca 25,12 20x28 -> centro x=35
               "C2D_DrawEllipseSolid(25,12,0.62f,20,28,COR(7,4,14))",
               "texto(70,10,0.58f,COR(255,255,255),f->completo)"):
    check(trecho in SRC, f"painel baixo: {trecho[:44]}")

# tela de baixo propria: arrays de estilo/comandos com 12
for arr in ("estilo", "esp", "unico", "frente", "tras", "taunt"):
    m = re.search(rf"const char\*{arr}\[N_(?:SELECAO|LUTADORES)\]=\{{(.*?)\}};",
                  SRC, re.S)
    n = len(re.findall(r'"(?:[^"\\]|\\.)*"', m.group(1))) if m else 0
    check(n == 12, f"painel baixo {arr} proprio dos 12 ({n})")

check('#define VERSAO_JOGO "0.165.0"' in SRC, "versao 0.165.0")
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    check(z.testzip() is None and len(z.namelist()) == 1591,
          "gfx.zip 1591 CRC")
    for nome, _ in PRINCIPAIS + NOVOS:
        check(z.read(f"gfx/retrato_{nome}.png")
              == (GFX / f"retrato_{nome}.png").read_bytes(),
              f"gfx.zip retrato_{nome} = disco")

print(f"\n{len(falhas)} falhas")
raise SystemExit(1 if falhas else 0)
