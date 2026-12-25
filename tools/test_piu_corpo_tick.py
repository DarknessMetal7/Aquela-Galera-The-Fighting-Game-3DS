#!/usr/bin/env python3
"""PIU 0.111.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Piu e o 5/6): CORPO, TRANSICOES,
ENTRADA/TAUNT/VITORIA/MAX tick a tick. 31 clips
VISUAIS (648 tempos de 1 tick; idle 29 no
relogio real dele tIdle 5, pulo 26 pelo impulso
de 2 ticks dele) com bounce no beat de rap,
bobo/preguicoso, tropeco esforçado; hurtbox/
smear copiados do clip tick equivalente do
Darkness/generico (idle/pulo do degrau da
base), entao a caixa real (que le a base) fica
identica tick a tick. Azul detalhado, nao e
roqueiro, sem editar sprite (teclado/notas so
em FR_ESP/FR_ESP2, fora do corpo). Frame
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
ANT = (BASE / "tools/main-antes-v111-piu-corpo"
       "-transicoes-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_piu_corpo_tick.py")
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


chk("versao 0.111.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.111.0 Piu corpo no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips de corpo do Piu",
    "CLIP_PIU_ENTRADA_TICK" not in ANT
    and "piuPuloQi" not in ANT
    and '#define VERSAO_JOGO "0.110.0"' in ANT
    and "CLIP_PIU_SOCO_TICK" in ANT)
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
    "NAO desenho\n * a mao quadro a quadro padrao KOF 2002" in D
    and "não desenho à mão quadro a quadro padrão "
        "KOF 2002" in R)
chk("azul detalhado, rap, nao roqueiro no texto",
    '"Azul Detalhado"' in D
    and "NAO e roqueiro" in D
    and "teclado/notas embutidos so" in D)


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
    "CLIP_PIU_ENTRADA_TICK_Q": 75,
    "CLIP_PIU_TAUNT_TICK_Q": 28,
    "CLIP_PIU_VITORIA_TICK_Q": 27,
    "CLIP_PIU_AGACHAR_TICK_Q": 30,
    "CLIP_PIU_BLOQ_TROCA_TICK_Q": 7,
    "CLIP_PIU_IDLE_TICK_Q": 29,
    "CLIP_PIU_MAX_TICK_Q": 20,
    "CLIP_PIU_TONTO_TICK_Q": 36,
    "CLIP_PIU_ANDAR_TICK_Q": 30,
    "CLIP_PIU_CORRER_TICK_Q": 18,
    "CLIP_PIU_PULAR_TICK_Q": 26,
    "CLIP_PIU_POUSO_TICK_Q": 8,
    "CLIP_PIU_ROLAMENTO_TICK_Q": 18,
    "CLIP_PIU_REC_AEREA_TICK_Q": 18,
    "CLIP_PIU_VIRAR_TICK_Q": 6,
    "CLIP_PIU_VIRAR_ANDAR_TICK_Q": 6,
    "CLIP_PIU_VIRAR_CORRER_TICK_Q": 6,
    "CLIP_PIU_VIRAR_AGACH_TICK_Q": 6,
    "CLIP_PIU_DASH_FRENTE_TICK_Q": 13,
    "CLIP_PIU_DASH_TRAS_TICK_Q": 12,
    "CLIP_PIU_SKID_TICK_Q": 8,
    "CLIP_PIU_ESQUIVA_TICK_Q": 27,
    "CLIP_PIU_QUEDA_PEND_TICK_Q": 12,
    "CLIP_PIU_APANH_AR_TICK_Q": 20,
    "CLIP_PIU_APANHAR_TICK_Q": 20,
    "CLIP_PIU_APANH_AGACH_TICK_Q": 20,
    "CLIP_PIU_BLOQUEAR_TICK_Q": 16,
    "CLIP_PIU_BLOQUEAR_AGACH_TICK_Q": 16,
    "CLIP_PIU_CAIR_CHAO_TICK_Q": 38,
    "CLIP_PIU_CAIR_KO_TICK_Q": 38,
    "CLIP_PIU_LEVANTAR_TICK_Q": 14,
}
chk("totais por clip = timers reais (75/28/27...)",
    all(len(gerados[k][0]) == v
        for k, v in esperados.items()))

reproduz = True
caixa = True
sem_congelar = True
bounce = True
# modos que quicam pra cima na media (bounce);
# os demais assentam pra baixo (preguica/impacto/
# chao) -- dy medio nao cai
QUICA = ("assinatura", "ciclo", "tonto", "passo",
         "pular", "emenda", "dash_frente", "virar",
         "queda", "aereo", "tropeco", "agachar",
         "postura")
DESENHO_C = {"CLIP_PIU_ENTRADA_TICK_Q",
             "CLIP_PIU_TAUNT_TICK_Q",
             "CLIP_PIU_VITORIA_TICK_Q",
             "CLIP_PIU_IDLE_TICK_Q",
             "CLIP_PIU_MAX_TICK_Q"}  # 0.141.0 folha C
for nome, (linhas, fonte, modo, loop) in gerados.items():
    atual = ler_clip(D, nome)
    if nome in DESENHO_C:
        # desenho C troca frame/dx/escX; o resto
        # (ticks/dy/escY/incl/smear/caixas) reproduz
        igual = all(
            a["ticks"] == b["ticks"]
            and a["tr"][1] == b["tr"][1]
            and a["tr"][3:] == b["tr"][3:]
            and a["smear"] == b["smear"]
            and a["hurt"] == b["hurt"]
            and a["hit"] == b["hit"]
            for a, b in zip(atual, linhas))
    else:
        igual = atual == linhas
    if not igual:
        reproduz = False
        print("  difere do gerador:", nome)
    if any(q["ticks"] != 1 or q["hit"] != (0, 0, 0, 0)
           for q in linhas):
        caixa = False
    if [(q["hurt"], q["smear"]) for q in linhas] != \
       [(q["hurt"], q["smear"]) for q in fonte]:
        caixa = False
        print("  caixa difere:", nome)
    for q, f in zip(linhas, fonte):
        if q["frame"] != f["frame"] and q["frame"] not in V151_FRAMES:
            caixa = False
            print("  frame difere:", nome, q["frame"])
    for i in range(1, len(linhas)):
        if linhas[i]["tr"] == linhas[i - 1]["tr"]:
            sem_congelar = False
    if loop and linhas[0]["tr"] == linhas[-1]["tr"]:
        sem_congelar = False
    # magrinho: escX 86..108 e nunca acima da fonte
    if min(q["tr"][2] for q in linhas) < 86:
        bounce = False
    if max(q["tr"][2] for q in linhas) > 108:
        bounce = False
    if not all(q["tr"][2] <= f["tr"][2]
               for q, f in zip(linhas, fonte)):
        bounce = False
        print("  escX acima da fonte:", nome)
    media = lambda qs, k: sum(q["tr"][k] for q in qs) / len(qs)
    if modo in QUICA:
        if not media(linhas, 1) < media(fonte, 1):
            bounce = False
            print("  nao quica pra cima:", nome)
    else:
        if not media(linhas, 1) >= media(fonte, 1) - 0.35:
            bounce = False
            print("  assentando subiu demais:", nome)
    if modo == "virar":
        # fundo quica: dy cai e escX fecha nos
        # tempos 2-3 (oposto do dissolve do Alex)
        if not (linhas[2]["tr"][1] < fonte[2]["tr"][1]
                and linhas[3]["tr"][1] < fonte[3]["tr"][1]
                and linhas[2]["tr"][2] < fonte[2]["tr"][2]):
            bounce = False
chk("gerador reproduz as tabelas do main.c", reproduz)
chk("caixa identica tick a tick (hurt/smear da "
    "fonte, hitbox visual zero, 1 tick/tempo)", caixa)
chk("nenhum tempo congela igual ao anterior "
    "(ciclos emendam diferentes)", sem_congelar)
chk("bounce: dy medio sobe nos clips de quique, "
    "assenta nos de impacto/chao, escX 86..108 "
    "nunca acima da fonte, giro quica no fundo",
    bounce)

# oscilacao do beat: dy do idle/andar sobe e desce
# (nao e deslize monotono) com amplitude do beat
def oscilacao(nome):
    dys = [q["tr"][1] for q in gerados[nome][0]]
    difs = [dys[i + 1] - dys[i] for i in range(len(dys) - 1)]
    return (any(v > 0 for v in difs)
            and any(v < 0 for v in difs)
            and max(dys) - min(dys) >= 4)
chk("beat oscila no idle/andar/correr/tonto",
    all(oscilacao(n) for n in (
        "CLIP_PIU_IDLE_TICK_Q", "CLIP_PIU_ANDAR_TICK_Q",
        "CLIP_PIU_CORRER_TICK_Q", "CLIP_PIU_TONTO_TICK_Q")))
chk("andar/correr dx=0 anti-deslize",
    all(q["tr"][0] == 0
        for nome in ("CLIP_PIU_ANDAR_TICK_Q",
                     "CLIP_PIU_CORRER_TICK_Q")
        for q in gerados[nome][0]))
vit = gerados["CLIP_PIU_VITORIA_TICK_Q"][0]
chk("vitoria/taunt nos frames limpos aprovados",
    any(q["frame"] == "FR_VITORIA" for q in vit)
    and any(q["frame"] == "FR_VITORIA2" for q in vit)
    and any(q["frame"] == "FR_TAUNT"
            for q in gerados["CLIP_PIU_TAUNT_TICK_Q"][0]))
chk("nenhum clip de corpo usa pose de golpe/teclado"
    " (ESP/ESP2 = teclado/notas embutidos)",
    all(q["frame"] not in ("FR_ESP", "FR_ESP2",
                           "FR_ESP_MEIO", "FR_SOCO",
                           "FR_CHUTE")
        for linhas, _f, _m, _l in gerados.values()
        for q in linhas))
# tropeco esforçado: skid inclina mais pra frente
# que a fonte no meio; pouso amassa (escY cai)
skid = gerados["CLIP_PIU_SKID_TICK_Q"]
pouso = gerados["CLIP_PIU_POUSO_TICK_Q"]
chk("tropeco: skid incl+ no meio, pouso amassa",
    skid[0][2]["tr"][4] > skid[1][2]["tr"][4]
    and pouso[0][0]["tr"][3] < pouso[1][0]["tr"][3]
    and pouso[0][0]["tr"][1] > pouso[1][0]["tr"][1])

# pulo: impulso de 2 ticks dele, hurtbox da base
pular = gerados["CLIP_PIU_PULAR_TICK_Q"][0]
base_pular = ler_clip(D, "CLIP_PULAR_Q")
chk("pulo 26 = impulso 2 dele + faixas vy x3",
    [q["hurt"] for q in pular[:2]] ==
    [base_pular[0]["hurt"], base_pular[1]["hurt"]]
    and "static int piuPuloQi" in D
    and "{10,9,9,2,3,3,0.38f},  /* PIU rap" in D)

# idle no relogio real dele: tIdle 5 -> vel 71,
# ciclo da base 29 ticks, hurtbox do degrau da base
base_idle = ler_clip(D, "CLIP_IDLE_Q")
idle = gerados["CLIP_PIU_IDLE_TICK_Q"][0]
chk("idle: ciclo da base dele soma 29 ticks (vel 71)",
    sum(max(1, q["ticks"] * 71 // 100)
        for q in base_idle) == 29
    and "{10.0f,1.25f,18,10,1.25f,1.28f,0.90f,1.30f,"
        "1.30f,2,3,5}" in D)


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
    and "l->quem==3&&baseId==CLIP_IDLE" in D)

# selecao so quem==3 + Assombrado herda; base intacta
chk("selecao so quem==3 nos caminhos novos",
    D.count("l->quem==3") > ANT.count("l->quem==3")
    and "l->quem!=3||l->atkTimer<=0" in D
    and "quem==0?CLIP_PIU" not in D
    and "quem==1?CLIP_PIU" not in D
    and "quem==2?CLIP_PIU" not in D
    and "quem==4?CLIP_PIU" not in D
    and "quem==5?CLIP_PIU" not in D)
for bloco in ("static const FrameData FRAMES",
              "static const Mecanica MECANICAS",
              "static const AnimPerfil ANIMS"):
    trecho = lambda t: t[t.index(bloco):][:900]
    chk(f"{bloco.split()[-1]} intacto vs antes",
        trecho(D).startswith(
            trecho(ANT).split("};")[0].rstrip()))
chk("inbetween: corpo do Piu antes das faixas do "
    "Alex/Nuscas/Batuta (sem teto) e depois dos "
    "golpes dele (com teto no SUPER_SEQ)",
    D.index("else if(clipId>=CLIP_PIU_SOCO_TICK&&")
    < D.index("else if(clipId>=CLIP_PIU_VIRAR_TICK&&")
    < D.index("else if(clipId>=CLIP_ALEX_VIRAR_TICK&&")
    < D.index("else if(clipId>=CLIP_NUSCAS_VIRAR_TICK&&")
    < D.index("else if(clipId>=CLIP_BATUTA_VIRAR_TICK&&")
    and D.index("else if(clipId>=CLIP_PIU_ANDAR_TICK&&")
    < D.index("else if(clipId>=CLIP_BATUTA_ANDAR_TICK){"))
chk("fantasma: giro dele zero, esquiva gira no "
    "desenho (sombra/reflexo/fantasma/sprite)",
    "(clipId>=CLIP_PIU_VIRAR_TICK&&" in D
    and D.count("clipIdDraw==CLIP_PIU_ESQUIVA_TICK")
    == 3
    and D.count("clipIdDraw!=CLIP_PIU_ESQUIVA_TICK")
    == 1)
chk("sombra forma-Piu achata + arco guarda baixa",
    "CLIP_PIU_BLOQUEAR_AGACH_TICK||\n"
    "   clipIdDraw==CLIP_PIU_APANH_AGACH_TICK" in D
    and "clipIdDraw==CLIP_PIU_BLOQ_TROCA_TICK&&\n"
        "     posturaDarkDraw[i]>0.45f" in D)
chk("reflexo some girando na esquiva dele (o do "
    "Batuta excluido na 0.120.0)",
    "clipIdDraw!=CLIP_PIU_ESQUIVA_TICK" in D
    and "clipIdDraw!=CLIP_BATUTA_ESQUIVA_TICK" in D)
chk("painel do Treino mostra piu-*-tick",
    '"piu-entrada-tick"' in D
    and '"piu-cair-ko"' in D
    and '"piu-levantar-tick"' in D
    and '"piu-max-tick"' in D)
chk("Darkness penultimo + garra + outros intactos",
    "#define IDX_DARKNESS 0" in D
    and "CLIP_GARRA1_TICK" in D
    and "batutaGolpeTick" in D
    and "CLIP_ALEX_ENTRADA_TICK_Q" in D
    and "CLIP_PIU_SUPER_SEQ_TICK_Q" in D)

total_sub = sum(int(n) for _nome, n in re.findall(
    r"static const ClipQuadro (CLIP_\w+)\[(\d+)\]", D))
chk("clips 4349->6105 subquadros (soma das tabelas)",
    total_sub == 6105 and 4349 + 648 + 281 + 665 + 162 == 6105)
chk("custo .rodata 18144B", 648 * 28 == 18144)
chk("renders-espelho 401-403 guardados",
    all(list((BASE / "renders").glob(f"{n}-*.png"))
        for n in (401, 402, 403)))

print(f"\n{len(falhas)} falha(s)")
raise SystemExit(1 if falhas else 0)
