#!/usr/bin/env python3
"""Meios do ANDAR da forma padrao do Sombra (3DS, 0.203.0).

Auditoria 2026-12-24: forma padrao colapsava o andar dos
estilos em 4 poses distintas/30 com 14 repeticoes
consecutivas (correr ja 8/9 por metade desde 0.173.0).
Rotacao com frames residentes (guarda/correr1/virar-meio)
foi medida e REJEITADA: salto medio de silhueta
0,150 -> 0,415 (pop). Atlas meio_sombra sem folga
(area 495.891/524.288 do 1024x512).

Saida honesta, derivado declarado (nao e desenho a mao nem
igual ao video): 4 meios novos FR_MEIO_S04..S07 por warp de
silhueta fonte unica das poses aprovadas dele (capuz/roxo/
olhos vermelhos intactos, mesmo meio_img do correr
0.173.0) pros tokens var do andar que colapsavam, e os 22
frames do meio_sombra reduzidos a 88% (fonte ainda acima
do tamanho exibido no 240p; desenharSombraSpriteInt
compensa a referencia 168 -> 148 nos frames >=256, tamanho
na tela identico). Folha D aprovada (f132-f158) intacta.
Area estimada ~456k/524k, maxrects segue 1024x512 RGBA5551
-- heap de textura sem aumento. Sem o atlas cai na pose
repetida de antes (fallback).

S04 VAR_ANDAR: ANDAR1 -> ANDAR3; S05 VAR_PASSO1:
ANDAR2 -> ANDAR1; S06 VAR_ANDAR3: ANDAR1 -> ANDAR2;
S07 VAR_ANDAR2: ANDAR2 -> ANDAR_MEIO.
Andar forma padrao 4 -> 9 distintas/30, repeticao
consecutiva 14 -> 2 (PASSO2/VAR_PASSO2 e emenda do loop).

Saida: gfx/meio_sombra_18..21.png + reducao 88% dos
00..17 (backup em tools/backup-meio-sombra-antes-0.203.0/)
e medicao impressa. Idempotente: se 18..21 ja existem e os
00..17 ja estao reduzidos, nao regera.
"""
import shutil, statistics
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"
BAK = BASE / "tools" / "backup-meio-sombra-antes-0.203.0-2026-12-24"

fonte = (BASE / "tools/gerar_meios_2026_12_22.py").read_text()
trecho = fonte[:fonte.index("ALTURA = ")]
ns = {"__file__": str(BASE / "tools/gerar_meios_2026_12_22.py")}
exec(compile(trecho, "gerar_meios_2026_12_22.py", "exec"), ns)
meio_img, sil_img, salto_sil = ns["meio_img"], ns["sil_img"], ns["salto_sil"]
from PIL import Image

ARQ = {
    "FR_SD_ANDAR1": "sombra_f136.png",
    "FR_SD_ANDAR2": "sombra_f137.png",
    "FR_SD_ANDAR3": "sombra_f138.png",
    "FR_SD_ANDAR_MEIO": "sombra_f169.png",
}
NOVOS = [
    ("meio_sombra_18.png", "FR_SD_ANDAR1", "FR_SD_ANDAR3"),
    ("meio_sombra_19.png", "FR_SD_ANDAR2", "FR_SD_ANDAR1"),
    ("meio_sombra_20.png", "FR_SD_ANDAR1", "FR_SD_ANDAR2"),
    ("meio_sombra_21.png", "FR_SD_ANDAR2", "FR_SD_ANDAR_MEIO"),
]
ESCALA = 0.88

def reduz(im):
    return im.resize((max(1, round(im.width * ESCALA)),
                      max(1, round(im.height * ESCALA))),
                     Image.LANCZOS)

if all((GFX / a).exists() for a, _, _ in NOVOS):
    print("meios andar ja gerados")
else:
    BAK.mkdir(parents=True, exist_ok=True)
    for i in range(18):
        p = GFX / ("meio_sombra_%02d.png" % i)
        if not (BAK / p.name).exists():
            shutil.copy(p, BAK / p.name)
    imgs = {k: Image.open(GFX / v).convert("RGBA")
            for k, v in ARQ.items()}
    for arq, de, para in NOVOS:
        img = meio_img(imgs[de], imgs[para], 168)
        bb = img.getchannel("A").getbbox()
        img = img.crop(bb)
        print(arq, img.size, de, "->", para,
              "salto antes %.3f depois %.3f/%.3f" % (
                  salto_sil(sil_img(imgs[de]), sil_img(imgs[para])),
                  salto_sil(sil_img(imgs[de]), sil_img(img)),
                  salto_sil(sil_img(img), sil_img(imgs[para]))))
        reduz(img).save(GFX / arq)
    for i in range(18):
        p = GFX / ("meio_sombra_%02d.png" % i)
        im = Image.open(p).convert("RGBA")
        novo = reduz(im)
        novo.save(p)
        print(p.name, im.size, "->", novo.size)

sizes = [Image.open(GFX / ("meio_sombra_%02d.png" % i)).size
         for i in range(22)]
print("frames", len(sizes), "area", sum(w * h for w, h in sizes),
      "atlas", 1024 * 512)

def silhueta(path, W=720, H=440):
    im = Image.open(path).convert("RGBA")
    w = max(1, round(im.width * H / im.height))
    im = im.resize((w, H))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(im, ((W - w) // 2, 0))
    return [v > 28 for v in canvas.getchannel("A").getdata()]

def salto(sa, sb):
    uniao = sum(1 for x, y in zip(sa, sb) if x or y)
    dif = sum(1 for x, y in zip(sa, sb) if x != y)
    return dif / uniao if uniao else 0.0

A1, A2, A3, AM = (ARQ["FR_SD_ANDAR1"], ARQ["FR_SD_ANDAR2"],
                  ARQ["FR_SD_ANDAR3"], ARQ["FR_SD_ANDAR_MEIO"])
antes = [A1, A1, A3, A2, A2, A1, A1, A2, A2, A1, A3, A3, AM, AM, A1] * 2
depois = [A1, "meio_sombra_18.png", A3, A2, "meio_sombra_19.png",
          A1, "meio_sombra_20.png", A2, "meio_sombra_21.png",
          "meio_sombra_18.png", AM, A3, AM, AM, A1] * 2
for nome, seq in (("antes", antes), ("depois", depois)):
    sils = [silhueta(GFX / t) for t in seq]
    s = [salto(sils[i], sils[(i + 1) % len(sils)])
         for i in range(len(sils))]
    print("andar forma padrao", nome, "distintas", len(set(seq)),
          "rep", sum(1 for a, b in zip(seq, seq[1:] + seq[:1]) if a == b),
          "salto medio %.3f max %.3f" % (statistics.mean(s), max(s)))
