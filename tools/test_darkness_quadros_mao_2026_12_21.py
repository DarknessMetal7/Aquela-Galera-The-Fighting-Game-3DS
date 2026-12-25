#!/usr/bin/env python3
"""Darkness 3DS quadros intermediarios editados a mao
(2026-12-21): slots sem uso f19/f39 repintados da folha D
e ligados so nos clips do Darkness; meios f66-f68/f71
editados no lugar; frames distintos existentes religados
onde a pose repetia. Confere: mesmo canvas/atlas/gfx.zip
1343 CRC integro e igual ao disco, FR_ESP/FR_ESP2 so em
clips do Darkness, e ticks/transformacao/hurt/hit de
todos os CQ identicos ao backup previo (frame data/dano/
caixas intactos). Nao prova aparelho real nem aprovacao
visual do Guigo."""
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
BACKUP = (BASE.parent / "mobile/tools/"
          "backup-darkness-completar-2026-12-21/3ds")
ANTES = (BACKUP / "main.c").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome +
          (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


def clips(s):
    return {m.group(1): re.findall(r"CQ\((FR_\w+)([^)]*)\)",
                                    m.group(3))
            for m in re.finditer(
                r"static const ClipQuadro (CLIP_\w+)_Q"
                r"\[(\d+)\]=\{(.*?)\};", s, re.S)}


ATUAL, VELHO = clips(D), clips(ANTES)
chk("mesmos 274 clips", set(ATUAL) == set(VELHO)
    and len(ATUAL) == 274)
# ticks/transformacao/hurt/hit identicos: so o frame muda
dif_campos = [(n, i) for n in ATUAL
              for i, (a, b) in enumerate(
                  zip(ATUAL[n], VELHO[n])) if a[1] != b[1]]
chk("ticks/dx/dy/escala/incl/smear/hurt/hit identicos",
    dif_campos == [], str(dif_campos[:5]))
trocados = [(n, i, VELHO[n][i][0], ATUAL[n][i][0])
            for n in ATUAL for i in range(len(ATUAL[n]))
            if ATUAL[n][i][0] != VELHO[n][i][0]]
chk("97+36+60+34 subquadros religados", len(trocados) == 226,
    str(len(trocados)))
chk("so clips do Darkness mudaram",
    all(any(k in n for k in ("DARK", "GARRA", "TREVA",
                             "TELEPORTE", "PASSO", "SUPER"))
        for n, *_ in trocados))
esp = [t for t in trocados if t[3] in ("FR_D_GARRAS_AGACH_MAO", "FR_D_CRUZADO2_MAO")]
chk("f19/f39 novos (tokens D) em uso", len(esp) >= 40,
    str(len(esp)))
chk("nenhum clip generico/de outro le os tokens novos",
    all(q[0] not in ("FR_D_GARRAS_AGACH_MAO", "FR_D_CRUZADO2_MAO")
        for n, qs in ATUAL.items()
        if not any(k in n for k in ("DARK", "GARRA", "TREVA",
                                    "TELEPORTE", "PASSO",
                                    "SUPER"))
        for q in qs))
# distintos sobem nos clips-alvo, repeticao cai
for nome in ("CLIP_DARK_ESQUIVA_TICK", "CLIP_TREVA_TICK",
             "CLIP_SUPER_TICK", "CLIP_DARK_VITORIA_TICK",
             "CLIP_DARK_IDLE_TICK", "CLIP_DARK_ENTRADA_TICK"):
    antes = [q[0] for q in VELHO[nome]]
    agora = [q[0] for q in ATUAL[nome]]
    rep_a = sum(a == b for a, b in zip(antes, antes[1:]))
    rep_n = sum(a == b for a, b in zip(agora, agora[1:]))
    chk(f"{nome}: distintos {len(set(antes))}->"
        f"{len(set(agora))}, repeticao {rep_a}->{rep_n}",
        len(set(agora)) > len(set(antes)) and rep_n < rep_a)
# canvas/atlas: mesmo tamanho, nenhum PNG novo
for nome, tam in (("darkness_f19.png", (211, 202)),
                  ("darkness_f39.png", (178, 208)),
                  ("darkness_f66.png", (133, 168)),
                  ("darkness_f67.png", (145, 168)),
                  ("darkness_f68.png", (148, 168)),
                  ("darkness_f71.png", (114, 168))):
    with Image.open(BASE / "gfx" / nome) as im:
        chk(f"{nome} canvas {tam}", im.size == tam)
    chk(f"{nome} bytes mudaram (editado)",
        (BASE / "gfx" / nome).read_bytes() !=
        (BACKUP / nome).read_bytes())
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro e igual ao disco",
        len(nomes) == 1343 and z.testzip() is None and
        all(z.read(n) == (BASE / n).read_bytes()
            for n in nomes))
chk("Sombra esquiva mapeia os meios novos",
    "pose==FR_LEVANTAR_MEIO2" in D
    and "pose==FR_IDLE_MEIO" in D)
chk("SOCD/Terror/save/PvP pinos de sempre",
    "SNAP_TAM 201" in D)
print("test_darkness_quadros_mao_2026_12_21:",
      "FALHOU " + str(falhas) if falhas else "OK")
raise SystemExit(1 if falhas else 0)
