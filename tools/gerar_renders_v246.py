#!/usr/bin/env python3
"""Renders-espelho 0.24.6 (NAO e captura do 3DS): SKIN UNICA
por personagem - elenco inteiro na roupa unica, Alex mafioso
(paleto+chapeu) e Mushi tatuador em poses, Nuscas casaco+
touca e Piu detalhado, selecao sem UI de troca (so o nome da
roupa) e Assombrado fixo de olhos vermelhos no HUD Opcao A.
Sprites/retratos reais do gfx/; Alex/Nuscas com altura
compensada da margem 18px (226/208), igual ao main.c."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import GFX, BOLD, altura, palco, sombra, \
    salvar, colar
from gerar_renders_v244 import hud_a, rotulo, retrato, AMARELO, VERMELHO

ALT = altura(1.02)
ALT_MARGEM = ALT * 226 / 208  # Alex/Nuscas: margem chapeu/touca


def alt_de(arq):
    return ALT_MARGEM if arq.startswith(("alex", "nuscas")) else ALT


def cena119():
    # elenco inteiro, cada um na sua roupa unica
    tela = palco()
    elenco = (("darkness_f00.png", "DARKNESS", "Trevas Profundas"),
              ("batuta_f00.png", "BATUTA", "Classico"),
              ("nuscas_f00.png", "NUSCAS", "Casaco e Touca"),
              ("piu_f00.png", "PIU", "Azul do Rap"),
              ("mushi_f00.png", "MUSHI", "Tatuador"),
              ("alex_f00.png", "ALEX", "Mafioso"))
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((480, 30), "SKIN UNICA POR PERSONAGEM",
           font=ImageFont.truetype(BOLD, 36), fill="white",
           anchor="ma", stroke_width=3, stroke_fill=(60, 30, 90))
    for i, (arq, nome, roupa) in enumerate(elenco):
        cx = 88 + i * 157
        sombra(tela, cx, 62)
        colar(tela, arq, cx, alt_de(arq) * 0.92, 1, 1.0)
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((cx, 486), nome, font=ImageFont.truetype(BOLD, 19),
               fill="white", anchor="ma", stroke_width=2,
               stroke_fill="black")
        d.text((cx, 508), roupa, font=ImageFont.truetype(BOLD, 12),
               fill=(216, 180, 254), anchor="ma", stroke_width=2,
               stroke_fill="black")
    rotulo(tela, "RENDER-ESPELHO 0.24.6 - skin unica: elenco "
                 "inteiro (sem troca L/R)")
    salvar(tela, "119-elenco-skin-unica.png")


def poses(titulo, itens, arquivo, legenda):
    tela = palco()
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((480, 30), titulo, font=ImageFont.truetype(BOLD, 34),
           fill="white", anchor="ma", stroke_width=3,
           stroke_fill=(60, 30, 90))
    for i, (arq, nome, vir) in enumerate(itens):
        cx = 130 + i * 235
        sombra(tela, cx, 66)
        colar(tela, arq, cx, alt_de(arq) * 0.94, vir, 1.0)
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((cx, 490), nome, font=ImageFont.truetype(BOLD, 18),
               fill="white", anchor="ma", stroke_width=2,
               stroke_fill="black")
    rotulo(tela, legenda)
    salvar(tela, arquivo)


def cena120():
    poses("ALEX MAFIOSO + MUSHI TATUADOR",
          (("alex_f00.png", "Alex guarda", 1),
           ("alex_f15.png", "Alex soco", 1),
           ("mushi_f00.png", "Mushi guarda", 1),
           ("mushi_f15.png", "Mushi soco", 1)),
          "120-alex-mafioso-mushi-tatuador.png",
          "RENDER-ESPELHO 0.24.6 - Alex paleto+chapeu, "
          "Mushi avental/rosa/tatuagem")


def cena121():
    poses("NUSCAS CASACO+TOUCA + PIU DETALHADO",
          (("nuscas_f00.png", "Nuscas guarda", 1),
           ("nuscas_f17.png", "Nuscas chute", 1),
           ("piu_f00.png", "Piu guarda", 1),
           ("piu_f17.png", "Piu chute", 1)),
          "121-nuscas-casaco-touca-piu.png",
          "RENDER-ESPELHO 0.24.6 - Nuscas casaco+touca, "
          "Piu corrente/costuras/dobras")


def cena122():
    # selecao sem UI de troca + luta com Assombrado fixo
    tela = palco()
    sombra(tela, 300, 77); sombra(tela, 660, 77)
    colar(tela, "alex_f00.png", 300, ALT_MARGEM * 0.92, 1, 1.0)
    colar(tela, "mushi_f00.png", 660, ALT * 0.92, -1, 1.0)
    hud_a(tela, 5, 4, "ALEX", "MUSHI", hp=(0.88, 0.72),
          sub_esq="MAFIOSO: PALETO E CHAPEU",
          sub_dir="TATUADOR VERMELHO/PRETO")
    rotulo(tela, "RENDER-ESPELHO 0.24.6 - luta na skin unica, "
                 "retratos novos no HUD")
    salvar(tela, "122-luta-skin-unica-hud.png")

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
    roupas = ("Trevas Profundas", "Classico", "Casaco e Touca",
              "Azul do Rap", "Tatuador", "Mafioso",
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
    rotulo(tela, "RENDER-ESPELHO 0.24.6 - selecao skin unica + "
                 "Assombrado olhos vermelhos")
    salvar(tela, "123-selecao-skin-unica-assombrado.png")


if __name__ == "__main__":
    cena119(); cena120(); cena121(); cena122()
