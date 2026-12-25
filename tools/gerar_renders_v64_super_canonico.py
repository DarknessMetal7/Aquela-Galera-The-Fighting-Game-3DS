#!/usr/bin/env python3
"""Renders-espelho 260-262 (0.64.0 SUPER CANONICO +
AUDITORIA DE TRAVESSIA, NAO sao capturas do 3DS):
260 faixa SDM do Batuta com o nome canonico ONDA
SISMICA GIGANTE na congelada; 261 COMANDOS pag.2 com
os 6 nomes canonicos do SUPER; 262 escada do Arcade
(Darkness penultimo -> Assombrado chefao) da auditoria
de travessia. Sprites reais de gfx/."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.64.0"' in src
assert '"ONDA SÍSMICA GIGANTE"' in src

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO = (250, 204, 21)
LAV = (216, 180, 254)
BRANCO = (248, 246, 255)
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
          fundo=(12, 6, 28, 225)):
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
    for i in range(9):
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


def hud(d, nome_esq, nome_dir, vida_esq, vida_dir,
        energia_esq, energia_dir):
    for lado, nome, vida, energia in (
            (0, nome_esq, vida_esq, energia_esq),
            (1, nome_dir, vida_dir, energia_dir)):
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
        # marca dos 70 do SUPER
        mx = ex + 312 * 0.70 if lado == 0 \
            else ex + 312 * 0.30
        d.rectangle([mx - 2, 496, mx + 2, 528],
                    fill=(255, 230, 160))
        texto(d, ex + 8 if lado == 0 else ex + 304, 504,
              f"ENERGIA {energia}", (255, 230, 160), 15,
              "la" if lado == 0 else "ra")
    caixa(d, 436, 8, 88, 74, OURO, (8, 6, 20, 235))
    texto(d, 480, 24, "41", BRANCO, 40, "ma")


# 260 FAIXA SDM COM NOME CANONICO (congelada 30f)
img = tela_luta()
img.alpha_composite(Image.new("RGBA", (960, 540),
                              (2, 0, 10, 96)))
colar(img, sprite("batuta", 19, 340), 320, 452)
colar(img, sprite("mushi", 22, 330, espelho=True), 660, 452)
d = ImageDraw.Draw(img, "RGBA")
hud(d, "BATUTA", "MUSHI", 0.22, 0.68, 30, 55)
texto(d, 480, 356, "SDM · GOLPE DE DESESPERO!",
      (255, 120, 100), 22, "ma")
caixa(d, 180, 384, 600, 58, (255, 90, 70), (10, 4, 24, 235))
d.polygon([(180, 384), (180, 442), (214, 384)],
          fill=(160, 20, 20))
d.polygon([(780, 442), (780, 384), (746, 384)],
          fill=(160, 20, 20))
texto(d, 480, 396, "ONDA SÍSMICA GIGANTE",
      (255, 170, 140), 34, "ma")
selo(d, "260 · espelho 0.64.0, não é captura", y=104)
img.save(OUT / "260-super-canonico-onda-sismica-sdm.png")

# 261 COMANDOS PAG.2 COM OS 6 NOMES CANONICOS
img = fundo_menu()
d = ImageDraw.Draw(img, "RGBA")
caixa(d, 70, 30, 820, 480, OURO, (14, 7, 30, 245))
texto(d, 480, 44, "COMANDOS", OURO, 40, "ma")
texto(d, 480, 92, "2/2 · GOLPES E RESPOSTAS", LAV, 19, "ma")
linhas = [
    "X Punho Sísmico/giro/tremor · Cima+X único",
    "Darkness Teleporte (20) · Batuta Agarrão Potente",
    "Nuscas Agarrão Giratório (20) · Piu Rima atrapalhada",
    "Mushi Arremesso de Judô (25) · Alex Golpe nas Costas",
    "Frente/Trás+especial golpe direcional (20 cada)",
    "Darkness Garra x3 · Batuta Prensa/Guarda Potente",
    "Nuscas Chute/Recuo Giratório · Piu Pandeiro/Trompete",
    "Mushi Agarrão/Postura de Judô · Alex Sumiço/Recuar",
    "Escape agarrão: A defendendo · Rolamento: B caído",
    "Reversal: X caído · Rec. aérea: B caindo no ar",
    "Assombrado copia o estilo · cruzado: defenda longe",
    "SUPER: GARRAS DO ECLIPSE · ONDA SÍSMICA GIGANTE",
    "GIRO SAMAMBAIA TOTAL · BEAT FINAL DA TURMA",
    "JUDÔ QUE JOGA LONGE · CORTE PELAS COSTAS",
]
for i, linha in enumerate(linhas):
    y = 126 + i * 23
    if i % 2 == 0:
        d.rectangle([96, y - 2, 864, y + 20],
                    fill=(42, 32, 74, 255))
    cor = (255, 220, 80) if i >= 11 else \
        LAV if 1 <= i <= 7 else BRANCO
    texto(d, 480, y, linha, cor, 19, "ma")
caixa(d, 300, 458, 360, 40, OURO, (109, 40, 217, 235))
texto(d, 480, 467, "< página · VOLTAR (B) · página >",
      BRANCO, 18, "ma")
selo(d, "261 · espelho 0.64.0, não é captura", y=506)
img.save(OUT / "261-comandos-super-canonico.png")

# 262 ESCADA DO ARCADE (auditoria de travessia)
img = fundo_menu()
colar(img, sprite("piu", 19, 300), 150, 448)
colar(img, sprite("darkness", 0, 320), 800, 448)
d = ImageDraw.Draw(img, "RGBA")
texto(d, 480, 36, "ARCADE · 1 VS 1", OURO, 38, "ma")
texto(d, 480, 84, "PIU na escada: amigos, Darkness "
      "penúltimo, Assombrado chefão", LAV, 19, "ma")
etapas = [("ETAPA 1", "ALEX", BRANCO),
          ("ETAPA 2", "NUSCAS", BRANCO),
          ("ETAPA 3", "BATUTA", BRANCO),
          ("ETAPA 4", "MUSHI", BRANCO),
          ("PENÚLTIMA", "DARKNESS", (255, 220, 80)),
          ("FINAL", "ASSOMBRADO · CHEFÃO", (255, 120, 100))]
for i, (rotulo, nome, cor) in enumerate(etapas):
    y = 130 + i * 52
    caixa(d, 270, y, 420, 44,
          OURO if i >= 4 else (139, 92, 246),
          (18, 13, 38, 230))
    texto(d, 292, y + 10, rotulo, LAV, 17)
    texto(d, 668, y + 7, nome, cor, 22, "ra")
texto(d, 480, 452, "derrota = continua na etapa · "
      "pontos sem farm · cutscene e placar no SD",
      (200, 180, 230), 17, "ma")
selo(d, "262 · espelho 0.64.0, não é captura", y=506)
img.save(OUT / "262-arcade-escada-penultimo-chefao.png")
print("renders 260-262 ok")
