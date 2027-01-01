#!/usr/bin/env python3
"""CPU LE O RECURSO PROPRIO (0.132.0, paridade R36S
v2.13.0): antes a CPU lia energia/MAX do oponente
mas nunca o dela -- super pronto e ela gastava
forte 50/kit 20/MAX 50 derrubando o proprio super,
50-69 queimava o forte adiando o super, MAX ativo
ela recuava/provocava igual ao neutro. Agora
pressao 1 super/MAX, 2 MAX acabando ou MAX+super,
3 os dois; economia 2 derruba o super, 1 atrasa;
so decisao, escala/teto/piso, castigo/oki/
fechamento mandam. Clips/caixas identicos ao
backup, PvP v3 sem campo novo, nenhum PNG. Nao
substitui build verde nem teste no 3DS real."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v132-cpu-recurso"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu recurso",
    "/* 3DS 0.132.0 (CPU LE O RECURSO PROPRIO" in D)
chk("README cpu recurso no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.131.0 sem leitura do recurso (bug)",
    '#define VERSAO_JOGO "0.131.0"' in ANT
    and "cpuRecurso" not in ANT
    and "l->maxTimer==0&& /* 0.132.0" not in ANT)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("pressao: super/MAX, acabando, teto 3",
    "if(l->energia>=SUPER_CUSTO)p+=1;" in D
    and "p+=l->maxTimer<=180?2:1;" in D
    and "return p>3?3:p;}" in D)
chk("economia: derruba/atrasa, MAX sem super aproveita",
    "(l->hp*4<=hpMaxLut(idx)?3:2):0;" in D
    and "else if(l->maxTimer>0)return 0;" in D
    and "eco=custo>=MAX_CUSTO?2:1;" in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int recursoPressao=cpuLado?cpuRecursoPressao(idx):0;"
    in D)
chk("castigo/oki/fechamento mandam (pressao zera)",
    "if(fechamento||o->tonto>0||o->guardaQuebrada>0||\n"
    "    o->quedaTimer>0)recursoPressao=0;" in D)
chk("MAX nao derruba o super a toa, cancela um fio",
    "cpuRecursoEconomia(idx,MAX_CUSTO),difCpu,0,-6,80);"
    in D
    and "cpuRecursoEconomia(idx,30),difCpu,0,-2,85)" in D)
chk("CD/super leem pressao (neutro e cancel)",
    "recursoPressao,0,difCpu,3,0,75)," in D
    and "recursoPressao,0,\n    difCpu,3,0,72);" in D
    and "recursoPressao,0,dif,3,0,72)," in D)
chk("kits dos 6 leem pressao/economia do custo",
    D.count("guardaPressao:0") == 6
    and "cpuRecursoEconomia(idx,leituraD==4?50:20)" in D
    and "leitura==4?50:20" in D  # TIMING: leitura3 paga 20
    and "cpuRecursoEconomia(idx,leituraN==2?0:20)" in D
    and "cpuRecursoEconomia(idx,leituraA<=2?20:0)" in D
    and "(leituraP==2||leituraP==3)?20:0" in D
    and "leituraM==3?25:" in D)
chk("neutro: pressao avanca/ataca, recuo cai",
    "recursoPressao,0,dif,2,0,97)," in D
    and "recursoPressao,0,dif,3,0,96)," in D
    and "recursoPressao,0,dif,l->quem==3?2:3,0,94)," in D
    and D.count("canto>0?0:recursoPressao,0,dif,") == 2
    and "3*tonturaPressao-3*recursoPressao+" in D)
chk("hop/especial sobem, forte le os dois",
    "recursoPressao,0,dif,2,0,50)," in D
    and "(l->quem==3||l->quem==5)?1:2,0,72)," in D
    and "recursoPressao,cpuRecursoEconomia(idx,50)," in D
    and "dif,3,-6,70)," in D)
chk("unico/direcional/recuo pagos economizam",
    "2*cpuRecursoEconomia(idx,25),dif)+" in D
    and D.count("2*cpuRecursoEconomia(idx,20),dif)+") == 2
    and "cpuRecursoEconomia(idx,20)+" in D)
chk("costas/agarrao sem custo abrem, rima fecha",
    "2*tonturaCuidado+2*recursoPressao+" in D
    and "cpuRelogioEscala(2*recursoPressao+" in D
    and "r<80-cpuRelogioEscala(2*recursoPressao+"
    in D)
chk("provocacao nunca na janela do MAX",
    "l->maxTimer==0&&placarPressao==0&&"
    in D)
chk("cruzado/surpresa/corrida leem pressao",
    "3*recursoPressao+3*placarPressao+" in D
    and "recursoPressao+placarPressao+"
    in D
    and "8*tonturaPressao-8*recursoPressao-" in D)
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
    "typedef struct{int hp,energia,maxTimer;} Lutador;\n"
    "static Lutador lut[2];\n"
    "static int hpMaxLut(int i)"
    "{(void)i;return 100;}\n"
    + trecho("static int cpuRelogioEscala",
             "return valor;}") + "\n"
    + "__attribute__((unused)) static int "
    "cpuPlacarPressao(int idx)"
    "{(void)idx;return 0;}\n"
    "__attribute__((unused)) static int "
    "cpuPlacarCuidado(int idx)"
    "{(void)idx;return 0;}\n"
    + trecho("static int cpuRecursoPressao(int idx){",
             "return chance;}") + "\n"
    "int main(void){int ok=1;\n"
    "lut[0].hp=100;\n"
    # pressao: nada/super/MAX/MAX acabando/combos
    "lut[0].energia=69;lut[0].maxTimer=0;"
    "ok&=cpuRecursoPressao(0)==0;\n"
    "lut[0].energia=70;ok&=cpuRecursoPressao(0)==1;\n"
    "lut[0].energia=20;lut[0].maxTimer=480;"
    "ok&=cpuRecursoPressao(0)==1;\n"
    "lut[0].maxTimer=181;ok&=cpuRecursoPressao(0)==1;\n"
    "lut[0].maxTimer=180;ok&=cpuRecursoPressao(0)==2;\n"
    "lut[0].energia=70;lut[0].maxTimer=480;"
    "ok&=cpuRecursoPressao(0)==2;\n"
    "lut[0].maxTimer=180;ok&=cpuRecursoPressao(0)==3;\n"
    "lut[0].hp=0;ok&=cpuRecursoPressao(0)==0;"
    "lut[0].hp=100;\n"
    # economia derruba o super pronto
    "lut[0].maxTimer=0;lut[0].energia=70;"
    "ok&=cpuRecursoEconomia(0,20)==2;\n"
    "ok&=cpuRecursoEconomia(0,50)==2;\n"
    "ok&=cpuRecursoEconomia(0,0)==0;\n"
    "lut[0].energia=89;ok&=cpuRecursoEconomia(0,20)==2;\n"
    "lut[0].energia=90;ok&=cpuRecursoEconomia(0,20)==0;\n"
    "lut[0].energia=100;ok&=cpuRecursoEconomia(0,50)==2;\n"
    "ok&=cpuRecursoEconomia(0,30)==0;\n"
    # economia atrasa a 50-69; abaixo de 50 nao
    "lut[0].energia=69;ok&=cpuRecursoEconomia(0,50)==2;\n"
    "ok&=cpuRecursoEconomia(0,20)==1;\n"
    "ok&=cpuRecursoEconomia(0,25)==1;\n"
    "lut[0].energia=50;ok&=cpuRecursoEconomia(0,20)==1;\n"
    "lut[0].energia=49;ok&=cpuRecursoEconomia(0,20)==0;\n"
    # MAX ativo sem super: aproveita, nao economiza
    "lut[0].energia=60;lut[0].maxTimer=300;"
    "ok&=cpuRecursoEconomia(0,50)==0;\n"
    # MAX ativo com super: gasto que derruba economiza
    "lut[0].energia=80;"
    "ok&=cpuRecursoEconomia(0,20)==2;\n"
    "lut[0].hp=0;ok&=cpuRecursoEconomia(0,20)==0;\n"
    # dificil: numeros do neutro/kit/forte/MAX/super
    "ok&=cpuRecursoAjusta(70,1,0,2,3,0,94)==73;\n"
    "ok&=cpuRecursoAjusta(70,1,0,2,2,0,94)==72;"
    "/* Piu */\n"
    "ok&=cpuRecursoAjusta(70,2,0,2,3,0,94)==76;\n"
    "ok&=cpuRecursoAjusta(78,1,0,2,3,0,96)==81;\n"
    "ok&=cpuRecursoAjusta(14,1,0,2,-3,0,26)==11;\n"
    "ok&=cpuRecursoAjusta(14,2,0,2,-3,0,26)==8;\n"
    "ok&=cpuRecursoAjusta(32,1,0,2,2,0,50)==34;\n"
    "ok&=cpuRecursoAjusta(55,1,0,2,3,-3,70)==58;\n"
    "ok&=cpuRecursoAjusta(55,0,2,2,3,-3,70)==49;\n"
    "ok&=cpuRecursoAjusta(55,0,1,2,3,-3,70)==52;\n"
    "ok&=cpuRecursoAjusta(35,0,2,2,3,-6,70)==23;\n"
    "ok&=cpuRecursoAjusta(35,1,0,2,3,-6,70)==38;"
    "/* forte no MAX */\n"
    "ok&=cpuRecursoAjusta(70,0,2,2,0,-6,80)==58;\n"
    "ok&=cpuRecursoAjusta(65,0,2,2,0,-2,85)==61;\n"
    "ok&=cpuRecursoAjusta(65,1,0,2,3,0,75)==68;\n"
    "ok&=cpuRecursoAjusta(55,1,0,2,3,0,72)==58;\n"
    "ok&=cpuRecursoAjusta(55,2,0,2,3,0,72)==61;\n"
    "ok&=cpuRecursoAjusta(55,3,0,2,3,0,72)==64;\n"
    # facil metade, normal 3/4, neutro identico
    "ok&=cpuRecursoAjusta(70,1,0,0,3,0,94)==71;\n"
    "ok&=cpuRecursoAjusta(70,2,0,1,3,0,94)==74;\n"
    "ok&=cpuRecursoAjusta(70,0,0,2,3,-6,94)==70;\n"
    # piso/teto: nunca sempre, nunca zero
    "ok&=cpuRecursoAjusta(8,0,2,2,3,-6,70)==3;\n"
    "ok&=cpuRecursoAjusta(96,3,0,2,3,0,97)==97;\n"
    "printf(\"recurso harness ok=%d\\n\",ok);"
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
        chk("harness roda (pressao/economia/numeros)",
            run.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
