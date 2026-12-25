#!/usr/bin/env python3
"""Aplica 0.130.0 CPU LE A AMEACA (paridade R36S
v2.11.0) sobre a 0.129.0. So decisao da CPU: nenhum
frame data/dano/caixa/custo/super canonico muda, PvP
v3 sem campo novo (SNAP_TAM 201), nenhum PNG novo."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
p = BASE / "source/main.c"
s = p.read_text()
orig = s


def troca(velho, novo, n=1):
    global s
    assert s.count(velho) == n, (velho[:70], s.count(velho))
    s = s.replace(velho, novo)


# 1) cabecalho + versao
troca("/* 3DS 0.129.0 (ESTADO DA LUTA NAO VAZA / PAUSA",
      """/* 3DS 0.130.0 (CPU LE A AMEACA -- paridade R36S
 * v2.11.0, auditoria pos-6/6, partes dificeis
 * primeiro; folha D do Batuta 2/6 e poses restantes
 * do Darkness dependem de aprovacao do Guigo).
 * Era a lacuna depois de kit/castigo/oki/relogio-
 * vida/canto/estado: a CPU nunca lia a energia nem
 * o MAX do oponente (o->energia nao aparecia; o->
 * maxTimer so no dano) -- contra super pronto (70,
 * congelada+invulneravel no preparo) ela pulava pra
 * cima, cruzava, corria pra dentro e soltava
 * especial/direcional/unico punivel igual ao neutro;
 * contra MAX ativo (+15% por 8s) trocava de igual
 * pra igual. Ameaca derivada do estado que ja
 * existe (sem campo novo): 1 super pronto, 2 MAX
 * ativo, 3 os dois. Respeito so na DECISAO, escala
 * por dificuldade e teto/piso (nunca sempre, nunca
 * zero): neutro avanca/ataca menos e recua um fio
 * mais (sem devolver o canto), hop/pulo/cruzado/
 * pulo surpresa/corrida de aproximacao e especial/
 * forte/direcional/unico/kit ofensivo descontam
 * (Piu/Alex metade, identidade de avanco; leitura
 * defensiva do kit nao desconta), defesa/projetil
 * e defesa perfeita um fio mais certos, MAX
 * proprio responde MAX ativo (super pronto sozinho
 * nao chama: gastar 50 adia o proprio super sem
 * proteger). Castigo/oki e fechamento (chip)
 * continuam mandando -- ameaca nao salva quem esta
 * tonto/guarda quebrada/caido nem quem esta pra
 * cair; desespero no relogio respeita metade.
 * Frame data/dano/caixas/custos/balanceamento/
 * super canonico (70) intactos, PvP v3 sem campo
 * novo (SNAP_TAM 201, host local), nenhum PNG novo
 * (gfx.zip 397, SystemMode 64MB, RGBA5551, linear
 * ~27MB<32MB), desenho D/HUD retrato Opcao A/logo/
 * banner/icone/magrinho/uma skin/sem raposa/bola
 * roxa/Darkness so garra penultimo + Assombrado
 * chefao intactos. Honestidade: nada de desenho
 * novo -- segue recombinacao fina das poses
 * aprovadas + folha D, nao desenho a mao quadro a
 * quadro padrao KOF 2002, nao e 100% nem igual ao
 * video ainda; restam folha nova do Darkness/
 * Batuta 2/6, vozes reais, rastreador/espacos,
 * subir em bloco/CI/aparelho real. Teste novo
 * tools/test_cpu_ameaca.py. Sem devkitARM local o
 * .cia so sai no CI + 3DS real -- ainda nao e a vez
 * do Guigo testar, sem upload). */
/* 3DS 0.129.0 (ESTADO DA LUTA NAO VAZA / PAUSA""")
troca('#define VERSAO_JOGO "0.129.0"',
      '#define VERSAO_JOGO "0.130.0"')

# 2) helpers depois de cpuCantoAjusta
troca("""static int cpuCantoAjusta(int chance,int canto,
    int dif,int deltaPressao,
    int deltaEncurralada,int teto){
 int delta=canto>0?deltaPressao:
  canto<0?deltaEncurralada:0;
 chance+=cpuRelogioEscala(delta,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}""",
      """static int cpuCantoAjusta(int chance,int canto,
    int dif,int deltaPressao,
    int deltaEncurralada,int teto){
 int delta=canto>0?deltaPressao:
  canto<0?deltaEncurralada:0;
 chance+=cpuRelogioEscala(delta,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
/* 0.130.0 CPU LE A AMEACA (paridade R36S v2.11.0):
 * 1 = super pronto (energia>=70), 2 = MAX ativo
 * (+15% por 8s), 3 = os dois; derivado do estado,
 * sem campo novo (PvP v3 intacto). */
static int cpuAmeaca(int idx){
 Lutador*o=&lut[1-idx];int a=0;
 if(o->hp<=0)return 0;
 if(o->energia>=SUPER_CUSTO)a+=1;
 if(o->maxTimer>0)a+=2;
 return a;}
/* ajusta chance pela ameaca: deltaPorNivel x nivel,
 * mesma escala/teto do relogio/canto */
static int cpuAmeacaAjusta(int chance,int ameaca,
    int dif,int deltaPorNivel,int teto){
 chance+=cpuRelogioEscala(deltaPorNivel*ameaca,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}""")

# 3) ameaca calculada junto de regime/canto
troca(""" int regime=cpuLado?cpuRelogioRegime(idx):0;
 int canto=cpuLado?cpuCantoPressao(idx):0;
 int fechamento=cpuLado&&o->hp>0&&
  o->hp*12<=hpMaxLut(1-idx);""",
      """ int regime=cpuLado?cpuRelogioRegime(idx):0;
 int canto=cpuLado?cpuCantoPressao(idx):0;
 int fechamento=cpuLado&&o->hp>0&&
  o->hp*12<=hpMaxLut(1-idx);
 /* 0.130.0 ameaca do oponente; castigo/oki (tonto/
  * guarda quebrada/caido) e fechamento mandam: o
  * respeito zera e ela cobra/fecha igual a antes */
 int ameacaCpu=cpuLado?cpuAmeaca(idx):0;
 int ameacaRespeito=(fechamento||o->tonto>0||
  o->guardaQuebrada>0||o->quedaTimer>0)?0:ameacaCpu;""")

# 4) MAX proprio responde MAX ativo
troca("""  /* 0.125.0 segurando nao gasta MAX a toa; desespero
   * chama (teto 80, nunca sempre) */
  if(rand()%100<cpuRelogioAjusta(chMax[difCpu],regime,
     difCpu,-15,15,80))
   tentarModoMax(idx);}""",
      """  /* 0.125.0 segurando nao gasta MAX a toa; desespero
   * chama (teto 80, nunca sempre). 0.130.0 MAX ativo
   * do oponente chama resposta (+4/nivel so do MAX);
   * super pronto sozinho nao (gastar 50 adia o
   * proprio super sem proteger de nada) */
  {int chMaxCpu=cpuRelogioAjusta(chMax[difCpu],regime,
     difCpu,-15,15,80);
   if(o->maxTimer>0)
    chMaxCpu=cpuAmeacaAjusta(chMaxCpu,2,difCpu,4,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""")

# 5) CD empurrao desconta contra ameaca (castigo nao)
troca("""   if(rand()%100<cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75))
    iniciarEmpurraoCD(idx);}}""",
      """   if(rand()%100<cpuAmeacaAjusta(cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75),
    ameacaRespeito,difCpu,-3,75)) /* 0.130.0 CD
    * startup 14 colado nao entra de graca */
    iniciarEmpurraoCD(idx);}}""")

# 6) kits ofensivos descontam; leitura defensiva nao
troca("""   static const int chDarknessKit[3]={12,32,55};
   l->iaDarknessEspera=270+rand()%181;
   if(rand()%100<chDarknessKit[chefaoAtivo?2:optDificuldade]){""",
      """   static const int chDarknessKit[3]={12,32,55};
   l->iaDarknessEspera=270+rand()%181;
   /* 0.130.0 passo (1) e defesa, nao desconta;
    * teleporte/garra/treva descontam da ameaca */
   if(rand()%100<(leituraD>=2?cpuAmeacaAjusta(
     chDarknessKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chDarknessKit[difCpu])){""")
troca("""   static const int chBatutaKit[3]={12,32,55};
   l->iaBatutaEspera=270+rand()%181;
   if(rand()%100<chBatutaKit[chefaoAtivo?2:optDificuldade]){""",
      """   static const int chBatutaKit[3]={12,32,55};
   l->iaBatutaEspera=270+rand()%181;
   /* 0.130.0 guarda/prensa (1/2) sao resposta, nao
    * descontam; agarrao/punho forte descontam */
   if(rand()%100<(leitura>=3?cpuAmeacaAjusta(
     chBatutaKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chBatutaKit[difCpu])){""")
troca("""   static const int chNuscasKit[3]={12,32,55};
   l->iaNuscasEspera=270+rand()%181;
   if(rand()%100<chNuscasKit[chefaoAtivo?2:optDificuldade]){""",
      """   static const int chNuscasKit[3]={12,32,55};
   l->iaNuscasEspera=270+rand()%181;
   /* 0.130.0 recuo (1) e defesa, nao desconta;
    * giro/agarrao/chute giratorio descontam */
   if(rand()%100<(leituraN>=2?cpuAmeacaAjusta(
     chNuscasKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chNuscasKit[difCpu])){""")
troca("""   if(rand()%100<((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu])){""",
      """   /* 0.130.0 recuo (1) nao desconta; sumico/costas/
    * avanco descontam metade (identidade de avanco) */
   if(rand()%100<cpuAmeacaAjusta(
    ((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu]),
    leituraA>=2?ameacaRespeito:0,difCpu,-2,70)){""")
troca("""   static const int chPiuKit[3]={12,32,55};
   l->iaPiuEspera=270+rand()%181;
   if(rand()%100<chPiuKit[chefaoAtivo?2:optDificuldade]){""",
      """   static const int chPiuKit[3]={12,32,55};
   l->iaPiuEspera=270+rand()%181;
   /* 0.130.0 trompete/rima (2/4) nao descontam;
    * nota/pandeiro descontam metade (jogo dele) */
   if(rand()%100<((leituraP==1||leituraP==3)?
     cpuAmeacaAjusta(chPiuKit[difCpu],ameacaRespeito,
      difCpu,-2,70):chPiuKit[difCpu])){""")
troca("""   if(rand()%100<((leituraM==2||leituraM==3)?
    cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,
     -16,0,70):chMushiKit[difCpu])){""",
      """   /* 0.130.0 postura (1) nao desconta; agarrao/
    * arremesso/tremor descontam da ameaca */
   if(rand()%100<cpuAmeacaAjusta(
    ((leituraM==2||leituraM==3)?
    cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,
     -16,0,70):chMushiKit[difCpu]),
    leituraM>=2?ameacaRespeito:0,difCpu,-4,70)){""")

# 7) defesa/projetil + defesa perfeita mais certos
troca("""    /* 0.125.0 defesa/projetil um fio mais certos
     * segurando; punicao (acao 3) e castigo e continua */
    if(ameaca&&(acao==2||acao==4))
     chance=cpuRelogioAjusta(chance,regime,dif,5,-3,88);""",
      """    /* 0.125.0 defesa/projetil um fio mais certos
     * segurando; punicao (acao 3) e castigo e continua.
     * 0.130.0 contra super pronto/MAX ativo a postura
     * acerta um fio mais (+3/nivel, teto 88) */
    if(ameaca&&(acao==2||acao==4))
     chance=cpuAmeacaAjusta(
      cpuRelogioAjusta(chance,regime,dif,5,-3,88),
      ameacaCpu,dif,3,88);""")
troca("""        if(l->iaAntiAereo!=3&&rand()%100<
         chPerfeita[dif]+(l->guarda<30?20:0)){""",
      """        if(l->iaAntiAereo!=3&&rand()%100<
         chPerfeita[dif]+(l->guarda<30?20:0)+
         cpuRelogioEscala(2*ameacaCpu,dif)){ /* 0.130.0 */""")

# 8) neutro: avanca/ataca menos, recua mais (sem
# devolver o canto); desespero respeita metade
troca("""    int avancaLonge=cpuCantoAjusta(
     cpuRelogioAjusta(pressao?96:90,
      regime,dif,-18,6,97),canto,dif,4,2,97);
    int recuaLonge=canto>0?0:(regime>0&&
     l->x>70&&l->x<TOP_W-70?
     cpuRelogioEscala(10*regime,dif):0);
    int avancaMedia=cpuCantoAjusta(
     cpuRelogioAjusta(pressao?90:78,
      regime,dif,-14,10,95),canto,dif,6,4,96);
    int recuaMedia=cpuCantoAjusta(
     cpuRelogioAjusta(pressao?6:10,
      regime,dif,8,-6,24),canto,dif,-6,-4,24);
    int atacaPerto=cpuCantoAjusta(
     cpuRelogioAjusta(pressao?86:70,
      regime,dif,-16,12,92),canto,dif,8,4,94);
    int recuaPerto=cpuCantoAjusta(
     cpuRelogioAjusta(pressao?8:14,
      regime,dif,8,-8,26),canto,dif,-10,-6,26);""",
      """    /* 0.130.0 ameaca sobre relogio/canto: avanca/
     * ataca menos (Piu metade de perto), recua um
     * fio mais sem devolver o canto; desespero
     * respeita metade (delta menor) */
    int avancaLonge=cpuAmeacaAjusta(cpuCantoAjusta(
     cpuRelogioAjusta(pressao?96:90,
      regime,dif,-18,6,97),canto,dif,4,2,97),
     ameacaRespeito,dif,regime<0?-1:-2,97);
    int recuaLonge=canto>0?0:(l->x>70&&
     l->x<TOP_W-70?(regime>0?
     cpuRelogioEscala(10*regime,dif):0)+
     cpuRelogioEscala(4*ameacaRespeito,dif):0);
    if(recuaLonge>18)recuaLonge=18;
    int avancaMedia=cpuAmeacaAjusta(cpuCantoAjusta(
     cpuRelogioAjusta(pressao?90:78,
      regime,dif,-14,10,95),canto,dif,6,4,96),
     ameacaRespeito,dif,regime<0?-1:-3,96);
    int recuaMedia=cpuAmeacaAjusta(cpuCantoAjusta(
     cpuRelogioAjusta(pressao?6:10,
      regime,dif,8,-6,24),canto,dif,-6,-4,24),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,24);
    int atacaPerto=cpuAmeacaAjusta(cpuCantoAjusta(
     cpuRelogioAjusta(pressao?86:70,
      regime,dif,-16,12,92),canto,dif,8,4,94),
     ameacaRespeito,dif,
     regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94);
    int recuaPerto=cpuAmeacaAjusta(cpuCantoAjusta(
     cpuRelogioAjusta(pressao?8:14,
      regime,dif,8,-8,26),canto,dif,-10,-6,26),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,26);""")

# 9) hop/pulo de aproximacao descontam
troca("""    if(dist>105&&dist<215&&r<cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50)){""",
      """    if(dist>105&&dist<215&&r<cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50),
       ameacaRespeito,dif,-4,50)){ /* 0.130.0 hop
       * pra cima de super pronto e presente */""")
troca("""    else if(dist>=215&&r<cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?6:14,
        regime,dif,-6,10,30),canto,dif,-6,6,36)){""",
      """    else if(dist>=215&&r<cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?6:14,
        regime,dif,-6,10,30),canto,dif,-6,6,36),
       ameacaRespeito,dif,-4,36)){ /* 0.130.0 idem */""")

# 10) especial generico + forte descontam
troca("""    if(!cima&&r<((l->quem==4||l->quem==5)?
       cpuCantoAjusta(cpuRelogioAjusta(
        (l->quem==5?42:32)+(pressao?18:0),regime,dif,
        -10,12,72),canto,dif,-16,
        l->quem==5?10:0,72):
       cpuRelogioAjusta(
        (l->quem==5?42:32)+(pressao?18:0),regime,dif,
        l->quem==1?8:-10,12,72))&&""",
      """    if(!cima&&r<cpuAmeacaAjusta(
       ((l->quem==4||l->quem==5)?
       cpuCantoAjusta(cpuRelogioAjusta(
        (l->quem==5?42:32)+(pressao?18:0),regime,dif,
        -10,12,72),canto,dif,-16,
        l->quem==5?10:0,72):
       cpuRelogioAjusta(
        (l->quem==5?42:32)+(pressao?18:0),regime,dif,
        l->quem==1?8:-10,12,72)),
       ameacaRespeito,dif,
       (l->quem==3||l->quem==5)?-2:-4,72)&&
       /* 0.130.0 especial que erra/defende vira super
        * na volta; Piu/Alex metade */""")
troca("""     int forteCpu=l->energia>=50&&rand()%100<
      cpuRelogioAjusta(35,regime,dif,-18,20,70)+
      (fechamento?10:0)&&""",
      """     int forteCpu=l->energia>=50&&rand()%100<
      cpuAmeacaAjusta(
       cpuRelogioAjusta(35,regime,dif,-18,20,70),
       ameacaRespeito,dif,-4,70)+
      (fechamento?10:0)&& /* 0.130.0 forte idem */""")

# 11) unico/direcional genericos: fatia encolhe
troca("r<92-(canto>0?cpuRelogioEscala(6,dif):0)&&",
      "r<92-(canto>0?cpuRelogioEscala(6,dif):0)-\n       cpuRelogioEscala(2*ameacaRespeito,dif)&&")
troca("r<82-(canto>0?cpuRelogioEscala(6,dif):0)&&",
      "r<82-(canto>0?cpuRelogioEscala(6,dif):0)-\n       cpuRelogioEscala(2*ameacaRespeito,dif)&&")
troca("""    if(l->quem==1&&dist<58&&r>=70&&r<80&&""",
      """    if(l->quem==1&&dist<58&&r>=70&&
       r<80-cpuRelogioEscala(2*ameacaRespeito,dif)&&""")
troca("r<77-(canto>0?cpuRelogioEscala(4,dif):0)&&",
      "r<77-(canto>0?cpuRelogioEscala(4,dif):0)-\n       cpuRelogioEscala(2*ameacaRespeito,dif)&&")
troca("""    if(l->quem==2&&l->energia>=20&&dist<72&&r>=70&&r<78&&""",
      """    if(l->quem==2&&l->energia>=20&&dist<72&&r>=70&&
       r<78-cpuRelogioEscala(2*ameacaRespeito,dif)&&""")
troca("""    if(l->energia>=20&&
       (r>=76||(canto<0&&l->quem==5&&
        r>=76-cpuRelogioEscala(4,dif)))&&r<90&&""",
      """    if(l->energia>=20&&
       (r>=76||(canto<0&&l->quem==5&&
        r>=76-cpuRelogioEscala(4,dif)))&&
       r<90-cpuRelogioEscala(2*ameacaRespeito,dif)&&
       /* 0.130.0 direcional punivel encolhe */""")

# 12) cruzado/pulo surpresa/corrida
troca("""    {int limiarCruzado=(dif==0?90:dif==1?82:70)+
      cpuRelogioEscala(8*regime,dif)+
      (canto>0?cpuRelogioEscala(16,dif):
       canto<0?-cpuRelogioEscala(6,dif):0);""",
      """    {int limiarCruzado=(dif==0?90:dif==1?82:70)+
      cpuRelogioEscala(8*regime,dif)+
      (canto>0?cpuRelogioEscala(16,dif):
       canto<0?-cpuRelogioEscala(6,dif):0)+
      cpuRelogioEscala(4*ameacaRespeito,dif);
      /* 0.130.0 cruzar por cima de super pronto
       * tambem encolhe (fatia minima segue) */""")
troca("""    if(r>=96+(regime>0?cpuRelogioEscala(regime,dif):0)+
       (canto>0?cpuRelogioEscala(2,dif):
        canto<0?-cpuRelogioEscala(4,dif):0)&&
       !dirTras&&!cima){""",
      """    if(r>=96+(regime>0?cpuRelogioEscala(regime,dif):0)+
       (canto>0?cpuRelogioEscala(2,dif):
        canto<0?-cpuRelogioEscala(4,dif):0)+
       cpuRelogioEscala(ameacaRespeito,dif)&&
       !dirTras&&!cima){ /* 0.130.0 surpresa idem */""")
troca("""    l->correndo=(l->iaAcao==1&&
     (dist>(dif==0?130:dif==1?85:70)+
       cpuRelogioEscala(15*regime,dif)-
       (canto>0?cpuRelogioEscala(18,dif):
        canto<0?cpuRelogioEscala(14,dif):0)||
      (l->correndo&&dist>42)));""",
      """    l->correndo=(l->iaAcao==1&&
     (dist>(dif==0?130:dif==1?85:70)+
       cpuRelogioEscala(15*regime,dif)-
       (canto>0?cpuRelogioEscala(18,dif):
        canto<0?cpuRelogioEscala(14,dif):0)+
       (canto==0?cpuRelogioEscala(
        8*ameacaRespeito,dif):0)||
      (l->correndo&&dist>42))); /* 0.130.0 nao corre
       * pra dentro da ameaca; no canto fechar/sair
       * continua mandando */""")

assert s != orig
p.write_text(s)
print("0.130.0 aplicado:", len(orig), "->", len(s))
