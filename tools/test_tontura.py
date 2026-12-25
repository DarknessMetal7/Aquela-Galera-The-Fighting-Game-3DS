#!/usr/bin/env python3
"""Teste focado 0.50.0 TONTURA (dizzy estilo KOF): formula
do ganho/limiar/decaimento/mash espelhada com numeros +
asserts no fonte (padrao dos outros test_*.py), HUD sem
cobrir retrato/nome/chips, snapshot PvP aditivo no fim,
som proprio, gfx.zip 340 e SystemMode 64MB.
Nao substitui build verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
audio_h = (BASE / "source/audio.h").read_text()
audio_c = (BASE / "source/audio.c").read_text()
readme = (BASE / "README.md").read_text()


def ganho(dano, contra=False):
    g = (dano * 135 + 50) // 100  # round(dano*1,35)
    g = max(3, min(20, g))
    if contra:
        g = min(24, (g * 3 + 1) // 2)  # x1,5 teto 24
    return g


# ganho: piso 3, teto 20; contra-ataque x1,5 teto 24
assert ganho(1) == 3 and ganho(2) == 3 and ganho(4) == 5
assert ganho(5) == 7 and ganho(8) == 11 and ganho(12) == 16
assert ganho(17) == 20 and ganho(30) == 20
assert ganho(5, True) == 11 and ganho(8, True) == 17
assert ganho(12, True) == 24 and ganho(18, True) == 24

# limiares do elenco (quem: Darkness/Batuta/Nuscas/Piu/
# Mushi/Alex) + Assombrado jogavel/chefao
LIMIAR = {"Darkness": 100, "Batuta": 118, "Nuscas": 100,
          "Piu": 85, "Mushi": 105, "Alex": 95,
          "Assombrado": 105, "Chefao": 135}


def golpes_pra_tontar(limiar, dano):
    medidor, n = 0, 0
    while medidor < limiar:
        medidor += ganho(dano)
        n += 1
    return n


# chute do Darkness (8, ganho 11) sem decaimento no meio:
# Piu cai primeiro, Batuta e o chefao seguram bem mais
assert golpes_pra_tontar(LIMIAR["Piu"], 8) == 8
assert golpes_pra_tontar(LIMIAR["Alex"], 8) == 9
assert golpes_pra_tontar(LIMIAR["Darkness"], 8) == 10
assert golpes_pra_tontar(LIMIAR["Mushi"], 8) == 10
assert golpes_pra_tontar(LIMIAR["Batuta"], 8) == 11
assert golpes_pra_tontar(LIMIAR["Chefao"], 8) == 13
# soco (5, ganho 7) demora; especial (12, ganho 16) acelera
assert golpes_pra_tontar(LIMIAR["Piu"], 5) == 13
assert golpes_pra_tontar(LIMIAR["Chefao"], 5) == 20
assert golpes_pra_tontar(LIMIAR["Piu"], 12) == 6
assert golpes_pra_tontar(LIMIAR["Batuta"], 12) == 8
# combo soco5>chute8>especial12 com escala 100/90/80:
# danos finais 5/7/9, ganho total 7+9+12 = 28 por combo;
# 3 combos = 84 (Piu a 1 do limiar), o soco seguinte tonta
danos = [5, 8 * 90 // 100, 12 * 80 // 100]
assert danos == [5, 7, 9]
assert sum(ganho(d) for d in danos) == 28
assert 3 * 28 < LIMIAR["Piu"] <= 3 * 28 + ganho(5)
# contra-ataque no especial enche quase 1/4 do Darkness
assert ganho(12, True) == 24 and 4 * 24 < 100 <= 5 * 24
# anti-loop: cada tontura sofrida soma +25 ao limiar
assert golpes_pra_tontar(LIMIAR["Piu"] + 25, 8) == 10
assert golpes_pra_tontar(LIMIAR["Piu"] + 50, 8) == 13
print("formula: ganho 3..20 (contra teto 24), chute8 tonta "
      "Piu em 8 / Batuta 11 / chefao 13, combo 28, +25 anti-loop")

# decaimento: 150f sem acerto limpo, depois -1 a cada 3f
# (medidor 50 zera em 300f = 5s; hitstun/caido pausam)
espera, medidor, frames = 0, 50, 0
while medidor > 0:
    frames += 1
    espera += 1
    if espera > 150 and espera % 3 == 0:
        medidor -= 1
assert frames == 300, frames


# mash: cada aperto novo tira 4f, piso de 54f restantes
def mash_humano(passo):
    tonto, f = 132, 0
    while tonto > 0:
        f += 1
        if f % passo == 0 and tonto > 54:
            tonto = max(54, tonto - 4)
        tonto -= 1
    return f


assert mash_humano(10**9) == 132      # sem apertar: 2,2s
assert mash_humano(6) == 101          # 10 apertos/s
assert mash_humano(3) == 88           # 20 apertos/s
assert mash_humano(1) == 69           # teto: piso 54 + ~15f


def mash_cpu(intervalo):
    tonto, cd, f = 132, 1, 0  # primeiro aperto imediato
    while tonto > 0:
        f += 1
        cd -= 1
        if cd <= 0:
            if tonto > 54:
                tonto = max(54, tonto - 4)
            cd = intervalo
        tonto -= 1
    return f


# CPU em ritmo fixo canonico 18/12/8f (0.56.0, igual
# Mobile/R36S), sem rand; primeiro aperto apos o intervalo
assert mash_cpu(18) == 116 and mash_cpu(12) == 112
assert mash_cpu(8) == 104
print("decaimento 50->0 em 300f; mash humano 132->88-101f, "
      "CPU canonica 18/12/8f acorda 116/112/104f")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "#define TONTURA_PRIM_TETO 32",
    "int tontura,tonturaEspera,tonto,tonturaVezes,tonturaTrava;",
    "{100,118,100,85,105,95,105,95,120,88,100,85}",
    "((idx==1&&chefaoAtivo)?135:105)",
    "return base+25*lut[idx].tonturaVezes;",
    "int g=(dano*135+50)/100; /* round(dano*1,35) */",
    "if(g<3)g=3;if(g>20)g=20;",
    "if(contra){g=(g*3+1)/2;if(g>24)g=24;}",
    # so acerto limpo: agarrao/guarda quebrada/trava/K.O. fora
    "if(altura==3||l->guardaQuebrada>0||l->tonturaTrava||",
    "l->hp<=0)return 0; /* agarrao/guarda/K.O. nao enchem */",
    "l->tontura=lim;l->tonto=132;l->tonturaVezes++;",
    "if(idx==1)somarPontos(300); /* 0.50.0 causou a tontura */",
    "o->superDanoTotal*o->superPct/100:dano,",
    "aplicarTontura(idx,metade,0,altura); /* 0.50.0/0.56.0 canonico: armadura enche pelo dano aplicado, sem contra */",
    # apanhar tonto encerra + trava; defesa/escape nao saem
    "l->tonto=0;l->tontura=0;l->tonturaEspera=0;l->tonturaTrava=1;",
    "l->tonto==0){",
    "l->quedaTimer>0||l->quedaPendente||l->guardaQuebrada>0||",
    "l->tonto>0||l->esquivaTimer>0;} /* 0.75.0 rolando nao age */",
    # mash humano/PvP pelos inputs + CPU ritmo fixo sem rand
    "if(apertos&&l->tonto>54){l->tonto-=4*apertos;",
    "if(l->tonto<54)l->tonto=54;",
    "(optDificuldade==0?18:optDificuldade==1?12:8)",
    "else if(!humano&&modo!=MODO_TREINO&&fase==FASE_LUTANDO){",
    # decaimento 150f + -1/3f, sem decair hitstun/caido
    "if(l->tonturaEspera>150&&l->tonturaEspera%3==0&&",
    # CPU nao provoca tonto; reset total do round
    "o->tonto==0&& /* 0.50.0 nao provoca tonto */",
    "l->tontura=0;l->tonturaEspera=0;l->tonto=0;",
    "l->tonturaVezes=0;l->tonturaTrava=0;l->tonturaMashCd=0;",
    "lut[0].tonto=lut[1].tonto=0;tonturaTimerAviso=0;",
    # HUD: barrinha amarela y108 sob a placa do nome,
    # retrato 62, nome 64..106, subtitulo 122, chips 150
    "rectM(tx,108,tw,5,CORA(10,8,20,205));",
    "float tx=idx==0?110:572,tw=278;",
    "retratoM(lut[0].quem,lut[0].skin,24,62,80,80,0,COR(250,204,21))",
    "rectM(110,64,278,42,CORA(3,2,12,178)); /* placa do nome */",
    "caixaM(x,150,largChip,42",
    # estrelas por codigo + aviso + comandos + tela de baixo
    "for(int e2=0;e2<(l->tonto>0?4:3);e2++){",
    '"TONTURA!"',
    '"Tontura: barra amarela enche; tonto, aperte botões"',
    '"TONTO! aperte botões/direções p/ acordar"',
    '"Tontura %d/%d na barra amarela"',
):
    assert trecho in main, trecho
# defendido nao enche: aplicarTontura so no ramo limpo e
# na armadura, nunca dentro do ramo def (antes do else)
assert main.index("if(def){") < main.index("int dreno=")
assert main.count("aplicarTontura(idx,") == 2
# snapshot aditivo DEPOIS do campo da 0.41.0, nos dois lados
assert (main.index("put8(empurraoTimerAviso)")
        < main.index("put8(tonturaTimerAviso)")
        < main.index("put16(lut[0].tontura)"))
assert (main.index("else empurraoTimerAviso=0;")
        < main.index("if(p+10<len){int avisoAntes=tonturaTimerAviso;"))
assert "lut[0].tonto=lut[1].tonto=0;" in main  # host antigo
print("main.c: medidor/ganho/limiares/disparo/mash/decaimento/"
      "trava/CPU/HUD/estrelas/textos/snapshot aditivo ok")

assert "SOM_TONTURA" in audio_h
for trecho in ("static Som tonturaSom;",
               "tonturaSom=fecharRender(&r);",
               "if(tonturaSom.buf)linearFree(tonturaSom.buf);",
               "else if(tipo==SOM_TONTURA)s=&tonturaSom;"):
    assert trecho in audio_c, trecho
assert "0.50.0 (TONTURA" in readme
assert "215–217" in readme
print("audio/README: som proprio + entrada 0.50.0 ok")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
    assert z.testzip() is None
assert "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf").read_text()
for nome in ("215-tontura-alex-darkness.png",
             "216-tontura-limiares-elenco.png",
             "217-tontura-mash-tela-baixo.png"):
    assert (BASE / "renders" / nome).exists(), nome
print("test_tontura: OK (gfx.zip 340, SystemMode 64MB, "
      "renders 215-217)")
