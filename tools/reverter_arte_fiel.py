#!/usr/bin/env python3
# 0.18.0: REVERTE a arte pixel SNK dos PERSONAGENS (0.17.0,
# mobile/tools/pixel_snk.py reduziu os frames 208 -> 128px com
# paleta limitada/alfa duro) para a arte anterior: sprites
# GRANDES FIEIS de 208px (poses aprovadas dos amigos reais).
# Fonte: o backup pre-pixel mobile/tools/sprites-antigos-v22.zip
# (skin1 de cada lutador; os assets atuais do Mobile estao
# pixelizados, por isso NAO sao a fonte). f00-f29: mesmo MAPA/
# FATOR_POSE de gerar_frames_mobile.py; f30-f45: quadros
# desenhados idle2..vitoria2 do backup (vieram das folhas
# mobile/tools/folhas-v20 via extrair_folhas_v20.py), canvas
# 208px com pes embaixo, igual ao original.
# Cenarios pixel da Usina (cenario_*.png), logo, banner, icone
# e banner.wav NAO sao tocados (cenario/impacto/ciclos da
# 0.17.0 ficam). Regenera gfx.zip (gfx/ + icon/banner/
# banner.wav/RSF na raiz, 297 arquivos).
import io, json, zipfile
from pathlib import Path
from PIL import Image, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
GFX = RAIZ / "gfx"
BACKUP = RAIZ.parent / "mobile/tools/sprites-antigos-v22.zip"
ALT = 208
LUTADORES = {"darkness": "guigo", "batuta": "rodolpho",
             "nuscas": "nuscas", "piu": "piu",
             "mushi": "mushi", "alex": "alex"}
MAPA = [  # identico a gerar_frames_mobile.py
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
FATOR_POSE = {"andar": .99, "soco": .92, "chute": .96,
              "especial": .97, "taunt": .98, "agachar": .72,
              "pular": .82, "hit": .94, "correr": .94,
              "bloquear": .97, "cair": .34, "levantar": .64}
QUADROS2 = ["idle2", "idle3", "andar2", "andar3", "correr2",
            "correr3", "pular2", "soco2", "chute2", "especial2",
            "hit2", "bloquear2", "agachar2", "cair2", "taunt2",
            "vitoria2"]

zf = zipfile.ZipFile(BACKUP)

def carregar(pasta, pose):
    im = Image.open(io.BytesIO(
        zf.read(f"sprites/{pasta}/skin1/{pose}.png"))).convert("RGBA")
    a = im.split()[3].point(lambda v: 0 if v < 16 else v)
    im.putalpha(a)
    return im.crop(im.getbbox())

def cabe(frames, limite=1000, folga=2):
    itens = sorted(((f.width + folga, f.height + folga)
                    for f in frames), key=lambda t: -t[1])
    x = y = linha_h = 0
    for w, h in itens:
        if x + w > limite:
            y += linha_h; x = linha_h = 0
        if y + h > limite:
            return False
        x += w; linha_h = max(linha_h, h)
    return True

def main():
    esperado = json.loads((RAIZ / "tools/frames_frac.json").read_text())
    assert esperado["alt"] == ALT
    for quem, pasta in LUTADORES.items():
        recortados, frac, dy = [], [], []
        for k, (pose, dyy, sy, shear, rot) in enumerate(MAPA):
            im = carregar(pasta, pose)
            esc = ALT * FATOR_POSE.get(pose, 1.0) / im.height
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
                if red.height > ALT:
                    e2 = ALT / red.height
                    red = red.resize(
                        (max(1, round(red.width * e2)), ALT),
                        Image.LANCZOS)
            red = red.filter(ImageFilter.UnsharpMask(1.2, 60, 2))
            canvas = Image.new("RGBA", (red.width, ALT), (0, 0, 0, 0))
            canvas.paste(red, (0, ALT - red.height - round(dyy * ALT)),
                         red)
            bb = canvas.getbbox(); rec = canvas.crop(bb)
            recortados.append(rec)
            frac.append(round(rec.height / ALT, 4))
            dy.append(round((ALT - bb[3]) / ALT, 4))
            rec.save(GFX / f"{quem}_f{k:02d}.png", optimize=True)
        # tabela FR_FRAC/FR_DY do main.c tem que continuar valendo
        assert frac == esperado["frac"][quem], (quem, frac)
        assert dy == esperado["dy"][quem], (quem, dy)
        assert cabe(recortados), f"atlas1 {quem} nao cabe"
        # f30-f45: quadros desenhados, canvas 208 pes embaixo
        frames2 = []
        for i, nome in enumerate(QUADROS2):
            im = Image.open(io.BytesIO(zf.read(
                f"sprites/{pasta}/skin1/{nome}.png"))).convert("RGBA")
            h3 = round(ALT * im.height / 440)
            w3 = max(8, round(im.width * h3 / im.height))
            img3 = im.resize((w3, h3), Image.LANCZOS)
            canvas = Image.new("RGBA", (w3, ALT), (0, 0, 0, 0))
            canvas.alpha_composite(img3, (0, ALT - h3))
            canvas.save(GFX / f"{quem}_f{30 + i}.png", optimize=True)
            frames2.append(canvas)
        assert cabe(frames2), f"atlas2 {quem} nao cabe"
        print(quem, "46 frames fieis 208px, atlas1+2 cabem,",
              "FR_FRAC/FR_DY conferem")
    # gfx.zip: gfx/ + raiz (icon/banner/banner.wav/RSF)
    arquivos = sorted(GFX.iterdir())
    with zipfile.ZipFile(RAIZ / "gfx.zip", "w",
                         zipfile.ZIP_DEFLATED) as z:
        for p in arquivos:
            z.write(p, f"gfx/{p.name}")
        for nome in ("icon.png", "banner.png", "banner.wav",
                     "RealFighters3DS.rsf"):
            z.write(RAIZ / nome, nome)
    with zipfile.ZipFile(RAIZ / "gfx.zip") as z:
        nomes = z.namelist(); ruim = z.testzip()
    print("gfx.zip:", len(nomes), "arquivos, testzip:", ruim,
          (RAIZ / "gfx.zip").stat().st_size, "bytes")
    assert len(nomes) == 297 and ruim is None

if __name__ == "__main__":
    main()
