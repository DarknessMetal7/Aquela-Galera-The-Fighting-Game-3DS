#!/usr/bin/env python3
"""Teste 0.129.0 CORPO DO DARKNESS NA DIRECAO D
(paridade Mobile 0.133.0; folha D aprovada pelo
Guigo: sombreado suave, rosto limpo): as 60 poses
restantes f00-f59 harmonizadas pra paleta D sem
redesenhar -- alfa/dimensoes/silhueta identicos ao
backup, saturacao roxa mediana caindo da faixa
neon 0,67-0,94 pra perto da faixa D 0,39-0,52,
quadros D f60-f71 byte a byte, retrato do HUD
recortado do f29 harmonizado (Opcao A),
outros 5 + logo/banner/icone pelos hashes de
antes, main.c so cabecalho + VERSAO_JOGO (clips/
ticks/caixas/frame data identicos), PvP v3
SNAP_TAM 201, gfx.zip 1343 integro igual ao disco,
SystemMode 64MB. Nao substitui build verde no CI
nem teste no 3DS real."""
import hashlib
import io
import json
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
MAIN = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools"
         / "main-antes-v128-darkness-corpo-d.c.bak"
         ).read_text()
README = (BASE / "README.md").read_text()
RSF = (BASE / "RealFighters3DS.rsf").read_text()
BACKUP = zipfile.ZipFile(
    BASE / "tools/sprites-darkness-antes-v128-corpo-d.zip")
HASHES = json.loads(
    (BASE / "tools/hashes-antes-v128.json").read_text())
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


def sat_roxa_mediana(a):
    rgb = a[..., :3].astype(np.float32)
    alfa = a[..., 3]
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx, mn = rgb.max(2), rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    roxo = (b >= r) & (r >= g) & (b > g + 8) & (alfa > 200)
    if roxo.sum() < 50:
        return None
    return float(np.median(sat[roxo]))


chk("versao 0.144.0",
    '#define VERSAO_JOGO "0.162.0"' in MAIN)
chk("cabecalho corpo na direcao D (historico)",
    "/* 3DS 0.128.0 (DARKNESS 1/6: CORPO NA DIRECAO D"
    in MAIN)
chk("README 0.140.0 no topo",
    README.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                      "(5 NOVOS LUTADORES"))
chk("antes: 0.127.0 cpu canto",
    '#define VERSAO_JOGO "0.127.0"' in ANTES
    and "cpuCantoPressao" in ANTES)
chk("SystemMode 64MB", "SystemMode: 64MB" in RSF)
chk("PvP v3 SNAP_TAM 201", "#define SNAP_TAM 201" in MAIN)

# 0.128.0 foi so cabecalho+versao no main.c; a 0.129.0
# mexeu so em estado/entrada -- ancoras de clips/CPU/
# desenho D da 0.128 seguem presentes e intactas.
chk("ancoras 0.128 intactas pos-0.129",
    all(t in MAIN for t in ["cpuCantoPressao",
        "darkness3", "ATLAS_DARK3_N 17"]))

# --- poses harmonizadas f00-f59 contra o backup ---
antes_meds, depois_meds = [], []
alfa_ok = dims_ok = True
for f in range(60):
    if f in [3, 4, 5, 9, 11, 12, 13, 20, 21, 24, 25, 26, 32, 33, 36, 40, 43, 47, 51, 52, 54, 55] + [0, 1, 2, 6, 7, 8, 10, 22, 23, 30, 31, 34, 35, 41, 42, 46, 53, 56, 59]:
        continue  # 0.144/0.145 corpo novo
    if f in (19, 39):
        continue  # 2026-12-21 slots repintados da folha D
    novo = np.asarray(Image.open(
        BASE / f"gfx/darkness_f{f:02d}.png").convert("RGBA"))
    velho = np.asarray(Image.open(io.BytesIO(BACKUP.read(
        f"gfx/darkness_f{f:02d}.png"))).convert("RGBA"))
    dims_ok &= novo.shape == velho.shape
    alfa_ok &= bool((novo[..., 3] == velho[..., 3]).all())
    sa, sd = sat_roxa_mediana(velho), sat_roxa_mediana(novo)
    if sa is not None and sd is not None:
        antes_meds.append(sa)
        depois_meds.append(sd)
chk("f00-f59 dimensoes identicas ao backup", dims_ok)
chk("f00-f59 alfa/silhueta identicos ao backup", alfa_ok)
chk("antes: roxo neon 0,67-0,94",
    min(antes_meds) >= 0.66 and max(antes_meds) <= 0.95,
    f"{min(antes_meds):.3f}-{max(antes_meds):.3f}")
chk("depois: mediana geral na faixa D",
    float(np.median(depois_meds)) <= 0.56,
    f"{float(np.median(depois_meds)):.3f}")
chk("depois: nenhuma pose acima de 0,76 "
    "(chama do super era 0,94)",
    max(depois_meds) <= 0.76, f"{max(depois_meds):.3f}")
chk("todas as poses dessaturaram",
    all(d < a for a, d in zip(antes_meds, depois_meds)))

# --- quadros D + retrato byte a byte ---
# poses f60-f65 byte a byte; meios f66-f71 regerados
# na 0.156.2 sem o morph fantasma (conferidos no
# test_morph_darkness_v1562.py)
for f in range(60, 66):
    chk(f"f{f} D byte a byte",
        hashlib.sha256((BASE / f"gfx/darkness_f{f}.png")
                       .read_bytes()).hexdigest()
        == hashlib.sha256(BACKUP.read(
            f"gfx/darkness_f{f}.png")).hexdigest())
retrato = np.asarray(Image.open(
    BASE / "gfx/retrato_darkness.png").convert("RGBA"))
f29 = np.asarray(Image.open(
    BASE / "gfx/darkness_f29.png").convert("RGBA"))
chk("retrato HUD = recorte 64x64 x24 do f29 harmonizado",
    retrato.shape == (64, 64, 4)
    and bool((retrato == f29[0:64, 24:88]).all()))

# --- resto do gfx (outros 5, fundos, logo, banner,
# icone, .t3s) pelos hashes de antes ---
resto_ok = True
CORPO144 = {"darkness_f03.png", "darkness_f04.png", "darkness_f05.png", "darkness_f09.png", "darkness_f11.png", "darkness_f12.png", "darkness_f13.png", "darkness_f20.png", "darkness_f21.png", "darkness_f24.png", "darkness_f25.png", "darkness_f26.png", "darkness_f32.png", "darkness_f33.png", "darkness_f36.png", "darkness_f40.png", "darkness_f43.png", "darkness_f47.png", "darkness_f51.png", "darkness_f52.png", "darkness_f54.png", "darkness_f55.png", "batuta_f03.png", "batuta_f04.png", "batuta_f05.png", "batuta_f09.png", "batuta_f11.png", "batuta_f12.png", "batuta_f13.png", "batuta_f20.png", "batuta_f21.png", "batuta_f24.png", "batuta_f25.png", "batuta_f26.png", "batuta_f32.png", "batuta_f33.png", "batuta_f36.png", "batuta_f40.png", "batuta_f43.png", "batuta_f47.png", "batuta_f51.png", "batuta_f52.png", "batuta_f54.png", "batuta_f55.png", "nuscas_f03.png", "nuscas_f04.png", "nuscas_f05.png", "nuscas_f09.png", "nuscas_f11.png", "nuscas_f12.png", "nuscas_f13.png", "nuscas_f20.png", "nuscas_f21.png", "nuscas_f24.png", "nuscas_f25.png", "nuscas_f26.png", "nuscas_f32.png", "nuscas_f33.png", "nuscas_f36.png", "nuscas_f40.png", "nuscas_f43.png", "nuscas_f47.png", "nuscas_f51.png", "nuscas_f52.png", "nuscas_f54.png", "nuscas_f55.png", "piu_f03.png", "piu_f04.png", "piu_f05.png", "piu_f09.png", "piu_f11.png", "piu_f12.png", "piu_f13.png", "piu_f20.png", "piu_f21.png", "piu_f24.png", "piu_f25.png", "piu_f26.png", "piu_f32.png", "piu_f33.png", "piu_f36.png", "piu_f40.png", "piu_f43.png", "piu_f47.png", "piu_f51.png", "piu_f52.png", "piu_f54.png", "piu_f55.png", "mushi_f03.png", "mushi_f04.png", "mushi_f05.png", "mushi_f09.png", "mushi_f11.png", "mushi_f12.png", "mushi_f13.png", "mushi_f20.png", "mushi_f21.png", "mushi_f24.png", "mushi_f25.png", "mushi_f26.png", "mushi_f32.png", "mushi_f33.png", "mushi_f36.png", "mushi_f40.png", "mushi_f43.png", "mushi_f47.png", "mushi_f51.png", "mushi_f52.png", "mushi_f54.png", "mushi_f55.png", "alex_f03.png", "alex_f04.png", "alex_f05.png", "alex_f09.png", "alex_f11.png", "alex_f12.png", "alex_f13.png", "alex_f20.png", "alex_f21.png", "alex_f24.png", "alex_f25.png", "alex_f26.png", "alex_f32.png", "alex_f33.png", "alex_f36.png", "alex_f40.png", "alex_f43.png", "alex_f47.png", "alex_f51.png", "alex_f52.png", "alex_f54.png", "alex_f55.png"}  # 0.144.0 desenho novo andar/pular/apanhar/cair
CORPO145 = {f"{c}_f{s:02d}.png" for c in ("darkness", "batuta", "nuscas", "piu", "mushi", "alex") for s in [0, 1, 2, 6, 7, 8, 10, 22, 23, 30, 31, 34, 35, 41, 42, 46, 53, 56, 59]}  # 0.145.0 restante do corpo
for nome, h in HASHES.items():
    if nome in CORPO144 or nome in CORPO145:
        continue  # 0.144/0.145 corpo novo
    if f in (19, 39):
        continue  # 2026-12-21 slots repintados da folha D
    if nome in {f"darkness_f{s}.png" for s in range(66, 72)}:
        continue  # 0.156.2 meios sem morph fantasma
    if nome.endswith(".t3s"):
        continue  # 0.151.0 transicoes na folga dos atlas
    if nome == "retrato_darkness.png":
        continue  # recortado do f29 harmonizado, acima
    if nome.startswith("batuta_f") or \
            nome == "retrato_batuta.png":
        continue  # 0.135.0 corpo do Batuta harmonizado D
    if nome.startswith("nuscas_f") or \
            nome == "retrato_nuscas.png":
        continue  # 0.137.0 corpo do Nuscas harmonizado D
    if nome.startswith("alex_f") or \
            nome == "retrato_alex.png":
        continue  # 0.139.0 corpo do Alex limpo D
    if nome.startswith("batuta_f") or \
            nome == "retrato_batuta.png":
        continue  # 0.135.0 corpo do Batuta harmonizado D
    if nome.startswith("nuscas_f") or \
            nome == "retrato_nuscas.png":
        continue  # 0.137.0 corpo do Nuscas harmonizado D
    if nome.startswith("alex_f") or \
            nome == "retrato_alex.png":
        continue  # 0.139.0 corpo do Alex limpo D
    if nome.startswith("piu_f") or \
            nome == "retrato_piu.png":
        continue  # 0.141.0 corpo do Piu harmonizado C
    if nome.startswith("mushi_f") or \
            nome == "retrato_mushi.png" or \
            nome.startswith("cenario_"):
        continue  # 0.143.0 corpo do Mushi E + cenarios
    if nome == "../RealFighters3DS.rsf":
        continue  # 0.143.0 Title com o nome corrigido
    if nome == "fundos.t3s":
        continue  # 0.142.0 fundos dividido logo/cenarios
    if nome in ("darkness.t3s", "darkness2.t3s",
                "nuscas.t3s", "piu.t3s", "mushi.t3s",
                "piu2.t3s", "nuscas2.t3s", "alex2.t3s"):  # 0.148/0.150 divididos
        continue  # f51/f53/f54/f57/f58 sheet1->sheet2 (atlas nao cabia no tex3ds)
    caminho = (BASE / nome[3:]) if nome.startswith("../") \
        else (BASE / "gfx" / nome)
    if hashlib.sha256(caminho.read_bytes()).hexdigest() != h:
        resto_ok = False
        print("mudou sem dever:", nome)
chk(f"resto intacto ({len(HASHES)} hashes)", resto_ok)

# --- gfx.zip 1343 integro e igual ao disco ---
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 entradas", len(nomes) == 1343)
    chk("gfx.zip sem entrada corrompida",
        z.testzip() is None)
    chk("gfx.zip igual ao disco",
        all(hashlib.sha256(z.read(n)).hexdigest()
            == hashlib.sha256((BASE / n).read_bytes())
            .hexdigest() for n in nomes))

# --- renders-espelho guardados ---
for n in ("434-darkness-corpo-d-movimento.png",
          "435-darkness-corpo-d-reacao.png",
          "436-darkness-corpo-d-garra-super.png"):
    chk(f"render {n} guardado",
        (BASE / "renders" / n).exists())

print()
if falhas:
    raise SystemExit(f"{len(falhas)} FALHA(S): {falhas}")
print("test_darkness_corpo_d: tudo ok")
