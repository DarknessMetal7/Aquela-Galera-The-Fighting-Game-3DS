#!/usr/bin/env python3
# Aquela Galera The Fighting Game (3DS): logo novo desenhado por
# codigo (sem asset de terceiro, sem raposa): chamas vermelhas/
# roxas + nome em fonte gotica metalica (UnifrakturCook-Bold, a
# mesma do autor nos banners) + "THE FIGHTING GAME" espacado.
# Gera gfx/logo.png (348x420, atlas fundos) e banner.png
# (256x128, HOME). Icone 48x48 e banner.wav nao mudam.
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
GOTICA = Path.home() / "workspace/fonts/UnifrakturCook-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def chamas(im, rng, forca=1.0):
    """Linguas de chama atras do nome: vermelho -> laranja -> roxo."""
    w, h = im.size
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    cx, cy = w / 2, h * 0.52
    for camada, (cor, esc, alfa) in enumerate([
            ((150, 18, 40), 1.0, 200), ((220, 48, 30), 0.82, 210),
            ((249, 115, 22), 0.62, 200), ((147, 82, 255), 0.45, 150)]):
        for i in range(46):
            ang = i / 46 * 2 * math.pi + rng.uniform(-0.06, 0.06)
            rx, ry = w * 0.40 * esc, h * 0.42 * esc
            bx, by = cx + math.cos(ang) * rx * 0.72, cy + math.sin(ang) * ry * 0.72
            comp = (0.09 + rng.uniform(0, 0.13)) * h * esc * forca
            px = bx + math.cos(ang) * comp
            py = by + math.sin(ang) * comp - comp * 0.55  # sobe
            tx, ty = -math.sin(ang) * w * 0.035, math.cos(ang) * w * 0.035
            d.polygon([(bx - tx, by - ty), (px, py), (bx + tx, by + ty)],
                      fill=cor + (alfa,))
    ov = ov.filter(ImageFilter.GaussianBlur(2))
    im.alpha_composite(ov)
    # brasas
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(140):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        r = rng.uniform(0.6, 2.2)
        cor = (250, 204, 21) if rng.random() < 0.3 else (249, 115, 22)
        d.ellipse([x - r, y - r, x + r, y + r], fill=cor + (170,))


def texto_metal(im, s, cx, cy, fonte, espacamento=0):
    """Texto com gradiente metalico (prata/roxo) e contorno escuro."""
    d0 = ImageDraw.Draw(im)
    larg = sum(d0.textlength(c, font=fonte) for c in s) + espacamento * (len(s) - 1)
    asc, desc = fonte.getmetrics()
    alt = asc + desc
    mascara = Image.new("L", im.size, 0)
    dm = ImageDraw.Draw(mascara)
    x = cx - larg / 2
    for c in s:
        dm.text((x, cy - alt / 2), c, font=fonte, fill=255)
        x += d0.textlength(c, font=fonte) + espacamento
    # gradiente vertical prata -> roxo -> escuro
    grad = Image.new("RGBA", im.size)
    gd = ImageDraw.Draw(grad)
    paradas = [(0.0, (245, 240, 255)), (0.38, (196, 170, 235)),
               (0.55, (110, 70, 180)), (0.72, (220, 200, 250)),
               (1.0, (70, 40, 120))]
    y0, y1 = cy - alt / 2, cy + alt / 2
    for yy in range(im.height):
        t = min(1.0, max(0.0, (yy - y0) / max(1.0, y1 - y0)))
        for (t0, c0), (t1, c1) in zip(paradas, paradas[1:]):
            if t0 <= t <= t1:
                f = (t - t0) / (t1 - t0)
                cor = tuple(round(c0[k] + (c1[k] - c0[k]) * f) for k in range(3))
                break
        gd.line([(0, yy), (im.width, yy)], fill=cor + (255,))
    # contorno: mascara dilatada escura + brilho roxo atras
    for raio, cor in [(9, (88, 28, 135, 160)), (5, (8, 4, 16, 255))]:
        dil = mascara.filter(ImageFilter.MaxFilter(raio))
        sombra = Image.new("RGBA", im.size, cor)
        sombra.putalpha(dil.point(lambda a: min(a, cor[3])))
        im.alpha_composite(sombra)
    grad.putalpha(mascara)
    im.alpha_composite(grad)
    return larg


def ajustar(s, caminho, larg_max, tam_ini):
    tam = tam_ini
    while tam > 8:
        f = ImageFont.truetype(str(caminho), tam)
        if ImageDraw.Draw(Image.new("RGB", (4, 4))).textlength(s, font=f) <= larg_max:
            return f
        tam -= 2
    return ImageFont.truetype(str(caminho), tam)


def logo(w=348, h=420):
    rng = random.Random(7)
    im = Image.new("RGBA", (w, h), (5, 3, 12, 255))
    chamas(im, rng)
    f1 = ajustar("Aquela", GOTICA, w * 0.86, 150)
    f2 = ajustar("Galera", GOTICA, w * 0.92, 170)
    texto_metal(im, "Aquela", w / 2, h * 0.30, f1)
    texto_metal(im, "Galera", w / 2, h * 0.55, f2)
    # faixa do subtitulo
    d = ImageDraw.Draw(im, "RGBA")
    d.line([(w * 0.10, h * 0.735), (w * 0.90, h * 0.735)],
           fill=(250, 204, 21, 220), width=3)
    f3 = ImageFont.truetype(SANS, 23)
    texto_metal(im, "THE FIGHTING GAME", w / 2, h * 0.815, f3, espacamento=1)
    d.line([(w * 0.10, h * 0.885), (w * 0.90, h * 0.885)],
           fill=(250, 204, 21, 220), width=3)
    return im


def banner(w=256, h=128):
    rng = random.Random(11)
    im = Image.new("RGBA", (w, h), (5, 3, 12, 255))
    chamas(im, rng, forca=0.8)
    f1 = ajustar("Aquela Galera", GOTICA, w * 0.94, 64)
    texto_metal(im, "Aquela Galera", w / 2, h * 0.36, f1)
    f2 = ImageFont.truetype(SANS, 15)
    texto_metal(im, "THE FIGHTING GAME", w / 2, h * 0.70, f2, espacamento=2)
    f3 = ImageFont.truetype(SANS, 11)
    d = ImageDraw.Draw(im, "RGBA")
    s = "By DarknessMetal7"
    d.text(((w - d.textlength(s, font=f3)) / 2, h * 0.84), s,
           font=f3, fill=(216, 180, 254, 255))
    return im


if __name__ == "__main__":
    lg = logo()
    lg.save(RAIZ / "gfx/logo.png")
    print("gfx/logo.png", lg.size)
    bn = banner()
    bn.convert("RGB").save(RAIZ / "banner.png")
    print("banner.png", bn.size)
    folha = Image.new("RGB", (800, 560), (14, 8, 22))
    folha.paste(lg.convert("RGB"), (24, 60))
    folha.paste(bn.convert("RGB").resize((384, 192), Image.NEAREST), (400, 60))
    folha.paste(bn.convert("RGB"), (400, 300))
    d = ImageDraw.Draw(folha)
    d.text((24, 24), "AQUELA GALERA THE FIGHTING GAME - LOGO E BANNER (0.9.0)",
           fill=(255, 220, 160))
    d.text((400, 500), "banner 256x128 real", fill=(220, 200, 255))
    folha.save(RAIZ / "renders/12-banner-icone.png")
    print("renders/12-banner-icone.png", folha.size)
