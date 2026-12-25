#!/usr/bin/env python3
"""Teste focado 2026-12-22 TOUCH + C-STICK (3DS):
extrai ctlBotao/traduzirControles/touchBotaoEm/
cstickAcao e o save RFCT1 do proprio source/main.c,
compila num harness C no host e roda: grade touch
A/B/X/Y/L/R (cantos, vao entre botoes, fora da grade),
C-stick esquerda=soco/garra direita=chute cima=
provocacao baixo=especial com deadzone/histerese e
eixo dominante (diagonal nao dobra golpe), injecao
pelo botao fisico da acao respeitando remapeio (soco
no L: C-stick esquerda vira L fisico -> soco logico,
sem direcional junto), roundtrip RFCT1, corrompido/
fora de faixa rejeita e cai no .bak, sem arquivo
mantem ligado/ligado. Nao substitui build verde nem
teste no Old/New 3DS real (C-stick/touch so no aparelho).
"""
import subprocess
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()

assert '#define VERSAO_JOGO "0.162.0"' in main  # sem bump
assert "hidCstickRead(&cs)" in main
assert "hidTouchRead(&tp)" in main and "KEY_TOUCH" in main
assert "Touch (tela de baixo)" in main
assert "C-stick (New 3DS)" in main
assert "esq. soco/garra · dir. chute · cima provocação · baixo especial" in main
assert "BOTÕES TOUCH (vale o remapeio):" in main
assert "carregarTouchCstick(); /* 2026-12-22 RFCT1 */" in main
assert "touch" in readme.lower() and "C-stick" in readme
# C-stick nunca injeta direcional (nao conflita movimento)
ini = main.index("static int cstickAcao(")
fim = main.index("static int pausaSel=0")
assert "KEY_LEFT" not in main[ini:fim]
assert "KEY_RIGHT" not in main[ini:fim]
# injecao so na luta, fora de replay/demonstracao
assert "if(tela==TELA_LUTA&&!replayAtivo&&!attractAtivo){" in main

ini = main.index("/* 0.52.0 CONTROLES: 6 acoes")
fim = main.index("static int pausaSel=0")
bloco_ctl = main[ini:fim]
ini = main.index("/* 0.51.0 save robusto")
fim = main.index("static void registrarPontos(void)")
bloco_save = main[ini:fim].replace("sdmc:/", "/tmp/rftc-")
ini = main.index("/* 2026-12-22 touch/C-stick em arquivo")
fim = main.index("/* 0.146.0 zeradas do Arcade")
bloco_rfct = main[ini:fim].replace("sdmc:/", "/tmp/rftc-")

HARNESS = r"""
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
enum { KEY_A=1,KEY_B=2,KEY_SELECT=4,KEY_START=8,KEY_RIGHT=16,
 KEY_LEFT=32,KEY_UP=64,KEY_DOWN=128,KEY_R=256,KEY_L=512,
 KEY_X=1024,KEY_Y=2048,KEY_TOUCH=1<<20 };
#define N_PONTOS 8
#define N_SELECAO 7
static int placarQuem[N_PONTOS]={0,1,4,5,2,3,6,0};
static int placarPontos[N_PONTOS]={50000,42000,35000,28000,
 22000,16000,10000,5000};
static int optTempo=60,optDificuldade=1,optSom=1,optMusica=1;
static int optCenario=0,optHitbox=0;
static int attractAtivo=0,attractDifSalva=1,attractCenarioSalvo=1;
static int slotAtivo;
BLOCO_CTL
BLOCO_SAVE
BLOCO_RFCT
#define CHECA(x) do{if(!(x)){printf("FALHOU linha %d: %s\n",\
 __LINE__,#x);return 1;}}while(0)
static void escreve(const char*c,const char*t){
 FILE*f=fopen(c,"w");fputs(t,f);fclose(f);}
int main(void){
 u32 d,h;
 /* 1 grade touch: centros A B X / Y L R */
 CHECA(touchBotaoEm(56,110)==0);   /* A */
 CHECA(touchBotaoEm(160,110)==1);  /* B */
 CHECA(touchBotaoEm(264,110)==2);  /* X */
 CHECA(touchBotaoEm(56,172)==3);   /* Y */
 CHECA(touchBotaoEm(160,172)==4);  /* L */
 CHECA(touchBotaoEm(264,172)==5);  /* R */
 /* cantos inclusivos e vaos/fora recusados */
 CHECA(touchBotaoEm(6,82)==0&&touchBotaoEm(105,137)==0);
 CHECA(touchBotaoEm(313,199)==5);
 CHECA(touchBotaoEm(106,110)==-1); /* vao entre A e B */
 CHECA(touchBotaoEm(56,140)==-1);  /* vao entre fileiras */
 CHECA(touchBotaoEm(160,60)==-1);  /* cabecalho nao e botao */
 CHECA(touchBotaoEm(160,215)==-1); /* rodape nao e botao */
 CHECA(touchBotaoEm(0,0)==-1&&touchBotaoEm(319,239)==-1);
 /* 2 C-stick: direcoes do Guigo */
 CHECA(cstickAcao(-100,0,-1)==CTL_SOCO);
 CHECA(cstickAcao(100,0,-1)==CTL_CHUTE);
 CHECA(cstickAcao(0,100,-1)==CTL_TAUNT);
 CHECA(cstickAcao(0,-100,-1)==CTL_ESP);
 /* deadzone: parado/tremida nao ataca */
 CHECA(cstickAcao(0,0,-1)==-1);
 CHECA(cstickAcao(30,-30,-1)==-1);
 CHECA(cstickAcao(-54,0,-1)==-1);
 CHECA(cstickAcao(-55,0,-1)==CTL_SOCO);
 /* histerese: segurado solta so abaixo de 34 */
 CHECA(cstickAcao(-40,0,CTL_SOCO)==CTL_SOCO);
 CHECA(cstickAcao(-34,0,CTL_SOCO)==CTL_SOCO);
 CHECA(cstickAcao(-33,0,CTL_SOCO)==-1);
 CHECA(cstickAcao(0,40,CTL_TAUNT)==CTL_TAUNT);
 CHECA(cstickAcao(0,20,CTL_TAUNT)==-1);
 /* diagonal: eixo dominante, um golpe so */
 CHECA(cstickAcao(-100,-60,-1)==CTL_SOCO);
 CHECA(cstickAcao(-60,-100,-1)==CTL_ESP);
 CHECA(cstickAcao(90,90,-1)==CTL_CHUTE);
 /* 3 injecao = botao fisico da acao, sem direcional */
 for(int i=0;i<6;i++)ctlBotao[i]=i;
 traduzirControles(CTL_KEY[ctlBotao[CTL_SOCO]],
  CTL_KEY[ctlBotao[CTL_SOCO]],&d,&h);
 CHECA(d==KEY_A&&h==KEY_A);
 traduzirControles(CTL_KEY[ctlBotao[CTL_ESP]],
  CTL_KEY[ctlBotao[CTL_ESP]],&d,&h);
 CHECA(d==KEY_X&&h==KEY_X); /* especial neutro, sem baixo */
 traduzirControles(CTL_KEY[ctlBotao[CTL_TAUNT]],
  CTL_KEY[ctlBotao[CTL_TAUNT]],&d,&h);
 CHECA(d==KEY_Y&&h==KEY_Y); /* provocacao, sem cima/MAX */
 /* remapeio vale: soco no L -> C-stick esquerda = L fisico */
 girarBotao(CTL_SOCO,1);girarBotao(CTL_SOCO,1);
 girarBotao(CTL_SOCO,1);girarBotao(CTL_SOCO,1);
 CHECA(ctlBotao[CTL_SOCO]==4);
 CHECA(acaoDoBotaoFisico(4)==CTL_SOCO);
 traduzirControles(CTL_KEY[ctlBotao[CTL_SOCO]],
  CTL_KEY[ctlBotao[CTL_SOCO]],&d,&h);
 CHECA(d==KEY_A&&h==KEY_A);
 for(int i=0;i<6;i++)ctlBotao[i]=i;
 /* 4 RFCT1 roundtrip + padrao sem arquivo */
 remove(TOUCH_ARQ);remove(TOUCH_BAK);remove(TOUCH_TMP);
 optTouch=0;optCstick=0;salvarTouchCstick();
 optTouch=1;optCstick=1;carregarTouchCstick();
 CHECA(optTouch==0&&optCstick==0);
 optTouch=1;optCstick=0;salvarTouchCstick();
 salvarTouchCstick(); /* gira o bom pro .bak */
 /* 5 corrompido/fora de faixa rejeita e cai no .bak */
 {char corpo[256];int n=snprintf(corpo,sizeof(corpo),
   "RFCT1\nTOUCH 0 7\n");
  char arq[320];snprintf(arq,sizeof(arq),"%sCHK %08x\n",
   corpo,saveChecksum(corpo,n));escreve(TOUCH_ARQ,arq);}
 optTouch=0;optCstick=1;carregarTouchCstick();
 CHECA(optTouch==1&&optCstick==0); /* veio do .bak */
 escreve(TOUCH_ARQ,"lixo sem magic\n");
 remove(TOUCH_BAK);
 optTouch=1;optCstick=1;carregarTouchCstick();
 CHECA(optTouch==1&&optCstick==1); /* padrao fica */
 printf("touch+cstick+RFCT1: OK\n");return 0;}
"""
codigo = (HARNESS.replace("BLOCO_CTL", bloco_ctl)
          .replace("BLOCO_SAVE", bloco_save)
          .replace("BLOCO_RFCT", bloco_rfct))
with tempfile.TemporaryDirectory() as td:
    fonte = Path(td) / "harness.c"
    fonte.write_text(codigo)
    exe = Path(td) / "harness"
    subprocess.run(["gcc", "-std=gnu11", "-Wall", "-o", str(exe),
                    str(fonte)], check=True)
    r = subprocess.run([str(exe)], capture_output=True, text=True)
    print(r.stdout, end="")
    assert r.returncode == 0, r.stderr
print("test_touch_cstick: OK")
