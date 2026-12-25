#!/usr/bin/env python3
"""0.24.5: BOCA ORIGINAL NITIDA + ALEX PALETO MAFIA.

Pedido do Guigo (2026-12-17): a boca redesenhada das expressoes
ficou borrada/estranha; volta a BOCA ORIGINAL dos sprites, sem
overlay de expressao por codigo e sem boca nova desenhada.
Alex: paleto normal estilo Poderoso Chefao da mafia (terno
escuro, camisa branca, gravata escura, calca social), sem
camisa de metal/estampa, corpo normal, rosto/barba/bandana
preservados.

Como: regenera os 46 frames de batuta/piu/mushi/alex a partir
dos sprites ORIGINAIS limpos (mobile/tools/
sprites-antes-expressoes.zip; as poses que faltam la -- taunt/
vitoria/hit etc, que a expressao nao tocava -- vem do backup
sprites-antigos-v22.zip, byte a byte identico onde os dois se
sobrepoem, conferido abaixo), pelo mesmo pipeline de
reverter_arte_fiel.py (MAPA f00-f29 + quadros f30-f45, 208px)
e pelo mesmo aperto horizontal da proporcao do Darkness
(0.24.3). No Alex, o paleto mafia entra antes do aperto.
Darkness/Nuscas nao sao tocados. Depois: retratos do HUD
(gerar_retratos_hud.py) e gfx.zip (304 arquivos).
"""
import io
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

RAIZ = Path(__file__).resolve().parent.parent
GFX = RAIZ / "gfx"
ALT = 208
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
FATOR_POSE = {"andar": .99, "soco": .92, "chute": .96,
              "especial": .97, "taunt": .98, "agachar": .72,
              "pular": .82, "hit": .94, "correr": .94,
              "bloquear": .97, "cair": .34, "levantar": .64}
QUADROS2 = ["idle2", "idle3", "andar2", "andar3", "correr2",
            "correr3", "pular2", "soco2", "chute2", "especial2",
            "hit2", "bloquear2", "agachar2", "cair2", "taunt2",
            "vitoria2"]
# lutador 3DS -> (pasta no Mobile, aperto 0.24.3)
LUTADORES = {"batuta": ("rodolpho", 95 / 130),
             "piu": ("piu", 95 / 116),
             "mushi": ("mushi", 95 / 134),
             "alex": ("alex", 95 / 137)}

def alex_mafia(im):
    """Paleto mafia (Poderoso Chefao) sobre o sprite original:
    terno preto/cinza bem escuro de manga longa, camisa branca
    em V, gravata escura, calca social escura. Rosto/barba/
    bandana/maos preservados; estampa metal apagada de vez."""
    a0 = np.array(im).astype(int)
    h, w = a0.shape[:2]
    r, g, b, al = a0[..., 0], a0[..., 1], a0[..., 2], a0[..., 3]
    mx, mn = a0[..., :3].max(2), a0[..., :3].min(2)
    yy = np.arange(h)[:, None]
    xx = np.arange(w)[None, :]
    caido = w > h * 1.35
    limite = h * (0.95 if caido else 0.62)
    camisa = (al > 160) & (mx < 100) & (mx - mn < 40) & (yy < limite)
    rot, n = ndimage.label(camisa)
    if not n:
        return im
    tam = ndimage.sum(camisa, rot, range(1, n + 1))
    maior = int(np.argmax(tam)) + 1
    camisa = np.isin(rot, [maior] +
                     [i + 1 for i, s in enumerate(tam) if s > 250])
    linhas = np.where(camisa.any(1))[0]
    larg_linha = camisa.sum(1)
    candidatas = [y for y in linhas if larg_linha[y] >= 26]
    y0 = candidatas[0] if candidatas else linhas.min()
    y1 = linhas.max()
    pele = (al > 160) & (r > 110) & (r < 248) & (r - b > 45) & \
        (r - g > 12) & (b > 50)
    quente = (al > 160) & (r - b > 20) & (r >= g - 8) & \
        ~((b < 42) & (r > 190)) & ~((r > 238) & (g > 175))
    rotq, nq = ndimage.label(quente)
    for i in range(1, nq + 1):  # chama do especial sai
        comp = rotq == i
        if comp.sum() > 200 and b[comp].mean() < 58:
            quente &= ~comp
    # rosto: pele acima do ombro (y0), caixa com folga
    # rosto: pele do topo perto do centro do torso (punho
    # levantado/estendido nao entra na caixa)
    xs_torso = np.where(camisa[y0:y0 + 20].any(0))[0]
    cx_torso = np.median(xs_torso) if len(xs_torso) else w / 2
    pele_topo = pele & (yy <= y0 + 8) & \
        (xx >= cx_torso - 42) & (xx <= cx_torso + 42)
    rosto = np.zeros_like(pele)
    if pele_topo.any():
        ys, xs = np.where(pele_topo)
        rosto = (yy <= y0 + 18) & (xx >= xs.min() - 10) & \
            (xx <= xs.max() + 10)
    # interior do torso: entre as bordas da camisa em cada
    # linha, sem pele/braco -- apaga caveira/texto de vez
    torso = np.zeros_like(camisa)
    for y in range(y0, y1 + 1):
        xs = np.where(camisa[y])[0]
        if len(xs) >= 8:
            torso[y, xs.min():xs.max() + 1] = True
    torso &= (al > 160)
    # estampa clara (caveira/texto) entra no terno mesmo
    # encostada no punho; mao/braco quente sobre o torso fica
    candidato = torso & ~camisa & ~pele
    rotc, nc = ndimage.label(candidato)
    for i in range(1, nc + 1):
        comp = rotc == i
        encosta_pele = (ndimage.binary_dilation(comp, iterations=1)
                        & pele).any()
        clara = mn[comp].mean() > 48 and (r - b)[comp].mean() < 48
        if encosta_pele and not clara:
            torso &= ~comp
    # em quadros de perfil a perna levantada entra no interior:
    # jeans azul nao vira terno aqui (vira calca social depois)
    torso &= ~((b > r + 18) & (b > 60))
    a = a0.copy()
    luz = np.clip((0.3 * r + 0.59 * g + 0.11 * b) / 110, 0, 1)
    # estampa clara achatada: sem fantasma da caveira no terno
    luz_torso = np.where(torso & ~camisa & (mn > 34), 0.30, luz)
    for c, base, topo in ((0, 15, 54), (1, 15, 54), (2, 19, 62)):
        a[..., c] = np.where(torso, base + (topo - base) * luz_torso,
                             a[..., c])
    # mangas longas: braco quente vira terno; mao preservada
    # ao redor da munhequeira preta
    escuro = (al > 160) & (mx < 72) & (mx - mn < 38)
    rot2, n2 = ndimage.label(escuro)
    munhequeira = np.zeros_like(escuro)
    for i in range(1, n2 + 1):
        comp = rot2 == i
        t = comp.sum()
        if t < 25 or t > 600:
            continue
        cy, cx = ndimage.center_of_mass(comp)
        if not (y0 - 45 <= cy <= y1 + 60):
            continue
        if (ndimage.binary_dilation(comp, iterations=2) & pele).sum() < 8:
            continue
        if (comp & camisa).sum() > t * 0.5:
            continue
        munhequeira |= comp
    dist = ndimage.distance_transform_edt(~munhequeira) \
        if munhequeira.any() else np.full((h, w), 999.0)
    manga = quente & (dist > 20) & ~rosto & (yy > y0 - 60)
    manga = ndimage.binary_closing(manga, iterations=2) & \
        (al > 160) & (dist > 19) & ~rosto & ~torso
    luz_braco = np.clip((0.3 * r + 0.59 * g + 0.11 * b) / 175, 0, 1)
    for c, base, topo in ((0, 14, 62), (1, 14, 62), (2, 18, 72)):
        a[..., c] = np.where(manga, base + (topo - base) * luz_braco,
                             a[..., c])
    # calca social: todo azul de jeans abaixo do rosto
    jeans = (al > 160) & (b > r + 16) & (b > 58) & \
        (yy > y0 + 22) & (yy < h - 10) & ~rosto
    jeans = ndimage.binary_closing(jeans, iterations=2) & \
        (al > 160) & (yy > y0 + 22) & (yy < h - 10) & ~pele & ~rosto
    for c, base, topo in ((0, 17, 58), (1, 17, 58), (2, 21, 66)):
        a[..., c] = np.where(
            jeans, base + (topo - base) *
            np.clip((0.3 * r + 0.59 * g + 0.11 * b) / 135, 0, 1),
            a[..., c])
    if not caido:
        linhas_ok, centros, larguras = [], [], []
        for y in range(y0, y1 + 1):
            xs = np.where(torso[y])[0]
            if len(xs) < 16:
                continue
            linhas_ok.append(y)
            centros.append(np.median(xs))
            larguras.append(xs.max() - xs.min())
        if linhas_ok:
            topo_idx = [i for i, y in enumerate(linhas_ok)
                        if (y - y0) / max(1, y1 - y0) < 0.35]
            meio_idx = [i for i, y in enumerate(linhas_ok)
                        if 0.35 <= (y - y0) / max(1, y1 - y0) < 0.62]
            cx_topo = float(np.median([centros[i] for i in topo_idx]))
            cx_meio = float(np.median([centros[i] for i in meio_idx])) \
                if meio_idx else cx_topo
            cx_base = cx_topo + max(-8.0, min(8.0, cx_meio - cx_topo))
            larg = float(np.median(larguras))
            camisa_branca = np.zeros_like(camisa)
            gravata = np.zeros_like(camisa)
            for y in linhas_ok:
                frac = (y - y0) / max(1, y1 - y0)
                if frac > 0.62:
                    continue  # paleto fechado embaixo
                cx = cx_topo + (cx_base - cx_topo) * (frac / 0.62)
                metade = min(14.0, max(2.5, larg * 0.30 *
                                       (1.0 - frac / 0.62) + 2.0))
                x0 = max(0, int(cx - metade))
                x1 = min(w - 1, int(cx + metade))
                camisa_branca[y, x0:x1 + 1] = torso[y, x0:x1 + 1]
                if frac < 0.55:
                    mg = 2.6 if frac < 0.12 else 2.2
                    gx0 = max(0, int(cx - mg))
                    gx1 = min(w - 1, int(cx + mg))
                    gravata[y, gx0:gx1 + 1] = \
                        camisa_branca[y, gx0:gx1 + 1]
            for c, v in enumerate((243, 241, 235)):
                sombra = 1 - 0.10 * (yy - y0) / max(1, y1 - y0)
                a[..., c] = np.where(camisa_branca, v * sombra,
                                     a[..., c])
            lapela = camisa_branca & ~ndimage.binary_erosion(
                camisa_branca, iterations=2)
            for c, v in enumerate((9, 9, 13)):
                a[..., c] = np.where(lapela, v, a[..., c])
            for c, base, topo in ((0, 54, 98), (1, 13, 32),
                                  (2, 19, 40)):
                a[..., c] = np.where(gravata,
                                     base + (topo - base) * luz,
                                     a[..., c])
            for y in linhas_ok[:5]:  # no da gravata
                frac = (y - y0) / max(1, y1 - y0)
                cx = cx_topo + (cx_base - cx_topo) * (frac / 0.62)
                gx0 = max(0, int(cx - 3.5)); gx1 = min(w - 1, int(cx + 3.5))
                sel = camisa_branca[y, gx0:gx1 + 1]
                for c, v in enumerate((72, 17, 25)):
                    linha = a[y, gx0:gx1 + 1, c]
                    a[y, gx0:gx1 + 1, c] = np.where(sel, v, linha)
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")


def frames_originais(zf, pasta):
    """46 frames 208px dos sprites limpos, sem aperto."""
    def carregar(pose):
        im = Image.open(io.BytesIO(zf.read(
            f"sprites/{pasta}/skin1/{pose}.png"))).convert("RGBA")
        a = im.split()[3].point(lambda v: 0 if v < 16 else v)
        im.putalpha(a)
        return im.crop(im.getbbox())
    frames = []
    for pose, dy, sy, shear, rot in MAPA:
        im = carregar(pose)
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
        canvas.paste(red, (0, ALT - red.height - round(dy * ALT)),
                     red)
        frames.append(canvas.crop(canvas.getbbox()))
    for nome in QUADROS2:
        im = Image.open(io.BytesIO(zf.read(
            f"sprites/{pasta}/skin1/{nome}.png"))).convert("RGBA")
        h3 = round(ALT * im.height / 440)
        w3 = max(8, round(im.width * h3 / im.height))
        img3 = im.resize((w3, h3), Image.LANCZOS)
        canvas = Image.new("RGBA", (w3, ALT), (0, 0, 0, 0))
        canvas.alpha_composite(img3, (0, ALT - h3))
        frames.append(canvas)
    return frames


def main():
    mobile = RAIZ.parent / "mobile/tools"
    limpos = zipfile.ZipFile(mobile / "sprites-antes-expressoes.zip")
    v22 = zipfile.ZipFile(mobile / "sprites-antigos-v22.zip")
    # onde os dois backups se sobrepoem, sao identicos: a fonte
    # e o sprite original limpo, sem expressao redesenhada
    for nome in limpos.namelist():
        if "/skin1/" in nome:
            assert limpos.read(nome) == v22.read(nome), nome
    print("sprites limpos == v22 onde se sobrepoem: OK")
    for quem, (pasta, fator) in LUTADORES.items():
        frames = frames_originais(v22, pasta)
        assert len(frames) == 46
        for k, fr in enumerate(frames):
            if quem == "alex":
                fr = alex_mafia(fr)
            ap = fr.resize((max(1, round(fr.width * fator)),
                            fr.height), Image.LANCZOS)
            ap.save(GFX / f"{quem}_f{k:02d}.png", optimize=True)
        print(quem, "46 frames boca original"
              + (" + paleto mafia" if quem == "alex" else ""))
    print("OK: rodar gerar_retratos_hud.py e repacotar gfx.zip")


if __name__ == "__main__":
    main()
