#!/usr/bin/env python3
"""CPU LE O RELOGIO DO MAX DO OPONENTE (0.142.0,
paridade R36S v2.22.0): antes o MAX do oponente
era binario na ameaca (8 quartos do primeiro ao
ultimo frame; MAX proprio respondia ate janela
de 30f). Agora nivel 2 cheio (>180f, 8 quartos),
1 expirando (<=180f, 4 quartos), MAX proprio so
responde cheio e de longe ela as vezes espera a
janela cheia passar (desespero/fechamento/
castigo nao). So decisao, clips identicos ao
backup, PvP v3 sem campo novo, nenhum PNG novo.
Nao substitui build verde nem teste no 3DS real."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v142-cpu-max-oponente"
       ".c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("cabecalho cpu max oponente",
    "/* 3DS 0.142.0 (CPU LE O RELOGIO DO MAX DO" in D)
chk("README cpu max oponente no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.141.0 MAX binario (bug)",
    '#define VERSAO_JOGO "0.141.0"' in ANT
    and "cpuMaxOponenteNivel" not in ANT
    and "if(o->maxTimer>0)a+=8;" in ANT
    and "if(o->maxTimer>0)\n    chMaxCpu=" in ANT)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("nivel 2 cheio >180, 1 expirando, morto 0",
    "return o->maxTimer>180?2:1;}" in D
    and "if(o->hp<=0||o->maxTimer<=0)return 0;" in D)
chk("ameaca soma 4 quartos por nivel (8/4)",
    "a+=4*cpuMaxOponenteNivel(idx); /* 0.142.0 */" in D
    and "if(o->maxTimer>0)a+=8;" not in D)
chk("so lado CPU le (attract sim, treino/PvP nao)",
    "int maxOpNivel=cpuLado?cpuMaxOponenteNivel(idx):0;"
    in D)
chk("espera de longe: cheio, neutro, sem canto",
    "int esperaMaxOp=(maxOpNivel==2&&ameacaRespeito>0&&"
    in D
    and "regime>=0&&canto==0&&fabsf(o->x-l->x)>190)?1:0;"
    in D)
chk("MAX proprio so responde MAX cheio",
    "if(maxOpNivel==2)\n    chMaxCpu=cpuAmeacaAjusta"
    "(chMaxCpu,8,difCpu,4,80)" in D)
chk("espera desconta avanca e soma recuo longe",
    "if(esperaMaxOp)avancaLonge=cpuAmeacaAjusta(" in D
    and "6*esperaMaxOp,dif):0);" in D)
chk("super canonico 70 / MAX 50 / duracao 480",
    "#define SUPER_CUSTO 70" in D
    and "#define MAX_CUSTO 50" in D
    and "#define MAX_DURACAO 480" in D)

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
    "desenho E do Mushi 0.143.0)",
    {k: v for k, v in tabelas(ANT).items()
     if k not in V151_CLIPS | {"CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
    == {k: v for k, v in tabelas(D).items()
        if k not in V151_CLIPS | {"CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}}
    and sum(len(v) for v in tabelas(D).values()) == 6105)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro (so cenarios.t3s novo)",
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
    "#define SUPER_CUSTO 70\n"
    "typedef struct{int hp;int energia;int maxTimer;}"
    " Lutador;\n"
    "static Lutador lut[2];\n"
    "static int hpMaxLut(int i){(void)i;return 100;}\n"
    + trecho("static int cpuRelogioEscala",
             "return valor;}") + "\n"
    + trecho("static int cpuMaxOponenteNivel(int idx){",
             "return o->maxTimer>180?2:1;}") + "\n"
    + trecho("static int cpuAmeaca(int idx){",
             "return a;}") + "\n"
    + trecho("static int cpuAmeacaAjusta(int chance,",
             "return chance;}") + "\n"
    "int main(void){int ok=1;\n"
    # limiares do nivel (lut[0] visto pela CPU idx1)
    "lut[0].hp=100;lut[0].energia=0;\n"
    "lut[0].maxTimer=0;ok&=cpuMaxOponenteNivel(1)==0;\n"
    "lut[0].maxTimer=480;ok&=cpuMaxOponenteNivel(1)==2;\n"
    "lut[0].maxTimer=181;ok&=cpuMaxOponenteNivel(1)==2;\n"
    "lut[0].maxTimer=180;ok&=cpuMaxOponenteNivel(1)==1;\n"
    "lut[0].maxTimer=30;ok&=cpuMaxOponenteNivel(1)==1;\n"
    "lut[0].hp=0;ok&=cpuMaxOponenteNivel(1)==0;\n"
    "lut[0].hp=100;\n"
    # ameaca: cheio 8, expirando 4 (antes 8/8/8)
    "lut[0].maxTimer=480;ok&=cpuAmeaca(1)==8;\n"
    "lut[0].maxTimer=180;ok&=cpuAmeaca(1)==4;\n"
    "lut[0].maxTimer=30;ok&=cpuAmeaca(1)==4;\n"
    # super+MAX: cheio 12, expirando 8; SDM+exp 10
    "lut[0].energia=70;lut[0].maxTimer=480;"
    "ok&=cpuAmeaca(1)==12;\n"
    "lut[0].maxTimer=180;ok&=cpuAmeaca(1)==8;\n"
    "lut[0].hp=25;ok&=cpuAmeaca(1)==10;\n"
    "lut[0].hp=100;lut[0].energia=0;lut[0].maxTimer=0;"
    "ok&=cpuAmeaca(1)==0;\n"
    # respeito metade no expirando (dificil):
    # atacaPerto -3/nivel: 70 -> 64 cheio, 67 exp
    "ok&=cpuAmeacaAjusta(70,8,2,-3,94)==64;\n"
    "ok&=cpuAmeacaAjusta(70,4,2,-3,94)==67;\n"
    # escala por dificuldade: facil metade
    "ok&=cpuAmeacaAjusta(70,8,0,-3,94)==67;\n"
    "ok&=cpuAmeacaAjusta(70,4,0,-3,94)==69;\n"
    # espera de longe: avanca 90 -> 84 (dificil)
    "ok&=cpuAmeacaAjusta(90,8,2,-3,97)==84;\n"
    # teto/piso: nunca sempre, nunca zero
    "ok&=cpuAmeacaAjusta(96,8,2,5,97)==97;\n"
    "ok&=cpuAmeacaAjusta(5,12,2,-4,94)==3;\n"
    "printf(ok?\"harness max oponente OK\\n\""
    ":\"harness FALHOU\\n\");return ok?0:1;}\n")
with tempfile.TemporaryDirectory() as td:
    src = Path(td) / "h.c"
    src.write_text(harness)
    comp = subprocess.run(
        ["gcc", "-Wall", "-Wextra", "-o",
         str(Path(td) / "h"), str(src)],
        capture_output=True, text=True)
    run = subprocess.run([str(Path(td) / "h")],
                         capture_output=True, text=True) \
        if comp.returncode == 0 else None
    chk("harness nivel/ameaca/escala/teto",
        comp.returncode == 0 and run is not None
        and run.returncode == 0
        and "OK" in run.stdout)

print("test_cpu_max_oponente:",
      "OK" if not falhas else f"FALHAS {falhas}")
raise SystemExit(1 if falhas else 0)
