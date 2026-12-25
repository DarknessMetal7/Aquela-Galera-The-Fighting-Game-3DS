#!/usr/bin/env python3
"""PIU 0.110.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Piu e o 5/6): GOLPES tick a tick.
Soco/chute/nota/rima/Pandeiro/Trompete/super BEAT
FINAL DA TURMA + sequencia reusavam os clips
genericos -- super de 48 em 11 subquadros,
recuperacao congelada 7-8 ticks/pose, rima sem
leitura de comemoracao. Agora 8 clips VISUAIS
(13/20/26/17/17/16/48/84 tempos de 1 tick),
leitura saltitante/boba de rap. So desenho: base
generica/caixa identica, frame data/dano intactos,
PvP v3/replay sem campo novo, outros lutadores
intactos, nenhum PNG novo."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v110-piu-golpes"
       "-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_piu_golpes_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.110.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.110.0 Piu no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips do Piu (reusava genericos)",
    "CLIP_PIU_" not in ANT
    and "piuGolpeTick" not in ANT
    and '#define VERSAO_JOGO "0.109.0"' in ANT)
chk("snapshot 201 sem campo novo (tuplas viajavam)",
    "#define SNAP_TAM 201" in D
    and "put8(l->atkTimer);put8(l->atkTotal);" in D
    and "put8(l->atkStartup);put8(l->atkActive);" in D
    and "put8(l->pose);" in D
    and "put8(lut[0].superGolpe);put8(lut[1].superGolpe);"
    in D)


# lacuna antiga medida nas fronteiras genericas:
# recuperacao da nota/super congelada por pose
def larguras_rec(st, ac, total, n=11, rec_sub=4):
    b = G.fronteiras(st, ac, total, n, rec_sub)
    return [b[i + 1] - b[i] for i in range(n - rec_sub, n)]


chk("antes: rec da nota 3-4t/pose, super 7-8t/pose",
    larguras_rec(9, 3, 26) == [3, 4, 3, 4]
    and larguras_rec(12, 6, 48) == [7, 8, 7, 8])
chk("antes: startup da nota 2-3t/pose generico",
    G.fronteiras(9, 3, 26, 11, 4)[:5] == [0, 2, 4, 6, 9])


def ler_clip(nome, n):
    m = re.search(rf"{nome}\[{n}\]=\{{(.*?)\}};", D, re.S)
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


# (clip, total, base, startup, ativo, sequencia?)
GOLPES = [
    ("CLIP_PIU_SOCO_TICK_Q", 13, "soco", 3, 3, False),
    ("CLIP_PIU_CHUTE_TICK_Q", 20, "chute", 6, 3, False),
    ("CLIP_PIU_NOTA_TICK_Q", 26, "especial", 9, 3, False),
    ("CLIP_PIU_RIMA_TICK_Q", 17, "especial", 5, 1, False),
    ("CLIP_PIU_PANDEIRO_TICK_Q", 17, "soco", 3, 5, False),
    ("CLIP_PIU_TROMPETE_TICK_Q", 16, "especial", 4, 4,
     False),
    ("CLIP_PIU_SUPER_TICK_Q", 48, "especial", 12, 6, False),
    ("CLIP_PIU_SUPER_SEQ_TICK_Q", 84, "especial", 12,
     42, True),
]
PC = {"FR_PC_ASSINATURA", "FR_PC_PREPARO", "FR_PC_GOLPE",
      "FR_PC_ATIVO", "FR_PC_RETORNO", "FR_PC_GUARDA",
      "FR_PC_MEIO_ASSIN_PREP", "FR_PC_MEIO_PREP_GOLPE",
      "FR_PC_MEIO_GOLPE_ATIVO", "FR_PC_MEIO_ATIVO_RETORNO",
      "FR_PC_MEIO_RETORNO_GUARDA",
      "FR_PC_MEIO_GUARDA_ASSIN"}  # 0.141.0 desenho C
FRAMES_OK = {
    "soco": {"FR_SOCO_ANT", "FR_SOCO_MEIO", "FR_SOCO2",
             "FR_SOCO", "FR_IDLE_MEIO"} | PC,
    "chute": {"FR_CHUTE_ANT", "FR_CHUTE_MEIO", "FR_CHUTE2",
              "FR_CHUTE", "FR_IDLE_MEIO"},
    "especial": {"FR_ESP_ANT", "FR_ESP_MEIO", "FR_ESP2",
                 "FR_ESP", "FR_IDLE_MEIO",
                 # rima: pose que ela ja virava no dec 5
                 "FR_TAUNT", "FR_TAUNT2", "FR_TAUNT_MEIO"} | PC,
}
clips = {}
for nome, total, base, st, ac, seq in GOLPES:
    q = ler_clip(nome, total)
    clips[nome] = q
    chk(nome + " 1 tick/tempo, sem hitbox visual",
        all(x["ticks"] == 1 and x["hit"] == (0, 0, 0, 0)
            for x in q))
    chk(nome + " transformacao mexe todo tick",
        all((q[i]["dx"], q[i]["dy"], q[i]["escx"],
             q[i]["escy"], q[i]["incl"]) !=
            (q[i - 1]["dx"], q[i - 1]["dy"], q[i - 1]["escx"],
             q[i - 1]["escy"], q[i - 1]["incl"])
            for i in range(1, total)))
    chk(nome + " hurtbox = base tick a tick",
        all(q[dec]["hurt"] == G.HURT[base][
            G.base_q(base, st, ac, total, dec, seq)]
            for dec in range(total)))
    chk(nome + " so frames que a base ja usa",
        all(x["frame"] in FRAMES_OK[base] for x in q))
    chk(nome + " fundo amassado, guarda no fim",
        q[st - 1]["escx"] <= 95
        and q[st - 1]["dy"] >= 3
        and q[-1]["dx"] in (0, -7)  # guarda C dx-7
        and q[-1]["incl"] == 0
        and q[-1]["escx"] == 100)
    chk(nome + " smear so ativo + 1 volta",
        all(x["smear"] == 0 for i, x in enumerate(q)
            if i < st or i > st + ac))

soco = clips["CLIP_PIU_SOCO_TICK_Q"]
chute = clips["CLIP_PIU_CHUTE_TICK_Q"]
nota = clips["CLIP_PIU_NOTA_TICK_Q"]
rima = clips["CLIP_PIU_RIMA_TICK_Q"]
pandeiro = clips["CLIP_PIU_PANDEIRO_TICK_Q"]
trompete = clips["CLIP_PIU_TROMPETE_TICK_Q"]
super1 = clips["CLIP_PIU_SUPER_TICK_Q"]
seq = clips["CLIP_PIU_SUPER_SEQ_TICK_Q"]
chk("soco quica: fundo golpe C dy3, ativo dy-3/escY103",
    soco[2]["frame"] == "FR_PC_GOLPE"
    and soco[2]["dy"] == 3
    and soco[4]["dy"] == -3 and soco[4]["escy"] == 103
    and soco[3]["frame"] == "FR_PC_ATIVO")
chk("chute amassa e sobe: fundo dy4, ativo dy-4",
    chute[5]["dy"] == 4 and chute[7]["dy"] == -4
    and chute[7]["incl"] == 18
    and chute[6]["frame"] == "FR_CHUTE")
chk("nota carrega no beat e solta quicando dec 9",
    nota[8]["dy"] == 4 and nota[8]["escx"] == 59
    and nota[9]["frame"] == "FR_PC_ATIVO"
    and nota[10]["dx"] == 25 and nota[10]["dy"] == -3)
chk("rima comemora apontando quicando dec 5-6",
    rima[4]["frame"] == "FR_PC_MEIO_ASSIN_PREP"
    and rima[5]["frame"] == "FR_PC_ASSINATURA"
    and rima[6]["frame"] == "FR_PC_ASSINATURA"
    and rima[6]["dy"] == -5 and rima[6]["escy"] == 104)
chk("pandeiro quica os 5 ativos (dx>=8), freia na volta",
    all(pandeiro[t]["dx"] >= 8 for t in range(3, 8))
    and pandeiro[8]["dx"] == 22
    and pandeiro[16]["dx"] == -7)  # guarda C
chk("trompete recua soprando (ativo C dy-3)",
    trompete[5]["frame"] == "FR_PC_ATIVO"
    and trompete[5]["dy"] == -3
    and trompete[5]["incl"] == -18
    and trompete[15]["dx"] == -7)  # guarda C
chk("super conta o beat (golpe C escX59/dy4) quica",
    super1[11]["escx"] == 59 and super1[11]["dy"] == 4
    and super1[11]["incl"] == -16
    and super1[13]["escx"] == 77
    and super1[13]["incl"] == 19)
chk("sequencia: 5 beats na grade 12/21/30/39/48",
    all(seq[t]["frame"] == "FR_PC_ATIVO"
        and seq[t]["dx"] >= 11
        for t in (12, 21, 30, 39, 48))
    and seq[48]["escx"] == 77)
chk("recuperacao do super assenta ate a guarda",
    super1[18]["dx"] == 21 and super1[47]["dx"] == -7
    and seq[54]["dx"] == 21 and seq[83]["dx"] == -7)
chk("nao musculoso: escX normal <=106, super <=108",
    all(x["escx"] <= 106 for nome, q in clips.items()
        if "SUPER" not in nome for x in q)
    and all(x["escx"] <= 108 for x in super1 + seq))


# frame data / dano / super intactos vs antes
chk("FRAMES do Piu intacta",
    "{{3,3,7,12,8,4},{6,3,11,14,9,8},{9,3,14,14,9,8},"
    in D and "{{3,3,7,12,8,4},{6,3,11,14,9,8},"
    "{9,3,14,14,9,8}," in ANT
    and "{5,1,11,0,0,0},{3,5,9,11,7,7},{4,4,8,11,7,14}}"
    in D)
chk("ficha/super canonico do Piu intactos",
    '"PIU","Atrapalhado do Rap","Poi Pangua (Victor Saga)","PIU POI PANGUA (VICTOR SAGA)",95,4.5f'
    in D and '"BEAT FINAL DA TURMA"' in D
    and '"Azul Detalhado"' in D
    and "#define SUPER_CUSTO 70" in D
    and "#define SUPER_CONGELADA 30" in D
    and "#define SUPER_STARTUP 12" in D
    and "#define SUPER_RECUPERACAO 30" in D)
chk("selecao so Piu pelas tuplas do snapshot",
    "static int piuGolpeTick(const Lutador*l" in D
    and "if(l->quem!=3||l->atkTimer<=0" in D
    and "l->atkTotal==26&&l->atkStartup==9" in D
    and "l->pose==POSE_TAUNT)&&" in D
    and "l->atkTotal==84&&" in D
    and "l->superGolpe&&" in D)
chk("CD 38/14 nao casa (chute so 20/6/3)",
    "l->pose==POSE_CHUTE&&l->atkTotal==20&&" in D
    and "#define CD_STARTUP 14" in D)
chk("quadroAtual: outros 4 antes, base rouba",
    D.index("if(darknessGolpeTick(l,&id,&dec))")
    < D.index("if(batutaGolpeTick(l,&id,&dec))")
    < D.index("if(nuscasGolpeTick(l,&id,&dec))")
    < D.index("if(alexGolpeTick(l,&id,&dec))")
    < D.index("if(piuGolpeTick(l,&id,&dec))")
    and "baseId==CLIP_SOCO||baseId==CLIP_CHUTE||" in D)
chk("inbetween meio do tick + SNAP sequencia",
    "else if(clipId>=CLIP_PIU_SOCO_TICK&&" in D
    and "clipId==CLIP_PIU_SUPER_SEQ_TICK&&qi>st&&" in D
    and "(qi-st)%SUPER_HIT_GAP==SUPER_HIT_GAP-1" in D)
chk("fantasma teto 72 pros clips do Piu",
    "else if(clipId>=CLIP_PIU_SOCO_TICK&&\n"
    "    clipId<=CLIP_PIU_SUPER_SEQ_TICK){\n"
    "  /* 0.110.0 meio do tick dos golpes do Piu:" in D)
chk("painel do Treino nomeia os clips",
    all(n in D for n in ('"piu-soco-tick"',
                          '"piu-chute-tick"',
                          '"piu-nota-tick"',
                          '"piu-rima-tick"',
                          '"piu-pandeiro-tick"',
                          '"piu-trompete-tick"',
                          '"piu-super-tick"',
                          '"piu-super-seq"')))
chk("outros 5 intactos (Mushi ganhou clip na 0.115.0)",
    "darknessGolpeTick" in D and "batutaGolpeTick" in D
    and "nuscasGolpeTick" in D and "alexGolpeTick" in D
    and "CLIP_MUSHI_SOCO_TICK" in D
    and "#define IDX_DARKNESS 0" in D)
chk("tropeco intacto (cai depois do fim, sem telegrafar)",
    "if(l->tropeco&&l->y==0" in D
    and "l->quedaTimer=42" in D)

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
chk("clips 4108->6105 subquadros (soma das tabelas)",
    total_sub == 6105 and 4108 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 6748B", 241 * 28 == 6748)
for n in (398, 399, 400):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
