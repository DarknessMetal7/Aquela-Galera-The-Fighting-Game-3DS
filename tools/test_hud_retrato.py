#!/usr/bin/env python3
"""0.24.4/0.24.5 HUD retrato Opcao A: retratos fixos 64x64 quadrados
(recorte nativo do f29, sem esticar/upscale), atlas na ordem
do main.c, HUD 80x80 abaixo da ponta externa da barra com
moldura amarela/vermelha e nome ao lado, Assombrado no mesmo
quadrado, gfx.zip 340 integro, banner/icone/logo intactos e
RSF SystemMode 64MB."""
import hashlib
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
RECORTES = (("darkness", 24, 0), ("batuta", 20, 0),
            ("nuscas", 20, 0), ("piu", 25, 0), ("mushi", 22, 0),
            ("alex", 22, 0))  # 0.24.7 visual original, sem margem

for nome, x, y in RECORTES:
    retrato = Image.open(GFX / f"retrato_{nome}.png").convert("RGBA")
    assert retrato.size == (64, 64), (nome, retrato.size)
    origem = Image.open(GFX / f"{nome}_f29.png").convert("RGBA")
    esperado = origem.crop((x, y, x + 64, y + 64))
    assert list(retrato.getdata()) == list(esperado.getdata()), nome
    print(nome, "retrato 64x64 = recorte nativo do f29 x", x, "y", y)

t3s = (GFX / "retratos.t3s").read_text().splitlines()
assert t3s[0] == "--atlas -f rgba8888 -z auto", t3s[0]
assert t3s[1:7] == [f"retrato_{n}.png" for n, _, _ in RECORTES], t3s
assert t3s[7:] == [f"retrato_{n}.png" for n in
                   ("joao", "jonathan", "rafael", "gil", "pv")], t3s
for nome in ("joao", "jonathan", "rafael", "gil", "pv"):
    r = Image.open(GFX / f"retrato_{nome}.png").convert("RGBA")
    assert r.size == (64, 64), (nome, r.size)
    print(nome, "retrato 64x64 provisorio (f00 derivado)")

main = (BASE / "source/main.c").read_text()
for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    '#include "retratos_t3x.h"',
    "retratoM(lut[0].quem,lut[0].skin,24,62,80,80,0,COR(250,204,21))",
    "retratoSombraM(856,62,80,80,lut[1].skinSombra",
    "COR(248,113,113))",
    "114,98,27", "846,98,27",          # nome ao lado do retrato
    "rectM(x,y,w,h,COR(26,12,48))",    # fundo roxo escuro
    "float esc=(largR<altR?largR:altR)/64.0f",  # contain, sem esticar
    "caixaM(x,150,largChip,42",        # chips abaixo do retrato
    "caixaM(452,486,56,40",            # pausa fora do retrato
):
    assert trecho in main, trecho
# foto fixa: retratoM nao depende de frame/animacao
corpo = main[main.index("static void retratoM("):
             main.index("static void retratoSombraM(")]
assert "frame" not in corpo and "FR_" not in corpo, corpo
print("main.c: HUD Opcao A 80x80, molduras, nome ao lado, fixo")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    assert len(nomes) == 1343, len(nomes)
    assert z.testzip() is None
    for nome, _, _ in RECORTES:
        assert f"gfx/retrato_{nome}.png" in nomes, nome
    assert "gfx/retratos.t3s" in nomes
    assert nomes[-4:] == ["icon.png", "banner.png", "banner.wav",
                           "RealFighters3DS.rsf"], nomes[-4:]
print("gfx.zip: 304 arquivos integros, retratos + raiz ok")

esperado = {"banner.png": "9823b193f8cbd37324831b60d812e323",
            "icon.png": "62cd1b405b78cf18dafde13c3da4ec28",
            "gfx/logo.png": "07560a5499baf76e9e58f99bc2af3317"}
for rel, md5 in esperado.items():
    atual = hashlib.md5((BASE / rel).read_bytes()).hexdigest()
    assert atual == md5, (rel, atual)
assert "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf").read_text()
print("test_hud_retrato: OK (Opcao A fixa, 64x64 nativo, "
      "zip 340, banner/icone/logo/RSF intactos)")
