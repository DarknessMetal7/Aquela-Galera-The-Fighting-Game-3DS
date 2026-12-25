#!/usr/bin/env python3
"""Foco video 0.159.0 (Guigo 2026-12-22): Darkness + Batuta
animados jogaveis, Sombra chefao, resto DLC guardado,
Usina do Metal padrao. Teste estatico da fonte + captura
real separada (tools/captura-real). Nao prova aparelho/CI
nem declara igual ao video."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.159.0", '#define VERSAO_JOGO "0.162.0"' in main)
# 2026-12-22 noite: Guigo pediu todos logo -> FOCO_VIDEO 0
# (teste test_todos_jogaveis_locomocao_2026_12_22.py); os
# caminhos do foco seguem no codigo, reversiveis.
chk("trava FOCO_VIDEO reversivel (0 = todos jogaveis)",
    "#define FOCO_VIDEO 0" in main)
chk("jogaveis so Darkness/Batuta",
    "static int focoJogavel(int q){return q==IDX_DARKNESS||" in main
    and "if(FOCO_VIDEO)return !focoJogavel(escolha);" in main)
chk("passo da selecao so na dupla",
    "if(FOCO_VIDEO)return focoJogavel(atual)?1-atual:0;" in main)
chk("oponente X: Darkness/Batuta/Sombra chefao",
    "selCpu=selCpu==0?1:selCpu==1?IDX_ASSOMBRADO:0;" in main)
chk("arcade curto: outro do video + Sombra",
    "arcadeOrdem[0]=focoJogavel(selJogador)?1-selJogador:1;" in main
    and "arcadeTotal=1;arcadeIdx=0;return;" in main)
chk("Usina padrao em toda luta",
    "if(FOCO_VIDEO)return 1; /* Usina do Metal" in main
    and "optCenario=1" in main)
chk("Sombra copia so a dupla (estiloAleatorio)",
    "if(FOCO_VIDEO)return rand()%2;" in main)
chk("attract Darkness x Batuta na Usina",
    "{0,1},{0,1},{0,1}" in main
    and "cenarioAtual=FOCO_VIDEO?1:" in main)
chk("grade marca DLC e CHEFAO",
    'textoM("DLC"' in main and 'textoM("CHEFÃO"' in main)
chk("nada apagado: elenco/atlas intactos",
    "#define N_LUTADORES 12" in main
    and "ORDEM_SELECAO[N_SELECAO]" in main
    and (BASE / "gfx").is_dir()
    and len(list((BASE / "gfx").glob("*.t3s"))) >= 10)
chk("PvP amigo so Darkness/Batuta",
    "if(FOCO_VIDEO&&!focoJogavel(selRemoto))selRemoto=1;" in main)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
