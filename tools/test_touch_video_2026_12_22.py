#!/usr/bin/env python3
"""Painel touch igual video (2026-12-22): direcional
virtual esquerda cima/direita + botoes redondos por
acao. Geometria dentro da tela de baixo 320x240,
hit-test circular e diagonal, sem atlas novo."""
import math, re, subprocess, sys, zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
main = (RAIZ / "source/main.c").read_text()
codigo = main[main.index("#include <3ds.h>"):]
falhas, total = [], 0

def ok(cond, nome):
    global total
    total += 1
    if not cond:
        falhas.append(nome)

cx = int(re.search(r"#define DPAD_CX (\d+)", codigo).group(1))
cy = int(re.search(r"#define DPAD_CY (\d+)", codigo).group(1))
ok(cx < 160 and cy < 130, f"direcional esquerda cima ({cx},{cy})")
ok(cx >= 70, "direcional mais pra direita da metade esquerda")

def arr(nome):
    m = re.search(rf"TOUCH_{nome}\[6\]=\{{([\d,]+)\}}", codigo)
    return [float(v) for v in m.group(1).split(",")]

bx, by, br = arr("CX"), arr("CY"), arr("R")
ok(len(bx) == 6, "6 botoes")
ok(all(x - r >= 160 and x + r <= 320 and 40 <= y - r and
       y + r <= 205 for x, y, r in zip(bx, by, br)),
   "botoes redondos a direita dentro da tela")
ok(br[0] == max(br), "soco (A) e o maior")
ok(all(math.hypot(bx[i] - bx[j], by[i] - by[j]) >=
       (br[i] + br[j]) * 0.92
       for i in range(6) for j in range(i + 1, 6)),
   "botoes sem sobreposicao forte")
ok("touchDirecaoEm" in codigo and "KEY_RIGHT" in codigo,
   "direcional touch com diagonal")
ok("extraHeld|=touchDirHeld" in codigo, "direcional entra no input")
ok("acao==2&&lut[idxLocal].energia>=SUPER_CUSTO" in codigo,
   "especial pulsa com super")
ok("segurar anda · 2 toques corre · cima pula" in codigo,
   "dica intuitiva na tela")
ok('VERSAO_JOGO "0.159.0"' in codigo, "sem bump")
with zipfile.ZipFile(RAIZ / "gfx.zip") as z:
    ok(len(z.namelist()) == 1343, "gfx.zip 1343, sem PNG novo")
r = subprocess.run(["sh", "tools/check_syntax.sh"], cwd=RAIZ,
                   capture_output=True, text=True)
ok(r.returncode == 0, "sintaxe stubs")
print(f"{total - len(falhas)}/{total} ok; "
      f"FALHAS: {falhas or 'nenhuma'}")
sys.exit(1 if falhas else 0)
