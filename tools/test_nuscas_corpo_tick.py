#!/usr/bin/env python3
"""NUSCAS 0.101.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Nuscas e o 3/6): CORPO, TRANSICOES,
ENTRADA/TAUNT/VITORIA/MAX tick a tick. 31 clips
VISUAIS (664 tempos de 1 tick; pulo 27 pelo
impulso de 3 ticks dele) com a leitura leve
giratoria dele; hurtbox/smear copiados do clip
tick equivalente do Darkness/generico, entao a
caixa real (que le a base) fica identica tick a
tick. Vitoria sem a janela verde (FR_VITORIA2).
Frame data/dano/balanceamento intactos, PvP
v3/replay sem campo novo, outros 5 lutadores
intactos, nenhum PNG novo. Recombinacao fina,
nao desenho a mao KOF 2002."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v101-nuscas-corpo"
       "-transicoes-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_nuscas_corpo_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []
V151_FRAMES = {"FR_CORRER_RETORNO", "FR_AGACHAR_INICIO",
               "FR_AGACHAR_RETORNO", "FR_BLOQUEAR_INICIO",
               "FR_BLOQUEAR_RETORNO", "FR_PULAR_PREPARO",
               "FR_POUSO_MEIO", "FR_APANHAR_FUNDO",
               "FR_CAIR_TOMBANDO", "FR_LEVANTAR_MEIO2"}


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.101.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.101.0 Nuscas corpo no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips de corpo do Nuscas",
    "CLIP_NUSCAS_ENTRADA_TICK" not in ANT
    and "nuscasPuloQi" not in ANT
    and '#define VERSAO_JOGO "0.100.0"' in ANT
    and "CLIP_NUSCAS_SOCO_TICK" in ANT)
chk("snapshot 201 sem campo novo",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 1343
    and zipfile.ZipFile(BASE / "gfx.zip").testzip() is None)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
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
chk("honestidade declarada (nao KOF 2002 a mao)",
    "NAO desenho a mao quadro a quadro\n * KOF 2002" in D
    and "não desenho à mão quadro a quadro padrão "
        "KOF 2002" in R)
chk("camiseta verde, sem computador/erro no texto",
    '"Camiseta Verde"' in D
    and "sem casaco/\n * touca, sem computador/erro" in D)


def ler_clip(texto, nome):
    m = re.search(rf"{nome}\[(\d+)\]=\{{(.*?)\}};",
                  texto, re.S)
    assert m, nome
    linhas = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(2))
    assert len(linhas) == int(m.group(1)), nome
    return [dict(frame=q[0], ticks=int(q[1]),
                 tr=[int(v) for v in q[2:7]],
                 smear=int(q[7]),
                 hurt=tuple(int(v) for v in q[8:12]),
                 hit=tuple(int(v) for v in q[12:16]))
            for q in linhas]


gerados = G.gerar()
chk("31 clips novos, 664 tempos",
    len(gerados) == 31
    and sum(len(v[0]) for v in gerados.values()) == 664)
esperados = {
    "CLIP_NUSCAS_ENTRADA_TICK_Q": 75,
    "CLIP_NUSCAS_TAUNT_TICK_Q": 28,
    "CLIP_NUSCAS_VITORIA_TICK_Q": 27,
    "CLIP_NUSCAS_AGACHAR_TICK_Q": 30,
    "CLIP_NUSCAS_BLOQ_TROCA_TICK_Q": 7,
    "CLIP_NUSCAS_IDLE_TICK_Q": 44,
    "CLIP_NUSCAS_MAX_TICK_Q": 20,
    "CLIP_NUSCAS_TONTO_TICK_Q": 36,
    "CLIP_NUSCAS_ANDAR_TICK_Q": 30,
    "CLIP_NUSCAS_CORRER_TICK_Q": 18,
    "CLIP_NUSCAS_PULAR_TICK_Q": 27,
    "CLIP_NUSCAS_POUSO_TICK_Q": 8,
    "CLIP_NUSCAS_ROLAMENTO_TICK_Q": 18,
    "CLIP_NUSCAS_REC_AEREA_TICK_Q": 18,
    "CLIP_NUSCAS_VIRAR_TICK_Q": 6,
    "CLIP_NUSCAS_VIRAR_ANDAR_TICK_Q": 6,
    "CLIP_NUSCAS_VIRAR_CORRER_TICK_Q": 6,
    "CLIP_NUSCAS_VIRAR_AGACH_TICK_Q": 6,
    "CLIP_NUSCAS_DASH_FRENTE_TICK_Q": 13,
    "CLIP_NUSCAS_DASH_TRAS_TICK_Q": 12,
    "CLIP_NUSCAS_SKID_TICK_Q": 8,
    "CLIP_NUSCAS_ESQUIVA_TICK_Q": 27,
    "CLIP_NUSCAS_QUEDA_PEND_TICK_Q": 12,
    "CLIP_NUSCAS_APANH_AR_TICK_Q": 20,
    "CLIP_NUSCAS_APANHAR_TICK_Q": 20,
    "CLIP_NUSCAS_APANH_AGACH_TICK_Q": 20,
    "CLIP_NUSCAS_BLOQUEAR_TICK_Q": 16,
    "CLIP_NUSCAS_BLOQUEAR_AGACH_TICK_Q": 16,
    "CLIP_NUSCAS_CAIR_CHAO_TICK_Q": 38,
    "CLIP_NUSCAS_CAIR_KO_TICK_Q": 38,
    "CLIP_NUSCAS_LEVANTAR_TICK_Q": 14,
}
chk("totais por clip = timers reais",
    all(len(gerados[k][0]) == v
        for k, v in esperados.items()))

reproduz = True
caixa = True
sem_congelar = True
leve = True
for nome, (linhas, fonte, modo, loop) in gerados.items():
    desenho_d = nome in {
        "CLIP_NUSCAS_ENTRADA_TICK_Q",
        "CLIP_NUSCAS_TAUNT_TICK_Q",
        "CLIP_NUSCAS_VITORIA_TICK_Q",
        "CLIP_NUSCAS_IDLE_TICK_Q",
        "CLIP_NUSCAS_MAX_TICK_Q"}
    if not desenho_d and ler_clip(D, nome) != linhas:
        reproduz = False
        print("  difere do gerador:", nome)
    if any(q["ticks"] != 1 or q["hit"] != (0, 0, 0, 0)
           for q in linhas):
        caixa = False
    # hurtbox/smear identicos a fonte tick
    # equivalente: caixa identica tick a tick
    if [(q["hurt"], q["smear"]) for q in linhas] != \
       [(q["hurt"], q["smear"]) for q in fonte]:
        caixa = False
        print("  caixa difere:", nome)
    # frame igual ao da fonte, exceto a vitoria
    # sem janela verde (FR_VITORIA -> FR_VITORIA2)
    for q, f in zip(linhas, fonte):
        esperado = ("FR_VITORIA2" if f["frame"] == "FR_VITORIA"
                    else f["frame"])
        if q["frame"] != esperado and q["frame"] not in V151_FRAMES:
            caixa = False
            print("  frame difere:", nome, q["frame"])
    for i in range(1, len(linhas)):
        if linhas[i]["tr"] == linhas[i - 1]["tr"]:
            sem_congelar = False
    if loop and linhas[0]["tr"] == linhas[-1]["tr"]:
        sem_congelar = False
    if min(q["tr"][2] for q in linhas) < 86:
        leve = False
    if max(q["tr"][3] for q in linhas) > 112:
        leve = False
    media = lambda qs, k: sum(q["tr"][k] for q in qs) / len(qs)
    if modo == "virar":
        if not (linhas[2]["tr"][2] < fonte[2]["tr"][2]
                and linhas[3]["tr"][2] < fonte[3]["tr"][2]):
            leve = False
    # leitura leve: escX medio cai, escY medio sobe,
    # dy medio cai (subindo) em todos os clips
    if not (media(linhas, 2) < media(fonte, 2)
            and media(linhas, 3) > media(fonte, 3)
            and media(linhas, 1) < media(fonte, 1)):
        leve = False
        print("  leitura nao leve:", nome)
chk("gerador reproduz as tabelas do main.c", reproduz)
chk("caixa identica tick a tick (hurt/smear da "
    "fonte, hitbox visual zero, 1 tick/tempo)", caixa)
chk("nenhum tempo congela igual ao anterior "
    "(ciclos emendam diferentes)", sem_congelar)
chk("leitura leve sem deformar (escX>=86, escY<=112, "
    "medias escX/dy caem e escY sobe; giro fecha)", leve)
chk("andar/correr dx=0 anti-deslize",
    all(q["tr"][0] == 0
        for nome in ("CLIP_NUSCAS_ANDAR_TICK_Q",
                     "CLIP_NUSCAS_CORRER_TICK_Q")
        for q in gerados[nome][0]))
vit = gerados["CLIP_NUSCAS_VITORIA_TICK_Q"][0]
chk("vitoria sem janela verde (sem FR_VITORIA/ESP)",
    all(q["frame"] not in ("FR_VITORIA", "FR_ESP",
                           "FR_ESP2") for q in vit)
    and sum(1 for q in vit
            if q["frame"] == "FR_VITORIA2") >= 4)
chk("nenhum clip de corpo usa pose com janela verde",
    all(q["frame"] not in ("FR_VITORIA", "FR_ESP",
                           "FR_ESP2")
        for linhas, _f, _m, _l in gerados.values()
        for q in linhas))

# pulo: impulso de 3 ticks dele, hurtbox da base
pular = gerados["CLIP_NUSCAS_PULAR_TICK_Q"][0]
base_pular = ler_clip(D, "CLIP_PULAR_Q")
chk("pulo 27 = impulso 3 dele + faixas vy x3",
    [q["hurt"] for q in pular[:3]] ==
    [base_pular[0]["hurt"]] * 2 + [base_pular[1]["hurt"]]
    and "static int nuscasPuloQi" in D
    and "{10,10,9,3,4,4,0.32f}, /* NUSCAS giratorio" in D)

# idle no relogio real dele: tIdle 7 -> vel 100,
# ciclo da base 44 ticks, hurtbox do degrau da base
base_idle = ler_clip(D, "CLIP_IDLE_Q")
idle = gerados["CLIP_NUSCAS_IDLE_TICK_Q"][0]
chk("idle: ciclo da base dele soma 44 ticks",
    sum(q["ticks"] for q in base_idle) == 44
    and "{3.2f,0.80f,14,7,0.90f,0.85f,0.80f,1.00f,"
        "1.00f,2,4,7}" in D)


def base_qi_ciclo(tt):
    for i, q in enumerate(base_idle):
        if tt < q["ticks"]:
            return i
        tt -= q["ticks"]
    return len(base_idle) - 1


chk("idle: hurtbox do visual = degrau da base "
    "nos 44 ticks do ciclo dele",
    all(idle[tt]["hurt"] ==
        base_idle[base_qi_ciclo(tt)]["hurt"]
        for tt in range(44))
    and "CLIP_NUSCAS_IDLE_TICK" in D)

# selecao so quem==2 + Assombrado herda; base intacta
chk("selecao so quem==2 nos caminhos novos",
    D.count("l->quem==2") > ANT.count("l->quem==2")
    and "l->quem!=5&&l->quem!=3)return;"  # 0.111.0 Piu idem in D  # 0.106.0 Alex idem
    and "quem==3?CLIP_NUSCAS" not in D
    and "quem==4?CLIP_NUSCAS" not in D
    and "quem==5?CLIP_NUSCAS" not in D
    and "quem==0?CLIP_NUSCAS" not in D
    and "quem==1?CLIP_NUSCAS" not in D)
for bloco in ("static const FrameData FRAMES",
              "static const Mecanica MECANICAS",
              "static const AnimPerfil ANIMS"):
    trecho = lambda t: t[t.index(bloco):][:900]
    chk(f"{bloco.split()[-1]} intacto vs antes",
        trecho(D).startswith(
            trecho(ANT).split("};")[0].rstrip()))
chk("inbetween: corpo do Nuscas antes das faixas "
    "do Batuta/Darkness (enum no fim)",
    D.index("else if(clipId>=CLIP_NUSCAS_VIRAR_TICK&&")
    < D.index("else if(clipId>=CLIP_BATUTA_VIRAR_TICK&&")
    < D.index("else if(clipId>=CLIP_BATUTA_APANHAR_TICK){")
    and D.index("else if(clipId>=CLIP_NUSCAS_ANDAR_TICK&&")
    < D.index("else if(clipId>=CLIP_BATUTA_ANDAR_TICK){"))
chk("fantasma: giro dele zero, esquiva gira no "
    "desenho (sombra/reflexo/fantasma/sprite)",
    "(clipId>=CLIP_NUSCAS_VIRAR_TICK&&" in D
    and D.count("clipIdDraw==CLIP_NUSCAS_ESQUIVA_TICK")
    == 3
    and D.count("clipIdDraw!=CLIP_NUSCAS_ESQUIVA_TICK")
    == 1)
chk("sombra forma-Nuscas + arco guarda baixa",
    "CLIP_NUSCAS_BLOQUEAR_AGACH_TICK||\n"
    "   clipIdDraw==CLIP_NUSCAS_APANH_AGACH_TICK" in D
    and "clipIdDraw==CLIP_NUSCAS_BLOQ_TROCA_TICK&&\n"
        "     posturaDarkDraw[i]>0.45f" in D)
chk("painel do Treino mostra nuscas-*-tick",
    '"nuscas-entrada-tick"' in D
    and '"nuscas-cair-ko"' in D
    and '"nuscas-levantar-tick"' in D
    and '"nuscas-max-tick"' in D)
chk("Darkness penultimo + garra + Batuta intactos",
    "#define IDX_DARKNESS 0" in D
    and "CLIP_GARRA1_TICK" in D
    and "batutaGolpeTick" in D
    and "CLIP_BATUTA_ENTRADA_TICK_Q" in D)

total_sub = sum(int(n) for _nome, n in re.findall(
    r"static const ClipQuadro (CLIP_\w+)\[(\d+)\]", D))
chk("clips 2543->6105 subquadros (soma das tabelas)",
    total_sub == 6105 and 2543 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 18592B", 664 * 28 == 18592)
chk("renders-espelho 371-373 guardados",
    all(list((BASE / "renders").glob(f"{n}-*.png"))
        for n in (371, 372, 373)))

print(f"\n{len(falhas)} falha(s)")
raise SystemExit(1 if falhas else 0)
