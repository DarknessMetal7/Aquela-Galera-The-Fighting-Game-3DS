#!/usr/bin/env python3
"""Renders-espelho 0.19.0: impacto profissional KOF no contato
real hitbox x hurtbox (nucleo alongado, lascas triangulares,
anel fino, speedlines curtas), treino com caixas coerentes
(verde corpo / azul empurrao / vermelho ataque) e elenco.
Geometria virtual 960x540 do main.c (topo 400x240: x*2.4,
y*2.25), sprites/cenario reais do gfx/. Nao e captura."""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX, OUT = BASE / "gfx", BASE / "renders"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHAO = 452

def altura(esc):
    return 350.0 * (1.0 + (esc - 1.0) * 0.55)

def colar(tela, nome, cx, alt, virado=1, frac=1.0, flash=False):
    im = Image.open(GFX / nome).convert("RGBA")
    h = int(alt * frac); w = int(im.width * h / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if flash:  # flash de 1 frame no defensor (branco 75%)
        branco = Image.new("RGBA", im.size, (255, 255, 255, 255))
        branco.putalpha(im.getchannel("A"))
        im = Image.blend(im, branco, 0.75)
    x, y = int(cx - w / 2), int(CHAO - h)
    sil = Image.new("RGBA", im.size, (6, 3, 12, 255))
    sil.putalpha(im.getchannel("A"))
    for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
        tela.alpha_composite(sil, (x + dx, y + dy))
    tela.alpha_composite(im, (x, y))
    return x, y, w, h

def palco(cenario="cenario_bar.png"):
    fundo = Image.open(GFX / cenario).convert("RGBA")
    tela = fundo.resize((960, 540), Image.NEAREST)
    tela.alpha_composite(Image.new("RGBA", (960, 540), (4, 2, 12, 92)))
    return tela

def sombra(tela, cx, larg=76):
    """Sombra suave em camadas de alfa (0.19.0)."""
    d = ImageDraw.Draw(tela, "RGBA")
    for f, a in ((1.18, 19), (1.0, 33), (0.66, 66), (0.40, 132)):
        w = larg * f * 2.4
        d.ellipse([cx - w, CHAO - 6, cx + w, CHAO + 14], fill=(0, 0, 0, a))

def impacto(tela, x, y, dirp=1, forca=1.0, prog=0.35):
    """Replica soltarImpacto/desenho 0.19.0 (escala virtual)."""
    d = ImageDraw.Draw(tela, "RGBA")
    esc = 2.35  # px da tela de cima -> virtual
    cor = (255, 196, 48)
    rnd = random.Random(19)
    # speedlines curtas
    for _ in range(5):
        sy = y + rnd.uniform(-16, 16) * forca * esc
        comp = rnd.uniform(13, 26) * forca * esc
        sx = x - dirp * rnd.uniform(4, 14) * esc
        d.line([sx, sy, sx + dirp * comp, sy],
               fill=(255, 255, 255, 175), width=4)
    # anel fino expandindo
    raio = (5 + prog * 30) * forca * esc
    d.ellipse([x - raio, y - raio * 0.72, x + raio, y + raio * 0.72],
              outline=cor + (int(205 * (1 - prog)),), width=4)
    # lascas triangulares em cone, orientadas pela velocidade
    for i in range(18):
        ang = math.radians(rnd.uniform(-55, 55))
        vel = rnd.uniform(2.1, 6.5) * forca
        vx, vy = dirp * math.cos(ang) * vel, math.sin(ang) * vel - 0.7
        idade = prog * 12
        px = x + vx * idade * esc * 0.62
        py = y + (vy * idade + 0.19 * idade * idade) * esc * 0.62
        v = math.hypot(vx, vy + 0.38 * idade)
        ux, uy = vx / v, (vy + 0.38 * idade) / v
        comp = rnd.uniform(9, 20) * forca
        larg = rnd.uniform(3, 6)
        c = (255, 255, 255) if i % 4 == 0 else cor
        d.polygon([(px + ux * comp, py + uy * comp),
                   (px - uy * larg, py + ux * larg),
                   (px + uy * larg, py - ux * larg)],
                  fill=c + (235,))
    # nucleo alongado na direcao do golpe + miolo branco
    comp = (17 + prog * 15) * forca * esc
    alt = max(1.0, (4.6 - prog * 2.6) * forca) * esc
    d.polygon([(x + dirp * comp, y),
               (x - dirp * comp * 0.18, y - alt),
               (x - dirp * comp * 0.62, y),
               (x - dirp * comp * 0.18, y + alt)],
              fill=cor + (240,))
    cb, ab = comp * 0.58, alt * 0.52
    d.polygon([(x + dirp * cb, y), (x - dirp * cb * 0.2, y - ab),
               (x - dirp * cb * 0.6, y), (x - dirp * cb * 0.2, y + ab)],
              fill=(255, 255, 255, 255))

def hud(tela, esq, dir_, rotulo):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 70], fill=(3, 2, 12, 190))
    f = ImageFont.truetype(BOLD, 30)
    d.text((40, 16), esq, font=f, fill="white")
    d.text((920, 16), dir_, font=f, fill="white", anchor="ra")
    d.text((480, 505), rotulo,
           font=ImageFont.truetype(BOLD, 22), fill=(200, 180, 240),
           anchor="ma")
    d.line([0, CHAO, 960, CHAO], fill=(250, 204, 21, 160), width=2)

def luta():
    # Darkness soco ativo (f15) x Batuta apanhando (f20), dist
    # 62px da tela de cima = 149 virtuais (alcance do soco 71)
    tela = palco()
    cx_a, cx_d = 330, 330 + 149
    sombra(tela, cx_a); sombra(tela, cx_d, 84)
    colar(tela, "darkness_f15.png", cx_a, altura(1.02), 1, 0.9183)
    colar(tela, "batuta_f20.png", cx_d, altura(1.20), -1, 0.9375,
          flash=True)
    # contato = centro da sobreposicao hitbox(16..54,58..90) x
    # hurtbox(-17..17,2..141): x topo 186.5 -> virtual 448,
    # y 100 acima dos pes -> 452-100*2.25 = 227
    impacto(tela, 448, 227, 1, 1.25, prog=0.22)
    hud(tela, "DARKNESS", "BATUTA",
        "versao 0.19.0 - impacto KOF no contato")
    tela.convert("RGB").save(OUT / "65-luta-impacto-kof.png")
    print("65-luta-impacto-kof.png")

def treino():
    tela = palco("cenario_treino.png")
    cx_a, cx_d = 330, 330 + 149
    sombra(tela, cx_a); sombra(tela, cx_d, 80)
    colar(tela, "darkness_f15.png", cx_a, altura(1.02), 1, 0.9183)
    colar(tela, "mushi_f30.png", cx_d, altura(1.06), -1)
    overlay = Image.new("RGBA", tela.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay, "RGBA")
    def caixa(cx_topo, x0, x1, y0, y1, fundo, borda):
        # caixa em px da tela de cima -> virtual
        vx0 = (cx_topo + x0) * 2.4; vx1 = (cx_topo + x1) * 2.4
        vy1 = CHAO - y0 * 2.25; vy0 = CHAO - y1 * 2.25
        d.rectangle([vx0, vy0, vx1, vy1], fill=fundo, outline=borda,
                    width=3)
    for cx in (cx_a / 2.4, cx_d / 2.4):
        caixa(cx, -20, 20, 0, 100, (80, 160, 255, 26), (80, 160, 255, 255))
        caixa(cx, -17, 17, 2, 141, (74, 222, 128, 70), (74, 222, 128, 255))
    caixa(cx_a / 2.4, 16, 54, 84, 112, (235, 60, 60, 110), (235, 60, 60, 255))
    tela.alpha_composite(overlay)
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([205, 476, 755, 504], fill=(10, 5, 24, 200),
                outline=(139, 92, 246), width=2)
    d.text((480, 482), "verde corpo - azul empurrao - vermelho ataque",
           font=ImageFont.truetype(BOLD, 16), fill="white", anchor="ma")
    hud(tela, "DARKNESS", "MUSHI", "versao 0.19.0 - treino hitbox")
    tela.convert("RGB").save(OUT / "66-treino-hitbox.png")
    print("66-treino-hitbox.png")

def elenco():
    tela = palco()
    lut = [("darkness", 1.02, "DARKNESS"), ("batuta", 1.20, "BATUTA 1.20"),
           ("nuscas", 1.0, "NUSCAS"), ("piu", 0.88, "PIU"),
           ("mushi", 1.06, "MUSHI"), ("alex", 1.04, "ALEX")]
    d = ImageDraw.Draw(tela, "RGBA")
    for i, (quem, esc, nome) in enumerate(lut):
        cx = 95 + i * 155
        sombra(tela, cx, 62)
        colar(tela, f"{quem}_f30.png", cx, altura(esc), 1)
        d.text((cx, CHAO + 22), nome,
               font=ImageFont.truetype(BOLD, 19), fill="white",
               anchor="ma")
    hud(tela, "ELENCO", "0.19.0", "versao 0.19.0 - elenco fiel")
    tela.convert("RGB").save(OUT / "67-elenco.png")
    print("67-elenco.png")

if __name__ == "__main__":
    luta(); treino(); elenco()
