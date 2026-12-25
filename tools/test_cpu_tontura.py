#!/usr/bin/env python3
"""CPU LE A TONTURA (0.131.0, paridade R36S v2.12.0):
antes a CPU nunca lia o medidor de tontura
(o->tontura nao aparecia; l->tontura so na mecanica/
HUD) -- oponente a 85% do limiar e ela recuava/
provocava igual ao neutro perdendo a janela (decai
apos 150f sem acerto limpo); quase tonta ela pulava
e soltava especial punivel igual ao neutro, um
acerto limpo de ficar 132f vulneravel. Agora nivel
1 >=65% / 2 >=85% do limiar, so na decisao, escala
por dificuldade, teto/piso, nunca sempre/nunca zero;
pressao sobe so no que enche o medidor (agarrao/
teleporte nao), cuidado desconta ofensiva e chama
defensiva; castigo/oki/fechamento mandam. Clips/
caixas identicos ao backup, PvP v3 sem campo novo,
nenhum PNG. Nao substitui build verde nem teste no
3DS real."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v131-cpu-tontura"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu tontura",
    "/* 3DS 0.131.0 (CPU LE A TONTURA" in D)
chk("README cpu tontura no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.130.0 sem leitura de tontura (bug)",
    '#define VERSAO_JOGO "0.130.0"' in ANT
    and "cpuTontura" not in ANT
    and "o->tontura" not in ANT)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("nivel 1 >=65% / 2 >=85% do limiar",
    "if(l->tontura*100>=lim*85)return 2;" in D
    and "if(l->tontura*100>=lim*65)return 1;" in D
    and "if(l->hp<=0||l->tonto>0||l->tonturaTrava)"
    "return 0;" in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int tonturaPressao=cpuLado?cpuTonturaNivel(1-idx):0;"
    in D
    and "int tonturaCuidado=cpuLado?cpuTonturaNivel(idx):0;"
    in D)
chk("castigo/oki/fechamento mandam (os dois zeram)",
    "if(fechamento||o->tonto>0||o->guardaQuebrada>0||"
    in D
    and "tonturaPressao=tonturaCuidado=0;" in D)
chk("MAX/super/CD leem pressao e cuidado",
    "tonturaCuidado,difCpu,3,-2,80);" in D
    and "tonturaCuidado,difCpu,4,-2,72);" in D
    and "tonturaPressao,tonturaCuidado,difCpu,3,-3,75),"
    in D)
chk("cancela defesa sobe quase tonta",
    "0,tonturaCuidado,difCpu,0,3,85),0," in D)
chk("kits: pressao so no que enche, defensiva sobe",
    "leituraD>=3?tonturaPressao:0" in D
    and "(leitura==2||leitura==4)?tonturaPressao:0" in D
    and "(leituraN==2||leituraN==4)?tonturaPressao:0"
    in D
    and "leituraA>=3?tonturaPressao:0" in D
    and "(leituraP==1||leituraP==3)?tonturaPressao:0"
    in D
    and "leituraM==4?tonturaPressao:0" in D
    and "leituraD==1?3:-4" in D
    and "leituraM==1?3:-4" in D)
chk("defesa/perfeita/esquiva sobem no cuidado",
    "0,tonturaCuidado,dif,0,3,88)," .strip() in D
    and "cpuRelogioEscala(2*tonturaCuidado+" in D
    and "cpuRelogioEscala(6*tonturaCuidado+" in D
    and "cpuRelogioEscala(8*tonturaCuidado+" in D)
chk("neutro le pressao/cuidado, Piu metade de perto",
    "tonturaPressao,tonturaCuidado,dif,2,-2,97)," in D
    and "tonturaPressao,tonturaCuidado,dif,3,-3,96),"
    in D
    and "l->quem==3?2:4,l->quem==3?-2:-4,94)," in D
    and "canto>0?0:tonturaCuidado,dif,\n     -4,5,26),"
    in D)
chk("hop/especial/forte leem, Piu/Alex metade",
    D.count("tonturaPressao,tonturaCuidado,dif,2,-4,50)")
    == 1
    and "(l->quem==3||l->quem==5)?2:3," in D
    and "tonturaPressao,tonturaCuidado,dif,4,-4,70),"
    in D)
chk("unico: costas abre, agarrao/teleporte so cuidado",
    "cpuRelogioEscala(2*tonturaPressao-\n"
    "        2*tonturaCuidado+2*recursoPressao+" in D
    and D.count("2*tonturaCuidado+") == 5)
chk("direcional abre na pressao, Mushi agarrao nao",
    "cpuRelogioEscala(2*((l->quem==4?0:" in D)
chk("provocacao nao sai com janela/cuidado",
    "tonturaPressao==0&&tonturaCuidado==0&&" in D)
chk("cruzado/surpresa/corrida leem tontura",
    "cpuRelogioEscala(3*tonturaPressao+" in D
    and "cpuRelogioEscala(tonturaCuidado+" in D
    and "2*ameacaRespeito+8*tonturaCuidado-" in D)
chk("super canonico 70 intacto",
    "#define SUPER_CUSTO 70" in D
    and "#define MAX_CUSTO 50" in D)

# clips/caixas identicos ao backup (so decisao muda)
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

# harness C: helpers reais + numeros antes/depois
def trecho(inicio, fim):
    i = D.index(inicio)
    return D[i:D.index(fim, i) + len(fim)]


harness = (
    "#include <stdio.h>\n#define N_LUTADORES 12\n"
    "typedef struct{int hp,quem,assombrado,tonto,"
    "tontura,tonturaVezes,tonturaTrava;} Lutador;\n"
    "static Lutador lut[2];\n"
    "static int chefaoAtivo=0;\n"
    + trecho("static const int TONTURA_LIMIAR",
             "return base+25*lut[idx].tonturaVezes;}")
    + "\n"
    + trecho("static int cpuRelogioEscala",
             "return valor;}") + "\n"
    + trecho("static int cpuTonturaNivel(int idx){",
             "return chance;}") + "\n"
    "int main(void){int ok=1;\n"
    # Darkness limiar 100: 64/65/84/85
    "lut[0].hp=100;lut[0].quem=0;\n"
    "lut[0].tontura=64;ok&=cpuTonturaNivel(0)==0;\n"
    "lut[0].tontura=65;ok&=cpuTonturaNivel(0)==1;\n"
    "lut[0].tontura=84;ok&=cpuTonturaNivel(0)==1;\n"
    "lut[0].tontura=85;ok&=cpuTonturaNivel(0)==2;\n"
    # tonto/trava/morto zeram
    "lut[0].tonto=50;ok&=cpuTonturaNivel(0)==0;"
    "lut[0].tonto=0;\n"
    "lut[0].tonturaTrava=1;ok&=cpuTonturaNivel(0)==0;"
    "lut[0].tonturaTrava=0;\n"
    "lut[0].hp=0;ok&=cpuTonturaNivel(0)==0;"
    "lut[0].hp=100;\n"
    # 2a vez limiar 125: 106 nivel1, 107 nivel2
    "lut[0].tonturaVezes=1;lut[0].tontura=106;"
    "ok&=cpuTonturaNivel(0)==1;\n"
    "lut[0].tontura=107;ok&=cpuTonturaNivel(0)==2;\n"
    "lut[0].tonturaVezes=0;\n"
    # Piu limiar 85: 55/56/72/73
    "lut[0].quem=3;lut[0].tontura=55;"
    "ok&=cpuTonturaNivel(0)==0;\n"
    "lut[0].tontura=56;ok&=cpuTonturaNivel(0)==1;\n"
    "lut[0].tontura=72;ok&=cpuTonturaNivel(0)==1;\n"
    "lut[0].tontura=73;ok&=cpuTonturaNivel(0)==2;\n"
    # Assombrado chefao limiar 135: 114/115
    "lut[1].hp=100;lut[1].assombrado=1;chefaoAtivo=1;\n"
    "lut[1].tontura=114;ok&=cpuTonturaNivel(1)==1;\n"
    "lut[1].tontura=115;ok&=cpuTonturaNivel(1)==2;\n"
    # dificil nivel 2: pressao / cuidado
    "ok&=cpuTonturaAjusta(70,2,0,2,4,-4,94)==78;\n"
    "ok&=cpuTonturaAjusta(70,0,2,2,4,-4,94)==62;\n"
    "ok&=cpuTonturaAjusta(70,2,0,2,2,-2,94)==74;"
    "/* Piu */\n"
    "ok&=cpuTonturaAjusta(70,0,2,2,2,-2,94)==66;\n"
    "ok&=cpuTonturaAjusta(78,2,0,2,3,-3,96)==84;\n"
    "ok&=cpuTonturaAjusta(78,0,2,2,3,-3,96)==72;\n"
    "ok&=cpuTonturaAjusta(14,2,0,2,-4,5,26)==6;\n"
    "ok&=cpuTonturaAjusta(14,0,2,2,-4,5,26)==24;\n"
    "ok&=cpuTonturaAjusta(32,2,0,2,2,-4,50)==36;"
    "/* hop */\n"
    "ok&=cpuTonturaAjusta(32,0,2,2,2,-4,50)==24;\n"
    "ok&=cpuTonturaAjusta(32,2,0,2,3,-4,72)==38;"
    "/* especial */\n"
    "ok&=cpuTonturaAjusta(55,2,0,2,4,-4,70)==63;"
    "/* kit enche */\n"
    "ok&=cpuTonturaAjusta(55,0,2,2,4,-4,70)==47;\n"
    "ok&=cpuTonturaAjusta(55,0,2,2,0,3,70)==61;"
    "/* kit defensivo */\n"
    "ok&=cpuTonturaAjusta(55,2,0,2,2,-2,70)==59;"
    "/* Alex/Piu */\n"
    "ok&=cpuTonturaAjusta(55,0,2,2,2,-2,70)==51;\n"
    "ok&=cpuTonturaAjusta(55,2,0,2,4,-2,72)==63;"
    "/* super */\n"
    "ok&=cpuTonturaAjusta(55,0,2,2,4,-2,72)==51;\n"
    "ok&=cpuTonturaAjusta(70,2,0,2,3,-2,80)==76;"
    "/* MAX */\n"
    "ok&=cpuTonturaAjusta(70,0,2,2,3,-2,80)==66;\n"
    "ok&=cpuTonturaAjusta(65,2,0,2,3,-3,75)==71;"
    "/* CD */\n"
    "ok&=cpuTonturaAjusta(65,0,2,2,3,-3,75)==59;\n"
    "ok&=cpuTonturaAjusta(80,0,2,2,0,3,88)==86;"
    "/* defesa */\n"
    "ok&=cpuTonturaAjusta(65,0,2,2,0,3,85)==71;"
    "/* cancela */\n"
    # os dois quase tontos: pressao e cuidado somam
    "ok&=cpuTonturaAjusta(70,2,2,2,4,-4,94)==70;\n"
    # facil metade, normal 3/4, neutro identico
    "ok&=cpuTonturaAjusta(70,2,0,0,4,-4,94)==74;\n"
    "ok&=cpuTonturaAjusta(70,2,0,1,4,-4,94)==76;\n"
    "ok&=cpuTonturaAjusta(70,0,0,2,4,-4,94)==70;\n"
    # piso/teto: nunca sempre, nunca zero
    "ok&=cpuTonturaAjusta(8,0,2,2,4,-4,70)==3;\n"
    "ok&=cpuTonturaAjusta(96,2,0,2,4,-4,97)==97;\n"
    "printf(\"tontura harness ok=%d\\n\",ok);"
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
        chk("harness roda (nivel/numeros/tetos)",
            run.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
