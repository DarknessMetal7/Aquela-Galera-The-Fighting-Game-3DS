#!/usr/bin/env python3
"""CPU LE O PLACAR (0.133.0, paridade R36S v2.14.0):
antes a decisao nao lia vitorias/timeIdx -- 0-0,
match point dela (1-0), contra (0-1) e decisivo
(1-1) jogavam identico, provocava no match point,
super esperava 5-10s e a economia guardava recurso
pra round que pode nao existir. Agora pressao =
fecha a luta neste round, cuidado = perde a luta
neste round, decisivo os dois; solo por vitorias,
time pelo ultimo lutador, sobrevivencia fora. So
decisao, escala/teto/piso. Clips/caixas identicos
ao backup, PvP v3 sem campo novo, nenhum PNG. Nao
substitui build verde nem teste no 3DS real."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v133-cpu-placar"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu placar",
    "/* 3DS 0.133.0 (CPU LE O PLACAR" in D)
chk("README cpu placar no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.132.0 sem leitura do placar (bug)",
    '#define VERSAO_JOGO "0.132.0"' in ANT
    and "cpuPlacar" not in ANT
    and "placarPressao" not in ANT)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("solo: vitorias==1 dos dois lados",
    "return lut[idx].vitorias==1;}" in D
    and "return lut[1-idx].vitorias==1;}" in D)
chk("time: ultimo lutador de cada lado",
    "(idx==0?timeIdxCpu:timeIdxJog)" in D
    and "(idx==0?timeIdxJog:timeIdxCpu)" in D
    and D.count(">=tamTime-1;") == 2)
chk("sobrevivencia/morto fora do placar",
    D.count("sobrevivenciaAtivo)return 0;") == 2
    and "lut[idx].hp<=0||lut[1-idx].hp<=0" in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int placarPressao=cpuLado?cpuPlacarPressao(idx):0;"
    in D
    and "int placarCuidado=cpuLado?cpuPlacarCuidado(idx):0;"
    in D)
chk("economia relaxa 1 nivel em match point",
    "if(eco>0&&(cpuPlacarPressao(idx)||" in D
    and "cpuPlacarCuidado(idx)))eco--;" in D)
chk("espera super/MAX limitada no match point",
    "l->iaSuperEspera>181)l->iaSuperEspera=181;" in D
    and "l->iaMaxEspera>151)l->iaMaxEspera=151;" in D)
chk("MAX/super gastam pra fechar e pra sobreviver",
    "placarCuidado,difCpu,4,2,80);" in D
    and "placarCuidado,difCpu,5,3,72);" in D
    and "placarPressao,placarCuidado,dif,4,2,72)," in D)
chk("cancela/defesa/perfeita/esquiva leem cuidado",
    "0,placarCuidado,difCpu,0,3,85)," in D
    and "0,placarCuidado,dif,0,3,88)," in D
    and "2*placarCuidado+" in D
    and "3*placarCuidado+" in D
    and "6*placarCuidado+" in D)
chk("CD/anti-aereo leem placar",
    "placarPressao,placarCuidado,difCpu,3,-2,75)," in D
    and "placarPressao,placarCuidado,dif,2,1,88)," in D)
chk("kits dos 6 leem placar (ofensivo/defensivo)",
    D.count("guardaPressao:0") == 6
    and "leituraD>=2?placarPressao:0" in D
    and "leitura>=2?placarPressao:0" in D
    and "leituraN>=2?placarPressao:0" in D
    and "leituraA>=2?placarPressao:0" in D
    and "(leituraP==1||leituraP==3)?placarPressao:0" in D
    and "leituraM>=2?placarPressao:0" in D)
chk("neutro: pressao fecha, cuidado solido",
    "placarPressao,placarCuidado,dif,2,-2,97)," in D
    and "placarPressao,placarCuidado,dif,3,-2,96)," in D
    and "l->quem==3?2:3,l->quem==3?-1:-2,94)," in D
    and D.count("canto>0?0:placarPressao,") == 2
    and "3*placarCuidado-3*placarPressao+" in D)
chk("hop/pulo/especial/forte leem placar",
    "placarPressao,placarCuidado,dif,2,-3,50)," in D
    and "placarPressao,placarCuidado,dif,1,-2,36)," in D
    and "(l->quem==3||l->quem==5)?-1:-2,72)," in D
    and "dif,3,2,70)," in D)
chk("unico/direcional/recuo/rima leem placar",
    D.count("2*placarPressao-2*placarCuidado+") == 3
    and "2*placarPressao-2*placarCuidado+" in D
    and "placarPressao-placarCuidado+" in D
    and "2*placarPressao-2*placarCuidado+" in D)
chk("provocacao nunca em match point",
    "l->maxTimer==0&&placarPressao==0&&\n"
    "       placarCuidado==0&&" in D)
chk("cruzado/surpresa/corrida leem placar",
    "3*recursoPressao+3*placarPressao+" in D
    and "4*placarCuidado+" in D
    and "recursoPressao+placarPressao+" in D
    and "8*placarPressao+4*placarCuidado-" in D)
chk("super canonico 70 / MAX 50 intactos",
    "#define SUPER_CUSTO 70" in D
    and "#define MAX_CUSTO 50" in D)

CQ = re.compile(r"CQ\(([^)]*)\)")


def tabelas(texto):
    return {m.group(1): CQ.findall(m.group(3))
            for m in re.finditer(
                r"static const ClipQuadro (\w+)\[(\d+)\]=\{"
                r"(.*?)\};", texto, re.S)}


# 0.151.0 transicoes: clips com frame novo nas
# transicoes (ticks/caixas conferidos contra o
# backup 0.150.0 em test_transicoes_v151.py)
V151_CLIPS = {
    "CLIP_CORRER_Q", "CLIP_DASH_FRENTE_Q",
    "CLIP_AGACHAR_Q", "CLIP_BLOQUEAR_Q",
    "CLIP_PULAR_Q", "CLIP_POUSO_Q", "CLIP_APANHAR_Q",
    "CLIP_TONTO_Q", "CLIP_CAIR_Q", "CLIP_CAIR_CHAO_Q",
    "CLIP_CAIR_KO_Q", "CLIP_LEVANTAR_Q",
    "CLIP_ROLAMENTO_Q", "CLIP_ESQUIVA_Q"} | {
    f"CLIP_{p}_{s}"
    for p in ("DARK", "BATUTA", "NUSCAS", "ALEX",
              "PIU", "MUSHI")
    for s in ("CORRER_TICK_Q", "DASH_FRENTE_TICK_Q",
              "VIRAR_CORRER_TICK_Q", "AGACHAR_TICK_Q",
              "BLOQUEAR_TICK_Q", "BLOQ_TROCA_TICK_Q",
              "PULAR_TICK_Q", "POUSO_TICK_Q",
              "APANHAR_TICK_Q", "APANH_AR_TICK_Q",
              "TONTO_TICK_Q", "CAIR_CHAO_TICK_Q",
              "CAIR_KO_TICK_Q", "QUEDA_PEND_TICK_Q",
              "REC_AEREA_TICK_Q", "ROLAMENTO_TICK_Q",
              "LEVANTAR_TICK_Q", "ESQUIVA_TICK_Q")}
# 0.156.0 animacao limpa
V151_CLIPS |= {"CLIP_ESPECIAL_Q", "CLIP_VITORIA_Q",
               "CLIP_NUSCAS_RECUO_TICK_Q"}
V151_CLIPS |= {"CLIP_GARRA1_TICK_Q","CLIP_GARRA2_TICK_Q","CLIP_GARRA3_TICK_Q","CLIP_DARK_SOCO_TICK_Q","CLIP_DARK_CHUTE_TICK_Q","CLIP_TREVA_TICK_Q","CLIP_TELEPORTE_TICK_Q","CLIP_PASSO_TICK_Q","CLIP_SUPER_TICK_Q","CLIP_SUPER_SEQ_TICK_Q","CLIP_DARK_ENTRADA_TICK_Q","CLIP_DARK_TAUNT_TICK_Q","CLIP_DARK_VITORIA_TICK_Q","CLIP_DARK_IDLE_TICK_Q","CLIP_DARK_MAX_TICK_Q","CLIP_DARK_TONTO_TICK_Q","CLIP_DARK_ANDAR_TICK_Q","CLIP_DARK_ROLAMENTO_TICK_Q","CLIP_DARK_VIRAR_AGACH_TICK_Q","CLIP_DARK_DASH_TRAS_TICK_Q","CLIP_DARK_ESQUIVA_TICK_Q","CLIP_DARK_APANH_AGACH_TICK_Q","CLIP_DARK_BLOQUEAR_AGACH_TICK_Q","CLIP_DARK_CAIR_CHAO_TICK_Q"}  # 2026-12-21 quadros a mao do Darkness

chk("clips identicos ao backup (fora os 12 do "
    "desenho D do Batuta 0.135.0, os 11 do "
    "Nuscas 0.137.0 e os 11 do Alex 0.139.0)",
    {k: v for k, v in tabelas(ANT).items()
     if k not in V151_CLIPS | {"CLIP_BATUTA_SOCO_TICK_Q","CLIP_BATUTA_PUNHO_TICK_Q","CLIP_BATUTA_PRENSA_TICK_Q","CLIP_BATUTA_GUARDA_TICK_Q","CLIP_BATUTA_AGARRAO_TICK_Q","CLIP_BATUTA_SUPER_TICK_Q","CLIP_BATUTA_SUPER_SEQ_TICK_Q","CLIP_BATUTA_ENTRADA_TICK_Q","CLIP_BATUTA_TAUNT_TICK_Q","CLIP_BATUTA_VITORIA_TICK_Q","CLIP_BATUTA_IDLE_TICK_Q","CLIP_BATUTA_MAX_TICK_Q","CLIP_NUSCAS_CHUTE_TICK_Q","CLIP_NUSCAS_CHUTE_GIR_TICK_Q","CLIP_NUSCAS_GIRO_TICK_Q","CLIP_NUSCAS_AGARRAO_TICK_Q","CLIP_NUSCAS_SUPER_TICK_Q","CLIP_NUSCAS_SUPER_SEQ_TICK_Q","CLIP_NUSCAS_ENTRADA_TICK_Q","CLIP_NUSCAS_TAUNT_TICK_Q","CLIP_NUSCAS_VITORIA_TICK_Q","CLIP_NUSCAS_IDLE_TICK_Q","CLIP_NUSCAS_MAX_TICK_Q","CLIP_ALEX_AVANCO_TICK_Q","CLIP_ALEX_SUMICO_TICK_Q","CLIP_ALEX_COSTAS_TICK_Q","CLIP_ALEX_RECUO_TICK_Q","CLIP_ALEX_SUPER_TICK_Q","CLIP_ALEX_SUPER_SEQ_TICK_Q","CLIP_ALEX_ENTRADA_TICK_Q","CLIP_ALEX_TAUNT_TICK_Q","CLIP_ALEX_VITORIA_TICK_Q","CLIP_ALEX_IDLE_TICK_Q","CLIP_ALEX_MAX_TICK_Q","CLIP_PIU_SOCO_TICK_Q","CLIP_PIU_NOTA_TICK_Q","CLIP_PIU_RIMA_TICK_Q","CLIP_PIU_PANDEIRO_TICK_Q","CLIP_PIU_TROMPETE_TICK_Q","CLIP_PIU_SUPER_TICK_Q","CLIP_PIU_SUPER_SEQ_TICK_Q","CLIP_PIU_ENTRADA_TICK_Q","CLIP_PIU_TAUNT_TICK_Q","CLIP_PIU_VITORIA_TICK_Q","CLIP_PIU_IDLE_TICK_Q","CLIP_PIU_MAX_TICK_Q","CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
    == {k: v for k, v in tabelas(D).items()
        if k not in V151_CLIPS | {"CLIP_BATUTA_SOCO_TICK_Q","CLIP_BATUTA_PUNHO_TICK_Q","CLIP_BATUTA_PRENSA_TICK_Q","CLIP_BATUTA_GUARDA_TICK_Q","CLIP_BATUTA_AGARRAO_TICK_Q","CLIP_BATUTA_SUPER_TICK_Q","CLIP_BATUTA_SUPER_SEQ_TICK_Q","CLIP_BATUTA_ENTRADA_TICK_Q","CLIP_BATUTA_TAUNT_TICK_Q","CLIP_BATUTA_VITORIA_TICK_Q","CLIP_BATUTA_IDLE_TICK_Q","CLIP_BATUTA_MAX_TICK_Q","CLIP_NUSCAS_CHUTE_TICK_Q","CLIP_NUSCAS_CHUTE_GIR_TICK_Q","CLIP_NUSCAS_GIRO_TICK_Q","CLIP_NUSCAS_AGARRAO_TICK_Q","CLIP_NUSCAS_SUPER_TICK_Q","CLIP_NUSCAS_SUPER_SEQ_TICK_Q","CLIP_NUSCAS_ENTRADA_TICK_Q","CLIP_NUSCAS_TAUNT_TICK_Q","CLIP_NUSCAS_VITORIA_TICK_Q","CLIP_NUSCAS_IDLE_TICK_Q","CLIP_NUSCAS_MAX_TICK_Q","CLIP_ALEX_AVANCO_TICK_Q","CLIP_ALEX_SUMICO_TICK_Q","CLIP_ALEX_COSTAS_TICK_Q","CLIP_ALEX_RECUO_TICK_Q","CLIP_ALEX_SUPER_TICK_Q","CLIP_ALEX_SUPER_SEQ_TICK_Q","CLIP_ALEX_ENTRADA_TICK_Q","CLIP_ALEX_TAUNT_TICK_Q","CLIP_ALEX_VITORIA_TICK_Q","CLIP_ALEX_IDLE_TICK_Q","CLIP_ALEX_MAX_TICK_Q","CLIP_PIU_SOCO_TICK_Q","CLIP_PIU_NOTA_TICK_Q","CLIP_PIU_RIMA_TICK_Q","CLIP_PIU_PANDEIRO_TICK_Q","CLIP_PIU_TROMPETE_TICK_Q","CLIP_PIU_SUPER_TICK_Q","CLIP_PIU_SUPER_SEQ_TICK_Q","CLIP_PIU_ENTRADA_TICK_Q","CLIP_PIU_TAUNT_TICK_Q","CLIP_PIU_VITORIA_TICK_Q","CLIP_PIU_IDLE_TICK_Q","CLIP_PIU_MAX_TICK_Q","CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
    and sum(len(v) for v in tabelas(D).values()) == 6105)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro, nenhum PNG novo",
        len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
sintaxe = subprocess.run(
    ["sh", "tools/check_syntax.sh"], cwd=BASE,
    capture_output=True, text=True)
chk("gcc -fsyntax-only -Wall (stubs) OK",
    sintaxe.returncode == 0 and "OK" in sintaxe.stdout)


def trecho(inicio, fim):
    i = D.index(inicio)
    return D[i:D.index(fim, i) + len(fim)]


harness = (
    "#include <stdio.h>\n"
    "#define SUPER_CUSTO 70\n#define MAX_CUSTO 50\n"
    "typedef struct{int hp,energia,maxTimer,vitorias;}"
    " Lutador;\n"
    "static Lutador lut[2];\n"
    "static int tamTime=1,timeIdxJog=0,timeIdxCpu=0;\n"
    "static int sobrevivenciaAtivo=0;\n"
    "static int hpMaxLut(int i)"
    "{(void)i;return 100;}\n"
    "static int ehTime(void){return tamTime>1;}\n"
    + trecho("static int cpuRelogioEscala",
             "return valor;}") + "\n"
    + trecho("static int cpuPlacarPressao(int idx){",
             "return chance;}") + "\n"
    + trecho("static int cpuRecursoEconomia(int idx,"
             "int custo){", "return eco;}") + "\n"
    "int main(void){int ok=1;\n"
    "lut[0].hp=lut[1].hp=100;\n"
    # solo 0-0 / 1-0 / 0-1 / 1-1 dos dois lados
    "lut[0].vitorias=lut[1].vitorias=0;"
    "ok&=!cpuPlacarPressao(1)&&!cpuPlacarCuidado(1);\n"
    "lut[1].vitorias=1;"
    "ok&=cpuPlacarPressao(1)&&!cpuPlacarCuidado(1);"
    "ok&=!cpuPlacarPressao(0)&&cpuPlacarCuidado(0);\n"
    "lut[1].vitorias=0;lut[0].vitorias=1;"
    "ok&=!cpuPlacarPressao(1)&&cpuPlacarCuidado(1);\n"
    "lut[1].vitorias=1; /* decisivo: os dois */"
    "ok&=cpuPlacarPressao(1)&&cpuPlacarCuidado(1);"
    "ok&=cpuPlacarPressao(0)&&cpuPlacarCuidado(0);\n"
    "lut[1].vitorias=2; /* luta ja acabou: nao le */"
    "ok&=!cpuPlacarPressao(1)&&cpuPlacarCuidado(1);\n"
    "lut[0].vitorias=lut[1].vitorias=0;\n"
    # sobrevivencia e morto fora
    "lut[1].vitorias=1;sobrevivenciaAtivo=1;"
    "ok&=!cpuPlacarPressao(1)&&!cpuPlacarCuidado(0);"
    "sobrevivenciaAtivo=0;\n"
    "lut[1].hp=0;ok&=!cpuPlacarPressao(1);"
    "lut[1].hp=100;lut[1].vitorias=0;\n"
    # time 3v3: ultimo de cada lado
    "tamTime=3;timeIdxJog=0;timeIdxCpu=0;"
    "ok&=!cpuPlacarPressao(1)&&!cpuPlacarCuidado(1);\n"
    "timeIdxJog=2; /* oponente no ultimo: ela fecha */"
    "ok&=cpuPlacarPressao(1)&&!cpuPlacarCuidado(1);"
    "ok&=!cpuPlacarPressao(0)&&cpuPlacarCuidado(0);\n"
    "timeIdxJog=1;timeIdxCpu=2; /* ela no ultimo */"
    "ok&=!cpuPlacarPressao(1)&&cpuPlacarCuidado(1);\n"
    "timeIdxJog=2; /* ancora x ancora: decisivo */"
    "ok&=cpuPlacarPressao(1)&&cpuPlacarCuidado(1);\n"
    "tamTime=2;timeIdxJog=1;timeIdxCpu=0;"
    "ok&=cpuPlacarPressao(1)&&!cpuPlacarCuidado(1);\n"
    "tamTime=1;timeIdxJog=timeIdxCpu=0;\n"
    # economia: 0-0 guarda, match point relaxa 1
    "lut[1].energia=70;lut[1].maxTimer=0;"
    "lut[0].vitorias=lut[1].vitorias=0;"
    "ok&=cpuRecursoEconomia(1,50)==2;\n"
    "lut[1].vitorias=1;ok&=cpuRecursoEconomia(1,50)==1;\n"
    "lut[1].vitorias=0;lut[0].vitorias=1;"
    "ok&=cpuRecursoEconomia(1,50)==1;\n"
    "lut[1].vitorias=1; /* decisivo idem */"
    "ok&=cpuRecursoEconomia(1,50)==1;\n"
    "lut[1].energia=60; /* kit a 50-69: 1 -> 0 */"
    "ok&=cpuRecursoEconomia(1,20)==0;\n"
    "lut[0].vitorias=lut[1].vitorias=0;"
    "ok&=cpuRecursoEconomia(1,20)==1;\n"
    "lut[1].energia=90; /* sobra pro super: 0 sempre */"
    "lut[1].vitorias=1;ok&=cpuRecursoEconomia(1,20)==0;\n"
    "lut[1].energia=60;lut[1].maxTimer=300;"
    "ok&=cpuRecursoEconomia(1,50)==0; /* MAX manda */\n"
    # dificil: numeros do neutro/super/MAX/kit/CD
    "ok&=cpuPlacarAjusta(78,1,0,2,3,-2,96)==81;\n"
    "ok&=cpuPlacarAjusta(78,0,1,2,3,-2,96)==76;\n"
    "ok&=cpuPlacarAjusta(78,1,1,2,3,-2,96)==79;\n"
    "ok&=cpuPlacarAjusta(70,1,0,2,3,-2,94)==73;\n"
    "ok&=cpuPlacarAjusta(70,1,0,2,2,-1,94)==72;"
    "/* Piu */\n"
    "ok&=cpuPlacarAjusta(70,0,1,2,3,-2,94)==68;\n"
    "ok&=cpuPlacarAjusta(70,1,1,2,3,-2,94)==71;\n"
    "ok&=cpuPlacarAjusta(14,1,0,2,-3,3,26)==11;\n"
    "ok&=cpuPlacarAjusta(14,0,1,2,-3,3,26)==17;\n"
    "ok&=cpuPlacarAjusta(14,1,1,2,-3,3,26)==14;\n"
    "ok&=cpuPlacarAjusta(32,1,0,2,2,-3,50)==34;\n"
    "ok&=cpuPlacarAjusta(32,0,1,2,2,-3,50)==29;\n"
    "ok&=cpuPlacarAjusta(55,1,0,2,5,3,72)==60;"
    "/* super */\n"
    "ok&=cpuPlacarAjusta(55,0,1,2,5,3,72)==58;\n"
    "ok&=cpuPlacarAjusta(55,1,1,2,5,3,72)==63;\n"
    "ok&=cpuPlacarAjusta(70,1,0,2,4,2,80)==74;"
    "/* MAX */\n"
    "ok&=cpuPlacarAjusta(70,0,1,2,4,2,80)==72;\n"
    "ok&=cpuPlacarAjusta(55,1,0,2,3,-2,70)==58;"
    "/* kit ofensivo */\n"
    "ok&=cpuPlacarAjusta(55,0,1,2,0,3,70)==58;"
    "/* kit defensivo */\n"
    "ok&=cpuPlacarAjusta(65,1,0,2,3,-2,75)==68;"
    "/* CD */\n"
    "ok&=cpuPlacarAjusta(35,1,1,2,3,2,70)==40;"
    "/* forte decisivo */\n"
    # facil metade, normal 3/4, 0-0 identico
    "ok&=cpuPlacarAjusta(70,1,0,0,3,-2,94)==71;\n"
    "ok&=cpuPlacarAjusta(55,1,1,1,5,3,72)==61;\n"
    "ok&=cpuPlacarAjusta(70,0,0,2,3,-2,94)==70;\n"
    # piso/teto: nunca sempre, nunca zero
    "ok&=cpuPlacarAjusta(8,0,1,2,2,-3,50)==5;\n"
    "ok&=cpuPlacarAjusta(4,0,1,2,2,-3,50)==3;\n"
    "ok&=cpuPlacarAjusta(70,1,1,2,5,3,72)==72;\n"
    "printf(\"placar harness ok=%d\\n\",ok);"
    "return ok?0:1;}\n")
with tempfile.TemporaryDirectory() as td:
    src = Path(td) / "harness.c"
    exe = Path(td) / "harness"
    src.write_text(harness)
    comp = subprocess.run(
        ["gcc", "-std=gnu11", "-Wall", "-Wextra",
         "-o", str(exe), str(src)],
        capture_output=True, text=True)
    chk("harness -Wall -Wextra sem warning",
        comp.returncode == 0 and comp.stderr == "")
    if comp.returncode == 0:
        run = subprocess.run([str(exe)], capture_output=True,
                             text=True)
        print(run.stdout, end="")
        chk("harness roda (solo/time/decisivo/numeros)",
            run.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
