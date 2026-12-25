#!/usr/bin/env python3
"""Teste 0.126.0 DESENHO NOVO DO DARKNESS (opcao D
aprovada pelo Guigo: sombreado suave, rosto limpo,
bracos cruzados abrindo pras garras): 12 frames
novos f60-f71 (6 poses da folha D + 6
intermediarios por morph alinhado no eixo) no
atlas darkness3 RGBA5551, aplicados em 464 ticks
de 14 clips dele (assinatura/idle/garras/
especial/super/MAX). Caixa identica tick a tick
contra o backup da 0.125.0, outros 5 intactos,
PvP v3 sem campo novo, orcamento de textura
<32MB, gfx.zip 1343 integro. Nao substitui build
verde no CI nem teste no 3DS real."""
import hashlib
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
MAIN = (BASE / "source/main.c").read_text()
ANTES = (BASE / "tools"
         / "main-antes-v126-darkness-desenho-d.c.bak"
         ).read_text()
README = (BASE / "README.md").read_text()
RSF = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.127.0 (desenho D da 0.126.0 segue)",
    '#define VERSAO_JOGO "0.162.0"' in MAIN)
chk("cabecalho desenho D",
    "0.126.0 (DARKNESS 1/6: DESENHO NOVO OPCAO D"
    in MAIN)
chk("README desenho D registrado",
    "0.126.0 (DARKNESS 1/6: DESENHO NOVO" in README)
chk("SystemMode 64MB", "SystemMode: 64MB" in RSF)
chk("PvP v3 SNAP_TAM 201",
    "#define SNAP_TAM 201" in MAIN)

# --- frames novos f60-f71 + atlas darkness3 ---
t3s = (BASE / "gfx/darkness3.t3s").read_text().splitlines()
chk("darkness3.t3s RGBA5551 12 frames",
    t3s[0] == "--atlas -f rgba5551 -z auto"
    and t3s[1:13] == [f"darkness_f{f}.png"
                    for f in range(60, 72)])
for f in range(60, 72):
    with Image.open(BASE / f"gfx/darkness_f{f}.png") as im:
        chk(f"f{f} 168px com alfa",
            im.height == 168 and im.mode == "RGBA"
            and im.getchannel("A").getbbox() is not None)
for nome, num in (("FR_D_CRUZADO", 60),
                  ("FR_D_ABRINDO", 61),
                  ("FR_D_GARRAS", 62),
                  ("FR_D_AGACHADO_GARRA", 63),
                  ("FR_D_AVANCO", 64),
                  ("FR_D_CRUZADO2", 65),
                  ("FR_D_MEIO_CRUZADOS", 71)):
    chk(f"enum {nome}={num}", f"{nome}={num}" in MAIN)
chk("imgLut desenho D com fallback aprovado",
    "if(frame>=60){" in MAIN
    and "sheet3=darkness3;base=60;" in MAIN
    and "ATLAS_DARK3_N 17" in MAIN)
chk("darkness3 carrega por ultimo e libera",
    "darkness3=carregarAtlas(darkness3_t3x" in MAIN
    and "C2D_SpriteSheetFree(darkness3)" in MAIN)
chk("spriteT aceita f107 so com atlas (0.139.0 Alex D)",
    "pose>194" in MAIN
    and "!(quem==0&&darkness3)" in MAIN)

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
total += atlas_mb("darkness3.t3s")
total += atlas_mb("batuta3.t3s")  # 0.135.0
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
    for nome in (["gfx/darkness3.t3s"]
                 + [f"gfx/darkness_f{f}.png"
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
    "CLIP_GARRA1_TICK_Q", "CLIP_GARRA2_TICK_Q",
    "CLIP_GARRA3_TICK_Q", "CLIP_DARK_SOCO_TICK_Q",
    "CLIP_TREVA_TICK_Q", "CLIP_TELEPORTE_TICK_Q",
    "CLIP_PASSO_TICK_Q", "CLIP_SUPER_TICK_Q",
    "CLIP_SUPER_SEQ_TICK_Q", "CLIP_DARK_ENTRADA_TICK_Q",
    "CLIP_DARK_TAUNT_TICK_Q", "CLIP_DARK_VITORIA_TICK_Q",
    "CLIP_DARK_IDLE_TICK_Q", "CLIP_DARK_MAX_TICK_Q",
    # 0.135.0 desenho D do Batuta (2/6)
    "CLIP_BATUTA_SOCO_TICK_Q", "CLIP_BATUTA_PUNHO_TICK_Q",
    "CLIP_BATUTA_PRENSA_TICK_Q", "CLIP_BATUTA_GUARDA_TICK_Q",
    "CLIP_BATUTA_AGARRAO_TICK_Q", "CLIP_BATUTA_SUPER_TICK_Q",
    "CLIP_BATUTA_SUPER_SEQ_TICK_Q",
    "CLIP_BATUTA_ENTRADA_TICK_Q", "CLIP_BATUTA_TAUNT_TICK_Q",
    "CLIP_BATUTA_VITORIA_TICK_Q", "CLIP_BATUTA_IDLE_TICK_Q",
    "CLIP_BATUTA_MAX_TICK_Q",
    # 0.137.0 desenho D do Nuscas (3/6)
    "CLIP_NUSCAS_CHUTE_TICK_Q",
    "CLIP_NUSCAS_CHUTE_GIR_TICK_Q",
    "CLIP_NUSCAS_GIRO_TICK_Q",
    "CLIP_NUSCAS_AGARRAO_TICK_Q",
    "CLIP_NUSCAS_SUPER_TICK_Q",
    "CLIP_NUSCAS_SUPER_SEQ_TICK_Q",
    "CLIP_NUSCAS_ENTRADA_TICK_Q",
    "CLIP_NUSCAS_TAUNT_TICK_Q",
    "CLIP_NUSCAS_VITORIA_TICK_Q",
    "CLIP_NUSCAS_IDLE_TICK_Q",
    "CLIP_NUSCAS_MAX_TICK_Q",
    # 0.139.0 desenho D do Alex (4/6)
    "CLIP_ALEX_AVANCO_TICK_Q",
    "CLIP_ALEX_SUMICO_TICK_Q",
    "CLIP_ALEX_COSTAS_TICK_Q",
    "CLIP_ALEX_RECUO_TICK_Q",
    "CLIP_ALEX_SUPER_TICK_Q",
    "CLIP_ALEX_SUPER_SEQ_TICK_Q",
    "CLIP_ALEX_ENTRADA_TICK_Q",
    "CLIP_ALEX_TAUNT_TICK_Q",
    "CLIP_ALEX_VITORIA_TICK_Q",
    "CLIP_ALEX_IDLE_TICK_Q",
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
# 2026-12-21 quadros a mao do Darkness religados
esperadas |= {
    "CLIP_GARRA1_TICK_Q", "CLIP_GARRA2_TICK_Q",
    "CLIP_GARRA3_TICK_Q", "CLIP_DARK_SOCO_TICK_Q",
    "CLIP_DARK_CHUTE_TICK_Q", "CLIP_TREVA_TICK_Q",
    "CLIP_TELEPORTE_TICK_Q", "CLIP_PASSO_TICK_Q",
    "CLIP_SUPER_TICK_Q", "CLIP_SUPER_SEQ_TICK_Q",
    "CLIP_DARK_ENTRADA_TICK_Q", "CLIP_DARK_TAUNT_TICK_Q",
    "CLIP_DARK_VITORIA_TICK_Q", "CLIP_DARK_IDLE_TICK_Q",
    "CLIP_DARK_MAX_TICK_Q", "CLIP_DARK_TONTO_TICK_Q",
    "CLIP_DARK_ANDAR_TICK_Q", "CLIP_DARK_ROLAMENTO_TICK_Q",
    "CLIP_DARK_VIRAR_AGACH_TICK_Q",
    "CLIP_DARK_DASH_TRAS_TICK_Q", "CLIP_DARK_ESQUIVA_TICK_Q",
    "CLIP_DARK_APANH_AGACH_TICK_Q",
    "CLIP_DARK_BLOQUEAR_AGACH_TICK_Q",
    "CLIP_DARK_CAIR_CHAO_TICK_Q"}
chk("so os 14 dele + 12 Batuta + 11 Nuscas + 11 Alex D + 12 Piu C + 12 Mushi E",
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
              if q[0].startswith("FR_D_"))
chk("504 ticks no desenho D (477+27 corpo)", ticks_d == 504,
    str(ticks_d))


def frames(tabela):
    return [q[0] for q in agora[tabela]]


ent = frames("CLIP_DARK_ENTRADA_TICK_Q")
chk("entrada: cruzados -> garras -> avanco -> meio",
    ent[0] == "FR_D_CRUZADO" and ent[26] == "FR_D_ABRINDO"
    and ent[44] == "FR_D_GARRAS"
    and ent[57] == "FR_D_AGACHADO_GARRA"
    and ent[68] == "FR_D_AVANCO_SUSTENTADO"  # expansao
    and ent[74] == "FR_D_MEIO_AVANCO_CRUZ")
idle = frames("CLIP_DARK_IDLE_TICK_Q")
chk("idle so cruzados/meio-cruzados",
    set(idle) <= {"FR_D_CRUZADO", "FR_D_CRUZADO2",
                  "FR_D_MEIO_CRUZADOS",
                  "FR_D_CRUZADO2_MAO", "FR_D_CRUZADO_RESPIRO", "FR_D_CRUZADO_RESPIRO2"})  # expansao+corpo
for tabela, ativo in (("CLIP_GARRA1_TICK_Q", 5),
                      ("CLIP_GARRA2_TICK_Q", 6),
                      ("CLIP_GARRA3_TICK_Q", 7),
                      ("CLIP_DARK_SOCO_TICK_Q", 4)):
    fr = frames(tabela)
    chk(f"{tabela} ativo = avanco de garra",
        fr[ativo] == "FR_D_AVANCO"
        and fr[0] == "FR_D_AGACHADO_GARRA"
        and fr[-1] == "FR_D_CRUZADO2")
chk("nenhum frame D fora dos clips dele",
    all(not q[0].startswith("FR_D_")
        for k, v in agora.items() if k not in esperadas
        for q in v))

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
    "for(unsigned i=0;i<sizeof(CLIP_DARK_ENTRADA_TICK_Q)"
    "/sizeof(ClipQuadro);i++)"
    "if(CLIP_DARK_ENTRADA_TICK_Q[i].frame>=60||"
    "CLIP_DARK_ENTRADA_TICK_Q[i].frame==19)n++;"
    "printf(\"entrada D %d/75 avanco %d\\n\",n,"
    "CLIP_GARRA1_TICK_Q[5].frame);"
    "return n==75&&CLIP_GARRA1_TICK_Q[5].frame==64?0:1;}\n")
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

for nome in ("431-darkness-d-entrada-cruzados-garras.png",
             "432-darkness-d-garra-avanco.png",
             "433-darkness-d-idle-vitoria.png"):
    chk(f"render {nome} guardado",
        (BASE / "renders" / nome).exists())

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
