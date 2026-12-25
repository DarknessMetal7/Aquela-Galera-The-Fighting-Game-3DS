#!/usr/bin/env python3
# 0.7.0: frames GRANDES fieis iguais ao Mobile.
# Fonte: os MESMOS sprites skin1 do Mobile (14 poses desenhadas
# por lutador, 440px, identidade dos amigos: Darkness magrinho
# de cabelao roxo, Mushi de dread/barba/camisa com logo e braco
# azul, Alex careca de camiseta preta e jeans; sem raposa, sem
# generico). As 30 posicoes do atlas (f00-f29, mesma ordem que
# main.c espera) sao mapeadas dessas poses; quadros
# intermediarios (idle 2/3, andar, correr, pular, antecipacoes,
# hit 2, cair) sao derivados por bob/squash/inclinacao/rotacao
# leves da pose desenhada certa -- igual ao Mobile, que anima
# assim. Nao sao desenhos novos pixel a pixel (ressalva honesta).
# Altura em pe ALT px (era 160), pes embaixo, agachado/caido
# baixos de verdade sem esticar. Cada frame e recortado no
# conteudo (atlas menor) e a fracao de altura + deslocamento
# dos pes de cada frame vai pra tabela FR_FRAC/FR_DY em
# source/main.c (entre marcadores) e tools/frames_frac.json
# (renders), pra spriteT desenhar no tamanho/chao certos.
# ALT e o maior valor cuja prateleira (shelf packing com
# folga, conservador) cabe num atlas 1024x1024 do tex3ds
# para TODOS os lutadores.
import json
from pathlib import Path
from PIL import Image, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
MOBILE = RAIZ.parent / "mobile/app/src/main/assets/sprites"
GFX = RAIZ / "gfx"

LUTADORES = {  # nome no 3DS -> pasta no Mobile
    "darkness": "guigo", "batuta": "rodolpho", "nuscas": "nuscas",
    "piu": "piu", "mushi": "mushi", "alex": "alex",
}
# (pose, dy fracao da altura, squashY, inclinacao shear, rotacao graus)
# ordem: idle0-2 andar3-6 correr7-10 pular11-13 soco14-15
# chute16-17 especial18-19 hit20-21 block22 agachar23 cair24
# chao25 levantar26 taunt27 vitoria28 retrato29
MAPA = [
    ("idle", 0, 1.0, 0, 0), ("idle", .012, .985, .01, 0),
    ("idle", -.008, 1.01, .02, 0),
    ("andar", 0, 1.0, 0, 0), ("idle", .010, .99, .04, 0),
    ("andar", .012, .985, -.02, 0), ("idle", -.006, 1.005, .01, 0),
    ("correr", 0, 1.0, 0, 0), ("correr", .014, .97, .05, 0),
    ("andar", .008, .99, .09, 0), ("correr", -.010, 1.01, .03, 0),
    ("pular", 0, 1.02, -.03, 0), ("pular", 0, 1.0, 0, 0),
    ("pular", .010, .99, .05, 0),
    ("idle", .006, .98, -.06, 0), ("soco", 0, 1.0, 0, 0),
    ("idle", .020, .94, -.03, 0), ("chute", 0, 1.0, 0, 0),
    ("bloquear", .006, .98, -.05, 0), ("especial", 0, 1.0, 0, 0),
    ("hit", 0, 1.0, 0, 0), ("hit", .010, .98, -.08, 0),
    ("bloquear", 0, 1.0, 0, 0), ("agachar", 0, 1.0, 0, 0),
    ("cair", -.02, 1.0, 0, 24), ("cair", 0, 1.0, 0, 0),
    ("levantar", 0, 1.0, 0, 0), ("taunt", 0, 1.0, 0, 0),
    ("vitoria", 0, 1.0, 0, 0), ("idle", 0, 1.0, 0, 0),
]
AJUSTE = {}  # ajustes por lutador (nenhum na arte atual)
# Altura de exibicao por pose igual ao Mobile (fatorPose do
# MainActivity.kt): cada pose desenhada e escalada p/ essa
# fracao da altura em pe, nao pela altura crua do arquivo.
FATOR_POSE = {"andar": .99, "soco": .92, "chute": .96,
              "especial": .97, "taunt": .98, "agachar": .72,
              "pular": .82, "hit": .94, "correr": .94,
              "bloquear": .97, "cair": .34, "levantar": .64}


def carregar(pasta, pose):
    im = Image.open(MOBILE / pasta / "skin1" / f"{pose}.png")
    im = im.convert("RGBA")
    # limpa franja quase transparente da extracao
    a = im.split()[3].point(lambda v: 0 if v < 16 else v)
    im.putalpha(a)
    return im.crop(im.getbbox())


def montar(pasta, quem, alt):
    frames = []
    for k, (pose, dy, sy, shear, rot) in enumerate(MAPA):
        pose, dy, sy, shear, rot = AJUSTE.get(quem, {}).get(
            k, (pose, dy, sy, shear, rot))
        im = carregar(pasta, pose)
        # escala uniforme ate a altura de exibicao da pose
        # no Mobile (fatorPose x altura em pe)
        esc = alt * FATOR_POSE.get(pose, 1.0) / im.height
        w = max(1, round(im.width * esc))
        h = max(1, round(im.height * esc * sy))
        red = im.resize((w, h), Image.LANCZOS)
        if shear:
            extra = round(abs(shear) * h)
            red = red.transform(
                (w + extra, h), Image.AFFINE,
                (1, shear, -extra if shear > 0 else 0, 0, 1, 0),
                Image.BICUBIC)
            red = red.crop(red.getbbox())
        if rot:
            red = red.rotate(rot, resample=Image.BICUBIC, expand=True)
            red = red.crop(red.getbbox())
            if red.height > alt:  # caindo nao passa da altura em pe
                e2 = alt / red.height
                red = red.resize((max(1, round(red.width * e2)), alt),
                                 Image.LANCZOS)
        red = red.filter(ImageFilter.UnsharpMask(1.2, 60, 2))
        canvas = Image.new("RGBA", (red.width, alt), (0, 0, 0, 0))
        canvas.paste(red, (0, alt - red.height - round(dy * alt)), red)
        frames.append(canvas)
    return frames


def cabe(frames, limite=1000, folga=2):
    """Shelf packing conservador p/ atlas tex3ds 1024x1024."""
    itens = sorted(((f.width + folga, f.height + folga)
                    for f in frames), key=lambda t: -t[1])
    x = y = linha_h = 0
    for w, h in itens:
        if x + w > limite:
            y += linha_h
            x = linha_h = 0
        if y + h > limite:
            return False
        x += w
        linha_h = max(linha_h, h)
    return True


def main():
    alt = None
    for cand in (240, 224, 208, 192, 176):
        if all(cabe([f.crop(f.getbbox())
                     for f in montar(p, q, cand)])
               for q, p in LUTADORES.items()):
            alt = cand
            break
    assert alt, "nenhuma altura coube no atlas"
    print(f"altura em pe escolhida: {alt}px (era 160px)")
    frac, dy = {}, {}
    for quem, pasta in LUTADORES.items():
        frames = montar(pasta, quem, alt)
        assert len(frames) == 30
        frac[quem], dy[quem] = [], []
        recortados = []
        for k, fr in enumerate(frames):
            bb = fr.getbbox()
            rec = fr.crop(bb)
            recortados.append(rec)
            frac[quem].append(round(rec.height / alt, 4))
            dy[quem].append(round((alt - bb[3]) / alt, 4))
            rec.save(GFX / f"{quem}_f{k:02d}.png", optimize=True)
        linhas = ["--atlas -f rgba8888 -z auto"] + \
            [f"{quem}_f{k:02d}.png" for k in range(30)]
        (GFX / f"{quem}.t3s").write_text("\n".join(linhas) + "\n")
        print(quem, "30 frames recortados, atlas cabe:",
              cabe(recortados))
    (RAIZ / "tools/frames_frac.json").write_text(json.dumps(
        {"alt": alt, "frac": frac, "dy": dy}, indent=1))
    ordem = list(LUTADORES)  # mesma ordem de FICHAS em main.c
    def tabela(nome, dados):
        linhas = [f"static const float {nome}[6][30]={{"]
        for quem in ordem:
            vals = ",".join(f"{v:.4f}f" for v in dados[quem])
            linhas.append(" {" + vals + "},")
        linhas.append("};")
        return "\n".join(linhas)
    bloco = ("/* INICIO TABELA FRAMES 0.7.0 (gerar_frames_mobile.py) */\n"
             + tabela("FR_FRAC", frac) + "\n"
             + tabela("FR_DY", dy) + "\n"
             "/* FIM TABELA FRAMES 0.7.0 */")
    main_c = RAIZ / "source/main.c"
    texto = main_c.read_text()
    ini = texto.index("/* INICIO TABELA FRAMES")
    fim = texto.index("/* FIM TABELA FRAMES")
    fim = texto.index("*/", fim) + 2
    main_c.write_text(texto[:ini] + bloco + texto[fim:])
    print("tabela FR_FRAC/FR_DY atualizada em source/main.c")


if __name__ == "__main__":
    main()
