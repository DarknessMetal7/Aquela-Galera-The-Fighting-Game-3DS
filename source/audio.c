/* Aquela Galera 3DS 0.117.0 — audio NDSP sintetizado.
 * 0.117.0 MUSHI (6/6) sons de assinatura: whiff
 * soco/chute, impacto, defesa/postura, carga do
 * Tremor, super/SDM, MAX, entrada e vitoria dele
 * (baque de queda no tatame, pegada firme e
 * esforco falante bla-bla/birra/pausa sintetizados
 * originais, sem voz imitada e sem raio); o resto
 * dele ja tinha motivo proprio (especial Tremor/
 * unico Arremesso/frente Agarrao/tras Postura/
 * taunt/selecao). So quem==4 (Assombrado
 * forma-Mushi herda), outros intactos.
 * 0.107.0 ALEX (4/6) sons de assinatura: whiff
 * soco/chute, impacto, defesa, super/SDM, MAX,
 * entrada e vitoria dele (corte seco, sumico/
 * aparicao e drama de poser sintetizados
 * originais, sem voz imitada, sem punho de fogo
 * nem projetil); o resto dele ja tinha motivo
 * proprio (especial/unico/taunt/direcionais/
 * selecao; tras+X ganhou o whoosh do sumico que
 * o comentario prometia e o buffer nao tinha, e
 * o unico ganhou o sumico/aparicao). So quem==5
 * (Assombrado forma-Alex herda), outros intactos.
 * 0.102.0 NUSCAS (3/6) sons de assinatura: whiff
 * soco/chute, impacto, defesa, super/SDM, MAX,
 * entrada e vitoria dele (giro/vento/folha
 * sintetizado original, sem voz imitada e sem
 * beep/glitch de computador); o resto dele ja
 * tinha motivo proprio (especial/unico/taunt/
 * direcionais/selecao giratorios). So quem==2
 * (Assombrado forma-Nuscas herda), outros intactos.
 * 0.96.0 BATUTA (2/6) sons de assinatura: whiff
 * soco/chute, impacto sismico, armadura/Guarda/
 * defesa, carga do Punho Sismico, super/SDM, MAX,
 * entrada e vitoria dele (death metal/punk
 * sintetizado original, sem voz imitada); o resto
 * dele ja tinha motivo proprio (especial/unico/
 * taunt/Prensa/Guarda/selecao). So quem==1
 * (Assombrado forma-Batuta herda), outros intactos.
 * 0.45.0 SONS (auditoria): VS, vitoria (jingle original),
 * selecao com assinatura de cada lutador (+ Assombrado) e
 * chamada do attract, que faltavam (vitoria caia no apito
 * de PRONTO e confirmar era o bip generico do menu).
 * Anti-clipping de verdade: fecharRender mede o pico do
 * buffer e normaliza pra <=1.20 antes do clip suave (pico final <=0.66) (antes
 * buffer denso encostava no clamp duro em 1.0); volumes de
 * canal com folga pra soma (efeito 0.78, musica 0.50).
 * Prioridade de canal: passo/pato (0) nunca cortam KO/
 * vitoria/VS (3) -- sem canal livre o som fraco e descartado
 * em vez de roubar o canal do anuncio. Pan NaN vira centro.
 * Sem dspfirm continua mudo, sem crash (guarda intacta).
 * 0.24.1: BATUTA Punho Sísmico de volta (o riff/gutural
 * do especial toca no lancamento da onda). 0.24.0
 * estilos: NUSCAS giratorio (whoosh de giro subindo/
 * descendo, sem beep de PC/teclado/carregamento), MUSHI
 * judo (tremor grave no chao, agarrao/arremesso com
 * whoosh+impacto, sem zap/escudo), ALEX sumico (whoosh
 * descendo sumindo e subindo nas costas), BATUTA potente
 * mantem riff/gutural. PIU/Darkness iguais.
 * 0.4.2 caracteristicas (Guigo, 2026-12-17): MUSHI fala
 * muito, e bom amigo, faz birra e demora a entender — sons
 * falantes sintetizados (silabas abstratas bla-bla rapido,
 * birra chorosa e pausa com "hm?" subindo de quem demora a
 * entender) misturados ao raio/escudo cibernetico dele, sem
 * voz imitada. ALEX impulsivo, estressa do nada com coisa
 * boba — surtos abruptos e staccato do nada, sem glorificar
 * agressao real. NUSCAS serio, lerdo, de computador — beeps
 * serios e espacados, teclado e carregamento com pausa.
 * BATUTA death metal/punk e PIU rap/pato da 0.4.1 mantidos.
 * Sem dspfirm continua mudo, sem crash.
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
#include "narrador_combos_bin.h" /* voz TTS embutida (bin2o) */
#include "vozes_personagens_bin.h" /* VOZES_2026_12_29 */
#include "piu_pato_bin.h" /* PATO_REAL_PIU_2026_12_30 */
#include "riff_intro_metal_bin.h" /* INTRO_3_VARIANTES_2026_12_30 */

#define TAXA 22050
#define CANAL_MUSICA 0
#define CANAIS_EFEITO 8 /* canais 1..8 em rotacao */

typedef struct { s16 *buf; u32 n; } Som;

/* perfil sonoro de cada lutador: altura (rate do canal), timbre
 * (forma de onda dos motivos), nota base e volume. */
typedef struct { float rate,volume; int onda,baseMidi,gate; float sub; } Perfil;
enum { ONDA_SENO,ONDA_TRI,ONDA_QUADRADA,ONDA_SERRA,ONDA_GUITARRA };
static const Perfil PERFIS[12]={
 /* DARKNESS grave sombrio: serra escura com sub uma oitava abaixo */
 {0.85f,0.95f,ONDA_SERRA,47,0,0.55f},
 /* BATUTA death metal/punk: grave e pesado, volume cheio */
 {0.72f,1.00f,ONDA_QUADRADA,41,0,0.45f},
 /* NUSCAS giratorio serio: triangular leve, sem gate */
 {1.10f,0.85f,ONDA_TRI,57,0,0.0f},
 /* PIU rap/rimas/produtor bobo: agudo, beat e pato sintetizados */
 {1.30f,0.80f,ONDA_TRI,69,0,0.0f},
 /* MUSHI falante de judo: quadrada aguda (bla-bla) */
 {1.15f,0.85f,ONDA_QUADRADA,62,45,0.15f},
 /* ALEX impulsivo do nada: serra curta e percussiva */
 {0.95f,0.95f,ONDA_SERRA,50,0,0.30f},
 {0.80f,0.90f,ONDA_SERRA,43,0,0.50f}, /* dummy Sombra */
 /* JOAO seco/tecnico: quadrada contida */
 {0.92f,0.88f,ONDA_QUADRADA,52,0,0.10f},
 /* JONATHAN gordinho: grave pesado com sub */
 {0.68f,1.00f,ONDA_QUADRADA,38,0,0.50f},
 /* RAFAEL magrao chato: agudo falante com gate */
 {1.22f,0.82f,ONDA_QUADRADA,66,40,0.0f},
 /* GIL ritmo: triangular equilibrada */
 {1.02f,0.88f,ONDA_TRI,57,0,0.05f},
 /* PV rushdown: serra aguda e rapida */
 {1.28f,0.85f,ONDA_SERRA,62,0,0.15f},
};

static int audioOk=0,somLigado=1,musicaLigada=1,musicaAtual=-1;
static int proximoCanal=1;
static u64 canalFim[CANAIS_EFEITO]; /* tick em que libera */
static int canalPrio[CANAIS_EFEITO]; /* 0.45.0 prioridade */
static ndspWaveBuf waveMusica,waveEfeito[CANAIS_EFEITO];
static Som musicas[9]; /* 2026-12-30 menu+7 cenarios+riff intro, 1 por vez */
static Som efeitosGerais[13];        /* SOM_PASSO..SOM_TAUNT genericos */
static Som motivos[12][6]; /* esp/unico/taunt/frente/tras/selecao */
static Som selecaoSombra; /* 0.45.0 assinatura do Assombrado */
static Som piuPato;       /* 0.4.1 pato sintetizado do Piu */
static Som defesaPerfeitaSom; /* 0.29.0 sino limpo do just defend */
static Som cruzadoSom; /* 0.30.0 whoosh descendo do cruzado */
static Som escapeAgarraoSom; /* 0.31.0 estalo subindo do escape */
static Som rolamentoSom; /* 0.32.0 whoosh grave do rolamento */
static Som puniuSom; /* 0.33.0 estalo seco da punicao */
static Som contraAtaqueSom; /* 0.34.0 estalo agudo subindo */
static Som reversalSom; /* 0.35.0 estalo grave subindo */
static Som cancelaDefesaSom; /* 0.36.0 empurrao grave descendo */
static Som recAereaSom; /* 0.37.0 whoosh agudo subindo */
static Som guardaQuebradaSom; /* 0.38.0 vidro/metal quebrando */
static Som modoMaxSom; /* 0.39.0 power-up do MODO MAX */
static Som empurraoCdSom; /* 0.41.0 baque grave do empurrao CD */
static Som tonturaSom; /* 0.50.0 sino girando da tontura */
static Som superSom; /* 0.62.0 super/desespero */
static Som primeiroGolpeSom; /* 0.64.0 sino do 1o golpe */
static Som esquivaSom; /* 0.75.0 whoosh subindo do rolo */
static Som narradorComboSom; /* 2026-12-22 marco 5 */
static Som narradorCombo3Som; /* marco 3 entediado */
static Som narradorCombo7Som; /* marco 7+ empolgado */
static s16 *narradorBuf[2]={NULL,NULL}; /* voz embutida 2026-12-25 */
static int narradorBufAtual=0,narradorCanal=-1;
static Som batutaSons[10]; /* 0.96.0 assinatura do Batuta:
 * soco/chute/impacto/defesa/carga/super/sdm/max/
 * entrada/vitoria (rate do perfil dele ao tocar) */
static Som nuscasSons[9]; /* 0.102.0 assinatura do Nuscas:
 * soco/chute/impacto/defesa/super/sdm/max/entrada/
 * vitoria (rate do perfil dele ao tocar) */
static Som alexSons[9]; /* 0.107.0 assinatura do Alex:
 * soco/chute/impacto/defesa/super/sdm/max/entrada/
 * vitoria (rate do perfil dele ao tocar) */
static Som piuSons[9]; /* 0.112.0 assinatura do Piu:
 * soco/chute/impacto/defesa/super/sdm/max/entrada/
 * vitoria (rate do perfil dele ao tocar) */
static Som mushiSons[10]; /* 0.117.0 assinatura do Mushi:
 * soco/chute/impacto/defesa/carga/super/sdm/max/
 * entrada/vitoria (rate do perfil dele ao tocar) */
static Som darkSons[9]; /* 0.120.0 assinatura do Darkness:
 * garra/chute/impacto/defesa/super/sdm/max/entrada/
 * vitoria (rate do perfil dele ao tocar) */
static int piuTauntPato=0; /* taunt do Piu alterna rima/pato */
static Som menuSons[12]; /* mover..tempo+coracao+VS/vitoria/attract */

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

/* ---- 0.4.2 pecas de personalidade (tudo sintetizado,
 * original, sem voz imitada) ---- */
static void silabaBla(Render *r,float inicio,float dur,float f0,
 float f1,float amp){ /* silaba abstrata do bla-bla do Mushi:
  * fundamental triangular deslizando + formante agudo */
 tom(r,inicio,dur,f0,f1,amp,ONDA_TRI,0.008f,14.0f,0,0);
 tom(r,inicio,dur*0.9f,f0*2.6f,f1*2.4f,amp*0.26f,ONDA_SENO,
     0.006f,18.0f,0,0);}
/* 0.185.0 NARRADOR sintetizado em silabas abstratas com
 * emocao (honesto: NAO e voz gravada nem fala como o
 * video): marco 3 meio entediado (grave, lento, descendo,
 * fraco), marco 5 entusiasmo (5 silabas subindo, sino),
 * marco 7+ muito empolgado (7 silabas rapidas mais
 * agudas, plateia sintetizada + baque). */
static void chamadaNarrador(Render *r,int marco){
 if(marco==3){
  static const float ini[3]={235,218,198};
  for(int i=0;i<3;i++)
   silabaBla(r,i*0.17f,0.20f,ini[i],ini[i]*0.88f,0.20f);}
 else if(marco==5){
  static const float sobe[5]={1.0f,1.12f,1.05f,1.26f,1.42f};
  for(int i=0;i<5;i++){float f=295.0f*sobe[i];
   silabaBla(r,i*0.085f,i==4?0.20f:0.10f,f,
    f*(i==4?1.08f:0.94f),0.30f);}
  tomMidi(r,0.34f,0.30f,93,0.16f,ONDA_TRI,0.001f,11.0f);
  tom(r,0.34f,0.24f,220,90,0.30f,ONDA_SENO,0.001f,12.0f,0,0);}
 else{
  static const float sobe[7]={1.0f,1.10f,1.04f,1.20f,
                              1.14f,1.34f,1.52f};
  for(int i=0;i<7;i++){float f=330.0f*sobe[i];
   silabaBla(r,i*0.062f,i==6?0.24f:0.075f,f,
    f*(i==6?1.10f:0.95f),0.33f);}
  ruido(r,0.30f,0.30f,0.16f,0.30f,0,0.06f,4.0f);
  tomMidi(r,0.37f,0.30f,101,0.18f,ONDA_TRI,0.001f,10.0f);
  tom(r,0.37f,0.28f,260,70,0.48f,ONDA_SENO,0.001f,11.0f,0,0);}}
static void blaRapido(Render *r,float inicio,int n,float passo,
 float amp,float base){ /* Mushi fala muito: silabas rapidas
  * subindo e descendo, sem parar pra respirar */
 static const float sobe[8]={1.0f,1.18f,0.92f,1.25f,
                             1.05f,0.88f,1.15f,1.0f};
 for(int i=0;i<n;i++){float f=base*sobe[i%8];
  silabaBla(r,inicio+i*passo,passo*0.92f,f,f*0.82f,amp);}}
static void birraMushi(Render *r,float inicio,float amp){
 /* birra do Mushi: tres choramingos sintetizados descendo,
  * cada um mais manhoso (textura abstrata, nao e voz) */
 static const float ini[3]={620,660,705};
 static const float fim[3]={430,440,385};
 for(int i=0;i<3;i++){float t=inicio+i*0.105f;
  silabaBla(r,t,0.13f,ini[i],fim[i],amp);
  tom(r,t,0.13f,ini[i]*0.5f,fim[i]*0.5f,amp*0.35f,ONDA_SERRA,
      0.01f,10.0f,16,0);}} /* tremolo de manhoso */
static void pausaEntender(Render *r,float inicio,float amp){
 /* Mushi demora a entender: silencio (quem chama agenda o
  * vazio) e um "hm?" sintetizado subindo, sozinho */
 silabaBla(r,inicio,0.11f,375,525,amp);}
static void estresseAlex(Render *r,float inicio,float amp){
 /* Alex estressa do nada com coisa boba: surto abrupto e
  * staccato sintetizado (sem voz, sem glorificar agressao) */
 static const float notas[4]={330,392,311,466};
 for(int i=0;i<4;i++){float t=inicio+i*0.055f;
  tom(r,t,0.07f,notas[i],notas[i]*0.9f,amp,ONDA_SERRA,
      0.002f,20.0f,0,0.25f);
  ruido(r,t,0.04f,amp*0.4f,0.4f,1,0.001f,34.0f);}}
static void resmungoAlex(Render *r,float inicio,float amp){
 /* Alex recuando ainda estressado: resmungo curto descendo */
 static const float notas[3]={392,330,262};
 for(int i=0;i<3;i++)
  tom(r,inicio+i*0.07f,0.09f,notas[i],notas[i]*0.92f,amp,
      ONDA_SERRA,0.004f,16.0f,0,0.25f);}

static Som fecharRender(Render *r){
 Som s;s.buf=NULL;s.n=0;
 if(!r->mix||r->n<=0){free(r->mix);return s;}
 s.buf=(s16*)linearAlloc((size_t)r->n*sizeof(s16));
 if(!s.buf){free(r->mix);return s;}
 /* 0.45.0 anti-clipping: mede o pico e normaliza o buffer
  * inteiro pra <=1.20 (sem mudar o timbre); depois o clip
  * suave entrega pico final <=0.66, longe do clamp duro e
  * com folga pra soma dos canais no NDSP */
 float pico=0;
 for(int i=0;i<r->n;i++){float a=fabsf(r->mix[i]);
  if(a>pico)pico=a;}
 float ganho=pico>1.20f?1.20f/pico:1.0f;
 for(int i=0;i<r->n;i++){float x=r->mix[i]*ganho;
  x=x/(1.0f+fabsf(x)*0.55f)*0.92f; /* clip suave */
  if(x>0.92f)x=0.92f;
  if(x<-0.92f)x=-0.92f;
  s.buf[i]=(s16)(x*32767.0f);}
 s.n=(u32)r->n;
 DSP_FlushDataCache(s.buf,s.n*sizeof(s16));
 free(r->mix);return s;}
/* PATO_REAL_PIU_2026_12_30: grasnado real do Piu
 * (autorizado por ele, enviado pelo Guigo), recorte
 * dos dois grasnados iniciais em data/piu_pato.bin
 * PCM16 mono 22050Hz 0,58s, embutido via bin2o.
 * So som de pato do taunt (alternando) e do idle
 * raro; frase de referencia de voz dele vem depois
 * e nao nasce deste audio. Bin invalido = 0 e quem
 * chama mantem o quack sintetizado de reserva. */
static int carregarPatoRealPiu(Som *s){
 int bytes=(int)piu_pato_bin_size;
 if(bytes<2||bytes>22050*2)return 0;
 s->n=(u32)(bytes/2);
 s->buf=(s16*)linearAlloc((size_t)s->n*sizeof(s16));
 if(!s->buf){s->n=0;return 0;}
 memcpy(s->buf,piu_pato_bin,(size_t)s->n*sizeof(s16));
 DSP_FlushDataCache(s->buf,s->n*sizeof(s16));
 return 1;}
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
 efeitosGerais[SOM_DEFESA]=fecharRender(&r);
 r=abrirRender(0.24f,111); /* defesa perfeita: sino agudo subindo */
 tomMidi(&r,0,0.22f,88,0.42f,ONDA_TRI,0.001f,10.0f);
 tomMidi(&r,0.05f,0.18f,95,0.30f,ONDA_TRI,0.001f,12.0f);
 ruido(&r,0,0.04f,0.18f,0.6f,1,0.001f,45.0f);
 defesaPerfeitaSom=fecharRender(&r);
 r=abrirRender(0.22f,112); /* cruzado: whoosh descendo por cima */
 tom(&r,0,0.20f,1500,420,0.40f,ONDA_TRI,0.003f,9.0f,0,0);
 ruido(&r,0,0.16f,0.45f,0.55f,1,0.002f,12.0f);
 cruzadoSom=fecharRender(&r);
 r=abrirRender(0.20f,113); /* escape: estalo subindo, soltou */
 tom(&r,0,0.18f,620,1900,0.42f,ONDA_TRI,0.002f,10.0f,0,0);
 ruido(&r,0,0.06f,0.30f,0.55f,1,0.001f,35.0f);
 escapeAgarraoSom=fecharRender(&r);
 r=abrirRender(0.26f,114); /* rolamento: whoosh grave no chao */
 tom(&r,0,0.24f,420,150,0.40f,ONDA_TRI,0.01f,7.0f,0,0);
 ruido(&r,0,0.22f,0.50f,0.22f,1,0.03f,9.0f);
 rolamentoSom=fecharRender(&r);
 r=abrirRender(0.18f,115); /* punicao: estalo seco descendo */
 tom(&r,0,0.16f,2600,900,0.45f,ONDA_TRI,0.001f,14.0f,0,0);
 ruido(&r,0,0.10f,0.55f,0.35f,0,0.001f,24.0f);
 puniuSom=fecharRender(&r);
 r=abrirRender(0.20f,116); /* contra-ataque: estalo agudo
  * SUBINDO, interrompeu a preparacao (oposto da punicao) */
 tom(&r,0,0.18f,1700,3400,0.45f,ONDA_TRI,0.001f,12.0f,0,0);
 ruido(&r,0,0.08f,0.40f,0.45f,0,0.001f,28.0f);
 contraAtaqueSom=fecharRender(&r);
 r=abrirRender(0.22f,117); /* reversal: estalo grave SUBINDO,
  * levantou ja atacando (diferente do escape, mais agudo) */
 tom(&r,0,0.20f,340,1250,0.45f,ONDA_TRI,0.002f,10.0f,0,0);
 ruido(&r,0,0.10f,0.50f,0.40f,1,0.001f,20.0f);
 reversalSom=fecharRender(&r);
 r=abrirRender(0.24f,118); /* cancela defesa: empurrao
  * grave DESCENDO, abriu espaco (oposto do reversal) */
 tom(&r,0,0.22f,900,220,0.48f,ONDA_TRI,0.002f,9.0f,0,0);
 ruido(&r,0,0.14f,0.60f,0.35f,1,0.002f,16.0f);
 cancelaDefesaSom=fecharRender(&r);
 r=abrirRender(0.20f,119); /* recuperacao aerea: whoosh
  * agudo SUBINDO, cambalhota no ar (oposto do cancela) */
 tom(&r,0,0.18f,1100,3000,0.42f,ONDA_TRI,0.004f,11.0f,0,0);
 ruido(&r,0,0.14f,0.55f,0.40f,1,0.01f,14.0f);
 recAereaSom=fecharRender(&r);
 r=abrirRender(0.36f,120); /* guarda quebrada: estalos de
  * vidro/metal descendo + baque grave (quebrou a defesa) */
 ruido(&r,0,0.16f,0.85f,0.45f,1,0.001f,16.0f);
 tom(&r,0,0.30f,2100,240,0.42f,ONDA_SERRA,0.001f,8.0f,0,0);
 tomMidi(&r,0.02f,0.24f,91,0.30f,ONDA_TRI,0.001f,14.0f);
 tomMidi(&r,0.07f,0.20f,84,0.28f,ONDA_TRI,0.001f,16.0f);
 tom(&r,0.03f,0.30f,170,46,0.85f,ONDA_SENO,0.002f,9.0f,0,0);
 guardaQuebradaSom=fecharRender(&r);
 r=abrirRender(0.55f,121); /* modo max: whoosh subindo +
  * power chord de guitarra + sino dourado (power-up KOF) */
 ruido(&r,0,0.30f,0.55f,0.45f,1,0.05f,6.0f);
 tom(&r,0,0.34f,220,880,0.40f,ONDA_SERRA,0.01f,5.0f,0,0);
 tomMidi(&r,0.10f,0.42f,52,0.55f,ONDA_GUITARRA,0.002f,4.5f);
 tomMidi(&r,0.10f,0.42f,59,0.42f,ONDA_GUITARRA,0.002f,4.5f);
 tomMidi(&r,0.10f,0.42f,64,0.38f,ONDA_GUITARRA,0.002f,4.5f);
 tomMidi(&r,0.16f,0.34f,88,0.30f,ONDA_TRI,0.001f,9.0f);
 modoMaxSom=fecharRender(&r);
 r=abrirRender(0.34f,122); /* empurrao CD: baque grave que
  * joga longe -- sub descendo fundo + estalo de impacto +
  * ruido grave (padrao do cancela defesa, mais pesado) */
 tom(&r,0,0.30f,170,40,0.92f,ONDA_SENO,0.002f,8.0f,0,0);
 tom(&r,0,0.16f,760,170,0.50f,ONDA_TRI,0.001f,14.0f,0,0);
 ruido(&r,0,0.18f,0.70f,0.30f,1,0.001f,13.0f);
 empurraoCdSom=fecharRender(&r);
 r=abrirRender(0.60f,123); /* 0.50.0 tontura: sino agudo
  * girando e descendo (estrelinhas) + baque curto */
 tom(&r,0,0.42f,1900,520,0.40f,ONDA_TRI,0.002f,7.0f,0,0);
 tomMidi(&r,0,0.30f,91,0.30f,ONDA_TRI,0.001f,11.0f);
 tomMidi(&r,0.09f,0.28f,88,0.28f,ONDA_TRI,0.001f,11.0f);
 tomMidi(&r,0.18f,0.28f,84,0.26f,ONDA_TRI,0.001f,10.0f);
 tomMidi(&r,0.27f,0.30f,79,0.24f,ONDA_TRI,0.001f,9.0f);
 tom(&r,0,0.22f,240,70,0.55f,ONDA_SENO,0.001f,12.0f,0,0);
 tonturaSom=fecharRender(&r);
 r=abrirRender(0.85f,124); /* 0.62.0 SUPER: whoosh
  * subindo da congelada + power chord de guitarra +
  * sino dourado + baque grave (original, sem voz;
  * rate por lutador ao tocar) */
 ruido(&r,0,0.34f,0.50f,0.45f,1,0.04f,6.0f);
 tom(&r,0,0.36f,196,1175,0.42f,ONDA_SERRA,0.01f,4.5f,0,0.3f);
 for(int i=0;i<3;i++)tomMidi(&r,0.30f,0.52f,
  45+(i==1?7:i==2?12:0),0.40f,ONDA_GUITARRA,0.002f,4.0f);
 tomMidi(&r,0.30f,0.48f,88,0.30f,ONDA_TRI,0.001f,7.0f);
 tom(&r,0.30f,0.42f,150,38,0.90f,ONDA_SENO,0.002f,7.0f,0,0);
 ruido(&r,0.30f,0.22f,0.42f,0.35f,1,0.002f,12.0f);
 superSom=fecharRender(&r);
 r=abrirRender(0.28f,125); /* 0.64.0 PRIMEIRO GOLPE: sino
  * de abertura subindo rapido (mais agudo/curto que o
  * contra-ataque; original, sem voz) */
 tom(&r,0,0.24f,2400,4300,0.42f,ONDA_TRI,0.001f,11.0f,0,0);
 tomMidi(&r,0.05f,0.20f,93,0.28f,ONDA_TRI,0.001f,13.0f);
 ruido(&r,0,0.06f,0.30f,0.45f,0,0.001f,30.0f);
 primeiroGolpeSom=fecharRender(&r);
 r=abrirRender(0.34f,126); /* 0.75.0 ESQUIVA ROLANDO:
  * whoosh SUBINDO proprio (ruido crescendo + tom
  * 520->2350) -- diferente do rolamento de recuperacao
  * (grave descendo 420->150) e da recuperacao aerea
  * (agudo curto 1100->3000); original, sem voz */
 ruido(&r,0,0.30f,0.55f,0.38f,1,0.07f,5.5f);
 tom(&r,0,0.30f,520,2350,0.38f,ONDA_TRI,0.05f,6.0f,0,0);
 tom(&r,0.04f,0.24f,260,1180,0.22f,ONDA_SENO,0.05f,7.0f,0,0);
 esquivaSom=fecharRender(&r);
 /* 0.185.0 narrador em silabas sintetizadas com emocao
  * (chamadaNarrador; sem voz gravada, honesto) */
 r=abrirRender(0.58f,127);chamadaNarrador(&r,5);
 narradorComboSom=fecharRender(&r);
 r=abrirRender(0.62f,128);chamadaNarrador(&r,3);
 narradorCombo3Som=fecharRender(&r);
 r=abrirRender(0.64f,129);chamadaNarrador(&r,7);
 narradorCombo7Som=fecharRender(&r);}

/* motivos tonais por lutador: especial, unico, taunt e
 * direcionais frente/tras, com altura, timbre e frase proprios
 * (sem imitar voz: so instrumento/efeito sintetizado).
 * 0.4.1: Batuta (q=1) death metal/punk e Piu (q=3) rap/rimas/
 * produtor bobo ganham receitas proprias. 0.4.2: Nuscas
 * (q=2) serio/lerdo/PC, Mushi (q=4) falante bla-bla/birra/
 * pausa e Alex (q=5) impulsivo do nada tambem; so o
 * Darkness mantem a frase generica do perfil. Duracoes dos
 * buffers iguais as de antes (mecanica/tempo inalterados). */
static void renderizarMotivos(void){
 static const signed char fraseEsp[12][4]={
  {0,6,11,-99},{0,-5,0,-99},{0,0,6,0},{0,4,7,12},{0,12,7,12},{0,-2,3,-99},
  {0,-6,-99,-99},{0,0,-4,0},{0,-5,0,-5},{0,4,9,4},{0,7,12,7},{0,12,7,12}};
 static const signed char fraseUni[12][5]={
  {0,3,6,11,12},{0,0,-5,-2,0},{0,6,0,6,12},{0,4,7,12,16},
  {0,12,19,12,24},{0,3,0,7,12},{0,3,6,11,12},
  {0,-4,0,3,0},{0,0,-5,-2,0},{12,12,12,19,12},
  {0,4,7,12,7},{0,7,12,16,19}};
 static const signed char fraseTaunt[12][4]={
  {0,-4,-9,-99},{0,-3,-7,-99},{12,6,12,-99},{7,12,16,12},
  {12,12,19,-99},{7,3,0,-99},{0,-6,-99,-99},
  {0,0,-4,-99},{0,-3,-7,-99},{12,12,12,12},
  {7,12,7,-99},{12,16,19,12}};
 static const int ordemMotivos[11]={0,1,2,3,4,5,7,8,9,10,11};
 for(int qi=0;qi<11;qi++){int q=ordemMotivos[qi];
  const Perfil *p=&PERFIS[q];Render r;
  if(q==1){ /* BATUTA death metal/punk (rate x0.72: grave) */
   static const signed char riff[8]={45,45,48,45,45,51,50,48};
   r=abrirRender(0.55f,200+q); /* especial Punho Sísmico: riff palm mute +
    * bateria punk + gutural curto (toca ao lancar a onda) */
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
   r=abrirRender(0.45f,260+q); /* frente Prensa Potente:
    * riff rapido subindo + bateria punk */
   for(int i=0;i<6;i++)riffPalm(&r,i*0.06f,43+i*2,0.1f,0.5f);
   bateriaPunk(&r,0,6,0.06f,0.6f);
   motivos[q][3]=fecharRender(&r);
   r=abrirRender(0.50f,280+q); /* tras Guarda Potente:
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
   /* 0.5.0 preguica/mordomia: bocejo descendo no fim */
   tom(&r,0.55f,0.15f,660,330,0.26f,ONDA_SENO,0.04f,8.0f,0,0.15f);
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
  if(q==2){ /* NUSCAS giratorio serio: whoosh de giro */
   r=abrirRender(0.55f,200+q); /* especial Giro Samambaia:
    * vento girando subindo e descendo em voltas */
   for(int i=0;i<4;i++){float t=i*0.12f;
    ruido(&r,t,0.16f,0.5f,0.35f,1,0.05f,12.0f);
    tom(&r,t,0.16f,420+i*160,980-i*120,0.20f,ONDA_TRI,
        0.03f,10.0f,0,0);}
   motivos[q][0]=fecharRender(&r);
   r=abrirRender(0.95f,220+q); /* unico Agarrao Giratorio:
    * giro longo acelerando e impacto no arremesso */
   for(int i=0;i<6;i++){float t=i*0.11f;
    ruido(&r,t,0.15f,0.45f,0.35f,1,0.04f,12.0f);
    tom(&r,t,0.15f,380+i*130,900,0.18f,ONDA_TRI,
        0.03f,10.0f,0,0);}
   tom(&r,0.72f,0.22f,180,55,0.7f,ONDA_SENO,0.001f,16.0f,0,0);
   motivos[q][1]=fecharRender(&r);
   r=abrirRender(0.70f,240+q); /* taunt serio girando:
    * duas voltas calmas, sem pressa */
   for(int i=0;i<3;i++){float t=i*0.20f;
    ruido(&r,t,0.22f,0.35f,0.3f,1,0.08f,8.0f);
    tom(&r,t,0.22f,520,860,0.16f,ONDA_TRI,0.06f,7.0f,0,0);}
   motivos[q][2]=fecharRender(&r);
   r=abrirRender(0.45f,260+q); /* frente Chute Giratorio:
    * whoosh subindo rapido */
   ruido(&r,0.02f,0.34f,0.55f,0.35f,1,0.06f,10.0f);
   tom(&r,0.02f,0.34f,460,1320,0.22f,ONDA_TRI,0.05f,9.0f,0,0);
   motivos[q][3]=fecharRender(&r);
   r=abrirRender(0.45f,280+q); /* tras Recuo Giratorio:
    * whoosh descendo recuando */
   ruido(&r,0.02f,0.34f,0.5f,0.35f,1,0.04f,10.0f);
   tom(&r,0.02f,0.34f,1180,430,0.20f,ONDA_TRI,0.04f,9.0f,0,0);
   motivos[q][4]=fecharRender(&r);
   continue;}
  if(q==4){ /* MUSHI fala muito, bom amigo, birra, demora a
    * entender (rate x1.15: bla-bla sai mais rapido/agudo) */
   r=abrirRender(0.55f,200+q); /* especial Tremor no Chao:
    * bla-bla + estrondo grave rolando pelo chao */
   blaRapido(&r,0.01f,7,0.062f,0.4f,540);
   tom(&r,0.08f,0.42f,96,42,0.85f,ONDA_SENO,0.01f,7.0f,0,0.5f);
   ruido(&r,0.08f,0.40f,0.4f,0.18f,1,0.03f,7.0f);
   motivos[q][0]=fecharRender(&r);
   r=abrirRender(0.95f,220+q); /* unico Arremesso de Judo:
    * bla-bla, pausa de quem demora a entender, birra e
    * whoosh do arremesso com impacto no chao */
   blaRapido(&r,0.01f,6,0.06f,0.4f,545);
   pausaEntender(&r,0.52f,0.38f); /* vazio 0.37-0.52: pensando */
   birraMushi(&r,0.64f,0.34f);
   ruido(&r,0.66f,0.24f,0.5f,0.35f,1,0.05f,10.0f);
   tom(&r,0.80f,0.16f,150,48,0.8f,ONDA_SENO,0.001f,16.0f,0,0);
   motivos[q][1]=fecharRender(&r);
   r=abrirRender(0.70f,240+q); /* taunt: bla-bla rapido,
    * pausa demora a entender e birra (so provoca, +energia) */
   blaRapido(&r,0.01f,4,0.058f,0.42f,550);
   pausaEntender(&r,0.36f,0.4f); /* vazio 0.24-0.36: pensando */
   birraMushi(&r,0.48f,0.38f);
   /* 0.5.0 drama: suspiro longo descendo (preocupacao) */
   tom(&r,0.52f,0.17f,520,240,0.30f,ONDA_SENO,0.03f,7.0f,0,0.2f);
   ruido(&r,0.52f,0.16f,0.16f,0.25f,1,0.04f,8.0f);
   motivos[q][2]=fecharRender(&r);
   r=abrirRender(0.45f,260+q); /* frente Agarrao de Judo:
    * bla-bla curto avancando + whoosh do agarrao */
   blaRapido(&r,0.01f,4,0.055f,0.4f,560);
   ruido(&r,0.14f,0.24f,0.5f,0.35f,1,0.04f,11.0f);
   tom(&r,0.26f,0.16f,170,55,0.7f,ONDA_SENO,0.001f,16.0f,0,0);
   motivos[q][3]=fecharRender(&r);
   r=abrirRender(0.45f,280+q); /* tras Postura de Judo:
    * birra recuando + tom grave firme da postura */
   birraMushi(&r,0.01f,0.34f);
   tom(&r,0.05f,0.36f,147,147,0.34f,ONDA_SENO,0.02f,6.0f,18,0.5f);
   motivos[q][4]=fecharRender(&r);
   continue;}
  if(q==5){ /* ALEX impulsivo, estressa do nada com coisa
    * boba (surto sintetizado, sem glorificar agressao real) */
   r=abrirRender(0.55f,200+q); /* especial Dash Punch: surto
    * abrupto do nada + rajada do avanco e impacto */
   estresseAlex(&r,0.01f,0.42f);
   ruido(&r,0.05f,0.3f,0.45f,0.32f,1,0.04f,10.0f);
   tom(&r,0.30f,0.2f,165,55,0.75f,ONDA_SENO,0.001f,18.0f,0,0);
   motivos[q][0]=fecharRender(&r);
   r=abrirRender(0.95f,220+q); /* unico Golpe nas Costas:
    * calmo, some (whoosh descendo) e bate atras */
   tomMidi(&r,0.01f,0.16f,57,0.26f,ONDA_TRI,0.005f,10.0f);
   /* 0.107.0 sumico/aparicao de verdade: whoosh
    * descendo sumindo e subindo nas costas (era
    * so o surto, sem leitura de sumir) */
   ruido(&r,0.10f,0.20f,0.46f,0.42f,1,0.03f,12.0f);
   tom(&r,0.10f,0.20f,1250,340,0.20f,ONDA_TRI,0.03f,11.0f,0,0);
   tom(&r,0.32f,0.16f,380,1150,0.18f,ONDA_TRI,0.02f,12.0f,0,0);
   estresseAlex(&r,0.24f,0.44f);
   tom(&r,0.48f,0.22f,150,50,0.8f,ONDA_SENO,0.001f,16.0f,0,0);
   estresseAlex(&r,0.62f,0.36f);
   tom(&r,0.80f,0.14f,220,80,0.6f,ONDA_SENO,0.001f,20.0f,0,0);
   motivos[q][1]=fecharRender(&r);
   r=abrirRender(0.70f,240+q); /* taunt: normalzinho e de
    * repente estressa com coisa boba (so provoca, +energia) */
   tomMidi(&r,0.01f,0.15f,57,0.28f,ONDA_TRI,0.005f,10.0f);
   tomMidi(&r,0.16f,0.15f,60,0.28f,ONDA_TRI,0.005f,10.0f);
   /* 0.5.0 drama: tchan teatral da historia dele */
   tomMidi(&r,0.30f,0.20f,76,0.30f,ONDA_TRI,0.001f,9.0f);
   tomMidi(&r,0.30f,0.20f,72,0.24f,ONDA_TRI,0.001f,9.0f);
   tomMidi(&r,0.30f,0.20f,67,0.20f,ONDA_TRI,0.001f,9.0f);
   estresseAlex(&r,0.38f,0.46f); /* do nada, sem aviso */
   resmungoAlex(&r,0.58f,0.3f);
   motivos[q][2]=fecharRender(&r);
   r=abrirRender(0.45f,260+q); /* frente Sumico pras Costas:
    * surto curto + whoosh sumindo e reaparecendo */
   estresseAlex(&r,0.01f,0.4f);
   ruido(&r,0.08f,0.2f,0.5f,0.42f,1,0.03f,14.0f);
   tom(&r,0.06f,0.2f,1100,380,0.20f,ONDA_TRI,0.03f,11.0f,0,0);
   tom(&r,0.28f,0.14f,420,980,0.18f,ONDA_TRI,0.02f,12.0f,0,0);
   motivos[q][3]=fecharRender(&r);
   r=abrirRender(0.45f,280+q); /* tras Sumir Recuando:
    * resmungo descendo + whoosh sumindo pra tras */
   resmungoAlex(&r,0.01f,0.38f);
   /* 0.107.0 Sumir Recuando soa sumindo: whoosh
    * descendo pra tras + corte seco no fim (era
    * um sino agudo generico de defesa, sem o
    * whoosh que o comentario prometia) */
   ruido(&r,0.16f,0.24f,0.50f,0.42f,1,0.02f,11.0f);
   tom(&r,0.16f,0.24f,1350,300,0.22f,ONDA_TRI,0.02f,10.0f,0,0);
   ruido(&r,0.36f,0.07f,0.42f,0.62f,1,0.001f,34.0f);
   tom(&r,0.36f,0.07f,2400,900,0.20f,ONDA_TRI,0.001f,30.0f,0,0);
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
 /* 0.45.0 SELECAO: assinatura curta de cada lutador ao
  * confirmar na grade (0.5s, timbre/altura do perfil dele,
  * sem voz): Darkness serra grave subindo, Batuta riff
  * palm, Nuscas giro triangular, Piu beat curto, Mushi
  * bla-bla curto, Alex surto curto. Rate do perfil ao
  * tocar, igual aos outros motivos. */
 for(int qi=0;qi<11;qi++){int q=ordemMotivos[qi];
  Render r=abrirRender(0.50f,260+q);
  const Perfil*pf=&PERFIS[q];
  if(q==1){riffPalm(&r,0.0f,pf->baseMidi,0.16f,0.62f);
   riffPalm(&r,0.13f,pf->baseMidi,0.16f,0.62f);
   acordeDeath(&r,0.26f,pf->baseMidi+3,0.24f,0.55f);}
  else if(q==3){beatRap(&r,0.0f,4,0.11f,0.55f,45);}
  else if(q==4){blaRapido(&r,0.0f,4,0.085f,0.52f,520);
   pausaEntender(&r,0.36f,0.45f);}
  else if(q==5){estresseAlex(&r,0.0f,0.55f);
   tomMidi(&r,0.28f,0.20f,pf->baseMidi+12,0.42f,
           ONDA_SERRA,0.003f,9.0f);}
  else if(q==2){tom(&r,0,0.30f,500,1500,0.42f,ONDA_TRI,
                     0.02f,5.0f,0,0);
   tom(&r,0.18f,0.28f,1500,760,0.36f,ONDA_TRI,0.02f,6.0f,0,0);
   tomMidi(&r,0.34f,0.16f,pf->baseMidi+12,0.36f,
           ONDA_TRI,0.003f,10.0f);}
  else{tom(&r,0,0.42f,freqMidi((float)pf->baseMidi),
           freqMidi((float)pf->baseMidi+7),0.50f,ONDA_SERRA,
           0.01f,4.5f,0,0.55f);
   tomMidi(&r,0.30f,0.20f,pf->baseMidi+19,0.30f,
           ONDA_TRI,0.003f,9.0f);}
  motivos[q][5]=fecharRender(&r);}
 {Render r=abrirRender(0.55f,266); /* Assombrado: sombra
   * descendo com sino torto (quem=6 na selecao) */
  tom(&r,0,0.50f,392,98,0.50f,ONDA_SERRA,0.02f,4.0f,0,0.6f);
  tomMidi(&r,0.05f,0.34f,78,0.26f,ONDA_TRI,0.004f,7.0f);
  tomMidi(&r,0.22f,0.30f,75,0.24f,ONDA_TRI,0.004f,8.0f);
  ruido(&r,0,0.40f,0.22f,0.12f,0,0.05f,6.0f);
  selecaoSombra=fecharRender(&r);}
 /* PATO_REAL_PIU_2026_12_30: buffer proprio com o
  * grasnado real (taunt alternando e idle raro do
  * nada, tipo espirro; rate 1.0 ao tocar); sem bin
  * valido, reserva sintetizada de sempre */
 if(!carregarPatoRealPiu(&piuPato)){
  Render r=abrirRender(0.55f,299);
  patoQuack(&r,0.03f,0.62f);
  piuPato=fecharRender(&r);}}

/* 0.96.0 BATUTA: receitas de assinatura (death metal/
 * punk sintetizado original, sem voz imitada; alturas
 * pensadas pro rate x0.72 do perfil, igual aos motivos
 * dele). Duracoes reais = buffer/0.72. */
static void renderizarBatuta(void){
 Render r;
 r=abrirRender(0.20f,501); /* whiff soco pesado: rajada
  * grave de ar + palm mute curto no fim do arco */
 ruido(&r,0,0.16f,0.62f,0.16f,1,0.035f,13.0f);
 ruido(&r,0,0.16f,0.42f,0.05f,0,0.035f,13.0f);
 riffPalm(&r,0.10f,41,0.09f,0.34f);
 batutaSons[0]=fecharRender(&r);
 r=abrirRender(0.28f,502); /* whiff chute/rasteira/CD:
  * varredura mais longa e grave que o soco */
 ruido(&r,0,0.24f,0.64f,0.12f,1,0.055f,9.0f);
 ruido(&r,0,0.24f,0.46f,0.04f,0,0.055f,9.0f);
 riffPalm(&r,0.16f,38,0.11f,0.36f);
 batutaSons[1]=fecharRender(&r);
 r=abrirRender(0.38f,503); /* impacto dele (soco/chute/
  * Prensa/Agarrao/Punho/super): baque sismico fundo +
  * palm + caixa punk, sem sino de sistema */
 tom(&r,0,0.34f,128,34,1.00f,ONDA_SENO,0.001f,10.0f,0,0.5f);
 ruido(&r,0,0.20f,0.72f,0.14f,0,0.001f,16.0f);
 riffPalm(&r,0,41,0.16f,0.52f);
 caixaBateria(&r,0,0.42f);bumbo(&r,0,0.72f);
 batutaSons[2]=fecharRender(&r);
 r=abrirRender(0.30f,504); /* armadura/Guarda Potente/
  * defesa dele: metal grave batendo na armadura +
  * gutural curto segurando (nao e o toque agudo
  * generico da defesa de todo mundo) */
 tomMidi(&r,0,0.24f,55,0.46f,ONDA_TRI,0.001f,15.0f);
 tomMidi(&r,0,0.18f,62,0.26f,ONDA_TRI,0.001f,20.0f);
 ruido(&r,0,0.08f,0.42f,0.30f,1,0.001f,32.0f);
 tom(&r,0,0.26f,104,46,0.62f,ONDA_SENO,0.002f,12.0f,0,0);
 gutural(&r,0.02f,0.24f,0.30f);
 batutaSons[3]=fecharRender(&r);
 r=abrirRender(0.42f,505); /* carga do Punho Sismico
  * (startup; o disparo segue no motivo especial dele):
  * palm subindo em degraus + gutural crescendo */
 {static const signed char sobe[5]={41,41,45,48,51};
  for(int i=0;i<5;i++)riffPalm(&r,i*0.072f,sobe[i],
   0.10f,0.34f+i*0.07f);}
 bateriaPunk(&r,0,5,0.072f,0.42f);
 gutural(&r,0.04f,0.34f,0.32f);
 tom(&r,0,0.40f,72,144,0.34f,ONDA_SENO,0.05f,4.0f,0,0);
 batutaSons[4]=fecharRender(&r);
 r=abrirRender(0.95f,506); /* super Onda Sismica
  * Gigante: congelada com riff em galope, gutural
  * longo e acorde death no impacto (sem o sino
  * dourado generico do super de todo mundo) */
 for(int i=0;i<8;i++)riffPalm(&r,i*0.062f,
  i%4==3?48:41,0.11f,0.52f);
 bateriaPunk(&r,0,8,0.062f,0.60f);
 gutural(&r,0.02f,0.52f,0.40f);
 acordeDeath(&r,0.52f,41,0.42f,0.58f);
 tom(&r,0.52f,0.40f,140,32,0.95f,ONDA_SENO,0.002f,7.0f,0,0.5f);
 caixaBateria(&r,0.52f,0.52f);bumbo(&r,0.52f,0.85f);
 batutaSons[5]=fecharRender(&r);
 r=abrirRender(1.15f,507); /* SDM: o super dele mais
  * grave, lento e fundo (vida baixa), segundo acorde
  * descendo e baque maior */
 for(int i=0;i<8;i++)riffPalm(&r,i*0.075f,
  i%4==3?46:38,0.13f,0.56f);
 bateriaPunk(&r,0,8,0.075f,0.64f);
 gutural(&r,0.02f,0.66f,0.46f);
 acordeDeath(&r,0.62f,38,0.38f,0.60f);
 acordeDeath(&r,0.88f,36,0.26f,0.58f);
 tom(&r,0.62f,0.48f,118,26,1.00f,ONDA_SENO,0.002f,6.0f,0,0.6f);
 caixaBateria(&r,0.62f,0.56f);bumbo(&r,0.62f,0.92f);
 batutaSons[6]=fecharRender(&r);
 r=abrirRender(0.65f,508); /* Modo MAX dele: riff
  * subindo + acorde death sustentado (sem o sino
  * dourado generico do MAX) */
 {static const signed char sobe[4]={41,45,48,53};
  for(int i=0;i<4;i++)riffPalm(&r,i*0.07f,sobe[i],
   0.11f,0.50f);}
 bateriaPunk(&r,0,4,0.07f,0.54f);
 acordeDeath(&r,0.30f,45,0.34f,0.56f);
 gutural(&r,0.30f,0.30f,0.34f);
 batutaSons[7]=fecharRender(&r);
 r=abrirRender(0.85f,509); /* entrada dele (75 ticks do
  * ASSALTO): palm grave, gutural do rugido e acorde
  * death assentando o peso, junto do PRONTO */
 riffPalm(&r,0,41,0.16f,0.58f);
 riffPalm(&r,0.14f,41,0.16f,0.58f);
 bumbo(&r,0,0.80f);caixaBateria(&r,0.28f,0.48f);
 gutural(&r,0.10f,0.52f,0.44f);
 acordeDeath(&r,0.34f,44,0.48f,0.56f);
 batutaSons[8]=fecharRender(&r);
 r=abrirRender(1.45f,510); /* vitoria dele (mesma
  * duracao do jingle generico, no lugar dele quando
  * ele vence): riff descendo em degraus, bateria
  * punk e acorde death final com gutural */
 {static const signed char desce[5]={53,51,48,45,41};
  for(int i=0;i<5;i++)riffPalm(&r,i*0.13f,desce[i],
   0.16f,0.54f);}
 bateriaPunk(&r,0,10,0.065f,0.52f);
 gutural(&r,0.08f,0.58f,0.38f);
 acordeDeath(&r,0.72f,41,0.66f,0.60f);
 bumbo(&r,0.72f,0.88f);caixaBateria(&r,0.72f,0.52f);
 batutaSons[9]=fecharRender(&r);}

/* 0.102.0 NUSCAS: receitas de assinatura (giro/
 * vento/folha sintetizado original, sem voz
 * imitada e sem beep/glitch de computador;
 * alturas pensadas pro rate x1.10 do perfil,
 * igual aos motivos dele). Duracoes reais =
 * buffer/1.10. Pecas: farfalhar de folha (pulsos
 * curtos de ruido agudo), assobio de giro (tom
 * triangular deslizando) e volta de vento
 * (ruido crescendo + assobio da volta). */
static void farfalharFolha(Render *r,float inicio,int n,
 float passo,float amp){
 for(int i=0;i<n;i++)
  ruido(r,inicio+i*passo,0.045f,amp,0.62f,1,0.004f,42.0f);}
static void voltaVento(Render *r,float inicio,float dur,
 float f0,float f1,float amp){
 ruido(r,inicio,dur,amp,0.38f,1,dur*0.35f,9.0f);
 tom(r,inicio,dur,f0,f1,amp*0.42f,ONDA_TRI,
     dur*0.30f,8.0f,0,0);}
static void renderizarNuscas(void){
 Render r;
 r=abrirRender(0.16f,601); /* whiff soco girando:
  * volta curta de vento subindo + farfalhar */
 voltaVento(&r,0,0.13f,680,1520,0.55f);
 farfalharFolha(&r,0.02f,2,0.05f,0.30f);
 nuscasSons[0]=fecharRender(&r);
 r=abrirRender(0.24f,602); /* whiff chute/CD: volta
  * mais longa e aberta que o soco */
 voltaVento(&r,0,0.20f,500,1680,0.60f);
 ruido(&r,0,0.20f,0.26f,0.08f,0,0.05f,10.0f);
 farfalharFolha(&r,0.03f,3,0.055f,0.32f);
 nuscasSons[1]=fecharRender(&r);
 r=abrirRender(0.32f,603); /* impacto dele (soco/
  * chute/giro/agarrao/super): baque de vento e
  * folha + assobio descendo da volta que bateu,
  * sem sino de sistema */
 tom(&r,0,0.28f,215,58,0.88f,ONDA_SENO,0.001f,13.0f,0,0);
 ruido(&r,0,0.18f,0.66f,0.30f,0,0.001f,18.0f);
 tom(&r,0,0.20f,1950,720,0.24f,ONDA_TRI,0.002f,11.0f,0,0);
 farfalharFolha(&r,0.01f,3,0.045f,0.36f);
 nuscasSons[2]=fecharRender(&r);
 r=abrirRender(0.26f,604); /* defesa dele: folhas
  * segurando o golpe, assobio descendo e
  * assentando (nao e o toque metalico agudo
  * generico da defesa de todo mundo) */
 ruido(&r,0,0.20f,0.52f,0.42f,1,0.015f,11.0f);
 tom(&r,0,0.20f,1020,630,0.22f,ONDA_TRI,0.01f,10.0f,0,0);
 farfalharFolha(&r,0.02f,3,0.05f,0.34f);
 tom(&r,0,0.16f,150,70,0.40f,ONDA_SENO,0.002f,16.0f,0,0);
 nuscasSons[3]=fecharRender(&r);
 r=abrirRender(0.95f,605); /* super GIRO SAMAMBAIA
  * TOTAL: redemoinho acelerando na congelada e
  * impacto de folha/vento no avanco (sem o sino
  * dourado generico do super de todo mundo) */
 for(int i=0;i<6;i++)
  voltaVento(&r,i*0.085f,0.16f,420+i*150,980+i*110,
             0.34f+i*0.05f);
 farfalharFolha(&r,0.05f,6,0.08f,0.30f);
 tom(&r,0.54f,0.36f,205,46,0.95f,ONDA_SENO,0.002f,8.0f,0,0);
 ruido(&r,0.54f,0.24f,0.60f,0.32f,1,0.002f,12.0f);
 tom(&r,0.54f,0.30f,2200,760,0.26f,ONDA_TRI,0.002f,9.0f,0,0);
 nuscasSons[4]=fecharRender(&r);
 r=abrirRender(1.15f,606); /* SDM: redemoinho mais
  * longo, assobio mais alto e segundo impacto
  * descendo (vida baixa, mais fundo) */
 for(int i=0;i<7;i++)
  voltaVento(&r,i*0.09f,0.18f,380+i*170,1120+i*130,
             0.36f+i*0.05f);
 farfalharFolha(&r,0.05f,7,0.085f,0.33f);
 tom(&r,0.66f,0.42f,180,36,1.00f,ONDA_SENO,0.002f,7.0f,0,0.4f);
 ruido(&r,0.66f,0.28f,0.64f,0.30f,1,0.002f,11.0f);
 tom(&r,0.66f,0.34f,2600,640,0.28f,ONDA_TRI,0.002f,8.0f,0,0);
 tom(&r,0.92f,0.20f,150,52,0.62f,ONDA_SENO,0.002f,12.0f,0,0);
 nuscasSons[5]=fecharRender(&r);
 r=abrirRender(0.65f,607); /* Modo MAX dele: vento
  * subindo em voltas + acorde triangular aberto
  * assentando (sem o sino dourado generico) */
 for(int i=0;i<3;i++)
  voltaVento(&r,i*0.10f,0.20f,520+i*220,1240+i*180,0.42f);
 farfalharFolha(&r,0.04f,4,0.07f,0.30f);
 tomMidi(&r,0.32f,0.30f,57,0.40f,ONDA_TRI,0.004f,7.0f);
 tomMidi(&r,0.32f,0.30f,64,0.34f,ONDA_TRI,0.004f,7.0f);
 tomMidi(&r,0.32f,0.30f,69,0.30f,ONDA_TRI,0.004f,7.0f);
 nuscasSons[6]=fecharRender(&r);
 r=abrirRender(0.85f,608); /* entrada dele (75 ticks
  * girando): duas voltas calmas de vento, folha
  * assentando e nota aberta junto do PRONTO */
 voltaVento(&r,0,0.30f,460,1080,0.46f);
 voltaVento(&r,0.24f,0.32f,1080,560,0.42f);
 farfalharFolha(&r,0.06f,4,0.11f,0.28f);
 tomMidi(&r,0.52f,0.30f,69,0.38f,ONDA_TRI,0.005f,7.0f);
 tomMidi(&r,0.52f,0.30f,57,0.30f,ONDA_TRI,0.005f,7.0f);
 nuscasSons[7]=fecharRender(&r);
 r=abrirRender(1.45f,609); /* vitoria dele (mesma
  * duracao do jingle generico, no lugar dele
  * quando ele vence): frase triangular subindo
  * com farfalhar entre as notas e volta final */
 {static const signed char frase[5]={0,4,7,12,16};
  for(int i=0;i<5;i++){
   tomMidi(&r,i*0.14f,0.30f,57+frase[i],0.42f,
           ONDA_TRI,0.004f,8.0f);
   farfalharFolha(&r,i*0.14f+0.05f,2,0.05f,0.24f);}}
 voltaVento(&r,0.74f,0.34f,620,1680,0.44f);
 tomMidi(&r,0.92f,0.48f,69,0.40f,ONDA_TRI,0.004f,6.0f);
 tomMidi(&r,0.92f,0.48f,57,0.32f,ONDA_TRI,0.004f,6.0f);
 nuscasSons[8]=fecharRender(&r);}

/* 0.107.0 ALEX: receitas de assinatura (corte
 * seco, sumico/aparicao e drama de poser
 * sintetizados originais, sem voz imitada, sem
 * punho de fogo nem projetil; alturas pensadas
 * pro rate x0.95 do perfil, igual aos motivos
 * dele). Duracoes reais = buffer/0.95. Pecas:
 * corteSeco (ruido agudo curtissimo + lamina
 * fina descendo), sumicoAlex (whoosh descendo
 * sumindo) e aparicaoAlex (whoosh subindo +
 * corte nas costas). */
static void corteSeco(Render *r,float inicio,float amp){
 ruido(r,inicio,0.07f,amp,0.62f,1,0.001f,34.0f);
 tom(r,inicio,0.08f,2600,850,amp*0.5f,ONDA_TRI,
     0.001f,28.0f,0,0);}
static void sumicoAlex(Render *r,float inicio,float dur,
 float amp){
 ruido(r,inicio,dur,amp,0.42f,1,dur*0.25f,10.0f);
 tom(r,inicio,dur,1350,300,amp*0.45f,ONDA_TRI,
     dur*0.22f,9.0f,0,0);}
static void aparicaoAlex(Render *r,float inicio,float amp){
 ruido(r,inicio,0.14f,amp*0.8f,0.42f,1,0.03f,13.0f);
 tom(r,inicio,0.14f,380,1250,amp*0.4f,ONDA_TRI,
     0.02f,12.0f,0,0);
 corteSeco(r,inicio+0.10f,amp);}
static void tchanAlex(Render *r,float inicio,float amp){
 /* drama de poser: acorde teatral curto assentando
  * (textura instrumental, nao e voz) */
 tomMidi(r,inicio,0.24f,76,amp,ONDA_TRI,0.001f,9.0f);
 tomMidi(r,inicio,0.24f,72,amp*0.8f,ONDA_TRI,0.001f,9.0f);
 tomMidi(r,inicio,0.24f,67,amp*0.66f,ONDA_TRI,0.001f,9.0f);}
static void renderizarAlex(void){
 Render r;
 r=abrirRender(0.14f,701); /* whiff soco rapido:
  * corte curto do avanco baixo preciso */
 ruido(&r,0,0.10f,0.52f,0.50f,1,0.02f,17.0f);
 tom(&r,0,0.10f,1700,620,0.20f,ONDA_TRI,0.015f,15.0f,0,0);
 alexSons[0]=fecharRender(&r);
 r=abrirRender(0.22f,702); /* whiff chute/CD: corte
  * mais longo e aberto que o soco */
 ruido(&r,0,0.18f,0.56f,0.38f,1,0.04f,11.0f);
 tom(&r,0,0.18f,1300,420,0.22f,ONDA_TRI,0.03f,10.0f,0,0);
 corteSeco(&r,0.12f,0.30f);
 alexSons[1]=fecharRender(&r);
 r=abrirRender(0.30f,703); /* impacto dele (soco/
  * chute/avanco/costas/super): corte seco +
  * baque curto, sem sino de sistema */
 corteSeco(&r,0,0.72f);
 tom(&r,0,0.26f,205,58,0.84f,ONDA_SENO,0.001f,14.0f,0,0);
 ruido(&r,0,0.14f,0.58f,0.34f,0,0.001f,20.0f);
 estresseAlex(&r,0.05f,0.26f);
 alexSons[2]=fecharRender(&r);
 r=abrirRender(0.24f,704); /* defesa dele: corte
  * aparado na guarda + resmungo curto (nao e o
  * toque metalico agudo generico de todo mundo) */
 corteSeco(&r,0,0.55f);
 tom(&r,0,0.18f,880,520,0.24f,ONDA_TRI,0.004f,13.0f,0,0);
 tom(&r,0,0.16f,160,72,0.42f,ONDA_SENO,0.002f,17.0f,0,0);
 resmungoAlex(&r,0.04f,0.24f);
 alexSons[3]=fecharRender(&r);
 r=abrirRender(0.95f,705); /* super CORTE PELAS
  * COSTAS: some na congelada, aparece atras e
  * corta em sequencia (sem o sino dourado
  * generico do super de todo mundo) */
 sumicoAlex(&r,0.02f,0.30f,0.52f);
 tchanAlex(&r,0.10f,0.30f);
 aparicaoAlex(&r,0.38f,0.66f);
 for(int i=0;i<4;i++)corteSeco(&r,0.54f+i*0.09f,0.60f);
 tom(&r,0.54f,0.34f,195,46,0.90f,ONDA_SENO,0.002f,9.0f,0,0);
 alexSons[4]=fecharRender(&r);
 r=abrirRender(1.15f,706); /* SDM: sumico mais
  * fundo, drama maior e sequencia de cortes
  * mais longa com baque final (vida baixa) */
 sumicoAlex(&r,0.02f,0.38f,0.58f);
 tchanAlex(&r,0.12f,0.36f);
 estresseAlex(&r,0.34f,0.34f);
 aparicaoAlex(&r,0.50f,0.72f);
 for(int i=0;i<5;i++)corteSeco(&r,0.68f+i*0.085f,0.64f);
 tom(&r,0.68f,0.42f,175,36,0.96f,ONDA_SENO,0.002f,8.0f,0,0.3f);
 alexSons[5]=fecharRender(&r);
 r=abrirRender(0.65f,707); /* Modo MAX dele: some
  * e aparece cortando + tchan assentando (sem o
  * sino dourado generico do MAX) */
 sumicoAlex(&r,0,0.22f,0.48f);
 aparicaoAlex(&r,0.24f,0.62f);
 tchanAlex(&r,0.40f,0.38f);
 alexSons[6]=fecharRender(&r);
 r=abrirRender(0.85f,708); /* entrada dele (75
  * ticks): aparece do nada com corte, surto
  * curto e tchan de poser junto do PRONTO */
 aparicaoAlex(&r,0.02f,0.60f);
 estresseAlex(&r,0.24f,0.40f);
 tchanAlex(&r,0.48f,0.42f);
 alexSons[7]=fecharRender(&r);
 r=abrirRender(1.45f,709); /* vitoria dele (mesma
  * duracao do jingle generico, no lugar dele
  * quando ele vence): frase dramatica subindo
  * com cortes entre as notas e tchan final */
 {static const signed char frase[5]={0,3,7,12,15};
  for(int i=0;i<5;i++){
   tomMidi(&r,i*0.14f,0.30f,62+frase[i],0.42f,
           ONDA_SERRA,0.004f,8.0f);
   corteSeco(&r,i*0.14f+0.08f,0.26f);}}
 sumicoAlex(&r,0.74f,0.22f,0.40f);
 aparicaoAlex(&r,0.98f,0.56f);
 tchanAlex(&r,1.12f,0.44f);
 alexSons[8]=fecharRender(&r);}

/* 0.112.0 PIU: receitas de assinatura (beat de
 * rap, rima, guizo de pandeiro e quack de pato
 * sintetizados originais, sem voz imitada, sem
 * sample, sem instrumento embutido; alturas
 * pensadas pro rate x1.30 do perfil, igual aos
 * motivos dele -- o quack sai mais agudo/curto
 * que o do taunt rate 1.0, leitura boba dele).
 * Duracoes reais = buffer/1.30. Pecas: notaPiu
 * (nota triangular curta da rima), guizoPiu
 * (guizos agudos do pandeiro) e o beatRap/
 * patoQuack que ja existiam. Quack so na
 * entrada/vitoria/super/SDM (sem spam: whiff/
 * impacto/defesa/MAX sao so beat; taunt ja
 * alterna rima/pato e o idle raro segue). */
static void notaPiu(Render *r,float inicio,int midi,
 float amp){
 tomMidi(r,inicio,0.16f,midi,amp,ONDA_TRI,0.003f,12.0f);}
static void guizoPiu(Render *r,float inicio,float amp){
 ruido(r,inicio,0.07f,amp,0.8f,1,0.001f,34.0f);
 tomMidi(r,inicio,0.09f,96,amp*0.4f,ONDA_TRI,0.001f,30.0f);
 tomMidi(r,inicio,0.09f,103,amp*0.3f,ONDA_TRI,0.001f,30.0f);}
static void renderizarPiu(void){
 Render r;
 r=abrirRender(0.18f,801); /* whiff soco: chimbal
  * do beat + nota curta saltitante (era o whoosh
  * generico de todo mundo) */
 chimbal(&r,0,0.5f);chimbal(&r,0.07f,0.34f);
 notaPiu(&r,0.01f,69,0.34f);
 piuSons[0]=fecharRender(&r);
 r=abrirRender(0.28f,802); /* whiff chute/CD:
  * beat curto mais aberto + guizo no fim */
 beatRap(&r,0,4,0.062f,0.5f,41);
 notaPiu(&r,0.02f,72,0.3f);
 guizoPiu(&r,0.18f,0.36f);
 piuSons[1]=fecharRender(&r);
 r=abrirRender(0.39f,803); /* impacto dele (soco/
  * chute/pandeiro/super): bumbo+caixa do beat +
  * nota da rima, sem sino de sistema */
 bumbo(&r,0,0.95f);caixaBateria(&r,0.01f,0.7f);
 notaPiu(&r,0.02f,76,0.36f);
 guizoPiu(&r,0.10f,0.3f);
 piuSons[2]=fecharRender(&r);
 r=abrirRender(0.31f,804); /* defesa dele: guizo
  * do pandeiro aparado na guarda + nota curta
  * (nao e o toque metalico generico) */
 guizoPiu(&r,0,0.55f);
 tom(&r,0,0.18f,520,340,0.3f,ONDA_TRI,0.004f,13.0f,0,0);
 notaPiu(&r,0.08f,67,0.26f);
 piuSons[3]=fecharRender(&r);
 r=abrirRender(1.24f,805); /* super BEAT FINAL DA
  * TURMA: beat cheio de produtor contando, 5
  * batidas na grade dos golpes da sequencia e
  * quack de pato do nada no fim (sem o sino
  * dourado generico do super de todo mundo) */
 beatRap(&r,0,16,0.062f,0.62f,41);
 {static const signed char rima[5]={0,4,7,12,16};
  for(int i=0;i<5;i++){
   bumbo(&r,0.18f+i*0.15f,0.9f);
   notaPiu(&r,0.18f+i*0.15f,67+rima[i],0.34f);}}
 patoQuack(&r,0.98f,0.5f);
 piuSons[4]=fecharRender(&r);
 r=abrirRender(1.50f,806); /* SDM: beat mais
  * fundo/longo, grade maior e quack duplo no
  * fim (vida baixa, bobo mesmo assim) */
 beatRap(&r,0,20,0.062f,0.66f,39);
 {static const signed char rima[5]={0,4,7,12,19};
  for(int i=0;i<5;i++){
   bumbo(&r,0.22f+i*0.17f,0.98f);
   caixaBateria(&r,0.22f+i*0.17f,0.5f);
   notaPiu(&r,0.22f+i*0.17f,65+rima[i],0.36f);}}
 patoQuack(&r,1.12f,0.52f);
 patoQuack(&r,1.30f,0.4f);
 piuSons[5]=fecharRender(&r);
 r=abrirRender(0.85f,807); /* Modo MAX dele: beat
  * subindo de produtor assentando (sem quack,
  * pra nao virar spam; sem o sino dourado
  * generico do MAX) */
 beatRap(&r,0,12,0.062f,0.58f,43);
 {static const signed char sobe[4]={0,4,7,12};
  for(int i=0;i<4;i++)
   notaPiu(&r,0.06f+i*0.14f,67+sobe[i],0.32f);}
 guizoPiu(&r,0.62f,0.4f);
 piuSons[6]=fecharRender(&r);
 r=abrirRender(1.10f,808); /* entrada dele (75
  * ticks): beat saltitante entrando, rima curta
  * e quack do nada junto do PRONTO */
 beatRap(&r,0,12,0.062f,0.56f,41);
 {static const signed char rima[4]={7,10,7,12};
  for(int i=0;i<4;i++)
   notaPiu(&r,0.05f+i*0.13f,67+rima[i],0.3f);}
 patoQuack(&r,0.72f,0.52f);
 piuSons[7]=fecharRender(&r);
 r=abrirRender(1.85f,809); /* vitoria dele (mesma
  * duracao real do jingle generico, no lugar
  * dele quando ele vence): festa de beat com
  * rima subindo, guizos e quack final bobo */
 beatRap(&r,0,24,0.062f,0.6f,41);
 {static const signed char frase[6]={0,4,7,12,16,19};
  for(int i=0;i<6;i++){
   notaPiu(&r,0.06f+i*0.16f,67+frase[i],0.34f);
   guizoPiu(&r,0.06f+i*0.16f,0.26f);}}
 patoQuack(&r,1.18f,0.54f);
 piuSons[8]=fecharRender(&r);}


/* 0.117.0 MUSHI: receitas de assinatura (judo/
 * tatame/pegada e esforco falante bla-bla/birra/
 * pausa sintetizados originais, sem voz imitada,
 * sem raio/avental; alturas pensadas pro rate
 * x1.15 do perfil, igual aos motivos dele).
 * Duracoes reais = buffer/1.15. Pecas:
 * baqueTatame (queda surda no tatame: sub
 * descendo + ruido grave de tecido/poeira),
 * pegadaMushi (esfregao curto de pegada firme)
 * e o blaRapido/birraMushi/pausaEntender que ja
 * existiam. Falante sem spam: whiff/impacto/
 * defesa tem so uma silaba de esforco; o
 * bla-bla cheio fica na carga/super/SDM/MAX/
 * entrada/vitoria (taunt ja tinha o dele). */
static void baqueTatame(Render *r,float inicio,float amp){
 tom(r,inicio,0.30f,155,46,amp,ONDA_SENO,0.001f,11.0f,0,0.45f);
 ruido(r,inicio,0.20f,amp*0.72f,0.16f,0,0.001f,15.0f);
 tom(r,inicio,0.12f,330,110,amp*0.34f,ONDA_TRI,0.001f,22.0f,0,0);}
static void pegadaMushi(Render *r,float inicio,float amp){
 ruido(r,inicio,0.09f,amp,0.48f,1,0.004f,26.0f);
 tom(r,inicio,0.08f,255,185,amp*0.42f,ONDA_TRI,0.003f,24.0f,0,0);}
static void renderizarMushi(void){
 Render r;
 r=abrirRender(0.18f,901); /* whiff soco: ar curto
  * e firme + pegada + silaba de esforco (era o
  * whoosh generico de todo mundo) */
 ruido(&r,0,0.13f,0.52f,0.30f,1,0.025f,15.0f);
 pegadaMushi(&r,0.03f,0.34f);
 silabaBla(&r,0.02f,0.10f,540,445,0.30f);
 mushiSons[0]=fecharRender(&r);
 r=abrirRender(0.28f,902); /* whiff chute/CD:
  * varredura mais longa e grave + esforco
  * descendo de birra curta */
 ruido(&r,0,0.22f,0.56f,0.20f,1,0.045f,10.0f);
 ruido(&r,0,0.22f,0.30f,0.06f,0,0.045f,10.0f);
 pegadaMushi(&r,0.08f,0.36f);
 silabaBla(&r,0.04f,0.14f,620,430,0.32f);
 mushiSons[1]=fecharRender(&r);
 r=abrirRender(0.37f,903); /* impacto dele (soco/
  * chute/agarrao/arremesso/super): baque de
  * queda no tatame + pegada que joga, sem sino
  * de sistema */
 baqueTatame(&r,0,0.96f);
 pegadaMushi(&r,0,0.55f);
 silabaBla(&r,0.03f,0.12f,585,460,0.34f);
 mushiSons[2]=fecharRender(&r);
 r=abrirRender(0.30f,904); /* defesa/postura dele:
  * pegada segurando, baque surdo assentando a
  * base e tom firme da postura (nao e o toque
  * metalico agudo generico de todo mundo) */
 pegadaMushi(&r,0,0.58f);
 baqueTatame(&r,0.01f,0.58f);
 tom(&r,0.02f,0.24f,147,147,0.30f,ONDA_SENO,0.015f,7.0f,18,0.5f);
 silabaBla(&r,0.05f,0.11f,500,420,0.26f);
 mushiSons[3]=fecharRender(&r);
 r=abrirRender(0.26f,905); /* carga do Tremor no
  * Chao (startup 12t; o disparo segue no motivo
  * especial dele): pegadas firmando, bla-bla
  * curto e grave do chao crescendo, sem chama */
 pegadaMushi(&r,0,0.42f);pegadaMushi(&r,0.09f,0.48f);
 blaRapido(&r,0.01f,3,0.055f,0.36f,545);
 tom(&r,0,0.24f,74,148,0.38f,ONDA_SENO,0.04f,4.5f,0,0.4f);
 ruido(&r,0.04f,0.20f,0.30f,0.14f,0,0.05f,6.0f);
 mushiSons[4]=fecharRender(&r);
 r=abrirRender(1.09f,906); /* super JUDO QUE JOGA
  * LONGE: bla-bla contando na congelada e 5
  * baques de tatame na grade dos golpes da
  * sequencia, baque maior no arremesso final
  * (sem o sino dourado generico do super) */
 blaRapido(&r,0.01f,5,0.058f,0.40f,550);
 {static const float grade[5]={0.20f,0.37f,0.55f,0.72f,0.90f};
  for(int i=0;i<5;i++){
   baqueTatame(&r,grade[i],i==4?1.0f:0.72f);
   pegadaMushi(&r,grade[i],0.46f);}}
 ruido(&r,0.72f,0.26f,0.48f,0.32f,1,0.05f,9.0f);
 mushiSons[5]=fecharRender(&r);
 r=abrirRender(1.32f,907); /* SDM: bla-bla, pausa
  * de quem demora a entender, birra e a grade
  * de baques mais funda/longa (vida baixa) */
 blaRapido(&r,0.01f,5,0.058f,0.42f,545);
 pausaEntender(&r,0.36f,0.40f);
 birraMushi(&r,0.48f,0.36f);
 {static const float grade[5]={0.62f,0.78f,0.94f,1.08f,1.20f};
  for(int i=0;i<5;i++){
   baqueTatame(&r,grade[i],i==4?1.05f:0.80f);
   pegadaMushi(&r,grade[i],0.50f);}}
 mushiSons[6]=fecharRender(&r);
 r=abrirRender(0.75f,908); /* Modo MAX dele:
  * bla-bla subindo animado e baque de tatame
  * assentando a base (sem o sino dourado
  * generico do MAX) */
 blaRapido(&r,0.01f,6,0.062f,0.42f,560);
 pegadaMushi(&r,0.30f,0.50f);
 baqueTatame(&r,0.42f,0.82f);
 tom(&r,0.42f,0.28f,147,147,0.30f,ONDA_SENO,0.01f,6.0f,18,0.5f);
 mushiSons[7]=fecharRender(&r);
 r=abrirRender(0.98f,909); /* entrada dele (75
  * ticks gesticulando): bla-bla falante, pausa
  * hm? e baque assentando junto do PRONTO */
 blaRapido(&r,0.01f,7,0.062f,0.44f,550);
 pausaEntender(&r,0.52f,0.42f);
 pegadaMushi(&r,0.66f,0.48f);
 baqueTatame(&r,0.70f,0.80f);
 mushiSons[8]=fecharRender(&r);
 r=abrirRender(1.67f,910); /* vitoria dele (mesma
  * duracao real do jingle generico, no lugar
  * dele quando ele vence): bla-bla de festa,
  * birra manhosa e baques de tatame no ritmo */
 blaRapido(&r,0.01f,8,0.062f,0.44f,555);
 birraMushi(&r,0.56f,0.38f);
 {static const float ritmo[4]={0.18f,0.46f,0.88f,1.24f};
  for(int i=0;i<4;i++)baqueTatame(&r,ritmo[i],
   i==3?0.95f:0.68f);}
 pausaEntender(&r,1.36f,0.42f);
 mushiSons[9]=fecharRender(&r);}

/* 0.120.0 DARKNESS: receitas de assinatura (rasgo
 * de garra, sombra e sino da lua sintetizados
 * originais, sem bola roxa, sem punho fechado e
 * sem voz imitada; alturas pensadas pro rate
 * x0.85 do perfil, igual aos motivos dele).
 * Pecas: rasgoGarra (tres riscos de ruido agudo
 * descendo, um por garra, sobre serra grave) e
 * sinoLua (sino triangular sombrio com sub). */
static void rasgoGarra(Render *r,float inicio,float amp){
 for(int i=0;i<3;i++){float t=inicio+i*0.028f;
  ruido(r,t,0.11f,amp*(1.0f-i*0.16f),0.62f,1,0.004f,20.0f);
  tom(r,t,0.10f,1180-i*190,520-i*80,amp*0.30f,
      ONDA_SERRA,0.003f,22.0f,0,0);}}
static void sinoLua(Render *r,float inicio,float amp){
 tom(r,inicio,0.42f,392,390,amp,ONDA_TRI,0.004f,7.0f,0,0.4f);
 tom(r,inicio,0.30f,587,585,amp*0.42f,ONDA_SENO,0.003f,11.0f,0,0);
 tom(r,inicio,0.20f,784,780,amp*0.20f,ONDA_SENO,0.002f,16.0f,0,0);}
static void renderizarDarkness(void){
 Render r;
 r=abrirRender(0.16f,1001); /* whiff da garra
  * (soco dele e garra, nunca punho fechado):
  * rasgo de tres riscos (era o whoosh generico) */
 rasgoGarra(&r,0,0.62f);
 ruido(&r,0,0.12f,0.30f,0.24f,1,0.02f,16.0f);
 darkSons[0]=fecharRender(&r);
 r=abrirRender(0.24f,1002); /* whiff chute/CD:
  * varredura grave com um risco de garra no fim */
 ruido(&r,0,0.20f,0.56f,0.18f,1,0.04f,10.0f);
 ruido(&r,0,0.20f,0.28f,0.05f,0,0.04f,10.0f);
 rasgoGarra(&r,0.10f,0.34f);
 darkSons[1]=fecharRender(&r);
 r=abrirRender(0.34f,1003); /* impacto dele
  * (garra/chute/especial/super): rasgo cheio +
  * baque sombrio com sub, sem sino de sistema */
 rasgoGarra(&r,0,0.78f);
 tom(&r,0,0.30f,165,52,0.82f,ONDA_SENO,0.001f,11.0f,0,0.5f);
 ruido(&r,0,0.16f,0.44f,0.30f,0,0.001f,18.0f);
 darkSons[2]=fecharRender(&r);
 r=abrirRender(0.28f,1004); /* defesa dele: garra
  * aparada (risco curto travando) + tom grave
  * firme da sombra segurando */
 ruido(&r,0,0.09f,0.52f,0.58f,1,0.002f,26.0f);
 tom(&r,0,0.22f,131,128,0.36f,ONDA_SERRA,0.006f,9.0f,0,0.5f);
 tom(&r,0.02f,0.16f,523,498,0.20f,ONDA_TRI,0.002f,18.0f,0,0);
 darkSons[3]=fecharRender(&r);
 r=abrirRender(0.95f,1005); /* super dele: sino da
  * lua na congelada e 5 rasgoes na grade dos
  * golpes da sequencia, rasgo maior no fim (sem
  * o sino dourado generico do super) */
 sinoLua(&r,0.01f,0.44f);
 {static const float grade[5]={0.18f,0.34f,0.50f,0.66f,0.82f};
  for(int i=0;i<5;i++){
   rasgoGarra(&r,grade[i],i==4?0.85f:0.58f);
   tom(&r,grade[i],0.20f,150,55,i==4?0.8f:0.52f,
       ONDA_SENO,0.001f,13.0f,0,0.45f);}}
 darkSons[4]=fecharRender(&r);
 r=abrirRender(1.15f,1006); /* SDM: sino mais
  * fundo, sombra crescendo e a grade de rasgoes
  * mais grave/longa (vida baixa) */
 sinoLua(&r,0.01f,0.48f);
 tom(&r,0,0.50f,82,164,0.40f,ONDA_SERRA,0.05f,4.0f,0,0.5f);
 {static const float grade[5]={0.42f,0.58f,0.74f,0.90f,1.02f};
  for(int i=0;i<5;i++){
   rasgoGarra(&r,grade[i],i==4?0.92f:0.64f);
   tom(&r,grade[i],0.22f,138,48,i==4?0.9f:0.58f,
       ONDA_SENO,0.001f,12.0f,0,0.5f);}}
 darkSons[5]=fecharRender(&r);
 r=abrirRender(0.65f,1007); /* Modo MAX dele:
  * sombra subindo em serra grave e sino da lua
  * assentando (sem o sino dourado generico) */
 tom(&r,0,0.44f,98,196,0.46f,ONDA_SERRA,0.03f,4.5f,0,0.5f);
 ruido(&r,0.05f,0.36f,0.30f,0.20f,1,0.06f,6.0f);
 sinoLua(&r,0.36f,0.46f);
 darkSons[6]=fecharRender(&r);
 r=abrirRender(0.85f,1008); /* entrada dele (75
  * ticks): sino da lua, rasgo de garra no ar e
  * baque sombrio junto do PRONTO */
 sinoLua(&r,0.01f,0.46f);
 rasgoGarra(&r,0.34f,0.60f);
 tom(&r,0.56f,0.26f,147,55,0.74f,ONDA_SENO,0.001f,11.0f,0,0.5f);
 darkSons[7]=fecharRender(&r);
 r=abrirRender(1.45f,1009); /* vitoria dele (mesma
  * duracao do jingle generico, no lugar dele
  * quando ele vence): sinos da lua subindo na
  * frase dele e rasgo final de garra */
 {static const float ritmo[4]={0.02f,0.34f,0.68f,1.02f};
  static const float notas[4]={392,466,587,784};
  for(int i=0;i<4;i++)
   tom(&r,ritmo[i],0.44f,notas[i],notas[i]*0.995f,
       0.40f,ONDA_TRI,0.004f,7.0f,0,0.4f);}
 rasgoGarra(&r,1.08f,0.66f);
 tom(&r,1.10f,0.30f,147,55,0.72f,ONDA_SENO,0.001f,10.0f,0,0.5f);
 darkSons[8]=fecharRender(&r);}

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
 tom(&r,0,0.25f,165,110,0.58f,ONDA_QUADRADA,0.003f,7.0f,0,0);
 menuSons[3]=fecharRender(&r);
 r=abrirRender(0.65f,305); /* pronto/round: apitos de anuncio */
 tomMidi(&r,0,0.13f,69,0.58f,ONDA_QUADRADA,0.003f,10.0f);
 tomMidi(&r,0.17f,0.13f,69,0.58f,ONDA_QUADRADA,0.003f,10.0f);
 tomMidi(&r,0.34f,0.28f,81,0.62f,ONDA_QUADRADA,0.003f,8.0f);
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
                             0.58f,ONDA_QUADRADA,0.003f,12.0f);
 menuSons[7]=fecharRender(&r);
 r=abrirRender(0.55f,309); /* 0.4.0 coracao: tum-tum grave */
 bumbo(&r,0,0.95f);bumbo(&r,0.20f,0.65f);
 tom(&r,0,0.40f,58,40,0.35f,ONDA_SENO,0.004f,8.0f,0,0);
 menuSons[8]=fecharRender(&r);
 r=abrirRender(0.85f,310); /* 0.45.0 VS: dois impactos
  * frente a frente (grave esquerda/direita na mesma
  * caixa mono: baque + acorde de potencia + sino) */
 bumbo(&r,0,0.90f);bumbo(&r,0.16f,0.95f);
 for(int i=0;i<3;i++)tomMidi(&r,0.16f,0.60f,
  47+(i==1?7:i==2?12:0),0.32f,ONDA_GUITARRA,0.003f,5.5f);
 tomMidi(&r,0.16f,0.50f,86,0.26f,ONDA_TRI,0.002f,8.0f);
 ruido(&r,0.16f,0.24f,0.38f,0.4f,1,0.002f,13.0f);
 menuSons[9]=fecharRender(&r);
 r=abrirRender(1.45f,311); /* 0.45.0 VITORIA: jingle
  * original subindo (frase maior + power chord + sino),
  * sem copiar fanfarra de nenhum jogo */
 {static const signed char frase[6]={0,4,7,12,7,12};
  for(int i=0;i<6;i++)tomMidi(&r,i*0.13f,0.30f,
   62+frase[i],0.40f,ONDA_TRI,0.004f,8.0f);
  for(int i=0;i<3;i++)tomMidi(&r,0.78f,0.62f,
   50+(i==1?7:i==2?12:0),0.34f,ONDA_GUITARRA,0.003f,4.5f);
  tomMidi(&r,0.78f,0.60f,86,0.28f,ONDA_TRI,0.002f,7.0f);
  bumbo(&r,0.78f,0.80f);caixaBateria(&r,0.52f,0.45f);}
 menuSons[10]=fecharRender(&r);
 r=abrirRender(0.95f,312); /* 0.45.0 ATTRACT: chamada de
  * demonstracao (arpejo subindo + baque), discreta */
 {static const signed char arp[5]={0,3,7,12,15};
  for(int i=0;i<5;i++)tomMidi(&r,i*0.11f,0.26f,
   57+arp[i],0.36f,ONDA_TRI,0.004f,9.0f);
  bumbo(&r,0.55f,0.75f);
  tomMidi(&r,0.55f,0.38f,45,0.40f,ONDA_GUITARRA,0.003f,6.0f);}
 menuSons[11]=fecharRender(&r);}

/* ---------- musicas em loop (wrap sem corte) ---------- */
/* 0.154.0 sob demanda: so a faixa atual fica no heap
 * linear (as 5 juntas eram ~1,87MB; textura 30,4MB +
 * audio total ~4,9MB estourava os 32MB e a musica,
 * renderizada por ultimo, podia nascer muda). Trocar
 * de faixa renderiza a nova e libera a anterior. */
static void renderizarMusica(int qual){
 Render r;int b,i;
 if(qual==MUSICA_INTRO_RIFF){
  /* INTRO_3_VARIANTES_2026_12_30: riff aprovado embutido
   * (bin2o de data/riff_intro_metal.bin, PCM16 mono
   * 22050Hz, 21,60s = 952560 bytes, opcao 3 Tumulo
   * Tremolo alongada igual ao Mobile). Mesmo caminho do
   * pato real: copia pro heap linear e o canal 0 toca
   * SEM loop (audioAtualizar). Bin invalido/falta de
   * memoria = intro muda, sem crash. Liberado na troca
   * de faixa igual as outras (so 1 faixa residente). */
  int bytes=(int)riff_intro_metal_bin_size;
  Som s;s.buf=NULL;s.n=0;
  if(bytes>=2&&bytes<=22050*2*22){ /* teto 22s: riff de 21,60s cabe (era 14s e rejeitava o bin de 19,64s) */
   s.n=(u32)(bytes/2);
   s.buf=(s16*)linearAlloc((size_t)s.n*sizeof(s16));
   if(s.buf){memcpy(s.buf,riff_intro_metal_bin,
     (size_t)s.n*sizeof(s16));
    DSP_FlushDataCache(s.buf,s.n*sizeof(s16));}
   else s.n=0;}
  musicas[MUSICA_INTRO_RIFF]=s;return;}
 if(qual==MUSICA_MENU){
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
 musicas[MUSICA_MENU]=fecharRender(&r);return;}
 if(qual==MUSICA_USINA){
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
 musicas[MUSICA_USINA]=fecharRender(&r);return;}
 if(qual==MUSICA_TERROR){
 /* CHATUBA DE MESQUITA (2026-12-30): metal sombrio
  * ORIGINAL do chefao -- riff grave em galope sobre
  * drone/sino esparso (clima do antigo Terror sem
  * virar so drone), 132 bpm, 4 compassos. */
 r=abrirRender(4.0f*60.0f/132.0f*4.0f,403);
 tom(&r,0,7.27f,freqMidi(38),freqMidi(38),0.16f,ONDA_SENO,1.5f,0.05f,0,0);
 tomMidi(&r,2.7f,1.8f,74,0.06f,ONDA_TRI,0.01f,2.2f);
 tomMidi(&r,6.1f,1.1f,69,0.05f,ONDA_TRI,0.01f,2.6f);
 {static const int raizes[4]={38,38,41,36};
  static const int riff[16]={0,0,12,0,0,0,10,0,
   0,0,12,0,13,12,10,8};
  float passo=60.0f/132.0f/4.0f;
  for(b=0;b<4;b++){float t0=b*16*passo;
   for(i=0;i<16;i++){float t=t0+i*passo;
    int nota=raizes[b]+riff[i];
    tomMidi(&r,t,passo*0.96f,nota,0.30f,ONDA_GUITARRA,0.002f,18.0f);
    tomMidi(&r,t,passo*0.96f,nota+7,0.18f,ONDA_GUITARRA,0.002f,18.0f);
    if(i%2==0)tomMidi(&r,t,passo*1.8f,raizes[b]-12,0.15f,
                      ONDA_SERRA,0.003f,9.0f);
    if(i%4==0||i==14)bumbo(&r,t,0.72f);
    if(i==4||i==12)caixaBateria(&r,t,0.36f);
    chimbal(&r,t,i%2?0.07f:0.045f);}}}
 musicas[MUSICA_TERROR]=fecharRender(&r);return;}
 if(qual==MUSICA_TREINO){
 /* PRACA DA ROLDAO MANHA (2026-12-30): rock n roll
  * ORIGINAL ensolarado (era arpejo synth do Treino)
  * -- riff em colcheias A-D-A-E, baixo andando,
  * bumbo/caixa classicos, 152 bpm, 4 compassos. */
 r=abrirRender(4.0f*60.0f/152.0f*4.0f,404);
 {static const int raizes[4]={45,50,45,52};
  static const int riff[8]={0,12,10,12,15,12,10,7};
  static const int baixo[4]={0,4,7,9};
  float passo=60.0f/152.0f/2.0f; /* colcheia */
  for(b=0;b<4;b++){float t0=b*8*passo;
   for(i=0;i<8;i++){float t=t0+i*passo;
    int nota=raizes[b]+riff[i];
    tomMidi(&r,t,passo*0.94f,nota,0.24f,ONDA_GUITARRA,0.003f,11.0f);
    tomMidi(&r,t,passo*0.94f,nota+7,0.11f,ONDA_GUITARRA,0.003f,11.0f);
    if(i%2==0)tomMidi(&r,t,passo*1.9f,raizes[b]-12+baixo[i/2],
                      0.19f,ONDA_TRI,0.004f,6.0f);
    if(i==0||i==4)bumbo(&r,t,0.66f);
    if(i==2||i==6)caixaBateria(&r,t,0.34f);
    chimbal(&r,t,i%2?0.09f:0.06f);}}}
 musicas[MUSICA_TREINO]=fecharRender(&r);return;}
 if(qual==MUSICA_PRACA){
 /* PRACA DA TURMA (0.73.0, paridade Mobile 0.80.0):
  * riff melodico em re menor (D D F G A G F D / C C D
  * F G F E D), guitarra + baixo andando + bumbo no
  * tempo da praca; 8s = 2 voltas, a 2a com lead uma
  * oitava acima. Original sintetizado, sem voz. */
 r=abrirRender(8.0f,405);
 {static const int riff[16]={50,50,53,55,57,55,53,50,
   48,48,50,53,55,53,52,50}; /* D D F G A G F D C... */
  for(b=0;b<2;b++)for(i=0;i<16;i++){float t=b*4.0f+i*0.25f;
   tomMidi(&r,t,0.24f,riff[i],0.26f,ONDA_GUITARRA,
    0.003f,9.0f);
   tomMidi(&r,t,0.24f,riff[i]+7,0.13f,ONDA_GUITARRA,
    0.003f,9.0f); /* quinta */
   if(b)tomMidi(&r,t,0.22f,riff[i]+12,0.09f,ONDA_TRI,
    0.004f,10.0f); /* lead da 2a volta */
   if(i%2==0)tomMidi(&r,t,0.46f,riff[i]-12,0.20f,
    ONDA_TRI,0.005f,6.0f); /* baixo */
   if(i%4==0)bumbo(&r,t,0.62f);
   if(i%8==4)caixaBateria(&r,t,0.34f);
   chimbal(&r,t,i%2?0.10f:0.06f);}
  /* pad quente de praca ao entardecer (Dm - Bb) */
  for(b=0;b<2;b++){float t0=b*4.0f;
   tomMidi(&r,t0,4.0f,62,0.040f,ONDA_SENO,0.6f,0.4f);
   tomMidi(&r,t0,4.0f,65,0.035f,ONDA_SENO,0.6f,0.4f);
   tomMidi(&r,t0+2.0f,2.0f,58,0.035f,ONDA_SENO,0.5f,0.5f);}}
 musicas[MUSICA_PRACA]=fecharRender(&r);return;}
 if(qual==MUSICA_AMARELINHO){
 /* BAR AMARELINHO (2026-12-30): boogie/rock de bar
  * ORIGINAL com shuffle (colcheia torta), E-A-E-B,
  * 138 bpm, 4 compassos; baixo andando atras. */
 r=abrirRender(4.0f*60.0f/138.0f*4.0f,406);
 {static const int raizes[4]={40,45,40,47};
  static const int riff[16]={0,0,7,0,9,0,7,0,
   10,9,7,5,3,2,0,-2};
  static const int baixo[4]={0,4,7,4};
  float passo=60.0f/138.0f/2.0f;
  for(b=0;b<4;b++){float t0=b*8*passo;
   for(i=0;i<8;i++){float t=t0+i*passo+(i%2?0.035f:0);
    int nota=raizes[b]+riff[b%2?i+8:i];
    tomMidi(&r,t,passo*0.92f,nota+12,0.23f,ONDA_GUITARRA,0.003f,12.0f);
    tomMidi(&r,t,passo*0.92f,nota+19,0.10f,ONDA_GUITARRA,0.003f,12.0f);
    if(i%2==0)tomMidi(&r,t0+i*passo,passo*1.9f,
                      raizes[b]-12+baixo[i/2]+12,0.17f,
                      ONDA_TRI,0.004f,6.0f);
    if(i==0||i==4)bumbo(&r,t0+i*passo,0.62f);
    if(i==2||i==6)caixaBateria(&r,t0+i*passo,0.32f);
    chimbal(&r,t,i%2?0.08f:0.05f);}}}
 musicas[MUSICA_AMARELINHO]=fecharRender(&r);return;}
 if(qual==MUSICA_GARAGE){
 /* GARAGE GRINDHOUSE (2026-12-30): grind/punk
  * ORIGINAL do Batuta -- riff cromatico curto em
  * semicolcheia, bumbo dobrado, 176 bpm, 4
  * compassos; loop curto = leve no Old. */
 r=abrirRender(4.0f*60.0f/176.0f*4.0f,407);
 {static const int raizes[4]={41,41,39,38};
  static const int riff[16]={0,0,0,1,0,0,0,3,
   0,0,0,1,6,5,3,1};
  float passo=60.0f/176.0f/4.0f;
  for(b=0;b<4;b++){float t0=b*16*passo;
   for(i=0;i<16;i++){float t=t0+i*passo;
    int nota=raizes[b]+riff[i];
    tomMidi(&r,t,passo*0.96f,nota,0.29f,ONDA_GUITARRA,0.002f,20.0f);
    tomMidi(&r,t,passo*0.96f,nota+7,0.17f,ONDA_GUITARRA,0.002f,20.0f);
    if(i%2==0){bumbo(&r,t,0.58f);
     tomMidi(&r,t,passo*1.8f,raizes[b]-12,0.14f,
             ONDA_SERRA,0.003f,10.0f);}
    if(i==4||i==12)caixaBateria(&r,t,0.38f);
    chimbal(&r,t,0.05f);}}}
 musicas[MUSICA_GARAGE]=fecharRender(&r);return;}
 if(qual==MUSICA_PRACA_NOITE){
 /* PRACA DA ROLDAO NOITE (2026-12-30): metal
  * melodico ORIGINAL noturno -- riff menor em
  * colcheias com lead na 2a metade, 120 bpm,
  * 4 compassos, baixo em seminimas. */
 r=abrirRender(8.0f,408);
 {static const int riff[16]={50,50,53,57,55,53,52,50,
   48,48,51,55,58,55,53,50};
  for(b=0;b<2;b++)for(i=0;i<16;i++){float t=b*4.0f+i*0.25f;
   tomMidi(&r,t,0.24f,riff[i],0.25f,ONDA_GUITARRA,0.003f,9.0f);
   tomMidi(&r,t,0.24f,riff[i]+7,0.12f,ONDA_GUITARRA,0.003f,9.0f);
   if(b)tomMidi(&r,t,0.23f,riff[i]+12,0.10f,ONDA_SERRA,0.004f,8.0f);
   if(i%4==0)tomMidi(&r,t,0.95f,riff[i]-12,0.18f,
                     ONDA_TRI,0.005f,4.0f);
   if(i%8==0||i%8==6)bumbo(&r,t,0.60f);
   if(i%8==4)caixaBateria(&r,t,0.33f);
   chimbal(&r,t,i%2?0.08f:0.05f);}
  tomMidi(&r,0,4.0f,62,0.035f,ONDA_SENO,0.8f,0.4f);
  tomMidi(&r,4.0f,4.0f,58,0.035f,ONDA_SENO,0.8f,0.4f);}
 musicas[MUSICA_PRACA_NOITE]=fecharRender(&r);}}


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
 memset(&selecaoSombra,0,sizeof(selecaoSombra));
 memset(&defesaPerfeitaSom,0,sizeof(defesaPerfeitaSom));
 memset(&cruzadoSom,0,sizeof(cruzadoSom));
 memset(&escapeAgarraoSom,0,sizeof(escapeAgarraoSom));
 memset(&rolamentoSom,0,sizeof(rolamentoSom));
 memset(&puniuSom,0,sizeof(puniuSom));
 memset(&contraAtaqueSom,0,sizeof(contraAtaqueSom));
 memset(&reversalSom,0,sizeof(reversalSom));
 memset(&cancelaDefesaSom,0,sizeof(cancelaDefesaSom));
 memset(&recAereaSom,0,sizeof(recAereaSom));
 memset(&guardaQuebradaSom,0,sizeof(guardaQuebradaSom));
 memset(&modoMaxSom,0,sizeof(modoMaxSom));
 memset(&empurraoCdSom,0,sizeof(empurraoCdSom));
 memset(&tonturaSom,0,sizeof(tonturaSom));
 memset(&superSom,0,sizeof(superSom));
 memset(&primeiroGolpeSom,0,sizeof(primeiroGolpeSom));
 memset(&esquivaSom,0,sizeof(esquivaSom));
 memset(batutaSons,0,sizeof(batutaSons)); /* 0.96.0 */
 memset(nuscasSons,0,sizeof(nuscasSons)); /* 0.102.0 */
 memset(alexSons,0,sizeof(alexSons)); /* 0.107.0 */
 memset(piuSons,0,sizeof(piuSons)); /* 0.112.0 */
 memset(mushiSons,0,sizeof(mushiSons)); /* 0.117.0 */
 memset(darkSons,0,sizeof(darkSons)); /* 0.120.0 */
 memset(menuSons,0,sizeof(menuSons));
 if(!dspDisponivel())return;          /* mudo, sem crash */
 if(ndspInit()!=0)return;             /* mudo, sem crash */
 for(int i=0;i<1024;i++)
  tabelaSeno[i]=sinf((float)i/1024.0f*6.2831853f);
 renderizarEfeitos();renderizarMotivos();
 renderizarBatuta(); /* 0.96.0 */
 renderizarNuscas(); /* 0.102.0 */
 renderizarAlex(); /* 0.107.0 */
 renderizarPiu(); /* 0.112.0 */
 renderizarMushi(); /* 0.117.0 */
 renderizarDarkness(); /* 0.120.0 */
 renderizarMenu(); /* 0.154.0 musica sob demanda */
 ndspSetOutputMode(NDSP_OUTPUT_STEREO);
 configurarCanal(CANAL_MUSICA,0.50f); /* 0.45.0 folga soma */
 for(int i=0;i<CANAIS_EFEITO;i++)configurarCanal(1+i,0.78f);
 musicaAtual=-1;proximoCanal=1;
 for(int i=0;i<CANAIS_EFEITO;i++){canalFim[i]=0;canalPrio[i]=0;}
 audioOk=1;}

void audioExit(void){
 if(!audioOk)return;
 audioOk=0;
 ndspChnWaveBufClear(CANAL_MUSICA);
 for(int i=0;i<CANAIS_EFEITO;i++)ndspChnWaveBufClear(1+i);
 ndspExit();
 for(int i=0;i<9;i++)if(musicas[i].buf)linearFree(musicas[i].buf);
 for(int i=0;i<13;i++)if(efeitosGerais[i].buf)linearFree(efeitosGerais[i].buf);
 for(int q=0;q<12;q++)for(int i=0;i<6;i++) /* 0.185.0 12 */
  if(motivos[q][i].buf)linearFree(motivos[q][i].buf);
 if(narradorBuf[0])linearFree(narradorBuf[0]);
 if(narradorBuf[1])linearFree(narradorBuf[1]);
 narradorBuf[0]=narradorBuf[1]=NULL;narradorCanal=-1;
 if(narradorComboSom.buf)linearFree(narradorComboSom.buf);
 if(narradorCombo3Som.buf)linearFree(narradorCombo3Som.buf);
 if(narradorCombo7Som.buf)linearFree(narradorCombo7Som.buf);
 if(piuPato.buf)linearFree(piuPato.buf);
 if(selecaoSombra.buf)linearFree(selecaoSombra.buf);
 if(defesaPerfeitaSom.buf)linearFree(defesaPerfeitaSom.buf);
 if(cruzadoSom.buf)linearFree(cruzadoSom.buf);
 if(escapeAgarraoSom.buf)linearFree(escapeAgarraoSom.buf);
 if(rolamentoSom.buf)linearFree(rolamentoSom.buf);
 if(puniuSom.buf)linearFree(puniuSom.buf);
 if(contraAtaqueSom.buf)linearFree(contraAtaqueSom.buf);
 if(reversalSom.buf)linearFree(reversalSom.buf);
 if(cancelaDefesaSom.buf)linearFree(cancelaDefesaSom.buf);
 if(recAereaSom.buf)linearFree(recAereaSom.buf);
 if(guardaQuebradaSom.buf)linearFree(guardaQuebradaSom.buf);
 if(modoMaxSom.buf)linearFree(modoMaxSom.buf);
 if(empurraoCdSom.buf)linearFree(empurraoCdSom.buf);
 if(tonturaSom.buf)linearFree(tonturaSom.buf);
 if(superSom.buf)linearFree(superSom.buf);
 if(primeiroGolpeSom.buf)linearFree(primeiroGolpeSom.buf);
 if(esquivaSom.buf)linearFree(esquivaSom.buf);
 for(int i=0;i<10;i++) /* 0.96.0 */
  if(batutaSons[i].buf)linearFree(batutaSons[i].buf);
 for(int i=0;i<9;i++) /* 0.102.0 */
  if(nuscasSons[i].buf)linearFree(nuscasSons[i].buf);
 for(int i=0;i<9;i++) /* 0.107.0 */
  if(alexSons[i].buf)linearFree(alexSons[i].buf);
 for(int i=0;i<9;i++) /* 0.112.0 */
  if(piuSons[i].buf)linearFree(piuSons[i].buf);
 for(int i=0;i<10;i++) /* 0.117.0 */
  if(mushiSons[i].buf)linearFree(mushiSons[i].buf);
 for(int i=0;i<9;i++) /* 0.120.0 */
  if(darkSons[i].buf)linearFree(darkSons[i].buf);
 for(int i=0;i<12;i++)if(menuSons[i].buf)linearFree(menuSons[i].buf);}

void audioAtualizar(int musicaDesejada,int som,int musica){
 if(somLigado&&!som&&audioOk) /* desligou o Som: corta o que toca */
  for(int i=0;i<CANAIS_EFEITO;i++)ndspChnWaveBufClear(1+i);
 somLigado=som;musicaLigada=musica;
 if(!audioOk)return;
 int desejada=musicaLigada?musicaDesejada:-1;
 if(desejada>8)desejada=0; /* cenarios 1..7 + riff intro 8 */
 if(desejada==musicaAtual)return;
 ndspChnWaveBufClear(CANAL_MUSICA);
 musicaAtual=desejada;
 /* 0.154.0 libera as outras faixas e renderiza so a
  * desejada (economia linear; se faltar memoria a
  * faixa fica muda sem crash e tenta na proxima troca) */
 for(int i=0;i<9;i++)if(i!=desejada&&musicas[i].buf){
  linearFree(musicas[i].buf);musicas[i].buf=NULL;musicas[i].n=0;}
 if(desejada>=0&&!musicas[desejada].buf)
  renderizarMusica(desejada);
 if(desejada<0||!musicas[desejada].buf)return;
 memset(&waveMusica,0,sizeof(waveMusica));
 waveMusica.data_vaddr=musicas[desejada].buf;
 waveMusica.nsamples=musicas[desejada].n;
 waveMusica.looping=(desejada!=MUSICA_INTRO_RIFF);
 /* loop de hardware; riff da intro toca 1x ate o logo */
 ndspChnWaveBufAdd(CANAL_MUSICA,&waveMusica);}

/* 0.45.0 prioridade: anuncio/KO/vitoria nao sao cortados
 * por passo/pato; golpe forte fica acima do comum */
static int somPrioridade(int tipo){
 if(tipo==SOM_KO||tipo==SOM_VITORIA||tipo==SOM_VS||
    tipo==SOM_LUTEM||tipo==SOM_PRONTO||tipo==SOM_TEMPO||
    tipo==SOM_ATTRACT||tipo==SOM_BATUTA_ENTRADA||
    tipo==SOM_BATUTA_VITORIA||
    tipo==SOM_NUSCAS_ENTRADA||
    tipo==SOM_NUSCAS_VITORIA||
    tipo==SOM_ALEX_ENTRADA||
    tipo==SOM_ALEX_VITORIA||
    tipo==SOM_PIU_ENTRADA||
    tipo==SOM_PIU_VITORIA||
    tipo==SOM_MUSHI_ENTRADA||
    tipo==SOM_MUSHI_VITORIA||
    tipo==SOM_DARK_ENTRADA||
    tipo==SOM_DARK_VITORIA)return 3; /* 0.96/0.102/0.107/0.112/0.117/0.120 */
 if(tipo==SOM_ACERTO_FORTE||tipo==SOM_ESPECIAL||
    tipo==SOM_UNICO||tipo==SOM_GUARDA_QUEBRADA||
    tipo==SOM_MODO_MAX||tipo==SOM_EMPURRAO_CD||
    tipo==SOM_TONTURA||tipo==SOM_SUPER||
    tipo==SOM_NARRADOR_COMBO||tipo==SOM_NARRADOR_COMBO3||
    tipo==SOM_NARRADOR_COMBO7||
    tipo==SOM_SELECAO||tipo==SOM_BATUTA_IMPACTO||
    tipo==SOM_BATUTA_SUPER||tipo==SOM_BATUTA_SDM||
    tipo==SOM_BATUTA_MAX||
    tipo==SOM_NUSCAS_IMPACTO||
    tipo==SOM_NUSCAS_SUPER||tipo==SOM_NUSCAS_SDM||
    tipo==SOM_NUSCAS_MAX||
    tipo==SOM_ALEX_IMPACTO||
    tipo==SOM_ALEX_SUPER||tipo==SOM_ALEX_SDM||
    tipo==SOM_ALEX_MAX||
    tipo==SOM_PIU_IMPACTO||
    tipo==SOM_PIU_SUPER||tipo==SOM_PIU_SDM||
    tipo==SOM_PIU_MAX||
    tipo==SOM_MUSHI_IMPACTO||
    tipo==SOM_MUSHI_SUPER||tipo==SOM_MUSHI_SDM||
    tipo==SOM_MUSHI_MAX||
    tipo==SOM_DARK_IMPACTO||
    tipo==SOM_DARK_SUPER||tipo==SOM_DARK_SDM||
    tipo==SOM_DARK_MAX)return 2; /* 0.96/0.102/0.107/0.112/0.117/0.120 */
 if(tipo==SOM_PASSO||tipo==SOM_PIU_PATO)return 0;
 return 1;}
void somTocarPos(int tipo,int quem,float pan){
 if(!audioOk||!somLigado)return;
 Som *s=NULL;float rate=1.0f,volume=0.78f; /* folga soma */
 if(tipo>=SOM_BATUTA_SOCO&&tipo<=SOM_BATUTA_VITORIA){
  /* 0.96.0 assinatura do Batuta: rate/volume do perfil
   * dele (quem=1; Assombrado forma-Batuta idem) */
  s=&batutaSons[tipo-SOM_BATUTA_SOCO];
  rate=PERFIS[1].rate;volume=0.78f*PERFIS[1].volume;}
 else if(tipo>=SOM_NUSCAS_SOCO&&tipo<=SOM_NUSCAS_VITORIA){
  /* 0.102.0 assinatura do Nuscas: rate/volume do
   * perfil dele (quem=2; Assombrado forma-Nuscas
   * idem) */
  s=&nuscasSons[tipo-SOM_NUSCAS_SOCO];
  rate=PERFIS[2].rate;volume=0.78f*PERFIS[2].volume;}
 else if(tipo>=SOM_ALEX_SOCO&&tipo<=SOM_ALEX_VITORIA){
  /* 0.107.0 assinatura do Alex: rate/volume do
   * perfil dele (quem=5; Assombrado forma-Alex
   * idem) */
  s=&alexSons[tipo-SOM_ALEX_SOCO];
  rate=PERFIS[5].rate;volume=0.78f*PERFIS[5].volume;}
 else if(tipo>=SOM_PIU_SOCO&&tipo<=SOM_PIU_VITORIA){
  /* 0.112.0 assinatura do Piu: rate/volume do
   * perfil dele (quem=3; Assombrado forma-Piu
   * idem) */
  s=&piuSons[tipo-SOM_PIU_SOCO];
  rate=PERFIS[3].rate;volume=0.78f*PERFIS[3].volume;}
 else if(tipo>=SOM_MUSHI_SOCO&&tipo<=SOM_MUSHI_VITORIA){
  /* 0.117.0 assinatura do Mushi: rate/volume do
   * perfil dele (quem=4; Assombrado forma-Mushi
   * idem) */
  s=&mushiSons[tipo-SOM_MUSHI_SOCO];
  rate=PERFIS[4].rate;volume=0.78f*PERFIS[4].volume;}
 else if(tipo>=SOM_DARK_SOCO&&tipo<=SOM_DARK_VITORIA){
  /* 0.120.0 assinatura do Darkness: rate/volume
   * do perfil dele (quem=0; Assombrado
   * forma-Darkness idem) */
  s=&darkSons[tipo-SOM_DARK_SOCO];
  rate=PERFIS[0].rate;volume=0.78f*PERFIS[0].volume;}
 else if(tipo==SOM_VS)s=&menuSons[9];
 else if(tipo==SOM_VITORIA)s=&menuSons[10];
 else if(tipo==SOM_ATTRACT)s=&menuSons[11];
 else if(tipo==SOM_SELECAO){
  if(quem>=0&&quem<12&&quem!=6){s=&motivos[quem][5];
   rate=PERFIS[quem].rate;volume=0.78f*PERFIS[quem].volume;}
  else s=&selecaoSombra;} /* Assombrado (quem=6) */
 else if(tipo==SOM_ESQUIVA)s=&esquivaSom;
 else if(tipo==SOM_PRIMEIRO_GOLPE)s=&primeiroGolpeSom;
 else if(tipo==SOM_NARRADOR_COMBO)s=&narradorComboSom;
 else if(tipo==SOM_NARRADOR_COMBO3)s=&narradorCombo3Som;
 else if(tipo==SOM_NARRADOR_COMBO7)s=&narradorCombo7Som;
 else if(tipo==SOM_SUPER){s=&superSom;
  if(quem>=0&&quem<12&&quem!=6){rate=PERFIS[quem].rate;
   volume=0.78f*PERFIS[quem].volume;}}
 else if(tipo==SOM_TONTURA)s=&tonturaSom;
 else if(tipo==SOM_EMPURRAO_CD)s=&empurraoCdSom;
 else if(tipo==SOM_MODO_MAX)s=&modoMaxSom;
 else if(tipo==SOM_GUARDA_QUEBRADA)s=&guardaQuebradaSom;
 else if(tipo==SOM_REC_AEREA)s=&recAereaSom;
 else if(tipo==SOM_CANCELA_DEFESA)s=&cancelaDefesaSom;
 else if(tipo==SOM_REVERSAL)s=&reversalSom;
 else if(tipo==SOM_CONTRA_ATAQUE)s=&contraAtaqueSom;
 else if(tipo==SOM_PUNIU)s=&puniuSom;
 else if(tipo==SOM_ROLAMENTO)s=&rolamentoSom;
 else if(tipo==SOM_ESCAPE_AGARRAO)s=&escapeAgarraoSom;
 else if(tipo==SOM_CRUZADO)s=&cruzadoSom;
 else if(tipo==SOM_DEFESA_PERFEITA)s=&defesaPerfeitaSom;
 else if(tipo==SOM_CORACAO)s=&menuSons[8];
 else if(tipo>=SOM_MENU_MOVER&&tipo<=SOM_TEMPO)
  s=&menuSons[tipo-SOM_MENU_MOVER];
 else if(quem>=0&&quem<12&&quem!=6){
  rate=PERFIS[quem].rate;volume=0.78f*PERFIS[quem].volume;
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
 /* 0.45.0 canal: livre primeiro (rodizio), senao rouba o
  * de menor prioridade; som fraco nao corta anuncio */
 int prio=somPrioridade(tipo);
 u64 agora=svcGetSystemTick();
 int ch=-1;
 for(int k=0;k<CANAIS_EFEITO;k++){
  int cand=1+(proximoCanal-1+k)%CANAIS_EFEITO;
  if(agora>=canalFim[cand-1]){ch=cand;break;}}
 if(ch<0){int pior=99;
  for(int k=0;k<CANAIS_EFEITO;k++)
   if(canalPrio[k]<pior){pior=canalPrio[k];ch=k+1;}
  if(prio<pior)return; /* descarta o fraco, mantem anuncio */}
 proximoCanal=1+(ch%CANAIS_EFEITO);
 ndspChnWaveBufClear(ch);
 canalPrio[ch-1]=prio;
 canalFim[ch-1]=agora+(u64)((double)s->n/
  ((double)TAXA*(rate>0.1f?rate:1.0f))*268111856.0);
 if(!(pan>=-1.0f&&pan<=1.0f))pan=0; /* NaN/fora: centro */
 float volL=volume*(pan>0?1.0f-pan*0.72f:1.0f);
 float volR=volume*(pan<0?1.0f+pan*0.72f:1.0f);
 float mix[12]={volL,volR,0,0,0,0,0,0,0,0,0,0};
 ndspChnSetRate(ch,TAXA*rate);
 ndspChnSetMix(ch,mix);
 ndspWaveBuf *w=&waveEfeito[ch-1];
 memset(w,0,sizeof(*w));
 w->data_vaddr=s->buf;w->nsamples=s->n;w->looping=false;
 ndspChnWaveBufAdd(ch,w);}
/* ---- 2026-12-25 NARRADOR COM VOZ TTS pt-BR EMBUTIDA ----
 * Pacote data/narrador_combos.bin (mesmo arquivo do Mobile
 * assets/narrador/combos.adpcm e do R36S
 * gamedata/narrador/combos.adpcm): frases sintetizadas por
 * TTS pt-BR (NAO e voz gravada humana, nao imita ninguem)
 * dos marcos 3/5/7/10/.../40, emocao do Guigo ja no audio
 * (3 meio entediado grave/lento/baixo, 5 entusiasmo do
 * video com sino discreto, 7+ muito empolgado
 * agudo/rapido/alto com baque+plateia sintetizados por
 * baixo). Formato: "AGNR" u8 versao u8 qtd u16 taxa;
 * entradas u8 marco u8 reserva u16 amostras u32 offset
 * u32 bytes; dados IMA ADPCM 4 bits mono 22050Hz.
 * Gerador: tools/gerar_narrador_combo_tts.py (raiz do jogo).
 * Decodifica sob demanda em 2 buffers lineares alternados
 * (frase nova corta a anterior, sem empilhar); marco sem
 * frase (>40) ou pacote invalido cai na chamada
 * sintetizada antiga (silabas abstratas, sem numero). */
static const short narradorPassos[89]={
 7,8,9,10,11,12,13,14,16,17,19,21,23,25,28,31,34,37,41,45,
 50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,
 230,253,279,307,337,371,408,449,494,544,598,658,724,796,
 876,963,1060,1166,1282,1411,1552,1707,1878,2066,2272,2499,
 2749,3024,3327,3660,4026,4428,4871,5358,5894,6484,7132,
 7845,8630,9493,10442,11487,12635,13899,15289,16818,18500,
 20350,22385,24623,27086,29794,32767};
static int narradorU16(const unsigned char *d,int o){
 return d[o]|(d[o+1]<<8);}
static int narradorU32(const unsigned char *d,int o){
 return narradorU16(d,o)|(narradorU16(d,o+2)<<16);}
void somNarradorCombo(int marco){
 if(!audioOk||!somLigado)return;
 const unsigned char *d=narrador_combos_bin;
 int tam=(int)narrador_combos_bin_size,amostras=0,offset=0;
 if(tam>=8&&d[0]=='A'&&d[1]=='G'&&d[2]=='N'&&d[3]=='R'&&
    d[4]==1&&narradorU16(d,6)==TAXA){
  int qtd=d[5];
  for(int i=0;i<qtd;i++){int e=8+i*12;
   if(e+12>tam)break;
   if(d[e]!=marco)continue;
   amostras=narradorU16(d,e+2);offset=narradorU32(d,e+4);
   int bytes=narradorU32(d,e+8);
   if(amostras<=0||offset<0||bytes<0||offset+bytes>tam)
    amostras=0;
   break;}}
 if(!amostras){ /* reserva: chamada sintetizada antiga */
  somTocarPos(marco>=7?SOM_NARRADOR_COMBO7:
   marco==5?SOM_NARRADOR_COMBO:SOM_NARRADOR_COMBO3,-1,0);
  return;}
 narradorBufAtual^=1;
 if(!narradorBuf[narradorBufAtual])
  narradorBuf[narradorBufAtual]=
   (s16*)linearAlloc(80000*sizeof(s16)); /* teto 3,6s VOZES */
 s16 *buf=narradorBuf[narradorBufAtual];
 if(!buf||amostras>80000)return;
 static const signed char indices[8]={-1,-1,-1,-1,2,4,6,8};
 int pred=0,idx=0;
 for(int i=0;i<amostras;i++){
  int byte=d[offset+i/2];
  int codigo=(i%2==0)?(byte&0x0F):((byte>>4)&0x0F);
  int passo=narradorPassos[idx],quant=passo>>3;
  if(codigo&4)quant+=passo;
  if(codigo&2)quant+=passo>>1;
  if(codigo&1)quant+=passo>>2;
  pred+=(codigo&8)?-quant:quant;
  if(pred>32767)pred=32767; if(pred<-32768)pred=-32768;
  idx+=indices[codigo&7];
  if(idx<0)idx=0; if(idx>88)idx=88;
  buf[i]=(s16)pred;}
 DSP_FlushDataCache(buf,amostras*sizeof(s16));
 /* frase nova corta a anterior; canal livre ou rouba o de
  * menor prioridade (narrador = prioridade 2, igual antes) */
 if(narradorCanal>=1){ndspChnWaveBufClear(narradorCanal);
  canalFim[narradorCanal-1]=0;canalPrio[narradorCanal-1]=0;}
 u64 agora=svcGetSystemTick();int ch=-1;
 for(int k=0;k<CANAIS_EFEITO;k++){
  int cand=1+(proximoCanal-1+k)%CANAIS_EFEITO;
  if(agora>=canalFim[cand-1]){ch=cand;break;}}
 if(ch<0){int pior=99;
  for(int k=0;k<CANAIS_EFEITO;k++)
   if(canalPrio[k]<pior){pior=canalPrio[k];ch=k+1;}
  if(2<pior)return;}
 proximoCanal=1+(ch%CANAIS_EFEITO);
 ndspChnWaveBufClear(ch);
 canalPrio[ch-1]=2;narradorCanal=ch;
 canalFim[ch-1]=agora+(u64)((double)amostras/
  (double)TAXA*268111856.0);
 float volume=marco==3?0.72f:marco==5?0.82f:0.88f;
 float mix[12]={volume,volume,0,0,0,0,0,0,0,0,0,0};
 ndspChnSetRate(ch,TAXA);ndspChnSetMix(ch,mix);
 ndspWaveBuf *w=&waveEfeito[ch-1];
 memset(w,0,sizeof(*w));
 w->data_vaddr=buf;w->nsamples=amostras;w->looping=false;
 ndspChnWaveBufAdd(ch,w);}
void somTocar(int tipo,int quem){somTocarPos(tipo,quem,0);}

/* VOZES_2026_12_29: fala do personagem do pacote AGVZ
 * (entradas 16 bytes, id=quem*3+tipo). Decodifica num dos
 * 2 buffers alternados e toca em canal livre com pan do
 * lado; nao corta a fala do outro lado nem o narrador. */
void somVozPersonagem(int quem,int tipo,float pan){
 if(!audioOk||!somLigado)return;
 if(quem<0||quem>11||quem==7||tipo<0||tipo>2)return;
 const unsigned char *d=vozes_personagens_bin;
 int tam=(int)vozes_personagens_bin_size,amostras=0,offset=0;
 int id=quem*3+tipo;
 if(tam<8||d[0]!='A'||d[1]!='G'||d[2]!='V'||d[3]!='Z'||
    d[4]!=1||narradorU16(d,6)!=TAXA)return;
 int qtd=d[5];
 for(int i=0;i<qtd;i++){int e=8+i*16;
  if(e+16>tam)break;
  if(d[e]!=id)continue;
  amostras=narradorU32(d,e+4);offset=narradorU32(d,e+8);
  int bytes=narradorU32(d,e+12);
  if(amostras<=0||offset<0||bytes<0||offset+bytes>tam)
   amostras=0;
  break;}
 if(!amostras||amostras>80000)return;
 narradorBufAtual^=1;
 if(!narradorBuf[narradorBufAtual])
  narradorBuf[narradorBufAtual]=
   (s16*)linearAlloc(80000*sizeof(s16));
 s16 *buf=narradorBuf[narradorBufAtual];
 if(!buf)return;
 static const signed char indices[8]={-1,-1,-1,-1,2,4,6,8};
 int pred=0,idx=0;
 for(int i=0;i<amostras;i++){
  int byte=d[offset+i/2];
  int codigo=(i%2==0)?(byte&0x0F):((byte>>4)&0x0F);
  int passo=narradorPassos[idx],quant=passo>>3;
  if(codigo&4)quant+=passo;
  if(codigo&2)quant+=passo>>1;
  if(codigo&1)quant+=passo>>2;
  pred+=(codigo&8)?-quant:quant;
  if(pred>32767)pred=32767; if(pred<-32768)pred=-32768;
  idx+=indices[codigo&7];
  if(idx<0)idx=0; if(idx>88)idx=88;
  buf[i]=(s16)pred;}
 DSP_FlushDataCache(buf,amostras*sizeof(s16));
 u64 agora=svcGetSystemTick();int ch=-1;
 for(int k=0;k<CANAIS_EFEITO;k++){
  int cand=1+(proximoCanal-1+k)%CANAIS_EFEITO;
  if(agora>=canalFim[cand-1]){ch=cand;break;}}
 if(ch<0)return; /* sem canal livre: nao rouba voz alheia */
 proximoCanal=1+(ch%CANAIS_EFEITO);
 ndspChnWaveBufClear(ch);
 canalPrio[ch-1]=2;
 canalFim[ch-1]=agora+(u64)((double)amostras/
  (double)TAXA*268111856.0);
 float vol=0.85f;
 float gl=vol*(pan<0?1.0f:1.0f-pan*0.6f);
 float gr=vol*(pan>0?1.0f:1.0f+pan*0.6f);
 float mix[12]={gl,gr,0,0,0,0,0,0,0,0,0,0};
 ndspChnSetRate(ch,TAXA);ndspChnSetMix(ch,mix);
 ndspWaveBuf *w=&waveEfeito[ch-1];
 memset(w,0,sizeof(*w));
 w->data_vaddr=buf;w->nsamples=amostras;w->looping=false;
 ndspChnWaveBufAdd(ch,w);}
