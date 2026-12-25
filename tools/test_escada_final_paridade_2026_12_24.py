#!/usr/bin/env python3
"""Teste focado 0.210.0 ESCADA/FINAL paridade Mobile
2026-12-24: compara a escada do Arcade e a sequencia
de final do 3DS com o Mobile (leitura), simula a
escada de time nova (2v2/3v3, pool sem repetir fora
do seu time, Darkness ancora penultimo, final so
Sombras com o ultimo forte) e a maquina do final
(cutscene 5/6/5/4,5s -> tela FINAL -> pontuacoes,
B pula pra FINAL). Nao substitui build verde nem
zerar no 3DS real."""
import random
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
mobile = (BASE.parent / "mobile/app/src/main/java/br/com/"
          "darknessmetal7/guigofighters/MainActivity.kt"
          ).read_text()
ESTILOS = [0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11]
DARKNESS, SOMBRA = 0, 6

assert '#define VERSAO_JOGO "0.211.0"' in main  # pino 17:04 fichas time

# --- Mobile: a referencia lida, nao decorada ---
assert "val etapas = when (formatoN) { 1 -> pool.size + 1" in mobile
assert "2 -> 3; else -> 2 }" in mobile
assert "List(formatoN) { ASSOMBRADO_IDX }" in mobile
assert "listOf(5f, 6f, 5f, 4.5f)" in mobile

# --- escada de time espelhada (montarEscadaArcadeTime) ---
def montar(tam, time_jog, etapa1_mostrada, rng):
    total = 3 if tam == 2 else 2
    pool = [q for q in ESTILOS
            if q != DARKNESS and q not in time_jog]
    rng.shuffle(pool)
    usado, pos, times = set(), 0, [[None] * tam
                                   for _ in range(total)]
    for k, q in enumerate(etapa1_mostrada):
        if q in pool and q not in usado:
            times[0][k] = q
            usado.add(q)
    for k in range(tam):
        if times[0][k] is None:
            while pool[pos % len(pool)] in usado:
                pos += 1
            times[0][k] = pool[pos % len(pool)]
            usado.add(times[0][k])
            pos += 1
    for etapa in range(1, total):
        do_pool = tam - 1 if etapa == total - 1 else tam
        for k in range(do_pool):
            while pool[pos % len(pool)] in usado:
                pos += 1
            times[etapa][k] = pool[pos % len(pool)]
            usado.add(times[etapa][k])
            pos += 1
        if etapa == total - 1:
            times[etapa][tam - 1] = DARKNESS
    return times, [SOMBRA] * tam

for tam in (2, 3):
    for seed in range(400):
        rng = random.Random(seed * 7 + tam)
        time_jog = rng.sample(ESTILOS + [SOMBRA], tam)
        # etapa 1 mostrada: sorteio antigo sem Darkness/Sombra
        mostrada = rng.sample([q for q in ESTILOS
                               if q != DARKNESS], tam)
        times, final = montar(tam, time_jog, mostrada, rng)
        assert len(times) == (3 if tam == 2 else 2), times
        pool_usado = [q for etapa in times for q in etapa
                      if q != DARKNESS]
        # sem repetir, fora do seu time, sem Sombra no pool
        assert len(pool_usado) == len(set(pool_usado)), times
        assert not (set(pool_usado) & set(time_jog)), times
        assert SOMBRA not in pool_usado
        # Darkness so ancora (ultimo) da penultima etapa
        for etapa in times[:-1]:
            assert DARKNESS not in etapa, times
        assert times[-1][-1] == DARKNESS, times
        assert sum(e.count(DARKNESS) for e in times) == 1
        # etapa 1 preservada onde nao espelhava o seu time
        for k, q in enumerate(mostrada):
            if q not in time_jog:
                assert times[0][k] == q, (times, mostrada)
        # final: so Sombras, ultimo e o forte
        assert final == [SOMBRA] * tam
print("escada time 2v2 (3 etapas) e 3v3 (2 etapas): pool "
      "sem repetir fora do seu time, Darkness ancora "
      "penultimo, final so Sombras")

# 1v1: pool inteiro embaralhado + Darkness + Sombra,
# igual nos dois (conferido no fonte dos dois lados)
for trecho in ("if(q!=IDX_DARKNESS&&q!=selJogador)"
               "arcadeOrdem[k++]=q;",
               "arcadeOrdem[k++]=IDX_DARKNESS;",
               "arcadeTotal=tamTime==2?3:2;",
               "static void montarEscadaArcadeTime(void){",
               "montarEscadaArcadeTime();",
               "timeCpu[i]=IDX_ASSOMBRADO;skinTimeCpu[i]=0;"):
    assert trecho in main, trecho
print("1v1 pool inteiro + Darkness penultimo + Sombra; "
      "trechos da escada nova presentes")

# --- final: duracoes, textos e falas iguais ao Mobile ---
assert "static const int ENDING_DUR[4]={300,360,300,270};" in main
assert "#define ENDING_BALAO1 138" in main
assert "#define ENDING_BALAO2 246" in main

def strings(trecho):
    return re.findall(r'"([^"\\]*(?:\\.[^"\\]*)*)"', trecho)

m = mobile[mobile.index("private fun textosEnding"):]
m = m[:m.index("textosHistoriaInicio")]
c = main[main.index("static const char *ENDING_TXT"):]
c = c[:c.index("HISTORIA_INICIO_TXT")]
ms, cs = strings(m), strings(c)
assert len(ms) == len(cs) == 60
ordem_mobile = [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 6, 0]
for k, idx in enumerate(ordem_mobile):
    assert ms[k * 5:(k + 1) * 5] == cs[idx * 5:(idx + 1) * 5], idx
print("textos do final 12x5 identicos Mobile x 3DS")

m = mobile[mobile.index("private fun falasCutscene"):]
m = m[:m.index("private fun fraseFinalCutscene")]
c = main[main.index("static const FalaEnding ENDING_FALAS"):]
c = c[:c.index("/* balao largo do ending:")]
# Mobile: pares (quem, 2 linhas); 3DS: {quem,{l1,l2}}
falas_m = re.findall(r'(\d+) to listOf\("([^"]*)"(?:,\s*'
                     r'"([^"]*)")?\)', m)
falas_c = re.findall(r'\{(\d+),\{(".*?"(?:,".*?")?)\}\}', c)
assert len(falas_m) == len(falas_c) == 24, (falas_m, falas_c)
# ordem Mobile: 1,2,3,4,5,7,8,9,10,11,6,0 (2 baloes cada)
ordem = []
for idx in ordem_mobile:
    ordem += [idx * 2, idx * 2 + 1]
for pos, k in enumerate(ordem):
    quem_m, l1_m, l2_m = falas_m[pos]
    quem_c = falas_c[k][0]
    linhas_c = strings(falas_c[k][1])
    assert quem_m == quem_c, (pos, k)
    assert [l1_m, l2_m] == (linhas_c + [""])[:2], (pos, k)
print("baloes vencedor+amigo 12x2 identicos Mobile x 3DS")

# maquina do final espelhada: cutscene -> FINAL -> pontos
DUR = [300, 360, 300, 270]
def simular(botoes):
    cena, timer, total, vistas = 0, 0, 0, [0]
    while True:
        timer += 1
        total += 1
        down = botoes.get(total)
        if cena >= 4:
            if timer > 48 and down in ("A", "B", "START"):
                return total, vistas  # pontuacoes
        elif timer > 12 and down == "B":
            cena, timer = 4, 0
            vistas.append(4)
        elif timer >= DUR[cena] or \
                (timer > 12 and down in ("A", "START")):
            cena += 1
            timer = 0
            vistas.append(cena)
        assert total < 5000

# sozinho: 4 cenas (20,5s) e PARA na tela FINAL
total, vistas = simular({2000: "A"})
assert vistas == [0, 1, 2, 3, 4] and total == 2000, (total, vistas)
# B pula pra FINAL (nao pras pontuacoes), guarda 48f nela
total, vistas = simular({20: "B", 60: "A", 80: "A"})
assert (total, vistas) == (80, [0, 4]), (total, vistas)
# A avanca cena a cena ate a FINAL e depois pontuacoes
total, vistas = simular({20: "A", 40: "A", 60: "A",
                         80: "A", 140: "A"})
assert (total, vistas) == (140, [0, 1, 2, 3, 4]), (total, vistas)
print("final: cutscene 300+360+300+270 -> tela FINAL "
      "(espera) -> pontuacoes; B pula pra FINAL")

for trecho in ('"FINAL"', '"OBRIGADO POR JOGAR!"',
               '"CONTINUAR >"',
               '"Obrigado por jogar!"',
               "endingCena=4;endingTimer=0;",
               "if(endingTimer>48&&(down&(KEY_A|KEY_B|KEY_START)))"):
    assert trecho in main, trecho

# preservados: desbloqueio/autosave/slots/dificuldade/log
for trecho in ("salvarAutoPendente=1;",
               "registrarZeradaArcade();",
               "carregarJogoSalvoSlot",
               "optDificuldade=(optDificuldade+4+d)%4"):
    assert trecho in main, trecho
log = (BASE / "source/log_jogo.c").read_text()
assert "sdmc:/aquela-galera.log" in log
print("preservados: zerada/autosave/3 slots/dificuldade "
      "SOMBRA/log sdmc:/aquela-galera.log")
print("test_escada_final_paridade_2026_12_24: OK")
