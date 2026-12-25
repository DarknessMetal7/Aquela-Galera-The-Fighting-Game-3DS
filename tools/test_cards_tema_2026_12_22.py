#!/usr/bin/env python3
"""0.166.0 cards iguais Mobile+3DS: frente só com o
personagem, verso com as informações na mesma ordem,
cor do tema de cada um (tabela igual à do Mobile),
Gil Kurtinho, Rafael bêbado, PV Muay Thai, Jão de touca
xadrez e Darkness opção D. Prova no motor real
(tools/captura-real): save temporário com todos os cards
liberados, abre Darkness/Jão/Rafael/Gil/PV, frente e
verso, salvando as capturas em capturas-reais/.
"""
import hashlib
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
SRC = (BASE / "source/main.c").read_text()
KT = (BASE / ".." / "mobile" / "app" / "src" / "main" /
      "java" / "br" / "com" / "darknessmetal7" /
      "guigofighters" / "MainActivity.kt").read_text()
falhas = []


def check(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


check('#define VERSAO_JOGO "0.166.0"' in SRC, "versao 0.166.0")
gfx = (BASE / "gfx.zip").read_bytes()
check(hashlib.sha256(gfx).hexdigest() ==
      "ec8963cc168b79aed29b581901391e3a63019bef29ee32e"
      "604dbb5bbe820f9a1", "gfx.zip identico (sem arte nova)")
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    check(z.testzip() is None and len(z.namelist()) == 1591,
          "gfx.zip 1591 entradas CRC")

for trecho, msg in [
        ('"GIL KURTINHO"', "nome Gil Kurtinho"),
        ('"Gil Marvila"', "nome real Gil Marvila"),
        ("Kung fu bêbado falante", "Rafael bêbado"),
        ("Cutucada Cambaleante", "golpe bêbado"),
        ("Muay Thai veloz", "PV Muay Thai"),
        ("Rush de Joelho", "joelho do PV"),
        ("touca xadrez, camiseta branca e jeans",
         "visual aprovado do Jão"),
        ("Opção D: garras das trevas", "Darkness opção D")]:
    check(trecho in SRC, msg)
check("KURTINHO GIL" not in SRC and "Kurtinho Gil" not in SRC,
      "nome invertido do Gil fora do 3DS")

# tabela de temas igual Mobile x 3DS
temas_3ds = re.findall(
    r'COR_CONST\((\d+),(\d+),(\d+)\)[,}];?\s*/\*',
    SRC[SRC.index("corTemaCard(int quem)"):
        SRC.index("FICHA_NOME_REAL")])
temas_mobile = re.findall(
    r'"(?:DARKNESS|BATUTA|NUSCAS|PIU|MUSHI|ALEX|ASSOMBRADO|'
    r'JOÃO|JONATHAN|RAFAEL|GIL)" -> Color\.rgb\((\d+), (\d+), '
    r'(\d+)\)', KT)
temas_mobile.append(re.search(
    r'else -> Color\.rgb\((\d+), (\d+), (\d+)\) // PV',
    KT).groups())
check(len(temas_3ds) == 12 and len(temas_mobile) == 12,
      "12 temas nas duas versoes")
check([tuple(map(int, t)) for t in temas_3ds] ==
      [tuple(map(int, t)) for t in temas_mobile],
      "tabela de cores do tema identica Mobile x 3DS")

# frente so personagem
frente = SRC[SRC.index("static void desenharCardFrenteM"):
             SRC.index("static void desenharCardVersoM")]
check("fundoCardM(quem,lib,0)" in frente,
      "frente fundo na cor do tema")
check("frameIdleClip" in frente and "imgLut" in frente,
      "frente ilustracao do personagem")
for info in ("f->completo", "f->apelido", "ft->estilo",
             "SUPER_NOME", "AQUELA GALERA",
             "visual provisório"):
    check(info not in frente, f"frente sem {info}")

# verso ordem igual ao Mobile
verso = SRC[SRC.index("static void desenharCardVersoM"):
            SRC.index("/* 0.166.0 FICHAS/CARDS")]
ordem = [verso.index(s) for s in (
    "f->completo", "ft->estilo", '"NOME REAL"',
    "FICHA_NOME_REAL[quem]", '"APELIDO',
    '"VIDA %d', '"GOLPES E ESPECIAIS"',
    '"SUPER: %s"', '"HISTÓRIA"')]
check(ordem == sorted(ordem),
      "verso na ordem nome/estilo/nome real/apelido/vida/"
      "golpes/super/historia")
check("corTemaCard(quem)" in verso,
      "verso acentos na cor do tema")
check(verso.index("if(!lib)") < verso.index("f->completo"),
      "verso bloqueado sem spoiler")

# grade: so personagem no card, nome na legenda
grade = SRC[SRC.index("static void desenharCardsTopo"):]
grade = grade[:grade.index("static void desenharMenuTopo")]
check("corTemaCard(q)" in grade, "grade moldura do tema")
check("y+172" in grade, "nome na legenda embaixo do card")
check('"provisório"' not in grade and '"liberado"' not in grade,
      "grade sem status dentro do card")

# ---- prova no motor real (captura-real) ----
cap = BASE / "tools/captura-real"
sd = cap / "sdmc:"
check(not sd.exists(), "sem save temporario previo no harness")
if not sd.exists():
    sd.mkdir()
    try:
        corpo = "RFCD1\nCARDS 4095\n"  # todos liberados
        h = 2166136261
        for b in corpo.encode():
            h = ((h ^ b) * 16777619) & 0xFFFFFFFF
        (sd / "real-fighters-cards.txt").write_text(
            corpo + f"CHK {h:08x}\n")
        # menu: A titulo, A menu, DOWN x6 = FICHAS, A abre;
        # grade posicao: Darkness 0, Jao 6 (DOWN),
        # Rafael 8 (DOWN+RIGHT x2), Gil 9, PV 10.
        casos = [
            ("darkness", "", (168, 85, 247)),
            ("jao", "80:DOWN,", (125, 160, 200)),
            ("rafael", "80:DOWN,85:RIGHT,90:RIGHT,",
             (244, 63, 94)),
            ("gil", "80:DOWN,85:RIGHT,90:RIGHT,95:RIGHT,",
             (45, 212, 191)),
            ("pv", "80:DOWN,85:RIGHT,90:RIGHT,95:RIGHT,"
                   "100:RIGHT,", (249, 115, 22)),
        ]
        for nome, nav, tema in casos:
            roteiro = ("5:A,15:A,25:A,35:DOWN,40:DOWN,"
                       "45:DOWN,50:DOWN,55:DOWN,60:DOWN,"
                       "70:A," + nav + "120:A,150:TOUCH")
            env = dict(os.environ)
            env.update({
                "CAPTURA_ROTEIRO": roteiro,
                "CAPTURA_QUADROS": "140,180",
                "CAPTURA_MAX": "200",
                "CAPTURA_SAIDA": str(
                    BASE / "capturas-reais" /
                    f"2026-12-22-aquela-galera-3ds-v166-"
                    f"card-{nome}-%d.png"),
            })
            r = subprocess.run(["./capturar.sh"], cwd=cap,
                               env=env, capture_output=True,
                               text=True, timeout=600)
            check(r.returncode == 0,
                  f"captura-real {nome} roda ({r.returncode})")
            if r.returncode != 0:
                print(r.stdout[-2000:], r.stderr[-2000:])
                continue
            for q, lado in ((140, "frente"), (180, "verso")):
                arq = (BASE / "capturas-reais" /
                       f"2026-12-22-aquela-galera-3ds-v166-"
                       f"card-{nome}-{q}.png")
                im = Image.open(arq).convert("RGB")
                check(im.size == (400, 480),
                      f"{nome} {lado} 400x480")
                # moldura do tema presente na tela de cima
                cores = im.crop((0, 0, 400, 240)).getcolors(
                    400 * 240)
                arq.rename(BASE / "capturas-reais" /
                           f"2026-12-22-aquela-galera-3ds-v166-"
                           f"card-{nome}-{lado}.png")
                check(cores is not None and len(cores) > 50,
                      f"{nome} {lado} desenhado ({len(cores or [])} cores)")
                # moldura na cor do tema (tolerancia da
                # quantizacao rgba5551 do harness)
                perto = sum(n for n, (r, g, b) in (cores or [])
                            if abs(r - tema[0]) < 24 and
                            abs(g - tema[1]) < 24 and
                            abs(b - tema[2]) < 24)
                check(perto > 40,
                      f"{nome} {lado} moldura do tema "
                      f"({perto} px perto de {tema})")
    finally:
        for f in sd.iterdir():
            f.unlink()
        sd.rmdir()

print()
if falhas:
    print(f"FALHAS: {len(falhas)}")
    sys.exit(1)
print("TODOS OS TESTES OK")
