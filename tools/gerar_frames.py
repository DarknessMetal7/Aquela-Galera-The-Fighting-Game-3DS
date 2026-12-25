#!/usr/bin/env python3
# 0.5.0: frames desenhados quadro a quadro colhidos das folhas
# em tools/folhas (ver colher_frames.py). Curadoria manual por
# indice f<folha>_<ordem>: idle x3, andar x4, correr x4, pular x3,
# soco ant/ativo, chute ant/ativo, especial ant/ativo, hit x2,
# block, agachar, cair, chao, levantar, taunt, vitoria, retrato.
# Normaliza: altura em pe = 160px, canvas comum com pes embaixo
# (agachado/caido ficam baixos de verdade, sem esticar).
import glob, json
from pathlib import Path
from PIL import Image, ImageEnhance

RAIZ = Path(__file__).resolve().parent.parent
COLH = RAIZ / "tools/colhidos"
GFX = RAIZ / "gfx"
ALT = 160

# ordem: idle0-2 andar3-6 correr7-10 pular11-13 soco14-15
# chute16-17 especial18-19 hit20-21 block22 agachar23 cair24
# chao25 levantar26 taunt27 vitoria28 retrato29
MAPA = {
 "darkness": ["2_00","2_05","1_01","2_02","1_01","2_05","2_07",
   "2_08","2_11","2_12","2_28","1_07","0_08","0_06","1_05","2_03",
   "1_03","1_04","1_05","1_02","0_01","1_08","0_00","0_39",
   "0_02","0_04","0_39","0_00","0_11","0_00"],
 "batuta": ["2_16","1_12","2_22","1_13","2_06","2_22","2_16",
   "2_09","2_10","2_25","2_13","1_19","0_18","2_24","1_18","2_19",
   "1_18","1_15","1_17","1_14","1_20","0_13","1_10","1_21",
   "0_14","0_26","0_15","0_19","1_23","2_16"],
 "nuscas": ["2_32","2_33","1_24","2_33","2_34","1_25","2_38",
   "2_42","2_43","2_27","1_09","1_32","0_32","1_30","1_24","1_26",
   "1_30","1_27","1_30","1_29","1_41","0_23","1_30","1_30",
   "0_24","0_37","0_28","2_39","1_35","2_32"],
 "piu": ["2_48","1_36","2_54","2_50","2_53","2_54","1_45",
   "2_57","2_51","2_58","2_55","2_56","2_58","2_55","1_36","1_37",
   "1_39","1_52","1_43","1_46","2_58","0_35","2_58","2_55",
   "0_35","0_44","2_55","1_43","2_56","2_48"],
 "mushi": ["2_64","2_67","2_68","2_65","2_69","2_70","2_66",
   "2_73","2_74","2_81","2_82","0_55","2_73","2_72","2_71","1_50",
   "1_49","1_51","1_54","1_53","1_68","0_49","1_54","1_56",
   "1_68","0_50","1_56","1_57","1_58","2_64"],
 "alex": ["2_80","2_84","2_87","2_85","2_88","2_89","2_86",
   "2_90","1_69","1_65","2_91","0_30","2_92","1_69","1_62","1_65",
   "2_91","1_64","1_66","1_65","0_59","0_67","1_66","0_66",
   "0_59","0_70","0_63","0_40","1_42","2_80"],
}
EM_PE = list(range(0, 14)) + [15, 17, 19, 27, 28, 29]

def carregar(idx):
    arqs = glob.glob(str(COLH / f"f{idx}_*.png"))
    assert len(arqs) == 1, (idx, arqs)
    return Image.open(arqs[0]).convert("RGBA")

for quem, frames in MAPA.items():
    imgs = [carregar(i) for i in frames]
    # referencia de altura em pe por folha (escala varia na folha)
    ref = {}
    for idx, im in zip(frames, imgs):
        folha = idx.split("_")[0]
        if frames.index(idx) in EM_PE or True:
            pass
    for k in EM_PE:
        folha = frames[k].split("_")[0]
        ref[folha] = max(ref.get(folha, 0), imgs[k].height)
    if quem=="mushi": ref["0"]=225
    if quem=="nuscas": ref["0"]=222
    for k, (idx, im) in enumerate(zip(frames, imgs)):
        folha = idx.split("_")[0]
        esc = ALT / ref.get(folha, sorted(ref.values())[len(ref) // 2])
        w = max(1, round(im.width * esc)); h = max(1, round(im.height * esc))
        if w > 190:  # caido largo: limita sem deformar
            esc2 = 190 / w; w = 190; h = max(1, round(h * esc2))
        red = im.resize((w, h), Image.LANCZOS)
        # cor arcade: saturacao/contraste leves, sem franja magenta
        red = ImageEnhance.Color(red).enhance(1.08)
        red = ImageEnhance.Contrast(red).enhance(1.04)
        canvas = Image.new("RGBA", (w, ALT), (0, 0, 0, 0))
        canvas.paste(red, (0, ALT - h), red)
        canvas.save(GFX / f"{quem}_f{k:02d}.png")
    linhas = ["--atlas -f rgba8888 -z auto"] + \
        [f"{quem}_f{k:02d}.png" for k in range(30)]
    (GFX / f"{quem}.t3s").write_text("\n".join(linhas) + "\n")
    print(quem, "30 frames, ref", ref)

# cenarios novos: 3 faixas da folha de cenarios -> 640x360
folha = sorted((RAIZ / "tools/folhas").glob("*three-stacked*.webp"))[0]
im = Image.open(folha).convert("RGB")
nomes = ["cenario_bar.png", "cenario_terror.png", "cenario_treino.png"]
for k, nome in enumerate(nomes):
    faixa = im.crop((0, k * im.height // 3, im.width, (k + 1) * im.height // 3))
    # recorta centro 16:9 e reduz (parallax usa a folga lateral)
    alvo_w = faixa.height * 16 // 9
    x0 = (faixa.width - alvo_w) // 2
    faixa = faixa.crop((x0, 0, x0 + alvo_w, faixa.height))
    faixa = faixa.resize((640, 360), Image.LANCZOS)
    faixa = ImageEnhance.Color(faixa).enhance(1.05)
    faixa.save(GFX / nome)
    print(nome, faixa.size)
print("fundos.t3s atual:")
print((GFX / "fundos.t3s").read_text())
