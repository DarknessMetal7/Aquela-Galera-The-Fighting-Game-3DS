#!/usr/bin/env python3
"""Renders-espelho 0.24.7 (NAO e captura do 3DS): ALEX/
NUSCAS/MUSHI de volta ao visual original (Alex bandana
azul + camiseta preta, Nuscas camiseta oliva, Mushi
camiseta vermelha), skin unica sem troca L/R, todos na
proporcao do Darkness (escala 1,02, sem margem de
chapeu/touca), Darkness garra, Batuta, Piu azul detalhado
e Assombrado de olhos vermelhos no HUD Opcao A.
Sprites/retratos reais do gfx/."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import GFX, BOLD, altura, palco, sombra, \
    salvar, colar
from gerar_renders_v244 import hud_a, rotulo, retrato, AMARELO, VERMELHO

ALT = altura(1.02)  # todos iguais, sem margem 226/208


def cena124():
    tela = palco()
    elenco = (("darkness_f00.png", "DARKNESS", "Trevas Profundas"),
              ("batuta_f00.png", "BATUTA", "Classico"),
              ("nuscas_f00.png", "NUSCAS", "Camiseta Verde"),
              ("piu_f00.png", "PIU", "Azul Detalhado"),
              ("mushi_f00.png", "MUSHI", "Camisa Vermelha"),
              ("alex_f00.png", "ALEX", "Bandana Azul"))
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((480, 30), "VISUAL ORIGINAL DE VOLTA",
           font=ImageFont.truetype(BOLD, 36), fill="white",
           anchor="ma", stroke_width=3, stroke_fill=(60, 30, 90))
    for i, (arq, nome, roupa) in enumerate(elenco):
        cx = 88 + i * 157
        sombra(tela, cx, 62)
        colar(tela, arq, cx, ALT * 0.92, 1, 1.0)
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((cx, 486), nome, font=ImageFont.truetype(BOLD, 19),
               fill="white", anchor="ma", stroke_width=2,
               stroke_fill="black")
        d.text((cx, 508), roupa, font=ImageFont.truetype(BOLD, 12),
               fill=(216, 180, 254), anchor="ma", stroke_width=2,
               stroke_fill="black")
    rotulo(tela, "RENDER-ESPELHO 0.24.7 - elenco original, "
                 "skin unica (sem troca L/R)")
    salvar(tela, "124-elenco-visual-original.png")


def poses(titulo, itens, arquivo, legenda):
    tela = palco()
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((480, 30), titulo, font=ImageFont.truetype(BOLD, 34),
           fill="white", anchor="ma", stroke_width=3,
           stroke_fill=(60, 30, 90))
    for i, (arq, nome, vir) in enumerate(itens):
        cx = 130 + i * 235
        sombra(tela, cx, 66)
        colar(tela, arq, cx, ALT * 0.94, vir, 1.0)
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((cx, 490), nome, font=ImageFont.truetype(BOLD, 18),
               fill="white", anchor="ma", stroke_width=2,
               stroke_fill="black")
    rotulo(tela, legenda)
    salvar(tela, arquivo)


def cena125():
    poses("ALEX BANDANA + MUSHI VERMELHA",
          (("alex_f00.png", "Alex guarda", 1),
           ("alex_f15.png", "Alex soco", 1),
           ("mushi_f00.png", "Mushi guarda", 1),
           ("mushi_f15.png", "Mushi soco", 1)),
          "125-alex-bandana-mushi-vermelha.png",
          "RENDER-ESPELHO 0.24.7 - Alex sem paleto/chapeu, "
          "Mushi sem avental")


def cena126():
    poses("NUSCAS VERDE + PIU DETALHADO",
          (("nuscas_f00.png", "Nuscas guarda", 1),
           ("nuscas_f17.png", "Nuscas chute", 1),
           ("piu_f00.png", "Piu guarda", 1),
           ("piu_f17.png", "Piu chute", 1)),
          "126-nuscas-oliva-piu.png",
          "RENDER-ESPELHO 0.24.7 - Nuscas sem casaco/touca, "
          "Piu azul detalhado mantido")


def cena127():
    tela = palco()
    sombra(tela, 300, 77); sombra(tela, 660, 77)
    colar(tela, "alex_f00.png", 300, ALT * 0.92, 1, 1.0)
    colar(tela, "mushi_f00.png", 660, ALT * 0.92, -1, 1.0)
    hud_a(tela, 5, 4, "ALEX", "MUSHI", hp=(0.88, 0.72),
          sub_esq="BANDANA AZUL",
          sub_dir="CAMISA VERMELHA")
    rotulo(tela, "RENDER-ESPELHO 0.24.7 - luta original, "
                 "retratos novos no HUD Opcao A")
    salvar(tela, "127-luta-visual-original-hud.png")

    tela = palco("cenario_treino.png")
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 540], fill=(8, 4, 18, 130))
    d.text((480, 44), "SELECAO SEM TROCA DE ROUPA",
           font=ImageFont.truetype(BOLD, 34), fill="white",
           anchor="ma", stroke_width=3, stroke_fill=(60, 30, 90))
    d.text((480, 88), "so o nome da roupa unica - L/R nao troca",
           font=ImageFont.truetype(BOLD, 19), fill=(216, 180, 254),
           anchor="ma")
    nomes = ("DARKNESS", "BATUTA", "NUSCAS", "PIU", "MUSHI",
             "ALEX", "ASSOMBRADO")
    roupas = ("Trevas Profundas", "Classico", "Camiseta Verde",
              "Azul Detalhado", "Camisa Vermelha", "Bandana Azul",
              "Olhos Vermelhos")
    for i in range(7):
        cx = 78 + i * 134
        moldura = AMARELO if i % 2 == 0 else VERMELHO
        retrato(tela, i if i < 6 else None, cx - 56, 150, 112,
                moldura, esp=i >= 4)
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((cx, 282), nomes[i],
               font=ImageFont.truetype(BOLD, 16), fill="white",
               anchor="ma", stroke_width=2, stroke_fill="black")
        d.text((cx, 306), roupas[i],
               font=ImageFont.truetype(BOLD, 11),
               fill=(216, 180, 254), anchor="ma", stroke_width=2,
               stroke_fill="black")
    d.text((480, 380), "Assombrado fixo: olhos vermelhos sempre",
           font=ImageFont.truetype(BOLD, 22), fill=(255, 120, 120),
           anchor="ma", stroke_width=2, stroke_fill="black")
    rotulo(tela, "RENDER-ESPELHO 0.24.7 - selecao skin unica + "
                 "Assombrado olhos vermelhos")
    salvar(tela, "128-selecao-visual-original-assombrado.png")


def cena129():
    # zoom nativo (nearest, sem borrao) da boca/pescoco
    tela = palco("cenario_treino.png")
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 540], fill=(8, 4, 18, 150))
    d.text((480, 30), "BOCA ORIGINAL NITIDA - ZOOM",
           font=ImageFont.truetype(BOLD, 34), fill="white",
           anchor="ma", stroke_width=3, stroke_fill=(60, 30, 90))
    for i, (nome, rot) in enumerate((("alex", "ALEX bandana"),
                                     ("nuscas", "NUSCAS verde"),
                                     ("mushi", "MUSHI vermelha"))):
        im = Image.open(GFX / f"{nome}_f00.png").convert("RGBA")
        zoom = im.crop((30, 0, 95, 72)).resize((260, 288),
                                               Image.NEAREST)
        x = 90 + i * 290
        tela.alpha_composite(zoom, (x, 120))
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((x + 130, 430), rot,
               font=ImageFont.truetype(BOLD, 20), fill="white",
               anchor="ma", stroke_width=2, stroke_fill="black")
    rotulo(tela, "RENDER-ESPELHO 0.24.7 - boca/pescoco "
                 "originais, sem overlay nem borrao")
    salvar(tela, "129-boca-original-zoom.png")


if __name__ == "__main__":
    cena124(); cena125(); cena126(); cena127(); cena129()
