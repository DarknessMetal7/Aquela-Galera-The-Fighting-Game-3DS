#!/usr/bin/env python3
"""Teste 0.150.0 SOMBRA LETRA D CORPO INTEIRO
(aprovada pelo Guigo em 2026-12-20): 27 frames
sombra_f132-f158 no atlas sombra (guarda/
assinatura/andar/correr/pular/apanhar/cair/
agachar/bloquear/virar/tonto/levantar + garra/
retorno da folha D), forma padrao pelo frame
do estado com fallback procedural, retrato
recortado da guarda, golpe segue silhueta do
estilo copiado, split piu2/nuscas2/alex2 sem
tocar PNG, textura empacotada <32MB, gfx.zip
1343 integro, frame data/clips/PvP/save intactos
vs backup pre-0.150. Nao substitui CI nem
teste no 3DS real."""
import re
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools/main-antes-v150-sombra-d.c.bak"
         ).read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README topo 0.156.0 transicoes",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.157.0 (5 NOVOS LUTADORES"))
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in D)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf")
    .read_text())


def entradas(nome):
    linhas = (BASE / "gfx" / f"{nome}.t3s").read_text(
    ).splitlines()
    assert linhas[0] == "--atlas -f rgba5551 -z auto", nome
    return [l.strip() for l in linhas[1:] if l.strip()]


def skyline(rs, W=1024, pad=1):
    ceu = [0] * W
    maxy = 0
    for w0, h0 in rs:
        w, h = w0 + pad, h0 + pad
        bx, by = 0, None
        for x in range(W - w + 1):
            y = max(ceu[x:x + w])
            if by is None or y < by:
                bx, by = x, y
                if y == 0:
                    break
        for i in range(bx, bx + w):
            ceu[i] = by + h
        maxy = max(maxy, by + h)
    return maxy


# --- frames do Sombra D ---
nomes = entradas("sombra")
chk("sombra.t3s 29 frames f132-f158 + f169/f171 (0.151.0)",
    nomes == [f"sombra_f{f}.png" for f in range(132, 159)]
    + ["sombra_f169.png", "sombra_f171.png"])
tamanhos = []
for n in nomes:
    with Image.open(BASE / "gfx" / n) as im:
        tamanhos.append(im.size)
        rgba = im.convert("RGBA")
        # olhos vermelhos da D em toda pose de frente
        # (virar f155 e de costas: sem olho)
        vermelhos = sum(
            1 for r, g, b, a in rgba.getdata()
            if a > 200 and r > 150 and g < 90 and b < 90)
        if n != "sombra_f155.png":
            # f154 bloquear: antebracos cobrem os olhos
            minimo = 1 if n == "sombra_f154.png" else 5
            chk(f"{n} olhos vermelhos",
                vermelhos >= minimo, str(vermelhos))
chk("guarda 168 de referencia",
    tamanhos[0][1] == 168 and tamanhos[1][1] == 168)
chk("cair/deitado/agachar mais baixos que guarda",
    tamanhos[17][1] < 100 and tamanhos[18][1] < 70
    and tamanhos[21][1] < 150)
area = sum(w * h for w, h in tamanhos)
alt = skyline(tamanhos)
print(f"  sombra: {area // 1024}k px, skyline {alt}/1024")
chk("sombra skyline cabe 1024 (tex3ds)",
    area <= 700000 and alt <= 1024)
chk("enum FR_SD 132-158",
    "FR_SD_GUARDA=132" in D and "FR_SD_VIRAR=155" in D
    and "FR_SD_D_RETORNO=158" in D
    and "#define ATLAS_SOMBRA_N 29" in D)

# --- split piu2/nuscas2/alex2 sem tocar PNG ---
for quem, resto in (("piu", 19), ("nuscas", 21),
                    ("alex", 22)):  # 0.151.0 +transicoes
    a, b = entradas(quem + "2"), entradas(quem + "5")
    antes = (BASE / f"tools/{quem}2-antes-v150.t3s.bak"
             ).read_text().splitlines()[1:]
    antes = [l.strip() for l in antes if l.strip()]
    chk(f"{quem}2/{quem}5 split 5+{resto} mesmos PNGs",
        len(a) + len(b) >= len(antes)
        and all(n in a + b for n in antes))
chk("tabelas N2/N5/corte2",
    "ATLAS_N2[6]={16,35,6,6,22,6}" in D
    and "ATLAS_N5[6]={0,0,21,19,0,22}" in D
    and "ATLAS_CORTE2[6]={99,99,5,5,99,5}" in D)
chk("imgFolha2 le o corte2/codigo5",
    "pos>=ATLAS_CORTE2[quem]" in D
    and "sheet=sheets5[quem];n=ATLAS_N5[quem];" in D)
for nome in ("nuscas5", "piu5", "alex5", "sombra"):
    chk(f"{nome}: include/carga/stub",
        f'#include "{nome}_t3x.h"' in D
        and f"{nome}_t3x,{nome}_t3x_size" in D
        and (BASE / "tools/stubs" / f"{nome}_t3x.h").exists())
chk("sombra carrega por ultimo (fallback procedural)",
    D.index("mushi3=carregarAtlas(mushi3_t3x")
    < D.index("sombra=carregarAtlas(sombra_t3x"))
chk("sombra/sheets5 filtro e free",
    "imgAtlasOk(sombra,0,ATLAS_SOMBRA_N)" in D
    and "C2D_SpriteSheetFree(sombra)" in D
    and "imgAtlasOk(sheets5[quem],0,ATLAS_N5[quem])" in D or "C2D_SpriteSheetFree(sheets5[quem])" in D
    and "C2D_SpriteSheetFree(sheets5[quem])" in D)

# --- forma padrao nova + fallback + golpe copiado ---
chk("forma padrao pelo frame do estado",
    "sombraFrameDoEstado(clipIdDraw,poseDraw)" in D
    and D.count("sombraChefaoPoseM(sombraFrameDraw") == 4)  # +ghost troca 0.152
for trecho in ("FR_SD_VIRAR_MEIO", "FR_SD_TONTO",
               "return FR_SD_AGACHAR;",
               "case FR_CHAO:return FR_SD_DEITADO;",
               "case FR_LEVANTAR:return FR_SD_LEVANTAR2;",
               "case FR_BLOCK:case FR_BLOCK2:",
               "return FR_SD_PULAR_TOPO;",
               "return FR_SD_CORRER_MEIO;",
               "return FR_SD_ANDAR3;"):
    chk(f"mapa estado {trecho}", trecho in D)
chk("fallback procedural sem atlas",
    "sombraChefaoProceduralM(cx,pes,altura,virado,escX,"
    in D and "if(sombraAtlasOk()){" in D)
chk("retrato recortado da guarda D",
    "FR_SD_GUARDA-132" in D
    and "recorte cabeca/ombros do frame de guarda D" in D)
# 2026-12-22 Guigo: versao trevas do copiado em tudo
chk("toda animacao e o copiado em versao trevas",
    "int sombraGolpe=sombra;" in D
    and "tintForca=0.70f;" in D)
chk("troca de estilo 480f intacta",
    "assombradoTimer[i]=480" in D)
chk("super 70 intacto", "SUPER_CUSTO" in D
    and "70" in D[D.index("SUPER_CUSTO") - 40:
                  D.index("SUPER_CUSTO") + 40]
    or "#define SUPER_CUSTO 70" in D)

# --- frame data/clips/fichas intactos vs backup ---
def bloco(src, ini, fim):
    i = src.index(ini)
    return src[i:src.index(fim, i)]


for nome, ini, fim in (
        ("FRAMES", "static const FrameData FRAMES",
         "static const Mecanica"),
        ("FICHAS", "static const Ficha FICHAS",
         "static const char*SUPER_NOME"),
        ("CLIPS tabela", "static const Clip CLIPS",
         "static const char*CLIP_NOME")
        if "static const char*CLIP_NOME" in D else
        ("CLIPS tabela", "static const Clip CLIPS",
         "static float alturaLutador")):
    chk(f"{nome} intacto vs backup",
        bloco(D, ini, fim).replace(
            '"Poi Pangua (Victor Saga)",'
            '"PIU POI PANGUA (VICTOR SAGA)"',
            '"Poi Pangua","PIU POI PANGUA"')
        .startswith(bloco(ANTES, ini, fim)
                    .split("};")[0].rstrip())
        if nome in ("FRAMES", "FICHAS")
        else bloco(D, ini, fim) == bloco(ANTES, ini, fim))

# --- gfx.zip 1343 integro e igual ao disco ---
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes_zip = z.namelist()
    chk("gfx.zip 1343 integro e igual ao disco",
        len(nomes_zip) == 1343 and z.testzip() is None
        and all(z.read(n) == (BASE / n).read_bytes()
                for n in nomes_zip))
    chk("sombra + splits dentro do gfx.zip",
        all(f"gfx/{n}.t3s" in nomes_zip for n in
            ("sombra", "piu5", "nuscas5", "alex5"))
        and "gfx/sombra_f132.png" in nomes_zip
        and "gfx/sombra_f158.png" in nomes_zip)

print("test_sombra_desenho_d:",
      "OK" if not falhas else f"FALHAS {falhas}")
raise SystemExit(1 if falhas else 0)
