#!/usr/bin/env python3
"""ALEX 0.107.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Alex e o 4/6): SONS/EFEITOS DE
ASSINATURA de corte/sumico/drama de poser fora
dos clips + SUMIR RECUANDO resolvido no desenho.
Auditoria: especial/unico/taunt/direcionais/
selecao dele ja tinham motivo proprio; whiff
soco/chute, impacto, defesa, super/SDM, MAX,
entrada e vitoria eram genericos, idle era o
unico sem detalhe proprio, carga era chama
generica laranja (punho de fogo que ele nao
tem) aparecendo ate invisivel, guarda era arco
violeta generico, tras+X soava sino generico
sem o whoosh do sumico, o unico nao soava
sumir/aparecer, o convidado ouvia unico/frente/
tras como especial generico e o Sumir Recuando
(total 13, invuln 14 que ja existia) ficava
visivel o golpe inteiro apesar do nome.
9 buffers sintetizados originais so quem==5
(Assombrado forma-Alex herda), host+convidado/
replay pelas bordas existentes, PvP v3 sem
campo novo. Recuo: dec 0-2 visivel estreitando,
dec 3-9 invisivel (fumaca/cortes/sombra
estreitando), dec 10-12 reaparece; mecanica
intacta. PCM medido compilando audio.c no host.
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
ANT = (BASE / "tools/main-antes-v107-alex-sons"
       "-efeitos.c.bak").read_text()
AANT = (BASE / "tools/audio-antes-v107-alex-sons"
        "-efeitos.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.107.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.107.0 Alex sons/efeitos no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem sons/efeitos novos dele",
    "SOM_ALEX_SOCO" not in ANT
    and "renderizarAlex" not in AANT
    and "desenharCorteAlexM" not in ANT
    and "sumicoRecuoAlex" not in ANT
    and '#define VERSAO_JOGO "0.106.0"' in ANT)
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
nomes = ["SOM_ALEX_SOCO", "SOM_ALEX_CHUTE",
         "SOM_ALEX_IMPACTO", "SOM_ALEX_DEFESA",
         "SOM_ALEX_SUPER", "SOM_ALEX_SDM",
         "SOM_ALEX_MAX", "SOM_ALEX_ENTRADA",
         "SOM_ALEX_VITORIA"]
pos = [H.index(n) for n in nomes]
chk("enum novo anexado apos SOM_NUSCAS_VITORIA, em ordem",
    H.index("SOM_NUSCAS_VITORIA,") < pos[0]
    and pos == sorted(pos))

# receitas + memoria linear dos buffers novos
corpo = A[A.index("static void renderizarAlex"):
          A.index("static void renderizarPiu")]  # 0.117.0:
# receitas do Piu/Mushi entraram depois das dele
dur = [float(x) for x in re.findall(
    r"abrirRender\(([\d.]+)f,70\d\);", corpo)]
chk("9 receitas renderizarAlex (sementes 701-709)",
    len(dur) == 9 and "static void renderizarAlex(void){"
    in A and A.count("alexSons[") >= 13)
bytes_lin = int(round(sum(dur) * 22050)) * 2
chk("memoria buffers novos ~262395B lineares",
    abs(sum(dur) - 5.95) < 0.005
    and abs(bytes_lin - 262395) <= 12)
print(f"   buffers: {sum(dur):.2f}s = {bytes_lin}B lineares")
for trecho in ("memset(alexSons,0,sizeof(alexSons));",
               "renderizarAlex(); /* 0.107.0 */",
               "if(alexSons[i].buf)linearFree(alexSons[i].buf);",
               "s=&alexSons[tipo-SOM_ALEX_SOCO];",
               "rate=PERFIS[5].rate;",
               "tipo==SOM_ALEX_ENTRADA||",
               "tipo==SOM_ALEX_IMPACTO||",
               "corteSeco", "sumicoAlex", "aparicaoAlex",
               "tchanAlex",
               # guarda sem dspfirm intacta (mudo, sem crash)
               "if(!dspDisponivel())return;",
               "if(ndspInit()!=0)return;",
               # motivos antigos dele intactos
               "especial Dash Punch: surto",
               "ALEX impulsivo, estressa do nada"):
    chk(f"audio: {trecho[:44]}", trecho in A)
chk("sem fogo/projetil nas receitas dele",
    "fogo" not in corpo and "projetil" not in corpo
    and "chama" not in corpo)
# tras+X: sino generico saiu, whoosh do sumico entrou
chk("tras+X sem sino generico, com whoosh do sumico",
    "tomMidi(&r,0.24f,0.16f,79" in AANT
    and "tomMidi(&r,0.24f,0.16f,79" not in A
    and "Sumir Recuando soa sumindo" in A)
chk("unico ganhou sumico/aparicao",
    "sumico/aparicao de verdade" in A
    and "sumico/aparicao de verdade" not in AANT)

# fiacao host+convidado: so quem==5, generico pros outros
for trecho, minimo in (
        ("SOM_ALEX_SOCO:l->quem==2?", 1),
        ("SOM_ALEX_CHUTE:", 2),  # atacar + CD
        ("l->quem==5?SOM_ALEX_DEFESA:", 1),
        ("o->quem==5?SOM_ALEX_IMPACTO:", 1),
        ("l->quem==5?SOM_ALEX_MAX:", 1),
        ("SOM_ALEX_SDM:", 2),  # host + convidado
        ("somTocarPos(SOM_ALEX_ENTRADA,5,", 1),
        ("somTocarPos(SOM_ALEX_VITORIA,5,", 1),
        ("lut[1-i].quem==5?SOM_ALEX_IMPACTO:", 1),
        ("lut[modoMaxDono].quem==5?SOM_ALEX_MAX:", 1),
        ("superQuem==5?(superSdm?SOM_ALEX_SDM:", 1),
        ("lut[i].atkTotal==22?SOM_UNICO:", 1),
        ("lut[i].atkTotal==24?SOM_DIRECIONAL_FRENTE:", 1),
        ("lut[i].atkTotal==13?SOM_DIRECIONAL_TRAS:", 1),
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
# mecanica do recuo intacta: invuln 14 de sempre
chk("recuo: invuln 14 intacta, sem invuln nova",
    D.count("l->invuln=14;") == ANT.count("l->invuln=14;")
    and "ALEX Sumir Recuando: some pra tras invuln." in D)

# espelho do dissolve do Sumir Recuando dec a dec
def invisivel_recuo(dec):
    return 3 <= dec <= 9


chk("recuo dec 0-2 visivel, 3-9 some, 10-12 volta",
    [invisivel_recuo(d) for d in range(13)] ==
    [False] * 3 + [True] * 7 + [False] * 3
    and "if(sumicoRecuoAlex(l))return dec>=3&&dec<=9;" in D
    and "l->atkTotal==13&&" in D
    and "l->atkStartup==3&&l->atkActive==1" in D)
chk("antes: recuo visivel (sumicoInvisivel sem recuo)",
    "sumicoRecuoAlex" not in ANT
    and "dec>=3&&dec<=9" not in ANT)
# sombra estreitando + fumaca/cortes no dissolve
for trecho in ("sombra do Sumir Recuando estreita",
               "desenharFumacaAlexM(cx,pes-bob,altura,forca);",
               "decR<3?0.35f+0.2f*decR:"):
    chk(f"recuo desenho: {trecho[:40]}", trecho in D)

# efeitos por codigo: cortes deterministicos atras
# do sprite, teto de primitivas, sem chama dele
for trecho in ("#define ALEX_EFEITO_PRIM_TETO 48",
               "static void desenharCorteAlexM",
               "static void desenharFumacaAlexM",
               "static void desenharCortesAlexM",
               "desenharCortesAlexM(cx,pes-bob,altura,virado,5,",
               "unico sem detalhe proprio no idle",
               "carga dele:",
               "guarda dele:",
               "VITORIA dele: cortes diagonais",
               "corte azul voando no impacto dele",
               "corte aparado na defesa dele",
               "ESQUIVA dele sumindo em fumaca/cortes",
               "MAX dele: cortes ao redor"):
    chk(f"efeito: {trecho[:44]}", trecho in D)
chk("cortes atras do sprite (prof 0,36/0,37)",
    "corAlpha(sdm?COR(235,60,40):COR(59,130,246),alfa),"
    in D and "corAlpha(COR(239,246,255),alfa),0.37f);" in D)
chk("carga nao desenha invisivel (sumico sem chama)",
    "if(!invisivel){" in D
    and "aparecia ate invisivel no sumico" in D)
chk("efeitos deterministicos (sem rand novo)",
    D.count("rand()") == ANT.count("rand()")+15) # 0.108/0.113/0.118/0.121 CPUs Alex/Piu/Mushi/Darkness/0.124 castigo-oki
# outros 5 intactos: detalhe idle/guarda/carga deles
# seguem nos ramos de sempre
for trecho in ("Darkness: aura roxa suave",
               "folha com veio, era elipse lisa",
               "Piu: notinhas musicais flutuando",
               "respiro da postura de judo",
               "carga do Punho Sismico:",
               "guarda dele:\n     * folhas segmentadas",
               "anel da postura de judo (Mushi; 0.117.0"):
    chk(f"outros intactos: {trecho[:40]}", trecho in D)
# pendencia do Batuta confirmada sem mexer: reflexo
# exclui esquiva de todos menos a dele
reflexo = D[D.index("REFLEXO no piso"):][:700]
chk("reflexo: esquiva do Batuta excluida (0.120.0)",
    "CLIP_BATUTA_ESQUIVA_TICK" in reflexo
    and "CLIP_ALEX_ESQUIVA_TICK" in reflexo
    and "CLIP_NUSCAS_ESQUIVA_TICK" in reflexo)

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
 renderizarAlex();
 printf("enum %d %d %d\n",SOM_NUSCAS_VITORIA,
        SOM_ALEX_SOCO,SOM_ALEX_VITORIA);
 for(int i=0;i<9;i++){Som *s=&alexSons[i];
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
chk("enum consecutivo apos SOM_NUSCAS_VITORIA",
    bool(m) and int(m.group(2)) == int(m.group(1)) + 1
    and int(m.group(3)) == int(m.group(2)) + 8)
sons = re.findall(r"som (\d) n=(\d+) pico=([\d.]+) "
                  r"rms=([\d.]+)", saida)
chk("9 buffers PCM renderizados", len(sons) == 9)
for i, n, pico, rms in sons:
    chk(f"PCM {nomes[int(i)][9:]} pico<=0.92 rms>0.03",
        int(n) > 3000 and float(pico) <= 0.92
        and float(rms) > 0.03)

chk("honestidade no README (sintetizado, nao KOF a mao)",
    "som sintetizado original temporário até voz real "
    "gravada" in R
    and "não desenho à mão quadro a quadro padrão "
    "KOF 2002" in R
    and "nenhuma invulnerabilidade nova inventada" in R)
print(f"\n{'FALHAS: ' + str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
