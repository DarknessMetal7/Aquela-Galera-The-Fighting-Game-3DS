#!/usr/bin/env python3
"""CPU LE A ENERGIA POR NIVEL (0.136.0, paridade R36S
v2.16.0): antes oponente a 69 decidia identico a 35
(ataca 70, avanca 78, hop 32) e em 70 tudo mudava
(67/75/28); SDM pronto = super comum; economia do
gasto que derruba o SDM = 2 igual ao super comum; e
o cancelamento pago era o unico gasto sem economia
(65% no dificil com super pronto). Agora ameaca em
quartos (quase 60-64=2, 65-69=3, super=4, SDM+2,
MAX=8, os dois=12; ajuste /4 = numeros de sempre),
economia nivel 3 derruba o SDM e o cancel pago
economiza (castigo/chip mandam, gratis nao
desconta, nunca veto). So decisao, clips identicos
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
ANT = (BASE / "tools/main-antes-v136-cpu-energia-nivel"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu energia nivel",
    "/* 3DS 0.136.0 (CPU LE A ENERGIA POR NIVEL" in D)
chk("README cpu energia no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.135.0 penhasco 69->70, SDM=super, "
    "cancel sem economia (bug)",
    '#define VERSAO_JOGO "0.135.0"' in ANT
    and "if(o->energia>=SUPER_CUSTO)a+=1;" in ANT
    and "ecoCancel" not in ANT
    and "cpuRecursoEconomia" not in ANT[
        ANT.index("CPU emenda combo"):
        ANT.index("float vel=f->vel")])
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("quartos: quase 2/3, super 4, SDM +2, MAX 8",
    "else if(o->energia>=65)a+=3;" in D
    and "else if(o->energia>=60)a+=2;" in D
    and "if(o->energia>=SUPER_CUSTO){a+=4;" in D
    and "if(o->hp*4<=hpMaxLut(1-idx))a+=2;" in D
    and "a+=4*cpuMaxOponenteNivel(idx);" in D
    and "if(o->hp<=0)return 0;" in D)
chk("ajuste divide por 4 (numeros de sempre)",
    "chance+=cpuRelogioEscala(deltaPorNivel*ameaca,dif)/4;"
    in D)
chk("coeficientes diretos reescalados",
    "cpuRelogioEscala(ameacaRespeito,dif)+" in D
    and "cpuRelogioEscala(ameacaRespeito,dif)-" in D
    and D.count("cpuRelogioEscala(ameacaRespeito/2,dif)")
    == 6
    and "cpuRelogioEscala(ameacaRespeito/4,dif)-" in D
    and "2*ameacaRespeito+8*tonturaCuidado-" in D
    and "cpuRelogioEscala(ameacaCpu/2,dif)+" in D
    and "cpuAmeacaAjusta(chMaxCpu,8,difCpu,4,80)" in D)
chk("economia nivel 3 derruba o SDM",
    "(l->hp*4<=hpMaxLut(idx)?3:2):0;" in D)
chk("cancel pago economiza, castigo/chip mandam",
    "int ecoCancel=(fechamento||o->tonto>0||" in D
    and "cpuRecursoEconomia(idx,l->quem==4?25:20);" in D
    and D.count("0,ecoCancel,dif,0,-4,90)") == 5
    and "0,ecoCancel,dif,\n             0,-4,90)" in D)
chk("emenda de garra gratis nao desconta",
    "(frame+idx)%4==0&&rand()%100<(dif==0?35:dif==1?65:90)"
    in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int ameacaCpu=cpuLado?cpuAmeaca(idx):0;" in D
    and "int ameacaRespeito=(fechamento||o->tonto>0||"
    in D)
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
    "desenho D do Nuscas 0.137.0)",
    {k: v for k, v in tabelas(ANT).items()
     if k not in V151_CLIPS | {"CLIP_NUSCAS_CHUTE_TICK_Q","CLIP_NUSCAS_CHUTE_GIR_TICK_Q","CLIP_NUSCAS_GIRO_TICK_Q","CLIP_NUSCAS_AGARRAO_TICK_Q","CLIP_NUSCAS_SUPER_TICK_Q","CLIP_NUSCAS_SUPER_SEQ_TICK_Q","CLIP_NUSCAS_ENTRADA_TICK_Q","CLIP_NUSCAS_TAUNT_TICK_Q","CLIP_NUSCAS_VITORIA_TICK_Q","CLIP_NUSCAS_IDLE_TICK_Q","CLIP_NUSCAS_MAX_TICK_Q","CLIP_ALEX_AVANCO_TICK_Q","CLIP_ALEX_SUMICO_TICK_Q","CLIP_ALEX_COSTAS_TICK_Q","CLIP_ALEX_RECUO_TICK_Q","CLIP_ALEX_SUPER_TICK_Q","CLIP_ALEX_SUPER_SEQ_TICK_Q","CLIP_ALEX_ENTRADA_TICK_Q","CLIP_ALEX_TAUNT_TICK_Q","CLIP_ALEX_VITORIA_TICK_Q","CLIP_ALEX_IDLE_TICK_Q","CLIP_ALEX_MAX_TICK_Q","CLIP_PIU_SOCO_TICK_Q","CLIP_PIU_NOTA_TICK_Q","CLIP_PIU_RIMA_TICK_Q","CLIP_PIU_PANDEIRO_TICK_Q","CLIP_PIU_TROMPETE_TICK_Q","CLIP_PIU_SUPER_TICK_Q","CLIP_PIU_SUPER_SEQ_TICK_Q","CLIP_PIU_ENTRADA_TICK_Q","CLIP_PIU_TAUNT_TICK_Q","CLIP_PIU_VITORIA_TICK_Q","CLIP_PIU_IDLE_TICK_Q","CLIP_PIU_MAX_TICK_Q","CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
    == {k: v for k, v in tabelas(D).items()
        if k not in V151_CLIPS | {"CLIP_NUSCAS_CHUTE_TICK_Q","CLIP_NUSCAS_CHUTE_GIR_TICK_Q","CLIP_NUSCAS_GIRO_TICK_Q","CLIP_NUSCAS_AGARRAO_TICK_Q","CLIP_NUSCAS_SUPER_TICK_Q","CLIP_NUSCAS_SUPER_SEQ_TICK_Q","CLIP_NUSCAS_ENTRADA_TICK_Q","CLIP_NUSCAS_TAUNT_TICK_Q","CLIP_NUSCAS_VITORIA_TICK_Q","CLIP_NUSCAS_IDLE_TICK_Q","CLIP_NUSCAS_MAX_TICK_Q","CLIP_ALEX_AVANCO_TICK_Q","CLIP_ALEX_SUMICO_TICK_Q","CLIP_ALEX_COSTAS_TICK_Q","CLIP_ALEX_RECUO_TICK_Q","CLIP_ALEX_SUPER_TICK_Q","CLIP_ALEX_SUPER_SEQ_TICK_Q","CLIP_ALEX_ENTRADA_TICK_Q","CLIP_ALEX_TAUNT_TICK_Q","CLIP_ALEX_VITORIA_TICK_Q","CLIP_ALEX_IDLE_TICK_Q","CLIP_ALEX_MAX_TICK_Q","CLIP_PIU_SOCO_TICK_Q","CLIP_PIU_NOTA_TICK_Q","CLIP_PIU_RIMA_TICK_Q","CLIP_PIU_PANDEIRO_TICK_Q","CLIP_PIU_TROMPETE_TICK_Q","CLIP_PIU_SUPER_TICK_Q","CLIP_PIU_SUPER_SEQ_TICK_Q","CLIP_PIU_ENTRADA_TICK_Q","CLIP_PIU_TAUNT_TICK_Q","CLIP_PIU_VITORIA_TICK_Q","CLIP_PIU_IDLE_TICK_Q","CLIP_PIU_MAX_TICK_Q","CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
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
    "static int hpMaxLut(int i){(void)i;return 100;}\n"
    "static int cpuPlacarPressao(int i)"
    "{(void)i;return 0;}\n"
    "static int cpuPlacarCuidado(int i)"
    "{(void)i;return 0;}\n"
    + trecho("static int cpuRelogioEscala",
             "return valor;}") + "\n"
    + trecho("static int cpuMaxOponenteNivel(int idx){",
             "return chance;}") + "\n"
    + trecho("static int cpuRecursoEconomia(int idx,int custo){",
             "return eco;}") + "\n"
    + trecho("static int cpuRecursoAjusta(int chance,int pressao,",
             "return chance;}") + "\n"
    "int main(void){int ok=1;\n"
    # quartos: 35/59=0, 60-64=2, 65-69=3, 70=4, SDM=6
    "lut[1].hp=100;lut[0].hp=100;lut[0].maxTimer=0;\n"
    "lut[0].energia=35;ok&=cpuAmeaca(1)==0;\n"
    "lut[0].energia=59;ok&=cpuAmeaca(1)==0;\n"
    "lut[0].energia=60;ok&=cpuAmeaca(1)==2;\n"
    "lut[0].energia=64;ok&=cpuAmeaca(1)==2;\n"
    "lut[0].energia=65;ok&=cpuAmeaca(1)==3;\n"
    "lut[0].energia=69;ok&=cpuAmeaca(1)==3;\n"
    "lut[0].energia=70;ok&=cpuAmeaca(1)==4;\n"
    "lut[0].hp=26;ok&=cpuAmeaca(1)==4;/* sem SDM */\n"
    "lut[0].hp=25;ok&=cpuAmeaca(1)==6;/* SDM */\n"
    "lut[0].maxTimer=480;ok&=cpuAmeaca(1)==14;\n"
    "lut[0].hp=100;ok&=cpuAmeaca(1)==12;/* os dois */\n"
    "lut[0].energia=0;ok&=cpuAmeaca(1)==8;/* MAX */\n"
    "lut[0].hp=0;ok&=cpuAmeaca(1)==0;lut[0].hp=100;\n"
    # dificil: respeito gradual (antes 69 == 35)
    "ok&=cpuAmeacaAjusta(70,0,2,-3,94)==70;\n"
    "ok&=cpuAmeacaAjusta(70,2,2,-3,94)==69;/* 60 */\n"
    "ok&=cpuAmeacaAjusta(70,3,2,-3,94)==68;/* 65 */\n"
    "ok&=cpuAmeacaAjusta(70,4,2,-3,94)==67;/* 70 */\n"
    "ok&=cpuAmeacaAjusta(70,6,2,-3,94)==66;/* SDM */\n"
    "ok&=cpuAmeacaAjusta(70,8,2,-3,94)==64;/* MAX */\n"
    "ok&=cpuAmeacaAjusta(70,12,2,-3,94)==61;/* dois */\n"
    "ok&=cpuAmeacaAjusta(78,2,2,-3,96)==77;\n"
    "ok&=cpuAmeacaAjusta(78,3,2,-3,96)==76;\n"
    "ok&=cpuAmeacaAjusta(78,4,2,-3,96)==75;\n"
    "ok&=cpuAmeacaAjusta(78,6,2,-3,96)==74;\n"
    "ok&=cpuAmeacaAjusta(14,2,2,5,26)==16;\n"
    "ok&=cpuAmeacaAjusta(14,3,2,5,26)==17;\n"
    "ok&=cpuAmeacaAjusta(14,4,2,5,26)==19;\n"
    "ok&=cpuAmeacaAjusta(14,6,2,5,26)==21;\n"
    "ok&=cpuAmeacaAjusta(32,2,2,-4,50)==30;/* hop */\n"
    "ok&=cpuAmeacaAjusta(32,3,2,-4,50)==29;\n"
    "ok&=cpuAmeacaAjusta(32,4,2,-4,50)==28;\n"
    "ok&=cpuAmeacaAjusta(32,6,2,-4,50)==26;\n"
    "ok&=cpuAmeacaAjusta(55,2,2,-4,70)==53;/* kit */\n"
    "ok&=cpuAmeacaAjusta(55,3,2,-4,70)==52;\n"
    "ok&=cpuAmeacaAjusta(55,4,2,-4,70)==51;\n"
    "ok&=cpuAmeacaAjusta(55,6,2,-4,70)==49;\n"
    "ok&=cpuAmeacaAjusta(55,2,2,-2,70)==54;/* Alex */\n"
    "ok&=cpuAmeacaAjusta(65,2,2,-3,75)==64;/* CD */\n"
    "ok&=cpuAmeacaAjusta(65,3,2,-3,75)==63;\n"
    "ok&=cpuAmeacaAjusta(65,4,2,-3,75)==62;\n"
    "ok&=cpuAmeacaAjusta(65,6,2,-3,75)==61;\n"
    "ok&=cpuAmeacaAjusta(80,2,2,3,88)==81;/* defesa */\n"
    "ok&=cpuAmeacaAjusta(80,3,2,3,88)==82;\n"
    "ok&=cpuAmeacaAjusta(80,4,2,3,88)==83;\n"
    "ok&=cpuAmeacaAjusta(80,6,2,3,88)==84;\n"
    # facil metade, normal 3/4, super = numero velho
    "ok&=cpuAmeacaAjusta(70,4,0,-3,94)==69;\n"
    "ok&=cpuAmeacaAjusta(70,4,1,-3,94)==68;\n"
    "ok&=cpuAmeacaAjusta(70,12,0,-3,94)==66;\n"
    "ok&=cpuAmeacaAjusta(70,12,1,-3,94)==64;\n"
    # piso/teto: nunca sempre, nunca zero
    "ok&=cpuAmeacaAjusta(8,14,2,-4,70)==3;\n"
    "ok&=cpuAmeacaAjusta(96,14,2,5,97)==97;\n"
    # economia: 3 derruba SDM, 2 super, 1 atrasa
    "lut[1].hp=100;lut[1].maxTimer=0;lut[1].energia=70;\n"
    "ok&=cpuRecursoEconomia(1,20)==2;\n"
    "lut[1].hp=25;ok&=cpuRecursoEconomia(1,20)==3;\n"
    "ok&=cpuRecursoEconomia(1,50)==3;\n"
    "lut[1].energia=90;ok&=cpuRecursoEconomia(1,20)==0;"
    "/* mantem o SDM */\n"
    "lut[1].energia=89;ok&=cpuRecursoEconomia(1,20)==3;\n"
    "lut[1].hp=100;lut[1].energia=65;\n"
    "ok&=cpuRecursoEconomia(1,20)==1;/* quase-super */\n"
    "lut[1].energia=35;ok&=cpuRecursoEconomia(1,20)==0;\n"
    # numeros da economia nivel 3 (dificil)
    "ok&=cpuRecursoAjusta(35,0,3,2,0,-6,70)==17;/* forte */\n"
    "ok&=cpuRecursoAjusta(35,0,2,2,0,-6,70)==23;\n"
    "ok&=cpuRecursoAjusta(70,0,3,2,0,-6,80)==52;/* MAX */\n"
    "ok&=cpuRecursoAjusta(55,0,3,2,0,-3,70)==46;/* kit */\n"
    "ok&=cpuRecursoAjusta(65,0,3,2,0,-2,85)==59;/* cancela */\n"
    # cancel pago: 65->61/57/53, Darkness 55->51/47/43
    "ok&=cpuRecursoAjusta(65,0,0,2,0,-4,90)==65;\n"
    "ok&=cpuRecursoAjusta(65,0,1,2,0,-4,90)==61;\n"
    "ok&=cpuRecursoAjusta(65,0,2,2,0,-4,90)==57;\n"
    "ok&=cpuRecursoAjusta(65,0,3,2,0,-4,90)==53;\n"
    "ok&=cpuRecursoAjusta(55,0,1,2,0,-4,90)==51;\n"
    "ok&=cpuRecursoAjusta(55,0,2,2,0,-4,90)==47;\n"
    "ok&=cpuRecursoAjusta(55,0,3,2,0,-4,90)==43;\n"
    "ok&=cpuRecursoAjusta(20,0,2,0,0,-4,90)==16;/* facil */\n"
    "printf(\"energia harness ok=%d\\n\",ok);"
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
        chk("harness roda (quartos/economia/cancel)",
            run.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
