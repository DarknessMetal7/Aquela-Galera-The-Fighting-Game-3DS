#!/usr/bin/env python3
"""0.24.7 SKIN UNICA com visual ORIGINAL (Guigo): uma roupa
so, sem troca L/R/UI/palette swap, sempre skin 1; Alex de
camiseta preta metal + bandana azul (sem paleto/chapeu),
Nuscas de camiseta oliva (sem casaco/touca), Mushi de
camiseta vermelha (sem avental de tatuador), Piu azul
detalhado mantido, Darkness/Batuta mantidos, Assombrado
fixo de olhos vermelhos, todos idle 95x208 escala 1,02,
gfx.zip 340 integro."""
import hashlib
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
main = (BASE / "source/main.c").read_text()

# codigo: versao, roupa unica original na ficha, sem troca
assert '#define VERSAO_JOGO "0.162.0"' in main
for nome in ('"Trevas Profundas"', '"Clássico"',
             '"Camiseta Verde"', '"Azul Detalhado"',
             '"Camisa Vermelha"', '"Bandana Azul"',
             '"Olhos Vermelhos"'):
    assert nome in main, nome
for proibido in ("skins[5]", ".skins", "SKIN_TINT", "SOMBRA_SKINS",
                 "L/R roupa", "/ 05",
                 "skin=rand()%5", "skinCpu=rand()%5",
                 "skinJogador=rand()%5",
                 '"Casaco e Touca"', '"Tatuador Vermelho/Preto"',
                 '"Mafioso: Paleto e Chapeu"', "226.0f/208.0f",
                 "1.0865f"):
    assert proibido not in main, proibido
# 0.52.0 L/R sao controles remapeaveis, nao roupa
assert "skin unica: L/R nao troca roupa" in main
assert "KEY_L,KEY_R" in main  # tabela de botoes dos controles
# todos na escala do Darkness (1,02 nas 7 fichas)
assert main.count(",1.02f") >= 7
# Assombrado fixo: olhos vermelhos da skin 1
assert "SOMBRA_FIXA=" in main
assert "COR_CONST(255,70,70),COR_CONST(235,60,60)" in main
# PvP v3: bytes de skin no pacote, leitura forcada 0
for trecho in ("get8(b,&p);l->skin=0;", "l->skinSombra=0;",
               "skinRemoto=0;", "skinTimeJog[k]=0;",
               "skinTimeCpu[k]=0;"):
    assert trecho in main, trecho
print("main.c: skin unica original, sem L/R/UI/tint/margem, "
      "sombra fixa, PvP ok")


def conta(nome, f, cond, caixa=None):
    im = Image.open(GFX / f"{nome}_f{f:02d}.png").convert("RGBA")
    if caixa:
        im = im.crop(caixa)
    return sum(1 for r, g, b, a in im.getdata()
               if a > 160 and cond(r, g, b))


# Alex original: bandana azul no topo dos 46 (sem chapeu),
# camiseta preta no tronco (sem camisa branca de paleto)
for f in range(46):
    im = Image.open(GFX / f"alex_f{f:02d}.png").convert("RGBA")
    assert im.height <= 208, (f, im.size)
bandana = conta("alex", 0, lambda r, g, b: b >= 105 and b > r + 45,
                (0, 0, 95, 45))
branco_tronco = conta("alex", 0,
                      lambda r, g, b: min(r, g, b) > 205,
                      (25, 58, 75, 125))
assert bandana > 100, bandana
assert branco_tronco < 60, branco_tronco  # so estampa/dentes
print("alex original: bandana", bandana, "px, branco tronco",
      branco_tronco, "px (sem paleto)")

# Nuscas original: camiseta oliva, cabelo (sem touca/casaco
# verde-escuro longo): oliva claro no tronco, sem barra
oliva = conta("nuscas", 0,
              lambda r, g, b: g - b >= 22 and abs(r - g) <= 22
              and 60 <= g <= 165,
              (15, 45, 85, 125))
assert oliva > 500, oliva  # 0.145.0 canvas 168
print("nuscas original: camiseta oliva", oliva, "px")

# Mushi original: camiseta vermelha cheia no tronco (sem
# avental escuro no centro), rosto de pele
vermelho = conta("mushi", 0, lambda r, g, b: r > 110 and g < 80)
vermelho_centro = conta("mushi", 0,
                        lambda r, g, b: r > 110 and g < 80,
                        (34, 45, 66, 112))
rosto_pele = conta("mushi", 0,
                   lambda r, g, b: r > 170 and g > 105 and r > g + 25,
                   (48, 8, 78, 50))
assert vermelho > 700 and vermelho_centro > 250 \
    and rosto_pele > 100, \
    (vermelho, vermelho_centro, rosto_pele)  # 0.145 canvas 168
print("mushi original: vermelho", vermelho, "centro",
      vermelho_centro, "rosto pele", rosto_pele)

# Piu detalhado mantido: corrente dourada + azul
ouro = conta("piu", 0,
             lambda r, g, b: r > 215 and g > 170 and b < 95,
             (20, 38, 85, 85))
azul = conta("piu", 0, lambda r, g, b: b > r + 38 and b > 90)
assert ouro > 12 and azul > 1500, (ouro, azul)  # 0.145 canvas 168
print("piu detalhado mantido: corrente", ouro, "px, azul",
      azul, "px")

# 0.145.0 guarda nova: canvas 168, 162px igual pros seis
for nome in ("batuta", "nuscas", "piu", "mushi", "alex",
             "darkness"):
    im = Image.open(GFX / f"{nome}_f00.png").convert("RGBA")
    caixa = im.getchannel("A").getbbox()
    assert im.height == 168, (nome, im.size)
    assert caixa[3] - caixa[1] == 162, (nome, caixa)

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    assert len(nomes) == 1343 and z.testzip() is None
    assert nomes[-4:] == ["icon.png", "banner.png", "banner.wav",
                           "RealFighters3DS.rsf"], nomes[-4:]
    for nome in ("alex", "nuscas", "mushi", "piu"):
        assert z.read(f"gfx/{nome}_f00.png") == \
            (GFX / f"{nome}_f00.png").read_bytes(), nome
    for nome in ("alex", "nuscas", "mushi"):
        assert z.read(f"gfx/retrato_{nome}.png") == \
            (GFX / f"retrato_{nome}.png").read_bytes(), nome
esperado = {"banner.png": "9823b193f8cbd37324831b60d812e323",
            "icon.png": "62cd1b405b78cf18dafde13c3da4ec28",
            "gfx/logo.png": "07560a5499baf76e9e58f99bc2af3317"}
for rel, md5 in esperado.items():
    assert hashlib.md5((BASE / rel).read_bytes()).hexdigest() == md5, rel
assert "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf").read_text()
print("test_skin_unica: OK (roupa unica original, bandana/"
      "oliva/vermelha, corrente do Piu, sombra vermelha, "
      "zip 340, banner/icone/logo)")
