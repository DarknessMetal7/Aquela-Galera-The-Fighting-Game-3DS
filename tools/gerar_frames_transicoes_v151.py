#!/usr/bin/env python3
"""0.151.0 TRANSICOES QUADRO A QUADRO QUE FALTAVAM
(auditoria dos 7: 274 clips, 6105 quadros, 3366
pares consecutivos com o MESMO frame so mudando
offset/escala/inclinacao -- derivado, nao desenho
novo; entrada 75t/10-11 poses, super-seq 84t/5-7,
cair-chao 38t/3 poses sao os holds maiores, mas
entrada/super sao assinatura aprovada e o chao e
deitado de proposito). O buraco seguro eram as
poses de TRANSICAO das folhas aprovadas que nunca
entraram: correr q6, agachar q1/q5, bloquear
q1/q5 (folha corpo-correr-agachar-bloquear-guarda
da 0.145.0) e pular q1/q5, apanhar q3, cair
q1/q5 (folha corpo-andar-pular-apanhar-cair da
0.144.0) -- 10 frames novos por lutador
(f159-f168), mesma escala/canvas 168 das levas
0.144/0.145, identidade conferida na folha de
contato (Darkness so garras, Nuscas verde sem
computador, Alex bandana azul sem METAL, Piu
cordao reto, Mushi vermelha sem avental/raio,
todos magrinhos, uma skin, sem raposa).

Sombra: 10 frames novos f169-f178 das mesmas
folhas D da 0.150.0 (andar q4, correr q5, pular
q1/q5, agachar q2/q5, bloquear q2/q5, virar-meio
da linha GUARDA q3, apanhar q2): esquiva/
rolamento/virar/tonto deixam de ser um frame so
congelado. Capuz/olhos vermelhos/garras, golpe
segue silhueta do estilo copiado.

TEXTURA: nenhum atlas novo. Os 70 PNGs moram na
folga dos atlas existentes (distribuicao abaixo,
empacotado estimado inalterado ~30,4/32MB,
skyline <=1024 e area <=700k px por atlas --
conferido em tools/test_transicoes_v151.py e
test_orcamento_textura.py). gfx.zip 499 -> 569.
Nao e desenho a mao quadro a quadro KOF 2002:
folhas geradas nas direcoes aprovadas + poses
selecionadas/recortadas; os holds de entrada/
super/cair-chao seguem transformacao tick a
tick sobre as poses aprovadas."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gerar_frames_corpo_v144 as g
import gerar_frames_corpo_v145 as g5
import gerar_frames_sombra_d as sd

BASE = g.BASE
GFX = BASE / "gfx"

# slot logico -> (folha, linha, quadro 0-5)
MAPA = {
    159: ("v145", "correr", 5),     # CORRER_RETORNO
    160: ("v145", "agachar", 0),    # AGACHAR_INICIO
    161: ("v145", "agachar", 4),    # AGACHAR_RETORNO
    162: ("v145", "bloquear", 0),   # BLOQUEAR_INICIO
    163: ("v145", "bloquear", 4),   # BLOQUEAR_RETORNO
    164: ("v144", "pular", 0),      # PULAR_PREPARO
    165: ("v144", "pular", 4),      # POUSO_MEIO
    166: ("v144", "apanhar", 2),    # APANHAR_FUNDO
    167: ("v144", "cair", 0),       # CAIR_TOMBANDO
    168: ("v144", "cair", 4),       # LEVANTAR_MEIO2
}

# atlas onde cada frame novo mora (folga medida;
# ordem de append = slot crescente)
ATLAS = {
    "darkness": {159: "darkness3", 160: "darkness3",
                 161: "darkness5", 162: "darkness5",
                 163: "darkness", 164: "darkness3",
                 165: "darkness2", 166: "darkness",
                 167: "darkness3", 168: "darkness3"},
    "batuta": {159: "batuta3", 160: "batuta2",
               161: "batuta3", 162: "batuta2",
               163: "batuta3", 164: "batuta2",
               165: "batuta3", 166: "batuta2",
               167: "batuta3", 168: "batuta2"},
    "nuscas": {159: "nuscas2", 160: "nuscas5",
               161: "nuscas4", 162: "nuscas3",
               163: "nuscas3", 164: "nuscas4",
               165: "nuscas3", 166: "nuscas4",
               167: "nuscas3", 168: "nuscas3"},
    "piu": {159: "piu5", 160: "piu4", 161: "piu4",
            162: "piu3", 163: "piu3", 164: "piu5",
            165: "piu3", 166: "piu5", 167: "piu2",
            168: "piu3"},
    "mushi": {159: "mushi3", 160: "mushi2",
              161: "mushi3", 162: "mushi",
              163: "mushi", 164: "mushi3",
              165: "mushi4", 166: "mushi4",
              167: "mushi3", 168: "mushi3"},
    "alex": {159: "alex3", 160: "alex3",
             161: "alex5", 162: "alex3",
             163: "alex3", 164: "alex3",
             165: "alex", 166: "alex3",
             167: "alex2", 168: "alex3"},
}


def gerar_seis():
    for lut in g.PERSONAGENS:
        p144 = g.extrair(lut)
        esc144 = g.ALT / p144["andar"][0].height
        p145 = g5.extrair(
            lut, "corpo-correr-agachar-bloquear-guarda.png",
            g5.LINHAS)
        esc145 = 162 / p145["guarda"][0].height
        for slot, (folha, linha, i) in sorted(MAPA.items()):
            if folha == "v144":
                img = g.no_canvas(p144[linha][i], esc144)
            else:
                esc = esc145
                if p145[linha][i].height * esc > g.ALT:
                    esc = g.ALT / p145[linha][i].height
                img = g.no_canvas(p145[linha][i], esc)
            nome = f"{lut}_f{slot}.png"
            img.save(GFX / nome)
            print(nome, img.size, folha, linha, i,
                  "->", ATLAS[lut][slot])


def gerar_sombra():
    p1 = sd.folha(
        "corpo-andar-pular-apanhar-cair.png",
        [192, 480, 787, 1101, 1440, 1754, 2048],
        [0, 305, 617, 928, 1232],
        ["andar", "pular", "apanhar", "cair"])
    p2 = sd.folha(
        "corpo-correr-agachar-bloquear-assinatura.png",
        [124, 416, 717, 1069, 1440, 1754, 2048],
        [0, 307, 618, 923, 1232],
        ["correr", "agachar", "bloquear", "assinatura"])
    esc = sd.ALT / p2["assinatura"][0].height
    a = np.array(Image.open(
        sd.OP / "corpo-correr-agachar-bloquear-guarda.png"
    ).convert("RGB"))
    # GUARDA q3 (tres-quartos, antes do virar de
    # costas q4); celula recortada pra dentro pra
    # linha separadora nao entrar no frame
    virar_meio = sd.recortar(a[930:1226, 760:1000])
    # limpa resto da linha separadora da celula
    # (componentes finos verticais longe do corpo)
    from scipy import ndimage as _ndi
    _arr = np.array(virar_meio)
    _lab, _n = _ndi.label(_arr[..., 3] > 40,
                           np.ones((3, 3)))
    for _i in range(1, _n + 1):
        _ys, _xs = np.where(_lab == _i)
        if len(_xs) and (_xs.max() - _xs.min() < 6
                         or len(_xs) < 300):
            _arr[_lab == _i] = 0
    virar_meio = Image.fromarray(_arr, "RGBA").crop(
        Image.fromarray(_arr, "RGBA")
        .getchannel("A").getbbox())
    esc_v = sd.ALT / virar_meio.height
    sel = [
        (169, p1["andar"][3], esc),      # SD_ANDAR_MEIO
        (170, p2["correr"][4], esc),     # SD_CORRER_MEIO
        (171, p1["pular"][0], esc),      # SD_PULAR_PREPARO
        (172, p1["pular"][4], esc),      # SD_POUSO_MEIO
        (173, p2["agachar"][1], esc),    # SD_AGACHAR_INICIO
        (174, p2["agachar"][4], esc),    # SD_AGACHAR_RETORNO
        (175, p2["bloquear"][1], esc),   # SD_BLOQUEAR_INICIO
        (176, p2["bloquear"][4], esc),   # SD_BLOQUEAR_RETORNO
        (177, virar_meio, esc_v),        # SD_VIRAR_MEIO
        (178, p1["apanhar"][1], esc),    # SD_APANHAR_MEIO2
    ]
    for slot, img, e in sel:
        frame = sd.escalar(img, e)
        nome = f"sombra_f{slot}.png"
        frame.save(GFX / nome)
        print(nome, frame.size, "-> sombra")


def anexar_t3s():
    """Acrescenta os frames novos no fim do .t3s do
    atlas escolhido (idempotente: nao duplica)."""
    acrescimos = {}
    for lut, mapa in ATLAS.items():
        for slot, atlas in sorted(mapa.items()):
            acrescimos.setdefault(atlas, []).append(
                f"{lut}_f{slot}.png")
    # Sombra na folga: sombra cheio estourava
    # area/skyline, atlas novo custava +1MB
    acrescimos["sombra"] = ["sombra_f169.png",
                            "sombra_f171.png"]
    acrescimos.setdefault("batuta2", []).extend(
        f"sombra_f{s}.png" for s in (170, 172, 173, 174, 175))
    acrescimos.setdefault("alex", []).extend(
        f"sombra_f{s}.png" for s in (176, 177, 178))
    for atlas, nomes in sorted(acrescimos.items()):
        caminho = GFX / f"{atlas}.t3s"
        linhas = caminho.read_text().splitlines()
        entradas = [l.strip() for l in linhas[1:] if l.strip()]
        novos = [n for n in nomes if n not in entradas]
        if novos:
            caminho.write_text(
                linhas[0] + "\n"
                + "\n".join(entradas + novos) + "\n")
        print(atlas, len(entradas), "->",
              len(entradas) + len(novos))


if __name__ == "__main__":
    gerar_seis()
    gerar_sombra()
    anexar_t3s()
