#!/usr/bin/env python3
"""CPU LE A VIDA DO OPONENTE POR NIVEL (0.140.0,
paridade R36S v2.20.0): antes, a vida do
oponente so existia em chip (pressao de uma vez:
ataca 70->86, especial 32->50, super +10, forte
+10); a 35/25% decidia identico a vida cheia e
no chip gastava super 65 e MAX 70 no dificil em
quem cai num poke. Agora nivel 1 <=35%, 2 <=25%
(super mata), 3 chip: pressao gradual (ataca
73/76/86, especial 35/38/50, forte 38/41/44,
kit 57/59/61, recuo colado 11/8/8, cancel
67/69/71) e gasto sem overkill (super 57/60/51,
super-cancel 62/65/56, MAX 70/68/64). Pressao
nao entra no SDM pronto, castigo nao passa,
attract espelha, treino/PvP nao sorteiam. So
decisao, clips identicos ao backup, PvP v3 sem
campo novo, nenhum PNG. Nao substitui build
verde nem teste no 3DS real."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v140-cpu-vida-oponente"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu vida oponente",
    "/* 3DS 0.140.0 (CPU LE A VIDA DO OPONENTE" in D)
chk("README cpu vida oponente no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.139.0 sem leitura do oponente (bug)",
    '#define VERSAO_JOGO "0.139.0"' in ANT
    and "cpuVidaOponente" not in ANT
    and "vidaOpPressao" not in ANT
    and "if(fechamento){chSup+=10" in ANT
    and "(fechamento?10:0)" in ANT)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("nivel le o outro lado (mesmos degraus)",
    "static int cpuVidaOponenteNivel(int idx){\n"
    " return cpuVidaNivel(1-idx);}" in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int vidaOpNivel=cpuLado?cpuVidaOponenteNivel(idx):0;"
    in D)
chk("castigo/oki nao passa; SDM pronto respeita",
    "int vidaOpFecha=(o->tonto>0||o->guardaQuebrada>0||"
    in D
    and "int vidaOpPressao=(o->energia>=SUPER_CUSTO&&" in D
    and "vidaOpNivel>=2&&!fechamento)?0:vidaOpFecha;" in D)
chk("degrau 1/2 onde o chip ja esta no pressao",
    "int vidaOpDegrau=vidaOpPressao==3?0:vidaOpPressao;"
    in D)
chk("penhasco do super/forte saiu",
    "chSup+=10" not in D and "(fechamento?10:0)" not in D)
chk("gasto super/MAX/super-cancel com leitura",
    "vidaOpNivel==3?-4:vidaOpNivel==2?5:" in D
    and "(vidaOpNivel==3?-6:vidaOpNivel==2?-2:0)/" in D
    and D.count("vidaOpNivel==3?-4") == 2)
chk("kits dos 6 leem (ofensivo sobe, defensivo desce)",
    D.count("vidaOpPressao,difCpu,leitura") == 5
    and "(leituraP==1||leituraP==3)?1:-1,70)){" in D)
chk("cancel emenda pra fechar (6 sitios)",
    D.count("vidaOpFecha,dif,2,90))") == 6)
chk("neutro+especial degrau (avanca/ataca/recua)",
    D.count("vidaOpDegrau,dif,") == 6
    and "canto>0?0:vidaOpDegrau,dif,-3,26);" in D)
chk("taunt nunca com oponente descendo",
    "vidaNivel==0&&vidaOpNivel==0&&" in D)
chk("corrida fecha de mais longe",
    "4*vidaCuidado-8*vidaOpPressao,dif):0)||" in D)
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

chk("clips identicos ao backup (fora os 12 do desenho C do Piu 0.141.0)",
    {k: v for k, v in tabelas(ANT).items()
     if k not in V151_CLIPS | {"CLIP_PIU_SOCO_TICK_Q","CLIP_PIU_NOTA_TICK_Q","CLIP_PIU_RIMA_TICK_Q","CLIP_PIU_PANDEIRO_TICK_Q","CLIP_PIU_TROMPETE_TICK_Q","CLIP_PIU_SUPER_TICK_Q","CLIP_PIU_SUPER_SEQ_TICK_Q","CLIP_PIU_ENTRADA_TICK_Q","CLIP_PIU_TAUNT_TICK_Q","CLIP_PIU_VITORIA_TICK_Q","CLIP_PIU_IDLE_TICK_Q","CLIP_PIU_MAX_TICK_Q","CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
    == {k: v for k, v in tabelas(D).items()
        if k not in V151_CLIPS | {"CLIP_PIU_SOCO_TICK_Q","CLIP_PIU_NOTA_TICK_Q","CLIP_PIU_RIMA_TICK_Q","CLIP_PIU_PANDEIRO_TICK_Q","CLIP_PIU_TROMPETE_TICK_Q","CLIP_PIU_SUPER_TICK_Q","CLIP_PIU_SUPER_SEQ_TICK_Q","CLIP_PIU_ENTRADA_TICK_Q","CLIP_PIU_TAUNT_TICK_Q","CLIP_PIU_VITORIA_TICK_Q","CLIP_PIU_IDLE_TICK_Q","CLIP_PIU_MAX_TICK_Q","CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
    and sum(len(v) for v in tabelas(D).values()) == 6105)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro (nenhum PNG novo)",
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
    + trecho("static int cpuVidaOponenteNivel(int idx){",
             "return cpuVidaNivel(1-idx);}") + "\n"
    + trecho("static int cpuVidaOponenteAjusta(int chance,",
             "return chance;}") + "\n"
    "int main(void){int ok=1;\n"
    # limiares do oponente (lut[0] visto pela CPU idx1)
    "lut[0].hp=100;ok&=cpuVidaOponenteNivel(1)==0;\n"
    "lut[0].hp=36;ok&=cpuVidaOponenteNivel(1)==0;\n"
    "lut[0].hp=35;ok&=cpuVidaOponenteNivel(1)==1;\n"
    "lut[0].hp=26;ok&=cpuVidaOponenteNivel(1)==1;\n"
    "lut[0].hp=25;ok&=cpuVidaOponenteNivel(1)==2;\n"
    "lut[0].hp=9;ok&=cpuVidaOponenteNivel(1)==2;\n"
    "lut[0].hp=8;ok&=cpuVidaOponenteNivel(1)==3;/* chip */\n"
    "lut[0].hp=0;ok&=cpuVidaOponenteNivel(1)==0;\n"
    # dificil pressao: ataca 70->73/76 (chip no pressao)
    "ok&=cpuVidaOponenteAjusta(70,0,2,3,94)==70;\n"
    "ok&=cpuVidaOponenteAjusta(70,1,2,3,94)==73;\n"
    "ok&=cpuVidaOponenteAjusta(70,2,2,3,94)==76;\n"
    "ok&=cpuVidaOponenteAjusta(70,1,2,2,94)==72;/* Piu */\n"
    # avanca media 78->81/84, especial 32->35/38
    "ok&=cpuVidaOponenteAjusta(78,1,2,3,96)==81;\n"
    "ok&=cpuVidaOponenteAjusta(78,2,2,3,96)==84;\n"
    "ok&=cpuVidaOponenteAjusta(32,1,2,3,72)==35;\n"
    "ok&=cpuVidaOponenteAjusta(32,2,2,3,72)==38;\n"
    # forte 35->38/41/44 (degrau no lugar do +10)
    "ok&=cpuVidaOponenteAjusta(35,1,2,3,70)==38;\n"
    "ok&=cpuVidaOponenteAjusta(35,2,2,3,70)==41;\n"
    "ok&=cpuVidaOponenteAjusta(35,3,2,3,70)==44;\n"
    # kit 55->57/59/61, defensivo 53/51/49, metade
    "ok&=cpuVidaOponenteAjusta(55,1,2,2,70)==57;\n"
    "ok&=cpuVidaOponenteAjusta(55,3,2,2,70)==61;\n"
    "ok&=cpuVidaOponenteAjusta(55,1,2,-2,70)==53;\n"
    "ok&=cpuVidaOponenteAjusta(55,3,2,-2,70)==49;\n"
    "ok&=cpuVidaOponenteAjusta(55,3,2,1,70)==58;/* Alex */\n"
    # CD/cancel 65->67/69/71, garra 55->61 chip
    "ok&=cpuVidaOponenteAjusta(65,1,2,2,90)==67;\n"
    "ok&=cpuVidaOponenteAjusta(65,3,2,2,90)==71;\n"
    "ok&=cpuVidaOponenteAjusta(55,3,2,2,90)==61;\n"
    # recuo colado 14->11/8, media 10->8/6
    "ok&=cpuVidaOponenteAjusta(14,1,2,-3,26)==11;\n"
    "ok&=cpuVidaOponenteAjusta(14,2,2,-3,26)==8;\n"
    "ok&=cpuVidaOponenteAjusta(10,2,2,-2,24)==6;\n"
    # gasto: super 55->57/60/51, cancel 60->62/65/56
    "ok&=cpuVidaOponenteAjusta(55,1,2,2,72)==57;\n"
    "ok&=cpuVidaOponenteAjusta(55,1,2,5,72)==60;\n"
    "ok&=cpuVidaOponenteAjusta(55,1,2,-4,72)==51;\n"
    "ok&=cpuVidaOponenteAjusta(60,1,2,5,72)==65;\n"
    "ok&=cpuVidaOponenteAjusta(60,1,2,-4,72)==56;\n"
    # MAX 70->70/68/64, desespero metade no chip
    "ok&=cpuVidaOponenteAjusta(70,1,2,0,80)==70;\n"
    "ok&=cpuVidaOponenteAjusta(70,1,2,-2,80)==68;\n"
    "ok&=cpuVidaOponenteAjusta(70,1,2,-6,80)==64;\n"
    "ok&=cpuVidaOponenteAjusta(70,1,2,-3,80)==67;\n"
    # facil metade, normal 3/4
    "ok&=cpuVidaOponenteAjusta(70,3,0,3,94)==74;\n"
    "ok&=cpuVidaOponenteAjusta(70,3,1,3,94)==76;\n"
    # piso/teto: nunca sempre, nunca zero
    "ok&=cpuVidaOponenteAjusta(8,3,2,-2,70)==3;\n"
    "ok&=cpuVidaOponenteAjusta(96,3,2,3,97)==97;\n"
    "printf(\"vida oponente harness ok=%d\\n\",ok);"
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
        chk("harness roda (niveis/pressao/gasto)",
            run.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
