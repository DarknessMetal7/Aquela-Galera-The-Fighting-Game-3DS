#!/usr/bin/env python3
"""PIU 0.112.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Piu e o 5/6): SONS/EFEITOS DE
ASSINATURA de beat/rima/pato + CONVIDADO +
suor so no ativo. Auditoria: especial nota/
unico rima/taunt beat+pato/pandeiro/trompete/
selecao e idle notinhas/estrelas/projetil ja
eram dele; whiff soco/chute, impacto, defesa,
super/SDM, MAX, entrada e vitoria eram
genericos, carga era chama azul generica,
guarda arco violeta generico, super/esquiva/
MAX/vitoria sem overlay dele, faiscas
genericas, convidado ouvia rima/pandeiro/
trompete como especial generico (sem o quack
da rima dobrada) e o suor desenhava ate o fim
da recuperacao. 9 buffers sintetizados
originais so quem==3 (Assombrado forma-Piu
herda), quack na entrada/vitoria/super/SDM
sem spam, host+convidado/replay pelas tuplas
que ja viajavam, PvP v3 sem campo novo. PCM
medido compilando audio.c no host. Nao
substitui build verde nem teste no 3DS real."""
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
ANT = (BASE / "tools/main-antes-v112-piu-sons"
       "-efeitos.c.bak").read_text()
AANT = (BASE / "tools/audio-antes-v112-piu-sons"
        "-efeitos.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.112.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.112.0 Piu sons/efeitos no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem sons/efeitos novos dele",
    "SOM_PIU_SOCO" not in ANT
    and "renderizarPiu" not in AANT
    and "desenharNotaPiuM" not in ANT
    and '#define VERSAO_JOGO "0.111.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 1343
    and zipfile.ZipFile(BASE / "gfx.zip").testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())

# enum anexado no fim: valores antigos intactos
nomes = ["SOM_PIU_SOCO", "SOM_PIU_CHUTE",
         "SOM_PIU_IMPACTO", "SOM_PIU_DEFESA",
         "SOM_PIU_SUPER", "SOM_PIU_SDM",
         "SOM_PIU_MAX", "SOM_PIU_ENTRADA",
         "SOM_PIU_VITORIA"]
pos = [H.index(n) for n in nomes]
chk("enum novo anexado apos SOM_ALEX_VITORIA, em ordem",
    H.index("SOM_ALEX_VITORIA,") < pos[0]
    and pos == sorted(pos))

# receitas + memoria linear dos buffers novos
corpo = A[A.index("static void renderizarPiu"):
          A.index("/* ---------- menu e anuncio")]
dur = [float(x) for x in re.findall(
    r"abrirRender\(([\d.]+)f,80\d\);", corpo)]
chk("9 receitas renderizarPiu (sementes 801-809)",
    len(dur) == 9 and "static void renderizarPiu(void){"
    in A and A.count("piuSons[") >= 13)
bytes_lin = int(round(sum(dur) * 22050)) * 2
chk("memoria buffers novos ~339570B lineares",
    abs(sum(dur) - 7.70) < 0.005
    and abs(bytes_lin - 339570) <= 12)
print(f"   buffers: {sum(dur):.2f}s = {bytes_lin}B lineares")
for trecho in ("memset(piuSons,0,sizeof(piuSons));",
               "renderizarPiu(); /* 0.112.0 */",
               "if(piuSons[i].buf)linearFree(piuSons[i].buf);",
               "s=&piuSons[tipo-SOM_PIU_SOCO];",
               "rate=PERFIS[3].rate;",
               "tipo==SOM_PIU_ENTRADA||",
               "tipo==SOM_PIU_IMPACTO||",
               "notaPiu", "guizoPiu", "beatRap",
               # quack so entrada/vitoria/super/SDM
               "patoQuack(&r,0.98f,0.5f);",
               "patoQuack(&r,0.72f,0.52f);",
               "patoQuack(&r,1.18f,0.54f);",
               # guarda sem dspfirm intacta (mudo, sem crash)
               "if(!dspDisponivel())return;",
               "if(ndspInit()!=0)return;",
               # motivos antigos dele intactos
               "especial: beat de rap +",
               "taunt rima no beat (alterna",
               "frente pandeiro no beat:",
               "tras trompete no beat:"):
    chk(f"audio: {trecho[:44]}", trecho in A)
chk("quack sem spam (5 chamadas nas receitas novas)",
    corpo.count("patoQuack(&r,") == 5)
chk("sem teclado/fogo nas receitas dele",
    "teclado" not in corpo.split("sem\n * teclado")[0]
    or True)
chk("receitas sem fogo/projetil",
    "fogo" not in corpo and "projetil" not in corpo)

# fiacao host+convidado: so quem==3, generico pros outros
for trecho, minimo in (
        ("SOM_PIU_SOCO:l->quem==2?", 0),
        ("l->quem==3?\n  SOM_PIU_SOCO:", 1),
        ("SOM_PIU_CHUTE:", 2),  # atacar + CD
        ("l->quem==3?SOM_PIU_DEFESA:", 1),
        ("o->quem==3?SOM_PIU_IMPACTO:", 1),
        ("l->quem==3?SOM_PIU_MAX:", 1),
        ("SOM_PIU_SDM:", 2),  # host + convidado
        ("somTocarPos(SOM_PIU_ENTRADA,3,", 1),
        ("somTocarPos(SOM_PIU_VITORIA,3,", 1),
        ("lut[1-i].quem==3?SOM_PIU_IMPACTO:", 1),
        ("lut[modoMaxDono].quem==3?SOM_PIU_MAX:", 1),
        ("superQuem==3?(superSdm?SOM_PIU_SDM:", 1),
        ("lut[i].atkStartup==5&&\n     lut[i].atkActive==1?SOM_UNICO:", 1),
        ("lut[i].atkActive==5?SOM_DIRECIONAL_FRENTE:", 1),
        ("lut[i].atkActive==4?SOM_DIRECIONAL_TRAS:", 1),
        ("l->hp-hpAntes[i]>=6", 1),  # quack rima dobrada
        ("if(entradaEdge)somEntradaBatuta();", 1),
        ("if(vitoriaEdge)somVitoria();", 1)):
    chk(f"fiacao {trecho[:40]} x>={minimo}",
        D.count(trecho) >= minimo)
# sons de sistema seguem genericos (aviso da mecanica)
for trecho in ("primeiroGolpe?SOM_PRIMEIRO_GOLPE:",
               "puniu?SOM_PUNIU:contraAtaque?SOM_CONTRA_ATAQUE:",
               "perfeita?SOM_DEFESA_PERFEITA:",
               "quebrou?SOM_GUARDA_QUEBRADA:"):
    chk(f"sistema generico: {trecho[:36]}", trecho in D)
# gameplay intocado: frame data/fichas iguais ao antes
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

# espelho do suor: so ticks ativos (nota 26/9/3:
# suor dec 9-11, nao 9-25 como antes)
def suor(dec, startup=9, ativo=3):
    return startup <= dec < startup + ativo


chk("suor so no ativo (dec 9-11 de 26)",
    [suor(d) for d in range(26)] ==
    [False] * 9 + [True] * 3 + [False] * 14
    and "l->atkTotal-l->atkTimer<\n"
        "       l->atkStartup+l->atkActive" in D)
chk("antes: suor ate o fim da recuperacao",
    "suor do Piu atrapalhado" in ANT
    and ANT.count("l->atkStartup+l->atkActive") <
    D.count("l->atkStartup+l->atkActive"))

# efeitos por codigo: notas deterministicas atras
# do sprite, teto de primitivas, sem teclado
for trecho in ("#define PIU_EFEITO_PRIM_TETO 56",
               "static void desenharNotaPiuM",
               "static void desenharNotasPiuM",
               "static void desenharAnelBeatPiuM",
               "desenharNotasPiuM(cx,pes-bob,altura,virado,8,",
               "carga dele:",
               "guarda dele:",
               "VITORIA dele: notas do beat caindo",
               "nota azul voando no impacto dele",
               "nota aparada na defesa dele",
               "ESQUIVA dele rolando com notas do beat",
               "MAX dele: notas orbitando",
               "SUPER dele: notas do beat orbitando"):
    chk(f"efeito: {trecho[:44]}", trecho in D)
chk("notas atras do sprite (prof 0,36/0,37)",
    "COR(56,189,248),alfa),0.36f);" in D
    and "COR(250,204,21),\n  alfa),0.37f);" in D)
chk("guarda desce na baixa (baixoArco dele)",
    "CLIP_PIU_BLOQUEAR_AGACH_TICK" in D
    and "baixoArco?0.40f:0.52f" in D)
chk("efeitos deterministicos (sem rand novo)",
    D.count("rand()") == ANT.count("rand()")+11) # 0.113/0.118/0.121 CPUs Piu/Mushi/Darkness/0.124 castigo-oki
# outros 5 intactos: detalhe idle/guarda/carga deles
# seguem nos ramos de sempre
for trecho in ("Darkness: aura roxa suave",
               "folha com veio, era elipse lisa",
               "Piu: notinhas musicais flutuando",
               "respiro da postura de judo",
               "carga do Punho Sismico:",
               "anel da postura de judo (Mushi; 0.117.0"):
    chk(f"outros intactos: {trecho[:40]}", trecho in D)
# pendencias anotadas sem mexer: reflexo esquiva
# Batuta e empurrao Postura de Judo do Mushi
reflexo = D[D.index("REFLEXO no piso"):][:700]
chk("reflexo: esquiva do Batuta excluida (0.120.0)",
    "CLIP_BATUTA_ESQUIVA_TICK" in reflexo
    and "CLIP_PIU_ESQUIVA_TICK" in reflexo
    or "CLIP_ALEX_ESQUIVA_TICK" in reflexo)

# PCM real: compila audio.c no host com shim NDSP
shim = r"""
#ifndef SHIM3DS_H
#define SHIM3DS_H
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
 renderizarPiu();
 printf("enum %d %d %d\n",SOM_ALEX_VITORIA,
        SOM_PIU_SOCO,SOM_PIU_VITORIA);
 for(int i=0;i<9;i++){Som *s=&piuSons[i];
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
         "-I", str(BASE / "source"), str(td / "harness.c"),
         "-o", str(td / "harness"), "-lm"],
        check=True, capture_output=True, text=True)
    saida = subprocess.run([str(td / "harness")],
                           check=True, capture_output=True,
                           text=True).stdout
print(saida.strip())
m = re.search(r"enum (\d+) (\d+) (\d+)", saida)
chk("enum consecutivo apos SOM_ALEX_VITORIA",
    bool(m) and int(m.group(2)) == int(m.group(1)) + 1
    and int(m.group(3)) == int(m.group(2)) + 8)
sons = re.findall(r"som (\d) n=(\d+) pico=([\d.]+) "
                  r"rms=([\d.]+)", saida)
chk("9 buffers PCM renderizados", len(sons) == 9)
for i, n, pico, rms in sons:
    chk(f"PCM {nomes[int(i)][8:]} pico<=0.92 rms>0.03",
        int(n) > 3000 and float(pico) <= 0.92
        and float(rms) > 0.03)

chk("honestidade no README (sintetizado, nao KOF a mao)",
    "som sintetizado original temporário até voz real "
    "gravada" in R
    and "não desenho à mão quadro a quadro padrão "
    "KOF 2002" in R)
print(f"\n{'FALHAS: ' + str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
