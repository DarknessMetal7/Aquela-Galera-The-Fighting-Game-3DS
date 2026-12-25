#!/usr/bin/env python3
"""Aplica 0.132.0 CPU LE O RECURSO PROPRIO (paridade
R36S v2.13.0) sobre a 0.131.0. So decisao da CPU:
frame data/dano/caixa/custo/super canonico intactos,
PvP v3 sem campo novo (SNAP_TAM 201), nenhum PNG."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
p = BASE / "source/main.c"
s = p.read_text()
assert '#define VERSAO_JOGO "0.131.0"' in s


def troca(velho, novo, n=1):
    global s
    assert s.count(velho) == n, (velho[:70], s.count(velho))
    s = s.replace(velho, novo)


troca("/* 3DS 0.131.0 (CPU LE A TONTURA -- paridade R36S",
      """/* 3DS 0.132.0 (CPU LE O RECURSO PROPRIO --
 * paridade R36S v2.13.0, auditoria pos-6/6, partes
 * dificeis primeiro; folha D do Batuta 2/6 e poses
 * restantes do Darkness dependem de aprovacao do
 * Guigo). Era a lacuna depois de kit/castigo/oki/
 * relogio-vida/canto/estado/ameaca/tontura: a CPU
 * lia a energia/MAX do OPONENTE (0.130.0) mas nunca
 * o recurso DELA -- com super pronto (70) gastava
 * forte de 50/kit de 20/MAX de 50 e derrubava o
 * proprio super antes da decisao espacada dele
 * (5-10s), com 50-69 queimava o forte e adiava o
 * super, e com MAX ativo (+15% por 8s) recuava,
 * provocava e jogava o neutro igual, desperdicando
 * a janela que ela mesma pagou. Agora dois niveis
 * derivados do estado que ja existe (sem campo
 * novo): PRESSAO 1 super pronto ou MAX ativo, 2
 * MAX nos ultimos 3s ou MAX+super, 3 os dois com
 * MAX acabando; ECONOMIA por custo 2 gasto que
 * derruba o super pronto (ou forte/MAX a 50-69),
 * 1 kit de 20/25 a 50-69 atrasando o super, 0 sem
 * custo/energia sobrando/MAX ativo sem super
 * (aproveita a janela). So na DECISAO, escala por
 * dificuldade e teto/piso (nunca sempre, nunca
 * zero): pressao avanca/ataca/hop/especial/kit
 * ofensivo/CD/cruzado/corrida/super sobem e recuo/
 * surpresa/provocacao (na janela do MAX) caem;
 * economia desconta forte/MAX/kit/direcional/
 * unico pago/recuo pago e um fio do cancela
 * defesa (necessidade defensiva). Castigo/oki
 * (tonto/guarda quebrada/caido) e fechamento
 * (vida de chip) continuam mandando: pressao zera
 * e ela cobra/fecha igual; cancelamento de combo
 * e ferramenta de castigo (acerto confirmado) nao
 * economizam. Frame data/dano/caixas/custos/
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
 * tools/test_cpu_recurso.py. Sem devkitARM local o
 * .cia so sai no CI + 3DS real -- ainda nao e a vez
 * do Guigo testar, sem upload). */
/* 3DS 0.131.0 (CPU LE A TONTURA -- paridade R36S""")
troca('#define VERSAO_JOGO "0.131.0"',
      '#define VERSAO_JOGO "0.132.0"')

# helpers apos cpuTonturaAjusta
troca("""static int cpuTonturaAjusta(int chance,int pressao,
    int cuidado,int dif,int deltaPressao,
    int deltaCuidado,int teto){
 chance+=cpuRelogioEscala(deltaPressao*pressao+
  deltaCuidado*cuidado,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}""",
"""static int cpuTonturaAjusta(int chance,int pressao,
    int cuidado,int dif,int deltaPressao,
    int deltaCuidado,int teto){
 chance+=cpuRelogioEscala(deltaPressao*pressao+
  deltaCuidado*cuidado,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
/* 0.132.0 CPU LE O RECURSO PROPRIO (paridade R36S
 * v2.13.0): pressao = janela pra cobrar dela mesma
 * (1 super pronto ou MAX ativo, 2 MAX nos ultimos
 * 3s ou MAX+super, 3 MAX acabando + super);
 * economia por custo = gasto que derruba/atrasa o
 * super dela (2 derruba o pronto ou forte/MAX a
 * 50-69, 1 kit a 50-69, 0 resto). Derivado do
 * estado, sem campo novo (PvP v3 intacto). */
static int cpuRecursoPressao(int idx){
 Lutador*l=&lut[idx];int p=0;
 if(l->hp<=0)return 0;
 if(l->energia>=SUPER_CUSTO)p+=1;
 if(l->maxTimer>0)p+=l->maxTimer<=180?2:1;
 return p>3?3:p;}
static int cpuRecursoEconomia(int idx,int custo){
 Lutador*l=&lut[idx];
 if(l->hp<=0||custo<=0)return 0;
 if(l->energia>=SUPER_CUSTO)
  return l->energia-custo<SUPER_CUSTO?2:0;
 if(l->maxTimer>0)return 0; /* janela do MAX manda */
 if(l->energia>=MAX_CUSTO)
  return custo>=MAX_CUSTO?2:1;
 return 0;}
/* ajusta chance pelo recurso proprio: deltaPressao
 * x pressao + deltaEconomia x economia, mesma
 * escala/teto do relogio/canto/ameaca/tontura */
static int cpuRecursoAjusta(int chance,int pressao,
    int economia,int dif,int deltaPressao,
    int deltaEconomia,int teto){
 chance+=cpuRelogioEscala(deltaPressao*pressao+
  deltaEconomia*economia,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}""")

# variavel de pressao (castigo/oki/fechamento mandam)
troca(""" if(fechamento||o->tonto>0||o->guardaQuebrada>0||
    o->quedaTimer>0)
  tonturaPressao=tonturaCuidado=0;""",
""" if(fechamento||o->tonto>0||o->guardaQuebrada>0||
    o->quedaTimer>0)
  tonturaPressao=tonturaCuidado=0;
 /* 0.132.0 recurso proprio: pressao dela (super/
  * MAX); castigo/oki e fechamento mandam e zeram */
 int recursoPressao=cpuLado?cpuRecursoPressao(idx):0;
 if(fechamento||o->tonto>0||o->guardaQuebrada>0||
    o->quedaTimer>0)recursoPressao=0;""")

# MAX: nao derruba o proprio super a toa
troca("""   chMaxCpu=cpuTonturaAjusta(chMaxCpu,tonturaPressao,
    tonturaCuidado,difCpu,3,-2,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""",
"""   chMaxCpu=cpuTonturaAjusta(chMaxCpu,tonturaPressao,
    tonturaCuidado,difCpu,3,-2,80);
   /* 0.132.0 MAX de 50 com super pronto derruba o
    * super: economiza (ainda ativa as vezes) */
   chMaxCpu=cpuRecursoAjusta(chMaxCpu,0,
    cpuRecursoEconomia(idx,MAX_CUSTO),difCpu,0,-6,80);
   if(rand()%100<chMaxCpu)tentarModoMax(idx);}}""")

# cancela defesa: economia so um fio (defensivo)
troca("""  if(rand()%100<cpuTonturaAjusta(
     (l->guarda<30?chCancelaBaixa:chCancela)
     [chefaoAtivo?2:optDificuldade],
     0,tonturaCuidado,difCpu,0,3,85))
   tentarCancelaDefesa(idx);}""",
"""  if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     (l->guarda<30?chCancelaBaixa:chCancela)
     [chefaoAtivo?2:optDificuldade],
     0,tonturaCuidado,difCpu,0,3,85),0,
     cpuRecursoEconomia(idx,30),difCpu,0,-2,85))
   /* 0.132.0 cancela de 30 derrubando o super
    * desconta um fio; necessidade manda */
   tentarCancelaDefesa(idx);}""")

# CD: pressao chama (sem custo)
troca("""   if(rand()%100<cpuTonturaAjusta(cpuAmeacaAjusta(
    cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75),
    ameacaRespeito,difCpu,-3,75),
    tonturaPressao,tonturaCuidado,difCpu,3,-3,75))""",
"""   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
    cpuAmeacaAjusta(
    cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75),
    ameacaRespeito,difCpu,-3,75),
    tonturaPressao,tonturaCuidado,difCpu,3,-3,75),
    recursoPressao,0,difCpu,3,0,75))""")

# super neutro: MAX+super sobe
troca("""   chSup=cpuTonturaAjusta(chSup,tonturaPressao,
    tonturaCuidado,difCpu,4,-2,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""",
"""   chSup=cpuTonturaAjusta(chSup,tonturaPressao,
    tonturaCuidado,difCpu,4,-2,72);
   /* 0.132.0 super dentro do MAX (+15%) sobe */
   chSup=cpuRecursoAjusta(chSup,recursoPressao,0,
    difCpu,3,0,72);
   if(rand()%100<chSup)iniciarSuper(idx);}}""")

# kits dos 6: pressao ofensiva / economia do custo
kits = [
 ("""   if(rand()%100<cpuTonturaAjusta(
     (leituraD>=2?cpuAmeacaAjusta(
     chDarknessKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chDarknessKit[difCpu]),
     leituraD>=3?tonturaPressao:0,tonturaCuidado,
     difCpu,4,leituraD==1?3:-4,70)){""",
  """   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     (leituraD>=2?cpuAmeacaAjusta(
     chDarknessKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chDarknessKit[difCpu]),
     leituraD>=3?tonturaPressao:0,tonturaCuidado,
     difCpu,4,leituraD==1?3:-4,70),
     leituraD>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,leituraD==4?50:20),
     difCpu,3,-3,70)){ /* 0.132.0 recurso proprio */"""),
 ("""   if(rand()%100<cpuTonturaAjusta(
     (leitura>=3?cpuAmeacaAjusta(
     chBatutaKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chBatutaKit[difCpu]),
     (leitura==2||leitura==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leitura==1?3:-4,70)){""",
  """   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     (leitura>=3?cpuAmeacaAjusta(
     chBatutaKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chBatutaKit[difCpu]),
     (leitura==2||leitura==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leitura==1?3:-4,70),
     leitura>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,
      leitura==4?50:leitura==3?0:20),
     difCpu,3,-3,70)){ /* 0.132.0 recurso proprio */"""),
 ("""   if(rand()%100<cpuTonturaAjusta(
     (leituraN>=2?cpuAmeacaAjusta(
     chNuscasKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chNuscasKit[difCpu]),
     (leituraN==2||leituraN==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leituraN==1?3:-4,70)){""",
  """   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     (leituraN>=2?cpuAmeacaAjusta(
     chNuscasKit[difCpu],ameacaRespeito,difCpu,-4,70):
     chNuscasKit[difCpu]),
     (leituraN==2||leituraN==4)?tonturaPressao:0,
     tonturaCuidado,difCpu,4,leituraN==1?3:-4,70),
     leituraN>=2?recursoPressao:0,
     cpuRecursoEconomia(idx,leituraN==2?0:20),
     difCpu,3,-3,70)){ /* 0.132.0 recurso proprio */"""),
 ("""   if(rand()%100<cpuTonturaAjusta(cpuAmeacaAjusta(
    ((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu]),
    leituraA>=2?ameacaRespeito:0,difCpu,-2,70),
    leituraA>=3?tonturaPressao:0,tonturaCuidado,
    difCpu,2,leituraA==1?3:-2,70)){""",
  """   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
    cpuAmeacaAjusta(
    ((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu]),
    leituraA>=2?ameacaRespeito:0,difCpu,-2,70),
    leituraA>=3?tonturaPressao:0,tonturaCuidado,
    difCpu,2,leituraA==1?3:-2,70),
    leituraA>=2?recursoPressao:0,
    cpuRecursoEconomia(idx,leituraA<=2?20:0),
    difCpu,2,-3,70)){ /* 0.132.0 recurso proprio */"""),
 ("""   if(rand()%100<cpuTonturaAjusta(
     ((leituraP==1||leituraP==3)?
     cpuAmeacaAjusta(chPiuKit[difCpu],ameacaRespeito,
      difCpu,-2,70):chPiuKit[difCpu]),
     (leituraP==1||leituraP==3)?tonturaPressao:0,
     tonturaCuidado,difCpu,2,
     (leituraP==1||leituraP==3)?-2:3,70)){""",
  """   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
     ((leituraP==1||leituraP==3)?
     cpuAmeacaAjusta(chPiuKit[difCpu],ameacaRespeito,
      difCpu,-2,70):chPiuKit[difCpu]),
     (leituraP==1||leituraP==3)?tonturaPressao:0,
     tonturaCuidado,difCpu,2,
     (leituraP==1||leituraP==3)?-2:3,70),
     (leituraP==1||leituraP==3)?recursoPressao:0,
     cpuRecursoEconomia(idx,
      (leituraP==2||leituraP==3)?20:0),
     difCpu,2,-3,70)){ /* 0.132.0 recurso proprio */"""),
 ("""   if(rand()%100<cpuTonturaAjusta(cpuAmeacaAjusta(
    ((leituraM==2||leituraM==3)?
    cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,
     -16,0,70):chMushiKit[difCpu]),
    leituraM>=2?ameacaRespeito:0,difCpu,-4,70),
    leituraM==4?tonturaPressao:0,tonturaCuidado,
    difCpu,4,leituraM==1?3:-4,70)){""",
  """   if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
    cpuAmeacaAjusta(
    ((leituraM==2||leituraM==3)?
    cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,
     -16,0,70):chMushiKit[difCpu]),
    leituraM>=2?ameacaRespeito:0,difCpu,-4,70),
    leituraM==4?tonturaPressao:0,tonturaCuidado,
    difCpu,4,leituraM==1?3:-4,70),
    leituraM>=2?recursoPressao:0,
    cpuRecursoEconomia(idx,leituraM==3?25:
     leituraM==4?0:20),
    difCpu,3,-3,70)){ /* 0.132.0 recurso proprio */"""),
]
for velho, novo in kits:
    troca(velho, novo)

# neutro: avanca/ataca sobem, recuo cai (pressao)
troca("""    int avancaLonge=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?96:90,
      regime,dif,-18,6,97),canto,dif,4,2,97),
     ameacaRespeito,dif,regime<0?-1:-2,97),
     tonturaPressao,tonturaCuidado,dif,2,-2,97);""",
"""    int avancaLonge=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?96:90,
      regime,dif,-18,6,97),canto,dif,4,2,97),
     ameacaRespeito,dif,regime<0?-1:-2,97),
     tonturaPressao,tonturaCuidado,dif,2,-2,97),
     recursoPressao,0,dif,2,0,97); /* 0.132.0 */""")
troca("""     cpuRelogioEscala(4*tonturaCuidado-
      3*tonturaPressao,dif):0);""",
"""     cpuRelogioEscala(4*tonturaCuidado-
      3*tonturaPressao-3*recursoPressao,dif):0);
     /* 0.132.0 com super/MAX nao recua de longe */""")
troca("""    int avancaMedia=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?90:78,
      regime,dif,-14,10,95),canto,dif,6,4,96),
     ameacaRespeito,dif,regime<0?-1:-3,96),
     tonturaPressao,tonturaCuidado,dif,3,-3,96);""",
"""    int avancaMedia=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?90:78,
      regime,dif,-14,10,95),canto,dif,6,4,96),
     ameacaRespeito,dif,regime<0?-1:-3,96),
     tonturaPressao,tonturaCuidado,dif,3,-3,96),
     recursoPressao,0,dif,3,0,96); /* 0.132.0 */""")
troca("""    int recuaMedia=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?6:10,
      regime,dif,8,-6,24),canto,dif,-6,-4,24),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,24),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -3,5,24);""",
"""    int recuaMedia=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?6:10,
      regime,dif,8,-6,24),canto,dif,-6,-4,24),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,24),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -3,5,24),canto>0?0:recursoPressao,0,dif,
     -3,0,24); /* 0.132.0 pressao nao recua */""")
troca("""    int atacaPerto=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?86:70,
      regime,dif,-16,12,92),canto,dif,8,4,94),
     ameacaRespeito,dif,
     regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94),
     tonturaPressao,tonturaCuidado,dif,
     l->quem==3?2:4,l->quem==3?-2:-4,94);""",
"""    int atacaPerto=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?86:70,
      regime,dif,-16,12,92),canto,dif,8,4,94),
     ameacaRespeito,dif,
     regime<0?(l->quem==3?0:-1):(l->quem==3?-1:-3),94),
     tonturaPressao,tonturaCuidado,dif,
     l->quem==3?2:4,l->quem==3?-2:-4,94),
     recursoPressao,0,dif,l->quem==3?2:3,0,94);
     /* 0.132.0 super/MAX chama ataque, Piu metade */""")
troca("""    int recuaPerto=cpuTonturaAjusta(cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?8:14,
      regime,dif,8,-8,26),canto,dif,-10,-6,26),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,26),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -4,5,26);""",
"""    int recuaPerto=cpuRecursoAjusta(cpuTonturaAjusta(
     cpuAmeacaAjusta(
     cpuCantoAjusta(
     cpuRelogioAjusta(pressao?8:14,
      regime,dif,8,-8,26),canto,dif,-10,-6,26),
     canto>0?0:ameacaRespeito,dif,regime<0?2:5,26),
     tonturaPressao,canto>0?0:tonturaCuidado,dif,
     -4,5,26),canto>0?0:recursoPressao,0,dif,
     -3,0,26); /* 0.132.0 pressao nao recua */""")

# hop: pressao entra
troca("""    if(dist>105&&dist<215&&r<cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50),
       ameacaRespeito,dif,-4,50),
       tonturaPressao,tonturaCuidado,dif,2,-4,50)){""",
"""    if(dist>105&&dist<215&&r<cpuRecursoAjusta(
       cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50),
       ameacaRespeito,dif,-4,50),
       tonturaPressao,tonturaCuidado,dif,2,-4,50),
       recursoPressao,0,dif,2,0,50)){ /* 0.132.0 */""")

# especial sem custo sobe; forte le pressao/economia
troca("""    if(!cima&&r<cpuTonturaAjusta(cpuAmeacaAjusta(""",
      """    if(!cima&&r<cpuRecursoAjusta(cpuTonturaAjusta(
       cpuAmeacaAjusta(""")
troca("""       tonturaPressao,tonturaCuidado,dif,
       (l->quem==3||l->quem==5)?2:3,
       (l->quem==3||l->quem==5)?-2:-4,72)&&""",
"""       tonturaPressao,tonturaCuidado,dif,
       (l->quem==3||l->quem==5)?2:3,
       (l->quem==3||l->quem==5)?-2:-4,72),
       recursoPressao,0,dif,
       (l->quem==3||l->quem==5)?1:2,0,72)&&
       /* 0.132.0 especial sem custo aproveita */""")
troca("""     int forteCpu=l->energia>=50&&rand()%100<
      cpuTonturaAjusta(cpuAmeacaAjusta(
       cpuRelogioAjusta(35,regime,dif,-18,20,70),
       ameacaRespeito,dif,-4,70),
       tonturaPressao,tonturaCuidado,dif,4,-4,70)+
      (fechamento?10:0)&& /* 0.130.0/0.131.0 forte */""",
"""     int forteCpu=l->energia>=50&&rand()%100<
      cpuRecursoAjusta(cpuTonturaAjusta(
       cpuAmeacaAjusta(
       cpuRelogioAjusta(35,regime,dif,-18,20,70),
       ameacaRespeito,dif,-4,70),
       tonturaPressao,tonturaCuidado,dif,4,-4,70),
       recursoPressao,cpuRecursoEconomia(idx,50),
       dif,3,-6,70)+
      (fechamento?10:0)&& /* 0.132.0 forte nao
       * derruba o super nem adia a toa; no MAX
       * (+15%) sobe */""")

# unico pago encolhe na economia; costas/rima leem pressao
troca("""       cpuRelogioEscala(2*tonturaPressao-
        2*tonturaCuidado,dif)&& /* 0.131.0 costas */""",
"""       cpuRelogioEscala(2*tonturaPressao-
        2*tonturaCuidado+2*recursoPressao,dif)&&
       /* 0.131.0 costas; 0.132.0 sem custo abre
        * com super/MAX */""")
troca("""       r<82-(canto>0?cpuRelogioEscala(6,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)&&""",
"""       r<82-(canto>0?cpuRelogioEscala(6,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado+
        2*cpuRecursoEconomia(idx,25),dif)&&
       /* 0.132.0 arremesso de 25 economiza */""")
troca("""       r<80-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)&&
       /* 0.131.0 agarrao nao enche: so cuidado */""",
"""       r<80-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)+
       cpuRelogioEscala(2*recursoPressao,dif)&&
       /* 0.131.0 agarrao nao enche; 0.132.0 sem
        * custo abre com super/MAX */""")
troca("""       r<77-(canto>0?cpuRelogioEscala(4,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)&&""",
"""       r<77-(canto>0?cpuRelogioEscala(4,dif):0)-
       cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado+
        2*cpuRecursoEconomia(idx,20),dif)&&
       /* 0.132.0 teleporte de 20 economiza */""")
troca("""       r<78-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado,dif)&&""",
"""       r<78-cpuRelogioEscala(2*ameacaRespeito,dif)-
       cpuRelogioEscala(2*tonturaCuidado+
        2*cpuRecursoEconomia(idx,20),dif)&&
       /* 0.132.0 agarrao giratorio economiza */""")
troca("""    if(l->quem==3&&l->hp*2<hpMaxLut(idx)&&r>=70&&r<80&&
       dist>=130&&o->atkTimer==0)""",
"""    if(l->quem==3&&l->hp*2<hpMaxLut(idx)&&r>=70&&
       r<80-cpuRelogioEscala(2*recursoPressao,dif)&&
       /* 0.132.0 rima nao desperdica a janela */
       dist>=130&&o->atkTimer==0)""")

# provocacao nunca na janela do MAX
troca("""    if(!cima&&dist>200&&l->atkTimer==0&&l->energia<70&&""",
"""    if(!cima&&dist>200&&l->atkTimer==0&&l->energia<70&&
       l->maxTimer==0&& /* 0.132.0 nao provoca no MAX */""")

# direcional pago: pressao abre, economia fecha
troca("""       r<90-cpuRelogioEscala(2*ameacaRespeito,dif)+
       cpuRelogioEscala(2*((l->quem==4?0:
        tonturaPressao)-tonturaCuidado),dif)&&""",
"""       r<90-cpuRelogioEscala(2*ameacaRespeito,dif)+
       cpuRelogioEscala(2*((l->quem==4?0:
        tonturaPressao)-tonturaCuidado+
        recursoPressao-
        cpuRecursoEconomia(idx,20)),dif)&&
       /* 0.132.0 direcional de 20 le recurso */""")

# recuo pago: pressao/economia encolhem a fatia
troca("""    if(l->energia>=20&&dist<70&&r>=90&&r<96&&""",
"""    if(l->energia>=20&&dist<70&&r>=90&&
       r<96-cpuRelogioEscala(2*recursoPressao+
        2*cpuRecursoEconomia(idx,20),dif)&&
       /* 0.132.0 recuo pago nao desperdica */""")

# cruzado/surpresa/corrida
troca("""      cpuRelogioEscala(4*ameacaRespeito,dif)-
      cpuRelogioEscala(3*tonturaPressao,dif)+
      cpuRelogioEscala(4*tonturaCuidado,dif);""",
"""      cpuRelogioEscala(4*ameacaRespeito,dif)-
      cpuRelogioEscala(3*tonturaPressao+
       3*recursoPressao,dif)+
      cpuRelogioEscala(4*tonturaCuidado,dif);
      /* 0.132.0 cruzado aproveita super/MAX */""")
troca("""       cpuRelogioEscala(ameacaRespeito,dif)-
       cpuRelogioEscala(tonturaPressao,dif)+
       cpuRelogioEscala(tonturaCuidado,dif)&&
       !dirTras&&!cima){ /* 0.130.0/0.131.0 surpresa */""",
"""       cpuRelogioEscala(ameacaRespeito,dif)-
       cpuRelogioEscala(tonturaPressao,dif)+
       cpuRelogioEscala(tonturaCuidado+
        recursoPressao,dif)&&
       !dirTras&&!cima){ /* 0.132.0 surpresa nao
        * desperdica a janela */""")
troca("""        8*ameacaRespeito+8*tonturaCuidado-
        8*tonturaPressao,dif):0)||""",
"""        8*ameacaRespeito+8*tonturaCuidado-
        8*tonturaPressao-8*recursoPressao,dif):0)||
        /* 0.132.0 corre pra cobrar super/MAX */""")

# super no cancelamento: MAX+super sobe
troca("""     if(rand()%100<cpuTonturaAjusta(
        ((canto>0&&(l->quem==4||
        l->quem==5)&&o->tonto==0&&
        o->guardaQuebrada==0)?
       cpuCantoAjusta(chSuperCancel[dif],canto,dif,
        -14,0,62):chSuperCancel[dif]),
        tonturaPressao,tonturaCuidado,dif,4,-2,72))
      iniciarSuper(idx); /* 0.131.0 idem no cancel */}""",
"""     if(rand()%100<cpuRecursoAjusta(cpuTonturaAjusta(
        ((canto>0&&(l->quem==4||
        l->quem==5)&&o->tonto==0&&
        o->guardaQuebrada==0)?
       cpuCantoAjusta(chSuperCancel[dif],canto,dif,
        -14,0,62):chSuperCancel[dif]),
        tonturaPressao,tonturaCuidado,dif,4,-2,72),
        recursoPressao,0,dif,3,0,72))
      iniciarSuper(idx); /* 0.132.0 MAX+super */}""")

p.write_text(s)
print("0.132.0 aplicada, cpuRecurso x", s.count("cpuRecurso"))
