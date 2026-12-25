#!/usr/bin/env python3
"""0.24.5/0.24.7: boca original nitida (sem expressao
redesenhada/overlay), Alex original de bandana azul (sem
paleto/chapeu), tempo infinito nas Opcoes + treino
infinito automatico, HUD Opcao A mantido, gfx.zip 340."""
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
main = (BASE / "source/main.c").read_text()

# boca original: dentes brancos do sorriso original de volta
# no rosto (Alex/Piu bem visiveis), sem overlay por codigo
for nome, minimo in (("alex", 3), ("piu", 12)):  # 0.145.0 canvas 168
    im = Image.open(GFX / f"{nome}_f00.png").convert("RGBA")
    px = im.load()
    # faixa da boca (0.24.7 sem margem; antes a camisa branca
    # do paleto inflava a conta do Alex)
    dentes = sum(1 for y in range(6, 40) for x in range(im.width)
                 if px[x, y][3] > 160 and min(px[x, y][:3]) > 180)
    assert dentes > minimo, (nome, dentes)
    print(nome, "boca original (dentes no rosto):", dentes, "px")
assert "BOCA ORIGINAL" in main
assert "expressoes_faciais.py ja expressam" not in main

# Alex original (0.24.7): bandana azul + camiseta preta,
# sem camisa branca/gravata/chapeu de mafioso
im = Image.open(GFX / "alex_f00.png").convert("RGBA")
px = im.load()
bandana = sum(1 for y in range(0, 45) for x in range(im.width)
              if px[x, y][3] > 160 and px[x, y][2] >= 105
              and px[x, y][2] > px[x, y][0] + 45)
brancos = sum(1 for y in range(58, 125) for x in range(25, 75)
              if px[x, y][3] > 160 and min(px[x, y][:3]) > 205)
assert bandana > 100 and brancos < 60, (bandana, brancos)
assert '"Bandana Azul"' in main \
    and '"Mafioso: Paleto e Chapeu"' not in main
print("alex original: bandana", bandana, "px, branco tronco",
      brancos, "px")

# tempo: 30/60/99/Infinito, sentinela 0, sem decrementar nem
# acabar por tempo, bonus zerado, HUD INF, treino "--",
# PvP aceita p[2]=0 (protocolo v3 compativel)
for trecho in (
    "static const int tempos[4]={30,60,99,0}",
    'snprintf(buf,sizeof(buf),"Infinito")',
    "tempoRound=(optTempo>0?optTempo:99)*60",
    "if(modo!=MODO_TREINO&&optTempo>0&&--tempoRound<=0)",
    "else if(modo!=MODO_TREINO&&optTempo>0&&tempoRound==0)",
    "(optTempo>0?(tempoRound/60)*5:0)",
    'optTempo==0?"INF"',
    'modo==MODO_TREINO?"--"',
    "if(p[2]==0||(p[2]>=30&&p[2]<=99))optTempo=p[2];",
    '#define VERSAO_JOGO "0.162.0"',
):
    assert trecho in main, trecho
print("main.c: tempo infinito + treino infinito + PvP ok")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
    assert z.testzip() is None
print("test_boca_mafia_tempo: OK (boca original, Alex bandana,",
      "tempo infinito, zip 340)")
