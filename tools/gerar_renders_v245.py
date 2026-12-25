#!/usr/bin/env python3
"""Renders-espelho 0.24.5 (NAO e captura do 3DS): boca
original nitida, Alex paleto mafia, Opcoes com Tempo
Infinito, luta HUD Opcao A com timer INF e treino sem
contagem. Sprites/retratos reais do gfx/, geometria do
main.c (HUD 0.24.4 + opcoes)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import GFX, BOLD, altura, palco, sombra, \
    salvar, colar
from gerar_renders_v244 import hud_a, rotulo, AMARELO

ALT = altura(1.02)


def cena114():
    # zoom dos rostos: boca original dos sprites, sem borrao
    tela = palco("cenario_treino.png")
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 540], fill=(8, 4, 18, 150))
    d.text((480, 42), "BOCA ORIGINAL - SEM BORRAO",
           font=ImageFont.truetype(BOLD, 38), fill="white",
           anchor="ma", stroke_width=3, stroke_fill=(60, 30, 90))
    d.text((480, 92), "zoom x3 (nearest) do rosto no idle - "
                       "sorriso original dos sprites",
           font=ImageFont.truetype(BOLD, 19),
           fill=(216, 180, 254), anchor="ma")
    for i, (arq, nome) in enumerate((("alex", "ALEX"),
                                     ("batuta", "BATUTA"),
                                     ("mushi", "MUSHI"),
                                     ("piu", "PIU"))):
        im = Image.open(GFX / f"{arq}_f00.png").convert("RGBA")
        rosto = im.crop((28, 0, 95, 74)).resize((201, 222),
                                                Image.NEAREST)
        x = 36 + i * 232
        d.rectangle([x - 4, 136, x + 205, 362],
                    fill=(26, 12, 48, 255), outline=AMARELO + (255,),
                    width=3)
        tela.alpha_composite(rosto, (x, 140))
        d.text((x + 100, 376), nome,
               font=ImageFont.truetype(BOLD, 24), fill="white",
               anchor="ma", stroke_width=2, stroke_fill="black")
    rotulo(tela, "RENDER-ESPELHO 0.24.5 - boca original nitida "
                 "(zoom dos rostos)")
    salvar(tela, "114-boca-original-zoom.png")


def cena115():
    # Alex paleto mafia em 4 poses + zoom do torso
    tela = palco()
    poses = (("alex_f00.png", "guarda"), ("alex_f15.png", "soco"),
             ("alex_f17.png", "chute"), ("alex_f28.png", "vitoria"))
    for i, (arq, nome) in enumerate(poses):
        cx = 150 + i * 220
        sombra(tela, cx, 70)
        colar(tela, arq, cx, ALT, 1, 1.0)
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((cx, 492), nome, font=ImageFont.truetype(BOLD, 19),
               fill=(226, 216, 248), anchor="ma",
               stroke_width=2, stroke_fill="black")
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((480, 26), "ALEX - PALETO MAFIA",
           font=ImageFont.truetype(BOLD, 34), fill="white",
           anchor="ma", stroke_width=3, stroke_fill=(60, 30, 90))
    d.text((480, 68), "terno escuro, camisa branca, gravata "
                      "escura - sem camisa de metal",
           font=ImageFont.truetype(BOLD, 18),
           fill=(216, 180, 254), anchor="ma")
    rotulo(tela, "RENDER-ESPELHO 0.24.5 - Alex paleto mafia "
                 "(estilo Poderoso Chefao)")
    salvar(tela, "115-alex-paleto-mafia.png")


def cena116():
    # tela de Opcoes (geometria do desenharOpcoesTopo) com
    # Tempo do round = Infinito selecionado
    tela = palco("cenario_treino.png")
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 0, 960, 540], fill=(8, 4, 18, 130))
    d.rectangle([150, 24, 810, 516], fill=(12, 6, 28, 235),
                outline=(139, 92, 246, 255), width=3)
    d.text((480, 38), "OPCOES", font=ImageFont.truetype(BOLD, 46),
           fill="white", anchor="ma", stroke_width=3,
           stroke_fill=(76, 18, 120))
    d.line([300, 96, 660, 96], fill=(220, 38, 38, 200), width=3)
    rot = ("Tempo do round", "Dificuldade da CPU", "Som",
           "Musica", "Cenario", "Hitbox no treino")
    val = ("Infinito", "Normal", "Ligado", "Ligada",
           "Aleatorio", "Desligada")
    for i in range(6):
        y = 118 + i * 50
        if i == 0:
            d.polygon([(182, y - 28), (592, y - 28), (578, y + 22),
                       (168, y + 22)], fill=(124, 58, 237, 255),
                      outline=AMARELO + (255,))
        d.text((250, y - 14), rot[i],
               font=ImageFont.truetype(BOLD, 27),
               fill="white" if i == 0 else (226, 216, 248))
        d.rectangle([600, y - 25, 800, y + 25],
                    fill=(20, 10, 38, 230),
                    outline=(AMARELO if i == 0 else (139, 92, 246))
                    + (255,), width=2)
        d.text((700, y - 14), val[i],
               font=ImageFont.truetype(BOLD, 27), fill=AMARELO,
               anchor="ma")
    d.text((480, 408), "30 seg - 60 seg - 99 seg - Infinito "
                       "(D-pad muda)",
           font=ImageFont.truetype(BOLD, 19),
           fill=(200, 180, 230), anchor="ma")
    d.polygon([(380, 428), (580, 428), (566, 472), (366, 472)],
              fill=(76, 29, 149, 255), outline=(139, 92, 246, 255))
    d.text((480, 438), "VOLTAR (B)",
           font=ImageFont.truetype(BOLD, 26), fill="white",
           anchor="ma")
    d.rectangle([0, 492, 960, 524], fill=(5, 3, 16, 220))
    d.text((480, 498), "RENDER-ESPELHO 0.24.5 - Opcoes: Tempo "
                        "do round Infinito",
           font=ImageFont.truetype(BOLD, 20),
           fill=(216, 180, 254), anchor="ma")
    salvar(tela, "116-opcoes-tempo-infinito.png")


def cena117():
    # luta com tempo infinito: HUD Opcao A + timer INF
    tela = palco()
    sombra(tela, 330, 77); sombra(tela, 640, 77)
    colar(tela, "alex_f00.png", 330, ALT, 1, 1.0)
    colar(tela, "darkness_f00.png", 640, ALT, -1, 1.0)
    hud_a(tela, 5, 0, "ALEX", "DARKNESS", hp=(1.0, 0.88),
          sub_esq="PALETO MAFIA", sub_dir="TEMPO INFINITO",
          timer="INF")
    rotulo(tela, "RENDER-ESPELHO 0.24.5 - HUD Opcao A + timer "
                 "INF (tempo infinito)")
    salvar(tela, "117-luta-hud-a-tempo-infinito.png")


def cena118():
    # treino: infinito automatico, HUD sem contagem
    tela = palco("cenario_treino.png")
    sombra(tela, 330, 77); sombra(tela, 640, 77)
    colar(tela, "piu_f15.png", 330, ALT, 1, 0.9183)
    colar(tela, "mushi_f00.png", 640, ALT, -1, 1.0)
    hud_a(tela, 3, 4, "PIU", "MUSHI", hp=(1.0, 1.0),
          sub_esq="MODO TREINO", sub_dir="TEMPO INFINITO",
          timer="--")
    rotulo(tela, "RENDER-ESPELHO 0.24.5 - treino sem contagem "
                 "(infinito automatico)")
    salvar(tela, "118-treino-sem-contagem.png")


if __name__ == "__main__":
    cena114(); cena115(); cena116(); cena117(); cena118()
