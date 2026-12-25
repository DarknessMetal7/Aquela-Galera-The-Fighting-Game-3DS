#!/usr/bin/env python3
"""0.156.2 MORPH FANTASMA DO DARKNESS FORA -- pinos
da suite (versao 0.156.1 -> 0.156.2, topo do README,
sha256 novo do gfx.zip com os 6 meios do Darkness
regerados; gfx.zip segue 569 entradas).
Referencias historicas ficam. Rodar uma vez."""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
TROCAS = [
    ('VERSAO_JOGO "0.156.1"', 'VERSAO_JOGO "0.156.2"'),
    ('"> **0.156.1 (AUDITORIA LOCAL"',
     '"> **0.156.2 (MORPH FANTASMA DO DARKNESS FORA"'),
    ('"(AUDITORIA LOCAL"', '"(MORPH FANTASMA DO DARKNESS FORA"'),
    ('> **0.156.1 "', '> **0.156.2 "'),
    ("README topo 0.156.1", "README topo 0.156.2"),
    # gfx.zip: mesmos 569, bytes novos dos meios f66-f71
    ("1dbf0a2734ac70d7fcab5f9ff89419ad35b1168afd631a44b7cb8e37f27a6452",
     "3d56107f6d4a1f3449b16f48e4ecd37fd6babe755ea996a92a7ff51854fb0756"),
    # mesmo sha quebrado em duas linhas (48 + 16)
    ("1dbf0a2734ac70d7fcab5f9ff89419ad35b1168afd63",
     "3d56107f6d4a1f3449b16f48e4ecd37fd6babe755ea996a"),
    ("1a44b7cb8e37f27a6452", "92a7ff51854fb0756"),
]


def main():
    trocas = 0
    for p in sorted((BASE / "tools").glob("test_*.py")):
        if p.name == "test_morph_darkness_v1562.py":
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
