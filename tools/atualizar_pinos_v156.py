#!/usr/bin/env python3
"""0.156.0 ANIMACAO LIMPA -- pinos da suite
(versao 0.155.0 -> 0.156.0, topo do README;
gfx.zip igual, 569). Referencias historicas ficam.
Rodar uma vez."""
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent
TROCAS = [
    ('VERSAO_JOGO "0.155.0"', 'VERSAO_JOGO "0.156.0"'),
    ('"> **0.155.0 (HEAP LINEAR REBALANCEADO"',
     '"> **0.156.0 (ANIMAÇÃO LIMPA"'),
    ('"(HEAP LINEAR REBALANCEADO"', '"(ANIMAÇÃO LIMPA"'),
    ('> **0.155.0 "', '> **0.156.0 "'),
    ("README topo 0.155.0", "README topo 0.156.0"),
    ("versao 0.155.0", "versao 0.156.0"),
    ("versão 0.155.0", "versão 0.156.0"),
]
def main():
    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        if p.name == "test_animacao_limpa_v156.py":
            continue
        t = p.read_text(); novo = t
        for velho, novo_txt in TROCAS:
            novo = novo.replace(velho, novo_txt)
        if novo != t:
            p.write_text(novo); trocas += 1
    print("pinos atualizados em", trocas, "testes")
if __name__ == "__main__":
    main()
