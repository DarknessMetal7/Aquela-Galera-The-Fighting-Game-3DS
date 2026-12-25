#!/usr/bin/env python3
"""0.156.3 DECISOES DO GUIGO (Terror do chefao + SOCD
ultima apertada + plateia fica) -- pinos da suite
(versao 0.156.2 -> 0.156.3, topo do README). gfx.zip
NAO mudou (569 entradas, mesmo sha). Referencias
historicas ficam. Rodar uma vez."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TROCAS = [
    ('VERSAO_JOGO "0.156.2"', 'VERSAO_JOGO "0.156.3"'),
    ('"> **0.156.2 (MORPH FANTASMA DO DARKNESS FORA"',
     '"> **0.156.3 (DECISÕES DO GUIGO"'),
    ('"(MORPH FANTASMA DO DARKNESS FORA"',
     '"(DECISÕES DO GUIGO"'),
    ('> **0.156.2 "', '> **0.156.3 "'),
    ("README topo 0.156.2", "README topo 0.156.3"),
]


def main():
    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        if p.name == "test_terror_socd_v1563.py":
            continue
        t = p.read_text()
        novo = t
        for velho, novo_txt in TROCAS:
            novo = novo.replace(velho, novo_txt)
        if novo != t:
            p.write_text(novo)
            trocas += 1
    print("pinos atualizados em", trocas, "testes")


if __name__ == "__main__":
    main()
