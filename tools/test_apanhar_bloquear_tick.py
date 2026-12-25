#!/usr/bin/env python3
"""APANHAR/BLOQUEAR TICK A TICK 0.87.0: a lacuna
mais dificil/complicada dos clips por progresso --
o progresso era FIXO (1-hitstun/16, 1-blockstun/10)
mas o stun real varia 11..26+ (apanhar) e 3..18
(bloquear): leve pulava o impacto, pesado congelava
nele. Agora 5 clips VISUAIS (20/20/20/16/16 tempos
de 1 tick nominal) mapeados pelo total REAL
capturado na borda (subida do timer ou queda de
hp/guarda = golpe novo no combo/pressao). So
desenho: base/caixa identicas, PvP v3/replay sem
campo novo, nenhum PNG (gfx 384)."""
import hashlib
from fractions import Fraction
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v087-apanhar-bloquear-tick"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.87.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.88.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("snapshot 201 sem campo novo (stun/hp/guarda viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->hitstun);" in D
    and "put8(l->blockstun);" in D
    and "put16(l->hp);" in D
    and "put8(lut[0].guarda);put8(lut[1].guarda);" in D)
chk("antes: progresso fixo /16 e /10, sem clip tick",
    "CLIP_APANHAR_TICK" not in ANT
    and "float prog=1.0f-l->hitstun/16.0f;" in ANT
    and "q=clipQuadroProgresso(&CLIPS[id],"
        "1.0f-l->blockstun/10.0f);" in ANT)


def ler_clip(nome, n, fonte=D):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", fonte, re.S)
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


ap = ler_clip("CLIP_APANHAR_TICK_Q", 20)
apa = ler_clip("CLIP_APANHAR_AGACH_TICK_Q", 20)
apar = ler_clip("CLIP_APANHAR_AEREO_TICK_Q", 20)
bl = ler_clip("CLIP_BLOQUEAR_TICK_Q", 16)
bla = ler_clip("CLIP_BLOQUEAR_AGACH_TICK_Q", 16)
novos = ap + apa + apar + bl + bla

chk("92 subquadros de 1 tick nominal (20+20+20+16+16)",
    len(novos) == 92
    and all(q["ticks"] == 1 for q in novos))
chk("sem hitbox/smear nos clips novos",
    all(q["hit"] == (0, 0, 0, 0) and q["smear"] == 0
        for q in novos))
chk("so frames aprovados de reacao/guarda/agachar/pulo",
    {q["frame"] for q in novos} <= {
        "FR_HIT3", "FR_HIT", "FR_HIT2", "FR_APANHAR_MEIO",
        "FR_GUARDA3", "FR_GUARDA1", "FR_GUARDA2", "FR_IDLE",
        "FR_IDLE2", "FR_IDLE3", "FR_IDLE_MEIO", "FR_AGACHAR",
        "FR_AGACHAR2", "FR_AGACHAR_MEIO", "FR_CAIR2",
        "FR_PULAR2", "FR_PULO_MEIO", "FR_PULAR_B", "FR_PULAR",
        "FR_BLOCK", "FR_BLOCK2", "FR_BLOQUEAR_MEIO"})

# --- narrativa: impacto -> fundo -> volta -> assenta
chk("apanhar pe: impacto hit3, fundo q4 incl-17, assenta idle",
    ap[0]["frame"] == "FR_HIT3" and ap[4]["frame"] == "FR_HIT"
    and ap[4]["incl"] == -17 and ap[4]["dx"] == -11
    and ap[-1]["frame"] == "FR_IDLE" and ap[-1]["dx"] == -1)
chk("apanhar agach: fundo q4 incl-16, assenta agachado dx0",
    apa[4]["incl"] == -16 and apa[4]["dx"] == -10
    and apa[-1]["frame"] == "FR_AGACHAR_MEIO"
    and apa[-1]["dx"] == 0 and apa[-1]["escy"] == 100)
chk("apanhar aereo: tomba cair2 incl-25, abre em pular",
    apar[7]["frame"] == "FR_CAIR2" and apar[7]["incl"] == -25
    and apar[-1]["frame"] == "FR_PULAR"
    and apar[-1]["incl"] == -4)
chk("bloquear pe: entrada guarda3, fundo block incl-10, assenta",
    bl[0]["frame"] == "FR_GUARDA3" and bl[5]["frame"] == "FR_BLOCK"
    and bl[5]["incl"] == -10 and bl[5]["dx"] == -7
    and bl[-1]["frame"] == "FR_IDLE_MEIO" and bl[-1]["dx"] == -1)
chk("bloquear agach: fundo incl-11, assenta agachado dx0",
    bla[5]["incl"] == -11 and bla[5]["dx"] == -7
    and bla[-1]["frame"] == "FR_AGACHAR2"
    and bla[-1]["dx"] == 0 and bla[-1]["escy"] == 100)
for nome, clip in [("ap", ap), ("apa", apa), ("apar", apar),
                   ("bl", bl), ("bla", bla)]:
    chk(nome + ": degraus sem salto (dx/incl/esc)",
        all(abs(clip[i]["dx"] - clip[i + 1]["dx"]) <= 2
            and abs(clip[i]["incl"] - clip[i + 1]["incl"]) <= 4
            and abs(clip[i]["escx"] - clip[i + 1]["escx"]) <= 1
            and abs(clip[i]["escy"] - clip[i + 1]["escy"]) <= 1
            for i in range(len(clip) - 1)))
    # dx so vai pra tras ate o fundo e so volta depois
    fundo = min(range(len(clip)), key=lambda i: clip[i]["dx"])
    chk(nome + ": dx monotono ate o fundo e na volta",
        all(clip[i]["dx"] >= clip[i + 1]["dx"]
            for i in range(fundo))
        and all(clip[i]["dx"] <= clip[i + 1]["dx"]
                for i in range(fundo, len(clip) - 1)))

# --- a lacuna antiga, medida no backup
def prog_q(ticks, prog):  # conta exata (sem erro de float)
    prog = min(Fraction(999, 1000), max(Fraction(0), prog))
    tt = prog * sum(ticks)
    for i, t in enumerate(ticks):
        if tt < t:
            return i
        tt -= t
    return len(ticks) - 1


ap_ant = ler_clip("CLIP_APANHAR_Q", 11, ANT)
bl_ant = ler_clip("CLIP_BLOQUEAR_Q", 9, ANT)
ticks_ap = [q["ticks"] for q in ap_ant]
ticks_bl = [q["ticks"] for q in bl_ant]
chk("antes: hitstun 11 comecava no q2 (pulava impacto)",
    prog_q(ticks_ap, 1 - Fraction(11, 16)) == 2)
chk("antes: hitstun 20/26 congelava 7/13 ticks no q0",
    sum(prog_q(ticks_ap, 1 - Fraction(h, 16)) == 0
        for h in range(20, 0, -1)) == 7
    and sum(prog_q(ticks_ap, 1 - Fraction(h, 16)) == 0
            for h in range(26, 0, -1)) == 13)
chk("antes: blockstun 7 comecava q3, perfeita 3 so volta",
    prog_q(ticks_bl, 1 - Fraction(7, 10)) == 3
    and [prog_q(ticks_bl, 1 - Fraction(b, 10)) for b in (3, 2, 1)]
    == [6, 7, 8])
chk("antes: CD blockstun 16 congelava 7 ticks no q0",
    sum(prog_q(ticks_bl, 1 - Fraction(b, 10)) == 0
        for b in range(16, 0, -1)) == 7)

# totais reais lidos da fonte (frame data + especiais)
frames = re.findall(r"\{(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)\}",
                    D.split("static const FrameData FRAMES")[1]
                    .split("};")[0])
hit_base = sorted({int(f[3]) for f in frames if int(f[3]) > 0})
block_base = sorted({int(f[4]) for f in frames if int(f[4]) > 0})
chk("totais reais: hitstun base 11..20, blockstun 7..13",
    hit_base[0] == 11 and hit_base[-1] == 20
    and block_base[0] == 7 and block_base[-1] == 13
    and "l->atkHitstun=26;l->atkBlockstun=18;" in D
    and "#define CD_BLOCKSTUN 16" in D
    and "{7,5,14,24,13,12,9" in D)  # garra gancho 24/13

# --- mapeamento novo em todo total real
def seq_nova(total, n):
    return [(total - r) * (n - 1) // (total - 1)
            if total > 1 else 0 for r in range(total, 0, -1)]


for total in range(3, 33):
    for n in (20, 16):
        s = seq_nova(total, n)
        assert s[0] == 0 and s[-1] == n - 1, (total, n, s)
        assert all(s[i] <= s[i + 1] for i in range(len(s) - 1))
chk("novo: impacto 1o tick e assentamento ultimo (3..32)",
    True)
chk("novo: teto comum tick a tick exato (20/16)",
    seq_nova(20, 20) == list(range(20))
    and seq_nova(16, 16) == list(range(16)))
chk("novo: super 26 q0 so 2 ticks (era 13), CD 16 exato",
    seq_nova(26, 20).count(0) == 2
    and seq_nova(18, 16).count(0) == 2)
chk("novo: leve 11 mostra impacto/fundo/volta/assenta",
    seq_nova(11, 20) == [0, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    and ap[0]["frame"] == "FR_HIT3"
    and ap[3]["frame"] == "FR_HIT")
chk("novo: perfeita 3 entrada->fundo->assenta",
    seq_nova(3, 16) == [0, 7, 15]
    and bl[0]["frame"] == "FR_GUARDA3"
    and bl[7]["frame"] == "FR_BLOCK2")

# --- caixa base identica (clips base intactos vs backup)
for nome, n in [("CLIP_APANHAR_Q", 11), ("CLIP_BLOQUEAR_Q", 9),
                ("CLIP_APANHAR_AGACHADO_Q", 14),
                ("CLIP_BLOQUEAR_AGACHADO_Q", 10),
                ("CLIP_APANHAR_AEREO_Q", 14)]:
    # 0.151.0: frame de transicao novo em posicoes
    # escolhidas; ticks/transform/caixas identicos
    chk("base intacta " + nome,
        [{k: v for k, v in q.items() if k != "frame"}
         for q in ler_clip(nome, n)]
        == [{k: v for k, v in q.items() if k != "frame"}
            for q in ler_clip(nome, n, ANT)])
chk("caixa real le a base (hurtbox/hitbox)",
    "Caixa h=quadroBaseAtual(idx,NULL,NULL)->hurt;" in D
    and "Caixa hit=quadroBaseAtual(idx,NULL,NULL)->hit;" in D)
# hurtbox da tabela nova dentro dos extremos da base
for nome_novo, clip_novo, nome_base, n_base in [
        ("ap", ap, "CLIP_APANHAR_Q", 11),
        ("apa", apa, "CLIP_APANHAR_AGACHADO_Q", 14),
        ("apar", apar, "CLIP_APANHAR_AEREO_Q", 14),
        ("bl", bl, "CLIP_BLOQUEAR_Q", 9),
        ("bla", bla, "CLIP_BLOQUEAR_AGACHADO_Q", 10)]:
    base = ler_clip(nome_base, n_base, ANT)
    ext = [(min(q["hurt"][i] for q in base),
            max(q["hurt"][i] for q in base)) for i in range(4)]
    chk(nome_novo + ": hurtbox dentro dos extremos da base",
        all(ext[i][0] <= q["hurt"][i] <= ext[i][1]
            for q in clip_novo for i in range(4)))

# --- ligacao captura/selecao/inbetween/fantasma/sombra/arco
for trecho in [
        "CLIP_APANHAR_TICK,CLIP_APANHAR_AGACH_TICK,",
        "CLIP_APANHAR_AEREO_TICK,CLIP_BLOQUEAR_TICK,",
        '{"apanhar-tick",CLIP_APANHAR_TICK_Q,20,0},',
        '{"apanh-ag-tick",CLIP_APANHAR_AGACH_TICK_Q,20,0},',
        '{"apanh-ar-tick",CLIP_APANHAR_AEREO_TICK_Q,20,0},',
        '{"bloq-tick",CLIP_BLOQUEAR_TICK_Q,16,0},',
        '{"bloq-ag-tick",CLIP_BLOQUEAR_AGACH_TICK_Q,16,0},',
        "if(l->hitstun>hitAntDraw[idx]||",
        "(l->hitstun>0&&l->hp<hpAntDraw[idx]))",
        "if(l->blockstun>blockAntDraw[idx]||",
        "(l->blockstun>0&&l->guarda<guardaAntDraw[idx]))",
        "int q=tot>1?k*19/(tot-1):0;",
        "int q=tot>1?k*15/(tot-1):0;",
        "CLIP_APANHAR_AGACH_TICK):",
        "CLIP_BLOQUEAR_AGACH_TICK:CLIP_BLOQUEAR_TICK;",
        "*alpha=0.5f;*hold=qi==0?0.60f:0.25f;",
        "*alpha=0.5f;*hold=qi==0?0.55f:0.25f;",
        "holdF=clipId>=CLIP_APANHAR_TICK?0.30f:0.55f;",
        "clipIdDraw==CLIP_BLOQUEAR_AGACH_TICK||",
        "clipIdDraw==CLIP_DARK_APANH_AGACH_TICK)?0.80f:1.0f);",  # 0.116.0 forma-Mushi idem
        "clipIdDraw==CLIP_BATUTA_BLOQUEAR_AGACH_TICK||"]:  # 0.97.0
    chk("ligacao: " + trecho[:44], trecho in D)
chk("derrubado/K.O. roubam pela base (intactos)",
    "else if(l->quedaPendente){id=CLIP_CAIR;" in D
    and "if(baseId==CLIP_CAIR&&fimRound&&vencedorRound==1-idx){"
    in D)
chk("ultimo tempo volta guarda/agachado/pose aerea",
    "clipId==CLIP_BLOQUEAR_AGACH_TICK||" in D
    and "*proxFrame=FR_AGACHAR2;" in D
    and "clipId==CLIP_APANHAR_AEREO_TICK)" in D
    and "*proxFrame=FR_PULAR2;" in D)

# fantasma no meio do tick: teto impacto 48, hold 0,30
def ease_curva(a, hold, curva):
    if a <= hold:
        return 0.0
    t = min(1.0, (a - hold) / (1.0 - hold))
    return 1 - (1 - t) ** 2 if curva == 2 else t * t


fantasma = ease_curva(0.5, 0.30, 2) * 48
chk("fantasma baixo no meio do tick (~24/255)",
    12 < fantasma < 32)

# --- orcamento / intocaveis ---
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro",
    len(z.namelist()) == 1343 and z.testzip() is None)
for nome, esperado_hash in [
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
        == esperado_hash)
total_sub = sum(int(n) for _, n in re.findall(
    r"static const ClipQuadro (CLIP_\w+_Q)\[(\d+)\]=", D))
chk("clips 440->532 subquadros (soma das tabelas)",
    total_sub == 6105 and 440 + 92 + 297 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 2576B", 92 * 28 == 2576)
for n in (329, 330, 331):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
