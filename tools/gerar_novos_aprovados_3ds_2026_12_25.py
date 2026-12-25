#!/usr/bin/env python3
"""0.217.0: folhas aprovadas dos novos (Rafael/Gil/Jao/PV) no 3DS.

Fonte: sprites skin1 do Mobile 0.222.0 (folhas aprovadas pelo
Guigo em 2026-12-24, nomes das poses corrigidos na rodada
04:04 de 2026-12-25). Cada arquivo do 3DS dos quatro
(f00-f71 + f159-f168 do atlas unico, meio_<quem>_00-13 e
retrato_<quem>) e regenerado da pose aprovada correspondente
ao frame logico (enum FR_* + uso nos clips, auditado em
2026-12-25: meio G00/G01/G13 cair, G02 correr, G03/G04
tonto/apanhar, G05 taunt, G06 vitoria, G07-G10 andar, G11
taunt, G12 agachar/bloquear; f60-f71 ciclo de assinatura).
Mesma ALTURA de canvas e mesma altura/base do conteudo antigo
(o motor desenha h=altura fixa e w proporcional ao canvas;
proporcao igual a do Darkness intacta). A LARGURA do canvas
cresce quando a pose aprovada e mais larga que o canvas
estreito antigo (ex.: idle do Rafael 32px: manter a largura
encolhia o conteudo pra 69% da altura e ele aparecia menor
que os demais -- medido em 2026-12-25, 49 frames dele abaixo
de 80%). Declarado: canvas mais largo, exibicao em altura
identica, pose sem deformar.
Variante sem pose propria na folha usa outra pose da mesma
familia ou derivado declarado por squash/shear leve -- nunca
a mesma imagem repetida, nunca desenho a mao novo. Jhonatan
segue fora do jogavel ate foto melhor (nao mexido).
"""
import hashlib
import re
import sys
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[3]  # ~/workspace
MOBILE = RAIZ / "jogo-luta-3ds/mobile/app/src/main/assets/sprites"
GFX = RAIZ / "jogo-luta-3ds/3ds/gfx"
NOVOS = ["rafael", "gil", "joao", "pv"]

# frame logico -> pose-fonte preferida na folha aprovada
MAPA_FRAME = {
    0: "idle", 1: "idle2", 2: "idle3", 3: "andar", 4: "andar2",
    5: "andar3", 6: "idlev15", 7: "correr", 8: "correr2",
    9: "andar4", 10: "correr3", 11: "pular", 12: "pular2",
    13: "pular3", 14: "socov15", 15: "soco", 16: "chutev15",
    17: "chute", 18: "especial", 19: "especial2", 20: "hit",
    21: "hit2", 22: "bloquear", 23: "agachar", 24: "cair2",
    25: "cair", 26: "levantar", 27: "taunt", 28: "vitoria",
    29: "idle", 30: "idle2v15", 31: "idle3v15", 32: "andar5",
    33: "andar6", 34: "correr4", 35: "correr5", 36: "pular4",
    37: "soco2", 38: "chute2", 39: "especialv15", 40: "hit3",
    41: "bloquear2", 42: "agachar2", 43: "cair3", 44: "taunt2",
    45: "vitoria2", 46: "idlev25", 47: "andar6v15",
    48: "soco2v15", 49: "chute2v15", 50: "especial2v15",
    51: "pular5", 52: "hit4", 53: "bloquear3", 54: "cair4",
    55: "levantarv15", 56: "agachar3", 57: "tauntv15",
    58: "vitoriav15", 59: "tonto",
    # f60-f71: ciclo de assinatura (taunt/andar/especial/chute)
    60: "taunt2v15", 61: "dash", 62: "especial2v25",
    63: "chute2v25", 64: "correr6", 65: "idle2v25",
    66: "idle3v25", 67: "andar6v25", 68: "especialv25",
    69: "chutev25", 70: "correr6v15", 71: "tauntv25",
    # f159-f168: transicoes (nomes do enum FR_*)
    159: "correr6v25", 160: "agacharv15", 161: "agachar2v15",
    162: "bloquearv15", 163: "bloquear2v15", 164: "pular6",
    165: "agachar3v15", 166: "hit5", 167: "cair5",
    168: "levantarv25",
}
# meio_<quem>_k (FR_MEIO_Gk) -> pose-fonte, pelo uso nos clips
MAPA_MEIO = {
    0: "cair6", 1: "cairv15", 2: "dash2", 3: "tonto2",
    4: "hit6", 5: "taunt2v25", 6: "vitoria2v15", 7: "m_andar",
    8: "m_andar2", 9: "m_andar3", 10: "m_idle", 11: "m_taunt",
    12: "m_agachar", 13: "cairv25",
}


def familia(stem):
    return re.match(r"[a-z]+", stem).group(0)


def limpar_fragmentos(im):
    """Remove ilhas pequenas de alfa (fragmento solto da folha
    acima da cabeca) que encolhiam a pose; mantem o corpo."""
    a = im.getchannel("A")
    w, h = im.size
    mascara = a.point(lambda v: 255 if v > 16 else 0)
    px = mascara.load()
    visto = [[False] * w for _ in range(h)]
    componentes = []
    for y in range(h):
        for x in range(w):
            if px[x, y] and not visto[y][x]:
                pilha, pontos = [(x, y)], []
                visto[y][x] = True
                while pilha:
                    cx, cy = pilha.pop()
                    pontos.append((cx, cy))
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < w and 0 <= ny < h and \
                                px[nx, ny] and not visto[ny][nx]:
                            visto[ny][nx] = True
                            pilha.append((nx, ny))
                componentes.append(pontos)
    if not componentes:
        return im
    maior = max(len(c) for c in componentes)
    manter = Image.new("L", (w, h), 0)
    mp = manter.load()
    for comp in componentes:
        if len(comp) >= 0.02 * maior:
            for x, y in comp:
                mp[x, y] = 255
    im.putalpha(Image.composite(a, Image.new("L", (w, h), 0), manter))
    return im


def derivado(im, variante):
    """Squash/shear leve declarado (variante sem pose propria).
    Cada reuso tem transformacao propria, nunca imagem repetida."""
    sy, shear = [(0.985, 0.02), (1.015, -0.02), (0.975, -0.03),
                 (1.025, 0.03), (0.99, 0.04), (1.01, -0.04)][variante % 6]
    w, h = im.size
    im = im.resize((w, max(8, round(h * sy))), Image.LANCZOS)
    im = im.transform((w + round(abs(shear) * h), im.height),
                      Image.AFFINE, (1, shear, -shear * h if shear > 0 else 0,
                                     0, 1, 0), Image.BICUBIC)
    return im.crop(im.getchannel("A").getbbox())


def encaixar(fonte_im, antigo):
    """Conteudo na altura antiga, pes na base antiga; largura do
    canvas cresce se a pose aprovada for mais larga (altura do
    canvas e exibicao em altura intactas, sem deformar)."""
    bb = antigo.getchannel("A").getbbox() or (0, 0, *antigo.size)
    alt_conteudo, base_y = bb[3] - bb[1], bb[3]
    im = fonte_im
    escala = alt_conteudo / im.height
    im = im.resize((max(4, round(im.width * escala)),
                    max(4, round(im.height * escala))), Image.LANCZOS)
    largura = max(antigo.width, im.width)
    tela = Image.new("RGBA", (largura, antigo.height), (0, 0, 0, 0))
    tela.alpha_composite(im, ((largura - im.width) // 2,
                              base_y - im.height))
    return tela


def main():
    for quem in NOVOS:
        origem = MOBILE / quem / "skin1"
        disponiveis = {p.stem for p in origem.glob("*.png")}
        alvos = [(GFX / f"{quem}_f{f:02d}.png", MAPA_FRAME[f])
                 for f in list(range(72)) + list(range(159, 169))]
        alvos += [(GFX / f"meio_{quem}_{k:02d}.png", MAPA_MEIO[k])
                  for k in range(14)]
        usados, derivados = {}, 0
        for alvo, preferida in alvos:
            antigo = Image.open(alvo).convert("RGBA")
            fam = familia(preferida.replace("m_", "").replace("t_", ""))
            pool = [preferida] + sorted(
                s for s in disponiveis
                if familia(s.replace("m_", "").replace("t_", "")) == fam
                and s != preferida)
            fonte = next((c for c in pool
                          if c in disponiveis and c not in usados), None)
            if fonte is None:
                fonte = preferida
            if fonte in usados:
                derivados += 1
                variante = usados[fonte]
            else:
                variante = None
            usados[fonte] = usados.get(fonte, 0) + 1
            im = Image.open(origem / f"{fonte}.png").convert("RGBA")
            im = limpar_fragmentos(im)
            im = im.crop(im.getchannel("A").getbbox())
            if variante:
                im = derivado(im, variante)
            encaixar(im, antigo).save(alvo, optimize=True)
        # retrato 64x64: busto da folha aprovada (idle), fundo
        # escuro amostrado do retrato anterior, mesmo canvas
        alvo = GFX / f"retrato_{quem}.png"
        antigo = Image.open(alvo).convert("RGBA")
        fundo = antigo.getpixel((2, 2))
        im = Image.open(origem / "idle.png").convert("RGBA")
        im = limpar_fragmentos(im)
        bb = im.getchannel("A").getbbox()
        im = im.crop(bb)
        busto = im.crop((0, 0, im.width, round(im.height * 0.52)))
        busto = busto.crop(busto.getchannel("A").getbbox())
        escala = min(antigo.width / busto.width,
                     antigo.height / busto.height)
        busto = busto.resize((round(busto.width * escala),
                              round(busto.height * escala)), Image.LANCZOS)
        tela = Image.new("RGBA", antigo.size, fundo)
        tela.alpha_composite(busto, ((antigo.width - busto.width) // 2,
                                     antigo.height - busto.height))
        tela.save(alvo, optimize=True)
        # passada final: nenhuma imagem exata repetida nos frames
        vistos, repetidos = {}, 0
        for alvo, _ in alvos:
            h = hashlib.md5(alvo.read_bytes()).hexdigest()
            if h in vistos:
                repetidos += 1
                im = Image.open(alvo).convert("RGBA")
                bb = im.getchannel("A").getbbox()
                conteudo = derivado(im.crop(bb), repetidos)
                encaixar(conteudo, im).save(alvo, optimize=True)
                h = hashlib.md5(alvo.read_bytes()).hexdigest()
            vistos[h] = alvo.name
        print(f"{quem}: {len(alvos)} frames + retrato regenerados "
              f"da folha aprovada, {derivados} derivados declarados, "
              f"{len(vistos)} imagens unicas de {len(alvos)}")


if __name__ == "__main__":
    main()
