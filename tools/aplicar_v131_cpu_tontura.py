#!/usr/bin/env python3
"""Aplica 0.131.0 CPU LE A TONTURA (paridade R36S
v2.12.0) sobre a 0.130.0. So decisao da CPU: nenhum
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
troca("/* 3DS 0.130.0 (CPU LE A AMEACA -- paridade R36S",
      """/* 3DS 0.131.0 (CPU LE A TONTURA -- paridade R36S
 * v2.12.0, auditoria pos-6/6, partes dificeis
 * primeiro; folha D do Batuta 2/6 e poses restantes
 * do Darkness dependem de aprovacao do Guigo).
 * Era a lacuna depois de kit/castigo/oki/relogio-
 * vida/canto/estado/ameaca: a CPU nunca lia o
 * medidor de tontura (l->tontura/o->tontura so na
 * mecanica/HUD) -- com o oponente a 85% do limiar
 * ela recuava/provocava igual ao neutro e perdia a
 * janela (o medidor decai apos 150f sem acerto
 * limpo), e quase tonta ela pulava pra cima e
 * soltava especial punivel igual ao neutro, um
 * acerto limpo de ficar 132f vulneravel. Nivel
 * derivado do estado que ja existe (sem campo
 * novo): 1 >=65% do limiar, 2 >=85% (limiar por
 * lutador +25/vez, trava/morto/tonto = 0). So na
 * DECISAO, escala por dificuldade e teto/piso
 * (nunca sempre, nunca zero): oponente quase tonto
 * chama pressao (avanca/ataca/hop/especial/forte/
 * unico que enche/direcional/cruzado/corrida/kit
 * que enche/super/MAX/CD sobem; recuo/provocacao
 * caem; agarrao/teleporte nao enchem e nao sobem),
 * ela quase tonta se cuida (avanca/ataca/hop/
 * especial/forte/unico/direcional/kit ofensivo
 * descontam, Piu/Alex metade; recua/defende/
 * defesa perfeita/cancela defesa/esquiva/escape
 * de guarda baixa e kit defensivo sobem).
 * Castigo/oki (tonto/guarda quebrada/caido) e
 * fechamento (vida de chip) continuam mandando:
 * pressao e cuidado zeram e ela cobra/fecha igual
 * a antes. Frame data/dano/caixas/custos/
 * balanceamento/super canonico (70) intactos, PvP
 * v3 sem campo novo (SNAP_TAM 201, host local),
 * nenhum PNG novo (gfx.zip 397, SystemMode 64MB,
 * RGBA5551, linear ~27MB<32MB), desenho D/HUD
 * retrato Opcao A/logo/banner/icone/magrinho/uma
 * skin/sem raposa/bola roxa/Darkness so garra
 * penultimo + Assombrado chefao intactos.
 * Honestidade: nada de desenho novo -- segue
 * recombinacao fina das poses aprovadas + folha D,
 * nao desenho a mao quadro a quadro padrao KOF
 * 2002, nao e 100% nem igual ao video ainda;
 * restam folha nova do Darkness/Batuta 2/6, vozes
 * reais, rastreador/espacos, subir em bloco/CI/
 * aparelho real. Teste novo
 * tools/test_cpu_tontura.py. Sem devkitARM local o
 * .cia so sai no CI + 3DS real -- ainda nao e a vez
 * do Guigo testar, sem upload). */
/* 3DS 0.130.0 (CPU LE A AMEACA -- paridade R36S""")
troca('#define VERSAO_JOGO "0.130.0"',
      '#define VERSAO_JOGO "0.131.0"')

# 2) helpers depois de cpuAmeacaAjusta
troca("""static int cpuAmeacaAjusta(int chance,int ameaca,
    int dif,int deltaPorNivel,int teto){
 chance+=cpuRelogioEscala(deltaPorNivel*ameaca,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}""",
      """static int cpuAmeacaAjusta(int chance,int ameaca,
    int dif,int deltaPorNivel,int teto){
 chance+=cpuRelogioEscala(deltaPorNivel*ameaca,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
/* 0.131.0 CPU LE A TONTURA (paridade R36S v2.12.0):
 * nivel do medidor de quem esta em idx -- 1 a partir
 * de 65% do limiar, 2 a partir de 85%; derivado do
 * estado (limiarTontura ja conta +25 por vez no
 * round), sem campo novo (PvP v3 intacto). Morto,
 * ja tonto ou com a trava anti re-tontura = 0: nao
 * ha janela pra cobrar nem risco novo pra temer. */
static int cpuTonturaNivel(int idx){
 Lutador*l=&lut[idx];int lim;
 if(l->hp<=0||l->tonto>0||l->tonturaTrava)return 0;
 lim=limiarTontura(idx);
 if(lim<=0)return 0;
 if(l->tontura*100>=lim*85)return 2;
 if(l->tontura*100>=lim*65)return 1;
 return 0;}
/* ajusta chance pela tontura: deltaPressao x nivel do
 * oponente + deltaCuidado x nivel dela, mesma
 * escala/teto do relogio/canto/ameaca */
static int cpuTonturaAjusta(int chance,int pressao,
    int cuidado,int dif,int deltaPressao,
    int deltaCuidado,int teto){
 chance+=cpuRelogioEscala(deltaPressao*pressao+
  deltaCuidado*cuidado,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}""")

# 3) niveis calculados junto de regime/canto/ameaca
troca(""" int ameacaCpu=cpuLado?cpuAmeaca(idx):0;
 int ameacaRespeito=(fechamento||o->tonto>0||
  o->guardaQuebrada>0||o->quedaTimer>0)?0:ameacaCpu;""",
      """ int ameacaCpu=cpuLado?cpuAmeaca(idx):0;
 int ameacaRespeito=(fechamento||o->tonto>0||
  o->guardaQuebrada>0||o->quedaTimer>0)?0:ameacaCpu;
 /* 0.131.0 tontura: pressao = oponente quase tonto,
  * cuidado = ela quase tonta. Castigo/oki (tonto/
  * guarda quebrada/caido) e fechamento (chip)
  * mandam: os dois zeram e ela cobra/fecha igual */
 int tonturaPressao=cpuLado?cpuTonturaNivel(1-idx):0;
 int tonturaCuidado=cpuLado?cpuTonturaNivel(idx):0;
 if(fechamento||o->tonto>0||o->guardaQuebrada>0||
    o->quedaTimer>0)
  tonturaPressao=tonturaCuidado=0;""")

# 4) MAX: pressao chama (+15% enche mais), cuidado nao
troca("""   if(o->maxTimer>0)
    chMaxCpu=cpuAmeacaAjusta(chMaxCpu,2,difCpu,4,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""",
      """   if(o->maxTimer>0)
    chMaxCpu=cpuAmeacaAjusta(chMaxCpu,2,difCpu,4,80);
   /* 0.131.0 oponente quase tonto: MAX (+15% de
    * dano) enche o medidor mais rapido; ela quase
    * tonta: MAX nao protege, nao gasta a toa */
   chMaxCpu=cpuTonturaAjusta(chMaxCpu,tonturaPressao,
    tonturaCuidado,difCpu,3,-2,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""")

# 5) cancela defesa: quase tonta escapa da pressao mais
troca("""  if(rand()%100<(l->guarda<30?chCancelaBaixa:chCancela)
     [chefaoAtivo?2:optDificuldade])
   tentarCancelaDefesa(idx);}""",
      """  /* 0.131.0 quase tonta, o proximo acerto limpo
   * derruba ela por 132f: cancela um fio mais */
  if(rand()%100<cpuTonturaAjusta(
     (l->guarda<30?chCancelaBaixa:chCancela)
     [chefaoAtivo?2:optDificuldade],
     0,tonturaCuidado,difCpu,0,3,85))
   tentarCancelaDefesa(idx);}""")

# 6) CD empurrao: pressao chama, cuidado desconta
troca("""   if(rand()%100<cpuAmeacaAjusta(cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75),
    ameacaRespeito,difCpu,-3,75)) /* 0.130.0 CD
    * startup 14 colado nao entra de graca */""",
      """   if(rand()%100<cpuTonturaAjusta(cpuAmeacaAjusta(
    cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75),
    ameacaRespeito,difCpu,-3,75),
    tonturaPressao,tonturaCuidado,difCpu,3,-3,75))
    /* 0.130.0 CD startup 14 colado nao entra de
     * graca; 0.131.0 acerto limpo enche a tontura */""")

# 7) super neutro + cancel: pressao chama, cuidado nao
troca("""   if(fechamento){chSup+=10;if(chSup>72)chSup=72;}
   if(rand()%100<chSup)iniciarSuper(idx);}}""",
      """   if(fechamento){chSup+=10;if(chSup>72)chSup=72;}
   /* 0.131.0 super limpo em quem esta quase tonto
    * fecha a janela; quase tonta, whiff e presente */
   chSup=cpuTonturaAjusta(chSup,tonturaPressao,
    tonturaCuidado,difCpu,4,-2,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""")
troca("""     if(rand()%100<((canto>0&&(l->quem==4||
        l->quem==5)&&o->tonto==0&&
        o->guardaQuebrada==0)?
       cpuCantoAjusta(chSuperCancel[dif],canto,dif,
        -14,0,62):chSuperCancel[dif]))
      iniciarSuper(idx);}""",
      """     if(rand()%100<cpuTonturaAjusta(
        ((canto>0&&(l->quem==4||
        l->quem==5)&&o->tonto==0&&
        o->guardaQuebrada==0)?
       cpuCantoAjusta(chSuperCancel[dif],canto,dif,
        -14,0,62):chSuperCancel[dif]),
        tonturaPressao,tonturaCuidado,dif,4,-2,72))
      iniciarSuper(idx); /* 0.131.0 idem no cancel */}""")

# 8) kits: pressao so na leitura que enche o medidor
# (agarrao/teleporte nao enchem); cuidado desconta a
# ofensiva e chama a defensiva
troca("""   /* 0.130.0 passo (1) e defesa, nao desconta;
    * teleporte/garra/treva descontam da ameaca */
   if(rand()%100<(leituraD>=2?cpuAmeacaAjusta(
     chDarknessKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chDarknessKit[difCpu])){""",
      """   /* 0.130.0 passo (1) e defesa, nao desconta;
    * teleporte/garra/treva descontam da ameaca.
    * 0.131.0 garra/treva (3/4) enchem a tontura;
    * passo sobe com o cuidado, resto desconta */
   if(rand()%100<cpuTonturaAjusta(
     (leituraD>=2?cpuAmeacaAjusta(
     chDarknessKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chDarknessKit[difCpu]),
     leituraD>=3?tonturaPressao:0,tonturaCuidado,
     difCpu,4,leituraD==1?3:-4,70)){""")
troca("""   /* 0.130.0 guarda/prensa (1/2) sao resposta, nao
    * descontam; agarrao/punho forte descontam */
   if(rand()%100<(leitura>=3?cpuAmeacaAjusta(
     chBatutaKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chBatutaKit[difCpu])){""",
      """   /* 0.130.0 guarda/prensa (1/2) sao resposta, nao
    * descontam; agarrao/punho forte descontam.
    * 0.131.0 prensa/punho (2/4) enchem; agarrao (3)
    * nao enche; guarda sobe com o cuidado */
   if(rand()%100<cpuTonturaAjusta(
     (leitura>=3?cpuAmeacaAjusta(
     chBatutaKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chBatutaKit[difCpu]),
     (leitura==2||leitura==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leitura==1?3:-4,70)){""")
troca("""   /* 0.130.0 recuo (1) e defesa, nao desconta;
    * giro/agarrao/chute giratorio descontam */
   if(rand()%100<(leituraN>=2?cpuAmeacaAjusta(
     chNuscasKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chNuscasKit[difCpu])){""",
      """   /* 0.130.0 recuo (1) e defesa, nao desconta;
    * giro/agarrao/chute giratorio descontam.
    * 0.131.0 giro/chute (2/4) enchem; agarrao (3)
    * nao; recuo sobe com o cuidado */
   if(rand()%100<cpuTonturaAjusta(
     (leituraN>=2?cpuAmeacaAjusta(
     chNuscasKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chNuscasKit[difCpu]),
     (leituraN==2||leituraN==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leituraN==1?3:-4,70)){""")
troca("""   /* 0.130.0 recuo (1) nao desconta; sumico/costas/
    * avanco descontam metade (identidade de avanco) */
   if(rand()%100<cpuAmeacaAjusta(
    ((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu]),
    leituraA>=2?ameacaRespeito:0,difCpu,-2,70)){""",
      """   /* 0.130.0 recuo (1) nao desconta; sumico/costas/
    * avanco descontam metade (identidade de avanco).
    * 0.131.0 costas/avanco (3/4) enchem metade;
    * recuo sobe com o cuidado */
   if(rand()%100<cpuTonturaAjusta(cpuAmeacaAjusta(
    ((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu]),
    leituraA>=2?ameacaRespeito:0,difCpu,-2,70),
    leituraA>=3?tonturaPressao:0,tonturaCuidado,
    difCpu,2,leituraA==1?3:-2,70)){""")
troca("""   /* 0.130.0 trompete/rima (2/4) nao descontam;
    * nota/pandeiro descontam metade (jogo dele) */
   if(rand()%100<((leituraP==1||leituraP==3)?
     cpuAmeacaAjusta(chPiuKit[difCpu],ameacaRespeito,
      difCpu,-2,70):chPiuKit[difCpu])){""",
      """   /* 0.130.0 trompete/rima (2/4) nao descontam;
    * nota/pandeiro descontam metade (jogo dele).
    * 0.131.0 nota/pandeiro enchem metade;
    * trompete/rima sobem com o cuidado */
   if(rand()%100<cpuTonturaAjusta(
     ((leituraP==1||leituraP==3)?
     cpuAmeacaAjusta(chPiuKit[difCpu],ameacaRespeito,
      difCpu,-2,70):chPiuKit[difCpu]),
     (leituraP==1||leituraP==3)?tonturaPressao:0,
     tonturaCuidado,difCpu,2,
     (leituraP==1||leituraP==3)?-2:3,70)){""")
troca("""   /* 0.130.0 postura (1) nao desconta; agarrao/
    * arremesso/tremor descontam da ameaca */
   if(rand()%100<cpuAmeacaAjusta(
    ((leituraM==2||leituraM==3)?
    cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,
     -16,0,70):chMushiKit[difCpu]),
    leituraM>=2?ameacaRespeito:0,difCpu,-4,70)){""",
      """   /* 0.130.0 postura (1) nao desconta; agarrao/
    * arremesso/tremor descontam da ameaca.
    * 0.131.0 so o tremor (4) enche; agarrao/
    * arremesso nao; postura sobe com o cuidado */
   if(rand()%100<cpuTonturaAjusta(cpuAmeacaAjusta(
    ((leituraM==2||leituraM==3)?
    cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,
     -16,0,70):chMushiKit[difCpu]),
    leituraM>=2?ameacaRespeito:0,difCpu,-4,70),
    leituraM==4?tonturaPressao:0,tonturaCuidado,
    difCpu,4,leituraM==1?3:-4,70)){""")

# 9) esquiva rolando: quase tonta escapa mais
troca("""    if(cantoE||projE){l->iaEsquivaEspera=210;
     if(rand()%100<(chefaoAtivo?65:dif==2?55:dif==1?30:10)&&""",
      """    if(cantoE||projE){l->iaEsquivaEspera=210;
     /* 0.131.0 quase tonta rola pra fora mais */
     if(rand()%100<(chefaoAtivo?65:dif==2?55:dif==1?30:10)+
        cpuRelogioEscala(6*tonturaCuidado,dif)&&""")

# 10) anti-aereo/defesa/projetil/defesa perfeita
troca("""      int chAa=cpuRelogioAjusta(chAA[dif],regime,dif,
       7,-5,88);""",
      """      /* 0.131.0 anti-aereo limpo enche a tontura
       * dele; quase tonta, whiff vira presente */
      int chAa=cpuTonturaAjusta(
       cpuRelogioAjusta(chAA[dif],regime,dif,7,-5,88),
       tonturaPressao,tonturaCuidado,dif,3,-2,88);""")
troca("""    if(ameaca&&(acao==2||acao==4))
     chance=cpuAmeacaAjusta(
      cpuRelogioAjusta(chance,regime,dif,5,-3,88),
      ameacaCpu,dif,3,88);""",
      """    if(ameaca&&(acao==2||acao==4))
     /* 0.131.0 quase tonta defende um fio mais
      * certo (punicao acao 3 continua castigo) */
     chance=cpuTonturaAjusta(cpuAmeacaAjusta(
      cpuRelogioAjusta(chance,regime,dif,5,-3,88),
      ameacaCpu,dif,3,88),
      0,tonturaCuidado,dif,0,3,88);""")
troca("""         chPerfeita[dif]+(l->guarda<30?20:0)+
         cpuRelogioEscala(2*ameacaCpu,dif)){ /* 0.130.0 */""",
      """         chPerfeita[dif]+(l->guarda<30?20:0)+
         cpuRelogioEscala(2*ameacaCpu,dif)+
         cpuRelogioEscala(2*tonturaCuidado,dif)){
         /* 0.130.0 ameaca; 0.131.0 quase tonta idem */""")

# 11) neutro: pressao avanca/ataca, cuidado recua
troca("""    /* 0.130.0 ameaca sobre relogio/canto: avanca/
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
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,26);""",
      """    /* 0.130.0 ameaca sobre relogio/canto: avanca/
     * ataca menos (Piu metade de perto), recua um
     * fio mais sem devolver o canto; desespero
     * respeita metade (delta menor). 0.131.0
     * tontura por cima: pressao avanca/ataca mais
     * e recua menos (janela nao espera), cuidado
     * avanca/ataca menos e recua mais sem devolver
     * o canto (Piu metade de perto) */
    int avancaLonge=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?96:90,
      regime,dif,-18,6,97),canto,dif,4,2,97),
     ameacaRespeito,dif,regime<0?-1:-2,97),
     tonturaPressao,tonturaCuidado,dif,2,-2,97);
    int recuaLonge=canto>0?0:(l->x>70&&
     l->x<TOP_W-70?(regime>0?
     cpuRelogioEscala(10*regime,dif):0)+
     cpuRelogioEscala(4*ameacaRespeito,dif)+
     cpuRelogioEscala(4*tonturaCuidado-
      3*tonturaPressao,dif):0);
    if(recuaLonge>18)recuaLonge=18;
    if(recuaLonge<0)recuaLonge=0;
    int avancaMedia=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?90:78,
      regime,dif,-14,10,95),canto,dif,6,4,96),
     ameacaRespeito,dif,regime<0?-1:-3,96),
     tonturaPressao,tonturaCuidado,dif,3,-3,96);
    int recuaMedia=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?6:10,
      regime,dif,8,-6,24),canto,dif,-6,-4,24),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,24),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -3,5,24);
    int atacaPerto=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?86:70,
      regime,dif,-16,12,92),canto,dif,8,4,94),
     ameacaRespeito,dif,
     regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94),
     tonturaPressao,tonturaCuidado,dif,
     l->quem==3?2:4,l->quem==3?-2:-4,94);
    int recuaPerto=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?8:14,
      regime,dif,8,-8,26),canto,dif,-10,-6,26),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,26),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -4,5,26);""")

# 12) escape de guarda baixa: cuidado chama
troca("""    if(l->guarda<30&&dist<75&&o->atkTimer==0&&l->iaAcao!=3&&
       rand()%100<(dif==0?18:dif==1?32:48)){""",
      """    if(l->guarda<30&&dist<75&&o->atkTimer==0&&l->iaAcao!=3&&
       rand()%100<(dif==0?18:dif==1?32:48)+
        cpuRelogioEscala(8*tonturaCuidado,dif)){
        /* 0.131.0 guarda baixa + quase tonta: sai */""")

# 13) hop/pulo/especial/forte
troca("""    if(dist>105&&dist<215&&r<cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50),
       ameacaRespeito,dif,-4,50)){ /* 0.130.0 hop
       * pra cima de super pronto e presente */""",
      """    if(dist>105&&dist<215&&r<cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50),
       ameacaRespeito,dif,-4,50),
       tonturaPressao,tonturaCuidado,dif,2,-4,50)){
       /* 0.130.0 hop pra cima de super pronto e
        * presente; 0.131.0 pressao entra, cuidado nao */""")
troca("""    else if(dist>=215&&r<cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?6:14,
        regime,dif,-6,10,30),canto,dif,-6,6,36),
       ameacaRespeito,dif,-4,36)){ /* 0.130.0 idem */""",
      """    else if(dist>=215&&r<cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?6:14,
        regime,dif,-6,10,30),canto,dif,-6,6,36),
       ameacaRespeito,dif,-4,36),
       tonturaPressao,tonturaCuidado,dif,2,-4,36)){
       /* 0.130.0/0.131.0 idem */""")
troca("""    if(!cima&&r<cpuAmeacaAjusta(
       ((l->quem==4||l->quem==5)?""",
      """    if(!cima&&r<cpuTonturaAjusta(cpuAmeacaAjusta(
       ((l->quem==4||l->quem==5)?""")
troca("""       ameacaRespeito,dif,
       (l->quem==3||l->quem==5)?-2:-4,72)&&
       /* 0.130.0 especial que erra/defende vira super
        * na volta; Piu/Alex metade */""",
      """       ameacaRespeito,dif,
       (l->quem==3||l->quem==5)?-2:-4,72),
       tonturaPressao,tonturaCuidado,dif,
       (l->quem==3||l->quem==5)?2:3,
       (l->quem==3||l->quem==5)?-2:-4,72)&&
       /* 0.130.0 especial que erra/defende vira super
        * na volta; Piu/Alex metade. 0.131.0 projetil
        * limpo enche a tontura; cuidado desconta */""")
troca("""     int forteCpu=l->energia>=50&&rand()%100<
      cpuAmeacaAjusta(
       cpuRelogioAjusta(35,regime,dif,-18,20,70),
       ameacaRespeito,dif,-4,70)+
      (fechamento?10:0)&& /* 0.130.0 forte idem */""",
      """     int forteCpu=l->energia>=50&&rand()%100<
      cpuTonturaAjusta(cpuAmeacaAjusta(
       cpuRelogioAjusta(35,regime,dif,-18,20,70),
       ameacaRespeito,dif,-4,70),
       tonturaPressao,tonturaCuidado,dif,4,-4,70)+
      (fechamento?10:0)&& /* 0.130.0/0.131.0 forte */""")

# 14) unico/direcional: fatia abre com pressao (so quem
# enche) e fecha com cuidado
troca("""       r<92-(canto>0?cpuRelogioEscala(6,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)&&""",
      """       r<92-(canto>0?cpuRelogioEscala(6,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)+
       cpuRelogioEscala(2*tonturaPressao-
        2*tonturaCuidado,dif)&& /* 0.131.0 costas */""")
troca("""       r<82-(canto>0?cpuRelogioEscala(6,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)&&""",
      """       r<82-(canto>0?cpuRelogioEscala(6,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)&&
       /* 0.131.0 arremesso nao enche: so cuidado */""")
troca("""       r<80-cpuRelogioEscala(2*ameacaRespeito,dif)&&""",
      """       r<80-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)&&
       /* 0.131.0 agarrao nao enche: so cuidado */""")
troca("""       r<77-(canto>0?cpuRelogioEscala(4,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)&&""",
      """       r<77-(canto>0?cpuRelogioEscala(4,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)&&
       /* 0.131.0 teleporte nao enche: so cuidado */""")
troca("""       r<78-cpuRelogioEscala(2*ameacaRespeito,dif)&&""",
      """       r<78-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)&&
       /* 0.131.0 agarrao giratorio idem */""")
troca("""       r<90-cpuRelogioEscala(2*ameacaRespeito,dif)&&
       /* 0.130.0 direcional punivel encolhe */""",
      """       r<90-cpuRelogioEscala(2*ameacaRespeito,dif)+
       cpuRelogioEscala(2*((l->quem==4?0:
        tonturaPressao)-tonturaCuidado),dif)&&
       /* 0.130.0 direcional punivel encolhe;
        * 0.131.0 abre na pressao (agarrao do Mushi
        * nao enche), fecha no cuidado */""")

# 15) provocacao: nem perde a janela nem se expoe
troca("""       regime>=0&&!fechamento&& /* 0.125.0 sem tempo a perder */
       o->tonto==0&& /* 0.50.0 nao provoca tonto */""",
      """       regime>=0&&!fechamento&& /* 0.125.0 sem tempo a perder */
       tonturaPressao==0&&tonturaCuidado==0&&
       /* 0.131.0 nao provoca com janela de tontura
        * aberta nem quase tonta */
       o->tonto==0&& /* 0.50.0 nao provoca tonto */""")

# 16) cruzado/surpresa/corrida
troca("""      cpuRelogioEscala(4*ameacaRespeito,dif);
      /* 0.130.0 cruzar por cima de super pronto
       * tambem encolhe (fatia minima segue) */""",
      """      cpuRelogioEscala(4*ameacaRespeito,dif)-
      cpuRelogioEscala(3*tonturaPressao,dif)+
      cpuRelogioEscala(4*tonturaCuidado,dif);
      /* 0.130.0 cruzar por cima de super pronto
       * tambem encolhe (fatia minima segue);
       * 0.131.0 pressao cruza, cuidado nao */""")
troca("""       cpuRelogioEscala(ameacaRespeito,dif)&&
       !dirTras&&!cima){ /* 0.130.0 surpresa idem */""",
      """       cpuRelogioEscala(ameacaRespeito,dif)-
       cpuRelogioEscala(tonturaPressao,dif)+
       cpuRelogioEscala(tonturaCuidado,dif)&&
       !dirTras&&!cima){ /* 0.130.0/0.131.0 surpresa */""")
troca("""       (canto==0?cpuRelogioEscala(
        8*ameacaRespeito,dif):0)||
      (l->correndo&&dist>42))); /* 0.130.0 nao corre
       * pra dentro da ameaca; no canto fechar/sair
       * continua mandando */""",
      """       (canto==0?cpuRelogioEscala(
        8*ameacaRespeito+8*tonturaCuidado-
        8*tonturaPressao,dif):0)||
      (l->correndo&&dist>42))); /* 0.130.0 nao corre
       * pra dentro da ameaca; 0.131.0 corre pra
       * fechar a janela, nao corre quase tonta; no
       * canto fechar/sair continua mandando */""")

assert s != orig
p.write_text(s)
print("0.131.0 aplicado:", len(orig), "->", len(s))
