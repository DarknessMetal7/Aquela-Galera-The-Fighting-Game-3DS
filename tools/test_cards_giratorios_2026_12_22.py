#!/usr/bin/env python3
"""0.165.0 cards giratorios (Guigo 2026-12-22 noite):
frente = ilustracao, tocar na tela de baixo ou A gira
animado (24 quadros) pro verso com as informacoes,
tocar/A de novo gira de volta pra frente, B volta pra
grade; bloqueado gira sem spoiler. Tela de baixo
propria com retrato de rosto centrado (0.164.0) mantida.
Sem PNG/atlas novo (gfx.zip identico). Prova no motor
real (tools/captura-real): save RFCD1 temporario com
Darkness/Jhonatan/Sombra liberados, roteiro abre o
card, TOUCH vira pro verso e A vira de volta, medindo
a largura da moldura dourada nos PNGs do proprio jogo
(frente larga -> giro estreito -> verso largo)."""
import hashlib
import math
import os
import subprocess
import tempfile
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
SRC = (BASE / "source/main.c").read_text()
falhas = []


def check(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


# ---- versao + gfx intocado (delta sem arte nova) ----
check('#define VERSAO_JOGO "0.165.0"' in SRC, "versao 0.165.0")
gfx = (BASE / "gfx.zip").read_bytes()
check(len(gfx) == 26665732, f"gfx.zip tamanho {len(gfx)}")
check(hashlib.sha256(gfx).hexdigest() ==
      "ec8963cc168b79aed29b581901391e3a63019bef29ee32e"
      "604dbb5bbe820f9a1", "gfx.zip sha256 identico ao 0.164.0")
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    check(z.testzip() is None and len(z.namelist()) == 1591,
          "gfx.zip 1591 entradas CRC")

# ---- estado/giro ----
for trecho in ("#define CARDS_GIRO_FRAMES 24",
               "static int cardsVerso=0,cardsGiroTimer=0;",
               "cardsMostrandoVerso", "cardsGiroEscalaX",
               "cardsAbrirDetalhe", "cardsFecharDetalhe",
               "cardsVirar", "desenharCardFrenteM",
               "desenharCardVersoM", "cardsEscalaDesenho"):
    check(trecho in SRC, f"giro: {trecho}")


def escala(timer):
    if timer <= 0:
        return 1.0
    p = 1.0 - timer / 24
    e = p * p * (3 - 2 * p)
    return max(0.035, abs(math.cos(math.pi * e)))


check(escala(24) == 1.0, "giro comeca em escala 1 (frente)")
check(escala(12) == 0.035, "giro no meio = perfil do card")
check(escala(0) == 1.0, "giro termina em escala 1 (verso)")
seq = [escala(t) for t in range(24, -1, -1)]
check(all(a >= b for a, b in zip(seq[:13], seq[1:13])),
      "primeira metade fecha monotonicamente")
check(all(a <= b for a, b in zip(seq[12:], seq[13:])),
      "segunda metade abre monotonicamente")

# ---- entrada: toque/A abre e gira, B volta ----
i = SRC.index("else if(tela==TELA_CARDS){ /* 0.165.0")
trecho_input = SRC[i:i + 1400]
for trecho in ("if(cardsGiroTimer>0)cardsGiroTimer--;",
               "down&(KEY_A|KEY_TOUCH)",
               "cardsVirar()", "cardsAbrirDetalhe()",
               "cardsFecharDetalhe()"):
    check(trecho in trecho_input, f"input cards: {trecho}")
check(trecho_input.count("KEY_TOUCH") == 2,
      "toque abre na grade e gira no detalhe")
check("KEY_B|KEY_A" not in trecho_input,
      "A nao fecha mais o detalhe (gira)")

# ---- frente ilustracao x verso informacoes ----
frente = SRC[SRC.index("static void desenharCardFrenteM"):
             SRC.index("static void desenharCardVersoM")]
_iv = SRC.index("static void desenharCardVersoM")
verso = SRC[_iv:SRC.index("/* 0.163.0 FICHAS/CARDS", _iv)]
check("frameIdleClip" in frente and "imgLut" in frente,
      "frente usa ilustracao sprite idle real")
check("sombraChefaoM" in frente, "frente da Sombra propria")
for info in ("FICHA TÉCNICA", "ft->estilo", "ft->golpes",
             "SUPER_NOME", "ft->historia", "f->hpMax"):
    check(info in verso, f"verso tem {info}")
    check(info not in frente, f"frente sem {info}")
check("sem spoiler" in verso and "Card bloqueado" in verso,
      "verso bloqueado sem revelar informacao")

# ---- tela de baixo propria, rosto centrado ----
baixo = SRC[SRC.index("if(tela==TELA_CARDS){ /* 0.165.0"):
            SRC.index("C2D_DrawCircleSolid(301,25")]
for trecho in ("C2D_DrawRectSolid(130,66,0.5f,60,60,",
               "C2D_DrawImageAt(img,132,68,0.6f,NULL,",
               "56.0f/64.0f,56.0f/64.0f",
               "FICHAS[quem].completo",
               "FICHA_TECNICA[quem].estilo",
               "Toque aqui ou A: virar o card",
               "Toque aqui ou A: voltar pra frente"):
    check(trecho in baixo, f"baixo proprio: {trecho[:44]}")
# quadro 130..190 e retrato 132..188: centro x=160 nos dois
check(130 + 60 // 2 == 160 and 132 + 56 // 2 == 160,
      "rosto centrado no painel de baixo (x=160)")

# ---- prova no motor real (captura-real) ----
cap = BASE / "tools/captura-real"
sd = cap / "sdmc:"
check(not sd.exists(), "sem save temporario previo no harness")
if not sd.exists():
    sd.mkdir()
    try:
        corpo = "RFCD1\nCARDS 321\n"  # Darkness+Jhonatan+Sombra
        h = 2166136261
        for b in corpo.encode():
            h = ((h ^ b) * 16777619) & 0xFFFFFFFF
        (sd / "real-fighters-cards.txt").write_text(
            corpo + f"CHK {h:08x}\n")
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ)
            env.update({
                "CAPTURA_ROTEIRO":
                    "5:A,15:A,25:A,35:DOWN,40:DOWN,45:DOWN,"
                    "50:DOWN,55:DOWN,60:DOWN,70:A,80:A,"
                    "90:TOUCH,120:A",
                "CAPTURA_QUADROS": "85,99,114,144",
                "CAPTURA_MAX": "150",
                "CAPTURA_SAIDA": f"{tmp}/card-%d.png",
            })
            r = subprocess.run(["./capturar.sh"], cwd=cap,
                               env=env, capture_output=True,
                               text=True, timeout=600)
            check(r.returncode == 0,
                  f"captura-real roda ({r.returncode})")
            larguras = {}
            for q in (85, 99, 114, 144):
                im = Image.open(f"{tmp}/card-{q}.png").convert("RGB")
                check(im.size == (400, 480), f"quadro {q} 400x480")
                # moldura dourada (no giro a sombra escurece:
                # aceita dourado sombreado, nao so o exato)
                xs = []
                for y in range(240):
                    for x in range(400):
                        r, g, b = im.getpixel((x, y))
                        if r > 150 and g > 105 and b < 95 \
                                and r > b + 80:
                            xs.append(x)
                larguras[q] = (max(xs) - min(xs) + 1) if xs else 0
            print("larguras moldura:", larguras)
            check(larguras[85] > 180, "frente larga no motor real")
            check(40 < larguras[99] < larguras[85] * 0.65,
                  "giro estreita o card (animado, nao troca seca)")
            check(larguras[114] > larguras[85] * 0.9,
                  "verso largo apos TOUCH")
            check(larguras[144] > larguras[85] * 0.9,
                  "frente larga de novo apos A")
    finally:
        for f in sd.iterdir():
            f.unlink()
        sd.rmdir()

print(f"\n{len(falhas)} falhas")
raise SystemExit(1 if falhas else 0)
