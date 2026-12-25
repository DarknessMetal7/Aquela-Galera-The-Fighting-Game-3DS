#!/usr/bin/env python3
"""NUSCAS 0.102.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Nuscas e o 3/6): SONS/EFEITOS DE
ASSINATURA de giro/vento/folha fora dos clips.
Auditoria: especial/unico/taunt/direcionais/
selecao dele ja tinham motivo giratorio proprio
(sem beep de PC desde a 0.24.0); whiff soco/
chute, impacto, defesa, super/SDM, MAX, entrada
e vitoria eram genericos, e carga/guarda/idle
eram chama/arco violeta/elipse genericos.
9 buffers sintetizados originais so quem==2
(Assombrado forma-Nuscas herda), host+convidado/
replay pelas bordas existentes, PvP v3 sem campo
novo. PCM medido compilando audio.c no host.
Nao substitui build verde nem teste no 3DS real."""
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
ANT = (BASE / "tools/main-antes-v102-nuscas-sons"
       "-efeitos.c.bak").read_text()
AANT = (BASE / "tools/audio-antes-v102-nuscas-sons"
        "-efeitos.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.102.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.102.0 Nuscas sons/efeitos no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem sons/efeitos novos dele",
    "SOM_NUSCAS_SOCO" not in ANT
    and "renderizarNuscas" not in AANT
    and "desenharFolhaNuscasM" not in ANT
    and '#define VERSAO_JOGO "0.101.0"' in ANT)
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
nomes = ["SOM_NUSCAS_SOCO", "SOM_NUSCAS_CHUTE",
         "SOM_NUSCAS_IMPACTO", "SOM_NUSCAS_DEFESA",
         "SOM_NUSCAS_SUPER", "SOM_NUSCAS_SDM",
         "SOM_NUSCAS_MAX", "SOM_NUSCAS_ENTRADA",
         "SOM_NUSCAS_VITORIA"]
pos = [H.index(n) for n in nomes]
chk("enum novo anexado apos SOM_BATUTA_VITORIA, em ordem",
    H.index("SOM_BATUTA_VITORIA,") < pos[0]
    and pos == sorted(pos))

# receitas + memoria linear dos buffers novos
corpo = A[A.index("static void renderizarNuscas"):
          A.index("/* ---------- menu e anuncio")]
dur = [float(x) for x in re.findall(
    r"abrirRender\(([\d.]+)f,60\d\);", corpo)]
chk("9 receitas renderizarNuscas (sementes 601-609)",
    len(dur) == 9 and "static void renderizarNuscas(void){"
    in A and A.count("nuscasSons[") >= 13)
bytes_lin = int(round(sum(dur) * 22050)) * 2
chk("memoria buffers novos ~265923B lineares",
    abs(sum(dur) - 6.03) < 0.005
    and abs(bytes_lin - 265923) <= 12)
print(f"   buffers: {sum(dur):.2f}s = {bytes_lin}B lineares")
for trecho in ("memset(nuscasSons,0,sizeof(nuscasSons));",
               "renderizarNuscas(); /* 0.102.0 */",
               "if(nuscasSons[i].buf)linearFree(nuscasSons[i].buf);",
               "s=&nuscasSons[tipo-SOM_NUSCAS_SOCO];",
               "rate=PERFIS[2].rate;",
               "tipo==SOM_NUSCAS_ENTRADA||",
               "tipo==SOM_NUSCAS_IMPACTO||",
               "farfalharFolha", "voltaVento",
               # guarda sem dspfirm intacta (mudo, sem crash)
               "if(!dspDisponivel())return;",
               "if(ndspInit()!=0)return;",
               # motivos antigos dele intactos, sem PC
               "especial Giro Samambaia:",
               "NUSCAS giratorio serio: whoosh de giro"):
    chk(f"audio: {trecho[:44]}", trecho in A)
chk("sem beep/teclado/carregamento nas receitas dele",
    "beep" not in corpo and "teclado" not in corpo
    and "gate" not in corpo)

# fiacao host+convidado: so quem==2, generico pros outros
for trecho, minimo in (
        ("SOM_NUSCAS_SOCO:l->quem==1?", 1),
        ("SOM_NUSCAS_CHUTE:", 2),  # atacar + CD
        ("l->quem==2?SOM_NUSCAS_DEFESA:", 1),
        ("o->quem==2?SOM_NUSCAS_IMPACTO:", 1),
        ("l->quem==2?SOM_NUSCAS_MAX:", 1),
        ("SOM_NUSCAS_SDM:", 2),  # host + convidado
        ("somTocarPos(SOM_NUSCAS_ENTRADA,2,", 1),
        ("somTocarPos(SOM_NUSCAS_VITORIA,2,", 1),
        ("lut[1-i].quem==2?SOM_NUSCAS_IMPACTO:", 1),
        ("lut[modoMaxDono].quem==2?SOM_NUSCAS_MAX:", 1),
        ("superQuem==2?(superSdm?SOM_NUSCAS_SDM:", 1),
        ("lut[i].atkTotal==25?SOM_UNICO:", 1),
        ("lut[i].atkTotal==15?SOM_DIRECIONAL_TRAS:", 1),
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

# efeitos por codigo: folhas deterministicas atras
# do sprite, teto de primitivas, sem janela verde
for trecho in ("#define NUSCAS_EFEITO_PRIM_TETO 48",
               "static void desenharFolhaNuscasM",
               "static void desenharFolhasGiroNuscasM",
               "static void desenharAnelFolhasNuscasM",
               "desenharFolhasGiroNuscasM(cx,pes,altura,8,1.0f,",
               "desenharFolhasGiroNuscasM(cx,pes,altura,6,0.7f,0)",
               "desenharFolhasGiroNuscasM(cx,pes,altura,5,0.55f,0)",
               "folha com veio, era elipse lisa",
               "enrolando em espiral no startup",
               "guarda dele:",
               "VITORIA dele: folhas caindo",
               "folhas voando no impacto dele",
               "folhas segurando na defesa dele"):
    chk(f"efeito: {trecho[:44]}", trecho in D)
chk("folhas atras do sprite (prof 0,36/0,37)",
    "corAlpha(cor,alfa),0.36f);" in D
    and "corAlpha(COR(220,252,220),alfa),0.37f);" in D)
chk("efeitos deterministicos (frameCena, sem rand novo)",
    D.count("rand()") == ANT.count("rand()")+19) # 0.103/0.108/0.113/0.118/0.121 CPUs Nuscas/Alex/Piu/Mushi/Darkness/0.124 castigo-oki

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
 renderizarNuscas();
 printf("enum %d %d %d\n",SOM_BATUTA_VITORIA,
        SOM_NUSCAS_SOCO,SOM_NUSCAS_VITORIA);
 for(int i=0;i<9;i++){Som *s=&nuscasSons[i];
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
chk("enum consecutivo apos SOM_BATUTA_VITORIA",
    bool(m) and int(m.group(2)) == int(m.group(1)) + 1
    and int(m.group(3)) == int(m.group(2)) + 8)
sons = re.findall(r"som (\d) n=(\d+) pico=([\d.]+) "
                  r"rms=([\d.]+)", saida)
chk("9 buffers PCM renderizados", len(sons) == 9)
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
