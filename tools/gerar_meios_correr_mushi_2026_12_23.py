#!/usr/bin/env python3
"""0.172.0 meios do CORRER/ANDAR do Mushi (3DS, local).

Auditoria 2026-12-23 dos 39 clips tick do Mushi (946 slots/
946 ticks): nenhuma repeticao consecutiva de token nem de
hash (incl. fechamento dos loops) -- diferente do Alex, o
bloq-troca do Mushi NAO esta congelado (AGACHAR_INICIO f160
e AGACHAR_MEIO f56 sao arquivos distintos, 6 distintas
token/hash em 7) -- mas o correr tinha o mesmo defeito do
Darkness pre-0.167.0, Batuta pre-0.168.0, Nuscas
pre-0.169.0, Alex pre-0.170.0 e Piu pre-0.171.0: metade de
9 slots com so 7 poses distintas (FR_VAR_CORRER e
FR_CORRER_B repetiam na mesma metade), unico clip de
locomocao sem meio. Os 2 slots repetidos do correr viram
meios CORRER2->CORRER_B e CORRER_B->CORRER_C. Warp de
silhueta fonte unica (mesma tecnica declarada da 0.163.0,
folha aprovada E do Mushi: vermelha, cabelo escuro
cacheado, calca cinza; roupa/corpo/proporcao intactos),
altura 120.

NAO e desenho a mao nem igual ao video: derivado declarado.
Poses-base aprovadas intactas; ticks/hurtbox/hitbox/dx/dy/
esc/incl intactos (so o token da pose muda).

Atlas: meio_mushi tem 26 frames (area 409680, skyline 484);
com os 4 meios novos segue no modelo maxrects 1024x512
RGBA5551 e skyline 484 (conferido no teste v172): heap de
textura sem aumento. Sem o atlas meio_mushi residente cai
na pose repetida de antes (fallback no imgLut).

Andar: 12 distintas token/hash em 30; candidatos nos
slots repetidos 9/11/14 medidos -- 9+14 juntos melhoram o
salto medio 0,2099->0,1977 (max 0,541->0,522) e cabem no
meio_mushi sem heap novo, viram os meios M02
(VAR_ANDAR2->PASSAGEM, slot 9 das duas metades) e M03
(VAR_PASSO2->ANDAR, slot 14 das duas metades), andar
12->14 distintas; 11 piorava a media (0,2259 sozinho,
0,2137 com 9+14), rejeitado nesta rodada. Pular 15
distintas de token/14 de hash em 28, sem repeticao
consecutiva, sem mexer. Conferidos visualmente em folha e
ampliados (2026-12-23): vermelha/cabelo escuro da folha E,
sem halo/fragmento/membro fantasma/deformacao; nenhum
rejeitado.

Saida: gfx/meio_mushi_26.png, _27.png, _28.png, _29.png e
medicao de salto impressa (antes/depois, metodo da
auditoria).
"""
import statistics
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"

fonte = (BASE / "tools/gerar_meios_2026_12_22.py").read_text()
trecho = fonte[:fonte.index("ALTURA = ")]
ns = {"__file__": str(BASE / "tools/gerar_meios_2026_12_22.py")}
exec(compile(trecho, "gerar_meios_2026_12_22.py", "exec"), ns)
meio_img, sil_img, salto_sil = ns["meio_img"], ns["sil_img"], ns["salto_sil"]
from PIL import Image

ARQ = {
    "FR_CORRER": "mushi_f07.png",
    "FR_VAR_CORRER": "mushi_var35.png",
    "FR_CORRER_B": "mushi_f08.png",
    "FR_CORRER3": "mushi_f35.png",
    "FR_CORRER2": "mushi_f34.png",
    "FR_CORRER_C": "mushi_f10.png",
    "FR_CORRER_RETORNO": "mushi_f159.png",
    "FR_ANDAR": "mushi_f03.png",
    "FR_VAR_ANDAR": "mushi_var27.png",
    "FR_ANDAR_MEIO": "mushi_f47.png",
    "FR_PASSO1": "mushi_f04.png",
    "FR_VAR_PASSO1": "mushi_var32.png",
    "FR_ANDAR3": "mushi_f33.png",
    "FR_VAR_ANDAR3": "mushi_var33.png",
    "FR_ANDAR2": "mushi_f32.png",
    "FR_VAR_ANDAR2": "mushi_var25.png",
    "FR_PASSAGEM": "mushi_f09.png",
    "FR_PASSO2": "mushi_f05.png",
    "FR_VAR_PASSO2": "mushi_var34.png",
}
NOVOS = [
    ("meio_mushi_26.png", "FR_CORRER2", "FR_CORRER_B"),
    ("meio_mushi_27.png", "FR_CORRER_B", "FR_CORRER_C"),
    ("meio_mushi_28.png", "FR_VAR_ANDAR2", "FR_PASSAGEM"),
    ("meio_mushi_29.png", "FR_VAR_PASSO2", "FR_ANDAR"),
]

imgs = {k: Image.open(GFX / v).convert("RGBA") for k, v in ARQ.items()}
for arq, de, para in NOVOS:
    img = meio_img(imgs[de], imgs[para], 120)
    img.save(GFX / arq)
    sm = sil_img(img)
    print(arq, img.size, de, "->", para,
          "salto antes %.3f depois %.3f/%.3f" % (
              salto_sil(sil_img(imgs[de]), sil_img(imgs[para])),
              salto_sil(sil_img(imgs[de]), sm),
              salto_sil(sm, sil_img(imgs[para]))))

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

def ciclo(seq):
    sils = [silhueta(GFX / ARQ.get(t, t)) for t in seq]
    return [salto(sils[i], sils[(i + 1) % len(sils)])
            for i in range(len(sils))]

antes = ["FR_CORRER", "FR_VAR_CORRER", "FR_CORRER_B", "FR_CORRER3",
         "FR_CORRER2", "FR_VAR_CORRER", "FR_CORRER_B", "FR_CORRER_C",
         "FR_CORRER_RETORNO"] * 2
depois = ["FR_CORRER", "FR_VAR_CORRER", "FR_CORRER_B", "FR_CORRER3",
          "FR_CORRER2", "meio_mushi_26.png", "meio_mushi_27.png",
          "FR_CORRER_C", "FR_CORRER_RETORNO"] * 2
for nome, seq in (("antes", antes), ("depois", depois)):
    s = ciclo(seq)
    print("correr", nome, "distintas", len(set(seq)),
          "media %.3f max %.3f" % (statistics.mean(s), max(s)),
          "saltos", ["%.3f" % x for x in s[:9]])

# andar: candidato 11 medido em /tmp e rejeitado (piora a
# media); os slots 9 e 14 aplicados sao meio_mushi_28/29
andar = ["FR_ANDAR", "FR_VAR_ANDAR", "FR_ANDAR_MEIO", "FR_PASSO1",
         "FR_VAR_PASSO1", "FR_ANDAR3", "FR_VAR_ANDAR3", "FR_ANDAR2",
         "FR_VAR_ANDAR2", "FR_VAR_ANDAR", "FR_PASSAGEM",
         "FR_ANDAR_MEIO", "FR_PASSO2", "FR_VAR_PASSO2", "FR_ANDAR3"]
meio_img(imgs["FR_PASSAGEM"], imgs["FR_PASSO2"], 120).save(
    "/tmp/meio_mushi_andar_11.png")
seq_cand = list(andar)
seq_cand[9] = "meio_mushi_28.png"
seq_cand[11] = "/tmp/meio_mushi_andar_11.png"
seq_cand[14] = "meio_mushi_29.png"
seq_aplicado = list(andar)
seq_aplicado[9] = "meio_mushi_28.png"
seq_aplicado[14] = "meio_mushi_29.png"
for nome, seq in (("antes", andar * 2),
                  ("aplicado slots 9+14", seq_aplicado * 2),
                  ("candidatos 9+11+14", seq_cand * 2)):
    sils = [silhueta(p if p.startswith("/") else GFX / ARQ.get(p, p))
            for p in seq]
    s = [salto(sils[i], sils[(i + 1) % len(sils)])
         for i in range(len(sils))]
    print("andar", nome, "distintas", len(set(seq)),
          "media %.4f max %.3f" % (statistics.mean(s), max(s)))
