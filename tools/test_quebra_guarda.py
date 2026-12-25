#!/usr/bin/env python3
"""Teste focado 0.38.0 QUEBRA DE GUARDA (guard crush): formula
do dreno espelhada + asserts no fonte (padrao dos outros
test_*.py), HUD sem cobrir retrato/nome/chips, snapshot PvP
aditivo no fim, som proprio, gfx.zip 340 e SystemMode 64MB.
Nao substitui build verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
audio_h = (BASE / "source/audio.h").read_text()
audio_c = (BASE / "source/audio.c").read_text()
readme = (BASE / "README.md").read_text()


def dreno(dano, perfeita=False):
    d = (dano * 16 + 5) // 10
    d = max(4, min(22, d))
    return d // 2 if perfeita else d


# dano*1.6 com min 4 / max 22; defesa perfeita metade
assert dreno(2) == 4 and dreno(4) == 6 and dreno(8) == 13
assert dreno(13) == 21 and dreno(18) == 22 and dreno(30) == 22
assert dreno(8, True) == 6 and dreno(18, True) == 11
# pressao de chutes (dano 8) quebra em 8 defesas seguidas;
# soco fraco (4) demora bem mais: defender nao e infinito,
# mas tambem nao quebra em 2 golpes
for dano, golpes in ((8, 8), (4, 17), (18, 5)):
    guarda, n = 100, 0
    while guarda > 0:
        guarda -= dreno(dano)
        n += 1
    assert n == golpes, (dano, n)
# regeneracao: 120f de espera + 1 a cada 3f (55 -> 100 em
# 120 + 45*3 = 255f, ~4,25s sem defender golpe)
espera, guarda, frames = 0, 55, 0
while guarda < 100:
    frames += 1
    espera += 1
    if espera > 120 and espera % 3 == 0:
        guarda += 1
assert frames == 255, frames
print("formula: dreno min4/max22, perfeita metade, quebra em "
      "5-17 defesas, regen 55->100 em 255f")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "int guarda,guardaEspera,guardaQuebrada;",
    "l->guarda=100;l->guardaEspera=0;l->guardaQuebrada=0;",
    "int dreno=(dano*16+5)/10;if(dreno<4)dreno=4;if(dreno>22)dreno=22;",
    "if(perfeita)dreno/=2;",
    "else l->hp-=dano>4?1:0; /* chip continua (perfeita zera) */",
    "if(modo==MODO_TREINO)l->guarda=1;",          # treino nao quebra
    "l->guarda=55;l->guardaQuebrada=69;",          # volta 55, tonto 69f
    "guardaQuebradaTimerAviso=54;",
    "if(idx==1)somarPontos(200); /* 0.38.0 quebrou a guarda */",
    "l->tauntTimer==0&&l->pousoTimer==0&&l->guardaQuebrada==0&&",
    "l->quedaTimer>0||l->quedaPendente||l->guardaQuebrada>0||",
    "if(l->guardaEspera>120&&l->guardaEspera%3==0)l->guarda++;",
    "static const int chCancelaBaixa[3]={30,55,80};",
    "int pressao=(o->guarda<30&&o->guardaQuebrada==0)||",
    '"GUARDA QUEBRADA!"',
    '"Quebra de guarda: defender drena; zerou, tonto ~1s"',
    '"Treino grava o boneco · Sobrevivência cura ao vencer"',
    '"Guarda %d/100 · esquiva %s+%s pronta"',
    # HUD: barra fina y57..62, retrato comeca 62, nome 64, chips 150
    "rectM(x,57,w,5,CORA(10,8,20,205));",
    "retratoM(lut[0].quem,lut[0].skin,24,62,80,80,0,COR(250,204,21))",
    "rectM(110,64,278,42,CORA(3,2,12,178)); /* placa do nome */",
    "caixaM(x,150,largChip,42",
):
    assert trecho in main, trecho
# agarrão (altura 3) nao defende nem drena: def exige altura!=3
# e o dreno mora dentro do ramo def
assert "def=altura!=3&&tras" in main
assert "def=altura!=3&&l->iaAcao==2" in main
assert main.index("if(def){") < main.index("int dreno=")
# snapshot aditivo DEPOIS do campo da 0.37.0, nos dois lados
assert (main.index("put8(recAereaTimerAviso)")
        < main.index("put8(guardaQuebradaTimerAviso)")
        < main.index("put8(lut[0].guardaQuebrada)"))
assert (main.index("else recAereaTimerAviso=0;")
        < main.index("if(p+5<len){int avisoAntes"))
assert "lut[0].guarda=lut[1].guarda=100;" in main  # host antigo
print("main.c: medidor/dreno/quebra/regen/CPU/HUD/textos/"
      "snapshot aditivo ok")

assert "SOM_GUARDA_QUEBRADA" in audio_h
for trecho in ("static Som guardaQuebradaSom;",
               "guardaQuebradaSom=fecharRender(&r);",
               "if(guardaQuebradaSom.buf)linearFree(guardaQuebradaSom.buf);",
               "if(tipo==SOM_GUARDA_QUEBRADA)s=&guardaQuebradaSom;"):
    assert trecho in audio_c, trecho
assert "0.38.0 (QUEBRA DE GUARDA" in readme
assert "173–175" in readme
print("audio/README: som proprio + entrada 0.38.0 ok")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
    assert z.testzip() is None
assert "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf").read_text()
for nome in ("173-guarda-baixa-alex-batuta.png",
             "174-guarda-quebrada-mushi-alex.png",
             "175-cpu-guarda-baixa-nuscas-darkness.png"):
    assert (BASE / "renders" / nome).exists(), nome
print("test_quebra_guarda: OK (gfx.zip 340, SystemMode 64MB, "
      "renders 173-175)")
