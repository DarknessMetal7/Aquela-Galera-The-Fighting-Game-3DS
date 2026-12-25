#!/usr/bin/env python3
"""CPU LE O CANTO (0.127.0, paridade R36S v2.06.0):
antes a CPU nao lia a posicao no palco (TOP_W 400,
parede 28) -- oponente encurralado, ela recuava de
perto 14/100 e devolvia o canto, cruzava por cima
(fatia r70-95 dificil) soltando o encurralado,
pulava surpresa 4/100, Mushi agarrava jogando o
oponente pra fora, Alex/Darkness sumia/teleportava
pra tras dele; encurralada fugia de dash pra tras
pra dentro da parede. Agora cpuCantoPressao
(x<60 ou x>TOP_W-60; os dois no canto = neutro):
pressionando ataca/recua/cruza/pula/corre/oki/CD
leem o canto e agarrao/costas/sumico/teleporte/
super do Mushi/Alex descontam (castigo nao);
encurralada luta pra sair, fuga pula pra frente.
Escala por dificuldade, tetos/pisos, nunca
sempre/nunca zero. So decisao: clips/caixas
identicos ao backup, PvP v3 sem campo novo,
nenhum PNG. Nao substitui build verde nem teste
no 3DS real."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v127-cpu-canto"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.127.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu canto (pino 0.140.0)",
    "/* 3DS 0.127.0 (CPU LE O CANTO" in D)
chk("README cpu canto registrado (pino 0.140.0)",
    "> **0.127.0 (CPU LÊ O CANTO" in R)
chk("antes: 0.126.0 sem leitura de canto",
    '#define VERSAO_JOGO "0.126.0"' in ANT
    and "cpuCantoPressao" not in ANT
    and "cpuNoCanto" not in ANT)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("canto x<60 ou x>TOP_W-60 (fracao do palco)",
    "return x<60||x>TOP_W-60;}" in D)
chk("pressao: oponente 1, ela -1, ambos neutro",
    "if(oc&&!fc)return 1;" in D
    and "if(fc&&!oc)return -1;" in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int canto=cpuLado?cpuCantoPressao(idx):0;" in D)
chk("neutro pressionando/encurralada com tetos",
    "regime,dif,-18,6,97),canto,dif,4,2,97)," in D
    and "regime,dif,-14,10,95),canto,dif,6,4,96)," in D
    and "regime,dif,8,-6,24),canto,dif,-6,-4,24)," in D
    and "regime,dif,-16,12,92),canto,dif,8,4,94)," in D
    and "regime,dif,8,-8,26),canto,dif,-10,-6,26)," in D)
chk("recuaLonge nao devolve o canto pressionando",
    "int recuaLonge=canto>0?0:" in D)
chk("cruzado/pulo surpresa leem o canto, fatia >=2",
    "canto>0?cpuRelogioEscala(16,dif):" in D
    and "if(limiarCruzado>94)limiarCruzado=94;" in D
    and "canto<0?-cpuRelogioEscala(4,dif):0)+" in D)
chk("hop/corrida fecham ou saem do canto",
    "regime,dif,-8,10,45),canto,dif,-12,8,50)," in D
    and "canto>0?cpuRelogioEscala(18,dif):" in D)
chk("oki planta 54-68 pressionando",
    "else if(dist>(canto>0?68:74)){l->iaAcao=1;" in D
    and "else if(dist<(canto>0?54:60)){l->iaAcao=2;" in D)
chk("CD chama mais pressionando, teto 75",
    "canto,difCpu,10,0,75)," in D)
chk("super Mushi/Alex desconta, castigo nao",
    "if(canto>0&&(l->quem==4||l->quem==5)&&" in D
    and "chSup=cpuCantoAjusta(chSup,canto,difCpu,-14,0,62);"
    in D)
chk("kit Alex sumico/costas e Mushi agarrao descontam",
    "cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu," in D
    and "cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,"
    in D)
chk("especial/unico/direcional quem4/5 e teleporte",
    "l->quem==5?10:0,72):" in D
    and "r<92-(canto>0?cpuRelogioEscala(6,dif):0)-\n" in D
    and "r<82-(canto>0?cpuRelogioEscala(6,dif):0)-\n" in D
    and "r<77-(canto>0?cpuRelogioEscala(4,dif):0)-\n" in D
    and "r>=90-cpuRelogioEscala(8,dif))&&" in D)
chk("fuga guarda baixa encurralada pula pra frente",
    "if(canto<0&&dist<62){ /* 0.127.0 encurralada:" in D
    and "cima=1;l->iaAcao=1;l->iaPuloSegura=99;" in D)
chk("dash tras da reacao cai encurralada (parede)",
    "(canto<0?20:0)){ /* 0.134.0 foge descendo;" in D)
chk("super de cancelamento idem neutro",
    "cpuCantoAjusta(chSuperCancel[dif],canto,dif," in D)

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

# harness C: helpers reais + numeros antes/depois
def trecho(inicio, fim):
    i = D.index(inicio)
    return D[i:D.index(fim, i) + len(fim)]


harness = (
    "#include <stdio.h>\n#define TOP_W 400\n"
    "typedef struct{float x;} Lutador;\n"
    "static Lutador lut[2];\n"
    + trecho("static int cpuRelogioEscala",
             "return valor;}") + "\n"
    + trecho("static int cpuNoCanto",
             "return chance;}") + "\n"
    "int main(void){int ok=1;\n"
    "lut[0].x=200;lut[1].x=200;"
    "ok&=cpuCantoPressao(1)==0;\n"
    "lut[0].x=40;lut[1].x=110;"
    "ok&=cpuCantoPressao(1)==1;\n"
    "ok&=cpuCantoPressao(0)==-1;\n"
    "lut[1].x=45;ok&=cpuCantoPressao(1)==0;\n"
    "lut[0].x=360;lut[1].x=290;"
    "ok&=cpuCantoPressao(1)==1;\n"
    # dificil pressionando: ataca 78 recua 4
    "ok&=cpuCantoAjusta(70,1,2,8,4,94)==78;\n"
    "ok&=cpuCantoAjusta(14,1,2,-10,-6,26)==4;\n"
    # encurralada: ataca 74 recua 8
    "ok&=cpuCantoAjusta(70,-1,2,8,4,94)==74;\n"
    "ok&=cpuCantoAjusta(14,-1,2,-10,-6,26)==8;\n"
    # facil le metade, normal 3/4
    "ok&=cpuCantoAjusta(70,1,0,8,4,94)==74;\n"
    "ok&=cpuCantoAjusta(70,1,1,8,4,94)==76;\n"
    # kit/super/especial/CD dificil pressionando
    "ok&=cpuCantoAjusta(55,1,2,-16,10,70)==39;\n"
    "ok&=cpuCantoAjusta(55,-1,2,-16,10,70)==65;\n"
    "ok&=cpuCantoAjusta(55,1,2,-14,0,62)==41;\n"
    "ok&=cpuCantoAjusta(32,1,2,-16,0,72)==16;\n"
    "ok&=cpuCantoAjusta(65,1,2,10,0,75)==75;\n"
    # teto/piso: nunca sempre, nunca zero
    "ok&=cpuCantoAjusta(96,1,2,8,4,97)==97;\n"
    "ok&=cpuCantoAjusta(8,1,2,-10,-6,26)==3;\n"
    "ok&=cpuCantoAjusta(70,0,2,8,4,94)==70;\n"
    "printf(\"canto harness ok=%d\\n\",ok);"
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
        comp.returncode == 0 and comp.stderr == "",
        )
    if comp.returncode == 0:
        run = subprocess.run([str(exe)], capture_output=True,
                             text=True)
        print(run.stdout, end="")
        chk("harness roda (pressao/numeros/tetos)",
            run.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
