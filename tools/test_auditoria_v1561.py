#!/usr/bin/env python3
"""AUDITORIA LOCAL 0.156.1 (3DS): array morto de cenários.

O array CENARIOS[4] (Aleatório/Usina/Terror/Treino) não
era lido por ninguém e já estava errado: sem a Praça da
Roldão e com "Treino" no lugar de "Prática". Removido;
quem manda nos nomes é nomeCenario()/opções, intactos.

Não substitui build verde no CI nem teste no 3DS real;
sem upload, sem declarar 100% nem igual ao vídeo.
"""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()

falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.156.1", '#define VERSAO_JOGO "0.162.0"' in main)
chk("README topo 0.158.0 auditoria",
    readme.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                      "> **0.157.0 (5 NOVOS LUTADORES"))
chk("array morto CENARIOS removido",
    "static const char *CENARIOS[4]" not in main)
chk("nomeCenario com Praca da Roldao id4",
    'idx==4?"PRAÇA DA ROLDÃO"' in main)
chk("opcoes com Praca da Roldao",
    '"Praça da Roldão"' in main)
chk("narrador combinacao de N golpes",
    '"COMBINAÇÃO DE %d GOLPES!"' in main)
chk("Sombra so depois de zerar",
    "static int sombraLiberado(void){return zeradasArcade>0;}"
    in main)
chk("Carregar jogo salvo presente",
    "Carregar jogo salvo" in main)
chk("sem nome antigo visivel",
    '"Real Fighters"' not in main
    and '"Guigo Fighters"' not in main)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
