/* Real Fighters 3DS 0.4.1 — audio NDSP sintetizado por codigo.
 * 0.4.1 identidade (Guigo, 2026-12-17): BATUTA death metal
 * e punk — especial/unico/taunt/direcionais com riff grave
 * distorcido/palm mute, bateria punk e gutural sintetizado
 * (serra grave com gate e sub, sem voz imitada). PIU rap,
 * rimas e produtor musical bobo — especial/unico/direcionais
 * com beat de rap sintetizado (bumbo/caixa/chimbal/baixo,
 * instrumentos so nos golpes) e taunt alternando rima no
 * beat e som de pato sintetizado original; o mesmo pato sai
 * raramente do nada no idle (SOM_PIU_PATO, volume discreto,
 * tipo espirro, sem efeito mecanico). Direcionais frente/
 * tras ganharam motivo proprio por lutador. Sem dspfirm o
 * caminho continua mudo e sem crash; musica em loop de
 * hardware inalterada.
 *
 * Tudo original e improvisado: nenhum asset de terceiros, nenhuma
 * voz imitada. Sao sons temporarios ate as gravacoes reais de cada
 * lutador (trocar depois sem mexer nos pontos de chamada).
 *
 * Tecnica (licao dos outros homebrews): buffers PCM16 mono 22050 Hz
 * em linearAlloc, canal 0 = musica em loop (o DSP repete sozinho),
 * canais 1..8 = efeitos em rotacao. Sem dspfirm.cdc no SD o NDSP
 * pode crashar em titulo instalado (.cia) — sem o arquivo, ou se
 * ndspInit falhar, o jogo abre MUDO e nunca crasha por som.
 * Nada aqui bloqueia o loop do jogo: enfileirar e voltar.
 *
 * Sintese leve pro Old 3DS: tabela de seno + formas de onda por
 * aritmetica de fase e envelope multiplicativo (sem sinf/expf por
 * amostra). Renderiza tudo uma vez na abertura (~1 s de calculo
 * simples no pior caso) e depois so toca buffers prontos. */
#include <3ds.h> /* inclui ndsp (canais/wavebuf) e linearAlloc */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "audio.h"

#define TAXA 22050
#define CANAL_MUSICA 0
#define CANAIS_EFEITO 8 /* canais 1..8 em rotacao */

typedef struct { s16 *buf; u32 n; } Som;

/* perfil sonoro de cada lutador: altura (rate do canal), timbre
 * (forma de onda dos motivos), nota base e volume. */
typedef struct { float rate,volume; int onda,baseMidi,gate; float sub; } Perfil;
enum { ONDA_SENO,ONDA_TRI,ONDA_QUADRADA,ONDA_SERRA,ONDA_GUITARRA };
static const Perfil PERFIS[6]={
 /* DARKNESS grave sombrio: serra escura com sub uma oitava abaixo */
 {0.85f,0.95f,ONDA_SERRA,47,0,0.55f},
 /* BATUTA death metal/punk: grave e pesado, volume cheio */
 {0.72f,1.00f,ONDA_QUADRADA,41,0,0.45f},
 /* NUSCAS medio glitch: quadrada picotada (gate rapido) */
 {1.00f,0.85f,ONDA_QUADRADA,57,28,0.0f},
 /* PIU rap/rimas/produtor bobo: agudo, beat e pato sintetizados */
 {1.30f,0.80f,ONDA_TRI,69,0,0.0f},
 /* MUSHI cibernetico: quadrada aguda com gate de robo */
 {1.15f,0.85f,ONDA_QUADRADA,62,45,0.15f},
 /* ALEX medio pancada: serra curta e percussiva */
 {0.95f,0.95f,ONDA_SERRA,50,0,0.30f},
};

static int audioOk=0,somLigado=1,musicaLigada=1,musicaAtual=-1;
static int proximoCanal=1;
static ndspWaveBuf waveMusica,waveEfeito[CANAIS_EFEITO];
static Som musicas[4];
static Som efeitosGerais[13];        /* SOM_PASSO..SOM_TAUNT genericos */
static Som motivos[6][5]; /* esp/unico/taunt/frente/tras por lutador */
static Som piuPato;       /* 0.4.1 pato sintetizado do Piu */
static int piuTauntPato=0; /* taunt do Piu alterna rima/pato */
static Som menuSons[9]; /* +coracao 0.4.0 */              /* mover..tempo */

/* ---------- sintese ---------- */
static float tabelaSeno[1024];
typedef struct { float *mix; int n; unsigned rng; } Render;

static float freqMidi(float midi){return 440.0f*powf(2.0f,(midi-69.0f)/12.0f);}
static float ruidoBranco(Render *r){ /* LCG deterministico */
 r->rng=r->rng*1664525u+1013904223u;
 return ((r->rng>>9)&0x7FFFFF)/4194304.0f-1.0f;}
static float formaOnda(int onda,float fase){
 switch(onda){
  case ONDA_TRI: return fase<0.5f?4.0f*fase-1.0f:3.0f-4.0f*fase;
  case ONDA_QUADRADA: return fase<0.5f?0.65f:-0.65f;
  case ONDA_SERRA: return 2.0f*fase-1.0f;
  case ONDA_GUITARRA:{ /* serra+quadrada com clip suave (distorcao) */
   float x=(2.0f*fase-1.0f)+(fase<0.5f?0.8f:-0.8f);
   return x/(1.0f+fabsf(x)*0.7f);}
  default: return tabelaSeno[((int)(fase*1024.0f))&1023];}}

/* tom com deslize de altura, ataque, decaimento exponencial,
 * release curto anti-clique, gate opcional (glitch/robo) e sub
 * opcional uma oitava abaixo. Indice com wrap: loops de musica
 * emendam sem corte mesmo com nota cruzando o fim. */
static void tom(Render *r,float inicio,float dur,float f0,float f1,
 float amp,int onda,float ataque,float decaimento,int gate,float sub){
 int ini=(int)(inicio*TAXA),tot=(int)(dur*TAXA);
 if(tot<=0||r->n<=0)return;
 float fase=0,faseSub=0,env=0,passoEnv=ataque>0?1.0f/(ataque*TAXA):1.0f;
 float coefDec=expf(-decaimento/TAXA);
 float gateFase=0;int rel=(int)(0.006f*TAXA);
 for(int i=0;i<tot;i++){
  float t=(float)i/tot;
  float f=f0+(f1-f0)*t;
  fase+=f/TAXA;if(fase>=1.0f)fase-=1.0f;
  if(env<1.0f)env+=passoEnv;else env*=coefDec;
  float e=env;
  if(tot-i<rel)e*= (float)(tot-i)/rel;
  if(gate>0){gateFase+=gate/(float)TAXA;if(gateFase>=1.0f)gateFase-=1.0f;
   if(gateFase>0.6f)e*=0.12f;}
  float v=formaOnda(onda,fase)*amp*e;
  if(sub>0){faseSub+=f*0.5f/TAXA;if(faseSub>=1.0f)faseSub-=1.0f;
   v+=tabelaSeno[((int)(faseSub*1024.0f))&1023]*amp*sub*e;}
  r->mix[((ini+i)%r->n+r->n)%r->n]+=v;}}
static void tomMidi(Render *r,float inicio,float dur,float midi,
 float amp,int onda,float ataque,float decaimento){
 float f=freqMidi(midi);
 tom(r,inicio,dur,f,f,amp,onda,ataque,decaimento,0,0);}
/* ruido filtrado (passa-baixa de 1 polo; agudo=1 usa passa-alta) */
static void ruido(Render *r,float inicio,float dur,float amp,
 float corte,int agudo,float ataque,float decaimento){
 int ini=(int)(inicio*TAXA),tot=(int)(dur*TAXA);
 if(tot<=0||r->n<=0)return;
 float lp=0,env=0,passoEnv=ataque>0?1.0f/(ataque*TAXA):1.0f;
 float coefDec=expf(-decaimento/TAXA);int rel=(int)(0.006f*TAXA);
 for(int i=0;i<tot;i++){
  float x=ruidoBranco(r);lp+=corte*(x-lp);
  if(env<1.0f)env+=passoEnv;else env*=coefDec;
  float e=env;if(tot-i<rel)e*=(float)(tot-i)/rel;
  r->mix[((ini+i)%r->n+r->n)%r->n]+=(agudo?x-lp:lp)*amp*e;}}
static void bumbo(Render *r,float inicio,float amp){ /* kick/coracao */
 tom(r,inicio,0.16f,125.0f,44.0f,amp,ONDA_SENO,0.002f,16.0f,0,0);}
/* ---- 0.4.1 pecas de identidade (tudo sintetizado, original,
 * sem voz imitada; alturas pensadas pro rate do perfil:
 * Batuta x0.72 soa mais grave, Piu x1.30 mais agudo) ---- */
static void caixaBateria(Render *r,float inicio,float amp){ /* snare */
 ruido(r,inicio,0.13f,amp,0.45f,1,0.001f,24.0f);
 tom(r,inicio,0.09f,205,150,amp*0.55f,ONDA_TRI,0.001f,30.0f,0,0);}
static void chimbal(Render *r,float inicio,float amp){ /* hi-hat */
 ruido(r,inicio,0.045f,amp,0.72f,1,0.001f,58.0f);}
static void riffPalm(Render *r,float inicio,int midi,float dur,
 float amp){ /* guitarra grave distorcida, palm mute curto */
 float f=freqMidi((float)midi);
 tom(r,inicio,dur,f,f,amp,ONDA_GUITARRA,0.002f,30.0f,0,0.35f);
 tom(r,inicio,dur,f*1.5f,f*1.5f,amp*0.55f,ONDA_GUITARRA,
     0.002f,30.0f,0,0);} /* quinta do power chord */
static void acordeDeath(Render *r,float inicio,int midi,float dur,
 float amp){ /* power chord sustentado, distorcido e grave */
 float f=freqMidi((float)midi);
 tom(r,inicio,dur,f,f*0.99f,amp,ONDA_GUITARRA,0.003f,7.0f,0,0.45f);
 tom(r,inicio,dur,f*1.5f,f*1.5f,amp*0.6f,ONDA_GUITARRA,
     0.003f,7.0f,0,0);
 tom(r,inicio,dur,f*2.0f,f*2.0f,amp*0.3f,ONDA_GUITARRA,
     0.003f,9.0f,0,0);}
static void gutural(Render *r,float inicio,float dur,float amp){
 /* gutural sintetizado: serra bem grave descendo, gate rapido
  * (tremolo) e sub — textura, nao e voz imitada */
 tom(r,inicio,dur,118,64,amp,ONDA_SERRA,0.012f,4.5f,27,0.75f);
 tom(r,inicio,dur,59,38,amp*0.8f,ONDA_SENO,0.01f,4.5f,0,0);
 ruido(r,inicio,dur,amp*0.35f,0.10f,0,0.02f,5.0f);}
static void bateriaPunk(Render *r,float inicio,int passos,
 float passo,float amp){ /* bumbo/caixa/chimbal rapidos */
 for(int i=0;i<passos;i++){float t=inicio+i*passo;
  chimbal(r,t,amp*(i%2?0.30f:0.18f));
  if(i%4==0||i%4==3)bumbo(r,t,amp*0.95f);
  if(i%4==2)caixaBateria(r,t,amp*0.8f);}}
static void beatRap(Render *r,float inicio,int passos,float passo,
 float amp,int raiz){ /* beat de rap: bumbo sincopado, caixa
  * no contratempo, chimbal em semicolcheia e baixo redondo */
 static const signed char baixo[8]={0,-99,0,-99,3,-99,5,3};
 for(int i=0;i<passos;i++){float t=inicio+i*passo;
  chimbal(r,t,amp*(i%2?0.34f:0.20f));
  if(i%8==0||i%8==3||i%8==6)bumbo(r,t,amp*1.05f);
  if(i%8==4)caixaBateria(r,t,amp*0.85f);
  if(baixo[i%8]!=-99){float f=freqMidi((float)(raiz+baixo[i%8]));
   tom(r,t,passo*1.9f,f,f,amp*0.85f,ONDA_SENO,0.003f,9.0f,0,0.4f);}}}
static void patoQuack(Render *r,float inicio,float amp){
 /* som de pato sintetizado original: dois grasnados curtos
  * de serra nasal descendo + formante agudo e ruido surdo;
  * nao e voz imitada, e efeito bobo tipo espirro */
 for(int i=0;i<2;i++){float t=inicio+i*0.19f;
  tom(r,t,0.16f,690-i*70,415-i*45,amp,ONDA_SERRA,0.006f,13.0f,0,0);
  tom(r,t,0.13f,1240-i*120,830-i*80,amp*0.35f,ONDA_TRI,
      0.005f,16.0f,0,0);
  ruido(r,t,0.12f,amp*0.4f,0.32f,0,0.004f,18.0f);}}

static Som fecharRender(Render *r){
 Som s;s.buf=NULL;s.n=0;
 if(!r->mix||r->n<=0){free(r->mix);return s;}
 s.buf=(s16*)linearAlloc((size_t)r->n*sizeof(s16));
 if(!s.buf){free(r->mix);return s;}
 for(int i=0;i<r->n;i++){float x=r->mix[i];
  x=x/(1.0f+fabsf(x)*0.55f)*0.92f; /* clip suave: nunca estoura */
  if(x>1.0f)x=1.0f;
  if(x<-1.0f)x=-1.0f;
  s.buf[i]=(s16)(x*32767.0f);}
 s.n=(u32)r->n;
 DSP_FlushDataCache(s.buf,s.n*sizeof(s16));
 free(r->mix);return s;}
static Render abrirRender(float segundos,unsigned semente){
 Render r;r.n=(int)(segundos*TAXA);r.rng=semente?semente:22222u;
 r.mix=(float*)calloc((size_t)(r.n>0?r.n:1),sizeof(float));
 if(!r.mix)r.n=0;
 return r;}

/* ---------- efeitos genericos (altura muda pelo rate) ---------- */
static void renderizarEfeitos(void){
 Render r;
 r=abrirRender(0.09f,101); /* passo: batidinha surda */
 ruido(&r,0,0.07f,0.55f,0.16f,0,0.002f,34.0f);
 tom(&r,0,0.08f,96,58,0.40f,ONDA_SENO,0.002f,30.0f,0,0);
 efeitosGerais[SOM_PASSO]=fecharRender(&r);
 r=abrirRender(0.20f,102); /* pulo: subida de ar */
 tom(&r,0,0.18f,290,720,0.30f,ONDA_SENO,0.02f,7.0f,0,0);
 ruido(&r,0,0.18f,0.20f,0.35f,1,0.05f,9.0f);
 efeitosGerais[SOM_PULO]=fecharRender(&r);
 r=abrirRender(0.15f,103); /* pouso: baque curto */
 tom(&r,0,0.13f,115,52,0.65f,ONDA_SENO,0.002f,22.0f,0,0);
 ruido(&r,0,0.11f,0.45f,0.20f,0,0.002f,26.0f);
 efeitosGerais[SOM_POUSO]=fecharRender(&r);
 r=abrirRender(0.38f,104); /* queda no chao: baque grande */
 tom(&r,0,0.34f,92,38,0.90f,ONDA_SENO,0.002f,11.0f,0,0);
 ruido(&r,0,0.30f,0.65f,0.13f,0,0.002f,13.0f);
 efeitosGerais[SOM_QUEDA]=fecharRender(&r);
 r=abrirRender(0.24f,105); /* dash: rajada de vento */
 ruido(&r,0,0.22f,0.55f,0.30f,1,0.06f,8.0f);
 ruido(&r,0,0.22f,0.30f,0.08f,0,0.06f,8.0f);
 efeitosGerais[SOM_DASH]=fecharRender(&r);
 r=abrirRender(0.14f,106); /* whoosh soco: rapido e agudo */
 ruido(&r,0,0.12f,0.60f,0.42f,1,0.03f,15.0f);
 efeitosGerais[SOM_SOCO]=fecharRender(&r);
 r=abrirRender(0.20f,107); /* whoosh chute: mais longo e grave */
 ruido(&r,0,0.18f,0.62f,0.26f,1,0.045f,11.0f);
 ruido(&r,0,0.18f,0.28f,0.07f,0,0.045f,11.0f);
 efeitosGerais[SOM_CHUTE]=fecharRender(&r);
 r=abrirRender(0.18f,108); /* acerto: pancada seca */
 ruido(&r,0,0.10f,0.75f,0.35f,0,0.001f,26.0f);
 tom(&r,0,0.16f,185,68,0.80f,ONDA_SENO,0.001f,20.0f,0,0);
 efeitosGerais[SOM_ACERTO]=fecharRender(&r);
 r=abrirRender(0.34f,109); /* acerto forte/especial/unico */
 ruido(&r,0,0.20f,0.85f,0.28f,0,0.001f,15.0f);
 tom(&r,0,0.32f,150,42,1.00f,ONDA_SENO,0.001f,11.0f,0,0);
 tom(&r,0,0.20f,320,90,0.35f,ONDA_SERRA,0.001f,16.0f,0,0);
 efeitosGerais[SOM_ACERTO_FORTE]=fecharRender(&r);
 r=abrirRender(0.16f,110); /* defesa: toque metalico de guarda */
 tomMidi(&r,0,0.14f,79,0.38f,ONDA_TRI,0.001f,24.0f);
 tomMidi(&r,0,0.11f,86,0.22f,ONDA_TRI,0.001f,30.0f);
 ruido(&r,0,0.05f,0.35f,0.5f,1,0.001f,40.0f);
 efeitosGerais[SOM_DEFESA]=fecharRender(&r);}

/* motivos tonais por lutador: especial, unico, taunt e
 * direcionais frente/tras, com altura, timbre e frase proprios
 * (sem imitar voz: so instrumento/efeito sintetizado).
 * 0.4.1: Batuta (q=1) death metal/punk e Piu (q=3) rap/rimas/
 * produtor bobo ganham receitas proprias; os demais mantem a
 * frase generica do perfil (direcional = variacao curta dela). */
static void renderizarMotivos(void){
 static const signed char fraseEsp[6][4]={
  {0,6,11,-99},{0,-5,0,-99},{0,0,6,0},{0,4,7,12},{0,12,7,12},{0,-2,3,-99}};
 static const signed char fraseUni[6][5]={
  {0,3,6,11,12},{0,0,-5,-2,0},{0,6,0,6,12},{0,4,7,12,16},
  {0,12,19,12,24},{0,3,0,7,12}};
 static const signed char fraseTaunt[6][4]={
  {0,-4,-9,-99},{0,-3,-7,-99},{12,6,12,-99},{7,12,16,12},
  {12,12,19,-99},{7,3,0,-99}};
 for(int q=0;q<6;q++){const Perfil *p=&PERFIS[q];Render r;
  if(q==1){ /* BATUTA death metal/punk (rate x0.72: grave) */
   static const signed char riff[8]={45,45,48,45,45,51,50,48};
   r=abrirRender(0.55f,200+q); /* especial: riff palm mute +
    * bateria punk + gutural curto sob a onda */
   for(int i=0;i<8;i++)riffPalm(&r,i*0.062f,riff[i],0.11f,0.5f);
   bateriaPunk(&r,0,8,0.062f,0.62f);
   gutural(&r,0.02f,0.34f,0.34f);
   motivos[q][0]=fecharRender(&r);
   r=abrirRender(0.95f,220+q); /* unico agarrao/ombrada:
    * power chords death, bumbo em galope e gutural longo */
   acordeDeath(&r,0,43,0.42f,0.52f);
   acordeDeath(&r,0.34f,43,0.34f,0.5f);
   acordeDeath(&r,0.62f,46,0.32f,0.52f);
   for(int i=0;i<8;i++)bumbo(&r,i*0.11f,i%2?0.42f:0.72f);
   caixaBateria(&r,0.22f,0.5f);caixaBateria(&r,0.66f,0.55f);
   gutural(&r,0.08f,0.62f,0.42f);
   motivos[q][1]=fecharRender(&r);
   r=abrirRender(0.70f,240+q); /* taunt: gutural + riff
    * descendo e caixa punk (so provoca, sem voz) */
   gutural(&r,0,0.55f,0.5f);
   riffPalm(&r,0.05f,48,0.12f,0.42f);
   riffPalm(&r,0.20f,45,0.12f,0.42f);
   riffPalm(&r,0.35f,41,0.16f,0.46f);
   caixaBateria(&r,0.20f,0.42f);caixaBateria(&r,0.50f,0.5f);
   bumbo(&r,0,0.7f);bumbo(&r,0.50f,0.6f);
   motivos[q][2]=fecharRender(&r);
   r=abrirRender(0.45f,260+q); /* frente cabecada punk:
    * riff rapido subindo + bateria punk */
   for(int i=0;i<6;i++)riffPalm(&r,i*0.06f,43+i*2,0.1f,0.5f);
   bateriaPunk(&r,0,6,0.06f,0.6f);
   motivos[q][3]=fecharRender(&r);
   r=abrirRender(0.50f,280+q); /* tras rugido gutural:
    * gutural de guarda + riff surdo recuando */
   gutural(&r,0,0.42f,0.52f);
   riffPalm(&r,0.04f,45,0.12f,0.4f);
   riffPalm(&r,0.22f,41,0.16f,0.42f);
   bumbo(&r,0,0.65f);caixaBateria(&r,0.30f,0.4f);
   motivos[q][4]=fecharRender(&r);
   continue;}
  if(q==3){ /* PIU rap/rimas/produtor bobo (rate x1.30) */
   r=abrirRender(0.55f,200+q); /* especial: beat de rap +
    * nota do beat (instrumento so no golpe) */
   beatRap(&r,0,8,0.062f,0.62f,41);
   tomMidi(&r,0.03f,0.22f,69,0.3f,ONDA_TRI,0.004f,10.0f);
   tomMidi(&r,0.28f,0.2f,72,0.28f,ONDA_TRI,0.004f,10.0f);
   motivos[q][0]=fecharRender(&r);
   r=abrirRender(0.95f,220+q); /* unico rima no beat: beat
    * cheio de produtor + frase ritmica de notas (sem voz) */
   beatRap(&r,0,16,0.056f,0.6f,41);
   {static const signed char rima[8]={0,3,7,3,10,7,3,0};
    for(int i=0;i<8;i++)
     tomMidi(&r,0.04f+i*0.11f,0.16f,67+rima[i],0.26f,
             ONDA_TRI,0.003f,12.0f);}
   motivos[q][1]=fecharRender(&r);
   r=abrirRender(0.70f,240+q); /* taunt rima no beat (alterna
    * com o pato em somTocarPos; so provoca, +energia) */
   beatRap(&r,0,10,0.062f,0.5f,43);
   {static const signed char rima[5]={7,10,7,12,10};
    for(int i=0;i<5;i++)
     tomMidi(&r,0.03f+i*0.12f,0.15f,67+rima[i],0.26f,
             ONDA_TRI,0.003f,12.0f);}
   motivos[q][2]=fecharRender(&r);
   r=abrirRender(0.45f,260+q); /* frente pandeiro no beat:
    * beat + guizos do pandeiro (instrumento no golpe) */
   beatRap(&r,0,7,0.06f,0.55f,41);
   for(int i=0;i<4;i++){float t=0.02f+i*0.1f;
    ruido(&r,t,0.07f,0.4f,0.8f,1,0.001f,34.0f);
    tomMidi(&r,t,0.09f,96,0.16f,ONDA_TRI,0.001f,30.0f);
    tomMidi(&r,t,0.09f,103,0.12f,ONDA_TRI,0.001f,30.0f);}
   motivos[q][3]=fecharRender(&r);
   r=abrirRender(0.50f,280+q); /* tras trompete no beat:
    * beat recuando + trompete descendo (no golpe) */
   beatRap(&r,0,8,0.06f,0.5f,39);
   {static const signed char tromp[3]={76,72,67};
    for(int i=0;i<3;i++){float f=freqMidi((float)tromp[i]);
     tom(&r,0.03f+i*0.13f,0.2f,f,f*0.99f,0.3f,ONDA_SERRA,
         0.012f,8.0f,0,0);}}
   motivos[q][4]=fecharRender(&r);
   continue;}
  /* especial: frase curta subindo + camada de impacto */
  r=abrirRender(0.55f,200+q);
  for(int i=0;i<4;i++){if(fraseEsp[q][i]==-99)break;
   float f=freqMidi(p->baseMidi+fraseEsp[q][i]);
   tom(&r,i*0.09f,0.30f,f,f*1.01f,0.42f,p->onda,0.004f,9.0f,p->gate,p->sub);}
  ruido(&r,0,0.25f,0.30f,0.30f,1,0.03f,10.0f);
  if(q==5)tom(&r,0,0.20f,170,60,0.70f,ONDA_SENO,0.001f,18.0f,0,0);
  motivos[q][0]=fecharRender(&r);
  /* unico: frase mais longa e dramatica */
  r=abrirRender(0.95f,220+q);
  for(int i=0;i<5;i++){
   float f=freqMidi(p->baseMidi+fraseUni[q][i]);
   tom(&r,i*0.13f,0.42f,f,f,0.45f,p->onda,0.005f,7.0f,p->gate,p->sub);}
  ruido(&r,0.45f,0.40f,0.28f,0.22f,1,0.10f,7.0f);
  tom(&r,0,0.50f,freqMidi(p->baseMidi-12),freqMidi(p->baseMidi-12),
      0.35f,ONDA_SENO,0.01f,5.0f,0,0);
  motivos[q][1]=fecharRender(&r);
  /* taunt: provocacao instrumental curta, carater de cada um */
  r=abrirRender(0.70f,240+q);
  for(int i=0;i<4;i++){if(fraseTaunt[q][i]==-99)break;
   float f=freqMidi(p->baseMidi+fraseTaunt[q][i]);
   float desl=q==5?0.88f:1.0f; /* Alex desce */
   tom(&r,i*0.14f,0.34f,f,f*desl,0.44f,p->onda,0.005f,8.0f,p->gate,p->sub);}
  motivos[q][2]=fecharRender(&r);
  /* frente+X: variacao curta e avancando da frase especial */
  r=abrirRender(0.45f,260+q);
  for(int i=0;i<3;i++){if(fraseEsp[q][i]==-99)break;
   float f=freqMidi(p->baseMidi+fraseEsp[q][i]);
   tom(&r,i*0.08f,0.26f,f,f*1.03f,0.42f,p->onda,0.004f,10.0f,
       p->gate,p->sub);}
  ruido(&r,0,0.2f,0.34f,0.34f,1,0.03f,11.0f);
  motivos[q][3]=fecharRender(&r);
  /* tras+X: variacao curta recuando + rajada de dash */
  r=abrirRender(0.45f,280+q);
  for(int i=0;i<3;i++){if(fraseTaunt[q][i]==-99)break;
   float f=freqMidi(p->baseMidi+fraseTaunt[q][i]);
   tom(&r,i*0.09f,0.26f,f,f*0.94f,0.4f,p->onda,0.004f,10.0f,
       p->gate,p->sub);}
  ruido(&r,0,0.24f,0.36f,0.3f,1,0.05f,9.0f);
  motivos[q][4]=fecharRender(&r);}
 /* 0.4.1 pato do Piu: buffer proprio (taunt alternando e
  * idle raro do nada, tipo espirro; rate 1.0 ao tocar) */
 {Render r=abrirRender(0.55f,299);
  patoQuack(&r,0.03f,0.62f);
  piuPato=fecharRender(&r);}}

/* ---------- menu e anuncio ---------- */
static void renderizarMenu(void){
 Render r;
 r=abrirRender(0.07f,301); /* mover */
 tomMidi(&r,0,0.06f,76,0.35f,ONDA_TRI,0.002f,30.0f);
 menuSons[0]=fecharRender(&r);
 r=abrirRender(0.22f,302); /* confirmar: duas notas subindo */
 tomMidi(&r,0,0.10f,76,0.38f,ONDA_TRI,0.002f,18.0f);
 tomMidi(&r,0.07f,0.14f,83,0.40f,ONDA_TRI,0.002f,16.0f);
 menuSons[1]=fecharRender(&r);
 r=abrirRender(0.20f,303); /* voltar: descendo */
 tomMidi(&r,0,0.10f,72,0.36f,ONDA_TRI,0.002f,18.0f);
 tomMidi(&r,0.07f,0.13f,65,0.36f,ONDA_TRI,0.002f,16.0f);
 menuSons[2]=fecharRender(&r);
 r=abrirRender(0.28f,304); /* erro: zumbido grave */
 tom(&r,0,0.25f,165,110,0.42f,ONDA_QUADRADA,0.003f,7.0f,0,0);
 menuSons[3]=fecharRender(&r);
 r=abrirRender(0.65f,305); /* pronto/round: apitos de anuncio */
 tomMidi(&r,0,0.13f,69,0.42f,ONDA_QUADRADA,0.003f,10.0f);
 tomMidi(&r,0.17f,0.13f,69,0.42f,ONDA_QUADRADA,0.003f,10.0f);
 tomMidi(&r,0.34f,0.28f,81,0.46f,ONDA_QUADRADA,0.003f,8.0f);
 menuSons[4]=fecharRender(&r);
 r=abrirRender(0.70f,306); /* lutem: acorde de potencia + impacto */
 for(int i=0;i<3;i++)tomMidi(&r,0,0.55f,52+(i==1?7:i==2?12:0),
                             0.34f,ONDA_GUITARRA,0.003f,6.0f);
 bumbo(&r,0,0.85f);ruido(&r,0,0.30f,0.35f,0.4f,1,0.002f,14.0f);
 menuSons[5]=fecharRender(&r);
 r=abrirRender(1.00f,307); /* KO: queda dramatica + baque */
 tom(&r,0,0.75f,freqMidi(64),freqMidi(40),0.45f,ONDA_SERRA,0.004f,4.5f,0,0.4f);
 tom(&r,0.05f,0.60f,120,36,0.95f,ONDA_SENO,0.002f,7.0f,0,0);
 ruido(&r,0,0.55f,0.55f,0.20f,0,0.002f,8.0f);
 menuSons[6]=fecharRender(&r);
 r=abrirRender(0.70f,308); /* tempo esgotado: tres apitos descendo */
 for(int i=0;i<3;i++)tomMidi(&r,i*0.20f,0.16f,76-i*5,
                             0.40f,ONDA_QUADRADA,0.003f,12.0f);
 menuSons[7]=fecharRender(&r);
 r=abrirRender(0.55f,309); /* 0.4.0 coracao: tum-tum grave */
 bumbo(&r,0,0.95f);bumbo(&r,0.20f,0.65f);
 tom(&r,0,0.40f,58,40,0.35f,ONDA_SENO,0.004f,8.0f,0,0);
 menuSons[8]=fecharRender(&r);}

/* ---------- musicas em loop (wrap sem corte) ---------- */
static void renderizarMusicas(void){
 Render r;int b,i;
 /* MENU: arpejo melancolico Dm-Bb-F-A, 100 bpm, 4 compassos */
 r=abrirRender(9.6f,401);
 {static const int raiz[4]={50,46,53,45};
  static const int acorde[4][3]={{50,53,57},{46,50,53},{53,57,60},{45,49,52}};
  static const int padrao[8]={0,1,2,1,0,1,2,1};
  for(b=0;b<4;b++){float t0=b*2.4f;
   for(i=0;i<3;i++)tomMidi(&r,t0,2.4f,acorde[b][i]+12,0.045f,
                           ONDA_SENO,0.5f,0.35f);
   tomMidi(&r,t0,1.2f,raiz[b]-12,0.24f,ONDA_TRI,0.01f,1.6f);
   tomMidi(&r,t0+1.2f,1.2f,raiz[b]-12,0.20f,ONDA_TRI,0.01f,1.6f);
   for(i=0;i<8;i++){tomMidi(&r,t0+i*0.3f,0.34f,
      acorde[b][padrao[i]]+12,0.15f,ONDA_TRI,0.005f,7.0f);
    if(i%2)ruido(&r,t0+i*0.3f,0.04f,0.035f,0.6f,1,0.001f,50.0f);}}}
 /* 0.4.0 camada: brilho agudo esparso + baixo andando */
 {static const int mel[8]={74,-1,72,-1,69,-1,72,74};
  for(i=0;i<8;i++)if(mel[i]>0)tomMidi(&r,i*1.2f,0.5f,mel[i],
   0.07f,ONDA_SENO,0.01f,6.0f);}
 musicas[MUSICA_MENU]=fecharRender(&r);
 /* USINA DO METAL: riff palm-muted distorcido, 140 bpm, E-G-A */
 r=abrirRender(4.0f*60.0f/140.0f*4.0f,402); /* 4 compassos */
 {static const int raizes[4]={40,40,43,45};
  static const int riff[16]={0,0,3,0,0,5,0,3,0,0,6,5,3,0,-2,0};
  float passo=60.0f/140.0f/4.0f; /* semicolcheia */
  for(b=0;b<4;b++){float t0=b*16*passo;
   for(i=0;i<16;i++){float t=t0+i*passo;int nota=raizes[b]+riff[i];
    tomMidi(&r,t,passo*0.98f,nota,0.30f,ONDA_GUITARRA,0.002f,17.0f);
    tomMidi(&r,t,passo*0.98f,nota+7,0.20f,ONDA_GUITARRA,0.002f,17.0f);
    ruido(&r,t,0.03f,i%2?0.05f:0.03f,0.65f,1,0.001f,60.0f);
    if(i%4==0)bumbo(&r,t,0.80f);
    if(i==14)bumbo(&r,t,0.55f);
    if(i==4||i==12)ruido(&r,t,0.14f,0.42f,0.45f,1,0.001f,22.0f);
    if(i%2==0)tomMidi(&r,t,passo*1.8f,raizes[b]-12,0.16f,
                      ONDA_SERRA,0.003f,9.0f);}}}
 /* 0.4.0 camada: solo curto de guitarra no 4o compasso +
  * bumbo dobrado (galope) nos compassos 2 e 4 */
 {static const int solo[8]={64,67,69,67,64,62,64,-1};
  float passo2=60.0f/140.0f/4.0f;
  for(i=0;i<8;i++)if(solo[i]>0)
   tomMidi(&r,3*16*passo2+i*2*passo2,passo2*1.9f,solo[i],
           0.16f,ONDA_GUITARRA,0.003f,8.0f);
  for(b=1;b<4;b+=2)for(i=0;i<16;i+=2)
   bumbo(&r,b*16*passo2+i*passo2,0.38f);}
 musicas[MUSICA_USINA]=fecharRender(&r);
 /* CORREDOR DO TERROR: drone menor tenso, coracao e pingos, 12 s */
 r=abrirRender(12.0f,403);
 tom(&r,0,12.0f,freqMidi(38),freqMidi(38),0.30f,ONDA_SENO,2.5f,0.02f,0,0);
 tom(&r,0,12.0f,freqMidi(45)+0.4f,freqMidi(45)+0.4f,0.16f,
     ONDA_TRI,3.0f,0.02f,0,0);
 tom(&r,0,12.0f,freqMidi(51),freqMidi(51),0.07f,ONDA_SENO,4.0f,0.02f,0,0);
 ruido(&r,0,12.0f,0.10f,0.015f,0,3.5f,0.03f); /* vento no corredor */
 for(i=0;i<4;i++){bumbo(&r,i*3.0f,0.55f);bumbo(&r,i*3.0f+0.38f,0.38f);}
 tomMidi(&r,2.1f,2.2f,74,0.09f,ONDA_TRI,0.01f,2.2f);
 tomMidi(&r,7.4f,2.2f,75,0.09f,ONDA_TRI,0.01f,2.2f);
 tomMidi(&r,10.2f,1.6f,69,0.07f,ONDA_TRI,0.01f,2.6f);
 /* 0.4.0 camada: piano esparso menor + pulso sub */
 tomMidi(&r,4.4f,1.8f,62,0.08f,ONDA_TRI,0.002f,3.0f);
 tomMidi(&r,5.6f,1.8f,61,0.07f,ONDA_TRI,0.002f,3.0f);
 tomMidi(&r,8.8f,2.0f,57,0.08f,ONDA_TRI,0.002f,2.6f);
 for(i=0;i<8;i++)tom(&r,i*1.5f+0.75f,0.5f,41,36,0.22f,
                     ONDA_SENO,0.01f,6.0f,0,0);
 musicas[MUSICA_TERROR]=fecharRender(&r);
 /* TREINO: arpejo synth quadrado C-Am-F-G, 120 bpm, 4 compassos */
 r=abrirRender(8.0f,404);
 {static const int raiz[4]={48,45,41,43};
  static const int forma[4][4]={{0,4,7,12},{0,3,7,12},{0,4,7,12},{0,4,7,12}};
  static const int padrao[8]={0,1,2,3,2,1,2,3};
  for(b=0;b<4;b++){float t0=b*2.0f;
   for(i=0;i<16;i++){float t=t0+i*0.125f;
    tomMidi(&r,t,0.13f,raiz[b]+12+forma[b][padrao[i%8]],0.11f,
            ONDA_QUADRADA,0.003f,13.0f);
    if(i%4==0)bumbo(&r,t,0.55f);
    if(i%4==2)ruido(&r,t,0.04f,0.06f,0.65f,1,0.001f,55.0f);
    if(i%2==0)tomMidi(&r,t,0.24f,raiz[b]-12,0.20f,
                      ONDA_SENO,0.005f,6.0f);}}}
 /* 0.4.0 camada: palmas no contratempo + baixo oitavado */
 {static const int raizT[4]={48,45,41,43};
  for(b=0;b<4;b++)for(i=0;i<4;i++){
   ruido(&r,b*2.0f+i*0.5f+0.25f,0.09f,0.16f,0.55f,1,0.001f,26.0f);
   tomMidi(&r,b*2.0f+i*0.5f+0.25f,0.20f,raizT[b],0.12f,
           ONDA_SENO,0.003f,10.0f);}}
 musicas[MUSICA_TREINO]=fecharRender(&r);}

/* ---------- NDSP ---------- */
static int dspDisponivel(void){
 /* Sem dspfirm.cdc no SD: silencio (o .cia crashava; o HBL ate
  * forneceria DSP, mas a guarda protege o titulo instalado). */
 FILE *f=fopen("sdmc:/3ds/dspfirm.cdc","rb");
 if(!f)return 0;
 fclose(f);return 1;}
static void configurarCanal(int ch,float volume){
 float mix[12]={volume,volume,0,0,0,0,0,0,0,0,0,0};
 ndspChnReset(ch);
 ndspChnSetInterp(ch,NDSP_INTERP_LINEAR);
 ndspChnSetRate(ch,(float)TAXA);
 ndspChnSetFormat(ch,NDSP_FORMAT_MONO_PCM16);
 ndspChnSetMix(ch,mix);}

void audioInit(void){
 if(audioOk)return;
 memset(musicas,0,sizeof(musicas));
 memset(efeitosGerais,0,sizeof(efeitosGerais));
 memset(motivos,0,sizeof(motivos));memset(&piuPato,0,sizeof(piuPato));
 memset(menuSons,0,sizeof(menuSons));
 if(!dspDisponivel())return;          /* mudo, sem crash */
 if(ndspInit()!=0)return;             /* mudo, sem crash */
 for(int i=0;i<1024;i++)
  tabelaSeno[i]=sinf((float)i/1024.0f*6.2831853f);
 renderizarEfeitos();renderizarMotivos();
 renderizarMenu();renderizarMusicas();
 ndspSetOutputMode(NDSP_OUTPUT_STEREO);
 configurarCanal(CANAL_MUSICA,0.55f);
 for(int i=0;i<CANAIS_EFEITO;i++)configurarCanal(1+i,0.85f);
 musicaAtual=-1;proximoCanal=1;audioOk=1;}

void audioExit(void){
 if(!audioOk)return;
 audioOk=0;
 ndspChnWaveBufClear(CANAL_MUSICA);
 for(int i=0;i<CANAIS_EFEITO;i++)ndspChnWaveBufClear(1+i);
 ndspExit();
 for(int i=0;i<4;i++)if(musicas[i].buf)linearFree(musicas[i].buf);
 for(int i=0;i<13;i++)if(efeitosGerais[i].buf)linearFree(efeitosGerais[i].buf);
 for(int q=0;q<6;q++)for(int i=0;i<5;i++)
  if(motivos[q][i].buf)linearFree(motivos[q][i].buf);
 if(piuPato.buf)linearFree(piuPato.buf);
 for(int i=0;i<9;i++)if(menuSons[i].buf)linearFree(menuSons[i].buf);}

void audioAtualizar(int musicaDesejada,int som,int musica){
 if(somLigado&&!som&&audioOk) /* desligou o Som: corta o que toca */
  for(int i=0;i<CANAIS_EFEITO;i++)ndspChnWaveBufClear(1+i);
 somLigado=som;musicaLigada=musica;
 if(!audioOk)return;
 int desejada=musicaLigada?musicaDesejada:-1;
 if(desejada>3)desejada=0;
 if(desejada==musicaAtual)return;
 ndspChnWaveBufClear(CANAL_MUSICA);
 musicaAtual=desejada;
 if(desejada<0||!musicas[desejada].buf)return;
 memset(&waveMusica,0,sizeof(waveMusica));
 waveMusica.data_vaddr=musicas[desejada].buf;
 waveMusica.nsamples=musicas[desejada].n;
 waveMusica.looping=true; /* loop de hardware, sem thread */
 ndspChnWaveBufAdd(CANAL_MUSICA,&waveMusica);}

void somTocarPos(int tipo,int quem,float pan){
 if(!audioOk||!somLigado)return;
 Som *s=NULL;float rate=1.0f,volume=0.85f;
 if(tipo==SOM_CORACAO)s=&menuSons[8];
 else if(tipo>=SOM_MENU_MOVER&&tipo<=SOM_TEMPO)
  s=&menuSons[tipo-SOM_MENU_MOVER];
 else if(quem>=0&&quem<6){
  rate=PERFIS[quem].rate;volume=0.85f*PERFIS[quem].volume;
  if(tipo==SOM_ESPECIAL)s=&motivos[quem][0];
  else if(tipo==SOM_UNICO)s=&motivos[quem][1];
  else if(tipo==SOM_TAUNT){
   /* 0.4.1 Piu bobo: taunt alterna rima no beat e som de
    * pato do nada (rate 1.0 p/ o grasnado sair como desenhado) */
   if(quem==3&&(piuTauntPato=!piuTauntPato)){s=&piuPato;rate=1.0f;}
   else s=&motivos[quem][2];}
  else if(tipo==SOM_DIRECIONAL_FRENTE)s=&motivos[quem][3];
  else if(tipo==SOM_DIRECIONAL_TRAS)s=&motivos[quem][4];
  else if(tipo==SOM_PIU_PATO&&quem==3){
   /* pato raro no idle, tipo espirro: volume discreto */
   s=&piuPato;rate=1.0f;volume*=0.45f;}
  else if(tipo>=SOM_PASSO&&tipo<=SOM_DEFESA)s=&efeitosGerais[tipo];}
 else if(tipo>=SOM_PASSO&&tipo<=SOM_DEFESA)s=&efeitosGerais[tipo];
 if(!s||!s->buf||s->n==0)return;
 int ch=proximoCanal;
 proximoCanal=1+(proximoCanal%CANAIS_EFEITO);
 ndspChnWaveBufClear(ch); /* rotacao: corta o mais antigo se cheio */
 if(pan<-1)pan=-1;if(pan>1)pan=1; /* 0.4.0 pan estereo */
 float volL=volume*(pan>0?1.0f-pan*0.72f:1.0f);
 float volR=volume*(pan<0?1.0f+pan*0.72f:1.0f);
 float mix[12]={volL,volR,0,0,0,0,0,0,0,0,0,0};
 ndspChnSetRate(ch,TAXA*rate);
 ndspChnSetMix(ch,mix);
 ndspWaveBuf *w=&waveEfeito[ch-1];
 memset(w,0,sizeof(*w));
 w->data_vaddr=s->buf;w->nsamples=s->n;w->looping=false;
 ndspChnWaveBufAdd(ch,w);}
void somTocar(int tipo,int quem){somTocarPos(tipo,quem,0);}
