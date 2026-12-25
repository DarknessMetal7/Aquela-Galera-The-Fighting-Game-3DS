#!/usr/bin/env python3
# Renders 0.9.0: folha de clips MUGEN + luta na Usina viva com
# hitbox/hurtbox. Le as tabelas CLIP_*_Q de source/main.c (fonte
# unica: frame, ticks, offset, escala, smear, caixas) e desenha
# com os sprites reais de gfx/ (Darkness). Render de conferencia,
# nao captura do aparelho.
import json
import math
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
FR = json.load(open(RAIZ / "tools/frames_frac.json"))
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CLIPS = [("IDLE", "idle"), ("ANDAR", "andar"), ("CORRER", "correr"),
         ("PULAR", "pular"), ("SOCO", "soco"), ("CHUTE", "chute"),
         ("ESPECIAL", "especial"), ("APANHAR", "apanhar"),
         ("BLOQUEAR", "bloquear"), ("AGACHAR", "agachar"),
         ("CAIR", "cair"), ("LEVANTAR", "levantar"),
         ("TAUNT", "taunt"), ("VITORIA", "vitoria")]


def ler_clips():
    s = (RAIZ / "source/main.c").read_text()
    # constantes FR_* do enum do atlas
    base = {"FR_IDLE": 0, "FR_ANDAR": 3, "FR_CORRER": 7, "FR_PULAR": 11,
            "FR_SOCO_ANT": 14, "FR_SOCO": 15, "FR_CHUTE_ANT": 16,
            "FR_CHUTE": 17, "FR_ESP_ANT": 18, "FR_ESP": 19,
            "FR_HIT": 20, "FR_HIT2": 21, "FR_BLOCK": 22,
            "FR_AGACHAR": 23, "FR_CAIR": 24, "FR_CHAO": 25,
            "FR_LEVANTAR": 26, "FR_TAUNT": 27, "FR_VITORIA": 28}
    clips = {}
    for nome, _ in CLIPS:
        m = re.search(rf"CLIP_{nome}_Q\[\d+\]=\{{(.*?)\}};", s, re.S)
        quadros = []
        for linha in m.group(1).split("\n"):
            mm = re.search(r"CQ\((.*)\)", linha)
            if not mm:
                continue
            a = [x.strip() for x in mm.group(1).split(",")]
            assert len(a) == 16, (nome, a)
            fexpr = a[0]
            frame = base[re.match(r"[A-Z_0-9]+", fexpr).group(0)]
            if "+" in fexpr:
                frame += int(fexpr.split("+")[1])
            quadros.append(dict(
                frame=frame, ticks=int(a[1]), dx=int(a[2]), dy=int(a[3]),
                escX=int(a[4]), escY=int(a[5]), incl=int(a[6]),
                smear=int(a[7]), hurt=tuple(map(int, a[8:12])),
                hit=tuple(map(int, a[12:16]))))
        clips[nome] = quadros
    return clips


def sprite(quem, frame, altura):
    """Sprite recortado igual ao spriteT (FR_FRAC/FR_DY)."""
    pes_dy = altura * FR["dy"][quem][frame]
    alt = altura * FR["frac"][quem][frame]
    sp = Image.open(RAIZ / "gfx" / f"{quem}_f{frame:02d}.png").convert("RGBA")
    h = max(1, round(alt))
    w = max(1, round(sp.width * alt / sp.height))
    return sp.resize((w, h), Image.LANCZOS), pes_dy


def desenhar_quadro(im, quem, q, cx, pes, altura, virado=1, caixas=True):
    d = ImageDraw.Draw(im, "RGBA")
    esc = altura / 350.0  # caixa local (tela cima) -> render
    if q["smear"]:
        sp, dy = sprite(quem, q["frame"], altura * q["escY"] / 100)
        sp = sp.resize((round(sp.width * q["escX"] / 100 * 1.22), sp.height),
                       Image.LANCZOS)
        sil = Image.new("RGBA", sp.size, (147, 82, 255, 110))
        sil.putalpha(sp.split()[3].point(lambda a: a * 110 // 255))
        x = cx + (q["dx"] - 8) * esc * virado - sp.width / 2
        im.alpha_composite(sil, (round(x), round(pes - sp.height - dy
                                                  + q["dy"] * esc)))
    sp, dy = sprite(quem, q["frame"], altura * q["escY"] / 100)
    sp = sp.resize((max(1, round(sp.width * q["escX"] / 100)), sp.height),
                   Image.LANCZOS)
    if virado < 0:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    x = cx + q["dx"] * esc * virado - sp.width / 2
    im.alpha_composite(sp, (round(x), round(pes - sp.height - dy
                                            + q["dy"] * esc)))
    if caixas:
        for caixa, cor in [(q["hurt"], (74, 222, 128)), (q["hit"], (235, 60, 60))]:
            if caixa[1] <= caixa[0]:
                continue
            x0 = cx + (caixa[0] if virado > 0 else -caixa[1]) * esc * 2.4 / 2.4
            x1 = cx + (caixa[1] if virado > 0 else -caixa[0]) * esc
            # caixa local ja esta em px de tela de cima; render usa
            # a mesma escala do sprite (altura 350 virt = 156 tela)
            k = altura / 156.0
            x0 = cx + (caixa[0] if virado > 0 else -caixa[1]) * k
            x1 = cx + (caixa[1] if virado > 0 else -caixa[0]) * k
            y1 = pes - caixa[2] * k
            y0 = pes - caixa[3] * k
            ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(ov, "RGBA").rectangle(
                [x0, y0, x1, y1], fill=cor + (60,), outline=cor + (255,),
                width=2)
            im.alpha_composite(ov)
    d.line([(cx - 26, pes), (cx + 26, pes)], fill=(250, 204, 21, 160), width=1)


def folha_clips(clips):
    cel_w, cel_h, rot = 118, 168, 92
    larg = rot + 8 * cel_w + 16
    alt = 54 + len(CLIPS) * cel_h + 10
    im = Image.new("RGBA", (larg, alt), (14, 8, 22, 255))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((16, 14), "AQUELA GALERA 3DS 0.9.0 - CLIPS MUGEN (Darkness, "
           "caixas do quadro: verde hurt, vermelho hit)",
           font=ImageFont.truetype(F, 19), fill=(255, 220, 160, 255))
    for r, (nome, rotulo) in enumerate(CLIPS):
        y0 = 54 + r * cel_h
        d.text((10, y0 + 60), rotulo, font=ImageFont.truetype(F, 17),
               fill=(216, 180, 254, 255))
        d.text((10, y0 + 84), f"{len(clips[nome])} quadros",
               font=ImageFont.truetype(FN, 13), fill=(170, 155, 205, 255))
        for c, q in enumerate(clips[nome]):
            x0 = rot + c * cel_w
            d.rectangle([x0, y0 + 4, x0 + cel_w - 6, y0 + cel_h - 8],
                        fill=(24, 14, 44, 255), outline=(91, 55, 160, 255))
            desenhar_quadro(im, "darkness", q, x0 + cel_w / 2 - 3,
                            y0 + cel_h - 34, 132)
            d.text((x0 + 6, y0 + cel_h - 28), f"{q['ticks']}t",
                   font=ImageFont.truetype(F, 13), fill=(250, 204, 21, 255))
            if q["smear"]:
                d.text((x0 + cel_w - 52, y0 + cel_h - 28), "smear",
                       font=ImageFont.truetype(FN, 12),
                       fill=(196, 132, 255, 255))
    im.convert("RGB").save(RAIZ / "renders/30-clips-mugen.png")
    print("renders/30-clips-mugen.png", im.size)


def luta_usina(clips):
    # 800x480 = tela de cima x2 (400x240)
    im = Image.new("RGBA", (800, 480), (4, 3, 10, 255))
    bg = Image.open(RAIZ / "gfx/cenario_bar.png").convert("RGBA")
    dw = round(800 * 1.16)
    dh = round(dw * bg.height / bg.width)
    im.paste(bg.resize((dw, dh), Image.LANCZOS),
             (-(dw - 800) // 2, -round((dh - 480) * 0.62)))
    d = ImageDraw.Draw(im, "RGBA")
    # refletores (overlay translucido, igual ao alpha do jogo)
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov, "RGBA")
    for k in range(4):
        bx = 150 + k * 220
        varre = math.sin(1.2 + k * 1.7) * 120
        od.polygon([(bx - 16, 0), (bx + 16, 0), (bx + varre + 90, 452 * 480 / 540),
                    (bx + varre - 90, 452 * 480 / 540)],
                   fill=(255, 220, 160, 34))
        od.ellipse([bx - 11, 0, bx + 11, 22], fill=(255, 235, 190, 200))
    im.alpha_composite(ov)
    d = ImageDraw.Draw(im, "RGBA")
    # arquibancada de fundo
    for fila in range(2):
        for i in range(22):
            px = 30 + i * 43 + (20 if fila else 0)
            pulo = abs(math.sin(i * 1.31 + fila)) * (10 + fila * 6)
            py = (352 + fila * 24) * 480 / 540 - pulo
            r = 10 if fila else 8
            d.ellipse([px - r, py - r, px + r, py + r], fill=(16, 10, 30, 170))
            d.rectangle([px - r - 1, py + 7, px + r + 1, py + 23],
                        fill=(16, 10, 30, 170))
    pes = 452 * 480 / 540
    # Darkness soco ativo x Batuta apanhando, com caixas
    desenhar_quadro(im, "darkness", clips["SOCO"][2], 300, pes, 300)
    desenhar_quadro(im, "batuta", clips["APANHAR"][1], 408, pes, 310,
                    virado=-1)
    # faiscas do impacto
    for i in range(14):
        ang = (i / 14 - 0.5) * 2.2
        x = 408 + math.cos(ang) * (26 + i % 4 * 12)
        y = pes - 150 + math.sin(ang) * 40
        d.rectangle([x, y, x + 6, y + 6], fill=(255, 220, 120, 255))
    d.ellipse([380, pes - 178, 436, pes - 122], outline=(250, 204, 21, 220),
              width=3)
    # plateia da frente
    for i in range(16):
        px = 210 + i * 36
        pulo = abs(math.sin(i * 1.35)) * 16
        d.ellipse([px - 15, 462 - pulo, px + 15, 492 - pulo],
                  fill=(6, 3, 12, 230))
        if i % 3 == 0:
            d.line([(px + 12, 472 - pulo), (px + 24, 438 - pulo * 1.6)],
                   fill=(6, 3, 12, 230), width=5)
    d.rectangle([0, 0, 800, 34], fill=(3, 2, 12, 200))
    d.text((16, 8), "USINA VIVA + IMPACTO (soco ativo: hitbox x hurtbox)",
           font=ImageFont.truetype(F, 17), fill=(255, 220, 160, 255))
    im.convert("RGB").save(RAIZ / "renders/31-luta-usina-hitbox.png")
    print("renders/31-luta-usina-hitbox.png", im.size)


if __name__ == "__main__":
    clips = ler_clips()
    for nome, _ in CLIPS:
        print(nome, len(clips[nome]), [q["ticks"] for q in clips[nome]])
    folha_clips(clips)
    luta_usina(clips)
