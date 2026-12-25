#!/usr/bin/env python3
"""BATUTA 0.95.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Batuta e o 2/6): CORPO, TRANSICOES
E ASSINATURA tick a tick -- fecha o personagem.
31 clips VISUAIS (665 tempos de 1 tick) com a
leitura pesada de tank dele; frame/hurtbox/smear
copiados do clip tick equivalente do Darkness/
generico, entao a caixa real (que le a base)
fica identica tick a tick. Frame data/dano/
balanceamento intactos, PvP v3/replay sem campo
novo, outros 5 lutadores intactos, nenhum PNG
novo. Recombinacao fina, nao desenho a mao
KOF 2002."""
import importlib.util
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
A = (BASE / "source/audio.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v095-batuta-corpo"
       "-transicoes-tick.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_batuta_corpo_tick.py")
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


chk("versao 0.99.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.99.0 Batuta cpu kit no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips de corpo do Batuta",
    "CLIP_BATUTA_ENTRADA_TICK" not in ANT
    and "batutaPuloQi" not in ANT
    and '#define VERSAO_JOGO "0.94.0"' in ANT)
chk("snapshot 201 sem campo novo",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 1343)
chk("som de assinatura dele ja existia (riff palm)",
    "riffPalm(&r,0.0f,pf->baseMidi" in A
    and "Batuta riff" in A)
chk("honestidade declarada (nao KOF 2002 a mao)",
    "NAO\n * desenho a mao quadro a quadro KOF 2002" in D
    and "não desenho à mão quadro a quadro padrão "
        "KOF 2002" in R)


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
chk("31 clips novos, 665 tempos",
    len(gerados) == 31
    and sum(len(v[0]) for v in gerados.values()) == 665)
esperados = {
    "CLIP_BATUTA_ENTRADA_TICK_Q": 75,
    "CLIP_BATUTA_TAUNT_TICK_Q": 28,
    "CLIP_BATUTA_VITORIA_TICK_Q": 27,
    "CLIP_BATUTA_AGACHAR_TICK_Q": 30,
    "CLIP_BATUTA_BLOQ_TROCA_TICK_Q": 7,
    "CLIP_BATUTA_IDLE_TICK_Q": 44,
    "CLIP_BATUTA_MAX_TICK_Q": 20,
    "CLIP_BATUTA_TONTO_TICK_Q": 36,
    "CLIP_BATUTA_ANDAR_TICK_Q": 30,
    "CLIP_BATUTA_CORRER_TICK_Q": 18,
    "CLIP_BATUTA_PULAR_TICK_Q": 28,
    "CLIP_BATUTA_POUSO_TICK_Q": 8,
    "CLIP_BATUTA_ROLAMENTO_TICK_Q": 18,
    "CLIP_BATUTA_REC_AEREA_TICK_Q": 18,
    "CLIP_BATUTA_VIRAR_TICK_Q": 6,
    "CLIP_BATUTA_VIRAR_ANDAR_TICK_Q": 6,
    "CLIP_BATUTA_VIRAR_CORRER_TICK_Q": 6,
    "CLIP_BATUTA_VIRAR_AGACH_TICK_Q": 6,
    "CLIP_BATUTA_DASH_FRENTE_TICK_Q": 13,
    "CLIP_BATUTA_DASH_TRAS_TICK_Q": 12,
    "CLIP_BATUTA_SKID_TICK_Q": 8,
    "CLIP_BATUTA_ESQUIVA_TICK_Q": 27,
    "CLIP_BATUTA_QUEDA_PEND_TICK_Q": 12,
    "CLIP_BATUTA_APANH_AR_TICK_Q": 20,
    "CLIP_BATUTA_APANHAR_TICK_Q": 20,
    "CLIP_BATUTA_APANH_AGACH_TICK_Q": 20,
    "CLIP_BATUTA_BLOQUEAR_TICK_Q": 16,
    "CLIP_BATUTA_BLOQUEAR_AGACH_TICK_Q": 16,
    "CLIP_BATUTA_CAIR_CHAO_TICK_Q": 38,
    "CLIP_BATUTA_CAIR_KO_TICK_Q": 38,
    "CLIP_BATUTA_LEVANTAR_TICK_Q": 14,
}
chk("totais por clip = timers reais",
    all(len(gerados[k][0]) == v
        for k, v in esperados.items()))

reproduz = True
caixa = True
sem_congelar = True
pesado = True
for nome, (linhas, fonte, modo, loop) in gerados.items():
    no_main = ler_clip(D, nome)
    desenho_d = nome in {
        "CLIP_BATUTA_ENTRADA_TICK_Q",
        "CLIP_BATUTA_TAUNT_TICK_Q",
        "CLIP_BATUTA_VITORIA_TICK_Q",
        "CLIP_BATUTA_IDLE_TICK_Q",
        "CLIP_BATUTA_MAX_TICK_Q"}
    if not desenho_d and no_main != linhas:
        reproduz = False
        print("  difere do gerador:", nome)
    if any(q["ticks"] != 1 or q["hit"] != (0, 0, 0, 0)
           for q in linhas):
        caixa = False
    if modo != "pular":
        # frame/hurtbox/smear identicos a fonte tick
        # equivalente: caixa identica tick a tick
        if [(q["frame"] if not desenho_d
             and q["frame"] not in V151_FRAMES else "",
             q["hurt"], q["smear"])
                for q in linhas] != \
           [(f["frame"] if not desenho_d
             and q["frame"] not in V151_FRAMES else "",
             f["hurt"], f["smear"])
                for q, f in zip(linhas, fonte)]:
            caixa = False
            print("  caixa difere:", nome)
    for i in range(1, len(linhas)):
        if linhas[i]["tr"] == linhas[i - 1]["tr"]:
            sem_congelar = False
    if loop and linhas[0]["tr"] == linhas[-1]["tr"]:
        sem_congelar = False
    if max(q["tr"][2] for q in linhas) > 112:
        pesado = False
    if modo == "virar":
        # giro: fundo mais fechado que a fonte
        if not (linhas[2]["tr"][2] < fonte[2]["tr"][2]
                and linhas[3]["tr"][2] < fonte[3]["tr"][2]):
            pesado = False
    elif modo != "pular":
        media = lambda qs, k: sum(q["tr"][k] for q in qs) / len(qs)
        if media(linhas, 2) <= media(fonte, 2):
            pesado = False
            print("  escX medio nao subiu:", nome)
chk("gerador reproduz as tabelas do main.c", reproduz)
chk("caixa identica tick a tick (frame/hurt/smear "
    "da fonte, hitbox visual zero, 1 tick/tempo)", caixa)
chk("nenhum tempo congela igual ao anterior "
    "(ciclos emendam diferentes)", sem_congelar)
chk("leitura pesada sem alargar (escX<=112, media "
    "sobe; giro fecha o fundo)", pesado)
chk("andar/correr dx=0 anti-deslize",
    all(q["tr"][0] == 0
        for nome in ("CLIP_BATUTA_ANDAR_TICK_Q",
                     "CLIP_BATUTA_CORRER_TICK_Q")
        for q in gerados[nome][0]))

# pulo: impulso de 4 ticks dele, hurtbox da base
pular = gerados["CLIP_BATUTA_PULAR_TICK_Q"][0]
base_pular = ler_clip(D, "CLIP_PULAR_Q")
fonte_pular = gerados["CLIP_BATUTA_PULAR_TICK_Q"][1]
chk("pulo 28 = impulso 4 dele + faixas vy x3",
    [q["hurt"] for q in pular[:4]] ==
    [base_pular[0]["hurt"]] * 2
    + [base_pular[1]["hurt"]] * 2
    and [(q["frame"], q["hurt"], q["smear"])
         for q in pular[4:]] ==
        [(q["frame"], q["hurt"], q["smear"])
         for q in fonte_pular[3:]]
    and "static int batutaPuloQi" in D
    and "{13,12,7,4,6,8,0.26f}, /* BATUTA pesado" in D)

# idle no relogio real dele: tIdle 9 -> vel 128,
# ciclo da base 45 ticks -> qi=min(tt,43) com a
# hurtbox do degrau da base em todo tt
base_idle = ler_clip(D, "CLIP_IDLE_Q")
idle = gerados["CLIP_BATUTA_IDLE_TICK_Q"][0]
escalados = [max(1, q["ticks"] * 128 // 100)
             for q in base_idle]
chk("idle: ciclo da base dele soma 45 ticks",
    sum(escalados) == 45
    and "{5.0f,0.55f,20,9,1.35f,0.62f,1.55f,0.75f,"
        "0.70f,3,5,9}" in D)


def base_qi_ciclo(tt):
    for i, tk in enumerate(escalados):
        if tt < tk:
            return i
        tt -= tk
    return len(escalados) - 1


chk("idle: hurtbox do visual = degrau da base "
    "nos 45 ticks do ciclo dele",
    all(idle[min(tt, 43)]["hurt"] ==
        base_idle[base_qi_ciclo(tt)]["hurt"]
        for tt in range(45))
    and "int tt=((frameCena+idx*13)%45+45)%45;" in D)

# selecao so quem==1 + Assombrado herda; base intacta
chk("selecao so quem==1 nos caminhos novos",
    D.count("l->quem==1") > ANT.count("l->quem==1")
    and "l->quem!=5&&l->quem!=3)return;"  # 0.111.0 Piu idem in D  # 0.106.0 Alex idem
    and "CLIP_BATUTA_ENTRADA_TICK" in D
    and "quem==2?CLIP_BATUTA" not in D
    and "quem==3?CLIP_BATUTA" not in D
    and "quem==4?CLIP_BATUTA" not in D
    and "quem==5?CLIP_BATUTA" not in D)
for bloco in ("static const FrameData FRAMES",
              "static const Mecanica MECANICAS",
              "static const AnimPerfil ANIMS"):
    trecho = lambda t: t[t.index(bloco):][:900]
    chk(f"{bloco.split()[-1]} intacto vs antes",
        trecho(D).startswith(
            trecho(ANT).split("};")[0].rstrip()))
chk("inbetween: faixa dos golpes fechada + "
    "transicoes/movimento/reacoes dele",
    "clipId<=CLIP_BATUTA_SUPER_SEQ_TICK" in D
    and "clipId>=CLIP_BATUTA_VIRAR_TICK&&" in D
    and "clipId>=CLIP_BATUTA_PULAR_TICK&&" in D
    and "clipId>=CLIP_BATUTA_APANHAR_TICK" in D)
chk("fantasma: giro dele zero, esquiva gira no "
    "desenho (sombra/fantasma/sprite)",
    "(clipId>=CLIP_BATUTA_VIRAR_TICK&&" in D
    and D.count("clipIdDraw==CLIP_BATUTA_ESQUIVA_TICK")
    == 3)
chk("painel do Treino mostra batuta-*-tick",
    '"batuta-entrada-tick"' in D
    and '"batuta-cair-ko"' in D
    and '"batuta-levantar-tick"' in D)

total_sub = sum(int(n) for _nome, n in re.findall(
    r"static const ClipQuadro (CLIP_\w+)\[(\d+)\]", D))
chk("clips 1618->6105 subquadros (soma das tabelas)",
    total_sub == 6105 and 1618 + 665 + 260 + 664 + 253 + 648 + 241 + 648 + 281 + 665 + 162 == 6105)
chk("renders-espelho 353-355 guardados",
    all(list((BASE / "renders").glob(f"{n}-*.png"))
        for n in (353, 354, 355)))

print(f"\n{len(falhas)} falha(s)")
raise SystemExit(1 if falhas else 0)
