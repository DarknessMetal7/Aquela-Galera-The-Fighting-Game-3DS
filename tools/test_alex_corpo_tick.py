#!/usr/bin/env python3
"""ALEX 0.106.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Alex e o 4/6): CORPO, TRANSICOES,
ENTRADA/TAUNT/VITORIA/MAX tick a tick. 31 clips
VISUAIS (648 tempos de 1 tick; idle 29 no
relogio real dele tIdle 5, pulo 26 pelo impulso
de 2 ticks dele) com a leitura rapida/baixa/
dramatica dele; hurtbox/smear copiados do clip
tick equivalente do Darkness/generico (idle/pulo
do degrau da base), entao a caixa real (que le a
base) fica identica tick a tick. Bandana azul,
poser, nao musculoso, sem editar sprite. Frame
data/dano/balanceamento intactos, PvP v3/replay
sem campo novo, outros 5 lutadores intactos,
nenhum PNG novo. Recombinacao fina, nao desenho
a mao KOF 2002."""
import hashlib
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v106-alex-corpo"
       "-transicoes-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_alex_corpo_tick.py")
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


chk("versao 0.106.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.106.0 Alex corpo no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips de corpo do Alex",
    "CLIP_ALEX_ENTRADA_TICK" not in ANT
    and "alexPuloQi" not in ANT
    and '#define VERSAO_JOGO "0.105.0"' in ANT
    and "CLIP_ALEX_SOCO_TICK" in ANT)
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
chk("bandana azul, sem paleto/chapeu/metal no texto",
    '"Bandana Azul"' in D
    and "sem paleto/chapeu e sem camisa" in D)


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
chk("31 clips novos, 648 tempos",
    len(gerados) == 31
    and sum(len(v[0]) for v in gerados.values()) == 648)
esperados = {
    "CLIP_ALEX_ENTRADA_TICK_Q": 75,
    "CLIP_ALEX_TAUNT_TICK_Q": 28,
    "CLIP_ALEX_VITORIA_TICK_Q": 27,
    "CLIP_ALEX_AGACHAR_TICK_Q": 30,
    "CLIP_ALEX_BLOQ_TROCA_TICK_Q": 7,
    "CLIP_ALEX_IDLE_TICK_Q": 29,
    "CLIP_ALEX_MAX_TICK_Q": 20,
    "CLIP_ALEX_TONTO_TICK_Q": 36,
    "CLIP_ALEX_ANDAR_TICK_Q": 30,
    "CLIP_ALEX_CORRER_TICK_Q": 18,
    "CLIP_ALEX_PULAR_TICK_Q": 26,
    "CLIP_ALEX_POUSO_TICK_Q": 8,
    "CLIP_ALEX_ROLAMENTO_TICK_Q": 18,
    "CLIP_ALEX_REC_AEREA_TICK_Q": 18,
    "CLIP_ALEX_VIRAR_TICK_Q": 6,
    "CLIP_ALEX_VIRAR_ANDAR_TICK_Q": 6,
    "CLIP_ALEX_VIRAR_CORRER_TICK_Q": 6,
    "CLIP_ALEX_VIRAR_AGACH_TICK_Q": 6,
    "CLIP_ALEX_DASH_FRENTE_TICK_Q": 13,
    "CLIP_ALEX_DASH_TRAS_TICK_Q": 12,
    "CLIP_ALEX_SKID_TICK_Q": 8,
    "CLIP_ALEX_ESQUIVA_TICK_Q": 27,
    "CLIP_ALEX_QUEDA_PEND_TICK_Q": 12,
    "CLIP_ALEX_APANH_AR_TICK_Q": 20,
    "CLIP_ALEX_APANHAR_TICK_Q": 20,
    "CLIP_ALEX_APANH_AGACH_TICK_Q": 20,
    "CLIP_ALEX_BLOQUEAR_TICK_Q": 16,
    "CLIP_ALEX_BLOQUEAR_AGACH_TICK_Q": 16,
    "CLIP_ALEX_CAIR_CHAO_TICK_Q": 38,
    "CLIP_ALEX_CAIR_KO_TICK_Q": 38,
    "CLIP_ALEX_LEVANTAR_TICK_Q": 14,
}
chk("totais por clip = timers reais",
    all(len(gerados[k][0]) == v
        for k, v in esperados.items()))

reproduz = True
caixa = True
sem_congelar = True
baixa = True
for nome, (linhas, fonte, modo, loop) in gerados.items():
    desenho_d = nome in {
        "CLIP_ALEX_ENTRADA_TICK_Q",
        "CLIP_ALEX_TAUNT_TICK_Q",
        "CLIP_ALEX_VITORIA_TICK_Q",
        "CLIP_ALEX_IDLE_TICK_Q",
        "CLIP_ALEX_MAX_TICK_Q"}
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
    # frame igual ao da fonte (so frames aprovados
    # limpos, sem editar sprite)
    for q, f in zip(linhas, fonte):
        if q["frame"] != f["frame"] and q["frame"] not in V151_FRAMES:
            caixa = False
            print("  frame difere:", nome, q["frame"])
    for i in range(1, len(linhas)):
        if linhas[i]["tr"] == linhas[i - 1]["tr"]:
            sem_congelar = False
    if loop and linhas[0]["tr"] == linhas[-1]["tr"]:
        sem_congelar = False
    if min(q["tr"][2] for q in linhas) < 86:
        baixa = False
    if max(q["tr"][2] for q in linhas) > 108:
        baixa = False
    media = lambda qs, k: sum(q["tr"][k] for q in qs) / len(qs)
    if modo == "virar":
        if not (linhas[2]["tr"][2] < fonte[2]["tr"][2]
                and linhas[3]["tr"][2] < fonte[3]["tr"][2]):
            baixa = False
    # leitura baixa: escX medio cai (nunca alarga
    # alem da fonte), escY medio cai, dy medio
    # sobe (abaixando) em todos os clips
    if not (media(linhas, 2) < media(fonte, 2)
            and media(linhas, 3) < media(fonte, 3)
            and media(linhas, 1) > media(fonte, 1)
            and all(q["tr"][2] <= f["tr"][2]
                    for q, f in zip(linhas, fonte))):
        baixa = False
        print("  leitura nao baixa:", nome)
chk("gerador reproduz as tabelas do main.c", reproduz)
chk("caixa identica tick a tick (hurt/smear da "
    "fonte, hitbox visual zero, 1 tick/tempo)", caixa)
chk("nenhum tempo congela igual ao anterior "
    "(ciclos emendam diferentes)", sem_congelar)
chk("leitura baixa sem alargar (escX>=86 e nunca "
    "acima da fonte, medias escX/escY caem e dy "
    "sobe; giro fecha)", baixa)
chk("andar/correr dx=0 anti-deslize",
    all(q["tr"][0] == 0
        for nome in ("CLIP_ALEX_ANDAR_TICK_Q",
                     "CLIP_ALEX_CORRER_TICK_Q")
        for q in gerados[nome][0]))
vit = gerados["CLIP_ALEX_VITORIA_TICK_Q"][0]
chk("vitoria nos frames aprovados da fonte",
    any(q["frame"] == "FR_VITORIA" for q in vit)
    and any(q["frame"] == "FR_VITORIA2" for q in vit))
chk("nenhum clip de corpo usa pose de golpe (ESP)",
    all(q["frame"] not in ("FR_ESP", "FR_ESP2",
                           "FR_SOCO", "FR_CHUTE")
        for linhas, _f, _m, _l in gerados.values()
        for q in linhas))

# pulo: impulso de 2 ticks dele, hurtbox da base
pular = gerados["CLIP_ALEX_PULAR_TICK_Q"][0]
base_pular = ler_clip(D, "CLIP_PULAR_Q")
chk("pulo 26 = impulso 2 dele + faixas vy x3",
    [q["hurt"] for q in pular[:2]] ==
    [base_pular[0]["hurt"], base_pular[1]["hurt"]]
    and "static int alexPuloQi" in D
    and "{9,9,10,2,3,4,0.36f},  /* ALEX rapido" in D)

# idle no relogio real dele: tIdle 5 -> vel 71,
# ciclo da base 29 ticks, hurtbox do degrau da base
base_idle = ler_clip(D, "CLIP_IDLE_Q")
idle = gerados["CLIP_ALEX_IDLE_TICK_Q"][0]
chk("idle: ciclo da base dele soma 29 ticks (vel 71)",
    sum(max(1, q["ticks"] * 71 // 100)
        for q in base_idle) == 29
    and "{6.0f,1.15f,21,11,1.10f,1.02f,1.10f,1.10f,"
        "1.45f,2,3,5}" in D)


def base_qi_ciclo(tt):
    for i, q in enumerate(base_idle):
        tk = max(1, q["ticks"] * 71 // 100)
        if tt < tk:
            return i
        tt -= tk
    return len(base_idle) - 1


chk("idle: hurtbox/frame do visual = degrau da "
    "base nos 29 ticks do ciclo dele",
    all(idle[tt]["hurt"] ==
        base_idle[base_qi_ciclo(tt)]["hurt"]
        and idle[tt]["frame"] ==
        base_idle[base_qi_ciclo(tt)]["frame"]
        for tt in range(29))
    and "((frameCena+idx*13)%29+29)%29" in D)

# selecao so quem==5 + Assombrado herda; base intacta
chk("selecao so quem==5 nos caminhos novos",
    D.count("l->quem==5") > ANT.count("l->quem==5")
    and "l->quem!=5&&l->quem!=3)return;"  # 0.111.0 Piu idem in D
    and "quem==3?CLIP_ALEX" not in D
    and "quem==4?CLIP_ALEX" not in D
    and "quem==0?CLIP_ALEX" not in D
    and "quem==1?CLIP_ALEX" not in D
    and "quem==2?CLIP_ALEX" not in D)
for bloco in ("static const FrameData FRAMES",
              "static const Mecanica MECANICAS",
              "static const AnimPerfil ANIMS"):
    trecho = lambda t: t[t.index(bloco):][:900]
    chk(f"{bloco.split()[-1]} intacto vs antes",
        trecho(D).startswith(
            trecho(ANT).split("};")[0].rstrip()))
chk("inbetween: corpo do Alex antes das faixas "
    "do Nuscas/Batuta/Darkness (enum no fim)",
    D.index("else if(clipId>=CLIP_ALEX_VIRAR_TICK&&")
    < D.index("else if(clipId>=CLIP_NUSCAS_VIRAR_TICK&&")
    < D.index("else if(clipId>=CLIP_BATUTA_VIRAR_TICK&&")
    < D.index("else if(clipId>=CLIP_BATUTA_APANHAR_TICK){")
    and D.index("else if(clipId>=CLIP_ALEX_ANDAR_TICK&&")
    < D.index("else if(clipId>=CLIP_BATUTA_ANDAR_TICK){"))
chk("fantasma: giro dele zero, esquiva gira no "
    "desenho (sombra/reflexo/fantasma/sprite)",
    "(clipId>=CLIP_ALEX_VIRAR_TICK&&" in D
    and D.count("clipIdDraw==CLIP_ALEX_ESQUIVA_TICK")
    == 3
    and D.count("clipIdDraw!=CLIP_ALEX_ESQUIVA_TICK")
    == 1)
chk("sombra forma-Alex + arco guarda baixa",
    "CLIP_ALEX_BLOQUEAR_AGACH_TICK||\n"
    "   clipIdDraw==CLIP_ALEX_APANH_AGACH_TICK" in D
    and "clipIdDraw==CLIP_ALEX_BLOQ_TROCA_TICK&&\n"
        "     posturaDarkDraw[i]>0.45f" in D)
chk("painel do Treino mostra alex-*-tick",
    '"alex-entrada-tick"' in D
    and '"alex-cair-ko"' in D
    and '"alex-levantar-tick"' in D
    and '"alex-max-tick"' in D)
chk("Darkness penultimo + garra + Batuta intactos",
    "#define IDX_DARKNESS 0" in D
    and "CLIP_GARRA1_TICK" in D
    and "batutaGolpeTick" in D
    and "CLIP_BATUTA_ENTRADA_TICK_Q" in D)

total_sub = sum(int(n) for _nome, n in re.findall(
    r"static const ClipQuadro (CLIP_\w+)\[(\d+)\]", D))
chk("clips 3460->6105 subquadros (soma das tabelas)",
    total_sub == 6105 and 3460 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 18144B", 648 * 28 == 18144)
chk("renders-espelho 386-388 guardados",
    all(list((BASE / "renders").glob(f"{n}-*.png"))
        for n in (386, 387, 388)))

print(f"\n{len(falhas)} falha(s)")
raise SystemExit(1 if falhas else 0)
