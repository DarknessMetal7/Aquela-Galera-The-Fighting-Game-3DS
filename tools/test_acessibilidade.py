#!/usr/bin/env python3
"""Teste focado 0.72.0 ACESSIBILIDADE (paridade Mobile
0.79.0 adaptada ao 3DS): pagina 3 das OPCOES, flashes
Normal/Reduzidos/Desligados, tremor Normal/Reduzido/
Desligado so no desenho, indicadores por forma
(triangulo J1/quadrado J2 + % de vida), alto contraste
do HUD, restaurar padrao e arquivo proprio RFAC1.

Espelha as formulas do main.c, simula o formato do
save (checksum FNV igual ao saveChecksum) e confere
na fonte todos os caminhos e os intocaveis."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []
total = 0

def chk(nome, cond):
    global total
    total += 1
    if not cond:
        falhas.append(nome)
        print("FALHA", nome)

# --- espelho das formulas do main.c ---
def alfa_flash(alfa, nivel):
    alfa = max(0, min(140, alfa))
    if nivel == 2:
        return 0
    if nivel == 1:
        return alfa * 35 // 100
    return alfa

def escala_tremor(nivel):
    return 0.0 if nivel == 2 else 0.35 if nivel == 1 else 1.0

def pisca(frame, div, nivel):
    return (frame // div) % 2 if nivel == 0 else 1

# flash: normal intacto, reduzido teto 49, desligado 0
for a in range(-50, 400):
    chk(f"alfa normal {a}", alfa_flash(a, 0) == max(0, min(140, a)))
    chk(f"alfa reduz {a}", alfa_flash(a, 1) <= 49)
    chk(f"alfa off {a}", alfa_flash(a, 2) == 0)
chk("KO 90 normal", alfa_flash(90, 0) == 90)
chk("KO 90 reduzido 31", alfa_flash(90, 1) == 31)
chk("teto reduzido 49", alfa_flash(999, 1) == 49)

# tremor: K.O. 6.5 -> 2.275 reduzido, 0 desligado
chk("tremor normal", escala_tremor(0) == 1.0)
chk("tremor reduzido", abs(6.5 * escala_tremor(1) - 2.275) < 1e-9)
chk("tremor desligado", escala_tremor(2) == 0.0)

# piscada: normal alterna, reduzido/off firme em 1
for div in (5, 6, 8):
    seq = [pisca(f, div, 0) for f in range(200)]
    chk(f"pisca normal div{div}", 0 in seq and 1 in seq)
    for nivel in (1, 2):
        chk(f"pisca firme div{div} n{nivel}",
            all(pisca(f, div, nivel) == 1 for f in range(200)))

# % de vida: arredonda igual ao (int)(frac*100+0.5)
for hp, mx in [(100, 100), (87, 100), (1, 3), (0, 130), (129, 130)]:
    pct = int(hp / mx * 100 + 0.5)
    chk(f"pct {hp}/{mx}", 0 <= pct <= 100)

# --- formato RFAC1 (checksum FNV-1a igual ao C) ---
def checksum(txt):
    h = 2166136261
    for b in txt.encode():
        h ^= b
        h = (h * 16777619) & 0xFFFFFFFF
    return h

def montar(v):
    corpo = f"RFAC1\nACESS {v[0]} {v[1]} {v[2]} {v[3]}\n"
    return corpo + f"CHK {checksum(corpo):08x}\n"

def ler(txt):
    if not txt.startswith("RFAC1\n"):
        return None
    linhas = txt.split("\n")
    if len(linhas) != 4 or linhas[3] != "":
        return None
    partes = linhas[1].split()
    if len(partes) != 5 or partes[0] != "ACESS":
        return None
    v = [int(x) for x in partes[1:]]
    if not (0 <= v[0] <= 2 and 0 <= v[1] <= 2
            and v[2] in (0, 1) and v[3] in (0, 1)):
        return None
    corpo = txt[:txt.rindex("CHK ")]
    if linhas[2] != f"CHK {checksum(corpo):08x}":
        return None
    return v

for v in [(0, 0, 1, 0), (2, 2, 0, 1), (1, 1, 1, 1), (2, 0, 0, 0)]:
    chk(f"RFAC1 ida/volta {v}", ler(montar(v)) == list(v))
chk("RFAC1 fora de faixa", ler(montar((3, 0, 1, 0))) is None)
chk("RFAC1 forma lixo", ler(montar((0, 0, 2, 0))) is None)
chk("RFAC1 checksum errado",
    ler(montar((0, 0, 1, 0)).replace("ACESS 0", "ACESS 1")) is None)
chk("RFAC1 lixo no fim", ler(montar((0, 0, 1, 0)) + "x") is None)
chk("RFAC1 magic errado",
    ler(montar((0, 0, 1, 0)).replace("RFAC1", "RFPT3")) is None)

# --- asserts na fonte ---
for trecho in [
    '#define VERSAO_JOGO "0.162.0"',
    "static int acessFlashes=0,acessTremor=0;",
    "static int acessForma=1,acessContraste=0;",
    "#define ACESS_PRIM_TETO 24",
    "if(acessFlashes==1)return alfa*35/100;",
    "return acessTremor==2?0.0f:acessTremor==1?0.35f:1.0f;",
    "return acessFlashes==0?((fr/div)%2):1;}",
    '#define ACESS_ARQ "sdmc:/real-fighters-acessibilidade.txt"',
    "lerAcessibilidadeArquivo(ACESS_ARQ,v)||",
    "lerAcessibilidadeArquivo(ACESS_BAK,v)",
    "carregarAcessibilidade(); /* 0.72.0 RFAC1 */",
    "float tremor=shake*escalaTremorAcess();",
    "alfaFlashAcess(impactoFlash)",
    "flash=(frame==l->flashFrame)&&acessFlashes<2;",
    "acessPisca(frame,6)?COR(255,90,60)",
    "acessPisca(frame,5)?COR(255,240,160)",
    "int pisca=acessPisca(frame,8);",
    'snprintf(pb,sizeof(pb),"%d%%",(int)(frac*100+0.5f));',
    "triM(x+16,y+12,x+28,y+28,x+4,y+28,COR(255,255,255));",
    "rectM(x+w-28,y+13,16,16,COR(255,255,255));",
    "paralelogramoM(x-7,y-7,w+14,h+14,incl,COR(255,255,255));",
    '"ACESSIBILIDADE · 3/3"',
    '"CONTROLES · 2/3":"JOGO · 1/3"',
    "optPagina=(optPagina+1)%3",
    "optPagina=(optPagina+2)%3",
    "int nOpt=optPagina==0?7:optPagina==1?10:5;",
    "acessFlashes=(acessFlashes+3+d)%3;",
    "acessTremor=(acessTremor+3+d)%3;",
    "acessForma=!acessForma;",
    "acessContraste=!acessContraste;",
    "acessTremor=0;acessForma=1;acessContraste=0;d=1;",
    "if(optPagina==2)salvarAcessibilidade();",
    "Opostas: vale a última · Terror é o palco do chefão",
    # saves antigos intactos
    '"RFPT3\\n"', '"RFSV1\\nRECORDE %d %d %d\\n"',
    # intocaveis
    "SystemMode: 64MB",
]:
    chk(f"fonte: {trecho[:48]}", trecho in main or trecho in rsf)

# shake/flash da simulacao e snapshot NAO mudam:
# so o desenho escala (PvP/replay sem campo novo)
chk("shake simulacao intacto", "shake=6.5f;impactoFlash=90;" in main)
chk("snapshot shake intacto",
    "put8((int)(shake*10));" in main)
chk("sem campo acess no snapshot",
    "acess" not in main.split("SNAP_TAM")[1][:400].lower()
    if "SNAP_TAM" in main else False)

# gfx.zip integro, nenhum PNG novo
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343", len(z.namelist()) == 1343)
    chk("gfx.zip sem erro", z.testzip() is None)

chk("README 0.72.0", "**0.72.0 (ACESSIBILIDADE" in readme)

print(f"{total - len(falhas)}/{total} checks OK")
raise SystemExit(1 if falhas else 0)
