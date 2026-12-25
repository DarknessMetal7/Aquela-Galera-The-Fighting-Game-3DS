#!/usr/bin/env python3
"""0.171.0 meios do CORRER do Piu (3DS, local).

Auditoria 2026-12-23 dos 39 clips tick do Piu (889 slots/
889 ticks): nenhuma repeticao consecutiva de token nem de
hash (incl. fechamento dos loops) -- diferente do Alex, o
bloq-troca do Piu NAO esta congelado (AGACHAR_INICIO f160
e AGACHAR_MEIO f56 sao arquivos distintos, 6 distintas
token/hash em 7) -- mas o correr tinha o mesmo defeito do
Darkness pre-0.167.0, Batuta pre-0.168.0, Nuscas
pre-0.169.0 e Alex pre-0.170.0: metade de 9 slots com so
7 poses distintas (FR_VAR_CORRER e FR_CORRER_B repetiam na
mesma metade), unico clip de locomocao sem meio. Os 2 slots
repetidos do correr viram meios CORRER2->CORRER_B e
CORRER_B->CORRER_C. Warp de silhueta fonte unica (mesma
tecnica declarada da 0.163.0, folha aprovada C do Piu:
azul, bone, cordao dourado reto; roupa/corpo/proporcao
intactos), altura 120.

NAO e desenho a mao nem igual ao video: derivado declarado.
Poses-base aprovadas intactas; ticks/hurtbox/hitbox/dx/dy/
esc/incl intactos (so o token da pose muda).

Atlas: meio_piu tem 26 frames (area 427800, skyline 484);
com os 2 meios novos segue no modelo maxrects 1024x512
RGBA5551 e skyline 484 (conferido no teste v171): heap de
textura sem aumento. Sem o atlas meio_piu residente cai na
pose repetida de antes (fallback no imgLut).

Andar: 12 distintas token/hash em 30; candidatos nos
slots repetidos 9/11/14 medidos -- 9 sozinho melhora o
salto medio 0,2616->0,2403 (max 0,549 intacto) e cabe no
meio_piu sem heap novo, vira o meio P02
(VAR_ANDAR2->PASSAGEM, slot 9 das duas metades, andar
12->13 distintas); 11 sozinho piora a media (0,2756) e
9+14 (0,2359) estouraria o meio_piu pra 1024x1024
(skyline 484->605), rejeitados nesta rodada. Pular 13 de
token/12 de hash em 26, sem repeticao consecutiva, sem
mexer. Conferidos visualmente em folha (2026-12-23):
azul/bone/cordao dourado da folha C, sem
halo/fragmento/deformacao; nenhum rejeitado.

Saida: gfx/meio_piu_26.png, _27.png, _28.png e medicao de salto
impressa (antes/depois, metodo da auditoria).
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
    "FR_CORRER": "piu_f07.png",
    "FR_VAR_CORRER": "piu_var35.png",
    "FR_CORRER_B": "piu_f08.png",
    "FR_CORRER3": "piu_f35.png",
    "FR_CORRER2": "piu_f34.png",
    "FR_CORRER_C": "piu_f10.png",
    "FR_CORRER_RETORNO": "piu_f159.png",
    "FR_ANDAR": "piu_f03.png",
    "FR_VAR_ANDAR": "piu_var27.png",
    "FR_ANDAR_MEIO": "piu_f47.png",
    "FR_PASSO1": "piu_f04.png",
    "FR_VAR_PASSO1": "piu_var32.png",
    "FR_ANDAR3": "piu_f33.png",
    "FR_VAR_ANDAR3": "piu_var33.png",
    "FR_ANDAR2": "piu_f32.png",
    "FR_VAR_ANDAR2": "piu_var25.png",
    "FR_PASSAGEM": "piu_f09.png",
    "FR_PASSO2": "piu_f05.png",
    "FR_VAR_PASSO2": "piu_var34.png",
}
NOVOS = [
    ("meio_piu_26.png", "FR_CORRER2", "FR_CORRER_B"),
    ("meio_piu_27.png", "FR_CORRER_B", "FR_CORRER_C"),
    ("meio_piu_28.png", "FR_VAR_ANDAR2", "FR_PASSAGEM"),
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
          "FR_CORRER2", "meio_piu_26.png", "meio_piu_27.png",
          "FR_CORRER_C", "FR_CORRER_RETORNO"] * 2
for nome, seq in (("antes", antes), ("depois", depois)):
    s = ciclo(seq)
    print("correr", nome, "distintas", len(set(seq)),
          "media %.3f max %.3f" % (statistics.mean(s), max(s)),
          "saltos", ["%.3f" % x for x in s[:9]])

# andar: candidatos 11/14 medidos em /tmp e rejeitados
# (11 piora a media; 9+14 estoura o atlas); o 9 aplicado
# e o meio_piu_28.png gerado acima
andar = ["FR_ANDAR", "FR_VAR_ANDAR", "FR_ANDAR_MEIO", "FR_PASSO1",
         "FR_VAR_PASSO1", "FR_ANDAR3", "FR_VAR_ANDAR3", "FR_ANDAR2",
         "FR_VAR_ANDAR2", "FR_VAR_ANDAR", "FR_PASSAGEM",
         "FR_ANDAR_MEIO", "FR_PASSO2", "FR_VAR_PASSO2", "FR_ANDAR3"]
cand = [(9, "FR_VAR_ANDAR2", "FR_PASSAGEM"),
        (11, "FR_PASSAGEM", "FR_PASSO2"),
        (14, "FR_VAR_PASSO2", "FR_ANDAR")]
seq_cand = list(andar)
for idx, de, para in cand:
    nome = "/tmp/meio_piu_andar_%d.png" % idx
    meio_img(imgs[de], imgs[para], 120).save(nome)
    seq_cand[idx] = nome
seq_aplicado = list(andar); seq_aplicado[9] = "meio_piu_28.png"
for nome, seq in (("antes", andar * 2),
                  ("aplicado slot9", seq_aplicado * 2),
                  ("candidatos 9+11+14", seq_cand * 2)):
    sils = [silhueta(p if p.startswith("/") else GFX / ARQ.get(p, p))
            for p in seq]
    s = [salto(sils[i], sils[(i + 1) % len(sils)])
         for i in range(len(sils))]
    print("andar", nome, "distintas", len(set(seq)),
          "media %.4f max %.3f" % (statistics.mean(s), max(s)))
