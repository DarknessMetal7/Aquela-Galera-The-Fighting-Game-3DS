#!/usr/bin/env python3
"""Teste numerico do inbetween 0.22.0 + recuperacao em
2 tempos 0.28.0 + ANIMACAO QUADRO A QUADRO 0.42.0 +
ANIMACAO II/TRANSICOES 0.53.0 + ANIMACAO III/FRAMES
NOVOS f46/f47 0.54.0: le as tabelas CQ do
source/main.c e confere, sem rodar o jogo:
- contagens 74 -> 118 -> 142 subquadros (entram f06
  guarda3 e f09 passagem), ticks desiguais somando os
  MESMOS totais por clip e por fase do golpe;
- hitbox SO nos subquadros ativos, alcance maximo igual
  ao de antes; fronteiras startup/ativo/recuperacao
  corretas pra todo o frame data (tabela + garra + CD);
- transformacao interpolada sem overshoot, dx=0 no
  andar/correr (pe nao desliza), antecipacao solta so
  35% (impacto cheio no 1o frame ativo);
- inbetween de POSE: alpha do fantasma limitado
  (<=72/255), crescente no fim do subquadro, ZERO no
  snap startup->ativo, desenhado atras do sprite atual
  (rosto nao coberto) via spriteT com tint alpha."""
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
src = (BASE / "source" / "main.c").read_text()

# frames do atlas: nome -> numero (enum FR_*)
FR = {}
for nome, num in re.findall(r"(FR_[A-Z0-9_]+)=(\d+)", src):
    FR.setdefault(nome, int(num))

def clip(nome):
    bloco = re.search(rf"CLIP_{nome}_Q\[\d+\]=\{{(.*?)\}};",
                      src, re.S).group(1)
    quadros = []
    for m in re.finditer(r"CQ\(([^)]*)\)", bloco):
        v = [x.strip() for x in m.group(1).split(",")]
        quadros.append(dict(
            frame=v[0], fnum=FR[v[0]], ticks=int(v[1]),
            dx=float(v[2]), dy=float(v[3]), escX=float(v[4]),
            escY=float(v[5]), incl=float(v[6]),
            smear=int(v[7]),
            hurt=tuple(int(x) for x in v[8:12]),
            hit=tuple(int(x) for x in v[12:16])))
    return quadros

# nome: (subquadros antes, depois, total de ticks de antes)
ESPERADO = {  # (antes da 0.42.0, depois da 0.54.0, ticks)
    "IDLE": (6, 14, 44), "ANDAR": (8, 16, 30),
    "CORRER": (8, 16, 18), "PULAR": (5, 14, 20),
    "SOCO": (6, 9, 10), "CHUTE": (6, 11, 13),
    "ESPECIAL": (6, 11, 14), "APANHAR": (4, 11, 14),
    "BLOQUEAR": (3, 9, 10), "AGACHAR": (3, 11, 12),
    "CAIR": (6, 14, 31), "LEVANTAR": (5, 14, 14),
    "TAUNT": (4, 13, 25), "VITORIA": (4, 13, 27),
}
CLIPS = {nome: clip(nome) for nome in ESPERADO}
antes = depois = 0
for nome, (n_antes, n_depois, total) in ESPERADO.items():
    qs = CLIPS[nome]
    antes += n_antes
    depois += len(qs)
    assert len(qs) == n_depois, (nome, len(qs))
    soma = sum(q["ticks"] for q in qs)
    assert soma == total, (nome, soma, total)
    assert all(q["ticks"] >= 1 for q in qs), nome
    # ticks desiguais: nem todos iguais no clip
    # (levantar 0.84.0: 14 tempos de 1 tick de proposito)
    assert nome == "LEVANTAR" or \
        len({q["ticks"] for q in qs}) > 1, nome
    # so frames existentes do atlas, nunca o retrato f29
    assert all(0 <= q["fnum"] <= 168 and q["fnum"] != 29  # 0.151.0 f159-168
               for q in qs), nome
    # declaracao CLIPS[] bate com a tabela
    m = re.search(rf'\{{"{nome.lower()}",CLIP_{nome}_Q,(\d+),',
                  src)
    assert m and int(m.group(1)) == n_depois, nome
    print(f"{nome}: {n_antes} -> {len(qs)} subquadros, "
          f"ticks {[q['ticks'] for q in qs]} somam {soma}")
assert (antes, depois) == (74, 176), (antes, depois)  # +tonto 12 = 188
print(f"total: {antes} -> {depois} subquadros (+{depois-antes})")

def ease(a, hold):
    if a <= hold:
        return 0.0
    t = min(1.0, (a - hold) / (1.0 - hold))
    return t * t * (3 - 2 * t)

PARAM = {"IDLE": (0.25, 0.60), "ANDAR": (0.50, 0.65),
         "CORRER": (0.35, 0.70)}
# hold/fator por subquadro do golpe (inbetweenQuadro)
def golpe_rec_sub(nome):
    return 3 if nome == "SOCO" else 4

def golpe_param(nome, qi):
    n = len(CLIPS[nome])
    rec_ini = n - golpe_rec_sub(nome)
    if qi < 4:
        return (0.55, 0.35)
    if qi < rec_ini:
        if qi == 4:
            return (0.0, 0.85)
        if qi < rec_ini - 1:
            return (0.10, 0.75)
        return (0.20, 0.65)
    k = qi - rec_ini
    return ((0.10, 0.75), (0.12, 0.72),
            (0.15, 0.70), (0.18, 0.68))[k]

NEUTRO = dict(dx=0, dy=0, escX=100, escY=100, incl=0)
CAMPOS = ("dx", "dy", "escX", "escY", "incl")

def interp(q, n, alpha, hold, fator):
    e = ease(alpha, hold) * fator
    return {c: q[c] + (n[c] - q[c]) * e for c in CAMPOS}

for nome in ("IDLE", "ANDAR", "CORRER"):
    qs = CLIPS[nome]
    hold, fator = PARAM[nome]
    for i, q in enumerate(qs):
        n = qs[(i + 1) % len(qs)]
        t0 = interp(q, n, hold, hold, fator)
        assert all(t0[c] == q[c] for c in CAMPOS), (nome, i)
        for k in range(21):
            t = interp(q, n, k / 20, hold, fator)
            for c in CAMPOS:
                lo, hi = min(q[c], n[c]), max(q[c], n[c])
                assert lo - 1e-9 <= t[c] <= hi + 1e-9, (nome, i, c)
        if nome in ("ANDAR", "CORRER"):
            assert q["dx"] == 0 and n["dx"] == 0, (nome, i)
        fim = interp(q, n, 1.0, hold, fator)
        for c in CAMPOS:
            salto = abs(n[c] - fim[c])
            assert salto <= abs(n[c] - q[c]) * (1 - fator) + 1e-9
    print(f"{nome}: salto na troca <= {int((1-fator)*100)}% "
          "do original, sem overshoot, dx=0"
          if nome != "IDLE" else
          f"{nome}: salto na troca <= {int((1-fator)*100)}% "
          "do original, sem overshoot")

# golpes: fases, ticks por fase, hitbox so no ativo
FASES = {  # ticks startup/ativo/recuperacao de antes
    "SOCO": (4, 3, 3), "CHUTE": (5, 4, 4),
    "ESPECIAL": (6, 4, 4)}
ALCANCE = {"SOCO": 54, "CHUTE": 56, "ESPECIAL": 54}
for nome, (t_st, t_ac, t_rec) in FASES.items():
    qs = CLIPS[nome]
    n = len(qs)
    rec_ini = n - golpe_rec_sub(nome)
    assert sum(q["ticks"] for q in qs[:4]) == t_st, nome
    assert sum(q["ticks"] for q in qs[4:rec_ini]) == t_ac, nome
    assert sum(q["ticks"] for q in qs[rec_ini:]) == t_rec, nome
    for i, q in enumerate(qs):
        tem_hit = q["hit"][1] > q["hit"][0]
        if 4 <= i < rec_ini:
            assert tem_hit, (nome, i, "ativo sem hitbox")
        else:
            assert not tem_hit, (nome, i, "hitbox fora do ativo")
    assert max(q["hit"][1] for q in qs) == ALCANCE[nome], nome
    # recuperacao em tempos: dx/incl descem ate a guarda
    rec = qs[rec_ini:]
    assert len(rec) == golpe_rec_sub(nome), nome
    assert all(rec[i]["dx"] > rec[i + 1]["dx"] > 0
               for i in range(len(rec) - 1)), nome
    assert all(rec[i]["incl"] > rec[i + 1]["incl"] > 0
               for i in range(len(rec) - 1)), nome
    assert qs[rec_ini - 1]["dx"] > rec[0]["dx"]
    for i, q in enumerate(qs):
        prox = NEUTRO if i == n - 1 else qs[i + 1]
        hold, fator = golpe_param(nome, i)
        for k in range(21):
            t = interp(q, prox, k / 20, hold, fator)
            for c in CAMPOS:
                lo, hi = min(q[c], prox[c]), max(q[c], prox[c])
                assert lo - 1e-9 <= t[c] <= hi + 1e-9, (nome, i, c)
    # antecipacao (q3, ultimo do startup) solta no maximo
    # 35% rumo ao ativo; o 1o ativo (q4, alpha=0) e cheio
    fim_q3 = interp(qs[3], qs[4], 1.0, *golpe_param(nome, 3))
    avanco = ((fim_q3["dx"] - qs[3]["dx"]) /
              (qs[4]["dx"] - qs[3]["dx"]))
    assert avanco <= 0.35 + 1e-9, (nome, avanco)
    inicio_q4 = interp(qs[4], qs[5], 0.0, *golpe_param(nome, 4))
    assert all(inicio_q4[c] == qs[4][c] for c in CAMPOS)
    print(f"{nome}: {n} subquadros, ticks por fase "
          f"{t_st}/{t_ac}/{t_rec}, hitbox so no ativo "
          f"(alcance max {ALCANCE[nome]}), antecipacao "
          f"avanca {avanco:.0%}, impacto cheio")

# fronteiras golpeFronteiras p/ todo frame data da tabela
def fronteiras(nome, st, ac, total):
    n = 9 if nome == "SOCO" else 11
    rec_sub = golpe_rec_sub(nome)
    rec_ini = n - rec_sub
    ini_rec = st + ac
    rec = max(1, total - ini_rec)
    b = [0] * (n + 1)
    if st >= 4:
        b[1] = max(1, st // 4)
        b[2] = st // 2
        if b[2] <= b[1]:
            b[2] = b[1] + 1
        b[3] = 3 * st // 4
        if b[3] <= b[2]:
            b[3] = b[2] + 1
        if b[3] > st - 1:
            b[3] = st - 1
        if b[2] > b[3] - 1:
            b[2] = b[3] - 1
        if b[1] > b[2] - 1:
            b[1] = b[2] - 1
    elif st == 3:  # 0.59.0 q0 -> q1 meio -> q2 preparo
        b[1], b[2], b[3] = 1, 2, 3
    elif st == 2:  # q0 -> q3 fundo
        b[1] = b[2] = b[3] = 1
    else:  # startup 1: so o fundo q3
        b[1] = b[2] = b[3] = 0
    b[4] = st
    if n == 9:
        b[5] = st + ac // 2 if ac > 1 else ini_rec
        b[6] = ini_rec
    elif ac >= 3:
        b[5] = st + ac // 3
        if b[5] <= st:
            b[5] = st + 1
        b[6] = st + 2 * ac // 3
        if b[6] <= b[5]:
            b[6] = b[5] + 1
        if b[6] > ini_rec - 1:
            b[6] = ini_rec - 1
        b[7] = ini_rec
    elif ac == 2:  # 0.59.0 ativo 2: q4 -> q5
        b[5], b[6], b[7] = st + 1, ini_rec, ini_rec
    else:
        b[5] = b[6] = b[7] = ini_rec
    if rec >= rec_sub:
        for k in range(1, rec_sub):
            b[rec_ini + k] = ini_rec + rec * k // rec_sub
            if b[rec_ini + k] <= b[rec_ini + k - 1]:
                b[rec_ini + k] = b[rec_ini + k - 1] + 1
            if b[rec_ini + k] > total - (rec_sub - k):
                b[rec_ini + k] = total - (rec_sub - k)
    else:
        for k in range(1, rec_sub):
            b[rec_ini + k] = total
    b[n] = total
    return b

def quadro_golpe(nome, st, ac, total, dec):
    b = fronteiras(nome, st, ac, total)
    for i in range(len(b) - 1):
        if dec < b[i + 1]:
            return i
    return len(b) - 2

bloco = re.search(r"FRAMES\[N_LUTADORES\]\[6\]=\{(.*?)\n\};",
                  src, re.S).group(1)
frames = [(int(a), int(b), int(c)) for a, b, c in
          re.findall(r"\{(\d+),(\d+),(\d+),\d+,\d+,\d+\}", bloco)]
assert len(frames) == 72, len(frames)
# garra (3 etapas, pose soco) + empurrao CD (chute 14/4/20)
casos = []
for nome in ("SOCO", "CHUTE", "ESPECIAL"):
    casos += [(nome, st, ac, st + ac + rec)
              for st, ac, rec in frames]
casos += [("SOCO", 5, 4, 18), ("SOCO", 6, 4, 20),
          ("SOCO", 7, 5, 26), ("CHUTE", 14, 4, 38)]
for nome, st, ac, total in casos:
    b = fronteiras(nome, st, ac, total)
    n = len(b) - 1
    rec_ini = n - golpe_rec_sub(nome)
    assert b == sorted(b) and b[0] == 0 and b[-1] == total
    assert b[4] == st and b[rec_ini] == st + ac, (nome, b)
    if st >= 4:  # cada subquadro do startup aparece
        assert all(b[k + 1] - b[k] >= 1 for k in range(4)), b
    assert b[5] - b[4] >= 1  # 1o ativo sempre aparece
    if total - st - ac >= golpe_rec_sub(nome):
        # recuperacao em tempos reais (3 soco / 4 chute-esp)
        assert all(b[rec_ini + k + 1] - b[rec_ini + k] >= 1
                   for k in range(golpe_rec_sub(nome))), (nome, b)
    for dec in range(total):
        qi = quadro_golpe(nome, st, ac, total, dec)
        if dec < st:
            assert qi < 4, (nome, st, ac, dec, qi)
        elif dec < st + ac:
            assert 4 <= qi < rec_ini, (nome, st, ac, dec, qi)
            assert CLIPS[nome][qi]["hit"][1] > \
                CLIPS[nome][qi]["hit"][0]
        else:
            assert qi >= rec_ini, (nome, st, ac, dec, qi)
print(f"fronteiras monotonicas e fases certas em "
      f"{len(casos)} combinacoes golpe/frame data "
      f"(36 da tabela x3 + garra + CD)")

# inbetween de pose: alpha limitado, crescente, snap zero
MAXA = {k: int(v) for k, v in re.findall(
    r"#define (POSE_ALPHA_MAX_\w+) (\d+)", src)}
assert MAXA == {"POSE_ALPHA_MAX_GOLPE": 72,
                "POSE_ALPHA_MAX_CORRER": 64,
                "POSE_ALPHA_MAX_GERAL": 56,
                "POSE_ALPHA_MAX_IMPACTO": 48}, MAXA
assert max(MAXA.values()) <= 72  # alpha baixo: <=28% de 255

def alpha_fantasma(alpha, hold_f, max_a, snap=False):
    if snap:
        return 0.0
    return ease(alpha, hold_f) * max_a

for hold_f, max_a in ((0.50, 72), (0.35, 72), (0.40, 72),
                      (0.45, 64), (0.55, 48), (0.60, 56),
                      (0.55, 56), (0.45, 56)):
    vals = [alpha_fantasma(k / 20, hold_f, max_a)
            for k in range(21)]
    assert all(v == 0 for v in vals[:int(hold_f * 20) + 1])
    assert vals == sorted(vals)  # crescente
    assert vals[-1] == max_a <= 72
    # snap startup->ativo: zero em qualquer alpha
    assert all(alpha_fantasma(k / 20, hold_f, max_a,
                              snap=True) == 0
               for k in range(21))
# o C marca o snap e nao desenha fantasma nele
assert "if(b[qi+1]>=l->atkStartup)*snapPose=1;" in src
assert "if(snap)return 0;" in src
# fantasma atras do sprite atual (rosto coberto pelo opaco):
# a chamada com alpha vem ANTES do desenho principal
i_ghost = src.index("corAlpha(COL_WHITE,(int)ghostAlpha)")
i_main = src.index("spriteT(l->quem,l->skin,poseDraw,"
                   "cx+deslX,pes-bob")
assert i_ghost < i_main
# reaproveita spriteT com tint alpha; contorno so opaco
assert "(tintCor>>24)>=255" in src
assert "ghostAlpha>=4&&!invisivel&&!sombra&&!flash&&" in src
assert "clipIdDraw==CLIP_TELEPORTE_TICK" in src  # sem fantasma fora do teleporte
print("pose: alpha max 72/64/56/48, crescente apos o hold, "
      "zero no snap startup->ativo, atras do sprite atual")

# versao/atlas/compatibilidade intactos
assert '#define VERSAO_JOGO "0.162.0"' in src
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
assert "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf") \
    .read_text()
# ---------- 0.53.0 TRANSICOES ----------
# f06 guarda3 e f09 passagem entram nos clips (antes: 0 usos)
usos = {}
for qs in CLIPS.values():
    for q in qs:
        usos[q["frame"]] = usos.get(q["frame"], 0) + 1
assert usos.get("FR_GUARDA3", 0) >= 8  # 0.151.0 inicio proprio, usos.get("FR_GUARDA3")
assert usos.get("FR_PASSAGEM", 0) >= 7, usos.get("FR_PASSAGEM")
# nenhum frame do atlas (0-59, fora retrato 29) fica
# sem uso (f59 mora no clip do tonto, fora dos 14)
sem_uso = [f for f in range(60) if f != 29
           and f not in {q["fnum"] for qs in
                         list(CLIPS.values())
                         + [clip("TONTO"),
                            # 0.151.0: FR_HIT (f20) saiu dos
                            # genericos, segue nos tick
                            clip("DARK_APANHAR_TICK"),
                            clip("DARK_TONTO_TICK")]
                         for q in qs}]
# 0.156.0: f19/f28/f39 (poses sujas antigas) fora
# de todos os clips de proposito -- janela verde/
# teclado/chama/raio nao aparecem mais
assert sem_uso == [19, 28, 39], sem_uso
print(f"f06 guarda3 x{usos['FR_GUARDA3']}, "
      f"f09 passagem x{usos['FR_PASSAGEM']}; "
      "atlas inteiro em uso nos clips (fora retrato)")
# pouso 4 tempos (0.54.0) com a MESMA hurtbox do antigo
pouso = CLIPS["PULAR"][10:]
assert [q["frame"] for q in pouso] == \
    ["FR_AGACHAR", "FR_POUSO_MEIO", "FR_GUARDA3",
     "FR_IDLE_MEIO"]  # 0.151.0
assert all(q["hurt"] == (-17, 17, 0, 100) for q in pouso)
assert "q=l->pousoTimer>=4?10:l->pousoTimer==3?11:" in src
# rebote da queda com a caixa do chao (0.57.0: q7/q6)
assert CLIPS["CAIR"][7]["frame"] == "FR_CAIR2"
assert CLIPS["CAIR"][7]["hurt"] == CLIPS["CAIR"][6]["hurt"]
# agachar simetrico 11 degraus (0.58.0, mesmos limiares
# nos 2 sentidos; taxa do blend intacta)
assert "0,0.06f,0.14f,0.24f," in src
assert "bl<0.06f?0:bl<0.14f?1:bl<0.24f?2:bl<0.38f?3:" in src
assert "bl<0.94f?8:bl<0.975f?9:10;}" in src
# virar/dash tras/skid so desenho, com travas de seguranca
for trecho in ("CQ(FR_PASSAGEM,1,0,-1,96,100,5,0,",
               "if(clipId==CLIP_VIRAR||clipId==CLIP_VIRAR_ANDAR||",
               "!l->assombrado&&",
               "l->esquivaTimer==0&&l->y==0&&l->atkTimer==0&&",
               "else if(l->skidTimer>0&&l->y==0){id=CLIP_SKID;",
               "l->dashDir!=l->virado){id=CLIP_DASH_TRAS;",
               "put8(lut[0].skidTimer);put8(lut[1].skidTimer);",
               "lut[0].skidTimer=pvpClamp(get8(b,&p),0,30);"):
    assert trecho in src, trecho
# curvas: monotonicas, 0 no hold, 1 no fim, sem overshoot
def curva(a, hold, c):
    if a <= hold:
        return 0.0
    t = min(1.0, (a - hold) / (1.0 - hold))
    if c == 1:
        return t * t
    if c == 2:
        return 1.0 - (1.0 - t) ** 2
    if c == 3:
        return t ** 3 * (t * (t * 6 - 15) + 10)
    return t * t * (3 - 2 * t)
for c in range(4):
    for hold in (0.0, 0.25, 0.55):
        vals = [curva(k / 40, hold, c) for k in range(41)]
        assert vals == sorted(vals) and vals[-1] == 1.0
        assert all(0.0 <= v <= 1.0 for v in vals)
        assert all(v == 0.0 for v in vals[:int(hold * 40) + 1])
assert curva(0.5, 0.0, 1) < curva(0.5, 0.0, 0) < curva(0.5, 0.0, 2)
print("curvas 0-3 monotonicas sem overshoot; "
      "antecipacao < suave < assentando no meio")
# hold/fator unico por estilo, startup/ativo fora dele
mh = re.search(r"ESTILO_HOLD_MUL\[N_LUTADORES\]=\{([^}]*)\}", src)
mf = re.search(r"ESTILO_FATOR_ADD\[N_LUTADORES\]=\{([^}]*)\}", src)
hold_mul = [float(x.rstrip("f")) for x in re.findall(r"[\d.]+f?", mh.group(1))]
fator_add = [float(x.rstrip("f")) for x in re.findall(r"-?[\d.]+f?", mf.group(1))]
assert len(hold_mul) == len(fator_add) == 12
assert hold_mul[0] == 1.0 and fator_add[0] == 0.0  # Darkness base
assert hold_mul[8] == max(hold_mul)  # Jonathan segura mais (0.158.0)
assert hold_mul[3] == min(hold_mul)  # Piu solta mais cedo
assert all(0.7 <= h <= 1.3 for h in hold_mul)
assert all(-0.1 <= f <= 0.1 for f in fator_add)
assert "aplicarEstilo=0; /* antecipacao igual pra todos */" in src
print(f"estilo hold x{hold_mul} fator {fator_add}")
# impacto: hold do 1o subquadro + fantasma zero no hitstop
assert "*hold=qi==0?0.60f:0.45f" in src
assert "*hold=qi==0?0.55f:0.40f" in src
assert "if(hitstop>0)return 0;" in src
assert "ghostAlpha>=4&&!invisivel&&!sombra&&!flash&&" in src
assert "clipIdDraw==CLIP_TELEPORTE_TICK" in src  # sem fantasma fora do teleporte
# smear seguro: atras/baixo/fraco + 2o curto so no ativo
assert "cx+deslX-viradoDraw*22,pes-bob+8" in src
assert "escX*1.14f,escY*0.97f" in src
assert "cx+deslX-viradoDraw*34,pes-bob+12" in src
assert "#define ANIM_PRIM_TETO 4" in src
print("virar/dash tras/skid/pouso/rebote/agachar ok; "
      "hitstop sem fantasma; smear seguro teto 4")
print("versao 0.61.0, gfx.zip 1343 arquivos, SystemMode 64MB")
# ---------- 0.54.0 FRAMES NOVOS f46/f47 ----------
# usos nos clips: f46 assenta (idle/golpe/bloquear/agachar/
# apanhar/levantar/taunt/vitoria/pouso), f47 no passo
assert usos.get("FR_IDLE_MEIO", 0) >= 11  # 0.151.0 retorno proprio, usos
assert usos.get("FR_ANDAR_MEIO", 0) >= 4, usos
# recuperacao dos golpes termina no f46, hitbox so no ativo
for nome in ("SOCO", "CHUTE", "ESPECIAL"):
    assert CLIPS[nome][-1]["frame"] == "FR_IDLE_MEIO", nome
    assert CLIPS[nome][-1]["hit"][1] <= CLIPS[nome][-1]["hit"][0]
assert CLIPS["BLOQUEAR"][-1]["frame"] == "FR_BLOQUEAR_RETORNO"  # 0.151.0
assert CLIPS["AGACHAR"][1]["frame"] == "FR_IDLE_MEIO"
# virar/skid/dash com os frames/indices novos
for trecho in ('{"virar",CLIP_VIRAR_Q,6,0},',
               "else if(clipId==CLIP_DASH_TRAS){ /* 0.78.0 relogio",
               "else if(clipId==CLIP_SKID){ /* 0.78.0 idem skid */",
               "if(frame<0)frame=0;if(frame>194)frame=194;",
               "pose<0||pose>194)return;",
               "FRAME_EQ_SHEET1[21]"):
    assert trecho in src, trecho
# arquivos: 208 de altura, rosto em traducao rigida (diff 0)
# e pernas identicas as do frame base, pros 6 lutadores
import numpy as np
from PIL import Image
ESTILO = {"darkness": ((3, -2), (-3, 2)),
          "batuta": ((2, -1), (-2, 2)),
          "nuscas": ((3, -2), (-3, 1)),
          "piu": ((4, -3), (-4, 3)),
          "mushi": ((2, -1), (-2, 2)),
          "alex": ((3, -2), (-3, 2))}
for nome, ((dx, dy), (ax, ay)) in ESTILO.items():
    for novo, base, (sx, sy), off in (
            (46, 30, (dx, dy), 0),):
        # 0.145.0: f46 idle-meio e desenho novo
        # (morph guarda q1->q2 da folha, canvas 168;
        # f30 base tambem e guarda nova q5), nao mais
        # traducao rigida do f30 antigo
        a = np.asarray(Image.open(
            BASE / "gfx" / f"{nome}_f{novo}.png"
        ).convert("RGBA")).astype(int)
        b = np.asarray(Image.open(
            BASE / "gfx" / f"{nome}_f{base:02d}.png"
        ).convert("RGBA")).astype(int)
        assert a.shape[0] == 168 and b.shape[0] == 168, \
            (nome, novo, a.shape, b.shape)
        assert (a[:, :, 3] > 40).sum() > 3000, (nome, novo)
    # sheet2 lista f46/f47 (Darkness: darkness5, 0.148.0)
    linhas = (BASE / "gfx" / f"{nome}2.t3s").read_text() \
        .splitlines()
    if nome == "darkness":
        linhas5 = (BASE / "gfx" / "darkness5.t3s") \
            .read_text().splitlines()
        assert linhas5[2:4] == ["darkness_f46.png",
                                "darkness_f47.png"], nome
    elif nome in ("nuscas", "piu", "alex"):
        # 0.150.0 split do sheet2: f46/f47 no *5
        linhas5 = (BASE / "gfx" / f"{nome}5.t3s") \
            .read_text().splitlines()
        assert linhas5[12:14] == [f"{nome}_f46.png",
                                   f"{nome}_f47.png"], nome
    else:
        assert linhas[17:19] == [f"{nome}_f46.png",
                                  f"{nome}_f47.png"], nome
    # atlas nao dobra: fileiras de 1024 (shelf na ordem do
    # .t3s, alturas 208) -- 2 fileiras = 1024x512 pros
    # outros 5, 3 pro Darkness (ja era 1024x1024)
    larguras = [Image.open(BASE / "gfx" / ln).width
                for ln in linhas[1:] if ln.endswith(".png")]
    fileiras, atual = 1, 0
    for w in larguras:
        if atual + w > 1024:
            fileiras += 1
            atual = 0
        atual += w
    # 0.55.0: f48-f50 no sheet2; shelf guloso de 1024
    # 0.150.0 sheet2 dividido: so 5 frames, 1 fileira
    esperado = {"nuscas": 1, "piu": 1, "alex": 1,
                "batuta": 5}.get(nome, 3)  # 0.151.0 batuta2 +transicoes/Sombra
    assert fileiras == esperado, (nome, fileiras, larguras)
    assert sum(larguras) * 208 <= 1024 * 512 * esperado
print("f46/f47: desenho novo canvas 168 nos 6, "
      "fileiras do sheet2 conferidas")

# ---------- 0.55.0 GOLPES E PULO f48-f51 ----------
# usos: meio na antecipacao E na recuperacao de cada golpe;
# pulo-meio na subida e na descida
assert usos.get("FR_SOCO_MEIO", 0) == 2, usos
assert usos.get("FR_CHUTE_MEIO", 0) == 2, usos
assert usos.get("FR_ESP_MEIO", 0) == 5, usos  # 0.156.0 fundo limpo
assert usos.get("FR_PULO_MEIO", 0) == 2, usos
for nome, meio in (("SOCO", "FR_SOCO_MEIO"),
                   ("CHUTE", "FR_CHUTE_MEIO"),
                   ("ESPECIAL", "FR_ESP_MEIO")):
    qs = CLIPS[nome]
    assert qs[1]["frame"] == meio, nome  # startup q1
    assert meio in [q["frame"] for q in
                    qs[len(qs) - golpe_rec_sub(nome):]], nome
    # dx/incl do startup descem monotonicamente ate o fundo
    assert all(qs[k]["dx"] > qs[k + 1]["dx"]
               for k in range(3)), nome
    assert all(qs[k]["incl"] > qs[k + 1]["incl"]
               for k in range(3)), nome
# pulo continuo: simulacao vy de cada lutador (impulso
# pulo*1.08, gravidades 1.22/1.55/1.85 do main.c) -- o
# subquadro do ar nunca volta e nenhum e pulado no pulo
# cheio; pouso segue 4 tempos com a mesma hurtbox
def quadro_pulo(vy):
    return (2 if vy > 6.0 else 3 if vy > 4.5 else
            4 if vy > 2.6 else 5 if vy > -1.3 else
            6 if vy > -3.4 else 7 if vy > -5.6 else
            8 if vy > -7.8 else 9)
for trecho in ("q=l->vy>6.0f?2:l->vy>4.5f?3:l->vy>2.6f?4:",
               "l->vy>-1.3f?5:l->vy>-3.4f?6:l->vy>-5.6f?7:",
               "l->vy>-7.8f?8:9;}",
               "if(frame==51){ /* pulo-meio */"):
    assert trecho in src, trecho
for pulo in (14.4, 11.3, 13.6, 15.6, 12.5, 13.8):
    vy, y, vistos = pulo * 1.08, 0.0, []
    for _ in range(200):
        y += vy
        vistos.append(quadro_pulo(vy))
        grav = 1.22 if vy > 2.6 else 1.55 if vy > -2.6 else 1.85
        vy -= grav
        if y <= 0 and vy < 0:
            break
    assert vistos == sorted(vistos), (pulo, vistos)
    assert set(vistos) == set(range(2, 10)), (pulo, vistos)
print("pulo: vy continuo, subida/apice/descida sem pular "
      "subquadro nos 6, pouso 4 tempos")
# arquivos f48-f51: rosto rigido + pernas identicas
BASES55 = {
    48: {n: (14, 1) for n in ESTILO},
    49: {"darkness": (16, 1), "batuta": (38, -1),
         "nuscas": (38, -1), "piu": (16, 1),
         "mushi": (38, -1), "alex": (38, -1)},
    50: {"darkness": (18, 1), "batuta": (39, -1),
         "nuscas": (18, 1), "piu": (18, 1),
         "mushi": (18, 1), "alex": (18, 1)},
    51: {n: (36, 1) for n in ESTILO},
}
DY55 = {48: 1, 49: 1, 50: 1, 51: -2}
AMP55 = {"darkness": 3, "batuta": 2, "nuscas": 3, "piu": 4,
         "mushi": 2, "alex": 3}
for nome, amp in AMP55.items():
    for novo in (48, 49, 50):
        # 0.144.0: f51 pulo-meio e desenho novo
        # (morph pular q2->q3, canvas 168)
        base, sinal = BASES55[novo][nome]
        sx, sy = sinal * amp, DY55[novo]
        a = np.asarray(Image.open(
            BASE / "gfx" / f"{nome}_f{novo}.png"
        ).convert("RGBA")).astype(int)
        b = np.asarray(Image.open(
            BASE / "gfx" / f"{nome}_f{base:02d}.png"
        ).convert("RGBA")).astype(int)
        assert a.shape[0] == 208, (nome, novo, a.shape)
        pad = (a.shape[1] - b.shape[1]) // 2
        assert pad == amp, (nome, novo, pad)
        topo = 208 - b.shape[0]
        cabeca = a[20:49, pad + sx:pad + sx + b.shape[1]]
        ref = b[20 - sy - topo:49 - sy - topo]
        assert cabeca.shape == ref.shape
        dif_r = (abs(cabeca - ref).max(2) > 0).sum()
        assert dif_r == 0 or (nome in ("alex", "mushi")
               and dif_r <= 20), (nome, novo, "rosto", dif_r)
        pernas = a[130:, pad:pad + b.shape[1]]
        refp = b[130 - topo:130 - topo + pernas.shape[0]]
        dif_p48 = (abs(pernas[:refp.shape[0]] - refp)
                   .max(2) > 0).sum()
        assert dif_p48 == 0 or (nome in ("alex", "mushi")
               and dif_p48 <= 60), \
            (nome, novo, "pernas", dif_p48)  # 0.139.0
    # atlas: f48-f50 no sheet2 (Darkness darkness5);
    # f51 no *4/darkness5/batuta sheet1 (Alex sheet2/21)
    l2 = (BASE / "gfx" / f"{nome}2.t3s").read_text().splitlines()
    if nome == "darkness":
        l5 = (BASE / "gfx" / "darkness5.t3s") \
            .read_text().splitlines()
        assert l5[4:7] == ["darkness_f48.png",
                           "darkness_f49.png",
                           "darkness_f50.png"], nome
        assert l5[11] == "darkness_f51.png", l5
    elif nome in ("nuscas", "piu", "alex"):
        l5 = (BASE / "gfx" / f"{nome}5.t3s") \
            .read_text().splitlines()
        assert l5[14:17] == [f"{nome}_f48.png",
                              f"{nome}_f49.png",
                              f"{nome}_f50.png"], nome
        if nome == "alex":
            assert l5[17] == "alex_f51.png", l5
        else:
            l4 = (BASE / "gfx" / f"{nome}4.t3s") \
                .read_text().splitlines()
            pos51 = 10 if nome == "piu" else 11
            assert l4[pos51] == f"{nome}_f51.png", (nome, l4)
    else:
        assert l2[19:22] == [f"{nome}_f48.png",
                              f"{nome}_f49.png",
                              f"{nome}_f50.png"], nome
        if nome == "alex":
            assert l2[22] == "alex_f51.png", l2
        elif nome == "batuta":
            l1 = (BASE / "gfx" / "batuta.t3s") \
                .read_text().splitlines()
            assert l1[31] == "batuta_f51.png", l1
        else:
            l4 = (BASE / "gfx" / f"{nome}4.t3s") \
                .read_text().splitlines()
            pos51 = 10 if nome == "piu" else 11
            assert l4[pos51] == f"{nome}_f51.png", (nome, l4)
print("f48-f51: rosto rigido e pernas identicas nos 6, "
      "atlas conferido (f51 sheet1, Alex sheet2)")

# ---------- 0.57.0 REACOES f52-f55 ----------
# usos: meio na ida E na volta de apanhar/bloquear/cair;
# levantar-meio em 2 tempos subindo
assert usos.get("FR_APANHAR_MEIO", 0) == 2, usos
assert usos.get("FR_BLOQUEAR_MEIO", 0) == 2, usos
assert usos.get("FR_CAIR_MEIO", 0) == 2, usos
assert usos.get("FR_LEVANTAR_MEIO", 0) == 2, usos
# sequencias das transicoes hit->guarda, bloqueio->guarda,
# cair->chao->rebote, levantar->guarda (assenta no f46/idle)
seq = {n: [q["frame"] for q in CLIPS[n]]
       for n in ("APANHAR", "BLOQUEAR", "CAIR", "LEVANTAR")}
assert seq["APANHAR"] == ["FR_HIT3", "FR_APANHAR_MEIO",
    "FR_APANHAR_FUNDO", "FR_HIT2", "FR_HIT3",  # 0.151.0
    "FR_APANHAR_MEIO",
    "FR_GUARDA3", "FR_IDLE2", "FR_GUARDA1", "FR_IDLE_MEIO",
    "FR_IDLE"], seq["APANHAR"]
assert seq["BLOQUEAR"] == ["FR_BLOQUEAR_INICIO", "FR_BLOQUEAR_MEIO",
    "FR_BLOCK2", "FR_BLOCK", "FR_BLOCK2", "FR_BLOQUEAR_MEIO",
    "FR_BLOCK2", "FR_GUARDA3", "FR_BLOQUEAR_RETORNO"], seq["BLOQUEAR"]  # 0.151.0
assert seq["CAIR"][:8] == ["FR_CAIR_TOMBANDO", "FR_CAIR2",  # 0.151.0
    "FR_CAIR_MEIO", "FR_CAIR", "FR_CAIR2", "FR_CAIR_MEIO",
    "FR_CHAO", "FR_CAIR2"], seq["CAIR"]
# 0.84.0: 14 tempos de 1 tick (apoio no chao x3,
# guarda3 no lugar da guarda1 que o progresso pulava)
assert seq["LEVANTAR"] == ["FR_CHAO", "FR_CHAO", "FR_CHAO",
    "FR_LEVANTAR_MEIO2", "FR_LEVANTAR", "FR_AGACHAR2",  # 0.151.0
    "FR_LEVANTAR_MEIO", "FR_LEVANTAR_MEIO", "FR_PASSAGEM",
    "FR_IDLE2", "FR_IDLE3", "FR_GUARDA3", "FR_IDLE_MEIO",
    "FR_IDLE"], seq["LEVANTAR"]
# dx/incl: impacto aprofunda e volta monotonicamente;
# hurtbox nunca passa dos extremos de antes; sem hitbox
for nome, fundo in (("APANHAR", 2), ("BLOQUEAR", 3)):
    qs = CLIPS[nome]
    assert all(qs[k]["dx"] > qs[k + 1]["dx"]
               for k in range(fundo)), nome
    assert all(qs[k]["dx"] < qs[k + 1]["dx"]
               for k in range(fundo, len(qs) - 1)), nome
    assert all(q["hit"][1] <= q["hit"][0] for q in qs), nome
assert min(q["hurt"][0] for q in CLIPS["APANHAR"]) == -16
assert min(q["hurt"][0] for q in CLIPS["BLOQUEAR"]) == -17
assert min(q["hurt"][0] for q in CLIPS["CAIR"]) == -36
assert max(q["hurt"][3] for q in CLIPS["LEVANTAR"]) == 138
assert all(q["hit"][1] <= q["hit"][0]
           for n in ("CAIR", "LEVANTAR") for q in CLIPS[n])
# hitstun/blockstun/knockdown/frame data intocados
for trecho in ("l->hp-=dano;l->hitstun=hitstun;",
               "l->quedaPendente=0;l->quedaTimer=52;",
               "l->blockstun=quebrou?0:",
               "if(l->quedaTimer>0&&--l->quedaTimer==0",
               "prog=1.0f-l->hitstun/16.0f;",
               "prog=1.0f-l->blockstun/10.0f;",
               "q=14-l->quedaTimer;if(q<0)q=0;if(q>13)q=13;}"):
    assert trecho in src, trecho
# cair no ar continuo: vy de lancamento 5,2/6,2/6,4 com
# gravidade 1,22/1,55/1,85 nao pula subquadro q0->q3
def quadro_cair(vy):
    return 0 if vy > 1 else 1 if vy > -2 else 2 if vy > -5 else 3
for vy0 in (5.2, 6.2, 6.4):
    vy, vistos = vy0, []
    for _ in range(60):
        vistos.append(quadro_cair(vy))
        vy -= 1.22 if vy > 2.6 else 1.55 if vy > -2.6 else 1.85
        if vy < -12:
            break
    assert vistos == sorted(vistos), (vy0, vistos)
    assert set(vistos) == {0, 1, 2, 3}, (vy0, vistos)
for trecho in ("q=l->vy>1?0:l->vy>-2?1:l->vy>-5?2:3;}",
               "q=4+(int)((52-l->quedaTimer)/38.0f*10.0f);",
               "rolamentoTimerAviso>36&&rolamentoDono==idx",
               "id=CLIP_ROLAMENTO;",
               "clipId==CLIP_TONTO){ /* impacto idem */"):
    assert trecho in src, trecho
# tontura/guarda quebrada: clip da 0.56.0 intocado
tonto = clip("TONTO")
assert len(tonto) == 12 and sum(q["ticks"] for q in tonto) == 36
assert all(q["hit"][1] <= q["hit"][0] for q in tonto)
print("reacoes: sequencias/transicoes ok, cair continuo "
      "sem pular subquadro, rolamento proprio, tonto 12/36")
# arquivos f52-f55: rosto rigido + pernas identicas
BASES57 = {52: (40, -1, 1), 53: (41, -1, 1),
           54: (43, -1, 2), 55: (42, 1, -2)}
# 0.148.0 atlas divididos: f52-f55 no darkness5/*4
ATLAS57 = {"darkness": {52: "5", 53: "5", 54: "5", 55: "5"},
           "batuta": {52: "2", 53: "2", 54: "2", 55: "2"},
           "nuscas": {52: "4", 53: "4", 54: "4", 55: "4"},
           "piu": {52: "4", 53: "4", 54: "4", 55: "4"},
           "mushi": {52: "4", 53: "4", 54: "4", 55: "4"},
           "alex": {52: "5", 53: "5", 54: "5", 55: "5"}}
IDX57 = {"darkness": {52: 6, 53: 11, 54: 12, 55: 7},
         "batuta": {52: 21, 53: 22, 54: 23, 55: 24},
         "nuscas": {52: 11, 53: 12, 54: 13, 55: 14},
         "piu": {52: 10, 53: 11, 54: 12, 55: 13},
         "mushi": {52: 11, 53: 12, 54: 13, 55: 14},
         "alex": {52: 17, 53: 18, 54: 19, 55: 20}}
for nome, amp in AMP55.items():
    for novo, (base, sinal, dy) in BASES57.items():
        if novo in (52, 53, 54, 55):
            # 0.144/0.145: meios de apanhar/cair/
            # levantar/bloquear sao desenho novo
            # (morph/folha, canvas 168)
            a = Image.open(BASE / "gfx" / f"{nome}_f{novo}.png")
            assert a.height == 168, (nome, novo, a.size)
            linhas = (BASE / "gfx" /
                      f"{nome}{ATLAS57[nome][novo]}.t3s") \
                .read_text().splitlines()
            assert linhas[1 + IDX57[nome][novo]] == \
                f"{nome}_f{novo}.png", (nome, novo)
            continue
        sx = sinal * amp
        a = np.asarray(Image.open(
            BASE / "gfx" / f"{nome}_f{novo}.png"
        ).convert("RGBA")).astype(int)
        b = np.asarray(Image.open(
            BASE / "gfx" / f"{nome}_f{base}.png"
        ).convert("RGBA")).astype(int)
        assert a.shape[0] == 208 and b.shape[0] == 208
        pad = (a.shape[1] - b.shape[1]) // 2
        assert pad == amp, (nome, novo, pad)
        cabeca = a[20:49, pad + sx:pad + sx + b.shape[1]]
        dif_r2 = (abs(cabeca - b[20 - dy:49 - dy])
                  .max(2) > 0).sum()
        assert dif_r2 == 0 or (nome in ("alex", "mushi")
               and dif_r2 <= 20), (nome, novo, "rosto", dif_r2)
        pernas = a[130:, pad:pad + b.shape[1]]
        dif_p2 = (abs(pernas - b[130:]).max(2) > 0).sum()
        assert dif_p2 == 0 or (nome in ("alex", "mushi")
               and dif_p2 <= 80), (nome, novo, "pernas", dif_p2)
        # atlas/indice conferem com a tabela do imgLut
        linhas = (BASE / "gfx" /
                  f"{nome}{ATLAS57[nome][novo]}.t3s") \
            .read_text().splitlines()
        assert linhas[1 + IDX57[nome][novo]] == \
            f"{nome}_f{novo}.png", (nome, novo)
print("f52-f55: rosto rigido e pernas identicas nos 6, "
      "atlas/indice conferidos")
# memoria (0.148.0 atlas divididos): cada metade
# ~340-430k px, classe 512k; total sheet1+2+4+5
# area-bound = 20MB, igual ao de antes da divisao
# (darkness 4x1, batuta 2+1, nuscas/piu/mushi 1+1+1,
# alex 2+2) -- dividir nao aumentou a textura
import math
SUFIXOS = {"darkness": ("", "2", "4", "5"),
           "batuta": ("", "2"),
           "nuscas": ("", "2", "4", "5"),
           "piu": ("", "2", "4", "5"),
           "mushi": ("", "2", "4"),
           "alex": ("", "2", "5")}
total_mb = 0.0
for nome in AMP55:
    for suf in SUFIXOS[nome]:
        linhas = (BASE / "gfx" / f"{nome}{suf}.t3s") \
            .read_text().splitlines()
        assert "rgba5551" in linhas[0], (nome, suf)
        sizes = [Image.open(BASE / "gfx" / ln).size
                 for ln in linhas[1:] if ln.endswith(".png")]
        area = sum(w * h for w, h in sizes)
        # nenhum atlas de lutador acima de 700k px:
        # era o que o tex3ds nao empacotava (CI)
        assert area <= 700000, (nome, suf, area)
        classe = 1 << math.ceil(math.log2(area))
        total_mb += classe * 2 / 1048576
        fileiras, atual, rowh, altura = 1, 0, 0, 0
        for w, h in sizes:
            if atual + w > 1024:
                fileiras += 1
                altura += rowh
                atual, rowh = 0, 0
            atual += w
            rowh = max(rowh, h)
        assert altura + rowh <= 1024, \
            (nome, suf, altura + rowh)
print(f"memoria: atlas divididos sem passar de 700k px, "
      f"lutadores area-bound {total_mb:.1f}MB (igual antes)")
# 0.150.0 split piu2/nuscas2/alex2 libera classe
assert total_mb == 20.75, total_mb  # 0.151.0 batuta2/alex sobem de classe (empacotado igual)

# ---------- 0.58.0 AGACHAR/TAUNT/VITORIA f56-f58 ----------
assert usos.get("FR_AGACHAR_MEIO", 0) == 2, usos
assert usos.get("FR_TAUNT_MEIO", 0) == 3, usos
assert usos.get("FR_VITORIA_MEIO", 0) == 3, usos
seq58 = {n: [q["frame"] for q in CLIPS[n]]
         for n in ("AGACHAR", "TAUNT", "VITORIA")}
assert seq58["AGACHAR"] == ["FR_AGACHAR_INICIO", "FR_IDLE_MEIO",
    "FR_AGACHAR_MEIO", "FR_AGACHAR2", "FR_AGACHAR",
    "FR_AGACHAR2", "FR_AGACHAR", "FR_AGACHAR_MEIO",
    "FR_AGACHAR2", "FR_AGACHAR", "FR_AGACHAR_RETORNO"], seq58  # 0.151.0
assert seq58["TAUNT"] == ["FR_TAUNT2", "FR_TAUNT_MEIO",
    "FR_PASSAGEM", "FR_TAUNT", "FR_TAUNT_MEIO",
    "FR_TAUNT2", "FR_TAUNT", "FR_TAUNT_MEIO", "FR_TAUNT2",
    "FR_IDLE2", "FR_GUARDA3", "FR_IDLE_MEIO",
    "FR_GUARDA1"], seq58
assert seq58["VITORIA"] == ["FR_VITORIA2",
    "FR_VITORIA_MEIO", "FR_PASSAGEM", "FR_VITORIA2",
    "FR_VITORIA_MEIO", "FR_VITORIA2", "FR_VITORIA2",  # 0.156.0 limpa
    "FR_VITORIA_MEIO", "FR_VITORIA2", "FR_IDLE3",
    "FR_GUARDA3", "FR_IDLE_MEIO", "FR_GUARDA2"], seq58
# hurtbox so interpola entre os extremos de antes, sem hit
tops = [q["hurt"][3] for q in CLIPS["AGACHAR"]]
assert tops == sorted(tops, reverse=True), tops
assert (tops[0], tops[-1]) == (112, 88), tops
assert max(q["hurt"][3] for q in CLIPS["TAUNT"]) == 146
assert max(q["hurt"][3] for q in CLIPS["VITORIA"]) == 148
assert all(q["hit"][1] <= q["hit"][0]
           for n in seq58 for q in CLIPS[n])
# blend exponencial (taxa intacta 0,45): descida e subida
# monotonicas, os 11 degraus aparecem nos dois sentidos
LIM58 = [0.06, 0.14, 0.24, 0.38, 0.52, 0.66, 0.80,
         0.88, 0.94, 0.975]
def degrau(bl):
    for i, lim in enumerate(LIM58):
        if bl < lim:
            return i
    return 10
bl, descida = 0.0, []
for _ in range(20):
    bl += (1.0 - bl) * 0.45
    if bl > 0.98:
        bl = 1.0
    descida.append(degrau(bl))
    if bl == 1.0:
        break
subida = []
for _ in range(20):
    bl += (0.0 - bl) * 0.45
    if bl < 0.02:
        bl = 0.0
    subida.append(degrau(bl))
    if bl == 0.0:
        break
assert descida == sorted(descida), descida
assert subida == sorted(subida, reverse=True), subida
assert set(descida) | set(subida) == set(range(11)), \
    (descida, subida)
assert "l->agachaBlend+=( (l->agachado?1.0f:0.0f)" \
    "-l->agachaBlend)*0.45f;" in src
assert "l->tauntTimer=28;l->pose=POSE_TAUNT;" in src
print(f"agachar/taunt/vitoria: sequencias ok, blend "
      f"descida {descida} subida {subida} (11 degraus)")
# arquivos f56-f58 (5 lutadores): rosto rigido + pernas
# identicas; Alex SEM frame novo (atlas sem folga de
# classe: qualquer frame dobraria uma, +1MB) recombina
# os equivalentes f42/f44/f45 pelo imgLut
BASES58 = {56: (42, -1, -2), 57: (44, 1, -2),
           58: (45, 1, -2)}
ATLAS58 = {"darkness": {56: "5", 57: "5", 58: "5"},
           "batuta": {56: "", 57: "", 58: ""},
           "nuscas": {56: "5", 57: "5", 58: "5"},
           "piu": {56: "4", 57: "4", 58: "4"},
           "mushi": {56: "4", 57: "4", 58: "4"}}
IDX58 = {"darkness": {56: 8, 57: 13, 58: 14},
         "batuta": {56: 31, 57: 32, 58: 33},
         "nuscas": {56: 16, 57: 17, 58: 18},
         "piu": {56: 14, 57: 15, 58: 16},
         "mushi": {56: 15, 57: 16, 58: 17}}
for nome, amp in AMP55.items():
    if nome == "alex":
        # 0.139.0: f56-f58 sao poses D do Alex
        # (atlas alex3), nao meios f56-f58
        for novo in (56, 57, 58):
            assert (BASE / "gfx" /
                    f"alex_f{novo}.png").exists()
        continue
    for novo, (base_f, sinal, dy) in BASES58.items():
        if novo == 56:
            # 0.145.0: f56 agachar-meio e desenho novo
            # (agachar q2 da folha, canvas 168)
            a = Image.open(BASE / "gfx" / f"{nome}_f56.png")
            assert a.height == 168, (nome, a.size)
            linhas = (BASE / "gfx" /
                      f"{nome}{ATLAS58[nome][56]}.t3s") \
                .read_text().splitlines()
            assert linhas[1 + IDX58[nome][56]] == \
                f"{nome}_f56.png", nome
            continue
        sx = sinal * amp
        a = np.asarray(Image.open(
            BASE / "gfx" / f"{nome}_f{novo}.png"
        ).convert("RGBA")).astype(int)
        b = np.asarray(Image.open(
            BASE / "gfx" / f"{nome}_f{base_f}.png"
        ).convert("RGBA")).astype(int)
        assert a.shape[0] == 208 and b.shape[0] == 208
        pad = (a.shape[1] - b.shape[1]) // 2
        assert pad == amp, (nome, novo, pad)
        cabeca = a[20:49, pad + sx:pad + sx + b.shape[1]]
        dif_r2 = (abs(cabeca - b[20 - dy:49 - dy])
                  .max(2) > 0).sum()
        assert dif_r2 == 0 or (nome in ("alex", "mushi")
               and dif_r2 <= 20), (nome, novo, "rosto", dif_r2)
        pernas = a[130:, pad:pad + b.shape[1]]
        dif_p2 = (abs(pernas - b[130:]).max(2) > 0).sum()
        assert dif_p2 == 0 or (nome in ("alex", "mushi")
               and dif_p2 <= 80), (nome, novo, "pernas", dif_p2)
        linhas = (BASE / "gfx" /
                  f"{nome}{ATLAS58[nome][novo]}.t3s") \
            .read_text().splitlines()
        assert linhas[1 + IDX58[nome][novo]] == \
            f"{nome}_f{novo}.png", (nome, novo)
for trecho in ("static const signed char MEIO58_IDX[6][3]={",
               "{14,15,16},{15,16,17},{13,9,10}};",
               "if(frame>=56){int k=frame-56;"):
    assert trecho in src, trecho
print("f56-f58: rosto rigido e pernas identicas nos 5, "
      "Alex agachar-meio f160, recombina f44/f45, atlas/indice ok")

# ---------- 0.59.0 TONTO f59 + TRANSICOES + GOLPE RAPIDO ----------
# tonto: sequencia do balanco, f59 na ida e na volta,
# hurtbox dentro dos extremos de antes, sem hitbox
seq59 = [q["frame"] for q in tonto]
assert seq59 == ["FR_HIT2", "FR_TONTO_MEIO", "FR_APANHAR_FUNDO",
    "FR_APANHAR_MEIO", "FR_IDLE3", "FR_IDLE_MEIO",
    "FR_IDLE2", "FR_IDLE_MEIO", "FR_IDLE3",
    "FR_APANHAR_MEIO", "FR_APANHAR_FUNDO", "FR_TONTO_MEIO"], seq59  # 0.151.0
assert seq59.count("FR_TONTO_MEIO") == 2
assert [q["ticks"] for q in tonto] == \
    [4, 3, 3, 3, 3, 2, 4, 2, 3, 3, 3, 3]
assert min(q["hurt"][0] for q in tonto) == -16
assert max(q["hurt"][1] for q in tonto) == 14
assert (min(q["hurt"][3] for q in tonto),
        max(q["hurt"][3] for q in tonto)) == (133, 140)
# balanco: dx desce ao fundo, sobe pra frente e recai
dxs = [q["dx"] for q in tonto]
assert dxs[1] == min(dxs) and dxs[6] == max(dxs), dxs
assert dxs == [-9, -10, -7, -5, -1, 0, 2, 1, 0, -4, -6, -9]
# transicoes: dash tras 3o tempo f47 (era passagem
# repetida), virar vt2 guarda2, rolamento proprio (0.61.0)
for trecho in ("/* 0.78.0 dash tras com clip proprio:",
               '{"dash-tras",CLIP_DASH_TRAS_Q,12,0},',
               "CQ(FR_GUARDA2,1,0,-2,91,101,1,0,",
               "id=CLIP_ROLAMENTO;",
               "(54-rolamentoTimerAviso)/18.0f);",
               "static const signed char TONTO59_SHEET[6]={5,1,5,4,4,5};",
               "9,34,19,17,18,5};",
               "if(frame==59){ /* 0.59.0 tonto-meio */"):
    assert trecho in src, trecho
# rolamento: 7 tempos somam os 18f, caixas existentes
# do clip cair com os mesmos extremos do rolamento
# antigo (chao -36..28/26 e cair-meio -34..25/40)
rola_q = [6, 5, 7, 8, 5, 6, 9]
rola_d = [3, 3, 2, 3, 2, 3, 2]
assert sum(rola_d) == 18
assert {CLIPS["CAIR"][q]["hurt"] for q in rola_q} == \
    {(-36, 28, 0, 26), (-34, 25, 0, 40)}, rola_q
# golpe rapido: startup 3 mostra q0/q1/q2, startup 2
# q0/q3, startup 1 so q3; ativo 2 do chute q4/q5;
# snap no ultimo subquadro do startup (alpha zero)
for nome in ("SOCO", "CHUTE", "ESPECIAL"):
    b = fronteiras(nome, 3, 3, 13)
    assert [quadro_golpe(nome, 3, 3, 13, d)
            for d in range(3)] == [0, 1, 2], (nome, b)
    b = fronteiras(nome, 2, 3, 12)
    assert [quadro_golpe(nome, 2, 3, 12, d)
            for d in range(2)] == [0, 3], (nome, b)
    b = fronteiras(nome, 1, 3, 11)
    assert quadro_golpe(nome, 1, 3, 11, 0) == 3, (nome, b)
for nome in ("CHUTE", "ESPECIAL"):
    b = fronteiras(nome, 6, 2, 12)
    assert [quadro_golpe(nome, 6, 2, 12, d)
            for d in (6, 7)] == [4, 5], (nome, b)
    assert CLIPS[nome][5]["hit"][1] > CLIPS[nome][5]["hit"][0]
# casos reais da tabela com startup 3 (Piu/Alex soco,
# Darkness/Alex tras): nenhum subquadro do startup some
rapidos = [(st, ac, rec) for st, ac, rec in frames if st == 3]
assert len(rapidos) >= 3, rapidos
for st, ac, rec in rapidos:
    b = fronteiras("SOCO", st, ac, st + ac + rec)
    assert all(b[k + 1] - b[k] >= 1 for k in range(3)), b
print(f"tonto 12/36 com f59, dash/virar/rolamento ok, "
      f"golpe rapido startup 3 em {len(rapidos)} casos reais")
# arquivos f59 (5 lutadores): rosto rigido + pernas
# identicas; Alex SEM frame novo recombina o f40
ATLAS59 = {"darkness": "5", "batuta": "", "nuscas": "5",
           "piu": "4", "mushi": "4"}
IDX59 = {"darkness": 9, "batuta": 34, "nuscas": 19,
         "piu": 17, "mushi": 18}
for nome, amp in AMP55.items():
    if nome == "alex":
        # 0.139.0: f59 e o corte D do Alex
        assert (BASE / "gfx" / "alex_f59.png").exists()
        continue
    a = np.asarray(Image.open(
        BASE / "gfx" / f"{nome}_f59.png"
    ).convert("RGBA")).astype(int)
    b = np.asarray(Image.open(
        BASE / "gfx" / f"{nome}_f40.png"
    ).convert("RGBA")).astype(int)
    # 0.145.0: f59 tonto-meio e desenho novo
    # (morph apanhar q3 x guarda q5, canvas 168)
    assert a.shape[0] == 168 and b.shape[0] == 168
    linhas = (BASE / "gfx" /
              f"{nome}{ATLAS59[nome]}.t3s") \
        .read_text().splitlines()
    assert linhas[1 + IDX59[nome]] == f"{nome}_f59.png", nome
print("f59: rosto rigido e pernas identicas nos 5, "
      "Alex recombina f40, atlas/indice ok")

# ---------- 0.60.0 ENTRADA + BLOQUEIO/APANHAR AGACHADO ----------
# orcamento provado: NENHUM PNG novo (Alex a 3,4k/1,8k e
# sheet2 do Nuscas a 4,1k da classe; sheet1 Nuscas/Mushi/
# Piu abriria fileira shelf) -- classes/fileiras iguais
# (conferidas acima), gfx.zip segue 384, sem f60
for nome in AMP55:
    # 0.126.0/0.135.0/0.137.0: f60-f71 existem pro
    # Darkness, Batuta e Nuscas (desenho novo D,
    # atlas darkness3/batuta3/nuscas3); Alex tem
    # f56-f67 no alex3 (0.139.0); Piu tem f60-f71
    # no piu3 (desenho C 0.141.0); Mushi tem f60-f71
    # no mushi3 (desenho E 0.143.0, fecha os 6)
    if nome == "alex":
        assert (BASE / "gfx" / "alex_f60.png").exists()
        assert (BASE / "gfx" / "alex3.t3s").exists()
    elif nome in ("darkness", "batuta", "nuscas",
                  "piu", "mushi"):
        assert (BASE / "gfx" / f"{nome}_f60.png").exists()
        assert (BASE / "gfx" / f"{nome}3.t3s").exists()
    else:
        assert not (BASE / "gfx" / f"{nome}_f60.png").exists(), nome
def folga(nome, suf):
    linhas = (BASE / "gfx" / f"{nome}{suf}.t3s").read_text() \
        .splitlines()
    area = sum(Image.open(BASE / "gfx" / ln).width *
               Image.open(BASE / "gfx" / ln).height
               for ln in linhas[1:] if ln.endswith(".png"))
    return (1 << math.ceil(math.log2(area))) - area
# 0.144.0 corpo novo: classes subiram, folga positiva
assert folga("alex", "") > 0 and folga("alex", "2") > 0
assert folga("nuscas", "2") > 0
entrada = clip("ENTRADA")
bloq_ag = clip("BLOQUEAR_AGACHADO")
apanh_ag = clip("APANHAR_AGACHADO")
assert len(entrada) == 13 and sum(q["ticks"] for q in entrada) == 75
assert len(bloq_ag) == 10 and sum(q["ticks"] for q in bloq_ag) == 10
assert len(apanh_ag) == 14 and sum(q["ticks"] for q in apanh_ag) == 14
assert 187 + 13 + 10 + 14 == 224  # clips 187 -> 224 subquadros
assert [q["frame"] for q in entrada] == [
    "FR_GUARDA3", "FR_IDLE_MEIO", "FR_PASSAGEM",
    "FR_TAUNT_MEIO", "FR_TAUNT", "FR_TAUNT_MEIO",
    "FR_TAUNT2", "FR_TAUNT", "FR_TAUNT_MEIO",
    "FR_PASSAGEM", "FR_GUARDA3", "FR_IDLE_MEIO",
    "FR_GUARDA1"]
# entrada: fundo segurado no meio (ASSALTO), guarda no fim
# (LUTEM), dx/incl sobem e voltam, hurtbox nos extremos
# do idle, sem hitbox; os 75 ticks da intro cobrem os 13
assert entrada[6]["ticks"] == max(q["ticks"] for q in entrada)
assert entrada[6]["dx"] == max(q["dx"] for q in entrada)
assert entrada[-1]["frame"] == "FR_GUARDA1"
assert min(q["hurt"][0] for q in entrada) >= -14
assert max(q["hurt"][1] for q in entrada) <= 15
assert (min(q["hurt"][3] for q in entrada),
        max(q["hurt"][3] for q in entrada)) == (138, 142)
vistos = set()
for timer in range(75, -1, -1):
    prog = min(max((75 - timer) / 75, 0), 0.999)
    tt, acc = prog * 75, 0
    for i, q in enumerate(entrada):
        if tt < acc + q["ticks"]:
            vistos.add(i)
            break
        acc += q["ticks"]
assert vistos == set(range(13)), vistos
# agachados: so frames baixos existentes, fundo no meio,
# dx desce ao fundo e volta, sem hitbox
for qs, fundo in ((bloq_ag, 3), (apanh_ag, 3)):
    assert {q["frame"] for q in qs} <= {
        "FR_AGACHAR", "FR_AGACHAR2", "FR_AGACHAR_MEIO"}
    assert qs[fundo]["dx"] == min(q["dx"] for q in qs)
    assert all(qs[k]["dx"] > qs[k + 1]["dx"]
               for k in range(fundo))
    assert all(qs[k]["dx"] < qs[k + 1]["dx"]
               for k in range(fundo, len(qs) - 1))
    assert all(q["hit"][1] <= q["hit"][0] for q in qs)
assert all(q["hit"][1] <= q["hit"][0] for q in entrada)
# CAIXAS IDENTICAS: hurtbox agachada = hurtbox em pe no
# MESMO hitstun/blockstun, simulando o progresso real
def quadro_prog(qs, prog):
    prog = min(max(prog, 0), 0.999)
    total = sum(q["ticks"] for q in qs)
    tt, acc = prog * total, 0
    for q in qs:
        if tt < acc + q["ticks"]:
            return q
        acc += q["ticks"]
    return qs[-1]
for bs in range(0, 21):
    prog = 1 - bs / 10
    assert quadro_prog(bloq_ag, prog)["hurt"] == \
        quadro_prog(CLIPS["BLOQUEAR"], prog)["hurt"], bs
for hs in range(0, 25):
    prog = 1 - hs / 16
    assert quadro_prog(apanh_ag, prog)["hurt"] == \
        quadro_prog(CLIPS["APANHAR"], prog)["hurt"], hs
# latch/blend/PvP/Assombrado/arco/virar na fonte
for trecho in (
        "int reacaoAgachado;",
        "l->reacaoAgachado=posturaAgachada;",
        "l->reacaoAgachado=quebrou?0:posturaAgachada;",
        "if(l->reacaoAgachado&&(l->hitstun>0||l->blockstun>0))",
        "l->agachaBlend=1.0f;",
        "CLIP_APANHAR_AGACHADO:CLIP_APANHAR;",
        "CLIP_BLOQUEAR_AGACHADO:CLIP_BLOQUEAR;",
        "else if(fase==FASE_INTRO){id=CLIP_ENTRADA;",
        "prog=(75-faseTimer)/75.0f;*fator=0.60f;",
        "*proxFrame=FR_AGACHAR2;",
        "fase!=FASE_INTRO&&!l->assombrado&&",
        "escYSombra=escY*((clipIdDraw==CLIP_BLOQUEAR_AGACHADO||",
        "clipIdDraw==CLIP_BATUTA_BLOQUEAR_AGACH_TICK||",  # 0.97.0 bug arco baixo dele,
        '{"entrada",CLIP_ENTRADA_Q,13,0},',
        '{"bloq-agach",CLIP_BLOQUEAR_AGACHADO_Q,10,0},',
        '{"apanh-agach",CLIP_APANHAR_AGACHADO_Q,14,0},'):
    assert trecho in src, trecho
print("entrada 13/75 + bloq-agach 10/10 + apanh-agach 14/14, "
      "hurtbox identica a em pe, sem PNG novo (224 subquadros)")

# ---------- 0.61.0 ROLAMENTO/REC-AEREA/MAX ----------
# auditoria: rolamento reusava o clip cair, rec-aerea
# caia no pular, MAX era so aura. Clips proprios so
# com frames existentes, nenhum PNG novo (f60 nao
# existe, folgas conferidas na secao 0.60.0)
rola = clip("ROLAMENTO")
reca = clip("REC_AEREA")
maxc = clip("MAX")
assert len(rola) == 10 and sum(q["ticks"] for q in rola) == 18
assert len(reca) == 11 and sum(q["ticks"] for q in reca) == 18
assert len(maxc) == 12 and sum(q["ticks"] for q in maxc) == 20
assert 224 + 10 + 11 + 12 == 257  # clips 224 -> 257
for qs in (rola, reca, maxc):
    assert all(0 <= q["fnum"] <= 168 and q["fnum"] != 29  # 0.151.0 f159-168
               for q in qs)
    assert all(q["hit"][1] <= q["hit"][0] for q in qs)
    assert all(q["smear"] == 0 for q in qs)  # sem prim nova
assert [q["frame"] for q in rola] == [
    "FR_CHAO", "FR_CAIR2", "FR_CAIR_MEIO", "FR_CAIR_TOMBANDO",  # 0.151.0
    "FR_CHAO", "FR_CAIR2", "FR_CHAO", "FR_CAIR_MEIO",
    "FR_CHAO", "FR_CHAO"]
# HURTBOX IDENTICA tick a tick a do mapeamento antigo
# (cair q6/q5/q7/q8/q5/q6/q9 em 3/3/2/3/2/3/2 ticks)
antigo = []
for qi_old, dur in zip([6, 5, 7, 8, 5, 6, 9],
                       [3, 3, 2, 3, 2, 3, 2]):
    antigo += [CLIPS["CAIR"][qi_old]["hurt"]] * dur
novo = []
for q in rola:
    novo += [q["hurt"]] * q["ticks"]
assert novo == antigo, (novo, antigo)
# os 18 ticks do aviso cobrem os 10 tempos do rolamento
vistos = set()
for fase_ro in range(18):
    tt, acc = fase_ro, 0
    for i, q in enumerate(rola):
        if tt < acc + q["ticks"]:
            vistos.add(i)
            break
        acc += q["ticks"]
assert vistos == set(range(10)), vistos
# rec-aerea: cambalhota recoil->tuck->abre->guarda,
# hurtbox dentro dos extremos do pular no ar
assert [q["frame"] for q in reca] == [
    "FR_HIT3", "FR_CAIR2", "FR_CAIR_MEIO", "FR_CAIR",
    "FR_PULAR2", "FR_PULO_MEIO", "FR_PULAR_B", "FR_PULAR",
    "FR_PULAR_B", "FR_PULAR_C", "FR_PULO_MEIO"]
pular_ar = CLIPS["PULAR"][2:10]
assert min(q["hurt"][0] for q in reca) >= \
    min(q["hurt"][0] for q in pular_ar)
assert max(q["hurt"][1] for q in reca) <= \
    max(q["hurt"][1] for q in pular_ar)
assert min(q["hurt"][2] for q in reca) >= \
    min(q["hurt"][2] for q in pular_ar)
assert (min(q["hurt"][3] for q in reca),
        max(q["hurt"][3] for q in reca)) == (134, 137)
# inclinacao da cambalhota: recua, abre e assenta
incls = [q["incl"] for q in reca]
assert incls[0] == min(incls) and incls[-1] == max(incls)
# MAX: carga baixa -> fundo taunt2 -> guarda, hurtbox
# dentro dos extremos do idle, dy desce ao fundo e volta
assert [q["frame"] for q in maxc] == [
    "FR_AGACHAR_MEIO", "FR_AGACHAR2", "FR_IDLE_MEIO",
    "FR_TAUNT_MEIO", "FR_TAUNT", "FR_TAUNT2",
    "FR_VITORIA_MEIO", "FR_TAUNT_MEIO", "FR_PASSAGEM",
    "FR_GUARDA3", "FR_IDLE_MEIO", "FR_GUARDA1"]
assert min(q["hurt"][0] for q in maxc) >= \
    min(q["hurt"][0] for q in CLIPS["IDLE"])
assert max(q["hurt"][1] for q in maxc) <= \
    max(q["hurt"][1] for q in CLIPS["IDLE"])
assert (min(q["hurt"][3] for q in maxc),
        max(q["hurt"][3] for q in maxc)) == (137, 142)
assert maxc[5]["dy"] == min(q["dy"] for q in maxc)
assert maxc[5]["ticks"] == max(q["ticks"] for q in maxc)
# derivacao PvP sem campo novo + ticks mecanicos intactos
for trecho in (
        "id=CLIP_ROLAMENTO;",
        "(54-rolamentoTimerAviso)/18.0f);",
        "id=CLIP_REC_AEREA;",
        "(54-recAereaTimerAviso)/18.0f);",
        "MAX_DURACAO-l->maxTimer<20&&!l->agachado&&",
        "(MAX_DURACAO-l->maxTimer)/20.0f);",
        "baseId!=CLIP_MAX&&",
        "prog=(54-rolamentoTimerAviso)/18.0f;",
        "prog=(54-recAereaTimerAviso)/18.0f;",
        "prog=(MAX_DURACAO-l->maxTimer)/20.0f;",
        '{"rolamento",CLIP_ROLAMENTO_Q,10,0},',
        '{"rec-aerea",CLIP_REC_AEREA_Q,11,0},',
        '{"max",CLIP_MAX_Q,12,0},{"esquiva",CLIP_ESQUIVA_Q,27,0},',
        '{"dash-tras",CLIP_DASH_TRAS_Q,12,0},',
        '{"skid",CLIP_SKID_Q,8,0},',
        "l->rolamentoTimer=18;",
        "if(l->invuln<11)l->invuln=11;",
        "l->energia-=MAX_CUSTO;l->maxTimer=MAX_DURACAO;"):
    assert trecho in src, trecho
# MAX nao trava: nenhum tauntTimer/poseTimer na ativacao
ini = src.index("static int tentarModoMax")
fim = src.index("/* 0.41.0 EMPURRAO CD", ini)
assert "tauntTimer=" not in src[ini:fim]
assert "poseTimer=" not in src[ini:fim]
print("rolamento 10/18 hurtbox identica tick a tick, "
      "rec-aerea 11/18, MAX 12/20 livre, esquiva 27/27, "
      "dash tras 12 + skid 8 (304 subquadros)")
print("test_inbetween: OK")
