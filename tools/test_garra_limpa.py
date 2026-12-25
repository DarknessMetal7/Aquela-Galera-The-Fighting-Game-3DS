#!/usr/bin/env python3
"""0.28.1: garra do Darkness sem respingo roxo no rosto do
defensor (bug do Guigo, painel ATIVO). Frames de garra/especial
f15/f37/f19/f39 (+f41) nao podem ter componente roxo desligado
do corpo; f14/f18 (antecipacao) conferidos limpos. Garra/chama
ligada a mao e o corpo seguem no componente principal."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from limpar_respingo_garra import componentes, roxo  # noqa: E402
from PIL import Image  # noqa: E402

BASE = Path(__file__).resolve().parent.parent
src = (BASE / "source" / "main.c").read_text()
assert '#define VERSAO_JOGO "0.162.0"' in src

for n in (14, 15, 18, 19, 37, 39, 41):
    im = Image.open(BASE / "gfx" / f"darkness_f{n:02d}.png")
    im = im.convert("RGBA")
    px = im.load()
    comps = componentes(im)
    # corpo + garra/chama ligada continuam sendo o maior bloco
    assert len(comps[0]) > 8000, (n, len(comps[0]))
    for pts in comps[1:]:
        nroxo = sum(1 for p in pts if roxo(px[p]))
        assert nroxo < max(1, 0.3 * len(pts)), (
            f"f{n:02d}: respingo roxo destacado de {len(pts)}px")
print("test_garra_limpa: OK sem respingo roxo destacado "
      "f14/f15/f18/f19/f37/f39/f41, versao 0.28.1")
