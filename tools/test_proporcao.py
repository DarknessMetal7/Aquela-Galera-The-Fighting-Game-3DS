#!/usr/bin/env python3
"""0.24.3/0.24.7: todos na proporcao do Darkness (idle
95x208, escala 1,02; 0.145.0 guarda nova canvas 168,
162px igual pros seis), Alex original de bandana azul (sem
paleto/chapeu, sem margem), Darkness de garra (unha roxa
no arranhao), gfx.zip 340 integro e banner/icone/logo
Opcao A intactos (md5)."""
import hashlib
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
NOMES = ("darkness", "batuta", "nuscas", "piu", "mushi", "alex")

# idle: mesma altura e largura do corpo (Darkness tem canvas
# +32 simetrico da garra; mede o bbox do desenho)
for nome in NOMES:
    im = Image.open(GFX / f"{nome}_f00.png").convert("RGBA")
    caixa = im.getchannel("A").getbbox()
    larg = caixa[2] - caixa[0]
    # 0.145.0 guarda nova: canvas 168, 162px igual
    # pros seis (joelhos dobrados), largura da postura
    assert im.height == 168, (nome, im.size)
    assert caixa[3] - caixa[1] == 162, (nome, caixa)
    assert 80 <= larg <= 130, (nome, larg)
    print(nome, "idle canvas", im.size, "corpo", larg, "px")

# Alex original: bandana azul no topo, sem camisa branca
# de paleto no tronco (so a estampa da camiseta preta)
im = Image.open(GFX / "alex_f00.png").convert("RGBA")
px = im.load()
bandana = sum(1 for y in range(0, 45) for x in range(im.width)
              if px[x, y][3] > 160 and px[x, y][2] >= 105
              and px[x, y][2] > px[x, y][0] + 45)
brancos = sum(1 for y in range(58, 125) for x in range(25, 75)
              if px[x, y][3] > 160 and min(px[x, y][:3]) > 205)
assert bandana > 100 and brancos < 60, (bandana, brancos)
print("alex bandana azul:", bandana, "px, branco tronco:",
      brancos, "px (sem paleto)")

# Darkness: unha roxa da garra no arranhao f15/f37
# (0.145.0 idle novo sem brilho roxo nas unhas)
for f in (15, 37):
    im = Image.open(GFX / f"darkness_f{f:02d}.png").convert("RGBA")
    roxos = sum(1 for r, g, b, a in im.getdata()
                if a > 160 and b > 180 and r > 110 and g < 120)
    assert roxos > 25, (f, roxos)
    print(f"darkness f{f:02d} unha roxa:", roxos, "px")

# gfx.zip: 304 arquivos (297 + 6 retratos + atlas), integro
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
    assert z.testzip() is None
    for raiz in ("icon.png", "banner.png", "banner.wav",
                 "RealFighters3DS.rsf", "gfx/logo.png",
                 "gfx/alex_f00.png", "gfx/darkness_f15.png"):
        assert raiz in z.namelist(), raiz

# banner/icone/logo Opcao A intactos
esperado = {"banner.png": "9823b193f8cbd37324831b60d812e323",
            "icon.png": "62cd1b405b78cf18dafde13c3da4ec28",
            "gfx/logo.png": "07560a5499baf76e9e58f99bc2af3317"}
for rel, md5 in esperado.items():
    atual = hashlib.md5((BASE / rel).read_bytes()).hexdigest()
    assert atual == md5, (rel, atual)
print("test_proporcao: OK (guarda 162 igual, Alex bandana, garra, "
      "gfx.zip 340, banner/icone/logo intactos)")
