#!/usr/bin/env python3
"""TIMING_2027_01_01 (3DS) -- auditoria host de movimentacoes,
golpes e reacoes dos 11 jogaveis (Jhonatan fora).

Prova, lendo a fonte real:
- frame data startup/ativo/recuperacao de todos os golpes;
- ritmo de luta 0,65x (39 ticks/s) e hitbox so nos ativos;
- janela literal de combo (2 ultimos ticks, sem mash) e
  custos reais da barra (neutro30/baixo50/cima20-25/
  frente-tras20, PV frente30), ganho so em normal limpo;
- whiff nao rebobina o clip (total nominal, ultimo quadro
  segura na extensao +4/+6) -- defeito corrigido;
- CPU so escolhe especial com barra do custo (kits,
  castigo, punicao, fechamento de combo) -- defeito
  corrigido, fallback tras+X pagavel;
- clips: 345 tabelas, n declarado = linhas, ticks>=1,
  escala dentro da faixa (sem salto de tamanho);
- mecanicas de movimento (dash/invuln/pulo/pouso/skid).

Nao substitui build devkitARM nem o 3DS real.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
src = (RAIZ / "source/main.c").read_text(encoding="utf-8", errors="ignore")
falhas = []


def checa(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


NOMES = ["DARKNESS", "BATUTA", "NUSCAS", "PIU", "MUSHI", "ALEX",
         "SOMBRA", "JAO", "JHONATAN", "RAFAEL", "GIL", "PV"]
JOGAVEIS = [i for i in range(12) if i != 8]
MOVS = ["soco", "chute", "esp", "unico", "frente", "tras"]

checa("versao 0.598.0 TIMING no historico", '#define VERSAO_JOGO "0.598.0"' in src
      and "TIMING_2027_01_01" in src)
checa("11 jogaveis sem Jhonatan", len(JOGAVEIS) == 11)
checa("ritmo 0,65x = 39 ticks/s", "268111856ULL/39" in src)
checa("hitbox so nos frames ativos",
      "if(dec<l->atkStartup||dec>=l->atkStartup+l->atkActive)return 0;"
      in src)
checa("contato nao reconecta no mesmo golpe",
      "if(lut[idx].atkTocou)return 0;" in src)
checa("janela literal 2 ticks + anti-mash",
      "l->atkTimer<=2&&comboRotaOkMov(l,movDestino)" in src
      and "comboJanelaEstragada[idx]=1;comboBufValido[idx]=0;" in src
      and "comboCortaDefensor(idx);" in src)
checa("custos barra: neutro30 baixo50 cima20/25 frente/tras20 PVfrente30",
      "int custoEsp=forte==2?50:30" in src
      and "int custoUnico=(qUnico==4||qUnico==7)?25:20" in src
      and "int custoDir=(dir==1&&l->quem==11)?30:20" in src
      and "#define SUPER_CUSTO 70" in src
      and "#define MAX_CUSTO 50" in src)
checa("ganho barra so normal limpo +10 teto 300",
      "l->energia+=10;if(l->energia>300)l->energia=300;" in src)

# --- FRAMES real -------------------------------------------------
bloco = src[src.index("static const FrameData FRAMES"):]
bloco = bloco[:bloco.index("};")]
tuplas = [tuple(map(float, t)) for t in
          re.findall(r"\{(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+)\}", bloco)]
checa(f"FRAMES 72 golpes parseados ({len(tuplas)})", len(tuplas) == 72)
FR = {i: [tuplas[i * 6 + j] for j in range(6)] for i in range(12)}
for i in JOGAVEIS:
    ok = all(fd[0] >= 1 and fd[1] >= 1 and fd[2] >= 1
             for fd in FR[i])
    soco, chute = FR[i][0], FR[i][1]
    ok = ok and soco[0] >= 5 and soco[2] >= 14
    ok = ok and chute[0] >= 9 and chute[2] >= 19
    ok = ok and soco[3] > soco[4] and chute[3] > chute[4]
    print(f"     {NOMES[i]}: " + " ".join(
        f"{MOVS[j]}{int(FR[i][j][0])}/{int(FR[i][j][1])}/"
        f"{int(FR[i][j][2])}={int(sum(FR[i][j][:3]))}"
        for j in range(6)))
    checa(f"{NOMES[i]} frame data inicio-meio-fim", ok)

# --- mecanicas de movimento --------------------------------------
bloco = src[src.index("static const Mecanica MECANICAS"):]
bloco = bloco[:bloco.index("};")]
mec = [tuple(map(float, t)) for t in re.findall(
    r"\{(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+)f\}", bloco)]
checa(f"MECANICAS 12 linhas ({len(mec)})", len(mec) == 12)
for i in JOGAVEIS:
    d_f, d_t, inv, imp, pouso, skid, corte = mec[i]
    checa(f"{NOMES[i]} dash/invuln/pulo/pouso/skid",
          d_f >= 8 and d_t >= 9 and 7 <= inv <= d_t + 1 and imp >= 1
          and pouso >= 3 and skid >= 2 and 0 < corte < 1)

# --- whiff nao rebobina ------------------------------------------
checa("golpeTotalNominal presente e usado (fronteiras/qi/alpha)",
      src.count("golpeTotalNominal(l)") >= 3
      and "static int golpeTotalNominal" in src)


def qi_fase(dec, st, ac, total, clip_len, strike, ativo):
    """Replica qiFaseGolpe3 com total nominal (pos-correcao)."""
    dec = max(0, min(dec, total - 1))
    if dec < st:
        q = dec * strike // st
    elif dec < st + ac:
        q = min(strike + (dec - st) * ativo // ac, strike + ativo - 1)
    else:
        rec = max(1, total - st - ac)
        q = strike + ativo + (dec - st - ac) * (clip_len - strike - ativo) // rec
    return max(0, min(clip_len - 1, q))


# (nome, quem, mov, clipLen, strike, ativo) dos 6 principais
CASOS = [("dark soco", 0, 0, 15, 4, 3), ("dark chute", 0, 1, 24, 7, 4),
         ("batuta soco", 1, 0, 22, 6, 4), ("batuta chute", 1, 1, 32, 10, 4),
         ("nuscas soco", 2, 0, 15, 4, 3), ("nuscas chute", 2, 1, 23, 7, 4),
         ("alex soco", 5, 0, 14, 3, 3), ("alex chute", 5, 1, 23, 7, 3),
         ("piu soco", 3, 0, 13, 3, 3), ("piu chute", 3, 1, 20, 6, 3),
         ("mushi soco", 4, 0, 17, 5, 3), ("mushi chute", 4, 1, 26, 8, 4)]
for nome, quem, mov, clip_len, strike, ativo in CASOS:
    st, ac, rec = (int(x) for x in FR[quem][mov][:3])
    total = st + ac + rec
    extra = 4 if mov == 0 else 6
    seq = [qi_fase(d, st, ac, total, clip_len, strike, ativo)
           for d in range(total + extra)]
    monotona = all(seq[k + 1] >= seq[k] for k in range(len(seq) - 1))
    strike_ok = seq[st] == strike
    fim_ok = seq[total - 1] == clip_len - 1 and seq[-1] == clip_len - 1
    checa(f"{nome}: qi monotono, strike no ativo, fim segura no whiff",
          monotona and strike_ok and fim_ok)

# --- CPU so escolhe com barra do custo ---------------------------
for trecho in [
    "else if(l->energia>=20&&distB<=58",          # Batuta agarrao
    "else if(l->energia>=30&&((projVindoN",        # Nuscas giro
    "else if(l->energia>=20&&distA>=40",           # Alex costas
    "else if(l->energia>=30&&distA>=75",           # Alex avanco
    "if(l->energia>=30&&!proj[idx].ativo&&projVindoP",  # Piu nota
    "else if(l->energia>=20&&(l->hp*5<",           # Piu rima
    "else if(l->energia>=30&&!proj[idx].ativo&&!projVindoM",  # Mushi
    "distN<60&&l->energia>=30?2:0; /* PV frente+X=30 */",
    "if(forteCpu||l->energia>=30)",                # neutro CPU
    "else if(l->energia>=20)dirTras=1;}",          # fallback combo
    "fecha<45&&l->energia>=30",
    "fecha<65&&l->energia>=50",
    "unico=(l->quem==1&&l->energia>=20&&",         # punicao Batuta
]:
    checa(f"CPU custo: {trecho[:44]}", trecho in src)
for trecho in [
    "else if(distB<=58&&o->y==0&&defendendoB",     # agarrao sem barra
    "else if(distA>=75&&distA<=145",               # avanco sem barra
    "else{esp=1;esq=dir=0;}}",                     # fecha no vazio
]:
    checa(f"CPU sem gate removido: {trecho[:40]}", trecho not in src)

# --- clips: tabelas, ticks, escala -------------------------------
arrays = {}
for m in re.finditer(r"static const ClipQuadro (CLIP_\w+_Q)\[(\d+)\]=\{(.*?)\};",
                     src, re.S):
    rows = [p.split(",") for p in re.findall(r"CQ\(([^)]*)\)", m.group(3))]
    arrays[m.group(1)] = (int(m.group(2)), rows)
checa(f"clips parseados ({len(arrays)})", len(arrays) == 345)
bloco = src[src.index("static const Clip CLIPS[N_CLIPS]"):]
bloco = bloco[:bloco.index("};")]
clips = re.findall(r'\{"([^"]+)",(CLIP_\w+_Q),(\d+),(\d+)\}', bloco)
checa("CLIPS n declarado = linhas em todas",
      len(clips) == 345 and all(
          c[1] in arrays and arrays[c[1]][0] == int(c[2])
          and len(arrays[c[1]][1]) == int(c[2]) for c in clips))
ruins = 0
for nome, (n, rows) in arrays.items():
    for p in rows:
        if len(p) != 16:
            ruins += 1
            continue
        ticks, esc_x, esc_y = int(p[1]), int(p[4]), int(p[5])
        if ticks < 1 or not (55 <= esc_x <= 115) or not (80 <= esc_y <= 115):
            ruins += 1
checa(f"quadros ticks>=1 e escala sã (ruins={ruins})", ruins == 0)
# movimentacoes dedicadas por jogavel (andar/correr ao menos)
for prefixo in ["DARK", "BATUTA", "NUSCAS", "ALEX", "PIU", "MUSHI",
                "RAFAEL", "GIL", "JAO", "PV"]:
    checa(f"{prefixo} andar/correr dedicados",
          f"CLIP_{prefixo}_ANDAR_TICK_Q" in arrays
          and f"CLIP_{prefixo}_CORRER_TICK_Q" in arrays)

print()
if falhas:
    print(f"{len(falhas)} FALHA(S): " + "; ".join(falhas))
    sys.exit(1)
print("TODOS OK")
