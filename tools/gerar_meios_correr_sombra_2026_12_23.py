#!/usr/bin/env python3
"""0.173.0 meios do CORRER da forma padrao do Sombra (3DS).

Auditoria 2026-12-23: o Sombra nao tem clips tick proprios;
na luta ele se transforma no personagem copiado (versao
trevas) e usa os clips tick do estilo (228 clips dos 6
principais, 5315 slots/ticks -- correr ja 9 distintas em 18
depois das rodadas 0.167-0.172). A forma padrao (capuz,
sombraFrameDoEstado) colapsava o correr dos 6 estilos em
4 poses distintas em 18 slots (C1,C1,C2,C3,C2,C1,C2,CM,CM
por metade), 4 repeticoes consecutivas por clip, porque
VAR_CORRER e os meios novos dos irmaos (282-295) eram
normalizados pras poses repetidas equivalentes.

Os 4 slots repetidos/colapsados da metade viram meios
DISTINTOS derivados por warp de silhueta fonte unica da
arte aprovada dele (capuz/roxo/olhos vermelhos intactos,
proporcao do Darkness ja aplicada; declarado: nao e
desenho a mao nem igual ao video):
 S00 VAR_CORRER: fonte CORRER2 rumo a CORRER1 (direcao
     escolhida por metrica: salto maximo nao piora);
 S01 meio1 dos irmaos: CORRER2 -> CORRER3;
 S02 meio2 dos irmaos: CORRER2 -> CORRER_MEIO;
 S03 CORRER_RETORNO: CORRER_MEIO -> CORRER1.
Correr forma padrao 4 -> 8 distintas em 9 por metade,
repeticao consecutiva 4 -> 0 por clip de 18, salto medio
0,245 -> 0,237 e maximo 0,382 -> 0,333 (silhueta 720x440).
Conferidos visualmente um a um em folha ampliada
(2026-12-23): capuz/olhos vermelhos/manto intactos, sem
halo/fragmento/membro fantasma; nenhum rejeitado.
Candidato em altura 162 rejeitado (salto medio 0,240 e
maximo 0,408, pior que a altura 168 da referencia).

Atlas: meio_sombra tinha 14 frames com margem
transparente lateral/topo (skyline 676, maxrects
1024x512). Aparar so largura+topo dos 14 (pixel do
conteudo identico, centro preservado <=0,5px, pes
preservados porque a margem de baixo fica) libera a
folga pros 4 meios no fim (indices 14/15/16/17):
skyline 676 -> 660, maxrects segue 1024x512 RGBA5551 --
heap de textura sem aumento nos dois modelos. Sem o
atlas meio_sombra residente cai na pose repetida de
antes (fallback no desenharSombraSpriteInt/imgLut).

Andar forma padrao auditado sem mexer (4 distintas em 30,
14 repeticoes consecutivas por clip; nao cabia meio novo
sem estourar o tier do atlas nesta rodada), pular 5 em
26-28 e bloq-troca 3 em 7 (na forma transformada, que e
a da luta, bloq-troca segue 6 distintas em 7, sem
congelar). Saida: gfx/meio_sombra_14..17.png + aparo dos
gfx/meio_sombra_00..13.png e medicao impressa.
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
    "FR_SD_CORRER1": "sombra_f139.png",
    "FR_SD_CORRER2": "sombra_f140.png",
    "FR_SD_CORRER3": "sombra_f141.png",
    "FR_SD_CORRER_MEIO": "sombra_f170.png",
}
# (arquivo, fonte do warp, rumo a) -- S00 fonte invertida
# por metrica (ver docstring)
NOVOS = [
    ("meio_sombra_14.png", "FR_SD_CORRER2", "FR_SD_CORRER1"),
    ("meio_sombra_15.png", "FR_SD_CORRER2", "FR_SD_CORRER3"),
    ("meio_sombra_16.png", "FR_SD_CORRER2", "FR_SD_CORRER_MEIO"),
    ("meio_sombra_17.png", "FR_SD_CORRER_MEIO", "FR_SD_CORRER1"),
]

# aparo largura+topo dos genericos (conteudo identico)
for i in range(14):
    p = GFX / ("meio_sombra_%02d.png" % i)
    im = Image.open(p).convert("RGBA")
    bb = im.getchannel("A").getbbox()
    corte = im.crop((bb[0], bb[1], bb[2], im.height))
    if corte.size != im.size:
        corte.save(p)
    print(p.name, im.size, "->", corte.size)

imgs = {k: Image.open(GFX / v).convert("RGBA")
        for k, v in ARQ.items()}
for arq, de, para in NOVOS:
    img = meio_img(imgs[de], imgs[para], 168)
    bb = img.getchannel("A").getbbox()
    img = img.crop(bb)
    img.save(GFX / arq)
    print(arq, img.size, de, "->", para,
          "salto antes %.3f depois %.3f/%.3f" % (
              salto_sil(sil_img(imgs[de]), sil_img(imgs[para])),
              salto_sil(sil_img(imgs[de]), sil_img(img)),
              salto_sil(sil_img(img), sil_img(imgs[para]))))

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

C1, C2, C3, CM = (ARQ["FR_SD_CORRER1"], ARQ["FR_SD_CORRER2"],
                  ARQ["FR_SD_CORRER3"], ARQ["FR_SD_CORRER_MEIO"])
antes = [C1, C1, C2, C3, C2, C1, C2, CM, CM] * 2
depois = [C1, "meio_sombra_14.png", C2, C3, C2,
          "meio_sombra_15.png", "meio_sombra_16.png", CM,
          "meio_sombra_17.png"] * 2
for nome, seq in (("antes", antes), ("depois", depois)):
    sils = [silhueta(GFX / t) for t in seq]
    s = [salto(sils[i], sils[(i + 1) % len(sils)])
         for i in range(len(sils))]
    print("correr forma padrao", nome, "distintas",
          len(set(seq)), "media %.3f max %.3f" %
          (statistics.mean(s), max(s)),
          ["%.3f" % x for x in s[:9]])
