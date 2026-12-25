#!/usr/bin/env python3
"""0.127.0 CPU LE O CANTO (paridade R36S v2.06.0,
adaptada a escala daqui: palco TOP_W 400, parede
em 28): aplica as trocas pontuais de decisao da
CPU sobre a 0.126.0 (backup
tools/main-antes-v127-cpu-canto.c.bak). Rodar uma
vez; cada troca exige ocorrencia unica."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"
TROCAS = []


def troca(antes, depois):
    TROCAS.append((antes, depois))


# --- helpers cpuCanto* apos cpuRelogioAjusta ---
troca(
    """ if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
static void atualizarLutador(int idx,u32 down,u32 held){""",
    """ if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
/* 0.127.0 CPU LE O CANTO (paridade R36S v2.06.0,
 * escala daqui: palco TOP_W 400, parede em 28;
 * canto = x<60 ou x>TOP_W-60, mesma fracao do
 * palco que os 150/1024 de la). Era a lacuna
 * depois do relogio/vida: com o oponente
 * encurralado ela recuava de perto 14/100 e
 * devolvia o canto, cruzava por cima (fatia
 * r70-95 no dificil) soltando o encurralado,
 * pulava surpresa, o Mushi agarrava/arremessava
 * jogando o oponente pra fora do canto e o
 * Alex/Darkness sumia/teleportava pra tras
 * (dentro do canto, espremido); encurralada,
 * ela fugia de dash pra tras -- pra dentro da
 * parede -- e recuava colado igual ao neutro.
 * Agora pressao de canto sobe a agressividade,
 * quase nao recua/cruza/pula por cima, corre
 * pra fechar, oki planta mais perto, agarrao/
 * costas/sumico/teleporte descontam (soltam/
 * espremem) e super idem fora do castigo;
 * encurralada, a fuga de guarda baixa pula pra
 * FRENTE por cima e ela luta pra sair. Os dois
 * no mesmo canto = neutro. Escala por
 * dificuldade (facil metade, normal 3/4) e
 * tetos/pisos em tudo: nunca sempre, nunca
 * zero. So DECISAO: frame data/dano/caixas/
 * custos/balanceamento/super canonico
 * intactos, PvP v3 sem campo novo (SNAP_TAM
 * 201, host local), nenhum PNG novo. */
static int cpuNoCanto(float x){
 return x<60||x>TOP_W-60;}
/* 1 oponente encurralado, -1 ela encurralada,
 * 0 neutro (ninguem ou os dois no canto) */
static int cpuCantoPressao(int idx){
 int fc=cpuNoCanto(lut[idx].x);
 int oc=cpuNoCanto(lut[1-idx].x);
 if(oc&&!fc)return 1;
 if(fc&&!oc)return -1;
 return 0;}
/* ajusta chance pelo canto, mesma escala/teto
 * do relogio: deltaPressao vale pressionando,
 * deltaEncurralada vale encurralada */
static int cpuCantoAjusta(int chance,int canto,
    int dif,int deltaPressao,
    int deltaEncurralada,int teto){
 int delta=canto>0?deltaPressao:
  canto<0?deltaEncurralada:0;
 chance+=cpuRelogioEscala(delta,dif);
 if(chance<3)chance=3;
 if(chance>teto)chance=teto;
 return chance;}
static void atualizarLutador(int idx,u32 down,u32 held){""")

# --- variavel canto ao lado do regime ---
troca(
    """ int regime=cpuLado?cpuRelogioRegime(idx):0;""",
    """ int regime=cpuLado?cpuRelogioRegime(idx):0;
 int canto=cpuLado?cpuCantoPressao(idx):0;""")

# --- CD: pressionando o canto chama mais ---
troca(
    """   if(rand()%100<chEmpurrao[chefaoAtivo?2:optDificuldade])
    iniciarEmpurraoCD(idx);}}""",
    """   /* 0.127.0 CD no canto derruba e mantem a
    * pressao: chama um fio mais (teto 75) */
   if(rand()%100<cpuCantoAjusta(
    chEmpurrao[chefaoAtivo?2:optDificuldade],
    canto,difCpu,10,0,75))
    iniciarEmpurraoCD(idx);}}""")

# --- super neutro: Mushi/Alex soltam o canto ---
troca(
    """  {int chSup=cpuRelogioAjusta(chSuper[difCpu],regime,
    difCpu,-11,11,62);
   if(fechamento){chSup+=10;if(chSup>72)chSup=72;}""",
    """  {int chSup=cpuRelogioAjusta(chSuper[difCpu],regime,
    difCpu,-11,11,62);
   /* 0.127.0 super que joga pra tras (Mushi) ou
    * some pras costas (Alex) solta/espreme no
    * canto; castigo (tonto/guarda quebrada) nao
    * desconta -- la e cobrar, nao posicionar */
   if(canto>0&&(l->quem==4||l->quem==5)&&
      o->tonto==0&&o->guardaQuebrada==0)
    chSup=cpuCantoAjusta(chSup,canto,difCpu,-14,0,62);
   if(fechamento){chSup+=10;if(chSup>72)chSup=72;}""")

# --- kit Alex: sumico/costas descontam/espremem ---
troca(
    """  if(leituraA){
   static const int chAlexKit[3]={12,32,55};
   l->iaAlexEspera=270+rand()%181;
   if(rand()%100<chAlexKit[chefaoAtivo?2:optDificuldade]){""",
    """  if(leituraA){
   static const int chAlexKit[3]={12,32,55};
   l->iaAlexEspera=270+rand()%181;
   /* 0.127.0 sumico/costas (leitura 2/3)
    * pressionando reaparece dentro do canto e
    * solta o encurralado: desconto; encurralado
    * e saida: bonus. Recuo/avanco normais */
   if(rand()%100<((leituraA==2||leituraA==3)?
    cpuCantoAjusta(chAlexKit[difCpu],canto,difCpu,
     -16,10,70):chAlexKit[difCpu])){""")

# --- kit Mushi: agarrao/arremesso jogam pra fora ---
troca(
    """  if(leituraM){
   static const int chMushiKit[3]={12,32,55};
   l->iaMushiEspera=270+rand()%181;
   if(rand()%100<chMushiKit[chefaoAtivo?2:optDificuldade]){""",
    """  if(leituraM){
   static const int chMushiKit[3]={12,32,55};
   l->iaMushiEspera=270+rand()%181;
   /* 0.127.0 agarrao/arremesso (leitura 2/3)
    * pressionando lancam o encurralado pra fora
    * do canto: desconto. Postura/tremor normais */
   if(rand()%100<((leituraM==2||leituraM==3)?
    cpuCantoAjusta(chMushiKit[difCpu],canto,difCpu,
     -16,0,70):chMushiKit[difCpu])){""")

# --- reacao: dash tras encurralada e parede ---
troca(
    """       else if(l->iaAntiAereo!=3&&rand()%100<
        (dif==2?45:dif==1?30:15)+(l->guarda<30?25:0)){""",
    """       else if(l->iaAntiAereo!=3&&rand()%100<
        (dif==2?45:dif==1?30:15)+(l->guarda<30?25:0)-
        (canto<0?20:0)){ /* 0.127.0 encurralada:
        * dash pra tras e a parede, defende mais */""")

# --- oki: planta mais perto pressionando ---
troca(
    """     else if(dist>74){l->iaAcao=1;
      castigoCorre=dist>110;}
     else if(dist<60){l->iaAcao=2;l->iaDefBaixo=0;}
     else l->iaAcao=0;} /* plantada a 60-74px */""",
    """     /* 0.127.0 oki no canto: faixa mais perto
      * (54-68) sem recuar devolvendo espaco */
     else if(dist>(canto>0?68:74)){l->iaAcao=1;
      castigoCorre=dist>110;}
     else if(dist<(canto>0?54:60)){l->iaAcao=2;
      l->iaDefBaixo=0;}
     else l->iaAcao=0;} /* plantada a 60-74px */""")

# --- neutro: limiares leem o canto ---
troca(
    """    int avancaLonge=cpuRelogioAjusta(pressao?96:90,
     regime,dif,-18,6,97);
    int recuaLonge=regime>0&&l->x>70&&l->x<TOP_W-70?
     cpuRelogioEscala(10*regime,dif):0;
    int avancaMedia=cpuRelogioAjusta(pressao?90:78,
     regime,dif,-14,10,95);
    int recuaMedia=cpuRelogioAjusta(pressao?6:10,
     regime,dif,8,-6,24);
    int atacaPerto=cpuRelogioAjusta(pressao?86:70,
     regime,dif,-16,12,92);
    int recuaPerto=cpuRelogioAjusta(pressao?8:14,
     regime,dif,8,-8,26);""",
    """    /* 0.127.0 canto sobre o regime: pressionando
     * avanca/ataca mais e quase nao recua (nao
     * devolve o canto); encurralada luta pra sair
     * um fio e recuar e parede. Tetos/pisos */
    int avancaLonge=cpuCantoAjusta(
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
      regime,dif,8,-8,26),canto,dif,-10,-6,26);""")

# --- fuga guarda baixa: encurralada pula pra frente ---
troca(
    """    if(l->guarda<30&&dist<75&&o->atkTimer==0&&l->iaAcao!=3&&
       rand()%100<(dif==0?18:dif==1?32:48)){
     l->dashTimer=MECANICAS[l->quem].dashTras;
     l->dashDir=o->x>l->x?-1:1;
     l->invuln=MECANICAS[l->quem].invulnTras;
     l->correndo=0;l->escudoTimer=0;l->iaAcao=2;somTocar(SOM_DASH,l->quem);}""",
    """    if(l->guarda<30&&dist<75&&o->atkTimer==0&&l->iaAcao!=3&&
       rand()%100<(dif==0?18:dif==1?32:48)){
     if(canto<0&&dist<62){ /* 0.127.0 encurralada:
      * pra tras e a parede; pula pra FRENTE por
      * cima pra sair do canto (mesma chance) */
      cima=1;l->iaAcao=1;l->iaPuloSegura=99;
      l->correndo=1;}
     else{
      l->dashTimer=MECANICAS[l->quem].dashTras;
      l->dashDir=o->x>l->x?-1:1;
      l->invuln=MECANICAS[l->quem].invulnTras;
      l->correndo=0;l->escudoTimer=0;l->iaAcao=2;
      somTocar(SOM_DASH,l->quem);}}""")

# --- hop de aproximacao le o canto ---
troca(
    """    if(dist>105&&dist<215&&r<cpuRelogioAjusta(
       dif==0?10:dif==1?22:32,regime,dif,-8,10,45)){""",
    """    if(dist>105&&dist<215&&r<cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?10:dif==1?22:32,
        regime,dif,-8,10,45),canto,dif,-12,8,50)){
     /* 0.127.0 pressionando nao pula por cima
      * soltando; encurralada hop e saida */""")
troca(
    """    else if(dist>=215&&r<cpuRelogioAjusta(dif==0?6:14,
       regime,dif,-6,10,30)){""",
    """    else if(dist>=215&&r<cpuCantoAjusta(
       cpuRelogioAjusta(dif==0?6:14,
        regime,dif,-6,10,30),canto,dif,-6,6,36)){""")

# --- especial generico quem4/5 desconto no canto ---
troca(
    """    if(!cima&&r<cpuRelogioAjusta(
       (l->quem==5?42:32)+(pressao?18:0),regime,dif,
       l->quem==1?8:-10,12,72)&&""",
    """    if(!cima&&r<((l->quem==4||l->quem==5)?
       cpuCantoAjusta(cpuRelogioAjusta(
        (l->quem==5?42:32)+(pressao?18:0),regime,dif,
        -10,12,72),canto,dif,-16,
        l->quem==5?10:0,72):
       cpuRelogioAjusta(
        (l->quem==5?42:32)+(pressao?18:0),regime,dif,
        l->quem==1?8:-10,12,72))&&
       /* 0.127.0 tremor/sumico pressionando solta/
        * espreme no canto; Alex encurralado some
        * pra sair. Resto igual ao de sempre */""")

# --- unico Alex/Mushi/Darkness: fatia encolhe ---
troca(
    """    if(l->quem==5&&dist>40&&dist<140&&r>=84&&r<92&&""",
    """    if(l->quem==5&&dist>40&&dist<140&&
       r>=84-(canto<0?cpuRelogioEscala(4,dif):0)&&
       r<92-(canto>0?cpuRelogioEscala(6,dif):0)&&
       /* 0.127.0 costas pressionando espreme no
        * canto (fatia menor); encurralado e saida */""")
troca(
    """    if(l->quem==4&&l->energia>=25&&dist<62&&r>=70&&r<82&&""",
    """    if(l->quem==4&&l->energia>=25&&dist<62&&r>=70&&
       r<82-(canto>0?cpuRelogioEscala(6,dif):0)&&
       /* 0.127.0 arremesso pressionando joga o
        * encurralado pra fora do canto */""")
troca(
    """    if(l->quem==0&&l->energia>=20&&dist>150&&r>=70&&r<77&&""",
    """    if(l->quem==0&&l->energia>=20&&dist>150&&r>=70&&
       r<77-(canto>0?cpuRelogioEscala(4,dif):0)&&
       /* 0.127.0 teleporte pressionando reaparece
        * atras do encurralado, dentro do canto */""")

# --- direcional frente quem4/5: fatia encolhe/alarga ---
troca(
    """    if(l->energia>=20&&r>=76&&r<90&&""",
    """    if(l->energia>=20&&
       (r>=76||(canto<0&&l->quem==5&&
        r>=76-cpuRelogioEscala(4,dif)))&&r<90&&
       !(canto>0&&(l->quem==4||l->quem==5)&&
        r>=90-cpuRelogioEscala(8,dif))&&
       /* 0.127.0 agarrao/sumico pressionando solta/
        * espreme; Alex encurralado some pra sair */""")

# --- cruzado e pulo surpresa leem o canto ---
troca(
    """    if(!cima&&!dirFrente&&!dirTras&&dist>52&&dist<=95&&
       r>=(dif==0?90:dif==1?82:70)+
        cpuRelogioEscala(8*regime,dif)&&r<96){""",
    """    {int limiarCruzado=(dif==0?90:dif==1?82:70)+
      cpuRelogioEscala(8*regime,dif)+
      (canto>0?cpuRelogioEscala(16,dif):
       canto<0?-cpuRelogioEscala(6,dif):0);
     /* 0.127.0 pressionando quase nao cruza por
      * cima (trocaria de lado e soltaria o
      * encurralado; fatia minima 2, nunca zero);
      * encurralada cruza pra sair um fio mais */
     if(limiarCruzado>94)limiarCruzado=94;
     if(!cima&&!dirFrente&&!dirTras&&dist>52&&
        dist<=95&&r>=limiarCruzado&&r<96){""")
troca(
    """     cima=1;l->iaAcao=1;l->iaPuloSegura=99;l->correndo=1;
     l->iaCruzado=1;}
    if(r>=96+(regime>0?cpuRelogioEscala(regime,dif):0)&&
       !dirTras&&!cima){""",
    """     cima=1;l->iaAcao=1;l->iaPuloSegura=99;l->correndo=1;
     l->iaCruzado=1;}}
    if(r>=96+(regime>0?cpuRelogioEscala(regime,dif):0)+
       (canto>0?cpuRelogioEscala(2,dif):
        canto<0?-cpuRelogioEscala(4,dif):0)&&
       !dirTras&&!cima){
     /* 0.127.0 pulo surpresa: pressionando pula
      * menos por cima; encurralada pula pra sair */""")

# --- corrida pra fechar/sair ---
troca(
    """    l->correndo=(l->iaAcao==1&&
     (dist>(dif==0?130:dif==1?85:70)+
       cpuRelogioEscala(15*regime,dif)||
      (l->correndo&&dist>42)));""",
    """    l->correndo=(l->iaAcao==1&&
     (dist>(dif==0?130:dif==1?85:70)+
       cpuRelogioEscala(15*regime,dif)-
       (canto>0?cpuRelogioEscala(18,dif):
        canto<0?cpuRelogioEscala(14,dif):0)||
      (l->correndo&&dist>42)));
    /* 0.127.0 pressionando corre pra fechar o
     * canto; encurralada corre pra sair dele */""")

# --- super de cancelamento idem neutro ---
troca(
    """     static const int chSuperCancel[3]={10,35,60};
     l->iaSuperEspera=360;
     if(rand()%100<chSuperCancel[dif])iniciarSuper(idx);}""",
    """     static const int chSuperCancel[3]={10,35,60};
     l->iaSuperEspera=360;
     /* 0.127.0 idem super neutro no canto */
     if(rand()%100<((canto>0&&(l->quem==4||
        l->quem==5)&&o->tonto==0&&
        o->guardaQuebrada==0)?
       cpuCantoAjusta(chSuperCancel[dif],canto,dif,
        -14,0,62):chSuperCancel[dif]))
      iniciarSuper(idx);}""")

if __name__ == "__main__":
    texto = MAIN.read_text()
    for antes, depois in TROCAS:
        n = texto.count(antes)
        assert n == 1, (n, antes[:80])
        texto = texto.replace(antes, depois)
    MAIN.write_text(texto)
    print(f"{len(TROCAS)} trocas da CPU canto aplicadas")
