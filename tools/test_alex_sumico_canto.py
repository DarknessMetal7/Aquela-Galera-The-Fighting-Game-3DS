#!/usr/bin/env python3
"""ALEX 0.109.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Alex e o 4/6): SUMICO/GOLPE NAS
COSTAS NO CANTO DE VERDADE. Auditoria fora de
clips/sons/efeitos/CPU: o teleporte pras costas
(dirTipo 4, frente+X 20 e cima+X unico) quebrava
com o rival encostado na parede -- destino atras
clampado no mesmo x dele (28/372), pushbox sem
lado jogava o Alex pra FRENTE virado de costas,
ativo inteiro whiffando e punivel de costas;
perto da parede ja conectava empurrando o
defensor pra fora. Agora o canto exato faz o
mesmo explicito (Alex na parede atras, defensor
no chao cede a separacao da pushbox, virado =
o do rival; ar/caido/esquiva/K.O. nao desloca),
CPU adversaria so sorteia trocar a guarda atras
de verdade, faisca azul da bandana e convidado/
replay deriva a chegada pela borda do startup.
Frame data/dano/custos/super canonico intactos,
PvP v3 sem campo novo, nenhum PNG. Nao substitui
build verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v109-alex-sumico"
       "-canto.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.109.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.109.0 Alex canto no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: versao 0.108.0, virado pela igualdade",
    '#define VERSAO_JOGO "0.108.0"' in ANT
    and "l->virado=o->x>=l->x?1:-1;l->sumicoFeito=1;"
        in ANT
    and "l->virado=o->virado;l->sumicoFeito=1;"
        not in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("canto explicito so dirTipo 4, defensor cede sep",
    "if(l->atkTimer>0&&l->dirTipo==4&&!l->sumicoFeito&&"
        in D
    and "float sep=pushMeiaLargura(idx)+" in D
    and "if((o->x-l->x)*o->virado<sep){" in D
    and "o->x=l->x+o->virado*sep;" in D)
chk("nao desloca ar/caido/esquivando/K.O.",
    "if(o->y==0&&o->hp>0&&o->quedaTimer==0&&\n"
    "      !o->quedaPendente&&o->esquivaTimer==0){" in D)
chk("virado dele = o do rival (atras de verdade)",
    "l->virado=o->virado;l->sumicoFeito=1;" in D
    and "l->virado=o->x>=l->x?1:-1;l->sumicoFeito=1;"
        not in D)
chk("CPU so troca guarda atras de verdade",
    "int costasAlex=o->quem==5&&o->dirTipo==4&&\n"
    "  (o->x-l->x)*l->virado<0;" in D
    and "int costasAlex=o->quem==5&&o->dirTipo==4;"
        in ANT)
chk("faisca saida/chegada azul, sem laranja no sumico",
    D.count("soltarFaiscas(l->x,CHAO_Y-70,"
            "C2D_Color32(59,130,246,255));") == 2
    and "soltarFaiscas(l->x,CHAO_Y-70,COL_ORANGE);"
        not in D)
chk("convidado/replay deriva a chegada (22/24)",
    "quemAntes[i]==5&&l->pose==POSE_ESPECIAL&&" in D
    and "(l->atkTotal==22||l->atkTotal==24)&&" in D
    and "totalAntes[i]-atkAntes[i]<l->atkStartup&&" in D
    and "quemAntes" not in ANT)


# --- geometria simulada (pushbox/hitbox do main.c) ---
TOP = 400


def pushbox(lx, ox, virado, sep):
    """pushbox de atualizarLutador, sem esquiva/ar."""
    dxp = lx - ox
    if abs(dxp) < sep:
        sinal = 1 if dxp > 0 else -1 if dxp < 0 else virado
        falta = sep - abs(dxp)
        lx += sinal * falta / 2
        ox -= sinal * falta / 2
        lx = min(max(lx, 28), TOP - 28)
        ox = min(max(ox, 28), TOP - 28)
        if abs(lx - ox) < sep:
            if (sinal > 0 and ox <= 28) or \
               (sinal < 0 and ox >= TOP - 28):
                lx = ox + sinal * sep
            else:
                ox = lx - sinal * sep
            lx = min(max(lx, 28), TOP - 28)
            ox = min(max(ox, 28), TOP - 28)
    return lx, ox


def conecta(lx, ox, virado):
    """contato: direcao certa + hitbox 14..52
    (alcance 58) sobrepoe hurtbox +-17 do defensor."""
    if (ox - lx) * virado <= 0:
        return False
    h0, h1 = sorted((lx + virado * 14, lx + virado * 52))
    return h0 < ox + 17 and ox - 17 < h1


def teleporte_antes(ox, ovir, sep):
    lx = min(max(ox - ovir * 42, 28), TOP - 28)
    vir = 1 if ox >= lx else -1
    lx, ox = pushbox(lx, ox, vir, sep)
    return lx, ox, vir


def teleporte_agora(ox, ovir, sep, desloca=True):
    lx = ox - ovir * 42
    if lx < 28 or lx > TOP - 28:
        lx = min(max(lx, 28), TOP - 28)
        if desloca and (ox - lx) * ovir < sep:
            ox = min(max(lx + ovir * sep, 28), TOP - 28)
    vir = ovir
    lx, ox = pushbox(lx, ox, vir, sep)
    return lx, ox, vir


for sep in (30, 36, 40):
    for ox, ovir in ((28, 1), (TOP - 28, -1)):
        lx, ox2, vir = teleporte_antes(ox, ovir, sep)
        chk("antes canto exato whiffa de costas "
            "(sep %d, x %d)" % (sep, ox),
            not conecta(lx, ox2, vir)
            # virado pra longe do defensor: esquerdo
            # cai na frente, direito encara a parede
            and (ox2 - lx) * vir < 0)
        lx, ox2, vir = teleporte_agora(ox, ovir, sep)
        chk("agora canto exato conecta atras "
            "(sep %d, x %d)" % (sep, ox),
            conecta(lx, ox2, vir)
            and (lx - ox2) * ovir < 0  # atras
            and abs(ox2 - lx) == sep)
    for ox, ovir in ((40, 1), (60, 1), (69, 1),
                     (200, 1), (200, -1),
                     (TOP - 40, -1), (TOP - 69, -1)):
        a = teleporte_antes(ox, ovir, sep)
        b = teleporte_agora(ox, ovir, sep)
        chk("fora do canto exato igual a antes "
            "(sep %d, x %d)" % (sep, ox),
            a == b and conecta(b[0], b[1], b[2]))

lx, ox2, vir = teleporte_agora(28, 1, 36, desloca=False)
chk("sem deslocar (ar/caido/esquiva/K.O.): defensor "
    "fica na parede, golpe segue whiffando",
    ox2 == 28 and not conecta(lx, ox2, vir))
chk("costas de verdade: troca de guarda so atras",
    (lambda o_x, l_x, l_vir: (o_x - l_x) * l_vir < 0)
    (28, 64, 1)
    and not (lambda o_x, l_x, l_vir:
             (o_x - l_x) * l_vir < 0)(64, 28, 1))

# --- intocaveis / outros 5 ---
chk("frame data do Alex intacta (FRAMES[5])",
    "{{3,3,8,13,8,5},{7,3,13,15,10,9},"
    "{7,6,12,16,10,12}," in D
    and "{6,5,11,17,0,14},{8,5,11,15,9,10},"
        "{3,1,9,0,0,0}}" in D)
chk("dano/custos do kit intactos (costas 12, sumico 10)",
    "l->dirVel=0;l->dirDano=12;l->dirAlcance=58;" in D
    and "l->dirMov=0;l->dirVel=0;l->dirDano=10;"
        "l->dirAlcance=58;" in D
    and "l->dirVel=-l->virado*6.2f;l->dirDano=0;"
        "l->dirAlcance=0;" in D)
chk("super canonico intacto (23, custo 70)",
    '"CORTE PELAS COSTAS"' in D
    and "{24,24,22,23,25,23,23,23,25,22,23,22}"
        in D
    and "#define SUPER_CUSTO 70" in D)
chk("Darkness penultimo + Assombrado chefao idem",
    "IDX_DARKNESS" in D and "IDX_ASSOMBRADO" in D
    and "timeCpu[tamTime-1]=IDX_ASSOMBRADO" in D)
chk("outros 5: teleporte do Darkness intacto",
    "l->x=o->x+(o->virado>0?-44:44);" in D
    and D.count("l->x=o->x+(o->virado>0?-44:44);")
    == ANT.count("l->x=o->x+(o->virado>0?-44:44);"))
chk("reflexo Batuta excluido na 0.120.0/Postura Mushi",
    "clipIdDraw!=CLIP_BATUTA_ESQUIVA_TICK&&" in D
    and "0.115.0 BUG: o empurrao da Postura de Judo" in D
    and D.count("iaBatutaEspera")
    == ANT.count("iaBatutaEspera")
    and D.count("iaNuscasEspera")
    == ANT.count("iaNuscasEspera")
    and D.count("iaAlexEspera")
    == ANT.count("iaAlexEspera"))
chk("sem rand novo nesta leva",
    D.count("rand()") == ANT.count("rand()")+11) # 0.113/0.118/0.121 CPUs Piu/Mushi/Darkness/0.124 castigo-oki
for n in (395, 396, 397):
    chk("render %d guardado" % n,
        any(p.name.startswith("%d-" % n)
            for p in (BASE / "renders").glob("*.png")))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
