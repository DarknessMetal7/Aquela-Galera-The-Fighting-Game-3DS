#!/usr/bin/env python3
"""Renders-espelho 473-475 da 0.141.0 (desenho novo
do Piu 5/6, opcao C): frames reais
piu_f60-f71 + dx/escX reais das tabelas do
main.c, sobre fundo de palco desenhado. Espelho,
NAO captura do 3DS. Guardados sem apresentar
(regra 3 imagens/3h, proxima 22:04)."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
MAIN = (BASE / "source/main.c").read_text()
FR = {}
m = re.search(r"FR_PC_ASSINATURA=108(.*?)FR_PC_MEIO_GUARDA_ASSIN=119",
              MAIN, re.S)
for nome, num in re.findall(r"(FR_PC_\w+)=(\d+)",
                            "FR_PC_ASSINATURA=108" + m.group(1)
                            + "FR_PC_MEIO_GUARDA_ASSIN=119"):
    FR[nome] = int(num) - 108 + 60  # enum -> arquivo f60-f71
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


def desenhar(img, chao, cx, quadro, altura=290):
    frame, _t, dx, dy, escx, escy, _i, _s = quadro
    num = FR[frame]
    spr = Image.open(BASE / f"gfx/piu_f{num}.png")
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
    ent = tabela("CLIP_PIU_ENTRADA_TICK_Q")
    faixa("0.141.0 Piu desenho C - entrada: "
          "aponta, prepara, golpe com nota",
          [ent[t] for t in (0, 12, 20, 38, 52, 62)],
          ["assinatura", "meio", "preparo",
           "golpe nota", "ATIVO rastro", "retorno"],
          "473-piu-c-entrada-golpe.png")
    nota = tabela("CLIP_PIU_NOTA_TICK_Q")
    faixa("0.141.0 Piu desenho C - nota: prepara, "
          "golpe, ativo, volta pra guarda",
          [nota[t] for t in (0, 3, 5, 9, 15, 21)],
          ["preparo", "meio", "golpe nota",
           "ATIVO rastro", "retorno", "guarda"],
          "474-piu-c-nota-ativo.png")
    idle = tabela("CLIP_PIU_IDLE_TICK_Q")
    vit = tabela("CLIP_PIU_VITORIA_TICK_Q")
    faixa("0.141.0 Piu desenho C - idle guarda "
          "+ vitoria",
          [idle[0], idle[6], vit[7], vit[15],
           vit[21], vit[24]],
          ["idle", "idle meio", "assinatura",
           "preparo", "golpe nota", "meio ativo"],
          "475-piu-c-idle-vitoria.png")
