#!/usr/bin/env python3
"""0.170.0 meios do CORRER (+ bloq-troca) do Alex (3DS, local).

Auditoria 2026-12-23 dos 39 clips tick do Alex (901 slots/
901 ticks): nenhuma repeticao consecutiva de token (incl.
fechamento dos loops), mas 1 repeticao consecutiva de HASH
-- CLIP_ALEX_BLOQ_TROCA_TICK_Q slots 2/3, FR_AGACHAR_INICIO
e FR_AGACHAR_MEIO caem os dois no alex_f160 (MEIO58 do Alex
le o f160; fallback dos dois tambem e o f42) -- e o correr
tinha o mesmo defeito do Darkness pre-0.167.0, Batuta
pre-0.168.0 e Nuscas pre-0.169.0: metade de 9 slots com so
7 poses distintas (FR_VAR_CORRER e FR_CORRER_B repetiam na
mesma metade), unico clip de locomocao sem meio. Os 2 slots
repetidos do correr viram meios CORRER2->CORRER_B e
CORRER_B->CORRER_C; o slot 3 do bloq-troca vira meio
f160->AGACHAR2 (f42). Warp de silhueta fonte unica (mesma
tecnica declarada da 0.163.0), altura 120. Conferidos
visualmente em folha (2026-12-23): mesmo visual aprovado,
sem halo/fragmento/deformacao. Rejeitado: religar o
bloq-troca pro FR_VAR_AGACHAR_MEIO existente (var13 e pose
apontando com aura; salto medio 0,282->0,414, max 0,588).

NAO e desenho a mao nem igual ao video: derivado declarado.
Poses-base aprovadas intactas; ticks/hurtbox/hitbox/dx/dy/
esc/incl intactos (so o token da pose muda).

Atlas: meio_alex esta CHEIO (26 frames 120px, area 468360,
skyline 484; nem 1 meio de 129px cabe no modelo maxrects
1024x512 -- subiria pra 1024x1024, +1MiB de heap). Os 3
PNGs entram no fim do alex.t3s (34 frames, area 699402,
skyline 887; com os 3 area 741402, skyline segue 887 e o
maxrects segue 1024x1024): heap de textura sem aumento
nos dois modelos da casa. (alex2 tambem tinha folga no
maxrects, mas o skyline dele subia 169->290.) Sem o atlas
alex residente cai na pose repetida de antes (fallback no
imgLut). ATLAS_N1[5] 34->37; indices 34/35/36 sao
inalcancaveis pelo imgFolha1 (frame logico 0-29), entao
nenhum frame logico muda.

Andar auditado e NAO mexido: 30 slots, 12 distintas token/
hash (metade de 15 igual aos irmaos), mas os meios
candidatos dos slots repetidos 9/11/14 pioraram o salto
medio do ciclo (0,1295->0,1303) e o maximo (0,274->0,303).
Pular auditado: 26 slots, 13 distintas de token / 12 de
hash (FR_D_PULAR_SUBIDA_MEIO cai no f11, mesmo hash do
FR_PULAR; nao consecutivo), sem repeticao consecutiva;
nao mexido nesta rodada.

Saida: gfx/meio_alex_26.png, _27.png, _28.png e medicao de
salto impressa (antes/depois, metodo da auditoria).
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
    "FR_CORRER": "alex_f07.png",
    "FR_VAR_CORRER": "alex_var35.png",
    "FR_CORRER_B": "alex_f08.png",
    "FR_CORRER3": "alex_f35.png",
    "FR_CORRER2": "alex_f34.png",
    "FR_CORRER_C": "alex_f10.png",
    "FR_CORRER_RETORNO": "alex_f159.png",
    "FR_AGACHAR_INICIO": "alex_f160.png",
    "FR_AGACHAR2": "alex_f42.png",
}
NOVOS = [
    ("meio_alex_26.png", "FR_CORRER2", "FR_CORRER_B"),
    ("meio_alex_27.png", "FR_CORRER_B", "FR_CORRER_C"),
    ("meio_alex_28.png", "FR_AGACHAR_INICIO", "FR_AGACHAR2"),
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

def ciclo(tokens):
    sils = [silhueta(GFX / ARQ.get(t, t)) for t in tokens]
    return [salto(sils[i], sils[(i + 1) % len(sils)])
            for i in range(len(sils))]

antes = ["FR_CORRER", "FR_VAR_CORRER", "FR_CORRER_B", "FR_CORRER3",
         "FR_CORRER2", "FR_VAR_CORRER", "FR_CORRER_B", "FR_CORRER_C",
         "FR_CORRER_RETORNO"] * 2
depois = ["FR_CORRER", "FR_VAR_CORRER", "FR_CORRER_B", "FR_CORRER3",
          "FR_CORRER2", "meio_alex_26.png", "meio_alex_27.png",
          "FR_CORRER_C", "FR_CORRER_RETORNO"] * 2
for nome, seq in (("antes", antes), ("depois", depois)):
    s = ciclo(seq)
    print("correr", nome, "distintas", len(set(seq)),
          "media %.3f max %.3f" % (statistics.mean(s), max(s)),
          "saltos", ["%.3f" % x for x in s[:9]])

bloq_antes = ["alex_f22.png", "alex_f41.png", "alex_f160.png",
              "alex_f160.png", "alex_f42.png", "alex_f23.png",
              "alex_f42.png"]
bloq_depois = ["alex_f22.png", "alex_f41.png", "alex_f160.png",
               "meio_alex_28.png", "alex_f42.png", "alex_f23.png",
               "alex_f42.png"]
for nome, seq in (("antes", bloq_antes), ("depois", bloq_depois)):
    sils = [silhueta(GFX / a) for a in seq]
    s = [salto(sils[i], sils[i + 1]) for i in range(len(sils) - 1)]
    print("bloq-troca", nome, "distintas", len(set(seq)),
          "media %.3f max %.3f" % (statistics.mean(s), max(s)),
          "saltos", ["%.3f" % x for x in s])
