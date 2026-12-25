#!/usr/bin/env python3
"""0.142.0 CPU LE O RELOGIO DO MAX DO OPONENTE
(paridade R36S v2.22.0) + ORCAMENTO DE TEXTURA
(logo RGBA8888 sozinho, cenarios RGBA5551).
Edicoes estruturais no main.c. Rodar uma vez
sobre a 0.141.0 (backup em
tools/main-antes-v142-cpu-max-oponente.c.bak)."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"

CABECALHO = """/* 3DS 0.142.0 (CPU LE O RELOGIO DO MAX DO
 * OPONENTE -- paridade R36S v2.22.0; Mushi 6/6
 * segue aguardando a folha dele, desenho novo
 * NAO aplicado sem aprovacao do Guigo).
 * Auditoria: a ameaca (0.130.0/0.136.0) lia o
 * MAX do oponente como binario -- 8 quartos do
 * primeiro ao ultimo frame dos 480f. Medido no
 * backup 0.141.0: cpuAmeaca = 8 com maxTimer
 * 480/180/30, e o MAX proprio respondia com o
 * mesmo bonus ate pra janela de 30f (gastar 50
 * pra responder 0,5s). Agora nivel derivado do
 * estado que ja existe (cpuMaxOponenteNivel):
 * 2 = MAX cheio (>180f, respeito inteiro de
 * sempre, 8 quartos), 1 = expirando (<=180f,
 * ultimos 3s: respeito cai pra metade, 4
 * quartos -- quem tem que forcar e ele). Todos
 * os sitios da ameaca herdam o degrau (neutro/
 * kits/CD/hop/pulo/especial/defesa/perfeita);
 * super+MAX cheio = 12, super+expirando = 8,
 * SDM+expirando = 10. MAX proprio so responde
 * MAX cheio. De longe (dist>190, sem se
 * encurralar nem devolver canto) ela as vezes
 * planta/recua um fio esperando a janela cheia
 * passar -- desespero nao espera, fechamento
 * (chip) e castigo/oki nao passam por aqui.
 * So DECISAO da CPU: escala por dificuldade
 * (facil metade, normal 3/4, dificil/chefao
 * inteiro), tetos/pisos de sempre, nunca
 * sempre; attract espelha os dois lados,
 * treino/PvP nao sorteiam (cpuLado=0). Frame
 * data/dano/caixas/custos/balanceamento/super
 * canonico (70, SDM +35% vida<=25%) intactos,
 * PvP v3 sem campo novo (SNAP_TAM 201; maxTimer
 * ja viajava no snapshot), nenhum PNG novo.
 * ORCAMENTO DE TEXTURA medido de verdade
 * (tools/test_orcamento_textura.py): o limite
 * inferior de atlas potencia de 2 era 27,1MB,
 * mas empacotando os retangulos (skyline/
 * maxrects em bins 1024, encolhendo pra
 * potencia de 2) a estimativa realista passa
 * de 36MB -- acima do heap linear de 32MB do
 * libctru, ou seja atlas do fim da fila ja
 * podiam falhar no aparelho e cair no fallback
 * (sem crash, mas sem o desenho novo). Espaco
 * preparado sem redesenhar sprite aprovado:
 * fundos dividido -- logo sozinho segue
 * RGBA8888 intocado (512x256 = 0,5MB) e os 3
 * cenarios vao pra atlas proprio RGBA5551
 * (mesmos PNGs, 64 cores cada, erro de cor
 * medido <=4/255 por canal, MAE ~2/255; o
 * cenario ja era desenhado com veu escuro e
 * NEAREST). Limite inferior: 27,1 -> 25,6MB
 * (folga de 1,5MB); estimativa empacotada:
 * ~36,6 -> ~32,1MB. Com o atlas do Mushi
 * (+1MB limite inferior) volta a ~26,6MB de
 * limite inferior -- ainda apertado no
 * empacotado, medir no CI/aparelho antes de
 * declarar folga. gfx.zip 450 integro (so o
 * cenarios.t3s novo; nenhum PNG muda de byte),
 * SystemMode 64MB, sem 3D obrigatorio.
 * Sprites aprovados/folhas D (Piu C)/logo e
 * icone Opcao 1/banner/HUD retrato Opcao A/
 * Darkness so garra penultimo + Assombrado
 * chefao/proporcao magrinha/uma skin/sem
 * raposa intactos, pt-BR, KOF nao Smash.
 * Honestidade: nao e 100% nem igual ao video;
 * restam Mushi 6/6 (folha dele pra aprovar),
 * vozes reais, rastreador/espacos, subir em
 * bloco/CI/aparelho real. Testes novos
 * tools/test_cpu_max_oponente.py e
 * tools/test_orcamento_textura.py. Sem
 * devkitARM local o .cia so sai no CI + 3DS
 * real -- ainda nao e a vez do Guigo testar,
 * sem prometer 100% pro domingo, sem upload).
 */

"""

TROCAS = [
    # cabecalho novo no topo
    ("/* 3DS 0.141.0 (PIU 5/6: DESENHO NOVO OPCAO C",
     CABECALHO + "/* 3DS 0.141.0 (PIU 5/6: DESENHO NOVO OPCAO C"),
    ('#define VERSAO_JOGO "0.141.0"',
     '#define VERSAO_JOGO "0.142.0"'),
    # include do atlas de cenarios
    ('#include "fundos_t3x.h"',
     '#include "fundos_t3x.h" /* 0.142.0 so o logo */\n'
     '#include "cenarios_t3x.h" /* 0.142.0 cenarios 5551 */'),
    # sheet global
    ("static C2D_SpriteSheet sheets[N_SELECAO],sheets2[N_SELECAO],fundos,retratos;",
     "static C2D_SpriteSheet sheets[N_SELECAO],sheets2[N_SELECAO],fundos,cenarios,retratos;"),
    # contagens de atlas
    ("#define ATLAS_FUNDOS_N 4 /* logo + 3 cenarios */",
     "#define ATLAS_FUNDOS_N 1 /* 0.142.0 so o logo (8888) */\n"
     "#define ATLAS_CENARIOS_N 3 /* 0.142.0 bar/terror/treino (5551) */"),
    # desenharFundo roteia logo x cenarios
    ("""static void desenharFundo(int idx,float x,float y,float w,float h){
 if(idx<0)idx=0;if(idx>=ATLAS_FUNDOS_N)idx=ATLAS_FUNDOS_N-1;
 if(!imgAtlasOk(fundos,idx,ATLAS_FUNDOS_N))return;
 C2D_Image img=C2D_SpriteSheetGetImage(fundos,idx);""",
     """static void desenharFundo(int idx,float x,float y,float w,float h){
 /* 0.142.0 idx 0 = logo (fundos 8888); 1-3 =
  * cenarios (atlas proprio 5551, idx-1) */
 C2D_SpriteSheet sheet=idx<=0?fundos:cenarios;
 int n=idx<=0?ATLAS_FUNDOS_N:ATLAS_CENARIOS_N;
 int i=idx<=0?0:idx-1;
 if(!imgAtlasOk(sheet,i,n))return;
 C2D_Image img=C2D_SpriteSheetGetImage(sheet,i);"""),
    # desenharCenarioM le dimensoes do atlas de cenarios
    (""" else if(imgAtlasOk(fundos,idx,ATLAS_FUNDOS_N)){
  C2D_Image img=C2D_SpriteSheetGetImage(fundos,idx);""",
     """ else if(imgAtlasOk(cenarios,idx-1,ATLAS_CENARIOS_N)){
  C2D_Image img=C2D_SpriteSheetGetImage(cenarios,idx-1);"""),
    # cpuAmeaca: MAX por nivel do relogio
    ("""/* 0.130.0 CPU LE A AMEACA (paridade R36S v2.11.0)
 * + 0.136.0 ENERGIA POR NIVEL (paridade R36S
 * v2.16.0): ameaca em QUARTOS de nivel -- quase-
 * super do oponente 60-64 = 2, 65-69 = 3 (1
 * contato pro super), super pronto = 4, SDM
 * pronto (super + vida<=25%) = +2, MAX ativo
 * (+15% por 8s) = 8, os dois = 12; derivado do
 * estado, sem campo novo (PvP v3 intacto). */
static int cpuAmeaca(int idx){
 Lutador*o=&lut[1-idx];int a=0;
 if(o->hp<=0)return 0;
 if(o->energia>=SUPER_CUSTO){a+=4;
  if(o->hp*4<=hpMaxLut(1-idx))a+=2;} /* SDM */
 else if(o->energia>=65)a+=3; /* quase-super 2 */
 else if(o->energia>=60)a+=2; /* quase-super 1 */
 if(o->maxTimer>0)a+=8;
 return a;}""",
     """/* 0.142.0 CPU LE O RELOGIO DO MAX DO OPONENTE
 * (paridade R36S v2.22.0): nivel do MAX de quem
 * esta do outro lado -- 2 = cheio (>180f,
 * respeito inteiro), 1 = expirando (<=180f,
 * ultimos 3s: quem tem que forcar e ele);
 * derivado do maxTimer que ja existe, sem
 * campo novo (PvP v3 intacto). Morto = 0. */
static int cpuMaxOponenteNivel(int idx){
 Lutador*o=&lut[1-idx];
 if(o->hp<=0||o->maxTimer<=0)return 0;
 return o->maxTimer>180?2:1;}
/* 0.130.0 CPU LE A AMEACA (paridade R36S v2.11.0)
 * + 0.136.0 ENERGIA POR NIVEL (paridade R36S
 * v2.16.0) + 0.142.0 RELOGIO DO MAX (R36S
 * v2.22.0): ameaca em QUARTOS de nivel -- quase-
 * super do oponente 60-64 = 2, 65-69 = 3 (1
 * contato pro super), super pronto = 4, SDM
 * pronto (super + vida<=25%) = +2, MAX cheio
 * (+15% por 8s) = 8, MAX expirando = 4, os
 * dois (super+MAX cheio) = 12; derivado do
 * estado, sem campo novo (PvP v3 intacto). */
static int cpuAmeaca(int idx){
 Lutador*o=&lut[1-idx];int a=0;
 if(o->hp<=0)return 0;
 if(o->energia>=SUPER_CUSTO){a+=4;
  if(o->hp*4<=hpMaxLut(1-idx))a+=2;} /* SDM */
 else if(o->energia>=65)a+=3; /* quase-super 2 */
 else if(o->energia>=60)a+=2; /* quase-super 1 */
 a+=4*cpuMaxOponenteNivel(idx); /* 0.142.0 */
 return a;}"""),
    # nivel/espera derivados junto da ameaca
    (""" int ameacaCpu=cpuLado?cpuAmeaca(idx):0;
 int ameacaRespeito=(fechamento||o->tonto>0||
  o->guardaQuebrada>0||o->quedaTimer>0)?0:ameacaCpu;""",
     """ int ameacaCpu=cpuLado?cpuAmeaca(idx):0;
 int ameacaRespeito=(fechamento||o->tonto>0||
  o->guardaQuebrada>0||o->quedaTimer>0)?0:ameacaCpu;
 /* 0.142.0 relogio do MAX do oponente: nivel
  * cru (resposta do MAX proprio) + espera de
  * longe contra a janela cheia (so neutro, sem
  * se encurralar/devolver canto; desespero nao
  * espera, fechamento/castigo zeram pelo
  * ameacaRespeito) */
 int maxOpNivel=cpuLado?cpuMaxOponenteNivel(idx):0;
 int esperaMaxOp=(maxOpNivel==2&&ameacaRespeito>0&&
  regime>=0&&canto==0&&fabsf(o->x-l->x)>190)?1:0;"""),
    # MAX proprio so responde MAX cheio
    ("""  /* 0.125.0 segurando nao gasta MAX a toa; desespero
   * chama (teto 80, nunca sempre). 0.130.0 MAX ativo
   * do oponente chama resposta (+4/nivel so do MAX);
   * super pronto sozinho nao (gastar 50 adia o
   * proprio super sem proteger de nada) */
  {int chMaxCpu=cpuRelogioAjusta(chMax[difCpu],regime,
     difCpu,-15,15,80);
   if(o->maxTimer>0)
    chMaxCpu=cpuAmeacaAjusta(chMaxCpu,8,difCpu,4,80) /* 0.136.0 MAX=8 quartos */;""",
     """  /* 0.125.0 segurando nao gasta MAX a toa; desespero
   * chama (teto 80, nunca sempre). 0.130.0 MAX ativo
   * do oponente chama resposta (+4/nivel so do MAX);
   * super pronto sozinho nao (gastar 50 adia o
   * proprio super sem proteger de nada). 0.142.0 so
   * MAX CHEIO chama: responder janela expirando
   * (<=180f) com 50 de energia e gasto puro */
  {int chMaxCpu=cpuRelogioAjusta(chMax[difCpu],regime,
     difCpu,-15,15,80);
   if(maxOpNivel==2)
    chMaxCpu=cpuAmeacaAjusta(chMaxCpu,8,difCpu,4,80) /* 0.136.0 MAX=8 quartos */;"""),
    # espera de longe: avanca menos contra MAX cheio
    ("""     vidaOpDegrau,dif,2,97); /* 0.140.0 fecha de longe */
     /* 0.138.0 vida baixa avanca menos de longe */""",
     """     vidaOpDegrau,dif,2,97); /* 0.140.0 fecha de longe */
    /* 0.142.0 espera a janela cheia do MAX dele
     * passar de longe (planta/recua um fio) */
    if(esperaMaxOp)avancaLonge=cpuAmeacaAjusta(
     avancaLonge,8,dif,-3,97);
     /* 0.138.0 vida baixa avanca menos de longe */"""),
    # espera de longe: recua um fio mais
    ("""     cpuRelogioEscala(4*tonturaCuidado-
      3*tonturaPressao-3*recursoPressao+
      3*placarCuidado-3*placarPressao+
      3*guardaCuidado-3*guardaPressao+
      3*vidaCuidado-3*vidaOpDegrau,dif):0); /* 0.140.0 nao devolve espaco */""",
     """     cpuRelogioEscala(4*tonturaCuidado-
      3*tonturaPressao-3*recursoPressao+
      3*placarCuidado-3*placarPressao+
      3*guardaCuidado-3*guardaPressao+
      3*vidaCuidado-3*vidaOpDegrau+
      6*esperaMaxOp,dif):0); /* 0.140.0 nao devolve espaco; 0.142.0 espera MAX cheio */"""),
    # carga dos atlas de fundos/cenarios
    (" fundos=C2D_SpriteSheetLoadFromMem(fundos_t3x,fundos_t3x_size);",
     " fundos=C2D_SpriteSheetLoadFromMem(fundos_t3x,fundos_t3x_size);\n"
     " /* 0.142.0 cenarios em atlas proprio RGBA5551\n"
     "  * (logo segue 8888 sozinho): folga pro atlas\n"
     "  * do Mushi sem redesenhar sprite aprovado */\n"
     " cenarios=C2D_SpriteSheetLoadFromMem(cenarios_t3x,cenarios_t3x_size);"),
    # filtro NEAREST nos dois
    (""" if(imgAtlasOk(fundos,0,ATLAS_FUNDOS_N))C3D_TexSetFilter(
  C2D_SpriteSheetGetImage(fundos,0).tex,GPU_NEAREST,GPU_NEAREST);""",
     """ if(imgAtlasOk(fundos,0,ATLAS_FUNDOS_N))C3D_TexSetFilter(
  C2D_SpriteSheetGetImage(fundos,0).tex,GPU_NEAREST,GPU_NEAREST);
 if(imgAtlasOk(cenarios,0,ATLAS_CENARIOS_N))C3D_TexSetFilter(
  C2D_SpriteSheetGetImage(cenarios,0).tex,GPU_NEAREST,GPU_NEAREST);"""),
    # free
    (" if(fundos)C2D_SpriteSheetFree(fundos);",
     " if(fundos)C2D_SpriteSheetFree(fundos);\n"
     " if(cenarios)C2D_SpriteSheetFree(cenarios);"),
]

texto = MAIN.read_text()
for antigo, novo in TROCAS:
    n = texto.count(antigo)
    assert n == 1, (n, antigo[:80])
    texto = texto.replace(antigo, novo)
MAIN.write_text(texto)
print("aplicar_v142: OK", len(TROCAS), "trocas")
