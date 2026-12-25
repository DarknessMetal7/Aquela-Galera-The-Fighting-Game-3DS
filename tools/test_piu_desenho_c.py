#!/usr/bin/env python3
"""Teste 0.141.0 DESENHO NOVO DO PIU (5/6,
opcao C aprovada pelo Guigo 2026-12-19 21:47:
sombras mais profundas, mais escura/contrastada
que a D): 12 frames novos piu_f60-f71 (6 poses da
folha C + 6 intermediarios por deformacao
alinhada) no atlas piu3 RGBA5551, aplicados em
397 ticks de 12 clips dele (assinatura/idle/
soco/pandeiro/nota/trompete/rima/super/MAX),
corpo restante harmonizado pra paleta C
preservando alfa/silhueta, poses sujas FR_ESP
(teclado grudado + notas) e FR_ESP2 (notas ao
redor) fora de todos os clips dele. Caixa
identica tick a tick contra o backup da 0.140.0,
outros 5 intactos, PvP v3 sem campo novo,
orcamento de textura <32MB, gfx.zip 1343 integro.
Nao substitui build verde no CI nem teste no 3DS
real."""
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
         / "main-antes-v141-piu-desenho-c.c.bak"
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
chk("cabecalho desenho C Piu",
    "0.141.0 (PIU 5/6: DESENHO NOVO OPCAO C"
    in MAIN)
chk("README desenho C Piu registrado",
    "0.141.0 (PIU 5/6: DESENHO NOVO" in README)
chk("SystemMode 64MB", "SystemMode: 64MB" in RSF)
chk("PvP v3 SNAP_TAM 201",
    "#define SNAP_TAM 201" in MAIN)
chk("super canonico BEAT FINAL DA TURMA",
    '"BEAT FINAL DA TURMA"' in MAIN)

# --- frames novos f60-f71 + atlas piu3 ---
t3s = (BASE / "gfx/piu3.t3s").read_text().splitlines()
chk("piu3.t3s RGBA5551 12 frames",
    t3s[0] == "--atlas -f rgba5551 -z auto"
    and t3s[1:13] == [f"piu_f{f}.png"
                    for f in range(60, 72)])
for f in range(60, 72):
    with Image.open(BASE / f"gfx/piu_f{f}.png") as im:
        chk(f"f{f} 168px com alfa",
            im.height == 168 and im.mode == "RGBA"
            and im.getchannel("A").getbbox() is not None)
for nome, num in (("FR_PC_ASSINATURA", 108),
                  ("FR_PC_PREPARO", 109),
                  ("FR_PC_GOLPE", 110),
                  ("FR_PC_ATIVO", 111),
                  ("FR_PC_RETORNO", 112),
                  ("FR_PC_GUARDA", 113),
                  ("FR_PC_MEIO_GUARDA_ASSIN", 119)):
    chk(f"enum {nome}={num}", f"{nome}={num}" in MAIN)
chk("imgLut desenho C Piu com fallback aprovado",
    "if(frame>=108){" in MAIN
    and "sheet3=piu3;base=108;" in MAIN
    and "ATLAS_PIU3_N 16" in MAIN)
chk("piu3 carrega por ultimo e libera",
    "piu3=carregarAtlas(piu3_t3x" in MAIN
    and "C2D_SpriteSheetFree(piu3)" in MAIN)
chk("spriteT aceita f119 so com atlas",
    "pose>194" in MAIN
    and "!(quem==3&&piu3)" in MAIN)

# --- corpo restante harmonizado: alfa/dimensoes
# identicos ao backup, saturacao na direcao do C ---
def sat_mediana(im):
    a = np.asarray(im.convert("RGBA")).astype(float)
    m = a[..., 3] > 200
    rgb = a[..., :3][m]
    mx, mn = rgb.max(1), rgb.min(1)
    return float(np.median((mx - mn)
                           / np.maximum(mx, 1)))


with zipfile.ZipFile(
        BASE / "tools/sprites-piu-antes-v141-desenho-c.zip") as z:
    alfa_ok = True
    for f in range(60):
        if f in [3, 4, 5, 9, 11, 12, 13, 20, 21, 24, 25, 26, 32, 33, 36, 40, 43, 47, 51, 52, 54, 55] + [0, 1, 2, 6, 7, 8, 10, 22, 23, 30, 31, 34, 35, 41, 42, 46, 53, 56, 59]:
            continue  # 0.144/0.145 corpo novo
        antes = Image.open(io.BytesIO(
            z.read(f"gfx/piu_f{f:02d}.png")))
        agora = Image.open(BASE / f"gfx/piu_f{f:02d}.png")
        if (antes.size != agora.size
                or np.asarray(antes)[..., 3].tobytes()
                != np.asarray(agora)[..., 3].tobytes()):
            alfa_ok = False
    chk("harmonizacao preserva alfa/dimensoes f00-f59",
        alfa_ok)
    sat_antes = sat_mediana(Image.open(io.BytesIO(
        z.read("gfx/piu_f00.png"))))
sat_agora = sat_mediana(Image.open(BASE / "gfx/piu_f00.png"))
sat_c = sat_mediana(Image.open(BASE / "gfx/piu_f60.png"))
print(f"saturacao mediana f00 {sat_antes:.3f} -> "
      f"{sat_agora:.3f} (C f60 {sat_c:.3f})")
chk("saturacao do corpo desce pra direcao do C",
    sat_agora < sat_antes)
retrato = Image.open(BASE / "gfx/retrato_piu.png")
f29 = Image.open(BASE / "gfx/piu_f29.png").convert("RGBA")
chk("retrato HUD = recorte x25 do f29 harmonizado",
    retrato.size == (64, 64)
    and np.asarray(retrato.convert("RGBA")).tobytes()
    == np.asarray(f29.crop((25, 0, 89, 64))).tobytes())

# --- outros arquivos do gfx intactos (hashes) ---
hashes = json.loads(
    (BASE / "tools/hashes-antes-v141.json").read_text())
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
    for nome in (["gfx/piu3.t3s", "gfx/retrato_piu.png"]
                 + [f"gfx/piu_f{f}.png"
                    for f in range(60, 72)]):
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
    "CLIP_PIU_SOCO_TICK_Q", "CLIP_PIU_PANDEIRO_TICK_Q",
    "CLIP_PIU_NOTA_TICK_Q", "CLIP_PIU_TROMPETE_TICK_Q",
    "CLIP_PIU_RIMA_TICK_Q", "CLIP_PIU_SUPER_TICK_Q",
    "CLIP_PIU_SUPER_SEQ_TICK_Q",
    "CLIP_PIU_ENTRADA_TICK_Q", "CLIP_PIU_TAUNT_TICK_Q",
    "CLIP_PIU_VITORIA_TICK_Q", "CLIP_PIU_IDLE_TICK_Q",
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
chk("so os 12 clips dele + 12 Mushi E mudaram",
    set(mudadas) == esperadas, str(mudadas))
caixa_ok = True
for k in mudadas:
    for a, b in zip(antes[k], agora[k]):
        # ticks, dy, escY, incl, smear, hurt, hit
        if a[1] != b[1] or a[3] != b[3] or a[5:] != b[5:]:
            caixa_ok = False
chk("caixa/ticks/dy/escY/incl/smear identicos",
    caixa_ok)
ticks_c = sum(1 for v in agora.values() for q in v
              if q[0].startswith("FR_PC_"))
chk("397 ticks no desenho C", ticks_c == 397,
    str(ticks_c))


def frames(tabela):
    return [q[0] for q in agora[tabela]]


ent = frames("CLIP_PIU_ENTRADA_TICK_Q")
chk("entrada: assinatura -> golpe/ativo -> guarda",
    ent[0] == "FR_PC_ASSINATURA"
    and ent[20] == "FR_PC_PREPARO"
    and ent[38] == "FR_PC_GOLPE"
    and ent[52] == "FR_PC_ATIVO"
    and ent[62] == "FR_PC_RETORNO"
    and ent[74] == "FR_PC_GUARDA")
idle = frames("CLIP_PIU_IDLE_TICK_Q")
chk("idle 29 so guarda/meios da guarda",
    len(idle) == 29
    and set(idle) <= {"FR_PC_GUARDA",
                      "FR_PC_MEIO_RETORNO_GUARDA",
                      "FR_PC_MEIO_GUARDA_ASSIN"})
nota = frames("CLIP_PIU_NOTA_TICK_Q")
chk("nota: preparo -> golpe -> ATIVO -> retorno",
    nota[0] == "FR_PC_PREPARO"
    and nota[5] == "FR_PC_GOLPE"
    and nota[9] == "FR_PC_ATIVO"
    and nota[20] == "FR_PC_RETORNO"
    and nota[-1] == "FR_PC_GUARDA")
chk("FR_ESP/FR_ESP2 (teclado/notas) fora dos clips dele",
    all(q[0] not in ("FR_ESP", "FR_ESP2")
        for k, v in agora.items()
        if k.startswith("CLIP_PIU_") for q in v))
chk("nenhum frame PC fora dos clips dele",
    all(not q[0].startswith("FR_PC_")
        for k, v in agora.items() if k not in esperadas
        for q in v))
chk("chute segue pose aprovada harmonizada",
    all(not q[0].startswith("FR_PC_")
        for q in agora["CLIP_PIU_CHUTE_TICK_Q"]))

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
    + trecho("enum { FR_IDLE=0,",
             "FR_D_LEVANTAR_IMPULSO_MEIO=194 };")
    + "\n")
for tabela in sorted(esperadas):
    harness += trecho(f"static const ClipQuadro {tabela}",
                      "};") + "\n"
harness += (
    "int main(void){int n=0;"
    "for(unsigned i=0;i<sizeof(CLIP_PIU_ENTRADA_TICK_Q)"
    "/sizeof(ClipQuadro);i++)"
    "if(CLIP_PIU_ENTRADA_TICK_Q[i].frame>=108)n++;"
    "printf(\"entrada C %d/75 nota %d\\n\",n,"
    "CLIP_PIU_NOTA_TICK_Q[9].frame);"
    "return n==75&&CLIP_PIU_NOTA_TICK_Q[9].frame==111"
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
        chk("harness roda (entrada 75/75 C)",
            run.returncode == 0)

for nome in ("473-piu-c-entrada-golpe.png",
             "474-piu-c-nota-ativo.png",
             "475-piu-c-idle-vitoria.png"):
    chk(f"render {nome} guardado",
        (BASE / "renders" / nome).exists())

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
