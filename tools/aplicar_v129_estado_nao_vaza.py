#!/usr/bin/env python3
"""Aplica 0.129.0 ESTADO DA LUTA NAO VAZA / PAUSA LIMPA
ENTRADA (paridade Mobile 0.129.0/0.130.0 e R36S
v2.07.0) sobre a 0.128.0. So estado/leitura: nenhum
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
troca("/* 3DS 0.128.0 (DARKNESS 1/6: CORPO NA DIRECAO D",
      """/* 3DS 0.129.0 (ESTADO DA LUTA NAO VAZA / PAUSA
 * LIMPA A ENTRADA -- paridade Mobile 0.129.0/
 * 0.130.0 e R36S v2.07.0, auditoria pos-6/6,
 * partes dificeis primeiro; desenho novo do
 * Batuta 2/6 e poses restantes do Darkness
 * dependem de folha aprovada pelo Guigo).
 * Bugs provados na 0.128.0: (1) o K.O. armava
 * shake=6.5/impactoFlash=90 e os dois so decaem
 * na fase LUTANDO -- no FIM_ROUND (100f) e na
 * INTRO do round seguinte (75f) o flash ficava
 * congelado na tela e a cena tremia em magnitude
 * cheia, com as faiscas do K.O. paradas no ar;
 * prepararRound nao zerava shake/flash/faiscas/
 * camera, entao revanche/etapa nova nascia com
 * residuo da luta anterior. (2) Pausar nao limpava
 * a entrada pendente: buffer de 8f, leitor do
 * super (superSeq/Timer) e toque duplo do dash
 * atravessavam a pausa -- apertou, pausou por
 * minutos, voltou e o golpe/dash/super velho
 * executava (PvP idem, host e convidado).
 * (3) O attract zerava desafiosAtivo/
 * sobrevivenciaAtivo sem guardar/restaurar e
 * saia com shake/flash/faiscas/aviso da demo.
 * (4) Sessao nova de Treino herdava recorde/
 * ultimo combo/historico da sessao anterior;
 * reposicionarDesafio/treinoResetarPosicao e
 * replaySair vazavam o mesmo residuo visual.
 * Agora limparResiduoLuta() zera shake/flash/
 * faiscas/camera/buffer/entrada/toque do dash/
 * etapa do super no prepararRound, nos resets
 * do treino/desafios, na saida do attract e do
 * replay; decairVisualFim() decai flash/shake/
 * particulas no FIM_ROUND/FIM_LUTA (depois do
 * hitstop do K.O., que segue congelando tudo);
 * pausar chama limparEntradaPendente() (buffer+
 * leitor do super+dash dos dois lados; reversal
 * armado/escape/plano da CPU congelam como
 * sempre); attract guarda/restaura desafios/
 * sobrevivencia; sessao nova de Treino zera
 * recorde/ultimo/historico e reiniciar da pausa
 * mantem o recorde da sessao. Aviso do
 * Assombrado NAO zera no round (e armado antes
 * do prepararRound de proposito). So estado/
 * leitura: frame data/dano/caixas/custos/
 * balanceamento/super canonico (70) intactos,
 * PvP v3 sem campo novo (SNAP_TAM 201; shake/
 * flash ja viajavam no snapshot e agora decaem
 * no host igual pro convidado), nenhum PNG novo
 * (gfx.zip 397, SystemMode 64MB, RGBA5551,
 * linear ~27MB<32MB), desenho D/HUD retrato
 * Opcao A/logo/banner/icone/magrinho/uma skin/
 * sem raposa/bola roxa/Darkness so garra
 * penultimo + Assombrado chefao intactos.
 * Honestidade: nada de desenho novo -- segue
 * recombinacao fina das poses aprovadas + folha
 * D, nao desenho a mao quadro a quadro padrao
 * KOF 2002, nao e 100% nem igual ao video ainda;
 * restam folha nova do Darkness/Batuta 2/6,
 * vozes reais, rastreador/espacos, subir em
 * bloco/CI/aparelho real. Teste novo
 * tools/test_estado_nao_vaza.py. Sem devkitARM
 * local o .cia so sai no CI + 3DS real -- ainda
 * nao e a vez do Guigo testar, sem upload). */
/* 3DS 0.128.0 (DARKNESS 1/6: CORPO NA DIRECAO D""")
troca('#define VERSAO_JOGO "0.128.0"',
      '#define VERSAO_JOGO "0.129.0"')

# 2) camera sobe pra perto do shake (helper usa)
troca("static int frameCena=0; /* relogio visual: congela no hitstop */",
      """static int frameCena=0; /* relogio visual: congela no hitstop */
static float camZoom=1.0f,camOffX=0,camOffY=0; /* 0.129.0
 * subiu pra ca: limparResiduoLuta zera a camera no round */
static float camZoomSuave=1.0f,camOffXSuave=0;""")
troca("""static float camZoom=1.0f,camOffX=0,camOffY=0;
static float camZoomSuave=1.0f,camOffXSuave=0;
#define SX(v)""", "#define SX(v)")

# 3) helpers depois de entradaHeldBruta
troca("""static u32 entradaHeldBruta[2]={0,0}; /* 0.70.0 bruto: idade/hop */""",
      """static u32 entradaHeldBruta[2]={0,0}; /* 0.70.0 bruto: idade/hop */
/* 0.129.0 ESTADO NAO VAZA: residuo visual/entrada da luta
 * anterior nao entra no round/reset seguinte (shake/flash
 * do K.O., faiscas paradas, camera fora do centro, buffer,
 * toque do dash, etapa/leitor do super). Aviso do
 * Assombrado fica: e armado antes do prepararRound. */
static void limparResiduoLuta(void){
 shake=0;impactoFlash=0;
 for(int i=0;i<90;i++)faiscas[i].vida=0;
 camOffXSuave=0;camOffX=0;camOffY=0;
 comboDono=0;superQuem=0;superSdm=0;
 for(int i=0;i<2;i++){
  bufDownF[i]=0;bufHeldF[i]=0;bufTimerF[i]=0;
  entradaHeld[i]=0;entradaHeldBruta[i]=0;
  ultimoToqueDirF[i]=0;ultimoToqueFrameF[i]=-99;
  lut[i].superEtapa=0;lut[i].superDanoTotal=0;
  lut[i].superPct=0;lut[i].superContra=0;
  lut[i].superSeq=0;lut[i].superSeqTimer=0;}}
/* 0.129.0 pausar limpa a entrada pendente dos dois lados
 * (buffer 8f + leitor do super + toque duplo do dash):
 * apertou, pausou, voltou e o golpe velho nao executa.
 * Reversal armado/escape/plano da CPU congelam. */
static void limparEntradaPendente(void){
 for(int i=0;i<2;i++){
  bufDownF[i]=0;bufHeldF[i]=0;bufTimerF[i]=0;
  ultimoToqueDirF[i]=0;ultimoToqueFrameF[i]=-99;
  lut[i].superSeq=0;lut[i].superSeqTimer=0;}}""")

# 4) decairVisualFim depois de atualizarParticulas
troca("""  else if(pt->tipo==1||pt->tipo==3)pt->vx*=0.86f;}}""",
      """  else if(pt->tipo==1||pt->tipo==3)pt->vx*=0.86f;}}
/* 0.129.0 flash/shake/particulas decaem tambem no
 * FIM_ROUND/FIM_LUTA: antes so decaiam lutando e o K.O.
 * deixava flash congelado + tremor cheio + faiscas no ar
 * por 100f de anuncio e 75f da intro seguinte. */
static void decairVisualFim(void){
 if(impactoFlash>0)impactoFlash-=9;
 if(shake>0)shake-=0.45f;
 atualizarParticulas();}""")

# 5) prepararRound zera residuo
troca(""" bufTimerF[0]=bufTimerF[1]=0;
 bufDownF[0]=bufDownF[1]=0;}""",
      """ limparResiduoLuta();} /* 0.129.0 sem residuo do round */""")

# 6) sessao nova de treino zera recorde/ultimo/historico
troca("""static void iniciarLuta(void){
 chefaoAtivo=0;""",
      """static void iniciarLuta(void){
 /* 0.129.0 sessao nova de Treino (veio da selecao, nao
  * da pausa) zera recorde/ultimo combo/historico;
  * reiniciar da pausa mantem o recorde da sessao */
 if(modo==MODO_TREINO&&tela!=TELA_LUTA&&!replayAtivo){
  treinoComboDano=0;treinoComboRecorde=0;
  treinoUltimoDano=0;treinoUltimoHits=0;histTotal=0;}
 chefaoAtivo=0;""")

# 7) attract guarda/restaura desafios/sobrevivencia + residuo
troca("static int attractPontosIniSalvo=0,attractRodada=0;",
      """static int attractPontosIniSalvo=0,attractRodada=0;
static int attractDesafiosSalvo=0,attractSobrevSalvo=0; /* 0.129.0 */""")
troca(""" attractPontosIniSalvo=pontosEtapaInicio;
 modo=MODO_VERSUS;""",
      """ attractPontosIniSalvo=pontosEtapaInicio;
 attractDesafiosSalvo=desafiosAtivo; /* 0.129.0 */
 attractSobrevSalvo=sobrevivenciaAtivo;
 modo=MODO_VERSUS;""")
troca(""" modo=attractModoSalvo;chefaoAtivo=0;vsPendente=0;""",
      """ modo=attractModoSalvo;chefaoAtivo=0;vsPendente=0;
 desafiosAtivo=attractDesafiosSalvo; /* 0.129.0 */
 sobrevivenciaAtivo=attractSobrevSalvo;
 assombradoAviso[0]=assombradoAviso[1]=0;
 limparResiduoLuta(); /* demo nao vaza pra proxima luta */""")

# 8) resets do treino/desafios sem residuo
troca(""" comboHits=comboTimer=0;hitstop=0;superCongelada=0;
 treinoComboDano=0;
 somTocar(SOM_MENU_CONFIRMAR,-1);}""",
      """ comboHits=comboTimer=0;hitstop=0;superCongelada=0;
 treinoComboDano=0;limparResiduoLuta(); /* 0.129.0 */
 somTocar(SOM_MENU_CONFIRMAR,-1);}""")
troca(""" comboHits=comboTimer=0;hitstop=0;superCongelada=0;
 treinoComboDano=0;treinoPuloTimer=40;""",
      """ comboHits=comboTimer=0;hitstop=0;superCongelada=0;
 treinoComboDano=0;limparResiduoLuta(); /* 0.129.0 */
 treinoPuloTimer=40;""")

# 9) pausa limpa entrada (local, host PvP, convidado)
troca(""" if(down&KEY_START&&fase!=FASE_FIM_LUTA){pausado=!pausado;pausaSel=0;mostrandoComandos=0;
  somTocar(pausado?SOM_MENU_CONFIRMAR:SOM_MENU_VOLTAR,-1);}""",
      """ if(down&KEY_START&&fase!=FASE_FIM_LUTA){pausado=!pausado;pausaSel=0;mostrandoComandos=0;
  if(pausado)limparEntradaPendente(); /* 0.129.0 */
  somTocar(pausado?SOM_MENU_CONFIRMAR:SOM_MENU_VOLTAR,-1);}""")
troca("""   if(fase!=FASE_FIM_LUTA&&pausado!=pvpPausaDesejada){
    pausado=pvpPausaDesejada;pausaSel=0;mostrandoComandos=0;""",
      """   if(fase!=FASE_FIM_LUTA&&pausado!=pvpPausaDesejada){
    pausado=pvpPausaDesejada;pausaSel=0;mostrandoComandos=0;
    if(pausado)limparEntradaPendente(); /* 0.129.0 */""")
troca(""" if(pausaNova&&!pausado){pausaSel=0;mostrandoComandos=0;}""",
      """ if(pausaNova&&!pausado){pausaSel=0;mostrandoComandos=0;
  limparEntradaPendente();remotoDown=0;} /* 0.129.0 */""")

# 10) decaimento visual nas fases finais
troca(""" if(fase==FASE_FIM_ROUND){
  if(hitstop>0){hitstop--; /* 0.19.0 K.O.: congela TUDO */
   return;}""",
      """ if(fase==FASE_FIM_ROUND){
  if(hitstop>0){hitstop--; /* 0.19.0 K.O.: congela TUDO */
   return;}
  decairVisualFim(); /* 0.129.0 flash/shake/faiscas caem */""")
troca(""" if(fase==FASE_FIM_LUTA){
  if(modo==MODO_PVP){ /* revanche so com os dois apertando A */""",
      """ if(fase==FASE_FIM_LUTA){
  decairVisualFim(); /* 0.129.0 idem na pose do vencedor */
  if(modo==MODO_PVP){ /* revanche so com os dois apertando A */""")

# 11) replaySair sem shake/faiscas da gravacao
troca(""" hitstop=0;impactoFlash=0;pausado=0;
 mostrandoComandos=0;
 if(replayVeioDaBiblioteca){""",
      """ hitstop=0;pausado=0;
 limparResiduoLuta(); /* 0.129.0 shake/faiscas nao vazam */
 mostrandoComandos=0;
 if(replayVeioDaBiblioteca){""")

assert s != orig
p.write_text(s)
print("0.129.0 aplicado:", len(orig), "->", len(s))
