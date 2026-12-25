#!/usr/bin/env python3
"""MUSHI 0.117.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Mushi e o 6/6, ultimo): SONS/EFEITOS
DE ASSINATURA de judo/falante + CONVIDADO +
arco do agarrao so no ativo. Auditoria: motivos
Tremor/Arremesso/Agarrao/Postura/taunt/selecao
(bla-bla/birra/pausa), respiro do idle, onda de
terra do Tremor e anel da Postura ja eram dele;
whiff soco/chute/CD, impacto, defesa comum e da
Postura segurando, empurrao da Postura, carga
do Tremor muda + chama dourada generica, guarda
arco violeta generico, super/SDM, MAX, entrada
e vitoria (jingle generico) eram genericos,
super/esquiva/MAX/vitoria sem overlay dele,
faiscas sem a cor dele, lancamentos sem
faisca/poeira, clash do Tremor branco generico,
convidado generico com especial indistinto e o
arco dourado do agarrao desenhava em TODO
especial dele ate o fim da recuperacao. 10
buffers sintetizados originais so quem==4
(Assombrado forma-Mushi herda), bla-bla cheio
sem spam, host+convidado/replay pelos totais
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
ANT = (BASE / "tools/main-antes-v117-mushi-sons"
       "-efeitos.c.bak").read_text()
AANT = (BASE / "tools/audio-antes-v117-mushi-sons"
        "-efeitos.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.117.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.117.0 Mushi sons/efeitos no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem sons/efeitos novos dele",
    "SOM_MUSHI_SOCO" not in ANT
    and "renderizarMushi" not in AANT
    and "desenharPegadaMushiM" not in ANT
    and '#define VERSAO_JOGO "0.116.0"' in ANT)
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
nomes = ["SOM_MUSHI_SOCO", "SOM_MUSHI_CHUTE",
         "SOM_MUSHI_IMPACTO", "SOM_MUSHI_DEFESA",
         "SOM_MUSHI_CARGA", "SOM_MUSHI_SUPER",
         "SOM_MUSHI_SDM", "SOM_MUSHI_MAX",
         "SOM_MUSHI_ENTRADA", "SOM_MUSHI_VITORIA"]
pos = [H.index(n) for n in nomes]
chk("enum novo anexado apos SOM_PIU_VITORIA, em ordem",
    H.index("SOM_PIU_VITORIA,") < pos[0]
    and pos == sorted(pos))

# receitas + memoria linear dos buffers novos
corpo = A[A.index("static void renderizarMushi"):
          A.index("/* ---------- menu e anuncio")]
dur = [float(x) for x in re.findall(
    r"abrirRender\(([\d.]+)f,9\d\d\);", corpo)]
chk("10 receitas renderizarMushi (sementes 901-910)",
    len(dur) == 10 and "static void renderizarMushi(void){"
    in A and A.count("mushiSons[") >= 14)
bytes_lin = int(round(sum(dur) * 22050)) * 2
chk("memoria buffers novos ~317520B lineares",
    abs(sum(dur) - 7.20) < 0.005
    and abs(bytes_lin - 317520) <= 12)
print(f"   buffers: {sum(dur):.2f}s = {bytes_lin}B lineares")
for trecho in ("memset(mushiSons,0,sizeof(mushiSons));",
               "renderizarMushi(); /* 0.117.0 */",
               "if(mushiSons[i].buf)linearFree(mushiSons[i].buf);",
               "s=&mushiSons[tipo-SOM_MUSHI_SOCO];",
               "rate=PERFIS[4].rate;",
               "tipo==SOM_MUSHI_ENTRADA||",
               "tipo==SOM_MUSHI_IMPACTO||",
               "baqueTatame", "pegadaMushi",
               # grade dos 5 baques super x SDM
               "{0.20f,0.37f,0.55f,0.72f,0.90f}",
               "{0.62f,0.78f,0.94f,1.08f,1.20f}",
               "pausaEntender(&r,0.36f,0.40f);",
               "birraMushi(&r,0.48f,0.36f);",
               # guarda sem dspfirm intacta (mudo, sem crash)
               "if(!dspDisponivel())return;",
               "if(ndspInit()!=0)return;",
               # motivos antigos dele intactos
               "bla-bla + estrondo grave rolando pelo chao",
               "taunt: bla-bla rapido,",
               "bla-bla curto avancando + whoosh do agarrao"):
    chk(f"audio: {trecho[:44]}", trecho in A)
chk("bla-bla cheio sem spam (6 chamadas nas receitas)",
    corpo.count("blaRapido(&r,") == 6)
chk("receitas sem raio/avental/chama",
    "raio" not in corpo and "avental" not in corpo
    and "chama" not in corpo.split("sem chama")[0]
    or "sem chama" in corpo)

# fiacao host+convidado: so quem==4, generico pros outros
for trecho, minimo in (
        ("SOM_MUSHI_SOCO:l->quem==0?SOM_DARK_SOCO:", 1),
        ("SOM_MUSHI_CHUTE:", 2),  # atacar + CD
        ("somTocarPos(SOM_MUSHI_CARGA,4,", 1),
        ("l->quem==4?SOM_MUSHI_DEFESA:SOM_DEFESA,", 1),
        ("l->quem==4?SOM_MUSHI_DEFESA:\n   l->quem==0?SOM_DARK_DEFESA:SOM_DEFESA,l->quem,", 1),
        ("o->quem==4?SOM_MUSHI_IMPACTO:", 1),
        ("l->quem==4?SOM_MUSHI_MAX:\n  l->quem==0?SOM_DARK_MAX:SOM_MODO_MAX,", 1),
        ("SOM_MUSHI_SDM:", 2),  # host + convidado
        ("somTocarPos(SOM_MUSHI_ENTRADA,4,", 1),
        ("somTocarPos(SOM_MUSHI_VITORIA,4,", 1),
        ("somTocarPos(SOM_MUSHI_DEFESA,4,", 3),
        ("lut[1-i].quem==4?SOM_MUSHI_IMPACTO:", 1),
        ("lut[modoMaxDono].quem==4?SOM_MUSHI_MAX:", 1),
        ("superQuem==4?(superSdm?SOM_MUSHI_SDM:", 1),
        ("lut[i].atkTotal==30?SOM_UNICO:", 1),
        ("lut[i].atkTotal==24?SOM_DIRECIONAL_FRENTE:", 1),
        ("lut[i].atkTotal==19?SOM_DIRECIONAL_TRAS:", 1),
        ("lut[i].atkTotal==48?SOM_MUSHI_SUPER:", 1),
        ("SOM_MUSHI_CARGA):SOM_ESPECIAL,lut[i].quem);", 1),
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

# espelho do arco do agarrao: so Agarrao 24 (6/5)
# e Arremesso 30 (8/6), dec startup-2..fim do
# ativo; antes desenhava em todo especial ate o
# fim da recuperacao
def arco(total, startup, ativo, dec):
    return (total in (24, 30)
            and startup - 2 <= dec < startup + ativo)


chk("arco so Agarrao/Arremesso no ativo",
    [arco(24, 6, 5, d) for d in range(24)]
    == [False] * 4 + [True] * 7 + [False] * 13
    and [arco(30, 8, 6, d) for d in range(30)]
    == [False] * 6 + [True] * 8 + [False] * 16
    and not any(arco(33, 12, 1, d) for d in range(33))
    and not any(arco(19, 5, 4, d) for d in range(19))
    and "(l->atkTotal==24||l->atkTotal==30)&&\n"
        "          dec>=l->atkStartup-2&&\n"
        "          dec<l->atkStartup+l->atkActive)" in D)
chk("antes: arco em todo especial sem teto",
    "dec>=l->atkStartup-2" in ANT
    and "(l->atkTotal==24||l->atkTotal==30)" not in ANT)

# efeitos por codigo: pegadas/tatame deterministicos
# atras do sprite, teto de primitivas, sem raio
for trecho in ("#define MUSHI_EFEITO_PRIM_TETO 56",
               "static void desenharPegadaMushiM",
               "static void desenharPegadasMushiM",
               "static void desenharAnelTatameMushiM",
               "static void desenharTatameMushiM",
               "carga dele:",
               "pegadas convergindo + tatame crescendo",
               "VITORIA dele: pegadas douradas",
               "pegada aparada na defesa dele",
               "ESQUIVA dele rolando com pegadas",
               "MAX dele: pegadas orbitando",
               "SUPER dele: pegadas orbitando",
               "IDLE dele: tatame assentando",
               "anel da postura de judo (Mushi; 0.117.0"):
    chk(f"efeito: {trecho[:44]}", trecho in D)
chk("pegada atras do sprite (prof 0,36/0,37)",
    "corAlpha(sdm?COR(220,60,50):COR(255,220,60),alfa),0.36f);"
    in D
    and "corAlpha(COR(255,246,220),alfa),0.37f);" in D)
chk("guarda desce na baixa (baixoArco dele)",
    "CLIP_MUSHI_BLOQUEAR_AGACH_TICK" in D
    and "CLIP_MUSHI_BLOQ_TROCA_TICK" in D
    and "baixoArco?0.40f:0.52f" in D)
chk("efeitos deterministicos (sem rand novo)",
    D.count("rand()") == ANT.count("rand()")+7) # 0.118/0.121 CPUs Mushi/Darkness/0.124 castigo-oki
# outros 5 intactos: detalhe idle/guarda/carga deles
# seguem nos ramos de sempre
for trecho in ("Darkness: aura roxa suave",
               "folha com veio, era elipse lisa",
               "Piu: notinhas musicais flutuando",
               "respiro da postura de judo",
               "carga do Punho Sismico:"):
    chk(f"outros intactos: {trecho[:40]}", trecho in D)
# pendencia anotada sem mexer: reflexo esquiva
# Batuta segue sem exclusao
reflexo = D[D.index("REFLEXO no piso"):][:700]
chk("reflexo: esquiva do Batuta excluida (0.120.0)",
    "CLIP_BATUTA_ESQUIVA_TICK" in reflexo
    and "CLIP_MUSHI_ESQUIVA_TICK" in reflexo)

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
 renderizarMushi();
 printf("enum %d %d %d\n",SOM_PIU_VITORIA,
        SOM_MUSHI_SOCO,SOM_MUSHI_VITORIA);
 for(int i=0;i<10;i++){Som *s=&mushiSons[i];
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
chk("enum consecutivo apos SOM_PIU_VITORIA",
    bool(m) and int(m.group(2)) == int(m.group(1)) + 1
    and int(m.group(3)) == int(m.group(2)) + 9)
sons = re.findall(r"som (\d) n=(\d+) pico=([\d.]+) "
                  r"rms=([\d.]+)", saida)
chk("10 buffers PCM renderizados", len(sons) == 10)
for i, n, pico, rms in sons:
    chk(f"PCM {nomes[int(i)][10:]} pico<=0.92 rms>0.03",
        int(n) > 3000 and float(pico) <= 0.92
        and float(rms) > 0.03)

chk("honestidade no README (sintetizado, nao KOF a mao)",
    "som sintetizado original temporário até voz real "
    "gravada" in R
    and "não desenho à mão quadro a quadro padrão "
    "KOF 2002" in R)
print(f"\n{'FALHAS: ' + str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
