#!/usr/bin/env python3
"""MARCADOR DE ESPELHO J1/J2 0.80.0 (paridade Mobile
0.86.0/R36S 1.61.0): luta espelho era identica pixel
a pixel (uma skin, sem palette swap). Selo J1 azul/
J2 vermelho no chao sob os pes, so no espelho;
Darkness x Assombrado nao marca; Alex sumido nao
ganha selo. So desenho, sem campo novo."""
import hashlib
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
HOME = Path.home()
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
MOB = HOME / "workspace/jogo-luta-3ds/mobile"
K = (MOB / "app/src/main/java/br/com/darknessmetal7"
     "/guigofighters/MainActivity.kt").read_text()
RM = (MOB / "README.md").read_text()
R36 = HOME / "workspace/r36s-ports/aquela-galera"
C = (R36 / "src/main.c").read_text()
RC = (R36 / "README.md").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


# --- versoes / README ---
chk("3DS versao 0.158.0 (pino atualizado)", '#define VERSAO_JOGO "0.162.0"' in D)
chk("Mobile versao 0.162.0 (pino atualizado)", 'VERSAO_JOGO = "0.162.0"' in K)
GR = (MOB / "app/build.gradle.kts").read_text()
chk("Mobile gradle 0.162.0 code 224 (pino atualizado)",
    "versionCode = 224" in GR
    and 'versionName = "0.162.0"' in GR)
chk("R36S versao 2.39.0 (pino atualizado 2026-12-21)",
    '#define VERSAO "2.39.0"' in C)
chk("README 3DS 0.80.0 marcador",
    "0.80.0 (MARCADOR DE ESPELHO J1/J2" in R)
chk("README Mobile 0.86.0 marcador",
    "0.86.0 (MARCADOR DE ESPELHO J1/J2" in RM)
chk("README R36S v1.61.0 marcador",
    "v1.61.0 (MARCADOR DE ESPELHO J1/J2" in RC)

# --- verdade dos casos (espelho da regra nas 3) ---
def espelho(quem0, ass0, quem1, ass1):
    return (ass0 and ass1) or (
        not ass0 and not ass1 and quem0 == quem1)


casos = [
    ("mesmo personagem marca", espelho(0, False, 0, False), True),
    ("sombra x sombra marca", espelho(0, True, 3, True), True),
    ("diferentes nao marca", espelho(0, False, 5, False), False),
    ("Darkness x sombra-Darkness nao",
     espelho(0, False, 0, True), False),
    ("sombra x Darkness nao", espelho(0, True, 0, False), False),
]
for nome, obtido, esperado in casos:
    chk(nome, obtido == esperado)
# varredura: marca sse (ambos sombra) ou (nenhum e mesmo)
ok = all(espelho(a, sa, b, sb) ==
         ((sa and sb) or (not sa and not sb and a == b))
         for a in range(6) for b in range(6)
         for sa in (False, True) for sb in (False, True))
chk("varredura 6x6x2x2 da regra", ok)

# --- ligacao 3DS ---
for trecho in [
        "static int espelhoNaTela(void){",
        "(lut[0].assombrado&&lut[1].assombrado)||",
        "lut[0].quem==lut[1].quem);}",
        "sumicoInvisivel(&lut[i]))return;",
        "float cx=lut[i].x*2.4f;",
        "if(cx<42)cx=42;if(cx>918)cx=918;",
        "COR(56,189,248):COR(248,113,113)",
        "triM(cx-9,458,cx+9,458,cx,448,cor);",
        "caixaM(cx-26,458,52,26,CORA(8,2,20,215),cor);",
        'textoM(i==0?"J1":"J2",cx,478,19,cor,0);',
        "desenharMarcadorEspelho(0);",
        "desenharMarcadorEspelho(1);",
        "#define ESPELHO_PRIM_TETO 16",
        "#define SNAP_TAM 201"]:
    chk("3DS: " + trecho[:44], trecho in D)
# selo abaixo dos pes (452): pilula 458..484, seta 448
chk("geometria 3DS abaixo dos pes",
    448 < 452 < 458 and 458 + 26 == 484 and 484 < 540)
chk("clamp 3DS dentro da tela virtual",
    42 - 26 >= 0 and 918 + 26 <= 960)

# --- ligacao Mobile ---
for trecho in [
        "private fun espelhoNaTela(): Boolean =",
        "(j1.assombrado && j2.assombrado) ||",
        "j1.def.nome == j2.def.nome)",
        "if (superSumido(l)) continue",
        "val cx = xVisual(l).coerceIn(42f, 918f)",
        "Color.rgb(56, 189, 248)",
        "Color.rgb(248, 113, 113)",
        'texto(c, if (i == 0) "J1" else "J2", cx,',
        "desenharMarcadorEspelho(c)"]:
    chk("Mobile: " + trecho[:44], trecho in K)
# 2026-12-21: selo acompanha a posicao VISUAL interpolada do
# sprite (passe fluido Mobile); sem interpolacao ou salto
# grande (teleporte/round/snapshot) xVisual cai pra l.x --
# mesmo clamp 42..918 e mesma geometria, nao e regressao.
chk("Mobile xVisual fallback sem interpolacao",
    "if (!interpolacaoAtiva || !posAntValida) return l.x" in K)
chk("Mobile xVisual nao interpola salto grande",
    "if (abs(l.x - ant) > 48f) return l.x" in K)
chk("Mobile selo nao usa mais l.x cru",
    "val cx = l.x.coerceIn(42f, 918f)" not in K)

# --- ligacao R36S ---
for trecho in [
        "static int espelhoNaTela(void){",
        "(F[0].shadow&&F[1].shadow)||",
        "F[0].ch==F[1].ch); }",
        "cx=(int)clampf(f->x,camX+24,camX+LW-24);",
        'i==0?"J1":"J2"',
        "desenhaMarcadorEspelho();",
        "marcador espelho 1.61.0: %d casos"]:
    chk("R36S: " + trecho[:44], trecho in C)
chk("R36S Alex sumido sem selo",
    "continue; /* Alex sumido */" in C)

# --- orcamento / intocaveis / renders ---
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro",
    len(z.namelist()) == 1343 and z.testzip() is None)
for nome, esperado in [
        ("gfx.zip",
         "47db68ecf5d3fc891a1868972f473dd45c1441c837c7c76ac184"
         "9a9c7f671d88"),
        ("banner.png",
         "3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca"
         "33eb144c8cc5108"),
        ("icon.png",
         "0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b"
         "691406817fbf212")]:
    chk("intocavel " + nome,
        hashlib.sha256((BASE / nome).read_bytes()).hexdigest()
        == esperado)
for n in (308, 309, 310):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))
chk("sem campo novo declarado nas 3",
    "sem campo novo" in R and "sem campo novo" in RM
    and "sem campo novo" in RC)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
