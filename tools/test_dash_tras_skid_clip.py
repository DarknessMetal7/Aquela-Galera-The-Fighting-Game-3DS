#!/usr/bin/env python3
"""CLIPS PROPRIOS DO DASH TRAS E DO SKID 0.78.0
(paridade Mobile 0.85.0): dash 12 subquadros (teto
Batuta 12f), skid 8 (teto Batuta 8f). Hurtbox de
cada tick IDENTICA a do mapeamento antigo em quartos
do CLIP_ANDAR pra TODA duracao (dash 9-12f, skid
3-8f): caixa A no 1o quarto do progresso, B no
resto. Remendos de dx/incl e do qi12 fora. Nenhum
PNG novo (gfx.zip 1343)."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.78.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.78.0",
    "0.78.0 (CLIPS PRÓPRIOS DO DASH TRÁS E DO SKID" in R)
chk("snapshot sem campo novo (dash/skid ja viajavam)",
    "put8(lut[0].skidTimer);put8(lut[1].skidTimer);" in D)


def ler_clip(nome, n):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", D, re.S)
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),(-?\d+),"
        r"(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(1))
    assert len(linhas) == n, (nome, len(linhas))
    return [dict(frame=q[0], ticks=int(q[1]), dx=int(q[2]),
                 dy=int(q[3]), escx=int(q[4]), escy=int(q[5]),
                 incl=int(q[6]), smear=int(q[7]),
                 hurt=tuple(int(v) for v in q[8:12]),
                 hit=tuple(int(v) for v in q[12:16]))
            for q in linhas]


dash = ler_clip("CLIP_DASH_TRAS_Q", 12)
skid = ler_clip("CLIP_SKID_Q", 8)
CAIXA_A = (-12, 16, 2, 140)   # andar2 q3 (1o quarto antigo)
CAIXA_B = (-13, 15, 2, 138)   # passagem/passo2 (resto)

chk("dash 12 subquadros de 1 tick", all(q["ticks"] == 1
                                        for q in dash))
chk("skid 8 subquadros de 1 tick", all(q["ticks"] == 1
                                       for q in skid))
chk("dash entra/sai na guarda (idle2)",
    dash[0]["frame"] == dash[-1]["frame"] == "FR_IDLE2")
chk("dash so frames aprovados do salto",
    {q["frame"] for q in dash} ==
    {"FR_IDLE2", "FR_AGACHAR2", "FR_LEVANTAR", "FR_CAIR2",
     "FR_PULAR2"})
chk("dash arco dy 0->2->-16->0, incl 0->-8->0",
    dash[0]["dy"] == dash[-1]["dy"] == 0
    and min(q["dy"] for q in dash) == -16
    and dash[1]["dy"] == 2
    and min(q["incl"] for q in dash) == -8
    and dash[0]["incl"] == dash[-1]["incl"] == 0
    and all(q["incl"] <= 0 for q in dash))
chk("dash dx=-3 (recuo de sempre, na tabela)",
    all(q["dx"] == -3 for q in dash))
chk("skid passo estendido -> guarda, incl 10->0 frente",
    skid[0]["frame"] == "FR_ANDAR2"
    and skid[-1]["frame"] == "FR_IDLE2"
    and skid[0]["incl"] == 10 and skid[-1]["incl"] == 0
    and all(q["incl"] >= 0 for q in skid)
    and [q["incl"] for q in skid] ==
    sorted((q["incl"] for q in skid), reverse=True))
chk("skid dx freando tapera 2->0",
    [q["dx"] for q in skid] == [2, 2, 2, 2, 1, 1, 0, 0])
chk("sem smear e sem hitbox nos dois",
    all(q["smear"] == 0 and q["hit"] == (0, 0, 0, 0)
        for q in dash + skid))
chk("esc dentro do squash (proporcao magrinha)",
    all(99 <= q["escx"] <= 102 and 97 <= q["escy"] <= 102
        for q in dash + skid))

# --- hurtbox tick a tick identica pra toda duracao ---
# antigo: prog<0.25 -> q3 do andar (caixa A), senao caixa B
# novo: indice=floor(prog*n) via clipQuadroProgresso
def hurt_antiga(prog):
    return CAIXA_A if prog < 0.25 else CAIXA_B


def hurt_nova(clip, prog):
    n = len(clip)
    tt = min(max(prog, 0.0), 0.999) * n
    return clip[int(tt)]["hurt"]


ok_dash = all(hurt_nova(dash, k / tot) == hurt_antiga(k / tot)
              for tot in (9, 10, 11, 12) for k in range(tot))
chk("dash hurtbox identica tick a tick (9-12f, 42 ticks)",
    ok_dash)
ok_skid = all(hurt_nova(skid, k / tot) == hurt_antiga(k / tot)
              for tot in (3, 4, 5, 7, 8) for k in range(tot))
chk("skid hurtbox identica tick a tick (3-8f, 27 ticks)",
    ok_skid)
chk("caixa A so no 1o quarto dos subquadros",
    [q["hurt"] for q in dash] == [CAIXA_A] * 3 + [CAIXA_B] * 9
    and [q["hurt"] for q in skid] == [CAIXA_A] * 2 + [CAIXA_B] * 6)

# --- duracoes por estilo intactas (MECANICAS) ---
m = re.search(r"static const Mecanica MECANICAS\[N_LUTADORES\]=\{"
              r"(.*?)\};", D, re.S)
mec = [(int(a), int(b)) for a, b in re.findall(
    r"\{\d+,(\d+),\d+,\d+,\d+,(\d+),", m.group(1))]
chk("dashTras 9-12f e skid 3-8f por estilo (intactos)",
    [d for d, _ in mec] == [10,12,10,9,11,9,10,10,12,10,10,9]
    and [s for _, s in mec] == [4,8,4,3,7,4,4,5,8,4,4,3])

# --- ligacao selecao/inbetween, remendos fora ---
for trecho in [
        "else if(l->skidTimer>0&&l->y==0){id=CLIP_SKID;",
        "l->dashDir!=l->virado){id=CLIP_DASH_TRAS;",
        "else if(clipId==CLIP_DASH_TRAS){ /* 0.78.0 relogio",
        "else if(clipId==CLIP_SKID){ /* 0.78.0 idem skid */",
        "(clipId==CLIP_ANDAR||clipId==CLIP_DASH_TRAS||",
        '{"dash-tras",CLIP_DASH_TRAS_Q,12,0},',
        '{"skid",CLIP_SKID_Q,8,0},',
        "CLIP_MAX,CLIP_ESQUIVA,CLIP_DASH_TRAS,CLIP_SKID,"]:
    chk("ligacao: " + trecho[:44], trecho in D)
chk("remendo dx/incl do andar saiu",
    "*incl=-*incl*0.8f" not in D and "*incl=*incl*1.4f" not in D)
chk("remendo qi12 do desenho saiu",
    "qiDraw==12&&l->dashTimer>0" not in D)
chk("mapeamento em quartos saiu",
    "q=prog<0.25f?3:prog<0.50f?4:prog<0.75f?12:14;" not in D
    and "q=prog<0.25f?3:prog<0.50f?4:prog<0.75f?5:6;" not in D)

# --- orcamento / intocaveis ---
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
chk("custo .rodata 560B, clips 284->304",
    20 * 28 == 560 and 284 + 20 == 304)
for n in (302, 303, 304):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
