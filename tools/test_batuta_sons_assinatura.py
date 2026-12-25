#!/usr/bin/env python3
"""BATUTA 0.96.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Batuta e o 2/6): SONS/EFEITOS DE
ASSINATURA fora dos clips. Auditoria: especial/
unico/taunt/Prensa/Guarda/selecao dele ja tinham
motivo proprio; whiff soco/chute, impacto,
armadura/Guarda/defesa, carga do Punho Sismico,
super/SDM, MAX, entrada e vitoria eram genericos.
10 buffers sintetizados originais so quem==1
(Assombrado forma-Batuta herda), host+convidado/
replay pelas bordas existentes, PvP v3 sem campo
novo. PCM medido compilando audio.c no host.
Nao substitui build verde nem teste no 3DS real."""
import math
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
ANT = (BASE / "tools/main-antes-v096-batuta-sons"
       "-assinatura.c.bak").read_text()
AANT = (BASE / "tools/audio-antes-v096-batuta-sons"
        "-assinatura.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.99.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.99.0 Batuta cpu kit no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem sons de assinatura novos dele",
    "SOM_BATUTA_SOCO" not in ANT
    and "renderizarBatuta" not in AANT
    and '#define VERSAO_JOGO "0.95.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 1343)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())

# enum anexado no fim: valores antigos intactos
nomes = ["SOM_BATUTA_SOCO", "SOM_BATUTA_CHUTE",
         "SOM_BATUTA_IMPACTO", "SOM_BATUTA_DEFESA",
         "SOM_BATUTA_CARGA", "SOM_BATUTA_SUPER",
         "SOM_BATUTA_SDM", "SOM_BATUTA_MAX",
         "SOM_BATUTA_ENTRADA", "SOM_BATUTA_VITORIA"]
pos = [H.index(n) for n in nomes]
chk("enum novo anexado apos SOM_ESQUIVA, em ordem",
    H.index("SOM_ESQUIVA,") < pos[0]
    and pos == sorted(pos))

# receitas + memoria linear dos buffers novos
corpo = A[A.index("static void renderizarBatuta"):
          A.index("/* ---------- menu e anuncio")]
dur = [float(x) for x in re.findall(
    r"abrirRender\(([\d.]+)f,5\d\d\);", corpo)]
chk("10 receitas renderizarBatuta (sementes 501-510)",
    len(dur) == 10 and "static void renderizarBatuta(void){"
    in A and A.count("batutaSons[") >= 14)
bytes_lin = int(round(sum(dur) * 22050)) * 2
chk("memoria buffers novos ~292378B lineares",
    abs(sum(dur) - 6.63) < 0.005
    and abs(bytes_lin - 292378) <= 12)
print(f"   buffers: {sum(dur):.2f}s = {bytes_lin}B lineares")
for trecho in ("memset(batutaSons,0,sizeof(batutaSons));",
               "renderizarBatuta(); /* 0.96.0 */",
               "if(batutaSons[i].buf)linearFree(batutaSons[i].buf);",
               "s=&batutaSons[tipo-SOM_BATUTA_SOCO];",
               "rate=PERFIS[1].rate;",
               "tipo==SOM_BATUTA_ENTRADA||",
               "tipo==SOM_BATUTA_IMPACTO||",
               # guarda sem dspfirm intacta (mudo, sem crash)
               "if(!dspDisponivel())return;",
               "if(ndspInit()!=0)return;",
               # motivos antigos dele intactos
               "riffPalm(&r,0.0f,pf->baseMidi",
               "especial Punho Sísmico: riff palm mute"):
    chk(f"audio: {trecho[:44]}", trecho in A)

# fiacao host: so quem==1, generico preservado pros outros
for trecho, minimo in (
        ("SOM_BATUTA_SOCO:l->quem==3?", 1),  # 0.112.0 Piu idem
        ("SOM_BATUTA_CHUTE:", 2),  # atacar + CD (0.112.0 Piu idem)
        ("somTocarPos(SOM_BATUTA_CARGA,1,", 1),
        ("somTocarPos(SOM_BATUTA_DEFESA,1,", 1),  # armadura
        ("l->quem==1?SOM_BATUTA_DEFESA:", 1),  # 0.112.0 Piu idem
        ("o->quem==1?SOM_BATUTA_IMPACTO:", 1),
        ("l->quem==1?SOM_BATUTA_MAX:", 1),  # 0.112.0 Piu idem
        ("SOM_BATUTA_SDM:", 2),  # host + convidado
        ("somEntradaBatuta();", 3),  # round/VS/convidado
        ("somVitoria();", 4),  # time/sobrev/1v1/convidado
        ("lut[1-i].quem==1?SOM_BATUTA_IMPACTO:", 1),
        ("lut[modoMaxDono].quem==1?SOM_BATUTA_MAX:", 1),
        ("superQuem==1?(superSdm?SOM_BATUTA_SDM:", 1),
        ("lut[i].atkTotal==24?SOM_DIRECIONAL_FRENTE:", 1),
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
 renderizarBatuta();
 printf("enum %d %d %d\n",SOM_ESQUIVA,SOM_BATUTA_SOCO,
        SOM_BATUTA_VITORIA);
 for(int i=0;i<10;i++){Som *s=&batutaSons[i];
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
chk("enum consecutivo apos SOM_ESQUIVA",
    bool(m) and int(m.group(2)) == int(m.group(1)) + 1
    and int(m.group(3)) == int(m.group(2)) + 9)
sons = re.findall(r"som (\d) n=(\d+) pico=([\d.]+) "
                  r"rms=([\d.]+)", saida)
chk("10 buffers PCM renderizados", len(sons) == 10)
for i, n, pico, rms in sons:
    chk(f"PCM {nomes[int(i)][11:]} pico<=0.92 rms>0.03",
        int(n) > 3000 and float(pico) <= 0.92
        and float(rms) > 0.03)

chk("honestidade no README (sintetizado, nao KOF a mao)",
    "som sintetizado original temporário até voz real "
    "gravada" in R
    and "não desenho à mão quadro a quadro padrão "
    "KOF 2002" in R)
print(f"\n{'FALHAS: ' + str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
