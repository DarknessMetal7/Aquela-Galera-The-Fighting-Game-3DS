#!/usr/bin/env python3
"""Passe visual "refazer apresentacao igual ao video"
(2026-12-22, so 3DS, local): cena Darkness x Batuta na
Usina primeiro -- lutador 382, Usina quente com
profundidade (fornalhas, neon, canos, lampadas,
engrenagens, passarela, plateia visivel atras da grade,
reflexo quente no piso), HUD fino (vida 22, retrato 52,
timer 62x46, energia 20), combo com numero enorme +
frase do narrador, PRIMEIRO GOLPE em faixa vermelha,
impacto maior no mesmo pool. So codigo deterministico
(frameCena), sem atlas/PNG/heap novo, mecanicas/clips/
frame data/PvP intactos. Nao prova aparelho/CI/60fps
nem declara igual ao video: captura real + lado a lado
em capturas-reais/2026-12-22-video-x-3ds-lado-a-lado.png.
"""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("lutador 382 (~170px/240), so desenho",
    "return 382.0f*" in main)
chk("Usina sem veu escuro, luz quente central",
    "idx==1?6:52" in main and "CORA(255,190,105,idx==1?34:13)" in main)
chk("fornalhas + neon + lampadas + canos",
    "fornalhas quentes" in main and "lampadas quentes penduradas" in main
    and "cano do teto" in main)
chk("engrenagens + passarela de profundidade",
    "engrenagens girando devagar" in main and "passarela" in main)
chk("plateia visivel (base 446/424, nao 578/602 fora da tela)",
    "float base=fileira?446:424;" in main
    and "base=fileira?602:578" not in main)
chk("reflexo quente forte no piso",
    "int alfa=150-seg*40; /* reflexo quente no piso */" in main)
chk("halo de presenca + luz quente no sprite",
    "haloA=74-alt*30" in main
    and "tintCor=COR(255,238,220);float tintForca=0.07f" in main)
chk("HUD fino: vida 22, retrato 52, timer 62x46, energia 20",
    "w=400,y=10,h=22" in main
    and "retratoM(lut[0].quem,lut[0].skin,24,46,52,52" in main
    and "caixaM(449,4,62,46" in main
    and "ey=506,eh=20" in main)
chk("combo numero enorme + frase do narrador",
    "numCombo" in main and "tierCombo==2?100:tierCombo==0?68:84" in main
    and '"COMBINAÇÃO DE %d GOLPES!"' in main)
chk("PRIMEIRO GOLPE em faixa vermelha grande",
    "paralelogramoM(480-215,pyPg-38,430,50,30,CORA(185,28,28,225))" in main)
chk("impacto maior, mesmo pool de 90",
    "float comp=(24+prog*24)*tamNuc*camZoom;" in main
    and "espinho vertical da estrela de impacto" in main
    and "for(int i=0;i<90;i++){Faisca*pt=&faiscas[i];" in main)
chk("menu trio proporcao uniforme 330 (0.162.0)",
    "logoEmM(288,100,212);" in main
    and "frameIdleClip(0,0),754,540,330" in main)
chk("sem atlas novo: cenarios seguem 3 PNGs do atlas",
    (BASE / "gfx/cenarios.t3s").read_text().count(".png") == 3)
print("test_visual_video_2026_12_22:",
      "OK" if not falhas else f"FALHAS {falhas}")
raise SystemExit(1 if falhas else 0)
