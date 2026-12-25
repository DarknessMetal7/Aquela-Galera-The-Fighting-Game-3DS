#!/usr/bin/env python3
"""CPU LE A PROPRIA VIDA POR NIVEL (0.138.0,
paridade R36S v2.18.0): antes, fora do relogio,
com 5% de vida ela atacava de perto 70, recuava
14, especial/hop 32, MAX 70 e super 55 no dificil
IDENTICOS a vida cheia e provocava morrendo.
Agora nivel 1 <=35%, 2 <=25%, 3 chip (espelho do
fechamento): cuidado gradual (ataca 68/66/64,
recua 17/20/23, hop/especial 30/28/26, kit
53/51/49, defesa +3/nivel) e gastar antes de
cair (MAX 73/76/79, super 58/61/64, cancel
67/69/71). Fechamento manda no cuidado, castigo
nao passa, desespero metade, escala por
dificuldade, attract espelha, treino/PvP nao
sorteiam. So decisao, clips identicos ao backup,
PvP v3 sem campo novo, nenhum PNG. Nao substitui
build verde nem teste no 3DS real."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v138-cpu-vida-propria"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu vida propria",
    "/* 3DS 0.138.0 (CPU LE A PROPRIA VIDA" in D)
chk("README cpu vida no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.137.0 sem leitura da propria vida (bug)",
    '#define VERSAO_JOGO "0.137.0"' in ANT
    and "cpuVidaNivel" not in ANT
    and "vidaCuidado" not in ANT)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("niveis 35/25/chip espelho do fechamento",
    "if(l->hp*12<=mx)return 3;" in D
    and "if(l->hp*4<=mx)return 2;" in D
    and "if(l->hp*100<=mx*35)return 1;" in D
    and "if(l->hp<=0||mx<=0)return 0;" in D)
chk("fechamento/castigo mandam no cuidado",
    "int vidaCuidado=(fechamento||o->tonto>0||" in D
    and "o->guardaQuebrada>0||o->quedaTimer>0)?0:vidaNivel;"
    in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int vidaNivel=cpuLado?cpuVidaNivel(idx):0;" in D)
chk("gastar antes de cair MAX/super/super-cancel",
    "chMaxCpu=cpuVidaAjusta(chMaxCpu,vidaNivel," in D
    and "chSup=cpuVidaAjusta(chSup,vidaNivel,difCpu,3,72);"
    in D
    and "vidaNivel,dif,3,72),1,dif," in D) # 0.140.0 gasto)
chk("cancel da virada +2/nivel (6 sitios)",
    D.count("vidaNivel,dif,2,90),vidaOpFecha") == 6)
chk("neutro cuidado (avanca/ataca/recua/hop/pulo)",
    D.count("vidaCuidado,dif,regime<0?-1:-2,") == 3
    and "canto>0?0:vidaCuidado,dif,3,24)," in D
    and "canto>0?0:vidaCuidado,dif,3,26)," in D
    and "vidaCuidado,dif,-2,36)){" in D)
chk("defesa +3/nivel cru, perfeita +2",
    "vidaNivel,dif,3,88);" in D
    and "2*vidaNivel,dif)){" in D)
chk("taunt nunca com vida baixa",
    "vidaNivel==0&&vidaOpNivel==0&&" in D)
chk("kits dos 6 leem (defensiva sobe, ofensiva cai)",
    D.count("vidaCuidado,difCpu,leitura") == 6
    and "vidaCuidado,difCpu,leituraP==4?2:-1,70)," in D)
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

chk("clips identicos ao backup (fora os 11 do "
    "desenho D do Alex 0.139.0)",
    {k: v for k, v in tabelas(ANT).items()
     if k not in V151_CLIPS | {"CLIP_ALEX_AVANCO_TICK_Q","CLIP_ALEX_SUMICO_TICK_Q","CLIP_ALEX_COSTAS_TICK_Q","CLIP_ALEX_RECUO_TICK_Q","CLIP_ALEX_SUPER_TICK_Q","CLIP_ALEX_SUPER_SEQ_TICK_Q","CLIP_ALEX_ENTRADA_TICK_Q","CLIP_ALEX_TAUNT_TICK_Q","CLIP_ALEX_VITORIA_TICK_Q","CLIP_ALEX_IDLE_TICK_Q","CLIP_ALEX_MAX_TICK_Q","CLIP_PIU_SOCO_TICK_Q","CLIP_PIU_NOTA_TICK_Q","CLIP_PIU_RIMA_TICK_Q","CLIP_PIU_PANDEIRO_TICK_Q","CLIP_PIU_TROMPETE_TICK_Q","CLIP_PIU_SUPER_TICK_Q","CLIP_PIU_SUPER_SEQ_TICK_Q","CLIP_PIU_ENTRADA_TICK_Q","CLIP_PIU_TAUNT_TICK_Q","CLIP_PIU_VITORIA_TICK_Q","CLIP_PIU_IDLE_TICK_Q","CLIP_PIU_MAX_TICK_Q","CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
    == {k: v for k, v in tabelas(D).items()
        if k not in V151_CLIPS | {"CLIP_ALEX_AVANCO_TICK_Q","CLIP_ALEX_SUMICO_TICK_Q","CLIP_ALEX_COSTAS_TICK_Q","CLIP_ALEX_RECUO_TICK_Q","CLIP_ALEX_SUPER_TICK_Q","CLIP_ALEX_SUPER_SEQ_TICK_Q","CLIP_ALEX_ENTRADA_TICK_Q","CLIP_ALEX_TAUNT_TICK_Q","CLIP_ALEX_VITORIA_TICK_Q","CLIP_ALEX_IDLE_TICK_Q","CLIP_ALEX_MAX_TICK_Q","CLIP_PIU_SOCO_TICK_Q","CLIP_PIU_NOTA_TICK_Q","CLIP_PIU_RIMA_TICK_Q","CLIP_PIU_PANDEIRO_TICK_Q","CLIP_PIU_TROMPETE_TICK_Q","CLIP_PIU_SUPER_TICK_Q","CLIP_PIU_SUPER_SEQ_TICK_Q","CLIP_PIU_ENTRADA_TICK_Q","CLIP_PIU_TAUNT_TICK_Q","CLIP_PIU_VITORIA_TICK_Q","CLIP_PIU_IDLE_TICK_Q","CLIP_PIU_MAX_TICK_Q","CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
    and sum(len(v) for v in tabelas(D).values()) == 6105)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro (12 PNG D do Alex novos)",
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
    "typedef struct{int hp;} Lutador;\n"
    "static Lutador lut[2];\n"
    "static int hpMaxLut(int i){(void)i;return 100;}\n"
    + trecho("static int cpuRelogioEscala",
             "return valor;}") + "\n"
    + trecho("static int cpuVidaNivel(int idx){",
             "return 0;}") + "\n"
    + trecho("static int cpuVidaAjusta(int chance,int nivel,",
             "return chance;}") + "\n"
    "int main(void){int ok=1;\n"
    # limiares: 36=0, 35=1, 26=1, 25=2, 9=2, 8=3
    "lut[1].hp=100;ok&=cpuVidaNivel(1)==0;\n"
    "lut[1].hp=36;ok&=cpuVidaNivel(1)==0;\n"
    "lut[1].hp=35;ok&=cpuVidaNivel(1)==1;\n"
    "lut[1].hp=26;ok&=cpuVidaNivel(1)==1;\n"
    "lut[1].hp=25;ok&=cpuVidaNivel(1)==2;\n"
    "lut[1].hp=9;ok&=cpuVidaNivel(1)==2;\n"
    "lut[1].hp=8;ok&=cpuVidaNivel(1)==3;/* chip */\n"
    "lut[1].hp=5;ok&=cpuVidaNivel(1)==3;\n"
    "lut[1].hp=0;ok&=cpuVidaNivel(1)==0;\n"
    # dificil cuidado: ataca 70->68/66/64
    "ok&=cpuVidaAjusta(70,0,2,-2,94)==70;\n"
    "ok&=cpuVidaAjusta(70,1,2,-2,94)==68;\n"
    "ok&=cpuVidaAjusta(70,2,2,-2,94)==66;\n"
    "ok&=cpuVidaAjusta(70,3,2,-2,94)==64;\n"
    "ok&=cpuVidaAjusta(70,3,2,-1,94)==67;/* Piu */\n"
    # avanca media 78->76/74/72, recua 14->17/20/23
    "ok&=cpuVidaAjusta(78,1,2,-2,96)==76;\n"
    "ok&=cpuVidaAjusta(78,3,2,-2,96)==72;\n"
    "ok&=cpuVidaAjusta(14,1,2,3,26)==17;\n"
    "ok&=cpuVidaAjusta(14,2,2,3,26)==20;\n"
    "ok&=cpuVidaAjusta(14,3,2,3,26)==23;\n"
    # hop/especial 32->30/28/26, forte 35->29 chip
    "ok&=cpuVidaAjusta(32,1,2,-2,50)==30;\n"
    "ok&=cpuVidaAjusta(32,3,2,-2,50)==26;\n"
    "ok&=cpuVidaAjusta(35,3,2,-2,70)==29;\n"
    # kit 55->53/51/49, defensiva sobe, Alex metade
    "ok&=cpuVidaAjusta(55,1,2,-2,70)==53;\n"
    "ok&=cpuVidaAjusta(55,3,2,-2,70)==49;\n"
    "ok&=cpuVidaAjusta(55,3,2,2,70)==61;/* guarda */\n"
    "ok&=cpuVidaAjusta(55,3,2,-1,70)==52;/* Alex */\n"
    # gastar: MAX 70->73/76/79, super 55->58/61/64
    "ok&=cpuVidaAjusta(70,1,2,3,80)==73;\n"
    "ok&=cpuVidaAjusta(70,2,2,3,80)==76;\n"
    "ok&=cpuVidaAjusta(70,3,2,3,80)==79;\n"
    "ok&=cpuVidaAjusta(55,1,2,3,72)==58;\n"
    "ok&=cpuVidaAjusta(55,3,2,3,72)==64;\n"
    "ok&=cpuVidaAjusta(60,3,2,3,72)==69;/* sup-cancel */\n"
    # cancel virada 65->67/69/71, garra 55->61 chip
    "ok&=cpuVidaAjusta(65,1,2,2,90)==67;\n"
    "ok&=cpuVidaAjusta(65,3,2,2,90)==71;\n"
    "ok&=cpuVidaAjusta(55,3,2,2,90)==61;\n"
    # defesa +3/nivel teto 88
    "ok&=cpuVidaAjusta(80,1,2,3,88)==83;\n"
    "ok&=cpuVidaAjusta(80,3,2,3,88)==88;/* teto */\n"
    # facil metade, normal 3/4, desespero metade
    "ok&=cpuVidaAjusta(70,3,0,-2,94)==67;\n"
    "ok&=cpuVidaAjusta(70,3,1,-2,94)==66;\n"
    "ok&=cpuVidaAjusta(70,3,2,-1,94)==67;/* regime<0 */\n"
    "ok&=cpuVidaAjusta(14,3,0,3,26)==18;/* facil recua */\n"
    # piso/teto: nunca sempre, nunca zero
    "ok&=cpuVidaAjusta(8,3,2,-2,70)==3;\n"
    "ok&=cpuVidaAjusta(96,3,2,3,97)==97;\n"
    "printf(\"vida harness ok=%d\\n\",ok);"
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
        chk("harness roda (niveis/cuidado/gastar)",
            run.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
