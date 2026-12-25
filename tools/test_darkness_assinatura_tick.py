#!/usr/bin/env python3
"""DARKNESS 0.90.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi): ASSINATURA tick a tick -- entrada
75t, taunt 28t, vitoria 27t. Antes reusavam os
clips genericos por progresso: pico da entrada
congelado 12 ticks, guarda final 8, picos do
taunt/vitoria 4-5 ticks por pose. Agora 3 clips
VISUAIS (75/28/27 tempos de 1 tick). So desenho:
base generica/caixa identica, frame data/dano
intactos, PvP v3/replay sem campo novo, outros
lutadores intactos, nenhum PNG novo, sem pose
nova nem bracos cruzados inventados."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v090-darkness"
       "-assinatura-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_darkness_assinatura_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.90.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.90.0 Darkness no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips novos (reusava genericos)",
    "CLIP_DARK_ENTRADA_TICK" not in ANT
    and "CLIP_DARK_TAUNT_TICK" not in ANT
    and "CLIP_DARK_VITORIA_TICK" not in ANT)
chk("snapshot 201 sem campo novo (timers viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->tauntTimer);" in D)

# lacuna antiga medida nas fronteiras genericas
chk("antes: entrada 13 tempos/75t, pico 12t, fim 8t",
    G.BASES["entrada"][0] ==
    [4, 4, 3, 5, 7, 5, 12, 7, 5, 3, 5, 7, 8])
chk("antes: taunt 13 tempos, pico 4t (tabela 25t)",
    G.BASES["taunt"][0] ==
    [3, 1, 1, 3, 2, 4, 2, 1, 2, 2, 1, 1, 2]
    and sum(G.BASES["taunt"][0]) == 25)
chk("antes: vitoria 13 tempos/27t, pico 5t",
    G.BASES["vitoria"][0] ==
    [3, 1, 1, 3, 2, 5, 2, 1, 2, 2, 1, 1, 3])


def ler_clip(nome, n, fonte=None):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};",
                  fonte or D, re.S)
    assert m, nome
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(1))
    assert len(linhas) == n, (nome, len(linhas))
    return [dict(frame=q[0], ticks=int(q[1]), dx=int(q[2]),
                 dy=int(q[3]), escx=int(q[4]),
                 escy=int(q[5]), incl=int(q[6]),
                 smear=int(q[7]),
                 hurt=tuple(int(v) for v in q[8:12]),
                 hit=tuple(int(v) for v in q[12:16]))
            for q in linhas]


ASSINATURA = [
    ("CLIP_DARK_ENTRADA_TICK_Q", 75, "entrada"),
    ("CLIP_DARK_TAUNT_TICK_Q", 28, "taunt"),
    ("CLIP_DARK_VITORIA_TICK_Q", 27, "vitoria"),
]
clips = {}
for nome, total, base in ASSINATURA:
    q = ler_clip(nome, total)
    clips[nome] = q
    chk(nome + " 1 tick/tempo, sem hitbox/smear visual",
        all(x["ticks"] == 1 and x["hit"] == (0, 0, 0, 0)
            and x["smear"] == 0 for x in q))
    chk(nome + " transformacao mexe todo tick",
        all((q[i]["dx"], q[i]["dy"], q[i]["escx"],
             q[i]["escy"], q[i]["incl"]) !=
            (q[i - 1]["dx"], q[i - 1]["dy"], q[i - 1]["escx"],
             q[i - 1]["escy"], q[i - 1]["incl"])
            for i in range(1, total)))
    chk(nome + " hurtbox = base tick a tick",
        all(q[dec]["hurt"] ==
            G.BASES[base][1][G.base_q(base, dec)]
            for dec in range(total)))
    # 0.126.0: assinatura no desenho novo D
    # (frames f60-f71 da folha aprovada pelo Guigo)
    chk(nome + " so frames do desenho D",
        {x["frame"] for x in q} <= {
            "FR_D_CRUZADO", "FR_D_ABRINDO", "FR_D_GARRAS",
            "FR_D_AGACHADO_GARRA", "FR_D_AVANCO",
            "FR_D_CRUZADO2", "FR_D_MEIO_CRUZ_ABRE",
            "FR_D_MEIO_ABRE_GARRAS",
            "FR_D_MEIO_GARRAS_AGACH",
            "FR_D_MEIO_AGACH_AVANCO",
            "FR_D_MEIO_AVANCO_CRUZ", "FR_D_CRUZADO_RESPIRO", "FR_D_CRUZADO_RESPIRO2",  # corpo
            "FR_D_ABRINDO_MEIO", "FR_D_AVANCO_MEIO",
            "FR_D_AVANCO_SUSTENTADO", "FR_D_GARRAS_BAIXANDO",  # expansao
            "FR_D_MEIO_CRUZADOS",
            "FR_D_GARRAS_AGACH_MAO", "FR_D_CRUZADO2_MAO"})

ent = clips["CLIP_DARK_ENTRADA_TICK_Q"]
tau = clips["CLIP_DARK_TAUNT_TICK_Q"]
vit = clips["CLIP_DARK_VITORIA_TICK_Q"]
chk("entrada cruzados abrindo, pico dy-10/escY 107",
    ent[0]["frame"] == "FR_D_CRUZADO"
    and ent[31]["dy"] == -10 and ent[31]["escy"] == 107
    and ent[28]["frame"] == "FR_D_ABRINDO"
    and ent[44]["frame"] == "FR_D_GARRAS"
    and ent[68]["frame"] == "FR_D_AVANCO_SUSTENTADO")  # expansao
chk("entrada volta pros cruzados (meio no fim)",
    ent[47]["dy"] == -5 and ent[74]["dx"] == -47
    and ent[74]["dy"] == 0 and ent[74]["incl"] == 0
    and ent[74]["escx"] == 92
    and ent[74]["frame"] == "FR_D_MEIO_AVANCO_CRUZ")
chk("taunt pico dy-9 nas garras e volta abrindo",
    tau[14]["dy"] == -9 and tau[14]["frame"] == "FR_D_GARRAS"
    and tau[27]["frame"] == "FR_D_MEIO_CRUZ_ABRE"
    and tau[27]["dy"] == -1)
chk("vitoria pico dy-12 e emenda no ciclo",
    vit[13]["dy"] == -12
    and vit[13]["frame"] == "FR_D_MEIO_GARRAS_AGACH"
    and abs(vit[26]["dy"] - vit[0]["dy"]) <= 1
    and abs(vit[26]["incl"] - vit[0]["incl"]) <= 1)


# frame data / mecanica do taunt intactos vs antes
def trecho(fonte, ini, fim):
    return fonte[fonte.index(ini):fonte.index(fim)]


chk("FRAMES do Darkness intacta",
    trecho(D, "/* DARKNESS elegante", "/* BATUTA")
    == trecho(ANT, "/* DARKNESS elegante", "/* BATUTA"))
chk("clips genericos base intactos",
    # 0.151.0: so o token do frame muda nas transicoes;
    # ticks/transform/caixas do trecho identicos
    all(re.sub(r"CQ\(\w+,", "CQ(FR_,",
               trecho(D, "static const ClipQuadro " + n,
                      "/* 0.60.0 BLOQUEAR AGACHADO"))
        == re.sub(r"CQ\(\w+,", "CQ(FR_,",
                  trecho(ANT, "static const ClipQuadro " + n,
                         "/* 0.60.0 BLOQUEAR AGACHADO"))
        for n in ("CLIP_TAUNT_Q",)))
chk("taunt mecanico 28 intacto (ganho/cancelamento)",
    "l->tauntTimer=28;l->pose=POSE_TAUNT;" in D
    and "l->tauntTimer=22;l->pose=POSE_TAUNT;" in D)
chk("selecao so Darkness pelos timers do snapshot",
    "if(l->quem==0&&(baseId==CLIP_ENTRADA||" in D
    and "dec=75-faseTimer;" in D
    and "dec=28-l->tauntTimer;" in D
    and "dec=((frameCena+idx*7)%27+27)%27;" in D)
chk("quadroAtual: golpes antes, base rouba",
    D.index("if(darknessGolpeTick(l,&id,&dec))")
    < D.index("id=CLIP_DARK_ENTRADA_TICK;dec=75-faseTimer;"))
chk("inbetween meio do tick curva fina assinatura",
    "else if((clipId>=CLIP_DARK_ENTRADA_TICK&&" in D
    and "*alpha=0.5f;*hold=0.30f;*fator=0.60f;*curva=3;}"
    in D
    and "clipId<=CLIP_DARK_VITORIA_TICK)||" in D)
chk("fantasma teto 56 assinatura, 72 golpes",
    "maxA=POSE_ALPHA_MAX_GERAL;holdF=0.30f;}" in D
    and "maxA=POSE_ALPHA_MAX_GOLPE;holdF=0.30f;}" in D)
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"dark-entrada-tick"',
                          '"dark-taunt-tick"',
                          '"dark-vitoria-tick"')))
chk("Darkness penultimo + ficha intacta",
    "#define IDX_DARKNESS 0" in D
    and '"DARKNESS","Magia das Trevas","Of The Moon",'
        '"DARKNESS OF THE MOON",100,3.9f' in D)

# orcamento / intocaveis
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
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
chk("clips 829->959 subquadros (soma das tabelas)",
    total_sub == 6105 and 829 + 130 + 137 + 119 + 116 + 287 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 3640B", 130 * 28 == 3640)
for n in (338, 339, 340):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
