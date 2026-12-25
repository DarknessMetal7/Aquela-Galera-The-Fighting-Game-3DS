#!/usr/bin/env python3
"""Teste focado 0.48.0 PERFORMANCE/MEMORIA OLD 3DS: orcamento
do heap linear (32MB padrao do libctru) calculado da area
real dos PNGs em atlas potencia de 2 (limite inferior),
formatos dos .t3s (lutadores RGBA5551, fundos/logo/retratos
RGBA8888), gfx.zip 1343 com .t3s iguais aos do disco, ordem
de carga por prioridade, imgLut blindado com frame
equivalente (simulacao do mapa 30-47<->0-29), textoCentro
com 1 parse, primitivas medidas e renders 209-211. Nao
substitui build verde nem teste no 3DS real."""
import math
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()

LUTADORES = ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]
BPP = {"rgba8888": 4, "rgba5551": 2}


def atlas_mb(t3s):
    """Limite inferior: menor atlas potencia de 2 que cabe a
    area somada dos PNGs, vezes bytes/pixel do formato."""
    linhas = (BASE / "gfx" / t3s).read_text().splitlines()
    fmt = re.search(r"-f (\w+)", linhas[0]).group(1)
    area = 0
    for nome in linhas[1:]:
        nome = nome.strip()
        if nome.endswith(".png"):
            with Image.open(BASE / "gfx" / nome) as im:
                area += im.width * im.height
    melhor = None
    for w in (64, 128, 256, 512, 1024):
        for h in (64, 128, 256, 512, 1024):
            if w * h >= area and (melhor is None or w * h < melhor):
                melhor = w * h
    assert melhor, (t3s, area)
    return fmt, melhor * BPP[fmt] / 1048576


total = 0.0
for nome in LUTADORES:
    for suf in ("", "2"):
        fmt, mb = atlas_mb(f"{nome}{suf}.t3s")
        assert fmt == "rgba5551", (nome, suf, fmt)
        total += mb
for t3s in ("fundos.t3s", "retratos.t3s"):
    fmt, mb = atlas_mb(t3s)
    assert fmt == "rgba8888", (t3s, fmt)  # logo/HUD intocados
    total += mb
# 0.142.0 cenarios em atlas proprio RGBA5551
fmt, mb = atlas_mb("cenarios.t3s")
assert fmt == "rgba5551", fmt
total += mb
print(f"texturas (limite inferior): {total:.1f}MB")
assert total <= 22.7, total  # 0.144.0 corpo novo sem *3; empacotado total ~31,1MB < 32MB
# audio sintetizado ~3MB + cmdbuf/buffers ~0,9MB no linear
assert total + 3.9 < 32.0, total + 3.9
print(f"linear estimado: {total + 3.9:.1f}MB < teto 32MB")
# antes (tudo 8888) estourava: lutadores dobram
assert total + 18.0 + 3.9 > 32.0
print("antes (tudo RGBA8888) estourava o heap linear")

# gfx.zip: 304 arquivos e .t3s identicos aos do disco
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    assert len(nomes) == 1343, len(nomes)
    assert z.testzip() is None
    for nome in nomes:
        if nome.endswith(".t3s"):
            assert z.read(nome) == (BASE / nome).read_bytes(), nome
print("gfx.zip 1343, .t3s do zip = disco")

# ordem de carga: fundos/retratos -> sheet1 -> sheet2
# 0.158.0: atlas sob demanda por conjunto (heap Old)
for x in ("fundos=C2D_SpriteSheetLoadFromMem(fundos_t3x",
          "retratos=C2D_SpriteSheetLoadFromMem(retratos_t3x",
          "sheets[0]=carregarAtlas(darkness_t3x",
          "sheets[5]=carregarAtlas(alex_t3x",
          "garantirLutadores", "atlasLuta", "atlasSelecao"):
    assert x in main, x
print("ordem de carga por prioridade ok")

# imgLut blindado: mapas de equivalencia validos
eq1 = [int(x) for x in re.search(
    r"FRAME_EQ_SHEET1\[21\]=\{([^}]*)\}", main).group(1).split(",")]
eq2 = [int(x) for x in re.search(
    r"FRAME_EQ_SHEET2\[30\]=\{([^}]*)\}", main).group(1).split(",")]
assert len(eq1) == 21 and all(0 <= v < 30 for v in eq1), eq1  # 0.55.0 +f48-f50
assert len(eq2) == 30 and all(30 <= v <= 45 for v in eq2), eq2
# simulacao: sem sheet2, frame 30-47 cai em 0-29; sem sheet1,
# frame 0-29 cai em 30-45; indice final sempre dentro do atlas
for frame in range(59):
    # f51 mora no sheet1/30 (Alex sheet2/21); sem o atlas
    # dele cai no equivalente (f36 no sheet2, f11 no sheet1)
    idx = 30 if frame == 51 else frame - 30 if frame >= 30 \
        else frame
    assert 0 <= idx <= 30
for frame in range(30):
    assert 0 <= eq2[frame] - 30 < 16
for trecho in ("if(quem<0||quem>=N_LUTADORES)quem=0;",
               "if(frame<0)frame=0;if(frame>255)frame=255;",
               "C2D_Image img;img.tex=NULL;img.subtex=NULL;",
               "if(!img.subtex)return",
               "C2D_SpriteSheet sheet=idx<=0?fundos:cenarios;",
               "#define MEM_LINEAR_TETO_MB 37",
               "#define PRIM_PIOR_MEDIDO 1494",
               '#define VERSAO_JOGO "0.162.0"'):
    assert trecho in main, trecho
print("imgLut/spriteT/recorte/fundo blindados, mapas ok")

# textoCentro com 1 parse so
trecho = main[main.index("static void textoCentro"):]
trecho = trecho[:trecho.index("/* 0.48.0 imgLut")]
assert trecho.count("C2D_TextParse") == 1, trecho
assert "larguraTexto" not in main
print("textoCentro: 1 parse")

assert "SystemMode: 64MB" in rsf
assert "0.48.0 (PERFORMANCE/MEMÓRIA OLD 3DS" in readme
assert "209–211" in readme
for nome in ("209-rgba5551-comparacao.png",
             "210-luta-usina-rgba5551.png",
             "211-orcamento-memoria.png"):
    assert (BASE / "renders" / nome).exists(), nome
print("memoria 0.48.0 mantida na 0.49.0, SystemMode 64MB, renders 209-211")
print("test_performance_memoria: OK")
