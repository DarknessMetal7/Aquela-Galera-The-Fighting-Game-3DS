#!/usr/bin/env python3
"""0.136.0 CPU LE A ENERGIA POR NIVEL (paridade R36S
v2.16.0): quase-super do oponente (60-64/65-69) e SDM
pronto chamam respeito gradual (ameaca em quartos de
nivel: 2/3/4, SDM +2, MAX 8 -- super/MAX/os dois com
os numeros de sempre), gasto que derruba o SDM vira
economia nivel 3 e o cancelamento de combo pago
passa a economizar. So decisao da CPU."""
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
MAIN = BASE / "source/main.c"
README = BASE / "README.md"
shutil.copy(MAIN, BASE / "tools/main-antes-v136-cpu-energia-nivel.c.bak")
shutil.copy(README, BASE / "tools/README-antes-v136-cpu-energia-nivel.md.bak")
D = MAIN.read_text()
assert '#define VERSAO_JOGO "0.135.0"' in D


def troca(velho, novo, vezes=1):
    global D
    assert D.count(velho) == vezes, (velho[:60], D.count(velho))
    D = D.replace(velho, novo)


CAB = """/* 3DS 0.136.0 (CPU LE A ENERGIA POR NIVEL --
 * quase-super/SDM do oponente chamam respeito
 * gradual, gasto que perde o SDM economiza mais
 * e o cancelamento pago economiza; paridade R36S
 * v2.16.0, auditoria pos-6/6, partes dificeis
 * primeiro; folha do Nuscas 3/6 depende de
 * aprovacao do Guigo, sem desenho novo): era o
 * penhasco que sobrou da ameaca (0.130.0) e do
 * recurso proprio (0.132.0) -- oponente a 69 de
 * energia decidia IDENTICO a 35 (ataca de perto
 * 70, avanca media 78, hop/especial 32) e em 70
 * tudo mudava de uma vez (67/75/28); SDM pronto
 * (super + vida<=25%, +35%) era lido igual ao
 * super comum; gasto que derrubava o SDM tinha
 * a mesma economia de quem derrubava o super
 * comum; e o cancelamento de combo pago (20/25)
 * era o unico gasto sem economia -- com super
 * pronto ela emendava 65% no dificil e jogava o
 * super fora igual a quem tinha 35. Agora a
 * ameaca e em QUARTOS de nivel derivados do
 * estado (sem campo novo): quase-super 60-64 =
 * 2, 65-69 = 3, super pronto = 4, SDM pronto =
 * +2 (6), MAX ativo = 8, os dois = 12 -- e o
 * ajuste divide por 4, entao super/MAX/os dois
 * dao EXATAMENTE os numeros de sempre em toda
 * dificuldade e o quase-super/SDM entram
 * graduais em todos os sitios que ja liam a
 * ameaca (neutro/kits/CD/hop/pulo/especial/
 * forte/unico/direcional/cruzado/surpresa/
 * corrida/defesa/perfeita; coeficientes diretos
 * reescalados 4x->1x, 2x->/2, 8x->2x, 1x->/4).
 * Dificil: ataca de perto 70->69/68/67/66 com
 * oponente a 60/65/70/SDM, avanca media
 * 78->77/76/75/74, recua de perto 14->16/17/
 * 19/21, hop/especial 32->30/29/28/26, kit
 * ofensivo 55->53/52/51/49 (Alex/Piu metade),
 * CD 65->64/63/62/61, defesa +1/+2/+3/+4 no
 * teto 88. Economia ganha o nivel 3 = gasto
 * que derruba o SDM pronto (forte 35->17, MAX
 * 70->52, kit 55->46, cancela defesa 65->59;
 * nivel 2 derruba o super comum e 1 atrasa a
 * 50-69, como antes; manter o super depois do
 * custo segue sem desconto). Cancelamento pago
 * dos 6 economiza pelo custo (20, Mushi 25):
 * dificil 65->61 atrasando, 57 derrubando o
 * super, 53 derrubando o SDM (Darkness
 * 55->51/47/43; emenda de garra etapa 2/3 e
 * soco/chute de reserva sao gratis e nao
 * descontam; nunca veto). Castigo/oki e
 * fechamento (chip) continuam mandando --
 * respeito e economia do cancel zeram e ela
 * cobra/fecha igual; desespero no relogio
 * respeita metade; match point relaxa a
 * economia 1 nivel como antes. Escala por
 * dificuldade e teto/piso (facil metade, nunca
 * sempre, nunca zero), attract espelha,
 * treino/PvP nao sorteiam. So decisao da CPU:
 * frame data/dano/caixas/custos/balanceamento/
 * super canonico 70 intactos, PvP v3 sem campo
 * novo (SNAP_TAM 201, host local), nenhum PNG
 * novo (gfx.zip 410 integro, SystemMode 64MB,
 * RGBA5551, linear ~28MB<32MB, sem 3D
 * obrigatorio), desenho D Darkness/Batuta/HUD
 * retrato Opcao A/logo/banner/icone/magrinho/
 * uma skin/sem raposa/bola roxa/Darkness so
 * garra penultimo + Assombrado chefao intactos.
 * Teste novo tools/test_cpu_energia_nivel.py
 * (antes no backup: ameaca 0 a 60/65/69, SDM =
 * super comum, economia SDM = 2, cancel sem
 * economia; harness dos helpers reais com os
 * numeros antes/depois e clips identicos).
 * Renders-espelho 458-460 guardados sem
 * apresentar (regra 3 imagens/3h; espelho, nao
 * captura do 3DS). Honestidade: nada de desenho
 * novo -- segue recombinacao fina das poses
 * aprovadas + quadros D Darkness/Batuta, nao
 * desenho a mao quadro a quadro padrao KOF
 * 2002, nao e 100%; restam Nuscas 3/6 (folha
 * em aprovacao), Alex 4/6, Piu 5/6, Mushi 6/6,
 * vozes reais, rastreador/espacos, subir em
 * bloco/CI/aparelho real. Sem devkitARM local:
 * .cia so no CI + teste no 3DS real -- ainda
 * nao e a vez do Guigo testar, sem upload).
 * 3DS 0.135.0 (BATUTA 2/6: DESENHO NOVO OPCAO D"""
troca("/* 3DS 0.135.0 (BATUTA 2/6: DESENHO NOVO OPCAO D", CAB)
troca('#define VERSAO_JOGO "0.135.0"', '#define VERSAO_JOGO "0.136.0"')

# ameaca em quartos de nivel + ajuste /4
troca("""/* 0.130.0 CPU LE A AMEACA (paridade R36S v2.11.0):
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
 chance+=cpuRelogioEscala(deltaPorNivel*ameaca,dif);""",
"""/* 0.130.0 CPU LE A AMEACA (paridade R36S v2.11.0)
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
 return a;}
/* ajusta chance pela ameaca: deltaPorNivel x
 * quartos/4 (super/MAX/os dois = numeros de
 * sempre), mesma escala/teto do relogio/canto */
static int cpuAmeacaAjusta(int chance,int ameaca,
    int dif,int deltaPorNivel,int teto){
 chance+=cpuRelogioEscala(deltaPorNivel*ameaca,dif)/4;""")

# economia nivel 3: gasto que derruba o SDM pronto
troca(""" * economia por custo = gasto que derruba/atrasa o
 * super dela (2 derruba o pronto ou forte/MAX a
 * 50-69, 1 kit a 50-69, 0 resto). Derivado do
 * estado, sem campo novo (PvP v3 intacto). */""",
""" * economia por custo = gasto que derruba/atrasa o
 * super dela (3 derruba o SDM pronto -- 0.136.0,
 * paridade R36S v2.16.0 --, 2 derruba o super
 * comum ou forte/MAX a 50-69, 1 kit a 50-69, 0
 * resto/manter o super). Derivado do estado,
 * sem campo novo (PvP v3 intacto). */""")
troca(""" if(l->energia>=SUPER_CUSTO)
  eco=l->energia-custo<SUPER_CUSTO?2:0;""",
""" if(l->energia>=SUPER_CUSTO)
  eco=l->energia-custo<SUPER_CUSTO?
   (l->hp*4<=hpMaxLut(idx)?3:2):0; /* 0.136.0 SDM */""")

# coeficientes diretos reescalados (quartos de nivel)
troca("cpuAmeacaAjusta(chMaxCpu,2,difCpu,4,80)",
      "cpuAmeacaAjusta(chMaxCpu,8,difCpu,4,80) /* 0.136.0 MAX=8 quartos */")
troca("cpuRelogioEscala(2*ameacaCpu,dif)+",
      "cpuRelogioEscala(ameacaCpu/2,dif)+ /* 0.136.0 quartos */")
troca("""       cpuRelogioEscala(ameacaRespeito,dif)-
       cpuRelogioEscala(tonturaPressao,dif)+""",
      """       cpuRelogioEscala(ameacaRespeito/4,dif)-
       cpuRelogioEscala(tonturaPressao,dif)+""")
troca("cpuRelogioEscala(4*ameacaRespeito,dif)+",
      "cpuRelogioEscala(ameacaRespeito,dif)+ /* 0.136.0 quartos */")
troca("cpuRelogioEscala(4*ameacaRespeito,dif)-",
      "cpuRelogioEscala(ameacaRespeito,dif)- /* 0.136.0 quartos */")
troca("cpuRelogioEscala(2*ameacaRespeito,dif)",
      "cpuRelogioEscala(ameacaRespeito/2,dif)", vezes=6)
troca("8*ameacaRespeito+8*tonturaCuidado-",
      "2*ameacaRespeito+8*tonturaCuidado- /* 0.136.0 quartos */")

# cancelamento pago economiza (castigo/chip mandam)
troca("""   /* CPU emenda combo no cancelamento (0.3.6, por dificuldade) */
   if(podeCancelar(l)&&dist<72){""",
"""   /* CPU emenda combo no cancelamento (0.3.6, por dificuldade) */
   /* 0.136.0 cancelamento PAGO economiza (paridade
    * R36S v2.16.0): emendar por 20/25 derrubando o
    * super/SDM pronto desconta, nunca veto;
    * castigo/oki e fechamento (chip) mandam e
    * zeram; emenda de garra etapa 2/3 e o reserva
    * soco/chute sao gratis e nao descontam */
   int ecoCancel=(fechamento||o->tonto>0||
    o->guardaQuebrada>0||o->quedaTimer>0)?0:
    cpuRecursoEconomia(idx,l->quem==4?25:20);
   if(podeCancelar(l)&&dist<72){""")
troca("""    else if(l->quem==0&&l->garraEtapa==0&&l->energia>=20&&
            rand()%100<(dif==0?15:dif==1?35:55)){""",
"""    else if(l->quem==0&&l->garraEtapa==0&&l->energia>=20&&
            rand()%100<cpuRecursoAjusta(
             dif==0?15:dif==1?35:55,0,ecoCancel,dif,
             0,-4,90)){ /* 0.136.0 garra paga economiza */""")
troca("rand()%100<(dif==0?20:dif==1?40:65)){",
      """rand()%100<cpuRecursoAjusta(
       dif==0?20:dif==1?40:65,0,ecoCancel,dif,0,-4,90)){
       /* 0.136.0 cancel pago economiza */""", vezes=5)

MAIN.write_text(D)
print("main.c 0.136.0 aplicado")
