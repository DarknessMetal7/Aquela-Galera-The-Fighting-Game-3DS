#!/usr/bin/env python3
# Colhe sprites das folhas geradas (fundo magenta) por componentes
# conectados, classifica o personagem por cores-assinatura e gera
# folhas indexadas para conferencia visual/manual das poses.
import json, glob
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

RAIZ = Path(__file__).resolve().parent.parent
FOLHAS = sorted((RAIZ / "tools/folhas").glob("*fightin*.webp"))
SAIDA = RAIZ / "tools/colhidos"
SAIDA.mkdir(exist_ok=True)

def mascara(im):
    a = np.asarray(im).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    # magenta: r e b altos, g baixo
    return ~((r > 150) & (b > 120) & (g < 130) & (r - g > 70) & (b - g > 40))

def classificar(crop_rgba):
    a = np.asarray(crop_rgba).astype(int)
    m = a[..., 3] > 40
    if m.sum() < 50: return "?"
    r, g, b = a[..., 0][m], a[..., 1][m], a[..., 2][m]
    n = len(r)
    roxo = ((b > 90) & (r > 60) & (r < 190) & (g < 110) & (b - g > 60)).mean()
    azul_vivo = ((b > 150) & (g > 80) & (g < 190) & (r < 110)).mean()
    jeans = ((b > 90) & (b < 190) & (r < 90) & (g > 60) & (g < 150) & (b - r > 40)).mean()
    cinza = ((np.abs(r - g) < 22) & (np.abs(g - b) < 22) & (r > 70) & (r < 175)).mean()
    dourado = ((r > 150) & (g > 95) & (g < 185) & (b < 95)).mean()
    pele_topo = 0.0
    h = a.shape[0]
    topo = a[:max(4, h // 7)]
    tm = topo[..., 3] > 40
    if tm.sum() > 20:
        tr, tg, tb = topo[..., 0][tm], topo[..., 1][tm], topo[..., 2][tm]
        pele_topo = ((tr > 150) & (tg > 95) & (tg < 190) & (tb < 150)).mean()
    # ordem: assinaturas fortes primeiro
    if roxo > 0.055: return "darkness"
    if azul_vivo > 0.05: return "piu"
    if dourado > 0.012 and azul_vivo > 0.012: return "mushi"
    if pele_topo > 0.42 and jeans > 0.05: return "alex"
    if cinza > 0.075: return "nuscas"
    if dourado > 0.012: return "mushi"
    return "batuta"

todos = []
for fi, folha in enumerate(FOLHAS):
    im = Image.open(folha).convert("RGB")
    m = mascara(im)
    m = ndimage.binary_closing(m, np.ones((3, 3)))
    lab, n = ndimage.label(m, structure=np.ones((3, 3)))
    objs = ndimage.find_objects(lab)
    itens = []
    for i, sl in enumerate(objs):
        if sl is None: continue
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        area = int((lab[sl] == i + 1).sum())
        if area < 2500 or h < 55 or w < 28: continue
        itens.append((sl[0].start // 200, sl[1].start, i, sl, area))
    itens.sort()
    print(folha.name, "sprites:", len(itens))
    for ordem, (_, _, i, sl, area) in enumerate(itens):
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        pad = 3
        y0, x0 = max(0, y0 - pad), max(0, x0 - pad)
        y1, x1 = min(im.height, y1 + pad), min(im.width, x1 + pad)
        crop = im.crop((x0, y0, x1, y1)).convert("RGBA")
        cm = mascara(crop.convert("RGB"))
        # mantem so o componente principal + efeitos colados
        lab2, _ = ndimage.label(cm, structure=np.ones((3, 3)))
        tam = ndimage.sum(cm, lab2, range(1, lab2.max() + 1)) if lab2.max() else []
        manter = np.zeros_like(cm)
        for j, t in enumerate(tam):
            if t >= 350: manter |= lab2 == j + 1
        alpha = np.where(manter, 255, 0).astype(np.uint8)
        alpha = ndimage.binary_erosion(alpha > 0).astype(np.uint8) * 255
        crop.putalpha(Image.fromarray(alpha))
        quem = classificar(crop)
        nome = f"f{fi}_{ordem:02d}_{quem}.png"
        crop.save(SAIDA / nome)
        todos.append(dict(arquivo=nome, folha=fi, ordem=ordem, quem=quem,
                          w=crop.width, h=crop.height, area=area))
(SAIDA / "indice.json").write_text(json.dumps(todos, indent=1))
from collections import Counter
print(Counter(t["quem"] for t in todos), "total", len(todos))

# folhas indexadas por personagem (conferencia visual)
for quem in ["darkness", "batuta", "nuscas", "piu", "mushi", "alex"]:
    lst = [t for t in todos if t["quem"] == quem]
    cols = 8; cw, ch = 190, 230
    rows = (len(lst) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cw, max(1, rows) * ch), (24, 18, 40, 255))
    d = ImageDraw.Draw(sheet)
    for k, t in enumerate(lst):
        im = Image.open(SAIDA / t["arquivo"])
        s = min((cw - 12) / im.width, (ch - 34) / im.height)
        im2 = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
        x, y = (k % cols) * cw, (k // cols) * ch
        sheet.paste(im2, (x + (cw - im2.width) // 2, y + 26), im2)
        d.text((x + 6, y + 6), t["arquivo"].replace(f"_{quem}.png", ""), fill=(255, 220, 80))
    sheet.save(f"/tmp/colhidos-{quem}.png")
    print(quem, len(lst), sheet.size)
