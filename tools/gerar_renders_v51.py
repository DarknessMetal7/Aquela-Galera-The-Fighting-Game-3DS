#!/usr/bin/env python3
"""Renders-espelho 218-220 (0.51.0 SAVE ROBUSTO, NAO sao
capturas do 3DS): 218 tela de OPCOES com "salvo no SD";
219 placar + conteudo do arquivo RFPT2; 220 escrita
atomica .tmp/.bak e leitura com fallback. Sprites reais
do gfx/, layout 960x540."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source" / "main.c").read_text()
assert '#define VERSAO_JOGO "0.51.0"' in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
VERDE = (62, 205, 105)
VERM = (248, 113, 113)
FUNDO = (12, 7, 28)


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(nome, frame, altura, espelho=False):
    img = Image.open(GFX / f"{nome}_f{frame:02d}.png").convert("RGBA")
    larg = round(img.width * altura / img.height)
    img = img.resize((larg, altura), Image.LANCZOS)
    if espelho:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img


def retrato(nome, lado):
    img = Image.open(GFX / f"retrato_{nome}.png").convert("RGBA")
    return img.resize((lado, lado), Image.LANCZOS)


def tela_base():
    img = Image.open(GFX / "cenario_bar.png").convert("RGBA")
    img = img.resize((960, 540), Image.LANCZOS)
    img.alpha_composite(Image.new("RGBA", (960, 540),
                                  (8, 4, 22, 150)))
    return img


def texto(d, x, y, s, cor=BRANCO, tam=24, ancora="la"):
    d.text((x + 2, y + 2), s, font=fonte(tam), fill=(0, 0, 0),
           anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=ancora)


def caixa(d, x, y, w, h, borda=(139, 92, 246)):
    d.rectangle([x, y, x + w, y + h], fill=(12, 6, 28, 225),
                outline=borda, width=3)


# 218 OPCOES espelho do layout real + aviso novo
img = tela_base(); d = ImageDraw.Draw(img)
caixa(d, 150, 24, 660, 492)
texto(d, 480, 34, "OPÇÕES", BRANCO, 46, "ma")
d.line([300, 92, 660, 92], fill=(220, 38, 38), width=3)
linhas = [("Tempo do round", "99 seg"),
          ("Dificuldade da CPU", "Difícil"),
          ("Som", "Ligado"), ("Música", "Ligada"),
          ("Cenário", "Usina do Metal"),
          ("Hitbox no treino", "Desligada")]
for i, (rot, val) in enumerate(linhas):
    y = 128 + i * 50
    if i == 1:
        d.rectangle([182, y - 28, 592, y + 22],
                    fill=(76, 18, 120), outline=OURO, width=3)
    texto(d, 250, y - 3, rot, BRANCO if i == 1 else
          (226, 216, 248), 28, "lm")
    caixa(d, 600, y - 25, 200, 50,
          OURO if i == 1 else (139, 92, 246))
    if i == 1:
        texto(d, 618, y - 3, "<", OURO, 28, "mm")
        texto(d, 782, y - 3, ">", OURO, 28, "mm")
    texto(d, 700, y - 3, val, OURO, 21 if len(val) > 10 else 26, "mm")
texto(d, 480, 430, "Fácil, Normal ou Difícil · salvo no SD",
      (255, 238, 238), 19, "ma")
caixa(d, 380, 452, 200, 52)
texto(d, 480, 478, "VOLTAR (B)", BRANCO, 26, "mm")
img.convert("RGB").save(OUT / "218-opcoes-salvo-no-sd.png")

# 219 placar + arquivo RFPT2 por dentro
img = tela_base(); d = ImageDraw.Draw(img)
caixa(d, 60, 30, 480, 480)
texto(d, 300, 44, "PONTUAÇÕES", BRANCO, 40, "ma")
placar = [("darkness", "DARKNESS", 123456),
          ("batuta", "BATUTA", 42000),
          ("mushi", "MUSHI", 35000),
          ("alex", "ALEX", 28000),
          ("nuscas", "NUSCAS", 22000),
          ("piu", "PIU", 16000)]
for i, (quem, nome, pts) in enumerate(placar):
    y = 142 + i * 56
    img.alpha_composite(retrato(quem, 46), (92, y - 23))
    d = ImageDraw.Draw(img)
    texto(d, 155, y, f"{i + 1}. {nome}",
          OURO if i == 0 else BRANCO, 26, "lm")
    texto(d, 505, y, f"{pts:,}".replace(",", "."),
          OURO if i == 0 else LAV, 26, "rm")
caixa(d, 575, 30, 340, 480, VERDE)
texto(d, 745, 66, "real-fighters-", LAV, 22, "ma")
texto(d, 745, 94, "pontos.txt", LAV, 22, "ma")
arquivo = ["RFPT2", "0 123456", "1 42000", "4 35000",
           "5 28000", "2 22000", "3 16000", "6 10000",
           "0 5000", "OPT 99 2 1 1 1 0", "CHK 8f3ac21e"]
for i, linha in enumerate(arquivo):
    cor = OURO if linha.startswith(("OPT", "CHK")) else BRANCO
    texto(d, 745, 132 + i * 32, linha, cor, 23, "ma")
texto(d, 745, 484, "checksum confere = vale", VERDE, 18, "ma")
img.convert("RGB").save(OUT / "219-placar-arquivo-rfpt2.png")

# 220 escrita atomica + fallback de leitura
img = tela_base()
img.alpha_composite(sprite("darkness", 0, 300), (30, 215))
img.alpha_composite(sprite("piu", 0, 300, espelho=True),
                    (760, 215))
d = ImageDraw.Draw(img)
texto(d, 480, 42, "SAVE QUE NÃO QUEBRA", BRANCO, 44, "ma")
passos = [("1. grava .tmp", "confere fflush/fclose"),
          ("2. atual vira .bak", "recorde anterior guardado"),
          ("3. .tmp vira o oficial", "rename: tudo ou nada"),
          ("desligou no meio?", "oficial antigo intacto"),
          ("oficial corrompeu?", "lê o .bak sozinho"),
          ("arquivo antigo RFPT1?", "migra na próxima gravação")]
for i, (a, b) in enumerate(passos):
    y = 108 + i * 66
    caixa(d, 250, y, 460, 56,
          VERDE if i < 3 else (139, 92, 246))
    texto(d, 480, y + 8, a, OURO if i >= 3 else BRANCO,
          24, "ma")
    texto(d, 480, y + 36, b, LAV, 18, "ma")
img.convert("RGB").save(OUT / "220-save-atomico-fallback.png")
print("renders 218-220 gerados")
