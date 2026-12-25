#!/usr/bin/env python3
"""Renders-espelho 431-433 da 0.126.0 (desenho novo
do Darkness, opcao D): frames reais f60-f71 +
dx/escX reais das tabelas do main.c, sobre fundo
de palco desenhado. Espelho, NAO captura do 3DS.
Guardados sem apresentar (regra 3 imagens/3h)."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
MAIN = (BASE / "source/main.c").read_text()
FR = {}
m = re.search(r"FR_D_CRUZADO=60(.*?)FR_D_MEIO_CRUZADOS=71",
              MAIN, re.S)
for nome, num in re.findall(r"(FR_D_\w+)=(\d+)",
                            "FR_D_CRUZADO=60" + m.group(1)
                            + "FR_D_MEIO_CRUZADOS=71"):
    FR[nome] = int(num)
CQ = re.compile(r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),"
                r"(\d+),(\d+),(-?\d+),(\d+),")


def tabela(nome):
    m = re.search(rf"{nome}\[\d+\]=\{{(.*?)\}};",
                  MAIN, re.S)
    return CQ.findall(m.group(1))


def fonte(tam):
    for caminho in ("/usr/share/fonts/truetype/dejavu/"
                    "DejaVuSans-Bold.ttf",):
        if Path(caminho).exists():
            return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def palco(w, h):
    img = Image.new("RGBA", (w, h), (24, 16, 38, 255))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)],
               fill=(int(24 + 30 * t), int(16 + 10 * t),
                     int(38 + 26 * t), 255))
    chao = h - 70
    d.rectangle([0, chao, w, h], fill=(38, 26, 52, 255))
    d.line([(0, chao), (w, chao)],
           fill=(150, 90, 220, 255), width=3)
    d.ellipse([w - 170, 22, w - 70, 122],
              fill=(226, 214, 240, 255))  # lua
    return img, chao


def desenhar(img, chao, cx, quadro, altura=330):
    frame, _t, dx, dy, escx, escy, _i, _s = quadro
    num = FR[frame]
    spr = Image.open(BASE / f"gfx/darkness_f{num}.png")
    h = int(altura * int(escy) / 100)
    w = int(spr.width * h / spr.height
            * int(escx) / 100)
    spr = spr.resize((w, h), Image.LANCZOS)
    # dx do clip: px da tela de cima -> virtual x2.4,
    # aqui a imagem e 960 de largura (virtual)
    x = int(cx + int(dx) * 2.4 - w / 2)
    y = int(chao - h - int(dy) * 2.25)
    img.alpha_composite(spr, (x, y))


def faixa(titulo, quadros, rotulos, arquivo):
    img, chao = palco(1440, 540)
    d = ImageDraw.Draw(img)
    d.text((24, 18), titulo, font=fonte(30),
           fill=(240, 230, 255, 255))
    n = len(quadros)
    for k, (q, rot) in enumerate(zip(quadros, rotulos)):
        cx = 1440 * (k + 0.5) / n
        desenhar(img, chao, cx, q)
        d.text((cx - 52, chao + 16), rot, font=fonte(19),
               fill=(216, 180, 254, 255))
    img.convert("RGB").save(BASE / "renders" / arquivo)
    print(arquivo)


if __name__ == "__main__":
    ent = tabela("CLIP_DARK_ENTRADA_TICK_Q")
    faixa("0.126.0 Darkness desenho D - entrada: "
          "cruzados abrindo pras garras",
          [ent[t] for t in (0, 16, 26, 44, 57, 68)],
          ["cruzados", "meio", "abrindo",
           "garras", "agachado", "avanco"],
          "431-darkness-d-entrada-cruzados-garras.png")
    gar = tabela("CLIP_GARRA1_TICK_Q")
    faixa("0.126.0 Darkness desenho D - garra: "
          "agacha, avanca, volta pros cruzados",
          [gar[t] for t in (0, 3, 6, 10, 13, 16)],
          ["preparo", "meio", "ATIVO", "volta",
           "abrindo", "cruzados"],
          "432-darkness-d-garra-avanco.png")
    idle = tabela("CLIP_DARK_IDLE_TICK_Q")
    vit = tabela("CLIP_DARK_VITORIA_TICK_Q")
    faixa("0.126.0 Darkness desenho D - idle cruzados "
          "+ vitoria",
          [idle[0], idle[10], vit[8], vit[15],
           vit[20], vit[25]],
          ["idle", "idle meio", "vitoria",
           "agachado", "avanco", "cruzados"],
          "433-darkness-d-idle-vitoria.png")
