#!/usr/bin/env python3
"""0.24.7: ALEX/NUSCAS/MUSHI DE VOLTA AO VISUAL ORIGINAL
(antes das repinturas de roupa recentes, pedido do Guigo).

Sai: Alex mafioso (paleto/camisa branca/gravata/chapeu
fedora), Nuscas de casaco longo + touca, Mushi tatuador
(avental/rosa/mangas de tatuagem). Volta o sprite Mobile
original skin1: Alex de camiseta preta metal + bandana azul
+ jeans, Nuscas de camiseta oliva, Mushi de camiseta
vermelha -- boca original nitida, sem overlay/borrao.

Fonte: mobile/tools/sprites-antigos-v22.zip (skin1), byte a
byte igual ao sprites-antes-expressoes.zip onde os dois se
sobrepoem (conferido abaixo). NAO usa o
sprites-antes-roupa-unica.zip: conferido visualmente, o Alex
de la ja esta de paleto/camisa branca/gravata (a repintura
da 0.24.5 entrou no Mobile antes daquele backup), entao ele
nao e o visual anterior pedido.

Mesmo pipeline de boca_original_alex_mafia.py
(frames_originais: MAPA f00-f29 + quadros f30-f45, 208px) e
mesmo aperto horizontal da proporcao do Darkness (0.24.3):
idle 95x208 pra todos, escala 1,02 na ficha. Sem a margem
transparente 10x18 do chapeu/touca (0.24.6): o main.c volta
a FR_FRAC original de Nuscas/Alex e sem o 226/208 nos
f30-f45. Darkness (principal + garra), Batuta (Punho
Sismico) e Piu azul detalhado NAO sao tocados. Depois:
retratos do HUD (gerar_retratos_hud.py) e gfx.zip (304).
"""
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boca_original_alex_mafia import frames_originais  # noqa: E402
from PIL import Image  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
GFX = RAIZ / "gfx"
# lutador 3DS -> (pasta no Mobile, aperto 0.24.3 idle 95px)
LUTADORES = {"nuscas": ("nuscas", 95 / 116),
             "mushi": ("mushi", 95 / 134),
             "alex": ("alex", 95 / 137)}


def main():
    mobile = RAIZ.parent / "mobile/tools"
    v22 = zipfile.ZipFile(mobile / "sprites-antigos-v22.zip")
    limpos = zipfile.ZipFile(mobile / "sprites-antes-expressoes.zip")
    for nome in limpos.namelist():
        if "/skin1/" in nome:
            assert limpos.read(nome) == v22.read(nome), nome
    print("sprites limpos == v22 onde se sobrepoem: OK")
    # o backup antes-roupa-unica ja tem o Alex de paleto:
    # nao serve como fonte do visual anterior (conferido)
    antes = zipfile.ZipFile(mobile / "sprites-antes-roupa-unica.zip")
    assert antes.read("sprites/alex/skin1/idle.png") != \
        v22.read("sprites/alex/skin1/idle.png")
    print("antes-roupa-unica tem Alex de paleto: nao usado")

    gerados = {}
    for quem, (pasta, fator) in LUTADORES.items():
        frames = frames_originais(v22, pasta)
        assert len(frames) == 46, (quem, len(frames))
        apertados = [fr.resize(
            (max(1, round(fr.width * fator)), fr.height),
            Image.LANCZOS) for fr in frames]
        idle = apertados[0]
        assert idle.size == (95, 208), (quem, idle.size)
        gerados[quem] = apertados
        print(quem, "46 frames originais, idle", idle.size)

    # Alex: bandana azul de volta no idle (sem chapeu)
    a = gerados["alex"][0].convert("RGBA")
    azul = sum(1 for r, g, b, al in a.getdata()
               if al > 160 and b >= 105 and b > r + 45)
    assert azul > 100, azul
    print("alex bandana azul:", azul, "px")

    for quem, frames in gerados.items():
        for k, fr in enumerate(frames):
            fr.save(GFX / f"{quem}_f{k:02d}.png", optimize=True)
    print("OK: Darkness/Batuta/Piu intactos; regenerar "
          "retratos e gfx.zip (304 arquivos)")


if __name__ == "__main__":
    main()
