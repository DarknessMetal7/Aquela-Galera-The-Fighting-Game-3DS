#!/usr/bin/env python3
"""Renders-espelho 254-256 (0.63.0 REPLAY DA ULTIMA
LUTA, NAO sao capturas do 3DS): 254 menu com REPLAY
selecionado e a ultima luta na descricao; 255 playback
Darkness x Alex com faixa/progresso/tempo/velocidade;
256 fim do replay com controles. Sprites reais gfx/."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.63.0"' in src

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERMELHO = (255, 90, 70)
VERDE = (62, 205, 105)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png") \
        .convert("RGBA")
    larg = round(img.width * altura / img.height)
    img = img.resize((max(1, larg), altura), Image.LANCZOS)
    if espelho:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img


def texto(d, x, y, s, cor=BRANCO, tam=24, ancora="la"):
    d.text((x + 2, y + 2), s, font=fonte(tam),
           fill=(0, 0, 0), anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor,
           anchor=ancora)


def caixa(d, x, y, w, h, borda=(139, 92, 246),
          fundo=(12, 6, 28, 215)):
    d.rectangle([x, y, x + w, y + h], fill=fundo,
                outline=borda, width=3)


def selo(d, s, y=506):
    d.rectangle([14, y, 14 + 10 * len(s), y + 28],
                fill=(0, 0, 0, 190), outline=OURO, width=2)
    texto(d, 22, y + 6, s, OURO, 17)


def colar(img, sp, cx, pes):
    img.alpha_composite(sp, (round(cx - sp.width / 2),
                             pes - sp.height))


def fundo_menu():
    img = Image.new("RGBA", (960, 540), (13, 7, 30, 255))
    camada = Image.new("RGBA", (960, 540), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada, "RGBA")
    for i in range(9):  # cortes diagonais roxos sutis
        x = -120 + i * 140
        d.polygon([(x, 540), (x + 46, 540), (x + 306, 0),
                   (x + 260, 0)], fill=(88, 36, 150, 52))
    d.rectangle([0, 452, 960, 540], fill=(5, 3, 16, 120))
    img.alpha_composite(camada)
    return img


def tela_luta():
    img = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    img = img.resize((960, 540), Image.LANCZOS)
    img.alpha_composite(Image.new("RGBA", (960, 540),
                                  (8, 4, 22, 110)))
    return img


def hud(d, vida_esq, vida_dir, energia_esq, energia_dir):
    for lado, nome, vida, energia in (
            (0, "DARKNESS", vida_esq, energia_esq),
            (1, "ALEX", vida_dir, energia_dir)):
        x = 28 if lado == 0 else 532
        d.rectangle([x, 16, x + 400, 56], fill=(74, 12, 16),
                    outline=(178, 186, 205), width=3)
        fw = 400 * vida
        fx = x if lado == 0 else x + 400 - fw
        cor = VERDE if vida > 0.5 else (245, 190, 32) \
            if vida > 0.25 else (232, 52, 52)
        d.rectangle([fx, 16, fx + fw, 56], fill=cor)
        texto(d, x + 4 if lado == 0 else x + 396, 62, nome,
              BRANCO, 24, "la" if lado == 0 else "ra")
        ex = 24 if lado == 0 else 624
        d.rectangle([ex, 498, ex + 312, 526],
                    fill=(8, 16, 34),
                    outline=(150, 162, 190), width=3)
        ew = 312 * energia / 100
        fx = ex if lado == 0 else ex + 312 - ew
        d.rectangle([fx, 502, fx + ew, 522],
                    fill=(255, 196, 48) if energia >= 50
                    else (56, 189, 248))
        texto(d, ex + 8 if lado == 0 else ex + 304, 504,
              f"ENERGIA {energia}", (255, 230, 160), 15,
              "la" if lado == 0 else "ra")
    caixa(d, 436, 8, 88, 74, OURO, (8, 6, 20, 235))
    texto(d, 480, 24, "38", BRANCO, 40, "ma")


def faixa_replay(d, rotulo, frac):
    d.rectangle([0, 452, 960, 496], fill=(5, 3, 16, 225))
    d.rectangle([24, 484, 936, 490],
                fill=(255, 255, 255, 60))
    d.rectangle([24, 484, 24 + 912 * frac, 490], fill=OURO)
    texto(d, 480, 456, rotulo, OURO, 20, "ma")


# 254 MENU COM REPLAY SELECIONADO
img = fundo_menu()
logo = Image.open(GFX / "logo.png").convert("RGBA")
logo = logo.resize((400, round(400 * logo.height /
                                logo.width)), Image.LANCZOS)
img.alpha_composite(logo, (36, 8))
colar(img, sprite("batuta", 19, 270), 640, 532)
colar(img, sprite("alex", 22, 265, espelho=True), 890, 532)
colar(img, sprite("darkness", 19, 330), 765, 542)
d = ImageDraw.Draw(img, "RGBA")
itens = [("ARCADE", "1v1 · 2v2 · 3v3 + chefão"),
         ("VS", "CPU ou jogador"),
         ("TREINO", "aprenda os golpes"),
         ("REPLAY", "DARKNESS x ALEX · 1:35"),
         ("PONTUAÇÕES", "recordes"),
         ("OPÇÕES", "tempo, som e cenário"),
         ("CRÉDITOS", "quem fez o jogo")]
for i, (nome, desc) in enumerate(itens):
    y = 202 + i * 45
    sel = i == 3
    d.polygon([(48, y), (528, y), (512, y + 40),
               (32, y + 40)],
              fill=(109, 40, 217, 235) if sel
              else (18, 13, 38, 225),
              outline=OURO if sel else (91, 55, 160),
              width=3)
    texto(d, 128, y + 7, nome, BRANCO, 25)
    texto(d, 488, y + 11, desc,
          (255, 238, 238) if sel else (172, 158, 206),
          14, "ra")
texto(d, 52, 518, "versão 0.63.0 · A confirma · B sai do jogo",
      (200, 180, 230), 14)
selo(d, "254 · espelho 0.63.0, não é captura", y=166)
img.save(OUT / "254-menu-replay-ultima-luta.png")

# 255 PLAYBACK COM FAIXA/PROGRESSO
img = tela_luta()
colar(img, sprite("darkness", 19, 340), 340, 452)
colar(img, sprite("alex", 22, 340, espelho=True), 640, 452)
d = ImageDraw.Draw(img, "RGBA")
hud(d, 0.72, 0.41, 64, 30)
faixa_replay(d, "REPLAY 0:47 / 1:35 · 1x · setas 5s · B menu",
             0.49)
texto(d, 480, 104, "última luta gravada no SD (snapshot 60fps)",
      LAV, 19, "ma")
selo(d, "255 · espelho 0.63.0, não é captura", y=132)
img.save(OUT / "255-replay-playback-faixa-progresso.png")

# 256 FIM DO REPLAY + CONTROLES
img = tela_luta()
img.alpha_composite(Image.new("RGBA", (960, 540),
                              (0, 0, 0, 120)))
colar(img, sprite("darkness", 45, 320), 300, 452)
colar(img, sprite("alex", 43, 300, espelho=True), 680, 452)
d = ImageDraw.Draw(img, "RGBA")
hud(d, 0.58, 0.0, 42, 18)
texto(d, 480, 120, "VITÓRIA", OURO, 46, "ma")
caixa(d, 250, 192, 460, 164, OURO)
texto(d, 480, 206, "CONTROLES DO REPLAY", OURO, 22, "ma")
for i, linha in enumerate((
        "START / A · pausa e continua",
        "setas · volta e avança 5s",
        "L / R · velocidade 0,5x · 1x · 2x",
        "B · volta pro menu")):
    texto(d, 480, 242 + i * 26, linha, BRANCO, 19, "ma")
faixa_replay(d, "FIM DO REPLAY · A rever · B menu", 1.0)
selo(d, "256 · espelho 0.63.0, não é captura", y=100)
img.save(OUT / "256-replay-fim-controles.png")
print("renders 254-256 ok")
