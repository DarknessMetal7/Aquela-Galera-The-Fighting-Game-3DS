#!/usr/bin/env python3
"""0.150.0 SOMBRA LETRA D CORPO INTEIRO -- edicoes
estruturais no main.c (include sombra/nuscas5/
piu5/alex5, enum FR_SD_* 132-158, atlas sombra
com fallback procedural, forma padrao/retrato
novos pelo frame do estado, split piu2/nuscas2/
alex2 nos imgLut/tabelas, VERSAO_JOGO e
cabecalho). Frames por
tools/gerar_frames_sombra_d.py. Rodar uma vez
sobre a 0.149.0 (backup
tools/main-antes-v150-sombra-d.c.bak)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

CABECALHO = """/* 3DS 0.150.0 (SOMBRA LETRA D APROVADA PELO
 * GUIGO EM 2026-12-20, CORPO INTEIRO -- capuz
 * pontudo, rosto vazio preto, olhos vermelhos
 * em fenda, manto roxo rasgado, maos em garra,
 * magrinho na proporcao do Darkness, uma skin,
 * sem raposa; pedido corpo inteiro na direcao
 * D). 27 frames novos sombra_f132-f158 no atlas
 * proprio sombra (RGBA5551, carregado por
 * ultimo; sem ele a forma padrao cai na
 * silhueta procedural de antes, sem crash):
 * guarda/guarda2 da folha D, assinatura e meio,
 * andar x3, correr x3 (dash le os mesmos),
 * pular subir/topo/cair, apanhar x2, cair x2/
 * chao/deitado/levantar/levantar2, agachar
 * (esquiva le o mesmo), bloquear, virar de
 * costas, tonto, garra/retorno da folha D --
 * folhas corpo-andar-pular-apanhar-cair,
 * corpo-correr-agachar-bloquear-assinatura e
 * corpo-correr-agachar-bloquear-guarda (virar)
 * em opcoes/desenho-novo-sombra, recorte por
 * gradiente (fundo roxo saturado) em
 * tools/gerar_frames_sombra_d.py, altura de
 * referencia 168 igual aos seis, frame aparado
 * na pose (pes/chao na base). A forma padrao
 * (selecao/VS/HUD retrato recortado da guarda/
 * escada/ending/vitoria e a luta fora do golpe:
 * idle/andar/correr/pular/apanhar/cair/agachar/
 * bloquear/virar/dash/esquiva/tonto/levantar/
 * taunt da troca de estilo, rastro e reflexo)
 * desenha o frame do estado pelo clip/pose que
 * ja existiam (sombraFrameDoEstado); NO GOLPE
 * continua a silhueta escura do estilo copiado
 * com borda roxa e olhos vermelhos -- e a
 * identidade dele e preserva leitura/frame
 * data/caixas de todos os golpes. Troca de
 * estilo 480f/tercos de vida, super 70 do
 * estilo, vida x1,6/dano +25% do chefao,
 * Darkness penultimo + Sombra chefao, save
 * slots/global, PvP v3 SNAP_TAM 201 e replay
 * intactos (sem campo novo: assombrado+quem ja
 * viajavam, convidado/replay derivam igual).
 * TEXTURA: sombra +2,0MB estimado nao cabia
 * (30,6/32MB), entao piu2/nuscas2/alex2 foram
 * divididos apos f34 (piu5/nuscas5/alex5,
 * mesmos PNGs sem tocar pixel, padrao 0.148.0;
 * cada um 2,0 -> 1,25MB estimado): total
 * empacotado ~30,4/32MB, skyline do sombra
 * <1024 (tools/test_sombra_desenho_d.py).
 * gfx.zip 499 (27 PNG + 4 .t3s novos).
 * Honestidade: folhas geradas na direcao D
 * aprovada com poses selecionadas/recortadas +
 * transformacao tick a tick dos clips de sempre
 * sobre elas; nao e desenho a mao quadro a
 * quadro padrao KOF 2002, nao e 100% nem igual
 * ao video ainda; restam vozes reais,
 * rastreador/espacos, subir em bloco/CI/
 * aparelho real e zerar conferindo. Teste novo
 * tools/test_sombra_desenho_d.py. Sem
 * devkitARM local o .cia so sai no CI + 3DS
 * real -- ainda nao e a vez do Guigo testar,
 * sem upload). */
"""

TROCAS = [
    ('#include "mushi4_t3x.h" /* 0.148.0 metade do mushi */',
     '#include "mushi4_t3x.h" /* 0.148.0 metade do mushi */\n'
     '#include "nuscas5_t3x.h" /* 0.150.0 metade do nuscas2 */\n'
     '#include "piu5_t3x.h" /* 0.150.0 metade do piu2 */\n'
     '#include "alex5_t3x.h" /* 0.150.0 metade do alex2 */\n'
     '#include "sombra_t3x.h" /* 0.150.0 Sombra letra D */'),
    ('#define VERSAO_JOGO "0.149.0"',
     '#define VERSAO_JOGO "0.150.0"'),
    (""" FR_ME_MEIO_RETORNO_GUARDA=130,
 FR_ME_MEIO_GUARDA_ASSIN=131 };""",
     """ FR_ME_MEIO_RETORNO_GUARDA=130,
 FR_ME_MEIO_GUARDA_ASSIN=131,
 /* 0.150.0 Sombra letra D aprovada pelo Guigo
  * em 2026-12-20, corpo inteiro: sombra_f132-
  * f158 no atlas sombra (so forma padrao dele;
  * no golpe segue a silhueta do estilo copiado) */
 FR_SD_GUARDA=132,FR_SD_GUARDA2=133,
 FR_SD_ASSINATURA=134,FR_SD_ASSIN_MEIO=135,
 FR_SD_ANDAR1=136,FR_SD_ANDAR2=137,
 FR_SD_ANDAR3=138,FR_SD_CORRER1=139,
 FR_SD_CORRER2=140,FR_SD_CORRER3=141,
 FR_SD_PULAR_SUB=142,FR_SD_PULAR_TOPO=143,
 FR_SD_PULAR_CAI=144,FR_SD_APANHAR1=145,
 FR_SD_APANHAR2=146,FR_SD_CAIR1=147,
 FR_SD_CAIR2=148,FR_SD_CAIR_CHAO=149,
 FR_SD_DEITADO=150,FR_SD_LEVANTAR=151,
 FR_SD_LEVANTAR2=152,FR_SD_AGACHAR=153,
 FR_SD_BLOQUEAR=154,FR_SD_VIRAR=155,
 FR_SD_TONTO=156,FR_SD_D_GARRA=157,
 FR_SD_D_RETORNO=158 };"""),
    ("""static C2D_SpriteSheet mushi3; /* 0.143.0 desenho E (f60-f71, so Mushi) */""",
     """static C2D_SpriteSheet mushi3; /* 0.143.0 desenho E (f60-f71, so Mushi) */
static C2D_SpriteSheet sombra; /* 0.150.0 Sombra D (f132-f158) */"""),
    ("""static C2D_SpriteSheet sheets4[N_SELECAO],darkness5;""",
     """static C2D_SpriteSheet sheets4[N_SELECAO],darkness5;
/* 0.150.0 2as metades do sheet2 divididas pra
 * textura do Sombra caber (Nuscas/Piu/Alex;
 * Darkness segue no darkness5) */
static C2D_SpriteSheet sheets5[N_SELECAO];"""),
    # tabelas de reacao/meio/tonto/pulo: nuscas/alex
    # mudam do sheet2 pro *5 (idx -5)
    (""" {10,11,12,13},{11,12,13,14},{22,23,24,25}};""",
     """ {10,11,12,13},{11,12,13,14},{17,18,19,20}};"""),
    (""" {5,5,5,5},{2,2,2,2},{4,4,4,4},
 {4,4,4,4},{4,4,4,4},{2,2,2,2}};""",
     """ {5,5,5,5},{2,2,2,2},{4,4,4,4},
 {4,4,4,4},{4,4,4,4},{5,5,5,5}};"""),
    (""" {5,5,5},{1,1,1},{2,2,2},{4,4,4},{4,4,4},{2,2,2}};""",
     """ {5,5,5},{1,1,1},{5,5,5},{4,4,4},{4,4,4},{5,5,5}};"""),
    (""" {8,13,14},{31,32,33},{21,22,23},
 {14,15,16},{15,16,17},{12,14,15}};""",
     """ {8,13,14},{31,32,33},{16,17,18},
 {14,15,16},{15,16,17},{7,9,10}};"""),
    ("""static const signed char TONTO59_SHEET[6]={5,1,2,4,4,2};""",
     """static const signed char TONTO59_SHEET[6]={5,1,5,4,4,5};"""),
    (""" 9,34,24,17,18,10};""",
     """ 9,34,19,17,18,5};"""),
    ("""static const signed char PULO51_SHEET[6]={5,1,4,4,4,2};""",
     """static const signed char PULO51_SHEET[6]={5,1,4,4,4,5};"""),
    ("""static const signed char PULO51_IDX[6]={10,30,10,9,10,21};""",
     """static const signed char PULO51_IDX[6]={10,30,10,9,10,16};"""),
    ("""static const signed char ATLAS_N2[6]={15,25,25,21,21,26};""",
     """static const signed char ATLAS_N2[6]={15,25,5,5,21,5};
/* 0.150.0 2a metade do sheet2 (0 = nao dividiu;
 * Darkness mora no darkness5) e o corte logico
 * (posicao frame-30 onde ela comeca) */
static const signed char ATLAS_N5[6]={0,0,20,16,0,21};
static const signed char ATLAS_CORTE2[6]={99,99,5,5,99,5};"""),
    ("""#define ATLAS_MUSHI3_N 12 /* 0.143.0 f60-f71 desenho E Mushi */""",
     """#define ATLAS_MUSHI3_N 12 /* 0.143.0 f60-f71 desenho E Mushi */
#define ATLAS_SOMBRA_N 27 /* 0.150.0 f132-f158 Sombra D */"""),
    (""" else if(codigo==5&&quem==0){
  sheet=darkness5;n=ATLAS_DARK5_N;}""",
     """ else if(codigo==5&&quem==0){
  sheet=darkness5;n=ATLAS_DARK5_N;}
 else if(codigo==5){
  sheet=sheets5[quem];n=ATLAS_N5[quem];}"""),
    ("""static int imgFolha2(int quem,int pos,C2D_Image*img){
 if(quem==0&&pos>=15)
  return imgAtlasCodigo(quem,5,pos-15,img);
 return imgAtlasCodigo(quem,2,pos,img);}""",
     """static int imgFolha2(int quem,int pos,C2D_Image*img){
 if(quem==0&&pos>=15)
  return imgAtlasCodigo(quem,5,pos-15,img);
 if(pos>=ATLAS_CORTE2[quem])
  return imgAtlasCodigo(quem,5,pos-ATLAS_CORTE2[quem],img);
 return imgAtlasCodigo(quem,2,pos,img);}"""),
    (""" if(frame<0)frame=0;if(frame>131)frame=131; /* 0.143.0 f131 */
 if(frame>=60){ /* desenho novo f60+ por lutador""",
     """ if(frame<0)frame=0;if(frame>158)frame=158; /* 0.150.0 f158 */
 if(frame>=132){ /* 0.150.0 Sombra D f132-f158:
  * atlas proprio; sem ele cai na guarda f0 do
  * estilo (o desenho da forma padrao tem o
  * fallback procedural proprio) */
  if(imgAtlasOk(sombra,frame-132,ATLAS_SOMBRA_N))
   return C2D_SpriteSheetGetImage(sombra,frame-132);
  if(imgFolha1(quem,0,&img))return img;
  if(imgFolha2(quem,0,&img))return img;
  return img;}
 if(frame>=60){ /* desenho novo f60+ por lutador"""),
    (""" if(quem<0||quem>=N_LUTADORES||pose<0||pose>131)return;""",
     """ if(quem<0||quem>=N_LUTADORES||pose<0||pose>158)return;"""),
    ("""    !(quem==5&&alex3))return;""",
     """    !(quem==5&&alex3)&&!sombra)return;"""),
]

# --- desenho da forma padrao: procedural vira fallback ---
DESENHO = r'''
/* 0.150.0 SOMBRA D: sprite da forma padrao.
 * Frame aparado na pose (pes/chao na base,
 * altura de referencia 168): display h =
 * altura*(pngH/168)*escY, largura proporcional.
 * Contorno escuro 4 offsets igual spriteT;
 * alfa<255 = rastro/reflexo (tint alpha, padrao
 * fantasma); inclinacao em 6 fatias igual
 * spriteT. Devolve 0 se o atlas nao carregou
 * (quem chama cai no procedural). */
static int desenharSombraSpriteInt(int frame,float cx,
 float pes,float altura,int virado,float escX,
 float escY,float inclinacao,int flash,int alfa,
 int contorno){
 if(!imgAtlasOk(sombra,frame-132,ATLAS_SOMBRA_N))
  return 0;
 C2D_Image img=C2D_SpriteSheetGetImage(sombra,
  frame-132);
 if(!img.subtex||img.subtex->width<=0||
    img.subtex->height<=0)return 0;
 if(contorno&&!flash&&alfa>200&&escY>0){
  const float off[4][2]={{-3,0},{3,0},{0,-3},{0,3}};
  for(int k=0;k<4;k++){
   /* copia escura deslocada: tint preto cheio */
   C2D_Image im2=img;C2D_ImageTint t2;
   C2D_PlainImageTint(&t2,COR(6,3,12),1.0f);
   float sc2=SH(altura)*escY/168.0f;
   float w2=img.subtex->width*sc2*escX;
   float h2=SH(altura)*(img.subtex->height/168.0f)*escY;
   if(virado>=0)C2D_DrawImageAt(im2,
    SX(cx+off[k][0])-w2/2,SY(pes+off[k][1])-h2,
    0.6f,&t2,sc2*escX,sc2);
   else C2D_DrawImageAt(im2,
    SX(cx+off[k][0])+w2/2,SY(pes+off[k][1])-h2,
    0.6f,&t2,-sc2*escX,sc2);}}
 float sc=SH(altura)*escY/168.0f;
 float h=SH(altura)*(img.subtex->height/168.0f)*escY;
 float w=img.subtex->width*sc*escX,scx=sc*escX;
 C2D_ImageTint tint;
 if(flash)C2D_PlainImageTint(&tint,COL_WHITE,0.75f);
 else C2D_PlainImageTint(&tint,
  corAlpha(COL_WHITE,alfa),0);
 if(inclinacao==0){
  if(virado>=0)C2D_DrawImageAt(img,SX(cx)-w/2,
   SY(pes)-h,0.6f,&tint,scx,sc);
  else C2D_DrawImageAt(img,SX(cx)+w/2,SY(pes)-h,
   0.6f,&tint,-scx,sc);
  return 1;}
 float tp=img.subtex->top,bt=img.subtex->bottom;
 for(int k=0;k<6;k++){float fy0=k/6.0f,fy1=(k+1)/6.0f;
  Tex3DS_SubTexture sub=*img.subtex;C2D_Image fatia=img;
  sub.top=tp+(bt-tp)*fy0;sub.bottom=tp+(bt-tp)*fy1;
  sub.height=(u16)(img.subtex->height/6);fatia.subtex=&sub;
  float desl=inclinacao*(1-(k+0.5f)/6.0f);
  float y=SY(pes)-h+h*fy0;
  if(virado>=0)C2D_DrawImageAt(fatia,SX(cx+desl)-w/2,
   y,0.6f,&tint,scx,sc);
  else C2D_DrawImageAt(fatia,SX(cx+desl)+w/2,y,
   0.6f,&tint,-scx,sc);}
 return 1;}
static int sombraAtlasOk(void){
 return imgAtlasOk(sombra,0,ATLAS_SOMBRA_N);}
/* 0.150.0 frame da forma padrao pelo clip/pose
 * que ja existiam (so desenho: ticks/caixas/
 * frame data intactos). Virar/esquiva/dash/
 * tonto/rolamento tem clip proprio; o resto le
 * o slot logico da pose do estilo copiado. */
static int sombraFrameDoEstado(int clipId,int pose){
 if(clipId==CLIP_VIRAR||clipId==CLIP_VIRAR_ANDAR||
    clipId==CLIP_VIRAR_CORRER||
    clipId==CLIP_VIRAR_AGACHADO||
    (clipId>=CLIP_DARK_VIRAR_TICK&&
     clipId<=CLIP_DARK_VIRAR_AGACH_TICK)||
    (clipId>=CLIP_BATUTA_VIRAR_TICK&&
     clipId<=CLIP_BATUTA_VIRAR_AGACH_TICK)||
    (clipId>=CLIP_NUSCAS_VIRAR_TICK&&
     clipId<=CLIP_NUSCAS_VIRAR_AGACH_TICK)||
    (clipId>=CLIP_ALEX_VIRAR_TICK&&
     clipId<=CLIP_ALEX_VIRAR_AGACH_TICK)||
    (clipId>=CLIP_PIU_VIRAR_TICK&&
     clipId<=CLIP_PIU_VIRAR_AGACH_TICK)||
    (clipId>=CLIP_MUSHI_VIRAR_TICK&&
     clipId<=CLIP_MUSHI_VIRAR_AGACH_TICK))
  return FR_SD_VIRAR;
 if(clipId==CLIP_ESQUIVA||
    clipId==CLIP_DARK_ESQUIVA_TICK||
    clipId==CLIP_BATUTA_ESQUIVA_TICK||
    clipId==CLIP_NUSCAS_ESQUIVA_TICK||
    clipId==CLIP_ALEX_ESQUIVA_TICK||
    clipId==CLIP_PIU_ESQUIVA_TICK||
    clipId==CLIP_MUSHI_ESQUIVA_TICK)
  return FR_SD_AGACHAR; /* esquiva achatada */
 if(clipId==CLIP_TONTO||
    clipId==CLIP_DARK_TONTO_TICK||
    clipId==CLIP_BATUTA_TONTO_TICK||
    clipId==CLIP_NUSCAS_TONTO_TICK||
    clipId==CLIP_ALEX_TONTO_TICK||
    clipId==CLIP_PIU_TONTO_TICK||
    clipId==CLIP_MUSHI_TONTO_TICK)
  return FR_SD_TONTO;
 if(clipId==CLIP_ROLAMENTO||
    clipId==CLIP_DARK_ROLAMENTO_TICK||
    clipId==CLIP_BATUTA_ROLAMENTO_TICK||
    clipId==CLIP_NUSCAS_ROLAMENTO_TICK||
    clipId==CLIP_ALEX_ROLAMENTO_TICK||
    clipId==CLIP_PIU_ROLAMENTO_TICK||
    clipId==CLIP_MUSHI_ROLAMENTO_TICK)
  return FR_SD_CAIR2;
 switch(pose){
  case FR_GUARDA1:case FR_IDLE3:return FR_SD_GUARDA2;
  case FR_ANDAR:case FR_ANDAR3:return FR_SD_ANDAR1;
  case FR_PASSO1:case FR_ANDAR2:return FR_SD_ANDAR2;
  case FR_PASSO2:case FR_PASSAGEM:
  case FR_ANDAR_MEIO:return FR_SD_ANDAR3;
  case FR_CORRER:case FR_CORRER3:return FR_SD_CORRER1;
  case FR_CORRER_B:case FR_CORRER2:return FR_SD_CORRER2;
  case FR_CORRER_C:return FR_SD_CORRER3;
  case FR_PULAR:case FR_PULAR2:return FR_SD_PULAR_SUB;
  case FR_PULAR_B:case FR_PULO_MEIO:
   return FR_SD_PULAR_TOPO;
  case FR_PULAR_C:return FR_SD_PULAR_CAI;
  case FR_HIT:case FR_HIT3:return FR_SD_APANHAR1;
  case FR_HIT2:case FR_APANHAR_MEIO:
   return FR_SD_APANHAR2;
  case FR_BLOCK:case FR_BLOCK2:
  case FR_BLOQUEAR_MEIO:return FR_SD_BLOQUEAR;
  case FR_AGACHAR:case FR_AGACHAR2:
  case FR_AGACHAR_MEIO:return FR_SD_AGACHAR;
  case FR_CAIR:case FR_CAIR2:return FR_SD_CAIR1;
  case FR_CAIR_MEIO:return FR_SD_CAIR2;
  case FR_CHAO:return FR_SD_DEITADO;
  case FR_LEVANTAR_MEIO:return FR_SD_LEVANTAR;
  case FR_LEVANTAR:return FR_SD_LEVANTAR2;
  case FR_TAUNT:case FR_TAUNT_MEIO:
   return FR_SD_ASSIN_MEIO;
  case FR_TAUNT2:return FR_SD_ASSINATURA;
  case FR_VITORIA:case FR_VITORIA_MEIO:
   return FR_SD_ASSINATURA;
  case FR_VITORIA2:return FR_SD_D_GARRA;
  case FR_TONTO_MEIO:return FR_SD_TONTO;
  case FR_SOCO_ANT:case FR_CHUTE_ANT:
  case FR_ESP_ANT:case FR_SOCO_MEIO:
  case FR_CHUTE_MEIO:case FR_ESP_MEIO:
   return FR_SD_ASSIN_MEIO;
  case FR_SOCO:case FR_CHUTE:case FR_ESP:
  case FR_SOCO2:case FR_CHUTE2:case FR_ESP2:
   return FR_SD_D_GARRA;
  default:
   /* desenho novo f60+ do estilo (fim de round):
    * garra/retorno/guarda pela posicao no bloco */
   if(pose>=60)return (pose%12<4)?FR_SD_ASSIN_MEIO:
    (pose%12<8)?FR_SD_D_GARRA:FR_SD_D_RETORNO;
   return FR_SD_GUARDA;}}
/* forma padrao com frame do estado; sem o atlas
 * cai na silhueta procedural de antes */
static void sombraChefaoPoseM(int frame,float cx,
 float pes,float altura,int virado,float escX,
 float escY,float inclinacao,int flash,int skin,
 int alfa){
 if(sombraAtlasOk()){
  const SombraSkin*sk=&SOMBRA_FIXA;
  float k=altura/262.0f;
  if(escY>0)elipseM(cx-60*k*escX,pes-268*k*escY,
   120*k*escX,272*k*escY,
   corAlpha(sk->aura,42*alfa/255));
  if(desenharSombraSpriteInt(frame,cx,pes,altura,
     virado,escX,escY,inclinacao,flash,alfa,1))
   return;}
 sombraChefaoProceduralM(cx,pes,altura,virado,escX,
  escY,inclinacao,flash,skin,alfa,1);}
'''

TROCAS_DESENHO = [
    ("""static void sombraChefaoAuraM(float cx,float pes,float altura,""",
     """static void sombraChefaoProceduralM(float cx,float pes,float altura,"""),
    ("""static void sombraChefaoM(float cx,float pes,float altura,int virado,
 float escX,float escY,float inclinacao,int flash,int skin,int alfa){
 sombraChefaoAuraM(cx,pes,altura,virado,escX,escY,inclinacao,
  flash,skin,alfa,1);}""",
     DESENHO + """static void sombraChefaoM(float cx,float pes,float altura,int virado,
 float escX,float escY,float inclinacao,int flash,int skin,int alfa){
 sombraChefaoPoseM(FR_SD_GUARDA,cx,pes,altura,virado,
  escX,escY,inclinacao,flash,skin,alfa);}"""),
]

# --- retrato novo recortado da guarda ---
RETRATO = r''' if(sombraAtlasOk()){ /* 0.150.0 retrato novo:
  * recorte cabeca/ombros do frame de guarda D,
  * contain sem esticar, espelho pro centro */
  C2D_Image img=C2D_SpriteSheetGetImage(sombra,
   FR_SD_GUARDA-132);
  if(img.subtex&&img.subtex->width>0&&
     img.subtex->height>0){
   Tex3DS_SubTexture sub=*img.subtex;
   float l=img.subtex->left,r=img.subtex->right;
   float tp=img.subtex->top,bt=img.subtex->bottom;
   sub.left=l+(r-l)*0.28f;sub.right=l+(r-l)*0.99f;
   sub.top=tp;sub.bottom=tp+(bt-tp)*0.46f;
   sub.width=(u16)(img.subtex->width*0.71f);
   sub.height=(u16)(img.subtex->height*0.46f);
   img.subtex=&sub;
   float esc=SW(w)/sub.width;
   if(SH(h)/sub.height<esc)esc=SH(h)/sub.height;
   float dx=SX(x)+(SW(w)-sub.width*esc)/2;
   float dy=SY(y)+(SH(h)-sub.height*esc)/2;
   C2D_ImageTint*pt=NULL;
   if(vir>=0)C2D_DrawImageAt(img,dx,dy,0.65f,pt,
    esc,esc);
   else C2D_DrawImageAt(img,dx+sub.width*esc,dy,
    0.65f,pt,-esc,esc);
   return;}}
'''

TROCAS_LUTA = [
    # escYSombra: com sprite novo a pose ja e baixa
    ("""  int sombraGolpe=sombra&&l->atkTimer>0&&!fimRound;""",
     """  int sombraGolpe=sombra&&l->atkTimer>0&&!fimRound;
  /* 0.150.0 frame da forma padrao D pelo estado;
   * com o sprite a pose ja e baixa (agachar/
   * esquiva), entao o achatamento procedural
   * escYSombra nao dobra -- sem atlas ele fica */
  int sombraFrameDraw=sombra?
   sombraFrameDoEstado(clipIdDraw,poseDraw):
   FR_SD_GUARDA;
  if(sombra&&sombraAtlasOk())escYSombra=escY;"""),
    ("""   if(sombra&&!sombraGolpe) /* rastro da sombra, sem lutador */
    sombraChefaoM(cx+deslX-dirMov*g*26,pes-bob,altura,viradoDraw,
                  escX,escYSombra,inclinacao,0,l->skinSombra,g==1?120:75);""",
     """   if(sombra&&!sombraGolpe) /* rastro da sombra, sem lutador */
    sombraChefaoPoseM(sombraFrameDraw,cx+deslX-dirMov*g*26,pes-bob,altura,viradoDraw,
                  escX,escYSombra,inclinacao,0,l->skinSombra,g==1?120:75);"""),
    ("""   if(sombra&&!sombraGolpe)
    sombraChefaoM(cx+deslX,pesRef,altura,viradoDraw,escX,
     -0.34f*escYSombra,inclinacao,0,l->skinSombra,52);""",
     """   if(sombra&&!sombraGolpe)
    sombraChefaoPoseM(sombraFrameDraw,cx+deslX,pesRef,altura,viradoDraw,escX,
     -0.34f*escYSombra,inclinacao,0,l->skinSombra,52);"""),
    ("""  else if(sombra&&!sombraGolpe) /* forma padrao: pessoa em guarda */
   sombraChefaoM(cx+deslX,pes-bob,altura,viradoDraw,escX,escYSombra,
                 inclinacao,flash,l->skinSombra,255);""",
     """  else if(sombra&&!sombraGolpe) /* forma padrao D: frame do estado */
   sombraChefaoPoseM(sombraFrameDraw,cx+deslX,pes-bob,altura,viradoDraw,escX,escYSombra,
                 inclinacao,flash,l->skinSombra,255);"""),
    # retrato
    (""" elipseM(cx-w*0.36f,y+h*0.06f,w*0.72f,h*0.88f,
         corAlpha(sk->aura,58));
 /* ombros/trono do busto */""",
     """ elipseM(cx-w*0.36f,y+h*0.06f,w*0.72f,h*0.88f,
         corAlpha(sk->aura,58));
""" + RETRATO + """ /* ombros/trono do busto (fallback procedural) */"""),
    # carga/filtro/free
    (""" darkness5=C2D_SpriteSheetLoadFromMem(darkness5_t3x,darkness5_t3x_size);""",
     """ darkness5=C2D_SpriteSheetLoadFromMem(darkness5_t3x,darkness5_t3x_size);
 /* 0.150.0 metades do sheet2 (textura do Sombra) */
 sheets5[2]=C2D_SpriteSheetLoadFromMem(nuscas5_t3x,nuscas5_t3x_size);
 sheets5[3]=C2D_SpriteSheetLoadFromMem(piu5_t3x,piu5_t3x_size);
 sheets5[5]=C2D_SpriteSheetLoadFromMem(alex5_t3x,alex5_t3x_size);"""),
    (""" mushi3=C2D_SpriteSheetLoadFromMem(mushi3_t3x,mushi3_t3x_size);""",
     """ mushi3=C2D_SpriteSheetLoadFromMem(mushi3_t3x,mushi3_t3x_size);
 /* 0.150.0 Sombra D por ultimo (menor prioridade
  * no heap linear): sem ele a forma padrao cai
  * na silhueta procedural, sem crash */
 sombra=C2D_SpriteSheetLoadFromMem(sombra_t3x,sombra_t3x_size);"""),
    (""" if(imgAtlasOk(darkness5,0,ATLAS_DARK5_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(darkness5,0).tex,
   GPU_LINEAR,GPU_LINEAR);""",
     """ if(imgAtlasOk(darkness5,0,ATLAS_DARK5_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(darkness5,0).tex,
   GPU_LINEAR,GPU_LINEAR);
 for(int i=0;i<N_LUTADORES;i++)
  if(imgAtlasOk(sheets5[i],0,ATLAS_N5[i]))
   C3D_TexSetFilter(C2D_SpriteSheetGetImage(sheets5[i],0).tex,
    GPU_LINEAR,GPU_LINEAR);"""),
    (""" if(imgAtlasOk(mushi3,0,ATLAS_MUSHI3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(mushi3,0).tex,
   GPU_LINEAR,GPU_LINEAR);""",
     """ if(imgAtlasOk(mushi3,0,ATLAS_MUSHI3_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(mushi3,0).tex,
   GPU_LINEAR,GPU_LINEAR);
 if(imgAtlasOk(sombra,0,ATLAS_SOMBRA_N))
  C3D_TexSetFilter(C2D_SpriteSheetGetImage(sombra,0).tex,
   GPU_LINEAR,GPU_LINEAR);"""),
    ("""  if(sheets4[i]){C2D_SpriteSheetFree(sheets4[i]);}}""",
     """  if(sheets4[i]){C2D_SpriteSheetFree(sheets4[i]);}
  if(sheets5[i]){C2D_SpriteSheetFree(sheets5[i]);}}"""),
    (""" if(mushi3)C2D_SpriteSheetFree(mushi3);""",
     """ if(mushi3)C2D_SpriteSheetFree(mushi3);
 if(sombra)C2D_SpriteSheetFree(sombra);"""),
]


def aplicar(texto, trocas):
    for velho, novo in trocas:
        assert texto.count(velho) == 1, velho[:80]
        texto = texto.replace(velho, novo)
    return texto


if __name__ == "__main__":
    texto = MAIN.read_text()
    assert "0.150.0 (SOMBRA LETRA D" not in texto
    texto = aplicar(texto, TROCAS)
    texto = aplicar(texto, TROCAS_DESENHO)
    texto = aplicar(texto, TROCAS_LUTA)
    MAIN.write_text(CABECALHO + texto)
    # stubs pros atlas novos (syntax check local)
    for nome in ("nuscas5", "piu5", "alex5", "sombra"):
        (BASE / f"tools/stubs/{nome}_t3x.h").write_text(
            f"/* stub atlas {nome} (0.150.0) p/ syntax "
            f"check */\nstatic const unsigned char "
            f"{nome}_t3x[]={{0}};\nstatic const unsigned "
            f"int {nome}_t3x_size=1;\n")
    print("main.c 0.150.0 Sombra D corpo inteiro")
