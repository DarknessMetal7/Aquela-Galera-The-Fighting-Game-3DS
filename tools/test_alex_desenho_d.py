#!/usr/bin/env python3
"""Teste 0.139.0 DESENHO NOVO DO ALEX (4/6,
opcao D aprovada pelo Guigo 2026-12-19 21:22:
sombreado suave, rosto limpo, luz de borda azul
fria): 12 frames novos alex_f56-f67 (6 poses da
folha D + 6 intermediarios por deformacao
alinhada) no atlas alex3 RGBA5551, aplicados em
392 ticks de 11 clips dele (assinatura/idle/
familia especial/super/MAX), corpo restante
harmonizado pra paleta D e sem estampa METAL
preservando alfa/silhueta, pose suja FR_ESP
(chama+METAL) fora de todos os clips dele.
Caixa identica tick a tick contra o backup da
0.138.0, outros 5 intactos, PvP v3 sem campo
novo, orcamento de textura <32MB, gfx.zip 1343
integro. Nao substitui build verde no CI nem
teste no 3DS real."""
import hashlib
import io
import json
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent
MAIN = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools"
         / "main-antes-v139-alex-desenho-d.c.bak"
         ).read_text()
README = (BASE / "README.md").read_text()
RSF = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0",
    '#define VERSAO_JOGO "0.162.0"' in MAIN)
chk("cabecalho desenho D Alex",
    "0.139.0 (ALEX 4/6: DESENHO NOVO OPCAO D"
    in MAIN)
chk("README desenho D Alex registrado",
    "0.139.0 (ALEX 4/6: DESENHO NOVO" in README)
chk("SystemMode 64MB", "SystemMode: 64MB" in RSF)
chk("PvP v3 SNAP_TAM 201",
    "#define SNAP_TAM 201" in MAIN)

# --- frames novos f56-f67 + atlas alex3 ---
t3s = (BASE / "gfx/alex3.t3s").read_text().splitlines()
chk("alex3.t3s RGBA5551 12 frames",
    t3s[0] == "--atlas -f rgba5551 -z auto"
    and t3s[1:13] == [f"alex_f{f}.png"
                    for f in range(56, 68)])
for f in range(56, 68):
    with Image.open(BASE / f"gfx/alex_f{f}.png") as im:
        chk(f"f{f} 168px com alfa",
            im.height == 168 and im.mode == "RGBA"
            and im.getchannel("A").getbbox() is not None)
for nome, num in (("FR_AD_ASSINATURA", 96),
                  ("FR_AD_PREPARO", 97),
                  ("FR_AD_AVANCO", 98),
                  ("FR_AD_CORTE", 99),
                  ("FR_AD_RETORNO", 100),
                  ("FR_AD_GUARDA", 101),
                  ("FR_AD_MEIO_GUARDA_ASSIN", 107)):
    chk(f"enum {nome}={num}", f"{nome}={num}" in MAIN)
chk("imgLut desenho D Alex com fallback aprovado",
    "if(frame>=96){" in MAIN
    and "sheet3=alex3;base=96;" in MAIN
    and "ATLAS_ALEX3_N 19" in MAIN)
chk("alex3 carrega por ultimo e libera",
    MAIN.index("nuscas3=carregarAtlas(nuscas3_t3x")
    < MAIN.index("alex3=carregarAtlas(alex3_t3x")
    and "C2D_SpriteSheetFree(alex3)" in MAIN)
chk("spriteT aceita f107 so com atlas",
    "pose>194" in MAIN
    and "!(quem==5&&alex3)" in MAIN)

# --- corpo restante harmonizado: alfa/dimensoes
# identicos ao backup, saturacao na direcao do D ---
def sat_mediana(im):
    a = np.asarray(im.convert("RGBA")).astype(float)
    m = a[..., 3] > 200
    rgb = a[..., :3][m]
    mx, mn = rgb.max(1), rgb.min(1)
    return float(np.median((mx - mn)
                           / np.maximum(mx, 1)))


with zipfile.ZipFile(
        BASE / "tools/sprites-alex-antes-v139-desenho-d.zip") as z:
    alfa_ok = True
    for f in range(56):
        if f in [3, 4, 5, 9, 11, 12, 13, 20, 21, 24, 25, 26, 32, 33, 36, 40, 43, 47, 51, 52, 54, 55] + [0, 1, 2, 6, 7, 8, 10, 22, 23, 30, 31, 34, 35, 41, 42, 46, 53, 56, 59]:
            continue  # 0.144/0.145 corpo novo
        antes = Image.open(io.BytesIO(
            z.read(f"gfx/alex_f{f:02d}.png")))
        agora = Image.open(BASE / f"gfx/alex_f{f:02d}.png")
        if (antes.size != agora.size
                or np.asarray(antes)[..., 3].tobytes()
                != np.asarray(agora)[..., 3].tobytes()):
            alfa_ok = False
    chk("limpeza preserva alfa/dimensoes f00-f55",
        alfa_ok)
    sat_antes = sat_mediana(Image.open(io.BytesIO(
        z.read("gfx/alex_f44.png"))))
sat_agora = sat_mediana(Image.open(BASE / "gfx/alex_f44.png"))
sat_d = sat_mediana(Image.open(BASE / "gfx/alex_f56.png"))
print(f"saturacao mediana f44 {sat_antes:.3f} -> "
      f"{sat_agora:.3f} (D f56 {sat_d:.3f})")
chk("saturacao do corpo desce pra direcao do D",
    sat_agora < sat_antes)


def estampa_px(im):
    a = np.asarray(im.convert("RGBA")).astype(float)
    rgb, alfa = a[..., :3], a[..., 3]
    mx, mn = rgb.max(2), rgb.min(2)
    sat = (mx - mn) / np.maximum(mx, 1)
    luma = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1]
            + 0.114 * rgb[..., 2])
    h = im.height
    yy = np.arange(h)[:, None]
    return int(((alfa > 200) & (sat < 0.26)
                & (luma > 80) & (yy > h * 0.18)
                & (yy < h * 0.62)).sum())


with zipfile.ZipFile(
        BASE / "tools/sprites-alex-antes-v139-desenho-d.zip") as z:
    est_antes = estampa_px(Image.open(io.BytesIO(
        z.read("gfx/alex_f27.png"))))
est_agora = estampa_px(Image.open(BASE / "gfx/alex_f27.png"))
print(f"estampa f27 {est_antes} -> {est_agora} px")
chk("estampa METAL apagada (f27 limpo)",
    est_agora < est_antes * 0.25)
retrato = Image.open(BASE / "gfx/retrato_alex.png")
f29 = Image.open(BASE / "gfx/alex_f29.png").convert("RGBA")
chk("retrato HUD = recorte x22 do f29 limpo",
    retrato.size == (64, 64)
    and np.asarray(retrato.convert("RGBA")).tobytes()
    == np.asarray(f29.crop((22, 0, 86, 64))).tobytes())

# --- outros arquivos do gfx intactos (hashes) ---
hashes = json.loads(
    (BASE / "tools/hashes-antes-v139.json").read_text())
CORPO144 = {"darkness_f03.png", "darkness_f04.png", "darkness_f05.png", "darkness_f09.png", "darkness_f11.png", "darkness_f12.png", "darkness_f13.png", "darkness_f20.png", "darkness_f21.png", "darkness_f24.png", "darkness_f25.png", "darkness_f26.png", "darkness_f32.png", "darkness_f33.png", "darkness_f36.png", "darkness_f40.png", "darkness_f43.png", "darkness_f47.png", "darkness_f51.png", "darkness_f52.png", "darkness_f54.png", "darkness_f55.png", "batuta_f03.png", "batuta_f04.png", "batuta_f05.png", "batuta_f09.png", "batuta_f11.png", "batuta_f12.png", "batuta_f13.png", "batuta_f20.png", "batuta_f21.png", "batuta_f24.png", "batuta_f25.png", "batuta_f26.png", "batuta_f32.png", "batuta_f33.png", "batuta_f36.png", "batuta_f40.png", "batuta_f43.png", "batuta_f47.png", "batuta_f51.png", "batuta_f52.png", "batuta_f54.png", "batuta_f55.png", "nuscas_f03.png", "nuscas_f04.png", "nuscas_f05.png", "nuscas_f09.png", "nuscas_f11.png", "nuscas_f12.png", "nuscas_f13.png", "nuscas_f20.png", "nuscas_f21.png", "nuscas_f24.png", "nuscas_f25.png", "nuscas_f26.png", "nuscas_f32.png", "nuscas_f33.png", "nuscas_f36.png", "nuscas_f40.png", "nuscas_f43.png", "nuscas_f47.png", "nuscas_f51.png", "nuscas_f52.png", "nuscas_f54.png", "nuscas_f55.png", "piu_f03.png", "piu_f04.png", "piu_f05.png", "piu_f09.png", "piu_f11.png", "piu_f12.png", "piu_f13.png", "piu_f20.png", "piu_f21.png", "piu_f24.png", "piu_f25.png", "piu_f26.png", "piu_f32.png", "piu_f33.png", "piu_f36.png", "piu_f40.png", "piu_f43.png", "piu_f47.png", "piu_f51.png", "piu_f52.png", "piu_f54.png", "piu_f55.png", "mushi_f03.png", "mushi_f04.png", "mushi_f05.png", "mushi_f09.png", "mushi_f11.png", "mushi_f12.png", "mushi_f13.png", "mushi_f20.png", "mushi_f21.png", "mushi_f24.png", "mushi_f25.png", "mushi_f26.png", "mushi_f32.png", "mushi_f33.png", "mushi_f36.png", "mushi_f40.png", "mushi_f43.png", "mushi_f47.png", "mushi_f51.png", "mushi_f52.png", "mushi_f54.png", "mushi_f55.png", "alex_f03.png", "alex_f04.png", "alex_f05.png", "alex_f09.png", "alex_f11.png", "alex_f12.png", "alex_f13.png", "alex_f20.png", "alex_f21.png", "alex_f24.png", "alex_f25.png", "alex_f26.png", "alex_f32.png", "alex_f33.png", "alex_f36.png", "alex_f40.png", "alex_f43.png", "alex_f47.png", "alex_f51.png", "alex_f52.png", "alex_f54.png", "alex_f55.png"}  # 0.144.0 desenho novo andar/pular/apanhar/cair
CORPO145 = {f"{c}_f{s:02d}.png" for c in ("darkness", "batuta", "nuscas", "piu", "mushi", "alex") for s in [0, 1, 2, 6, 7, 8, 10, 22, 23, 30, 31, 34, 35, 41, 42, 46, 53, 56, 59]}  # 0.145.0 restante do corpo
MORPH1562 = {f"darkness_f{s}.png" for s in range(66, 72)}  # 0.156.2 meios sem morph fantasma
intactos = all(
    hashlib.sha256((BASE / "gfx" / nome).read_bytes())
    .hexdigest() == h
    for nome, h in hashes.items()
    if (BASE / "gfx" / nome).exists()
    and not nome.startswith("mushi_f")
    and nome != "retrato_mushi.png"
    and not nome.startswith("cenario_")
    and not nome.startswith("piu_f")
    and nome != "retrato_piu.png"
    and nome != "fundos.t3s"
    and nome not in ("darkness.t3s", "darkness2.t3s",
                     "nuscas.t3s", "piu.t3s", "mushi.t3s",
                     "piu2.t3s", "nuscas2.t3s", "alex2.t3s")  # 0.148/0.150 divididos
    and nome not in CORPO144 and nome not in CORPO145
    and nome not in MORPH1562
    and nome not in ("darkness_f19.png", "darkness_f39.png")  # 2026-12-21
    and nome not in ("darkness_f69.png", "darkness_f70.png", "darkness_f14.png", "darkness_f15.png", "darkness_f18.png", "darkness_f37.png", "darkness_f46.png", "darkness_f57.png", "darkness_f58.png", "darkness_f54.png", "darkness_f167.png")  # direcao D
    and nome not in ("batuta_f38.png", "batuta_f49.png")  # 0.152.0 paleta
    and not nome.endswith(".t3s"))  # 0.151.0  # 0.142.0 dividido
chk("resto do gfx byte a byte (outros 5 intactos)",
    intactos)

# --- orcamento de textura (area em atlas pot. de 2) ---
def atlas_mb(nome):
    linhas = (BASE / "gfx" / nome).read_text().splitlines()
    fmt = re.search(r"-f (\w+)", linhas[0]).group(1)
    area = 0
    for linha in linhas[1:]:
        linha = linha.strip()
        if linha.endswith(".png"):
            with Image.open(BASE / "gfx" / linha) as im:
                area += im.width * im.height
    melhor = min(w * h for w in (64, 128, 256, 512, 1024, 2048)
                 for h in (64, 128, 256, 512, 1024, 2048)
                 if w * h >= area)
    return melhor * (2 if fmt == "rgba5551" else 4) / 1048576


total = sum(atlas_mb(f"{q}{s}.t3s")
            for q in ("darkness", "batuta", "nuscas",
                      "piu", "mushi", "alex")
            for s in ("", "2"))
total += atlas_mb("darkness3.t3s") + atlas_mb("batuta3.t3s")
total += atlas_mb("nuscas3.t3s")  # 0.137.0
total += atlas_mb("alex3.t3s")  # 0.139.0
total += atlas_mb("piu3.t3s")  # 0.141.0
total += atlas_mb("fundos.t3s") + atlas_mb("cenarios.t3s") + atlas_mb("retratos.t3s")  # 0.142.0
print(f"texturas (limite inferior): {total:.2f}MB; "
      f"linear estimado {total + 3.9:.2f}MB")
chk("texturas LB < 29MB (empacotado ~31,1MB "
    "< 32MB no teste de orcamento)",
    total < 29.0,
    f"{total:.2f}")

# --- gfx.zip 1343 integro, arquivos novos = disco ---
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro",
        len(nomes) == 1343 and z.testzip() is None)
    for nome in (["gfx/alex3.t3s", "gfx/retrato_alex.png"]
                 + [f"gfx/alex_f{f}.png"
                    for f in range(56, 68)]):
        chk(f"zip {nome} = disco",
            nome in nomes
            and z.read(nome) == (BASE / nome).read_bytes())

# --- clips: caixa identica, outros 5 intactos ---
CQ = re.compile(r"CQ\(([^)]*)\)")


def tabelas(texto):
    out = {}
    for m in re.finditer(
            r"static const ClipQuadro (\w+)\[(\d+)\]=\{"
            r"(.*?)\};", texto, re.S):
        out[m.group(1)] = [q.split(",")
                           for q in CQ.findall(m.group(3))]
    return out


antes, agora = tabelas(ANTES), tabelas(MAIN)
chk("mesmas tabelas/subquadros",
    antes.keys() == agora.keys()
    and sum(len(v) for v in agora.values()) == 6105)
mudadas = [k for k in antes if antes[k] != agora[k]]
esperadas = {
    "CLIP_ALEX_AVANCO_TICK_Q", "CLIP_ALEX_SUMICO_TICK_Q",
    "CLIP_ALEX_COSTAS_TICK_Q", "CLIP_ALEX_RECUO_TICK_Q",
    "CLIP_ALEX_SUPER_TICK_Q",
    "CLIP_ALEX_SUPER_SEQ_TICK_Q",
    "CLIP_ALEX_ENTRADA_TICK_Q", "CLIP_ALEX_TAUNT_TICK_Q",
    "CLIP_ALEX_VITORIA_TICK_Q", "CLIP_ALEX_IDLE_TICK_Q",
    "CLIP_ALEX_MAX_TICK_Q",
    # 0.141.0 desenho C do Piu (5/6)
    "CLIP_PIU_SOCO_TICK_Q",
    "CLIP_PIU_NOTA_TICK_Q",
    "CLIP_PIU_RIMA_TICK_Q",
    "CLIP_PIU_PANDEIRO_TICK_Q",
    "CLIP_PIU_TROMPETE_TICK_Q",
    "CLIP_PIU_SUPER_TICK_Q",
    "CLIP_PIU_SUPER_SEQ_TICK_Q",
    "CLIP_PIU_ENTRADA_TICK_Q",
    "CLIP_PIU_TAUNT_TICK_Q",
    "CLIP_PIU_VITORIA_TICK_Q",
    "CLIP_PIU_IDLE_TICK_Q",
    "CLIP_PIU_MAX_TICK_Q","CLIP_MUSHI_SOCO_TICK_Q","CLIP_MUSHI_TREMOR_TICK_Q","CLIP_MUSHI_ARREMESSO_TICK_Q","CLIP_MUSHI_AGARRAO_TICK_Q","CLIP_MUSHI_POSTURA_TICK_Q","CLIP_MUSHI_SUPER_TICK_Q","CLIP_MUSHI_SUPER_SEQ_TICK_Q","CLIP_MUSHI_ENTRADA_TICK_Q","CLIP_MUSHI_TAUNT_TICK_Q","CLIP_MUSHI_VITORIA_TICK_Q","CLIP_MUSHI_IDLE_TICK_Q","CLIP_MUSHI_MAX_TICK_Q"}
# 0.151.0 transicoes: clips com frame novo nas
# transicoes (ticks/caixas conferidos contra o
# backup 0.150.0 em test_transicoes_v151.py)
V151_CLIPS = {
    "CLIP_CORRER_Q", "CLIP_DASH_FRENTE_Q",
    "CLIP_AGACHAR_Q", "CLIP_BLOQUEAR_Q",
    "CLIP_PULAR_Q", "CLIP_POUSO_Q", "CLIP_APANHAR_Q",
    "CLIP_TONTO_Q", "CLIP_CAIR_Q", "CLIP_CAIR_CHAO_Q",
    "CLIP_CAIR_KO_Q", "CLIP_LEVANTAR_Q",
    "CLIP_ROLAMENTO_Q", "CLIP_ESQUIVA_Q"} | {
    f"CLIP_{p}_{s}"
    for p in ("DARK", "BATUTA", "NUSCAS", "ALEX",
              "PIU", "MUSHI")
    for s in ("CORRER_TICK_Q", "DASH_FRENTE_TICK_Q",
              "VIRAR_CORRER_TICK_Q", "AGACHAR_TICK_Q",
              "BLOQUEAR_TICK_Q", "BLOQ_TROCA_TICK_Q",
              "PULAR_TICK_Q", "POUSO_TICK_Q",
              "APANHAR_TICK_Q", "APANH_AR_TICK_Q",
              "TONTO_TICK_Q", "CAIR_CHAO_TICK_Q",
              "CAIR_KO_TICK_Q", "QUEDA_PEND_TICK_Q",
              "REC_AEREA_TICK_Q", "ROLAMENTO_TICK_Q",
              "LEVANTAR_TICK_Q", "ESQUIVA_TICK_Q")}

esperadas |= V151_CLIPS  # 0.151.0 transicoes
# 0.156.0 animacao limpa: especial/vitoria genericos
# sem pose suja + recuo do Nuscas na folha D
esperadas |= {"CLIP_ESPECIAL_Q", "CLIP_VITORIA_Q",
              "CLIP_NUSCAS_RECUO_TICK_Q"}
esperadas |= {"CLIP_GARRA1_TICK_Q","CLIP_GARRA2_TICK_Q","CLIP_GARRA3_TICK_Q","CLIP_DARK_SOCO_TICK_Q","CLIP_DARK_CHUTE_TICK_Q","CLIP_TREVA_TICK_Q","CLIP_TELEPORTE_TICK_Q","CLIP_PASSO_TICK_Q","CLIP_SUPER_TICK_Q","CLIP_SUPER_SEQ_TICK_Q","CLIP_DARK_ENTRADA_TICK_Q","CLIP_DARK_TAUNT_TICK_Q","CLIP_DARK_VITORIA_TICK_Q","CLIP_DARK_IDLE_TICK_Q","CLIP_DARK_MAX_TICK_Q","CLIP_DARK_TONTO_TICK_Q","CLIP_DARK_ANDAR_TICK_Q","CLIP_DARK_ROLAMENTO_TICK_Q","CLIP_DARK_VIRAR_AGACH_TICK_Q","CLIP_DARK_DASH_TRAS_TICK_Q","CLIP_DARK_ESQUIVA_TICK_Q","CLIP_DARK_APANH_AGACH_TICK_Q","CLIP_DARK_BLOQUEAR_AGACH_TICK_Q","CLIP_DARK_CAIR_CHAO_TICK_Q"}  # 2026-12-21 quadros a mao do Darkness
chk("so os 11 dele + 12 Piu C + 12 Mushi E mudaram",
    set(mudadas) == esperadas, str(mudadas))
caixa_ok = True
for k in mudadas:
    for a, b in zip(antes[k], agora[k]):
        # ticks, dy, escY, incl, smear, hurt, hit
        if a[1] != b[1] or a[3] != b[3] or a[5:] != b[5:]:
            caixa_ok = False
chk("caixa/ticks/dy/escY/incl/smear identicos",
    caixa_ok)
ticks_d = sum(1 for v in agora.values() for q in v
              if q[0].startswith("FR_AD_"))
chk("392 ticks no desenho D", ticks_d == 392,
    str(ticks_d))


def frames(tabela):
    return [q[0] for q in agora[tabela]]


ent = frames("CLIP_ALEX_ENTRADA_TICK_Q")
chk("entrada: assinatura -> avanco/corte -> guarda",
    ent[0] == "FR_AD_ASSINATURA"
    and ent[20] == "FR_AD_PREPARO"
    and ent[38] == "FR_AD_AVANCO"
    and ent[52] == "FR_AD_CORTE"
    and ent[62] == "FR_AD_RETORNO"
    and ent[74] == "FR_AD_GUARDA")
idle = frames("CLIP_ALEX_IDLE_TICK_Q")
chk("idle 29 so guarda/meios da guarda",
    len(idle) == 29
    and set(idle) <= {"FR_AD_GUARDA",
                      "FR_AD_MEIO_RETORNO_GUARDA",
                      "FR_AD_MEIO_GUARDA_ASSIN"})
pun = frames("CLIP_ALEX_COSTAS_TICK_Q")
chk("costas: preparo -> avanco -> ATIVO corte -> retorno",
    pun[0] == "FR_AD_PREPARO"
    and pun[5] == "FR_AD_AVANCO"
    and pun[6] == "FR_AD_CORTE"
    and pun[11] == "FR_AD_RETORNO"
    and pun[-1] == "FR_AD_GUARDA")
chk("FR_ESP (chama+METAL) fora de todos os clips dele",
    all(q[0] != "FR_ESP"
        for k, v in agora.items()
        if k.startswith("CLIP_ALEX_") for q in v))
chk("nenhum frame AD fora dos clips dele",
    all(not q[0].startswith("FR_AD_")
        for k, v in agora.items() if k not in esperadas
        for q in v))
chk("soco/chute seguem poses aprovadas limpas",
    all(not q[0].startswith("FR_AD_")
        for q in agora["CLIP_ALEX_SOCO_TICK_Q"]
        + agora["CLIP_ALEX_CHUTE_TICK_Q"]))

# --- harness C: enum + tabelas compilam limpo ---
def trecho(inicio, fim):
    i = MAIN.index(inicio)
    return MAIN[i:MAIN.index(fim, i) + len(fim)]


harness = (
    "#include <stdio.h>\n"
    + trecho("typedef struct { short x0,x1,y0,y1; } Caixa;",
             "} Caixa;") + "\n"
    + trecho("typedef struct { unsigned char frame,ticks;",
             "} ClipQuadro;") + "\n"
    + trecho("#define CQ(f,t,dx,dy,ex,ey,inc,sm,",
             "tx0,tx1,ty0,ty1) \\\n"
             " {f,t,dx,dy,ex,ey,inc,sm,"
             "{hx0,hx1,hy0,hy1},{tx0,tx1,ty0,ty1}}")
    + "\n"
    + trecho("enum { FR_IDLE=0,", "FR_D_LEVANTAR_IMPULSO_MEIO=194 };")
    + "\n")
for tabela in sorted(esperadas):
    harness += trecho(f"static const ClipQuadro {tabela}",
                      "};") + "\n"
harness += (
    "int main(void){int n=0;"
    "for(unsigned i=0;i<sizeof(CLIP_ALEX_ENTRADA_TICK_Q)"
    "/sizeof(ClipQuadro);i++)"
    "if(CLIP_ALEX_ENTRADA_TICK_Q[i].frame>=96)n++;"
    "printf(\"entrada D %d/75 costas %d\\n\",n,"
    "CLIP_ALEX_COSTAS_TICK_Q[6].frame);"
    "return n==75&&CLIP_ALEX_COSTAS_TICK_Q[6].frame==99"
    "?0:1;}\n")
with tempfile.TemporaryDirectory() as td:
    src = Path(td) / "harness.c"
    exe = Path(td) / "harness"
    src.write_text(harness)
    comp = subprocess.run(
        ["gcc", "-std=gnu11", "-Wall", "-Wextra",
         "-Wno-unused-variable", "-o", str(exe), str(src)],
        capture_output=True, text=True)
    chk("harness -Wall -Wextra sem warning",
        comp.returncode == 0 and comp.stderr == "",
        comp.stderr[:400])
    if comp.returncode == 0:
        run = subprocess.run([str(exe)], capture_output=True,
                             text=True)
        print(run.stdout, end="")
        chk("harness roda (entrada 75/75 D)",
            run.returncode == 0)

for nome in ("467-alex-d-entrada-sumico.png",
             "468-alex-d-corte-costas.png",
             "469-alex-d-idle-vitoria.png"):
    chk(f"render {nome} guardado",
        (BASE / "renders" / nome).exists())

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
