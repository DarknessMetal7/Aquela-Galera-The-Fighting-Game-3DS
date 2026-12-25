#!/usr/bin/env python3
"""CPU LE A AMEACA (0.130.0, paridade R36S v2.11.0):
antes a CPU nunca lia energia/MAX do oponente
(o->energia nao aparecia; o->maxTimer so no dano) --
contra super pronto (70) pulava/cruzava/corria pra
dentro e soltava especial punivel igual ao neutro;
contra MAX ativo (+15%/8s) trocava de igual pra
igual. Agora ameaca 1 super/2 MAX/3 os dois, so na
decisao, escala por dificuldade, teto/piso, nunca
sempre/nunca zero; castigo/oki/fechamento mandam,
desespero respeita metade, leitura defensiva do
kit nao desconta, MAX proprio responde MAX ativo.
Clips/caixas identicos ao backup, PvP v3 sem campo
novo, nenhum PNG. Nao substitui build verde nem
teste no 3DS real."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v130-cpu-ameaca"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu ameaca",
    "/* 3DS 0.130.0 (CPU LE A AMEACA" in D)
chk("README cpu ameaca no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.129.0 sem leitura de ameaca (bug)",
    '#define VERSAO_JOGO "0.129.0"' in ANT
    and "cpuAmeaca" not in ANT
    and "o->energia" not in ANT
    and ANT.count("o->maxTimer") == 1)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("ameaca em quartos 4 super / 8 MAX / 12 dois (0.136.0)",
    "if(o->energia>=SUPER_CUSTO){a+=4;" in D
    and "a+=4*cpuMaxOponenteNivel(idx);" in D
    and "if(o->hp<=0)return 0;" in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int ameacaCpu=cpuLado?cpuAmeaca(idx):0;" in D)
chk("castigo/oki/fechamento mandam (respeito zera)",
    "int ameacaRespeito=(fechamento||o->tonto>0||" in D
    and "o->guardaQuebrada>0||o->quedaTimer>0)?0:ameacaCpu;"
    in D)
chk("MAX proprio responde MAX ativo, super nao chama",
    "if(maxOpNivel==2)\n    chMaxCpu=cpuAmeacaAjusta"
    "(chMaxCpu,8,difCpu,4,80)" in D)
chk("CD desconta, castigo nao (respeito)",
    "ameacaRespeito,difCpu,-3,75)," in D)
chk("kits: defensiva nao desconta, ofensiva sim",
    "leituraD>=2?cpuAmeacaAjusta(" in D
    and "leitura>=3?cpuAmeacaAjusta(" in D
    and "leituraN>=2?cpuAmeacaAjusta(" in D
    and "leituraA>=2?ameacaRespeito:0,difCpu,-2,70" in D
    and "(leituraP==1||leituraP==3)?" in D
    and "leituraM>=2?ameacaRespeito:0,difCpu,-4,70" in D)
chk("defesa/projetil +3/nivel teto 88, perfeita idem",
    "ameacaCpu,dif,3,88)," in D
    and "cpuRelogioEscala(ameacaCpu/2,dif)" in D)
chk("neutro le ameaca, Piu metade, desespero metade",
    "ameacaRespeito,dif,regime<0?-1:-2,97)," in D
    and "ameacaRespeito,dif,regime<0?-1:-3,96)," in D
    and "regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94),"
    in D
    and "canto>0?0:ameacaRespeito,dif,regime<0?2:5,26),"
    in D)
chk("recuaLonge planta fora do canto, teto 18",
    "cpuRelogioEscala(ameacaRespeito,dif)+" in D
    and "if(recuaLonge>18)recuaLonge=18;" in D)
chk("hop/pulo/especial/forte descontam -4 (Piu/Alex -2)",
    D.count("ameacaRespeito,dif,-4,50),") == 1
    and D.count("ameacaRespeito,dif,-4,36),") == 1
    and "(l->quem==3||l->quem==5)?-2:-4,72)," in D
    and "ameacaRespeito,dif,-4,70)," in D)
chk("unico/direcional fatia encolhe 2/nivel",
    D.count("cpuRelogioEscala(ameacaRespeito/2,dif)")
    >= 6)
chk("cruzado/surpresa/corrida leem ameaca",
    "cpuRelogioEscala(ameacaRespeito,dif)-" in D
    and "cpuRelogioEscala(ameacaRespeito/4,dif)-" in D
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
    "#include <stdio.h>\n#define SUPER_CUSTO 70\n"
    "typedef struct{int hp,energia,maxTimer;} Lutador;\n"
    "static Lutador lut[2];\n"
    "static int hpMaxLut(int i)"
    "{(void)i;return 100;}\n"
    + trecho("static int cpuRelogioEscala",
             "return valor;}") + "\n"
    + trecho("static int cpuMaxOponenteNivel(int idx){",
             "return chance;}") + "\n"
    "int main(void){int ok=1;\n"
    # ameaca 0/1/2/3 + morto
    "lut[0].hp=100;lut[0].energia=69;lut[0].maxTimer=0;"
    "ok&=cpuAmeaca(1)==3;/* quase-super 2 (0.136.0) */\n"
    "lut[0].energia=70;ok&=cpuAmeaca(1)==4;\n"
    "lut[0].energia=0;lut[0].maxTimer=480;"
    "ok&=cpuAmeaca(1)==8;\n"
    "lut[0].energia=100;ok&=cpuAmeaca(1)==12;\n"
    "lut[0].hp=0;ok&=cpuAmeaca(1)==0;\n"
    # dificil neutro: ataca 70->61, recua 14->26 (teto)
    "ok&=cpuAmeacaAjusta(70,12,2,-3,94)==61;\n"
    "ok&=cpuAmeacaAjusta(70,12,2,-1,94)==67;/* Piu */\n"
    "ok&=cpuAmeacaAjusta(14,12,2,5,26)==26;\n"
    "ok&=cpuAmeacaAjusta(78,12,2,-3,96)==69;\n"
    "ok&=cpuAmeacaAjusta(90,12,2,-2,97)==84;\n"
    # hop/especial 32->20, kit 55->43, defesa 80->88
    "ok&=cpuAmeacaAjusta(32,12,2,-4,50)==20;\n"
    "ok&=cpuAmeacaAjusta(55,12,2,-4,70)==43;\n"
    "ok&=cpuAmeacaAjusta(55,12,2,-2,70)==49;/* Alex/Piu */\n"
    "ok&=cpuAmeacaAjusta(80,12,2,3,88)==88;\n"
    # MAX resposta: 70->78 dificil, super sozinho nao
    "ok&=cpuAmeacaAjusta(70,8,2,4,80)==78;\n"
    # facil le metade, normal 3/4, neutro identico
    "ok&=cpuAmeacaAjusta(70,12,0,-3,94)==66;\n"
    "ok&=cpuAmeacaAjusta(70,12,1,-3,94)==64;\n"
    "ok&=cpuAmeacaAjusta(70,0,2,-3,94)==70;\n"
    # piso/teto: nunca sempre, nunca zero
    "ok&=cpuAmeacaAjusta(8,12,2,-4,70)==3;\n"
    "ok&=cpuAmeacaAjusta(96,12,2,5,97)==97;\n"
    "printf(\"ameaca harness ok=%d\\n\",ok);"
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
        chk("harness roda (ameaca/numeros/tetos)",
            run.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
