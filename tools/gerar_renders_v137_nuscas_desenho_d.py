#!/usr/bin/env python3
"""Renders-espelho 461-463 da 0.137.0 (desenho novo
do Nuscas 3/6, opcao D): frames reais
nuscas_f60-f71 + dx/escX reais das tabelas do
main.c, sobre fundo de palco desenhado. Espelho,
NAO captura do 3DS. Guardados sem apresentar
(regra 3 imagens/3h, proxima 22:04)."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
MAIN = (BASE / "source/main.c").read_text()
FR = {}
m = re.search(r"FR_ND_ASSINATURA=84(.*?)FR_ND_MEIO_GUARDA_ASSIN=95",
              MAIN, re.S)
for nome, num in re.findall(r"(FR_ND_\w+)=(\d+)",
                            "FR_ND_ASSINATURA=84" + m.group(1)
                            + "FR_ND_MEIO_GUARDA_ASSIN=95"):
    FR[nome] = int(num) - 84 + 60  # enum -> arquivo f60-f71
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
           fill=(220, 90, 60, 255), width=3)
    d.ellipse([w - 170, 22, w - 70, 122],
              fill=(226, 214, 240, 255))  # lua
    return img, chao


def desenhar(img, chao, cx, quadro, altura=330):
    frame, _t, dx, dy, escx, escy, _i, _s = quadro
    num = FR[frame]
    spr = Image.open(BASE / f"gfx/nuscas_f{num}.png")
    h = int(altura * int(escy) / 100)
    w = int(spr.width * h / spr.height
            * int(escx) / 100)
    spr = spr.resize((w, h), Image.LANCZOS)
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
               fill=(254, 200, 160, 255))
    img.convert("RGB").save(BASE / "renders" / arquivo)
    print(arquivo)


if __name__ == "__main__":
    ent = tabela("CLIP_NUSCAS_ENTRADA_TICK_Q")
    faixa("0.137.0 Nuscas desenho D - entrada: "
          "chama, prepara, gira baixo e alto",
          [ent[t] for t in (0, 16, 28, 40, 54, 63)],
          ["assinatura", "meio", "preparo",
           "giro baixo", "GIRO ALTO", "retorno"],
          "461-nuscas-d-entrada-giro.png")
    giro = tabela("CLIP_NUSCAS_GIRO_TICK_Q")
    faixa("0.137.0 Nuscas desenho D - giro: "
          "prepara, baixo, alto, volta",
          [giro[t] for t in (0, 4, 7, 10, 17, 24)],
          ["preparo", "meio", "giro baixo",
           "ATIVO alto", "retorno", "guarda"],
          "462-nuscas-d-giro-samambaia.png")
    idle = tabela("CLIP_NUSCAS_IDLE_TICK_Q")
    vit = tabela("CLIP_NUSCAS_VITORIA_TICK_Q")
    faixa("0.137.0 Nuscas desenho D - idle guarda "
          "+ vitoria",
          [idle[0], idle[10], vit[7], vit[14],
           vit[20], vit[24]],
          ["idle", "idle meio", "assinatura",
           "preparo", "giro baixo", "meio alto"],
          "463-nuscas-d-idle-vitoria.png")
