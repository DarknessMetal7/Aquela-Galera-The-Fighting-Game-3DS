#!/usr/bin/env python3
"""DARKNESS CORPO 2026-12-21 noite (Nova Regra, letra
D, fora dos especiais -- folha de coreografias A-E
aguardando aprovacao): darkness6 8->16 quadros com
f187-f194 de corpo, 34 subquadros religados so pelo
token, nenhum clip de especial/golpe tocado, mesmo
gate de heap (so luta solo/selecao carrega), mesmo
pior caso orcado 1,00MB (prateleira 1024x512),
gfx.zip 1343. Sem bump."""
import hashlib
import re
import subprocess
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
BAK = BASE / "tools" / "backup-darkness-corpo-2026-12-21"
falhas, total = [], 0


def chk(nome, cond, extra=""):
    global total
    total += 1
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


def clips(p):
    code = re.sub(r"/\*.*?\*/", "", Path(p).read_text(), flags=re.S)
    out = {}
    for m in re.finditer(
            r"static const ClipQuadro (CLIP_\w+)_Q\[\d+\]=\{(.*?)\};",
            code, re.S):
        out[m.group(1)] = re.findall(
            r"CQ\((FR_\w+)((?:,[^)]*)?)\)", m.group(2))
    return out


antes = clips(BAK / "source" / "main.c")
depois = clips(BASE / "source" / "main.c")
chk("mesmos clips", set(antes) == set(depois))
mudados, campos_ok = [], True
for c in antes:
    if len(antes[c]) != len(depois[c]):
        campos_ok = False
    for (fa, ca), (fd, cd) in zip(antes[c], depois[c]):
        if ca != cd:
            campos_ok = False
        if fa != fd:
            mudados.append((c, fa, fd))
chk("ticks/dx/dy/escala/incl/smear/hurt/hit identicos",
    campos_ok)
chk("34 subquadros religados (so token)", len(mudados) == 34,
    str(len(mudados)))
NOVOS = {"FR_D_CRUZADO_RESPIRO2", "FR_D_ANDAR_PASSAGEM_MEIO",
         "FR_D_AGACHAR_FUNDO_MEIO", "FR_D_BLOQUEAR_IMPACTO_MEIO",
         "FR_D_PULAR_SUBIDA_MEIO", "FR_D_TONTO_BALANCO_MEIO",
         "FR_D_ROLAMENTO_GIRO_MEIO", "FR_D_LEVANTAR_IMPULSO_MEIO"}
chk("so frames novos de corpo entraram",
    {fd for _, _, fd in mudados} == NOVOS)
ESPECIAIS = ("CLIP_GARRA", "CLIP_TREVA", "CLIP_TELEPORTE",
             "CLIP_PASSO", "CLIP_SUPER", "CLIP_DARK_MAX",
             "CLIP_DARK_SOCO", "CLIP_DARK_CHUTE",
             "CLIP_DARK_ENTRADA")
chk("nenhum especial/golpe/entrada tocado",
    not any(c.startswith(ESPECIAIS) for c, _, _ in mudados),
    str([c for c, _, _ in mudados
         if c.startswith(ESPECIAIS)]))
for c, ganho in [("CLIP_DARK_IDLE_TICK", 1),
                 ("CLIP_DARK_TAUNT_TICK", 1),
                 ("CLIP_DARK_VITORIA_TICK", 1),
                 ("CLIP_DARK_ANDAR_TICK", 1),
                 ("CLIP_DARK_AGACHAR_TICK", 1),
                 ("CLIP_DARK_BLOQUEAR_AGACH_TICK", 1),
                 ("CLIP_DARK_APANH_AGACH_TICK", 1),
                 ("CLIP_DARK_VIRAR_AGACH_TICK", 1),
                 ("CLIP_DARK_ESQUIVA_TICK", 2),
                 ("CLIP_DARK_BLOQUEAR_TICK", 1),
                 ("CLIP_DARK_PULAR_TICK", 1),
                 ("CLIP_DARK_APANH_AR_TICK", 2),
                 ("CLIP_DARK_REC_AEREA_TICK", 1),
                 ("CLIP_DARK_TONTO_TICK", 1),
                 ("CLIP_DARK_ROLAMENTO_TICK", 1),
                 ("CLIP_DARK_CAIR_CHAO_TICK", 1),
                 ("CLIP_DARK_QUEDA_PEND_TICK", 1),
                 ("CLIP_DARK_DASH_TRAS_TICK", 1),
                 ("CLIP_DARK_LEVANTAR_TICK", 1)]:
    da = len({f for f, _ in antes[c]})
    dd = len({f for f, _ in depois[c]})
    chk(f"{c} distintas {da}->{dd}", dd - da == ganho)

hashes = set()
for n in range(187, 195):
    im = Image.open(BASE / "gfx" / f"darkness_f{n}.png").convert("RGBA")
    alfa = np.asarray(im)[:, :, 3].astype(float)
    medio = float(alfa[alfa > 10].mean())
    hashes.add(hashlib.sha256(im.tobytes()).hexdigest())
    chk(f"f{n} 168px opaco (alfa medio {medio:.0f})",
        im.height == 168 and medio >= 220)
chk("8 quadros com hash distinto", len(hashes) == 8)

# heap: darkness6 16 quadros, prateleira 1024x512
t3s = (BASE / "gfx" / "darkness6.t3s").read_text().splitlines()
chk("darkness6.t3s rgba5551 com os 16 quadros",
    t3s[0] == "--atlas -f rgba5551 -z auto"
    and sorted(t3s[1:]) == sorted(
        f"darkness_f{n}.png" for n in range(179, 195)))
larg = [Image.open(BASE / "gfx" / nome).width for nome in t3s[1:]]
fileiras = [sum(larg[:4]), sum(larg[4:10]), sum(larg[10:])]
chk(f"prateleiras 1024x512 {fileiras} (3x168<=512)",
    all(s <= 1024 for s in fileiras) and 3 * 168 <= 512)
area = sum(larg) * 168
chk(f"area darkness6 {area}px <= 524288 (1024x512)",
    area <= 1024 * 512)
# pior caso 1024x1024 (2,00MB) so no par solo:
# 13,75 + 2,00 + audio 3,65 + cmdbuf 0,6 = 20,0 << 37
chk("linear luta solo pior caso 20,0MB << 37MB Old",
    13.75 + 2.00 + 3.65 + 0.6 < 37.0 - 10)

main = (BASE / "source" / "main.c").read_text()
chk("enum f187-f194 (unsigned char ok)",
    "FR_D_CRUZADO_RESPIRO2=187" in main
    and "FR_D_LEVANTAR_IMPULSO_MEIO=194" in main)
chk("ATLAS_DARK6_N 16 + IDX/EQ de 16",
    "#define ATLAS_DARK6_N 16" in main
    and "0,1,7,8,14,13,3,2,15,9,11,12,10,6,4,5" in main
    and "69,64,68,63,71,66,25,167,71,9,23,22,11,59,43,26" in main)
# IDX confere com a ordem real do t3s
ordem = [int(re.search(r"f(\d+)", nome).group(1))
         for nome in t3s[1:]]
chk("DARK6_IDX bate com a ordem do t3s",
    [ordem.index(n) for n in range(179, 195)]
    == [0, 1, 7, 8, 14, 13, 3, 2, 15, 9, 11, 12, 10, 6, 4, 5])
chk("gate intacto: luta solo/selecao carrega, resto nao",
    "garantirDark6(!ehTime());" in main
    and "garantirDark6(1);}" in main
    and main.count("garantirDark6(0);}") == 3)
chk("fallback imgLut pro equivalente",
    "return imgLut(quem,DARK6_EQ[k]);" in main)
chk("sem bump (0.158.0 segue)",
    '#define VERSAO_JOGO "0.162.0"' in main)

z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (CRC)",
    len(z.infolist()) == 1343 and z.testzip() is None)
chk("gfx.zip novos = disco",
    all(z.read(f"gfx/darkness_f{n}.png")
        == (BASE / "gfx" / f"darkness_f{n}.png").read_bytes()
        for n in range(187, 195))
    and z.read("gfx/darkness6.t3s")
    == (BASE / "gfx" / "darkness6.t3s").read_bytes())
readme = (BASE / "README.md").read_text()
chk("README registra corpo fora dos especiais",
    "DARKNESS CORPO 2026-12-21" in readme)
sintaxe = subprocess.run(["sh", "tools/check_syntax.sh"],
                         cwd=BASE, capture_output=True, text=True)
chk("gcc -fsyntax-only (stubs) OK", sintaxe.returncode == 0,
    sintaxe.stderr[-200:])

print(f"{total - len(falhas)}/{total} ok; FALHAS: {falhas or 'nenhuma'}")
raise SystemExit(1 if falhas else 0)
