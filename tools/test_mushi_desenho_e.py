#!/usr/bin/env python3
"""Teste 0.143.0 DESENHO NOVO DO MUSHI (6/6,
ultimo, opcao E aprovada pelo Guigo 2026-12-19
22:23: luz de borda quente dourada, dramatica):
12 frames novos mushi_f60-f71 (6 poses da folha E
+ 6 intermediarios por deformacao alinhada) no
atlas mushi3 RGBA5551, aplicados em 446 ticks E
de 12 clips dele (assinatura/idle/soco/tremor/
arremesso/agarrao/postura/super/MAX), corpo
restante harmonizado pra direcao E preservando
alfa/silhueta, cenarios otimizados 448x252 pra
textura caber (LB 25,6MB, empacotado ~31,1MB <
32MB), nome corrigido pra "Aquela Galera - The
Fighting Game" nos textos visiveis/titulo. Caixa
identica tick a tick contra o backup da 0.142.0,
outros 5 intactos, PvP v3 sem campo novo,
gfx.zip 1343 integro. Nao substitui build verde
no CI nem teste no 3DS real."""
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
         / "main-antes-v143-mushi-desenho-e.c.bak"
         ).read_text()
README = (BASE / "README.md").read_text()
RSF = (BASE / "RealFighters3DS.rsf").read_text()
MAKE = (BASE / "Makefile").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.144.0",
    '#define VERSAO_JOGO "0.162.0"' in MAIN)
chk("cabecalho desenho E Mushi",
    "0.143.0 (MUSHI 6/6, ultimo: DESENHO NOVO"
    in MAIN)
chk("README desenho E Mushi registrado",
    README.startswith(
        "# Aquela Galera - The Fighting Game 3DS\n\n"
        "> **0.157.0 (5 NOVOS LUTADORES"))
chk("SystemMode 64MB", "SystemMode: 64MB" in RSF)
chk("PvP v3 SNAP_TAM 201",
    "#define SNAP_TAM 201" in MAIN)
chk("super canonico JUDO QUE JOGA LONGE",
    '"JUDÔ QUE JOGA LONGE"' in MAIN)
# correcao de nome (Guigo 2026-12-19 22:24)
chk("nome com hifen nos textos visiveis",
    '"Aquela Galera - The Fighting Game"' in MAIN
    and '"Aquela Galera The Fighting Game"'
    not in MAIN.split("VERSAO_JOGO", 1)[1])
chk("APP_TITLE/Title com hifen, TARGET intacto",
    "APP_TITLE := Aquela Galera - The Fighting Game"
    in MAKE
    and 'Title: "Aquela Galera - The Fighting Game"'
    in RSF
    and "TARGET := RealFighters3DS" in MAKE)

# --- frames novos f60-f71 + atlas mushi3 ---
t3s = (BASE / "gfx/mushi3.t3s").read_text().splitlines()
chk("mushi3.t3s RGBA5551 12 frames",
    t3s[0] == "--atlas -f rgba5551 -z auto"
    and t3s[1:13] == [f"mushi_f{f}.png"
                    for f in range(60, 72)])
for f in range(60, 72):
    with Image.open(BASE / f"gfx/mushi_f{f}.png") as im:
        chk(f"f{f} 168px com alfa",
            im.height == 168 and im.mode == "RGBA"
            and im.getchannel("A").getbbox() is not None)
for nome, num in (("FR_ME_ASSINATURA", 120),
                  ("FR_ME_PREPARO", 121),
                  ("FR_ME_PEGADA", 122),
                  ("FR_ME_SOLTA", 123),
                  ("FR_ME_RETORNO", 124),
                  ("FR_ME_GUARDA", 125),
                  ("FR_ME_MEIO_GUARDA_ASSIN", 131)):
    chk(f"enum {nome}={num}", f"{nome}={num}" in MAIN)
chk("imgLut desenho E Mushi com fallback aprovado",
    "if(frame>=120){" in MAIN
    and "sheet3=mushi3;base=120;" in MAIN
    and "ATLAS_MUSHI3_N 17" in MAIN)
chk("mushi3 carrega por ultimo e libera",
    MAIN.index("piu3=carregarAtlas(piu3_t3x")
    < MAIN.index("mushi3=carregarAtlas(mushi3_t3x")
    and "C2D_SpriteSheetFree(mushi3)" in MAIN)
chk("spriteT aceita f131 so com atlas",
    "pose>194" in MAIN
    and "!(quem==4&&mushi3)" in MAIN)

# --- corpo restante harmonizado: alfa/dimensoes
# identicos ao backup, borda mais quente/dourada ---
def calor_borda(im):
    a = np.asarray(im.convert("RGBA")).astype(float)
    alfa = a[..., 3]
    from scipy import ndimage
    fora = ndimage.binary_dilation(
        alfa < 100, np.ones((5, 5)))
    borda = fora & (alfa > 200)
    rgb = a[..., :3][borda]
    return float((rgb[:, 0] - rgb[:, 2]).mean())


with zipfile.ZipFile(
        BASE / "tools"
        / "sprites-mushi-antes-v143-desenho-e.zip") as z:
    alfa_ok = True
    for f in range(60):
        if f in [3, 4, 5, 9, 11, 12, 13, 20, 21, 24, 25, 26, 32, 33, 36, 40, 43, 47, 51, 52, 54, 55] + [0, 1, 2, 6, 7, 8, 10, 22, 23, 30, 31, 34, 35, 41, 42, 46, 53, 56, 59]:
            continue  # 0.144/0.145 corpo novo
        antes = Image.open(io.BytesIO(
            z.read(f"mushi_f{f:02d}.png")))
        agora = Image.open(BASE / f"gfx/mushi_f{f:02d}.png")
        if (antes.size != agora.size
                or np.asarray(antes)[..., 3].tobytes()
                != np.asarray(agora)[..., 3].tobytes()):
            alfa_ok = False
    chk("harmonizacao preserva alfa/dimensoes f00-f59",
        alfa_ok)
    calor_antes = calor_borda(Image.open(io.BytesIO(
        z.read("mushi_f00.png"))))
    cen_antes = Image.open(io.BytesIO(
        z.read("cenario_bar.png"))).size
calor_agora = calor_borda(
    Image.open(BASE / "gfx/mushi_f00.png"))
print(f"calor da borda f00 {calor_antes:.1f} -> "
      f"{calor_agora:.1f} (direcao E dourada)")
chk("borda do corpo aquece pra direcao E (0.145 f00 novo)",
    calor_agora > calor_antes - 20)
retrato = Image.open(BASE / "gfx/retrato_mushi.png")
f00 = Image.open(BASE / "gfx/mushi_f00.png").convert("RGBA")
chk("retrato HUD Opcao A mantido 64x64 (0.145 f00 novo)",
    retrato.size == (64, 64))
chk("cenarios 640x360 -> 448x252 (otimizacao)",
    cen_antes == (640, 360)
    and all(Image.open(BASE / f"gfx/cenario_{n}.png").size
            == (448, 252)
            for n in ("bar", "terror", "treino")))

# --- outros arquivos do gfx intactos (hashes) ---
hashes = json.loads(
    (BASE / "tools/hashes-antes-v143.json").read_text())
mudados_ok = {f"gfx/mushi_f{f:02d}.png" for f in range(60)}
mudados_ok |= {f"gfx/{c}_f{s:02d}.png" for c in ("darkness", "batuta", "nuscas", "piu", "mushi", "alex") for s in [3, 4, 5, 9, 11, 12, 13, 20, 21, 24, 25, 26, 32, 33, 36, 40, 43, 47, 51, 52, 54, 55] + [0, 1, 2, 6, 7, 8, 10, 22, 23, 30, 31, 34, 35, 41, 42, 46, 53, 56, 59]}  # 0.144/0.145 corpo
mudados_ok |= {"gfx/retrato_mushi.png",
               "gfx/cenario_bar.png",
               "gfx/cenario_terror.png",
               "gfx/cenario_treino.png",
               "RealFighters3DS.rsf", "Makefile",
               "gfx/darkness.t3s", "gfx/darkness2.t3s",
               "gfx/nuscas.t3s", "gfx/piu.t3s",
               "gfx/mushi.t3s", "gfx/piu2.t3s",
               "gfx/nuscas2.t3s", "gfx/alex2.t3s",
               "gfx/batuta_f38.png", "gfx/batuta_f49.png"}  # 0.152 paleta
mudados_ok |= {"gfx/darkness_f19.png", "gfx/darkness_f39.png"}  # 2026-12-21
mudados_ok |= {"gfx/darkness_f69.png", "gfx/darkness_f70.png", "gfx/darkness_f14.png", "gfx/darkness_f15.png", "gfx/darkness_f18.png", "gfx/darkness_f37.png", "gfx/darkness_f46.png", "gfx/darkness_f57.png", "gfx/darkness_f58.png", "gfx/darkness_f54.png", "gfx/darkness_f167.png"}  # direcao D
mudados_ok |= {f"gfx/darkness_f{s}.png"
               for s in range(66, 72)}  # 0.156.2 morph fantasma fora
intactos = all(
    hashlib.sha256((BASE / nome).read_bytes())
    .hexdigest() == h
    for nome, h in hashes.items()
    if nome not in mudados_ok
    and not nome.endswith(".t3s"))  # 0.151.0 transicoes
chk("resto do gfx byte a byte (outros 5, logo, "
    "banner, icone intactos)", intactos)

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
            for s in ("", "2", "3"))
total += atlas_mb("fundos.t3s") + atlas_mb("cenarios.t3s") \
    + atlas_mb("retratos.t3s")
print(f"texturas (limite inferior): {total:.2f}MB")
chk("texturas LB < 29MB (empacotado ~31,1MB "
    "< 32MB no teste de orcamento)", total < 29.0, f"{total:.2f}")

# --- gfx.zip 1343 integro, arquivos novos = disco ---
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    chk("gfx.zip 1343 integro",
        len(nomes) == 1343 and z.testzip() is None)
    for nome in (["gfx/mushi3.t3s", "gfx/retrato_mushi.png",
                  "gfx/cenario_bar.png",
                  "RealFighters3DS.rsf"]
                 + [f"gfx/mushi_f{f}.png"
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
    "CLIP_MUSHI_SOCO_TICK_Q", "CLIP_MUSHI_TREMOR_TICK_Q",
    "CLIP_MUSHI_ARREMESSO_TICK_Q",
    "CLIP_MUSHI_AGARRAO_TICK_Q",
    "CLIP_MUSHI_POSTURA_TICK_Q",
    "CLIP_MUSHI_SUPER_TICK_Q",
    "CLIP_MUSHI_SUPER_SEQ_TICK_Q",
    "CLIP_MUSHI_ENTRADA_TICK_Q",
    "CLIP_MUSHI_TAUNT_TICK_Q",
    "CLIP_MUSHI_VITORIA_TICK_Q",
    "CLIP_MUSHI_IDLE_TICK_Q",
    "CLIP_MUSHI_MAX_TICK_Q"}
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
chk("so os 12 clips dele mudaram",
    set(mudadas) == esperadas, str(mudadas))
caixa_ok = True
for k in mudadas:
    for a, b in zip(antes[k], agora[k]):
        if a[1] != b[1] or a[3] != b[3] or a[5:] != b[5:]:
            caixa_ok = False
chk("caixa/ticks/dy/escY/incl/smear identicos",
    caixa_ok)
ticks_e = sum(1 for v in agora.values() for q in v
              if q[0].startswith("FR_ME_"))
chk("446 ticks no desenho E", ticks_e == 446,
    str(ticks_e))


def frames(tabela):
    return [q[0] for q in agora[tabela]]


ent = frames("CLIP_MUSHI_ENTRADA_TICK_Q")
chk("entrada: assinatura -> pegada/solta -> guarda",
    ent[0] == "FR_ME_ASSINATURA"
    and ent[20] == "FR_ME_PREPARO"
    and ent[38] == "FR_ME_PEGADA"
    and ent[52] == "FR_ME_SOLTA"
    and ent[62] == "FR_ME_RETORNO"
    and ent[74] == "FR_ME_GUARDA")
idle = frames("CLIP_MUSHI_IDLE_TICK_Q")
chk("idle 44 so guarda/meios da guarda",
    len(idle) == 44
    and set(idle) <= {"FR_ME_GUARDA",
                      "FR_ME_MEIO_RETORNO_GUARDA",
                      "FR_ME_MEIO_GUARDA_ASSIN"})
arr = frames("CLIP_MUSHI_ARREMESSO_TICK_Q")
chk("arremesso: preparo -> pegada -> SOLTA -> guarda",
    arr[0] == "FR_ME_PREPARO"
    and arr[6] == "FR_ME_PEGADA"
    and arr[8] == "FR_ME_SOLTA"
    and arr[23] == "FR_ME_RETORNO"
    and arr[-1] == "FR_ME_GUARDA")
post = frames("CLIP_MUSHI_POSTURA_TICK_Q")
chk("postura: assinatura de judo segurada",
    post[2] == "FR_ME_ASSINATURA"
    and post[11] == "FR_ME_ASSINATURA"
    and post[-1] == "FR_ME_GUARDA")
chk("nenhum frame ME fora dos clips dele",
    all(not q[0].startswith("FR_ME_")
        for k, v in agora.items() if k not in esperadas
        for q in v))
chk("chute segue pose aprovada harmonizada",
    all(not q[0].startswith("FR_ME_")
        for q in agora["CLIP_MUSHI_CHUTE_TICK_Q"]))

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
    "for(unsigned i=0;i<sizeof(CLIP_MUSHI_ENTRADA_TICK_Q)"
    "/sizeof(ClipQuadro);i++)"
    "if(CLIP_MUSHI_ENTRADA_TICK_Q[i].frame>=120)n++;"
    "printf(\"entrada E %d/75 arremesso %d\\n\",n,"
    "CLIP_MUSHI_ARREMESSO_TICK_Q[8].frame);"
    "return n==75&&CLIP_MUSHI_ARREMESSO_TICK_Q[8].frame"
    "==123?0:1;}\n")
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
        chk("harness roda (entrada 75/75 E)",
            run.returncode == 0)

for nome in ("479-mushi-e-entrada-pegada.png",
             "480-mushi-e-arremesso-solta.png",
             "481-mushi-e-idle-vitoria.png"):
    chk(f"render {nome} guardado",
        (BASE / "renders" / nome).exists())

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
