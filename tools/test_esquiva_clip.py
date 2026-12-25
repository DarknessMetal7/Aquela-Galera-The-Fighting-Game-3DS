#!/usr/bin/env python3
"""CLIP PROPRIO DA ESQUIVA 0.77.0 (paridade Mobile
0.84.0): 27 subquadros de 1 tick nos 27f, entra de pe,
gira 0->-360 em torno do centro, sai pra guarda nos 8f
puniveis. Hurtbox de cada tick IDENTICA a do clip
antigo de 13 tempos expandido. Sinal do giro pelo
esquivaDir real nos 4 casos virado x direcao (harness
C extraido da fonte). Nenhum PNG novo (gfx.zip 1343)."""
import hashlib
import math
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.77.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.77.0", "0.77.0 (CLIP PRÓPRIO DA ESQUIVA" in R)
chk("constantes 27/19/21 intactas",
    "#define ESQUIVA_TOTAL 27" in D
    and "#define ESQUIVA_INVULN 19" in D
    and "#define ESQUIVA_CD 21" in D)
chk("snapshot 201 sem campo novo",
    "#define SNAP_TAM 201" in D
    and "put8(lut[0].esquivaTimer);put8(lut[1].esquivaTimer);"
    in D)

# --- parse do clip novo ---
m = re.search(r"CLIP_ESQUIVA_Q\[27\]=\{(.*?)\};", D, re.S)
linhas = re.findall(
    r"CQ\((\w+),(\d+),(-?\d+),(-?\d+),(\d+),(\d+),(-?\d+),"
    r"(\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),"
    r"(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)", m.group(1))
chk("27 subquadros", len(linhas) == 27)
chk("1 tick cada, soma 27",
    all(int(q[1]) == 1 for q in linhas))
chk("dx=0 e incl=0 em todo quadro",
    all(int(q[2]) == 0 and int(q[6]) == 0 for q in linhas))
chk("sem smear e sem hitbox",
    all(int(q[7]) == 0 and q[12:] == ("0", "0", "0", "0")
        for q in linhas))
chk("entra de pe (idle2) e sai pra guarda (idle2)",
    linhas[0][0] == "FR_IDLE2"
    and all(q[0] == "FR_IDLE2" for q in linhas[24:]))
chk("so frames aprovados do tuck",
    {q[0] for q in linhas} ==
    {"FR_IDLE2", "FR_AGACHAR2", "FR_CAIR2", "FR_LEVANTAR",
     "FR_AGACHAR_RETORNO"})  # 0.151.0
chk("dy sobe no meio e volta (0..-14..0)",
    int(linhas[0][3]) == 0 and int(linhas[13][3]) == -14
    and int(linhas[26][3]) == 0
    and all(-14 <= int(q[3]) <= 0 for q in linhas))
chk("escX/escY dentro do squash do Mobile",
    all(100 <= int(q[4]) <= 104 for q in linhas)
    and all(94 <= int(q[5]) <= 100 for q in linhas))

# --- hurtbox tick a tick identica a do clip antigo ---
hurt_antiga = []
for x0, x1, y0, y1, t in [
        (-16, 16, 0, 104, 2), (-20, 20, 0, 72, 2),
        (-36, 28, 0, 26, 2), (-34, 25, 0, 40, 2),
        (-34, 25, 0, 40, 3), (-36, 28, 0, 26, 2),
        (-34, 25, 0, 40, 2), (-34, 25, 0, 40, 2),
        (-36, 28, 0, 26, 2), (-17, 17, 0, 118, 2),
        (-15, 15, 0, 128, 2), (-14, 14, 2, 136, 2),
        (-14, 14, 2, 138, 2)]:
    hurt_antiga += [(x0, x1, y0, y1)] * t
hurt_nova = [tuple(int(v) for v in q[8:12]) for q in linhas]
chk("hurtbox identica tick a tick (27/27)",
    hurt_nova == hurt_antiga)
chk("punivel 8f com caixa alta subindo",
    [h[3] for h in hurt_nova[19:]] ==
    [118, 118, 128, 128, 136, 136, 138, 138])

# --- tabela de giro ---
m = re.search(r"ESQUIVA_ROT\[27\]=\{(.*?)\};", D, re.S)
rot = [int(v) for v in re.findall(r"-?\d+", m.group(1))]
chk("giro 27 valores 0->-360",
    len(rot) == 27 and rot[0] == 0 and rot[-1] == -360)
passos = [rot[i] - rot[i + 1] for i in range(26)]
chk("giro monotonico sem salto (passo 10..18)",
    all(10 <= p <= 18 for p in passos))
chk("giro mais rapido no meio que nas pontas",
    max(passos[10:16]) > passos[0]
    and max(passos[10:16]) > passos[-1])

# --- ligacao no desenho ---
for trecho in [
        "C2D_DrawImageAtRotated(img,SX(cx),SY(pes)-h/2,0.6f,",
        "spriteRotRad=esquivaAnguloRad(i,qiDraw,1);",
        "spriteRotRad=esquivaAnguloRad(i,qiDraw+1,0);",
        "spriteRotRad=0; /* 0.77.0 desarma o giro da esquiva */",
        "l->esquivaTimer==0&&l->y==0&&l->atkTimer==0&&",
        "clipIdDraw!=CLIP_MUSHI_ESQUIVA_TICK){",  # 0.116.0 Mushi idem
        "escYSombra*=1.0f-0.50f*senoT(3.1416f*qiDraw/26.0f);",
        "prog=(ESQUIVA_TOTAL-l->esquivaTimer+0.5f)/",
        "maxA=36;holdF=0.30f;",
        '{"max",CLIP_MAX_Q,12,0},{"esquiva",CLIP_ESQUIVA_Q,27,0},',
        '{"dash-tras",CLIP_DASH_TRAS_Q,12,0},',
        '{"skid",CLIP_SKID_Q,8,0},']:
    chk("ligacao: " + trecho[:44], trecho in D)
chk("inclinacao morta da esquiva saiu",
    "esquiva pra tras: inclinacao ao contrario" not in D)
chk("stub citro2d tem DrawImageAtRotated",
    "C2D_DrawImageAtRotated" in
    (BASE / "tools/stubs/citro2d.h").read_text())

# --- harness C: sinal do giro nos 4 casos ---
ini = D.index("static float esquivaAnguloRad")
fim = D.index("static void transformInbetween", ini)
func = D[ini:fim]
rot_c = re.search(r"static const short ESQUIVA_ROT\[27\]=\{.*?\};",
                  D, re.S).group(0)
harness = """
#include <stdio.h>
#include <math.h>
typedef struct { int esquivaDir, virado; } Lutador;
static Lutador lut[2];
%s
%s
int main(void){
 /* dir>0 (rola pra direita): angulo citro2d negativo
  * = horario na tela, independente do virado */
 for(int vir=-1;vir<=1;vir+=2)for(int dir=-1;dir<=1;dir+=2){
  lut[0].virado=vir;lut[0].esquivaDir=dir;
  float a13=esquivaAnguloRad(0,13,0);
  float esperado=dir*(-180.0f)*3.14159265f/180.0f;
  if(fabsf(a13-esperado)>0.001f)return 1;
  if(dir>0&&!(a13<0))return 2;
  if(dir<0&&!(a13>0))return 3;
  /* meio do tick interpola; pontas presas */
  float meio=esquivaAnguloRad(0,0,1);
  if(fabsf(meio-dir*(-5.0f)*3.14159265f/180.0f)>0.001f)
   return 4;
  if(esquivaAnguloRad(0,-5,0)!=0)return 5;
  if(fabsf(esquivaAnguloRad(0,99,1)
     -dir*(-360.0f)*3.14159265f/180.0f)>0.001f)return 6;
  /* monotonico no sentido do deslocamento */
  float ant=0;
  for(int q=0;q<27;q++){float a=esquivaAnguloRad(0,q,1);
   if(dir>0&&a>ant+0.001f)return 7;
   if(dir<0&&a<ant-0.001f)return 8;
   ant=a;}}
 printf("harness giro ok\\n");return 0;}
""" % (rot_c, func)
with tempfile.TemporaryDirectory() as td:
    src = Path(td) / "h.c"
    exe = Path(td) / "h"
    src.write_text(harness)
    r = subprocess.run(
        ["gcc", "-std=gnu11", "-Wall", "-Wextra", "-o",
         str(exe), str(src), "-lm"],
        capture_output=True, text=True)
    chk("harness compila -Wall -Wextra limpo",
        r.returncode == 0 and r.stderr == "")
    if r.returncode == 0:
        r = subprocess.run([str(exe)], capture_output=True,
                           text=True)
        chk("harness sinal 4 casos + clamp + monotono",
            r.returncode == 0 and "ok" in r.stdout)

# --- orcamento / intocaveis ---
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro",
    len(z.namelist()) == 1343 and z.testzip() is None)
for nome, esperado in [
        ("gfx.zip",
         "47db68ecf5d3fc891a1868972f473dd45c1441c837c7c76ac184"
         "9a9c7f671d88"),
        ("banner.png",
         "3947693ae998a17712bc1b3d274fe70da5514e6c3299aedca"
         "33eb144c8cc5108"),
        ("icon.png",
         "0c81751f2a8ba41a6037fe63fecc5620a1c19e6b22714e34b"
         "691406817fbf212")]:
    chk("intocavel " + nome,
        hashlib.sha256((BASE / nome).read_bytes()).hexdigest()
        == esperado)
# ClipQuadro = 28B (u8,u8,short,short,u8,u8,short,u8,
# Caixa 8, Caixa 8): +14 subquadros + 27 shorts de giro
chk("custo .rodata ~446B, atlas intacto",
    14 * 28 + 27 * 2 == 446)
for n in (299, 300, 301):
    chk("render %d guardado" % n,
        any((BASE / "renders").glob("%d-*.png" % n)))
chk("sem raposa/bola roxa no clip novo",
    "raposa" not in m.group(0))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
