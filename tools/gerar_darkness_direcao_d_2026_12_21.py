#!/usr/bin/env python3
"""Darkness 3DS -- direcao D dos quadros novos
(2026-12-21; folha A-E mostrada fora da janela com
autorizacao do Guigo, letra D escolhida: sombreado
aprovado com mais contraste de movimento -- mechas
do cabelao cacheado roxo e dobras do casaco mais
marcadas, leitura mais arcade).

Sem refazer aprovado (f60-f65 intactos), sem pose
nova que mude o personagem, sem slot/atlas/textura
nova: repinta DENTRO do alfa existente de frames
derivados/fallback do Darkness (mesmo canvas, mesma
mascara alfa, mesma area de atlas -- heap do Old
intacto), especiais primeiro:
  f69/f70  meios agachado->avanco / avanco->cruzado
           (os unicos meios D ainda sem desenho)
  f15/f37  soco fallback (f14/f18 sao base rigida
           dos meios f48/f50: intocados)
           (aereo/direcional/CD nos clips genericos)
  f46 idle-meio, f57 taunt-meio, f58 vitoria-meio
  f54 cair-meio, f167 cair tombando (cair/K.O.)
Traco so sobre pixel escuro/roxo (cabelo/casaco):
rosto limpo e maos em garra (pele clara) nao sao
tocados; magrinho, uma skin, nunca punho fechado,
nunca projetil roxo (nenhum efeito novo).
Idempotente: le sempre do backup datado.
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BACKUP = BASE / "tools" / "backup-darkness-direcao-d-2026-12-21" / "gfx"

CABELO_CLARO = (104, 66, 146, 255)
CABELO_MEDIO = (72, 42, 110, 255)
CABELO_ESCURO = (52, 28, 84, 255)
CASACO_LUZ = (66, 58, 86, 255)
CASACO_SOMBRA = (16, 13, 28, 255)

# nome -> (forca, deslocamento x das mechas em fracao da largura)
FRAMES = {
    "darkness_f69.png": (1.0, 0.52),   # especial: meio agach->avanco
    "darkness_f70.png": (1.0, 0.34),   # especial: meio avanco->cruz
    "darkness_f15.png": (1.0, 0.30),   # soco ativo fallback
    "darkness_f37.png": (1.0, 0.38),   # soco2 fallback
    "darkness_f46.png": (0.6, 0.40),   # idle-meio
    "darkness_f57.png": (0.8, 0.40),   # taunt-meio
    "darkness_f58.png": (0.8, 0.40),   # vitoria-meio
    "darkness_f54.png": (0.9, 0.16),   # cair-meio
    "darkness_f167.png": (0.9, 0.24),  # cair tombando
}


def curva(d, p0, p1, p2, cor, largura=2):
    ant = None
    for i in range(41):
        t = i / 40.0
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        if ant:
            d.line([ant, (x, y)], fill=cor, width=largura)
        ant = (x, y)


def mascara_escura(im):
    """So cabelo/casaco: pixel opaco escuro ou roxo.
    Pele (rosto/maos) e clara e fica fora."""
    px = im.load()
    m = Image.new("L", im.size, 0)
    mp = m.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a > 200 and (max(r, g, b) < 105 or
                            (b > r + 18 and b > g + 25 and b < 190)):
                mp[x, y] = 255
    return m


def desenhar_d(im, forca, fx, sem_cabelo=False):
    w, h = im.size
    cx = w * fx  # massa do cabelo (lado de tras, -x)
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    lw = 1
    # mechas cacheadas fluindo pra tras (contraste D);
    # f57/f58 sao meios rigidos de f44/f45 (rosto/pernas
    # identicos pinados): so dobra do casaco no tronco
    for k, (dy, cor) in enumerate([] if sem_cabelo else [
            (0.02, CABELO_CLARO), (0.07, CABELO_MEDIO),
            (0.12, CABELO_CLARO), (0.18, CABELO_ESCURO),
            ]):
        y0 = h * dy
        curva(d, (cx + w * 0.10, y0),
              (cx - w * 0.06, y0 + h * 0.09),
              (cx - w * (0.22 + 0.03 * k) * forca,
               y0 + h * (0.13 + 0.02 * k)), cor, lw)
    # dobras/barra do casaco acompanhando o movimento
    for k, cor in enumerate([CASACO_LUZ, CASACO_SOMBRA,
                             CASACO_LUZ]):
        x0 = cx + w * (0.02 - 0.05 * k)
        curva(d, (x0, h * 0.42),
              (x0 - w * 0.08, h * 0.58),
              (x0 - w * (0.16 + 0.03 * k) * forca,
               h * (0.60 if sem_cabelo else 0.76)),
              cor, lw)
    # recorta: alfa original E pixel escuro/roxo
    alfa = im.getchannel("A")
    masc = ImageChops.multiply(alfa, mascara_escura(im))
    overlay.putalpha(ImageChops.multiply(
        overlay.getchannel("A").point(lambda a: a * 3 // 5), masc))
    im.alpha_composite(overlay)
    im.putalpha(alfa)  # mascara alfa EXATA do aprovado
    return im


if __name__ == "__main__":
    for nome, (forca, fx) in FRAMES.items():
        origem = BACKUP / nome
        im = Image.open(origem).convert("RGBA")
        alfa_antes = im.getchannel("A").tobytes()
        tamanho = im.size
        desenhar_d(im, forca, fx,
                   sem_cabelo=nome in ("darkness_f57.png",
                                       "darkness_f58.png"))
        assert im.size == tamanho
        assert im.getchannel("A").tobytes() == alfa_antes, nome
        im.save(GFX / nome)
        print(nome, im.size, "direcao D (alfa intacto)")
