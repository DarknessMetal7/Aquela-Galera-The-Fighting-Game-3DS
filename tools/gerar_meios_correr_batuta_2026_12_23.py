#!/usr/bin/env python3
"""0.168.0 meios do CORRER do Batuta (3DS, local, sem subir).

Auditoria 2026-12-23 dos 39 clips tick do Batuta (952 slots/
952 ticks): nenhuma repeticao consecutiva de token/hash
(incl. fechamento dos loops), mas o correr tinha o mesmo
defeito do Darkness pre-0.167.0 -- metade de 9 slots com so
7 poses distintas (FR_VAR_CORRER e FR_CORRER_B repetiam na
mesma metade) e era o unico clip de locomocao sem FR_MEIO.
Os 2 slots repetidos (linhas 5 e 6 de cada metade) viram
intermediarios DISTINTOS derivados por warp de silhueta fonte
unica (mesma tecnica declarada da 0.163.0, tools/
gerar_meios_2026_12_22.py): meio CORRER2->CORRER_B e meio
CORRER_B->CORRER_C, altura 120 igual aos meios existentes.

NAO e desenho a mao nem igual ao video: derivado declarado.
Poses-base aprovadas intactas; ticks/hurtbox/hitbox/dx/dy/esc/
incl das linhas intactos (so o token da pose muda). Os PNGs
entram no atlas meio_batuta que ja existe (gate solo/selecao;
turma/time/heap caem no equivalente repetido de antes): o
modelo maxrects e o skyline da casa mantem o atlas em
1024x512 RGBA5551 (skyline 484 antes e depois), ou seja heap
de textura sem aumento.

Andar auditado e NAO mexido: metade de 15 com 12 distintas,
mas os meios derivados testados (vizinhos e da pose repetida)
pioraram o salto medio do ciclo (0,241 -> 0,257/0,255), entao
nao entraram -- distinctividade sem fluidez nao serve.

Saida: gfx/meio_batuta_26.png, gfx/meio_batuta_27.png e
medicao de salto impressa (antes/depois, metodo da auditoria).
"""
import statistics
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"

# reaproveita meio_img/sil_img/salto_sil da 0.163.0 sem rodar a
# selecao dela: le so as funcoes ate o marcador de geracao
fonte = (BASE / "tools/gerar_meios_2026_12_22.py").read_text()
corte = fonte.index("ALTURA = ")
trecho = fonte[:corte]
ns = {"__file__": str(BASE / "tools/gerar_meios_2026_12_22.py")}
exec(compile(trecho, "gerar_meios_2026_12_22.py", "exec"), ns)
meio_img, sil_img, salto_sil = ns["meio_img"], ns["sil_img"], ns["salto_sil"]
from PIL import Image

# token -> arquivo (Batuta): base fNN, var35 = FR_VAR_CORRER
ARQ = {
    "FR_CORRER": "batuta_f07.png",
    "FR_VAR_CORRER": "batuta_var35.png",
    "FR_CORRER_B": "batuta_f08.png",
    "FR_CORRER3": "batuta_f35.png",
    "FR_CORRER2": "batuta_f34.png",
    "FR_CORRER_C": "batuta_f10.png",
    "FR_CORRER_RETORNO": "batuta_f159.png",
}
NOVOS = [
    ("meio_batuta_26.png", "FR_CORRER2", "FR_CORRER_B"),
    ("meio_batuta_27.png", "FR_CORRER_B", "FR_CORRER_C"),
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

# ciclo completo antes/depois (metodo da auditoria: canvas
# 720x440, altura normalizada, centro-x, pes na base, alfa>28)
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
          "FR_CORRER2", "meio_batuta_26.png", "meio_batuta_27.png",
          "FR_CORRER_C", "FR_CORRER_RETORNO"] * 2
for nome, seq in (("antes", antes), ("depois", depois)):
    s = ciclo(seq)
    print("correr", nome, "distintas", len(set(seq)),
          "media %.3f max %.3f" % (statistics.mean(s), max(s)),
          "saltos", ["%.3f" % x for x in s[:9]])
