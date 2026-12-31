#!/usr/bin/env python3
"""Teste host 3DS HISTORIA_SOMBRA_CREDITOS_CORRENDO_2026-12-31.

Confere presenca/ordem das cenas dos 11 (Jhonatan fora),
Sombra se transformando na pessoa na historia e se
desfazendo no final, creditos correndo pelos cenarios
(atlas so da fila da vez) ate Team Darkness Metal/Fim
do jogo e o fluxo final->creditos->pontuacoes.
Sem devkitARM/aparelho: so fonte + paridade Mobile/R36S.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DS = ROOT / "3ds/source/main.c"
MOB = (ROOT / "mobile/app/src/main/java/br/com/"
       "darknessmetal7/guigofighters/MainActivity.kt")
R36 = (ROOT.parent / "r36s-ports/aquela-galera/src/main.c")
falhas = []


def check(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


t = DS.read_text(encoding="utf-8", errors="ignore")
check('#define VERSAO_JOGO "0.593.0"' in t, "versao 0.593.0")

tab = t[t.index("HISTORIA_SOMBRA_TXT[N_SELECAO]"):
        t.index("CREDITOS_QUEM[11]")]
check(tab.count("O Sombra") >= 11, "11 textos da copia")
check('{"","",""}' in tab, "Jhonatan fora (vazio)")

m = re.search(r"CREDITOS_QUEM\[11\]=\{([^}]+)\}", t)
ordem = [int(x) for x in m.group(1).split(",")]
check(ordem == [0, 1, 2, 3, 4, 5, 7, 9, 10, 11, 6],
      f"ordem creditos {ordem}")
m = re.search(r"CREDITOS_CEN\[11\]=\{([^}]+)\}", t)
cen = [int(x) for x in m.group(1).split(",")]
check(cen == [1, 6, 3, 4, 3, 6, 5, 4, 7, 5, 2],
      f"cenarios creditos {cen}")

for s in ("CRÉDITOS", "Team Darkness Metal", "Fim do jogo",
          "Obrigado por jogar!", "PULAR (B)",
          "desenharCenarioM(CREDITOS_CEN[e],0)",
          "garantirLutadores(lista,n)",
          "garantirSombra(querSombra)"):
    check(s in t, f"creditos contem {s!r}")
check("FR_CORRER,FR_CORRER2" in t, "fila correndo")
check("sombraChefaoM(710,470,302" in t,
      "historia Sombra entra")
check("desenhaClipCenaM(46,copia,CENA_TAUNT" in t,
      "copia manda no taunt")
check("HISTORIA_SOMBRA_TXT[quem][0]" in t, "linhas da copia")
check("A cópia se desfez: ninguém manda na turma." in t,
      "final copia se desfaz")

check("abrirCreditos(1)" in t, "FINAL->creditos")
check("abrirCreditos(0)" in t, "menu->creditos")
check("tela==TELA_CREDITOS?MUSICA_USINA" in t,
      "musica pesada existente nos creditos")
term = t[t.index("static void terminarCreditos"):
         t.index("static void avancarCreditos")]
check("TELA_PONTOS" in term and "TELA_MENU" in term,
      "creditos->pontuacoes/menu")
check("salvarAutoPendente=1" in t, "autosave preservado")

for nome, path in (("Mobile", MOB), ("R36S", R36)):
    irma = path.read_text(encoding="utf-8", errors="ignore")
    for s in ("O Sombra copiou o Darkness, garra por garra,",
              "Copia qualquer um e faz a turma lutar",
              "Fim do jogo", "Obrigado por jogar!"):
        check(s in irma, f"paridade {nome}: {s[:34]!r}")

print("FALHAS:", len(falhas))
sys.exit(1 if falhas else 0)
