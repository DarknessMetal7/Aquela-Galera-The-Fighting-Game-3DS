#!/usr/bin/env python3
"""Renders-espelho 0.22.0 (NAO e captura do 3DS): inbetweens
por codigo em idle/andar/correr/ataque. Sprites/cenarios
reais do gfx/, geometria virtual 960x540 do main.c e a
MESMA formula do transformInbetween (hold+fator+easing,
dx=0 no passo, antecipacao solta 35%). Darkness magrinho
cabelao roxo, Batuta 1.06 largura x0.88, chama/garra
alongada (nunca bola roxa), sem raposa."""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFont
from gerar_renders_v21 import (BASE, GFX, OUT, BOLD, CHAO, altura,
                               palco, sombra, impacto, hud, salvar)

random.seed(22)
FRAC = {0: 1.0, 3: .9904, 7: .9423, 15: .9183, 17: .9615,
        19: .9712, 20: .9375}  # FR_FRAC do main.c (f>=30: 1.0)

def ease(a, hold):
    if a <= hold:
        return 0.0
    t = min(1.0, (a - hold) / (1.0 - hold))
    return t * t * (3 - 2 * t)

def interp(q, n, alpha, hold, fator):
    e = ease(alpha, hold) * fator
    return tuple(q[i] + (n[i] - q[i]) * e for i in range(5))

# quadros (dx,dy,escX,escY,incl) copiados das tabelas CQ
IDLE = [(0,0,100,100,0),(1,-3,99,101,3),(2,-5,98,102,5),
        (1,-3,99,101,2),(0,-1,100,100,0),(-1,1,101,99,-3)]
ANDAR = [(0,0,102,98,4),(0,-2,100,100,6),(0,-4,99,101,7),
         (0,-1,100,100,5)] * 2
CORRER = [(0,1,105,96,11),(0,-4,103,98,13),(0,-7,101,100,14),
          (0,-3,102,99,12)] * 2
SOCO = [(-4,1,98,99,-8),(-6,2,96,98,-11),(7,0,104,99,10),
        (9,0,106,98,12),(2,0,100,100,3)]
CHUTE = [(-4,2,98,98,-8),(-6,3,96,97,-12),(8,0,105,98,13),
         (10,1,107,97,15),(2,1,100,99,4)]
ESP = [(-5,1,97,99,-9),(-7,2,95,98,-12),(8,0,105,99,11),
       (10,0,107,98,13),(2,0,100,100,3)]
GOLPE = [(0.55,0.35),(0.55,0.35),(0.0,0.85),(0.20,0.65),(0.15,0.70)]
NEUTRO = (0,0,100,100,0)

def colar2(tela, nome, frame, cx, alt, tr, virado=1, larg=1.0,
           chao=CHAO, flash=False):
    dx, dy, escX, escY, incl = tr
    im = Image.open(GFX / nome).convert("RGBA")
    frac = FRAC.get(frame, 1.0)
    h = int(alt * frac * escY / 100)
    w = int(im.width * (alt * frac) / im.height * escX / 100 * larg)
    im = im.resize((max(w,1), max(h,1)), Image.LANCZOS)
    if virado < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if flash:
        branco = Image.new("RGBA", im.size, (255,255,255,255))
        branco.putalpha(im.getchannel("A"))
        im = Image.blend(im, branco, 0.32)
    cx = cx + virado * dx * 2.4 * alt / 350
    pes = chao + dy * 2.25 * alt / 350
    # inclinacao em 6 fatias, pe fixo (igual spriteT)
    sil = Image.new("RGBA", im.size, (6,3,12,255))
    sil.putalpha(im.getchannel("A"))
    for camada, ox, oy in ((sil,-3,0),(sil,3,0),(sil,0,-3),
                           (sil,0,3),(im,0,0)):
        for k in range(6):
            y0, y1 = im.height*k//6, im.height*(k+1)//6
            fatia = camada.crop((0, y0, im.width, y1))
            desl = virado * incl * (1-(k+0.5)/6) * alt / 350
            tela.alpha_composite(
                fatia, (int(cx - im.width/2 + desl + ox),
                        int(pes - im.height + y0 + oy)))
    return cx, pes

def faixa(tela, texto):
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([0, 498, 960, 540], fill=(5,3,16,235))
    d.text((480, 506), texto, font=ImageFont.truetype(BOLD, 20),
           fill=(216,180,254), anchor="ma")

def rotulo(tela, x, y, texto, cor=(255,255,255), tam=19):
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((x, y), texto, font=ImageFont.truetype(BOLD, tam),
           fill=cor, anchor="ma", stroke_width=2,
           stroke_fill=(5,3,16))

def sequencia(tela, quem, frames, clip, passos, alt, hold_fator,
              larg=1.0, chao=CHAO, x0=95, dx_painel=155):
    """passos: lista de (qi, alpha, rotulo)"""
    for s, (qi, alpha, rot) in enumerate(passos):
        hold, fator = (hold_fator[qi] if isinstance(hold_fator, list)
                       else hold_fator)
        prox = NEUTRO if (len(clip) == 5 and qi == 4) \
            else clip[(qi+1) % len(clip)]
        tr = interp(clip[qi], prox, alpha, hold, fator)
        cx = x0 + s * dx_painel
        sombra(tela, cx, 52)
        colar2(tela, f"{quem}_f{frames[qi]:02d}.png", frames[qi],
               cx, alt, tr, larg=larg, chao=chao)
        rotulo(tela, cx, chao + 22, rot, tam=17)

def cena77():
    tela = palco("cenario_treino.png")
    passos = [(0,0,"quadro 1"),(0,.6,"meio"),(0,1,"quase troca"),
              (1,0,"quadro 2"),(1,1,"quase troca"),(2,0,"quadro 3")]
    sequencia(tela, "darkness", [0,30,31,30,0,31], IDLE, passos,
              300, (0.25,0.60))
    faixa(tela, "RENDER-ESPELHO 0.22.0 - idle: inbetween da guarda, sem salto")
    salvar(tela, "77-idle-inbetween.png")

def cena78():
    tela = palco()
    d = ImageDraw.Draw(tela, "RGBA")
    passos = [(0,0,"contato"),(0,.5,"segura"),(0,1,"solta"),
              (1,0,"passagem"),(2,0,"voo"),(3,1,"proximo pe")]
    sequencia(tela, "batuta", [3,33,32,33,3,33], ANDAR, passos,
              300, (0.50,0.65), larg=.88)
    for s in range(6):  # eixo do pe de apoio: dx=0 sempre
        x = 95 + s*155
        d.line([x, CHAO-14, x, CHAO+18], fill=(74,222,128,220), width=3)
    faixa(tela, "RENDER-ESPELHO 0.22.0 - andar: contato segurado, pe nao desliza")
    salvar(tela, "78-andar-inbetween.png")

def cena79():
    tela = palco()
    d = ImageDraw.Draw(tela, "RGBA")
    passos = [(0,0,"contato"),(0,1,"arranca"),(1,0,"passagem"),
              (2,0,"voo"),(2,1,"quase troca"),(3,0,"recupera")]
    for s in range(6):
        x = 88 + s*148
        for k in range(3):
            y = CHAO - 80 - k*60
            d.line([x-86, y, x-58, y], fill=(255,240,200,110), width=3)
    sequencia(tela, "alex", [7,35,34,35,7,35], CORRER, passos,
              285, (0.35,0.70), x0=88, dx_painel=148)
    faixa(tela, "RENDER-ESPELHO 0.22.0 - correr: voo fluido, passada pela distancia")
    salvar(tela, "79-correr-inbetween.png")

def cena80():
    tela = palco("cenario_treino.png")
    passos = [(0,0,"antecipa"),(1,1,"solta 35%"),(2,0,"ATIVO"),
              (3,0,"extensao"),(4,.6,"recupera")]
    sequencia(tela, "darkness", [37,37,15,15,30], SOCO, passos,
              300, GOLPE, x0=120, dx_painel=180)
    d = ImageDraw.Draw(tela, "RGBA")
    cx = 120 + 2*180  # hitbox so no painel ativo (frame data igual)
    camada = Image.new("RGBA", tela.size, (0,0,0,0))
    dc = ImageDraw.Draw(camada)
    dc.rectangle([cx+52, CHAO-262, cx+132, CHAO-200],
                 fill=(235,60,60,55), outline=(235,60,60,255), width=3)
    tela.alpha_composite(camada)
    rotulo(tela, cx+92, CHAO-292, "hitbox", (255,120,120), 17)
    impacto(tela, cx+132, CHAO-230, 1, 0.8)
    faixa(tela, "RENDER-ESPELHO 0.22.0 - soco: impacto cheio no 1o frame ativo")
    salvar(tela, "80-soco-inbetween.png")

def cena81():
    tela = palco()
    d = ImageDraw.Draw(tela, "RGBA")
    d.rectangle([18, 14, 300, 50], fill=(5,3,16,215),
                outline=(250,204,21,255), width=2)
    d.text((32, 19), "CHUTE DO PIU",
           font=ImageFont.truetype(BOLD, 23), fill=(250,204,21))
    d.rectangle([18, 300, 205, 372], fill=(5,3,16,215),
                outline=(74,222,128,255), width=2)
    d.text((32, 308), "ESPECIAL", font=ImageFont.truetype(BOLD, 23),
           fill=(74,222,128))
    d.text((32, 336), "DO NUSCAS", font=ImageFont.truetype(BOLD, 23),
           fill=(74,222,128))
    d.line([0, 240, 960, 240], fill=(255,220,150,120), width=2)
    sequencia(tela, "piu", [38,38,17,17,30], CHUTE,
              [(1,1,"solta 35%"),(2,0,"ATIVO"),(3,0,"extensao")],
              190, GOLPE, chao=240, x0=300, dx_painel=215)
    sequencia(tela, "nuscas", [39,39,19,19,30], ESP,
              [(1,1,"carrega"),(2,0,"ATIVO"),(4,.6,"recupera")],
              172, GOLPE, chao=460, x0=300, dx_painel=215)
    faixa(tela, "RENDER-ESPELHO 0.22.0 - chute/especial: mesmo timing, mais fluidez")
    salvar(tela, "81-chute-especial-inbetween.png")

def garra(tela, x, y, dir_=1):
    """chama/garra das trevas alongada (nunca bola roxa)"""
    d = ImageDraw.Draw(tela, "RGBA")
    for k, comp in enumerate((132, 104, 78, 52)):  # linguas atras
        d.polygon([(x-dir_*comp, y-34+k*22),
                   (x-dir_*30, y-26+k*16), (x-dir_*12, y-12+k*9)],
                  fill=(192,64,255,190) if k % 2 else (147,82,255,190))
    d.polygon([(x+dir_*64, y-4), (x+dir_*18, y-22),
               (x-dir_*34, y-20), (x-dir_*78, y+2),
               (x-dir_*30, y+22), (x+dir_*22, y+16)],
              fill=(38,16,66,250))
    d.polygon([(x+dir_*46, y), (x-dir_*20, y-12), (x-dir_*44, y),
               (x-dir_*20, y+12)], fill=(170,90,255,240))
    d.polygon([(x+dir_*30, y), (x-dir_*8, y-5), (x-dir_*20, y),
               (x-dir_*8, y+5)], fill=(240,225,255,255))
    for k in (-1, 0, 1):  # 3 garras ligadas ao corpo
        d.polygon([(x+dir_*96, y+k*20), (x+dir_*48, y+k*20-7),
                   (x+dir_*56, y+k*20+8)], fill=(216,180,254,255))

def cena82():
    tela = palco()
    sombra(tela, 300); sombra(tela, 660, 70)
    tr = interp(CORRER[2], CORRER[3], 0.8, 0.35, 0.70)
    colar2(tela, "darkness_f34.png", 34, 300, altura(1.02), tr)
    tr2 = interp(IDLE[1], IDLE[2], 0.7, 0.25, 0.60)
    colar2(tela, "batuta_f30.png", 30, 660, altura(1.06), tr2,
           virado=-1, larg=.88)
    garra(tela, 522, CHAO-215, 1)
    hud(tela, "DARKNESS", "BATUTA",
        "RENDER-ESPELHO 0.22.0 - luta fluida: correr/idle/garra",
        hp=(1.0, .94))
    salvar(tela, "82-luta-fluida-garra.png")

if __name__ == "__main__":
    cena77(); cena78(); cena79(); cena80(); cena81(); cena82()
