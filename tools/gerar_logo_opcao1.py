#!/usr/bin/env python3
# Logo unificada Aquela Galera The Fighting Game (3DS 0.13.0).
# Fonte/cores do nome iguais a Opcao 1 aprovada pelo Guigo
# (AQUELA branco brush inclinado, GALERA roxo vibrante grande,
# THE FIGHTING GAME branco, corte vermelho/roxo): recorta o
# titulo da arte aprovada, tira o fundo escuro por chave de
# brilho (transparencia), devolve a barra escura inclinada
# atras do subtitulo (contraste/legibilidade) e reforca cor,
# contraste e nitidez sem redesenhar as letras. Sem lavaredas
# nas pontas, sem asset/fonte de terceiros novo.
# Gera gfx/logo.png (512x225, atlas fundos, transparente).
# banner.png/icon.png aprovados NAO mudam (gerar_banner_icone.py).
# Depois: regenerar gfx.zip (gfx/ + icon.png + banner.png).
import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
SRC = (RAIZ.parent / "opcoes" / "aquela-galera" /
       "media-generation-op-o-1-tela-t-tulo-menu-jogo-l-0-"
       "73296d01-a238-4dce-ad04-3a6b9420a5cc.webp")
CAIXA = (230, 40, 1380, 545)


def logo_transparente(largura=512):
    im = Image.open(SRC).convert("RGB").crop(CAIXA)
    im = ImageEnhance.Color(im).enhance(1.10)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Sharpness(im).enhance(1.25)
    a = np.asarray(im).astype(np.int16)
    alfa = np.clip((a.max(axis=2) - 26) * 2.4, 0, 255).astype(np.uint8)
    logo = im.convert("RGBA")
    logo.putalpha(Image.fromarray(alfa).filter(ImageFilter.GaussianBlur(0.7)))
    fundo = Image.new("RGBA", logo.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(fundo, "RGBA")
    d.polygon([(150, 438), (745, 402), (782, 452), (185, 492)],
              fill=(5, 3, 12, 238))
    d.line([(150, 438), (745, 402)], fill=(220, 38, 38, 220), width=3)
    fundo.alpha_composite(logo)
    # Rampa de alfa na borda esquerda: a lua roxa da arte nao
    # termina em corte reto sobre o fundo das telas.
    arr = np.asarray(fundo).astype(np.float32)
    rampa = np.clip(np.arange(arr.shape[1]) / (arr.shape[1] * 0.04), 0, 1) ** 1.5
    arr[:, :, 3] *= rampa[None, :]
    fundo = Image.fromarray(arr.astype(np.uint8))
    altura = round(largura * fundo.height / fundo.width)
    return fundo.resize((largura, altura), Image.LANCZOS)


if __name__ == "__main__":
    destino = RAIZ / "gfx/logo.png"
    antigo = RAIZ / "tools/logo-gotico-antigo.png"
    if destino.exists() and not antigo.exists():
        shutil.copy(destino, antigo)
    img = logo_transparente(512)
    img.quantize(colors=256, method=Image.FASTOCTREE).save(
        destino, optimize=True)
    print("gfx/logo.png", img.size, destino.stat().st_size, "bytes")
