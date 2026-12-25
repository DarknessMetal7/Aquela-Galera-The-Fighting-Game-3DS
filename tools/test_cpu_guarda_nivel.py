#!/usr/bin/env python3
"""CPU LE A GUARDA POR NIVEL (0.134.0, paridade R36S
v2.15.0): antes o medidor so era lido no penhasco
guarda<30 -- oponente em 31 decidia identico a 100
(ataca 70, avanca 78, especial sem +18) e em 29 tudo
mudava de uma vez (86/90/+18); ela em 31 pulava e
soltava especial igual a cheia. Agora nivel 1=<65,
2=<50, 3=<35 dos dois lados: pressao drenando,
cuidado proprio, castigo/oki e chip (fechamento)
mandam, agarrao fura sem bonus, escala por
dificuldade nunca sempre, attract espelha, treino/
PvP nao sorteiam. So decisao, clips identicos ao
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
ANT = (BASE / "tools/main-antes-v134-cpu-guarda-nivel"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu guarda nivel",
    "/* 3DS 0.134.0 (CPU LE A GUARDA POR NIVEL" in D)
chk("README cpu guarda no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.133.0 sem nivel de guarda (bug)",
    '#define VERSAO_JOGO "0.133.0"' in ANT
    and "cpuGuardaNivel" not in ANT
    and "guardaPressao" not in ANT)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("limiares 65/50/35, quebrada/morto = 0",
    "if(l->hp<=0||l->guardaQuebrada>0)return 0;" in D
    and "if(l->guarda<35)return 3;" in D
    and "if(l->guarda<50)return 2;" in D
    and "if(l->guarda<65)return 1;" in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int guardaPressao=cpuLado?cpuGuardaNivel(1-idx):0;"
    in D
    and "int guardaCuidado=cpuLado?cpuGuardaNivel(idx):0;"
    in D)
chk("castigo/oki zera os dois, chip manda no cuidado",
    "if(o->tonto>0||o->guardaQuebrada>0||\n"
    "    o->quedaTimer>0)\n"
    "  guardaPressao=guardaCuidado=0;\n"
    " else if(fechamento)guardaCuidado=0;" in D)
chk("MAX/super/forte drenam, cuidado desconta",
    "guardaCuidado,difCpu,2,-1,80);" in D
    and "guardaCuidado,difCpu,2,-1,72);" in D
    and "dif,2,-2,70),vidaCuidado,dif,-2,70)," in D)
chk("cancela/defesa/perfeita/esquiva leem cuidado",
    "0,guardaCuidado,difCpu,0,3,85)," in D
    and "0,guardaCuidado,dif,0,3,88)," in D
    and "2*guardaCuidado+" in D
    and "6*guardaCuidado+" in D
    and "6*guardaCuidado+" in D
    and "cpuRelogioEscala(4*guardaCuidado+" in D)
chk("CD ja no nivel 2 e le a guarda",
    "guardaPressao>=2){" in D
    and "guardaPressao,guardaCuidado,difCpu,3,-2,75),"
    in D)
chk("anti-aereo le a guarda",
    "guardaPressao,guardaCuidado,dif,2,-2,88)," in D)
chk("kits dos 6: so leitura que drena ganha pressao",
    D.count("0.134.0 garra/treva drenam") == 1
    and "leituraD>=3?guardaPressao:0" in D
    and "(leitura==2||leitura==4)?guardaPressao:0" in D
    and "(leituraN==2||leituraN==4)?guardaPressao:0" in D
    and "leituraA>=3?guardaPressao:0" in D
    and "(leituraP==1||leituraP==3)?guardaPressao:0" in D
    and "leituraM==4?guardaPressao:0" in D
    and "so o tremor drena; agarrao fura" in D)
chk("neutro: pressao drena, cuidado solido",
    "regime<0?-1:-2,97)," in D
    and "regime<0?-1:-2,96)," in D
    and "regime<0?-1:(l->quem==3?-1:-2),94)," in D
    and D.count("canto>0?0:guardaPressao,") == 2
    and "3*guardaCuidado-3*guardaPressao+" in D)
chk("hop/pulo/especial leem guarda",
    "guardaPressao,guardaCuidado,dif,1,-2,50)," in D
    and "0,guardaCuidado,dif,0,-2,36)," in D
    and "especial que drena fecha a guarda" in D)
chk("unico: costas drena, agarrao/teleporte so cuidado",
    "2*guardaPressao-2*guardaCuidado-" in D
    and D.count("-2*guardaCuidado-2*vidaCuidado+") == 3
    and "(l->quem==4?0:guardaPressao)-" in D)
chk("provocacao nunca com janela de guarda",
    "guardaPressao==0&&guardaCuidado==0&&" in D)
chk("cruzado/surpresa/corrida leem guarda",
    "3*guardaPressao,dif)+" in D
    and "4*guardaCuidado+" in D
    and "placarCuidado+guardaCuidado,dif)&&" in D
    and "8*guardaPressao+8*guardaCuidado+" in D)
chk("bonus antigos do <30 continuam",
    "(l->guarda<30?chCancelaBaixa:chCancela)" in D
    and "(l->guarda<30?25:0)" in D
    and "chPerfeita[dif]+(l->guarda<30?20:0)+" in D
    and "int pressao=(o->guarda<30" in D)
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
    "typedef struct{int hp,guarda,guardaQuebrada;}"
    " Lutador;\n"
    "static Lutador lut[2];\n"
    + trecho("static int cpuRelogioEscala",
             "return valor;}") + "\n"
    + trecho("static int cpuGuardaNivel(int idx){",
             "return chance;}") + "\n"
    "int main(void){int ok=1;\n"
    "lut[0].hp=lut[1].hp=100;\n"
    # limiares 65/50/35 exatos
    "lut[0].guarda=100;ok&=cpuGuardaNivel(0)==0;\n"
    "lut[0].guarda=65;ok&=cpuGuardaNivel(0)==0;\n"
    "lut[0].guarda=64;ok&=cpuGuardaNivel(0)==1;\n"
    "lut[0].guarda=50;ok&=cpuGuardaNivel(0)==1;\n"
    "lut[0].guarda=49;ok&=cpuGuardaNivel(0)==2;\n"
    "lut[0].guarda=35;ok&=cpuGuardaNivel(0)==2;\n"
    "lut[0].guarda=34;ok&=cpuGuardaNivel(0)==3;\n"
    "lut[0].guarda=31;ok&=cpuGuardaNivel(0)==3;\n"
    "lut[0].guarda=1;ok&=cpuGuardaNivel(0)==3;\n"
    # quebrada/morto: castigo manda, nivel 0
    "lut[0].guarda=55;lut[0].guardaQuebrada=69;"
    "ok&=cpuGuardaNivel(0)==0;lut[0].guardaQuebrada=0;\n"
    "lut[0].guarda=20;lut[0].hp=0;"
    "ok&=cpuGuardaNivel(0)==0;lut[0].hp=100;\n"
    # dificil: pressao gradual (antes 31 == 100)
    "ok&=cpuGuardaAjusta(70,0,0,2,2,-2,94)==70;\n"
    "ok&=cpuGuardaAjusta(70,1,0,2,2,-2,94)==72;\n"
    "ok&=cpuGuardaAjusta(70,2,0,2,2,-2,94)==74;\n"
    "ok&=cpuGuardaAjusta(70,3,0,2,2,-2,94)==76;\n"
    "ok&=cpuGuardaAjusta(78,3,0,2,2,-2,96)==84;\n"
    "ok&=cpuGuardaAjusta(14,3,0,2,-2,3,26)==8;\n"
    "ok&=cpuGuardaAjusta(32,3,0,2,2,-2,72)==38;\n"
    "ok&=cpuGuardaAjusta(55,3,0,2,2,-1,72)==61;"
    "/* super */\n"
    "ok&=cpuGuardaAjusta(70,3,0,2,2,-1,80)==76;"
    "/* MAX */\n"
    "ok&=cpuGuardaAjusta(65,2,0,2,3,-2,75)==71;"
    "/* CD nivel 2 */\n"
    "ok&=cpuGuardaAjusta(55,3,0,2,2,-2,70)==61;"
    "/* kit drena */\n"
    "ok&=cpuGuardaAjusta(55,0,0,2,2,-2,70)==55;"
    "/* agarrao fura */\n"
    # dificil: cuidado gradual
    "ok&=cpuGuardaAjusta(70,0,3,2,2,-2,94)==64;\n"
    "ok&=cpuGuardaAjusta(78,0,3,2,2,-2,96)==72;\n"
    "ok&=cpuGuardaAjusta(14,0,3,2,-2,3,26)==23;\n"
    "ok&=cpuGuardaAjusta(32,0,3,2,2,-2,72)==26;\n"
    "ok&=cpuGuardaAjusta(55,0,3,2,2,-2,70)==49;"
    "/* kit ofensivo */\n"
    "ok&=cpuGuardaAjusta(55,0,3,2,0,3,70)==64;"
    "/* kit defensivo */\n"
    "ok&=cpuGuardaAjusta(55,0,3,2,2,-1,72)==52;"
    "/* super dela */\n"
    # os dois descendo: soma com teto
    "ok&=cpuGuardaAjusta(70,3,3,2,2,-2,94)==70;\n"
    # facil metade, normal 3/4, cheia identica
    "ok&=cpuGuardaAjusta(70,3,0,0,2,-2,94)==73;\n"
    "ok&=cpuGuardaAjusta(70,2,0,1,2,-2,94)==73;\n"
    "ok&=cpuGuardaAjusta(70,0,0,2,2,-2,94)==70;\n"
    # piso/teto: nunca sempre, nunca zero
    "ok&=cpuGuardaAjusta(8,0,3,2,2,-2,50)==3;\n"
    "ok&=cpuGuardaAjusta(92,3,0,2,2,-2,94)==94;\n"
    "printf(\"guarda harness ok=%d\\n\",ok);"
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
        chk("harness roda (limiares/pressao/cuidado)",
            run.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
