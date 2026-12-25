#!/usr/bin/env python3
"""Renders-espelho 186-189 (0.42.0 ANIMACAO QUADRO A
QUADRO, NAO sao capturas do 3DS): tiras de subquadros dos
clips expandidos (74 -> 118), lidas das tabelas CQ do
source/main.c, com sprites reais do gfx/, ticks e fases.
Inclui o inbetween de pose (fantasma alpha atras) e o
snap startup->ativo."""
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
src = (BASE / "source" / "main.c").read_text()
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FUNDO = (16, 10, 32, 255)
OURO = (250, 204, 21, 255)
VERDE = (82, 230, 142, 255)
VERMELHO = (235, 60, 60, 255)
AZUL = (120, 180, 255, 255)
ROXO = (196, 132, 255, 255)
CINZA = (190, 181, 220, 255)

FR = {}
for nome, num in re.findall(r"(FR_[A-Z0-9_]+)=(\d+)", src):
    FR.setdefault(nome, int(num))


def clip(nome):
    bloco = re.search(rf"CLIP_{nome}_Q\[\d+\]=\{{(.*?)\}};",
                      src, re.S).group(1)
    out = []
    for m in re.finditer(r"CQ\(([^)]*)\)", bloco):
        v = [x.strip() for x in m.group(1).split(",")]
        out.append((FR[v[0]], int(v[1]),
                    int(v[13]) > int(v[12])))
    return out


def fonte(tam):
    return ImageFont.truetype(BOLD, tam)


def sprite(lutador, fnum, altura):
    im = Image.open(GFX / f"{lutador}_f{fnum:02d}.png") \
        .convert("RGBA")
    escala = altura / im.height
    return im.resize((max(1, round(im.width * escala)),
                      altura), Image.LANCZOS)


def tira(tela, lutador, nome_clip, rotulo, y, fases=None):
    """Uma tira: rotulo + subquadros com q/ticks/frame."""
    d = ImageDraw.Draw(tela, "RGBA")
    qs = clip(nome_clip)
    d.text((18, y + 58), rotulo, font=fonte(19), fill=OURO,
           anchor="lm")
    d.text((18, y + 84), f"{len(qs)} subq.", font=fonte(14),
           fill=CINZA, anchor="lm")
    x = 150
    celula = min(86, (tela.width - 170) // len(qs))
    for i, (fnum, ticks, tem_hit) in enumerate(qs):
        cor = CINZA
        if fases:
            cor = (AZUL if i < 3 else
                   VERMELHO if i < len(qs) - 3 else VERDE)
        d.rounded_rectangle((x, y, x + celula - 4, y + 138),
                            6, fill=(28, 20, 52, 255),
                            outline=cor, width=2)
        im = sprite(lutador, fnum, 104)
        if im.width > celula - 8:  # chao e largo: cabe na celula
            im = im.resize((celula - 8,
                            max(1, round(im.height *
                                         (celula - 8) /
                                         im.width))),
                           Image.LANCZOS)
        tela.alpha_composite(
            im, (x + (celula - 4 - im.width) // 2,
                 y + 112 - im.height))
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((x + (celula - 4) / 2, y + 124),
               f"q{i} f{fnum:02d} {ticks}t",
               font=fonte(11), fill=cor, anchor="mm")
        if tem_hit:
            d.text((x + celula - 12, y + 12), "HIT",
                   font=fonte(10), fill=VERMELHO, anchor="mm")
        x += celula
    return y + 150


def cabecalho(tela, titulo, subtitulo):
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((tela.width / 2, 30), titulo, font=fonte(30),
           fill="white", anchor="mm")
    d.text((tela.width / 2, 60), subtitulo, font=fonte(16),
           fill=ROXO, anchor="mm")


def rodape(tela, texto):
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((tela.width / 2, tela.height - 22), texto,
           font=fonte(15), fill=CINZA, anchor="mm")


def fantasma(tela, lutador, f_atual, f_prox, cx, chao,
             alpha):
    """Espelho do inbetween de pose: proximo frame com
    alpha ATRAS, atual opaco na frente (rosto limpo)."""
    if alpha > 0:
        prox = sprite(lutador, f_prox, 190)
        camada = Image.new("RGBA", prox.size, (0, 0, 0, 0))
        camada.alpha_composite(prox)
        a = camada.getchannel("A").point(
            lambda v: v * alpha // 255)
        camada.putalpha(a)
        tela.alpha_composite(
            camada, (round(cx + 14 - camada.width / 2),
                     chao - camada.height))
    atual = sprite(lutador, f_atual, 190)
    tela.alpha_composite(
        atual, (round(cx - atual.width / 2),
                chao - atual.height))


def main():
    # 186 idle/andar/correr + fantasma crescente
    tela = Image.new("RGBA", (1220, 800), FUNDO)
    cabecalho(tela, "0.42.0 QUADRO A QUADRO - DARKNESS",
              "idle 6>10 - andar 8>12 - correr 8>12 "
              "(ticks somando o mesmo total)")
    y = 86
    y = tira(tela, "darkness", "IDLE", "IDLE", y)
    y = tira(tela, "darkness", "ANDAR", "ANDAR", y)
    y = tira(tela, "darkness", "CORRER", "CORRER", y)
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((18, y + 86), "POSE", font=fonte(19), fill=OURO,
           anchor="lm")
    d.text((18, y + 112), "fantasma", font=fonte(14),
           fill=CINZA, anchor="lm")
    for i, alpha in enumerate((0, 28, 56)):
        cx = 300 + i * 300
        fantasma(tela, "darkness", 31, 30, cx, y + 196, alpha)
        d = ImageDraw.Draw(tela, "RGBA")
        d.text((cx, y + 214),
               f"proxima pose alpha {alpha}/255 atras",
               font=fonte(15), fill=CINZA, anchor="mm")
    rodape(tela, "render-espelho 186 (nao e captura do 3DS) - "
                 "fantasma atras, rosto coberto pelo sprite")
    tela.save(BASE / "renders" /
              "186-quadro-a-quadro-idle-andar-correr.png")

    # 187 golpes com fases + snap
    tela = Image.new("RGBA", (1220, 800), FUNDO)
    cabecalho(tela, "0.42.0 GOLPES EM 3 TEMPOS - MUSHI",
              "startup (azul) - ativo com HIT (vermelho) - "
              "recuperacao (verde)")
    y = 86
    y = tira(tela, "mushi", "SOCO", "SOCO", y, fases=True)
    y = tira(tela, "mushi", "CHUTE", "CHUTE", y, fases=True)
    y = tira(tela, "mushi", "ESPECIAL", "ESPECIAL", y,
             fases=True)
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((18, y + 86), "SNAP", font=fonte(19), fill=OURO,
           anchor="lm")
    d.text((18, y + 112), "sem fantasma", font=fonte(14),
           fill=CINZA, anchor="lm")
    fantasma(tela, "mushi", 37, 15, 330, y + 196, 0)
    fantasma(tela, "mushi", 15, 37, 760, y + 196, 48)
    d = ImageDraw.Draw(tela, "RGBA")
    d.text((330, y + 214),
           "startup -> ativo: alpha 0 (impacto seco)",
           font=fonte(15), fill=VERMELHO, anchor="mm")
    d.text((760, y + 214),
           "ativo -> recuperacao: fantasma alpha 48",
           font=fonte(15), fill=CINZA, anchor="mm")
    rodape(tela, "render-espelho 187 (nao e captura do 3DS) - "
                 "hitbox so no ativo, alcance igual")
    tela.save(BASE / "renders" /
              "187-quadro-a-quadro-golpes-snap.png")

    # 188 pular/apanhar/bloquear/agachar
    tela = Image.new("RGBA", (1220, 760), FUNDO)
    cabecalho(tela, "0.42.0 PULO E REACOES - PIU",
              "pular 5>8 - apanhar 4>7 - bloquear 3>6 - "
              "agachar 3>6")
    y = 86
    y = tira(tela, "piu", "PULAR", "PULAR", y)
    y = tira(tela, "piu", "APANHAR", "APANHAR", y)
    y = tira(tela, "piu", "BLOQUEAR", "BLOQUEAR", y)
    y = tira(tela, "piu", "AGACHAR", "AGACHAR", y)
    rodape(tela, "render-espelho 188 (nao e captura do 3DS) - "
                 "so frames existentes do atlas")
    tela.save(BASE / "renders" /
              "188-quadro-a-quadro-pulo-reacoes.png")

    # 189 cair/levantar/taunt/vitoria
    tela = Image.new("RGBA", (1220, 760), FUNDO)
    cabecalho(tela, "0.42.0 QUEDA E FINAL - ALEX",
              "cair 6>9 - levantar 5>8 - taunt 4>7 - "
              "vitoria 4>7")
    y = 86
    y = tira(tela, "alex", "CAIR", "CAIR", y)
    y = tira(tela, "alex", "LEVANTAR", "LEVANTAR", y)
    y = tira(tela, "alex", "TAUNT", "TAUNT", y)
    y = tira(tela, "alex", "VITORIA", "VITORIA", y)
    rodape(tela, "render-espelho 189 (nao e captura do 3DS) - "
                 "74 > 118 subquadros, gfx.zip 304")
    tela.save(BASE / "renders" /
              "189-quadro-a-quadro-queda-final.png")
    print("renders 186-189 gerados")


if __name__ == "__main__":
    main()
