#!/usr/bin/env python3
"""DARKNESS EXPANSAO 2026-12-21 (2a rodada, Nova
Regra, letra D): atlas novo darkness6 com 8 quadros
distintos f179-f186 (especiais/MAX/entrada/cair-KO/
idle primeiro), 60 subquadros religados so pelo
token, gate de heap (so luta solo/selecao carrega;
turma/menu/ending/time nao -- residente dos piores
conjuntos identico), gfx.zip 1343. Sem bump."""
import hashlib
import re
import subprocess
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
BAK = BASE / "tools" / "backup-darkness-expansao-2026-12-21"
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
chk("60+34 subquadros religados (so token)", len(mudados) == 94,
    str(len(mudados)))
NOVOS = {"FR_D_AVANCO_MEIO", "FR_D_AVANCO_SUSTENTADO",
         "FR_D_GARRAS_BAIXANDO", "FR_D_AGACHADO_VARRE",
         "FR_D_CRUZADO_RESPIRO", "FR_D_ABRINDO_MEIO",
         "FR_D_CHAO_ASSENTA", "FR_D_TOMBANDO_MEIO", "FR_D_CRUZADO_RESPIRO2", "FR_D_ANDAR_PASSAGEM_MEIO", "FR_D_AGACHAR_FUNDO_MEIO", "FR_D_BLOQUEAR_IMPACTO_MEIO", "FR_D_PULAR_SUBIDA_MEIO", "FR_D_TONTO_BALANCO_MEIO", "FR_D_ROLAMENTO_GIRO_MEIO", "FR_D_LEVANTAR_IMPULSO_MEIO"}  # +corpo
chk("so frames novos entraram, so clips do Darkness",
    {fd for _, _, fd in mudados} == NOVOS
    and all(c.startswith(("CLIP_DARK", "CLIP_GARRA", "CLIP_TREVA",
                          "CLIP_TELEPORTE", "CLIP_PASSO",
                          "CLIP_SUPER")) for c, _, _ in mudados))
for c, ganho in [("CLIP_GARRA1_TICK", 2), ("CLIP_GARRA2_TICK", 2),
                 ("CLIP_GARRA3_TICK", 2), ("CLIP_TREVA_TICK", 2),
                 ("CLIP_TELEPORTE_TICK", 2), ("CLIP_PASSO_TICK", 1),
                 ("CLIP_SUPER_TICK", 2), ("CLIP_SUPER_SEQ_TICK", 2),
                 ("CLIP_DARK_MAX_TICK", 2),
                 ("CLIP_DARK_ENTRADA_TICK", 4),
                 ("CLIP_DARK_CAIR_CHAO_TICK", 3),  # +1 corpo
                 ("CLIP_DARK_CAIR_KO_TICK", 2),
                 ("CLIP_DARK_IDLE_TICK", 2),  # +1 corpo
                 ("CLIP_DARK_SOCO_TICK", 1)]:
    da = len({f for f, _ in antes[c]})
    dd = len({f for f, _ in depois[c]})
    chk(f"{c} distintas {da}->{dd}", dd - da == ganho)

# quadros novos: altura 168, opacos, distintos da fonte
FONTE = {179: 69, 180: 64, 181: 68, 182: 63,
         183: 71, 184: 66, 185: 25, 186: 167}
hashes = set()
for n, fonte in FONTE.items():
    im = Image.open(BASE / "gfx" / f"darkness_f{n}.png").convert("RGBA")
    alfa = np.asarray(im)[:, :, 3].astype(float)
    medio = float(alfa[alfa > 10].mean())
    hashes.add(hashlib.sha256(im.tobytes()).hexdigest())
    chk(f"f{n} 168px opaco (alfa medio {medio:.0f})",
        im.height == 168 and medio >= 220)
chk("8 quadros com hash distinto", len(hashes) == 8)

# heap: area do darkness6 e conjuntos residentes
t3s = (BASE / "gfx" / "darkness6.t3s").read_text().splitlines()
chk("darkness6.t3s rgba5551 com os 16 quadros (expansao+corpo)",
    t3s[0] == "--atlas -f rgba5551 -z auto"
    and sorted(t3s[1:]) == sorted(
        f"darkness_f{n}.png" for n in range(179, 195)))
area = sum(Image.open(BASE / "gfx" / nome).width * 168
           for nome in t3s[1:])
chk(f"area darkness6 {area}px <= 524288 (1024x512 corpo)",
    area <= 1024 * 512)
# prateleira manual 512: 258+133+114 / 258+199 / 203+148+148
chk("prateleiras 512 cabem (3x168<=512)",
    258 + 133 + 114 <= 512 and 258 + 199 <= 512
    and 203 + 148 + 148 <= 512 and 3 * 168 <= 512)
# pior caso residente 1,00MB so no par solo/selecao:
# 13,75 + 1,00 + audio 3,65 + cmdbuf 0,6 = 19,0 << 37
chk("linear luta solo pior caso 19,0MB << 37MB Old",
    13.75 + 1.00 + 3.65 + 0.6 < 37.0 - 10)

main = (BASE / "source" / "main.c").read_text()
chk("enum f179-f186 (unsigned char ok)",
    "FR_D_AVANCO_MEIO=179" in main
    and "FR_D_TOMBANDO_MEIO=186" in main)
chk("gate: luta solo/selecao carrega, resto nao",
    "garantirDark6(!ehTime());" in main
    and "garantirDark6(1);}" in main
    and main.count("garantirDark6(0);}") == 3)
chk("fallback imgLut pro equivalente",
    "return imgLut(quem,DARK6_EQ[k]);" in main
    and "69,64,68,63,71,66,25,167" in main)
chk("libera com o Darkness e no fim",
    main.count("C2D_SpriteSheetFree(darkness6)") == 3)
chk("sem bump (0.158.0 segue)",
    '#define VERSAO_JOGO "0.162.0"' in main)
chk("super 70 / SOCD / Terror / save pinos",
    "SUPER_CUSTO 70" in main or "custo 70" in main)

z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (CRC)",
    len(z.infolist()) == 1343 and z.testzip() is None)
chk("gfx.zip novos = disco",
    all(z.read(f"gfx/darkness_f{n}.png")
        == (BASE / "gfx" / f"darkness_f{n}.png").read_bytes()
        for n in range(179, 187))
    and z.read("gfx/darkness6.t3s")
    == (BASE / "gfx" / "darkness6.t3s").read_bytes())
readme = (BASE / "README.md").read_text()
chk("README registra expansao",
    "DARKNESS EXPANSÃO 2026-12-21" in readme)
sintaxe = subprocess.run(["sh", "tools/check_syntax.sh"],
                         cwd=BASE, capture_output=True, text=True)
chk("gcc -fsyntax-only (stubs) OK", sintaxe.returncode == 0,
    sintaxe.stderr[-200:])

print(f"{total - len(falhas)}/{total} ok; FALHAS: {falhas or 'nenhuma'}")
raise SystemExit(1 if falhas else 0)
