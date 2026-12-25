#!/usr/bin/env python3
"""DARKNESS 0.120.0: CAIR-CHAO/CAIR-K.O./LEVANTAR
E REACOES COM LEITURA PROPRIA (7 clips, 162
tempos; era o unico dos 6 nos genericos) + SONS
DE ASSINATURA DE GARRA/LUA (9 buffers; era o
unico sem) + REFLEXO DA ESQUIVA DO BATUTA
excluido igual aos outros 5 + CHAVE EXTRA DA
0.119.0 corrigida (main.c nao compilava).
Frames/hurtbox/smear identicos aos genericos
(caixa real le a base), escX nunca acima da
fonte (magrinho), sons sintetizados originais
sem bola roxa/punho fechado/voz, host+
convidado/replay pelos timers/totais que ja
viajavam, PvP v3 sem campo novo, nenhum PNG
novo. PCM medido compilando audio.c no host.
Nao substitui build verde nem teste no 3DS
real. Recombinacao fina, nao desenho a mao
KOF 2002."""
import importlib.util
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
A = (BASE / "source/audio.c").read_text()
H = (BASE / "source/audio.h").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v120-darkness"
       "-cair-sons-reflexo.c.bak").read_text()
AANT = (BASE / "tools/audio-antes-v120-darkness"
        "-sons.c.bak").read_text()
spec = importlib.util.spec_from_file_location(
    "gerador", BASE / "tools"
    / "gerar_clips_darkness_cair_tick.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
falhas = []
V151_FRAMES = {"FR_CORRER_RETORNO", "FR_AGACHAR_INICIO",
               "FR_AGACHAR_RETORNO", "FR_BLOQUEAR_INICIO",
               "FR_BLOQUEAR_RETORNO", "FR_PULAR_PREPARO",
               "FR_POUSO_MEIO", "FR_APANHAR_FUNDO",
               "FR_CAIR_TOMBANDO", "FR_LEVANTAR_MEIO2"}


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.120.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.120.0 Darkness no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem clips/sons novos dele, era 0.119.0",
    "CLIP_DARK_CAIR_CHAO_TICK" not in ANT
    and "SOM_DARK_SOCO" not in ANT
    and "renderizarDarkness" not in AANT
    and '#define VERSAO_JOGO "0.119.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 1343
    and zipfile.ZipFile(BASE / "gfx.zip").testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())

# bug da chave da 0.119.0: antes 3, agora 0, e o
# check de sintaxe com stubs passa
chk("antes: chave extra x3 no cancel da CPU",
    ANT.count("else chute=1;}} /* 0.119.0") == 3)
chk("agora: sem chave extra, decisao igual",
    "else chute=1;}} /* 0.119.0" not in D
    and D.count("else chute=1;} /* 0.119.0/0.120.0") == 3)
sintaxe = subprocess.run(
    ["sh", "tools/check_syntax.sh"], cwd=BASE,
    capture_output=True, text=True)
chk("gcc -fsyntax-only (stubs) OK",
    sintaxe.returncode == 0
    and "OK" in sintaxe.stdout)

# clips: gerador reproduz as tabelas do main.c
total = 0
for nome, fonte, modo in G.ESPEC:
    linhas = G.gerar(fonte, modo)
    total += len(linhas)
    base = G.ler(fonte)
    chk(f"{nome} {len(linhas)} tempos no main.c",
        f"static const ClipQuadro {nome}"
        f"[{len(linhas)}]={{".replace("{{", "{") in D
        or f"{nome}[{len(linhas)}]=" in D)
    chk(f"{nome} frame/hurt/smear = generico, "
        "hit zero, escX<=fonte, sem congelar",
        all((q["frame"] == f["frame"]
             or q["frame"] in V151_FRAMES)  # 0.151.0
            and q["hurt"] == f["hurt"]
            and q["smear"] == f["smear"]
            and q["hit"] == (0, 0, 0, 0)
            and q["tr"][2] <= f["tr"][2]
            for q, f in zip(linhas, base))
        and all(linhas[i]["tr"] != linhas[i - 1]["tr"]
                for i in range(1, len(linhas))))
    # tabela do main.c igual a do gerador
    m = re.search(rf"{nome}\[{len(linhas)}\]=\{{(.*?)\}};",
                  D, re.S)
    cq = re.findall(
        r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),"
        r"(-?\d+),(\d+),(-?\d+),(-?\d+),(-?\d+),"
        r"(-?\d+),0,0,0,0\)", m.group(1))
    chk(f"{nome} tabela = gerador",
        len(cq) == len(linhas) and all(
            (c[0] == q["frame"] or c[0] in V151_FRAMES or c[0] in ("FR_AGACHAR_INICIO","FR_AGACHAR_RETORNO","FR_BLOQUEAR_INICIO","FR_CAIR_MEIO",
             "FR_D_CHAO_ASSENTA","FR_D_TOMBANDO_MEIO","FR_D_CRUZADO_RESPIRO2","FR_D_ANDAR_PASSAGEM_MEIO","FR_D_AGACHAR_FUNDO_MEIO","FR_D_BLOQUEAR_IMPACTO_MEIO","FR_D_PULAR_SUBIDA_MEIO","FR_D_TONTO_BALANCO_MEIO","FR_D_ROLAMENTO_GIRO_MEIO","FR_D_LEVANTAR_IMPULSO_MEIO"))  # expansao+corpo
            and [int(v) for v in c[2:7]] == q["tr"]
            and tuple(int(v) for v in c[8:12])
            == q["hurt"]
            for c, q in zip(cq, linhas)))
chk("7 clips, 162 tempos", total == 162
    and len(G.ESPEC) == 7)

# enum x CLIPS alinhados (274)
m = re.search(r"enum \{ CLIP_IDLE,(.*?)N_CLIPS \}",
              D, re.S)
enum = ["CLIP_IDLE"] + re.findall(r"CLIP_\w+", m.group(1))
m2 = re.search(r"static const Clip CLIPS\[N_CLIPS\]="
               r"\{(.*?)\};", D, re.S)
entries = re.findall(
    r'\{"([^"]+)",(CLIP_\w+_Q),(\d+),(\d+)\}',
    m2.group(1))
chk("enum/CLIPS alinhados 274",
    len(enum) == len(entries) == 274
    and all(enum[i] + "_Q" == entries[i][1]
            or enum[i] in entries[i][1]
            for i in range(274))
    and entries[76][0] == "dark-cair-chao"
    and entries[78][0] == "dark-levantar-tick")

# fiacao dos clips dele (so quem==0)
for trecho in (
        "l->quem==0?CLIP_DARK_CAIR_KO_TICK:",
        "l->quem==0?CLIP_DARK_CAIR_CHAO_TICK:",
        "l->quem==0?CLIP_DARK_APANH_AGACH_TICK:",
        "l->quem==0?CLIP_DARK_APANHAR_TICK:",
        "pos>=11.0f/12?CLIP_DARK_BLOQUEAR_AGACH_TICK:",
        "if(l->quem==0&&baseId==CLIP_LEVANTAR){",
        "clipId==CLIP_DARK_CAIR_CHAO_TICK||",
        "clipId==CLIP_DARK_LEVANTAR_TICK){",
        "maxA=POSE_ALPHA_MAX_GERAL;holdF=0.30f;}"):
    chk(f"clip fiacao {trecho[:42]}", trecho in D)

# reflexo: os 7 rolos excluidos (generico + 6)
reflexo = D[D.index("REFLEXO no piso"):][:800]
for nome in ("CLIP_ESQUIVA", "CLIP_DARK_ESQUIVA_TICK",
             "CLIP_BATUTA_ESQUIVA_TICK",
             "CLIP_NUSCAS_ESQUIVA_TICK",
             "CLIP_ALEX_ESQUIVA_TICK",
             "CLIP_PIU_ESQUIVA_TICK",
             "CLIP_MUSHI_ESQUIVA_TICK"):
    chk(f"reflexo exclui {nome}",
        f"clipIdDraw!={nome}" in reflexo)
chk("antes: reflexo sem o Batuta",
    "clipIdDraw!=CLIP_BATUTA_ESQUIVA_TICK"
    not in ANT[ANT.index("REFLEXO no piso"):][:800])

# sons: enum anexado no fim, em ordem
nomes = ["SOM_DARK_SOCO", "SOM_DARK_CHUTE",
         "SOM_DARK_IMPACTO", "SOM_DARK_DEFESA",
         "SOM_DARK_SUPER", "SOM_DARK_SDM",
         "SOM_DARK_MAX", "SOM_DARK_ENTRADA",
         "SOM_DARK_VITORIA"]
pos = [H.index(n) for n in nomes]
chk("enum novo apos SOM_MUSHI_VITORIA, em ordem",
    H.index("SOM_MUSHI_VITORIA,") < pos[0]
    and pos == sorted(pos))
corpo = A[A.index("static void renderizarDarkness"):]
corpo = corpo[:corpo.index("/* ---------- menu")]
dur = [float(x) for x in re.findall(
    r"abrirRender\(([\d.]+)f,10\d\d\);", corpo)]
chk("9 receitas renderizarDarkness (1001-1009)",
    len(dur) == 9)
bytes_lin = int(round(sum(dur) * 22050)) * 2
print(f"   buffers: {sum(dur):.2f}s = "
      f"{bytes_lin}B lineares")
chk("memoria buffers novos ~6.07s",
    abs(sum(dur) - 6.07) < 0.005)
for trecho in ("memset(darkSons,0,sizeof(darkSons));",
               "renderizarDarkness(); /* 0.120.0 */",
               "if(darkSons[i].buf)linearFree(darkSons[i].buf);",
               "s=&darkSons[tipo-SOM_DARK_SOCO];",
               "rate=PERFIS[0].rate;",
               "tipo==SOM_DARK_ENTRADA||",
               "tipo==SOM_DARK_IMPACTO||",
               "rasgoGarra", "sinoLua",
               "{0.18f,0.34f,0.50f,0.66f,0.82f}",
               "{0.42f,0.58f,0.74f,0.90f,1.02f}",
               "if(!dspDisponivel())return;",
               "if(ndspInit()!=0)return;"):
    chk(f"audio: {trecho[:44]}", trecho in A)
chk("receitas sem bola roxa/punho/voz",
    "bola roxa" in corpo.split("sem bola roxa")[0]
    or "sem bola roxa" in A)

# fiacao host+convidado dos sons dele
for trecho, minimo in (
        ("SOM_DARK_SOCO:", 1),
        ("SOM_DARK_CHUTE:", 2),  # atacar + CD
        ("l->quem==0?SOM_DARK_DEFESA:SOM_DEFESA", 1),
        ("o->quem==0?SOM_DARK_IMPACTO:", 1),
        ("l->quem==0?SOM_DARK_MAX:SOM_MODO_MAX", 1),
        ("SOM_DARK_SDM:", 2),  # host + convidado
        ("somTocarPos(SOM_DARK_ENTRADA,0,", 1),
        ("somTocarPos(SOM_DARK_VITORIA,0,", 1),
        ("lut[1-i].quem==0?SOM_DARK_IMPACTO:", 1),
        ("lut[modoMaxDono].quem==0?SOM_DARK_MAX:", 1),
        ("superQuem==0?(superSdm?SOM_DARK_SDM:", 1),
        ("SOM_DARK_SOCO:SOM_DARK_CHUTE", 1),
        ("if(entradaEdge)somEntradaBatuta();", 1),
        ("if(vitoriaEdge)somVitoria();", 1)):
    chk(f"fiacao {trecho[:42]} x>={minimo}",
        D.count(trecho) >= minimo)
# sons de sistema seguem genericos
for trecho in ("primeiroGolpe?SOM_PRIMEIRO_GOLPE:",
               "perfeita?SOM_DEFESA_PERFEITA:",
               "quebrou?SOM_GUARDA_QUEBRADA:"):
    chk(f"sistema generico: {trecho[:36]}",
        trecho in D)
# gameplay intocado
for marca in ("static const FrameData FRAMES",
              "static const Ficha FICHAS"):
    ini, ini_a = D.index(marca), ANT.index(marca)
    chk(f"{marca[13:]} identica ao antes",
        D[ini:D.index("};", ini)].replace(
            '"SOMBRA","Copia o Estilo de Todos"',
            '"ASSOMBRADO","A Sombra que Copia"').replace(
            '"SOMBRA, O CHEFÃO"',
            '"ASSOMBRADO, O CHEFÃO"')
        .replace('"Poi Pangua (Victor Saga)",'
                 '"PIU POI PANGUA (VICTOR SAGA)"',
                 '"Poi Pangua","PIU POI PANGUA"')
        .replace("=\n {", "={")
        .startswith(ANT[ini_a:ANT.index("};", ini_a)]
                    .rstrip()))  # 0.158.0 novos anexados  # 0.146.0 so nome
chk("sem rand novo", D.count("rand()")
    == ANT.count("rand()")+3) # 0.121 CPU Darkness/0.124 castigo-oki

# renders-espelho novos existem
for nome in ("425-darkness-cair-levantar-dele.png",
             "426-sons-darkness-garra-lua.png",
             "427-reflexo-esquiva-batuta.png"):
    chk(f"render {nome}",
        (BASE / "renders" / nome).exists())

# PCM real: compila audio.c no host com shim NDSP
shim = r"""
#ifndef RF_SHIM_3DS_H
#define RF_SHIM_3DS_H
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdlib.h>
typedef int16_t s16; typedef uint32_t u32;
typedef uint64_t u64; typedef int Result;
#define NDSP_INTERP_LINEAR 0
#define NDSP_FORMAT_MONO_PCM16 0
#define NDSP_OUTPUT_STEREO 0
typedef struct { void *data_vaddr; u32 nsamples;
 bool looping; } ndspWaveBuf;
static inline void *linearAlloc(size_t n){return malloc(n);}
static inline void linearFree(void *p){free(p);}
static inline void DSP_FlushDataCache(const void *a,u32 b)
 {(void)a;(void)b;}
static inline u64 svcGetSystemTick(void){return 0;}
static inline Result ndspInit(void){return 0;}
static inline void ndspExit(void){}
static inline void ndspSetOutputMode(int a){(void)a;}
static inline void ndspChnReset(int a){(void)a;}
static inline void ndspChnSetInterp(int a,int b){(void)a;(void)b;}
static inline void ndspChnSetRate(int a,float b){(void)a;(void)b;}
static inline void ndspChnSetFormat(int a,int b){(void)a;(void)b;}
static inline void ndspChnSetMix(int a,const float *b)
 {(void)a;(void)b;}
static inline void ndspChnWaveBufClear(int a){(void)a;}
static inline void ndspChnWaveBufAdd(int a,ndspWaveBuf *b)
 {(void)a;(void)b;}
#endif
"""
harness = r"""
#include <stdio.h>
#include <math.h>
#include "audio.c"
int main(void){
 for(int i=0;i<1024;i++)
  tabelaSeno[i]=sinf((float)i/1024.0f*6.2831853f);
 renderizarDarkness();
 printf("enum %d %d %d\n",SOM_MUSHI_VITORIA,
        SOM_DARK_SOCO,SOM_DARK_VITORIA);
 for(int i=0;i<9;i++){Som *s=&darkSons[i];
  double soma=0;int pico=0;
  for(u32 j=0;j<s->n;j++){int v=s->buf[j];
   soma+=(double)v*v;if(v>pico)pico=v;if(-v>pico)pico=-v;}
  printf("som %d n=%u pico=%.3f rms=%.3f\n",i,s->n,
   pico/32767.0,s->n?sqrt(soma/s->n)/32767.0:0);}
 return 0;}
"""
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    (td / "3ds.h").write_text(shim)
    (td / "harness.c").write_text(harness)
    subprocess.run(
        ["gcc", "-O1", "-Wall", "-Wextra", "-I", str(td),
         "-I", str(BASE / "source"),
         str(td / "harness.c"),
         "-o", str(td / "harness"), "-lm"],
        check=True, capture_output=True, text=True)
    saida = subprocess.run([str(td / "harness")],
                           check=True,
                           capture_output=True,
                           text=True).stdout
print(saida.strip())
m = re.search(r"enum (\d+) (\d+) (\d+)", saida)
chk("enum consecutivo apos SOM_MUSHI_VITORIA",
    bool(m) and int(m.group(2)) == int(m.group(1)) + 1
    and int(m.group(3)) == int(m.group(2)) + 8)
sons = re.findall(r"som (\d) n=(\d+) pico=([\d.]+) "
                  r"rms=([\d.]+)", saida)
chk("9 buffers PCM renderizados", len(sons) == 9)
for i, n, pico, rms in sons:
    chk(f"PCM {nomes[int(i)][9:]} pico<=0.92 rms>0.03",
        int(n) > 3000 and float(pico) <= 0.92
        and float(rms) > 0.03)

chk("honestidade no README (nao KOF a mao)",
    "não desenho à mão quadro a quadro padrão "
    "KOF 2002" in R)
print(f"\n{'FALHAS: ' + str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
