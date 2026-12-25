#!/usr/bin/env python3
"""Teste focado 0.49.0 BALANCEAMENTO POR SIMULACAO.

Le os numeros REAIS do source/main.c (FICHAS, FRAMES,
GARRA e os dirDano hardcoded de frente/unico/giro),
confere os ajustes da 0.49.0 e os arquetipos, e re-roda
o Monte Carlo de trocas neutras que motivou o ajuste:

- iniciativa da troca proporcional a velocidade;
- golpe escolhido com a mesma politica pra todos
  (soco/chute/especial/frente/unico, custos 20/25/50
  e energia inicial 30, como no jogo);
- acerto/defesa pelo startup (projetil soma a viagem
  90/velProj), agarrao indefensavel com escape, sumico
  do Alex mais dificil de defender, armadura do Batuta;
- combo de soco/chute com escala 100/90/80, garra
  encadeada no acerto e na defesa, chip 1, dreno de
  guarda dano*1,6 (teto 22) e guarda quebrada;
- critico 12% e cura da rima do Piu, teleporte do
  Darkness virando soco pelas costas.

E modelo de trocas, nao o jogo rodando: serve pra
comparar lutadores entre si (antes/depois e
sensibilidade), nao pra prever partida de verdade.
Antes (0.48.0, exp. velocidade 1,0, 2000/confronto):
Alex 77,0 / Nuscas 59,5 / Darkness 52,1 / Batuta 43,6
/ Piu 35,1 / Mushi 33,4. Meta da 0.49.0: todos entre
40% e 60% no cenario central, sem confronto extremo,
arquetipos intactos e frame data sem mexer.
"""
import math
import pathlib
import random
import re
import zipfile

BASE = pathlib.Path(__file__).resolve().parent.parent
SRC = (BASE / "source/main.c").read_text()


def ler_fichas(src=SRC):
    bloco = src[src.index("static const Ficha FICHAS"):
                src.index("};", src.index("static const Ficha FICHAS"))]
    pat = re.compile(
        r'\{"([A-ZÃ]+)","[^"]*","[^"]*","[^"]*",(\d+),'
        r'([\d.]+)f,([\d.]+)f,([\d.]+)f,.*?(\d+),(\d+),(\d+),'
        r'([\d.]+)f', re.S)
    fichas = [dict(nome=m.group(1), hp=int(m.group(2)),
                   vel=float(m.group(3)), ds=int(m.group(6)),
                   dc=int(m.group(7)), de=int(m.group(8)),
                   vp=float(m.group(9)))
              for m in pat.finditer(bloco)]
    assert len(fichas) == 12, fichas
    # 0.158.0: 11 estilos (Sombra idx6 copia estilo)
    return fichas[:6] + fichas[7:]


def ler_frames(src=SRC):
    bloco = src[src.index("static const FrameData FRAMES"):
                src.index("/* 0.23.0 GARRAS")]
    nums = [tuple(map(int, m)) for m in re.findall(
        r"\{(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)\}", bloco)]
    assert len(nums) == 72, len(nums)
    todos = [nums[i * 6:(i + 1) * 6] for i in range(12)]
    return todos[:6] + todos[7:]


def _um(padrao, src=SRC):
    m = re.search(padrao, src, re.S)
    assert m, padrao
    return m


def ler_danos_direcionais(src=SRC):
    """frente/unico por lutador, dos dirDano do main.c."""
    giro = _um(r"l->dirDano=forte\?(\d+):(\d+);", src)
    unico_grab = _um(r"int dano=l->quem==1\?(\d+):l->quem==2\?(\d+):l->quem==8\?\d+:(\d+);",
                     src)
    alex_unico = _um(r"l->dirVel=0;l->dirDano=(\d+);l->dirAlcance=58;",
                     src)
    prensa = _um(r"l->dirVel=l->virado\*4\.4f;l->dirDano=(\d+);", src)
    piu_tropeco = _um(r"l->tropeco=1;.*?l->dirDano=(\d+);\}", src)
    piu_frente = _um(r"else\{l->dirVel=l->virado\*6\.5f;l->dirDano=(\d+);\}",
                     src)
    mushi_frente = _um(r"l->dirVel=l->virado\*4\.6f;l->dirDano=(\d+);", src)
    alex_frente = _um(
        r"l->dirMov=0;l->dirVel=0;l->dirDano=(\d+);l->dirAlcance=58;", src)
    garra_bloco = src[src.index("static const GarraEtapa GARRA"):
                      src.index("/* hitbox da mao")]
    garra = [int(d) for d in re.findall(
        r"\{\d+,\d+,\d+,\d+,\d+,\d+,(\d+),", garra_bloco)]
    assert len(garra) == 3, garra
    frente = [garra[0], int(prensa.group(1)), 11,
              int(piu_frente.group(1)), int(mushi_frente.group(1)),
              int(alex_frente.group(1)),
              12, 16, 11, 10, 11]  # 0.158.0 novos
    unico = [0, int(unico_grab.group(1)), int(unico_grab.group(2)),
             0, int(unico_grab.group(3)), int(alex_unico.group(1)),
             13, 18, 0, 13, 12]  # 0.158.0 novos
    return dict(frente=frente, unico=unico, garra=garra,
                giro=int(giro.group(2)), giro_forte=int(giro.group(1)),
                piu_tropeco=int(piu_tropeco.group(1)))


FICHAS = ler_fichas()
FRAMES = ler_frames()
DANOS = ler_danos_direcionais()
CUSTO_UNICO = [20, 0, 20, 0, 25, 0, 20, 25, 0, 20, 20]


def _clamp(x, a, b):
    return max(a, min(b, x))


def _dano_piu(rng, quem, dano):
    if quem == 3 and dano > 0 and rng.random() < 0.12:
        return dano * 3 // 2 + 1
    return dano


def partida(a, b, rng, exp_vel=1.0, bonus_def=0.0):
    """Uma luta de trocas neutras; devolve 1/0,5/0 pro lado a."""
    hp = [FICHAS[a]["hp"], FICHAS[b]["hp"]]
    en = [30, 30]
    guarda = [100, 100]
    quem = [a, b]
    for _ in range(60):
        if hp[0] <= 0 or hp[1] <= 0:
            break
        wa = FICHAS[a]["vel"] ** exp_vel
        wb = FICHAS[b]["vel"] ** exp_vel
        atk = 0 if rng.random() < wa / (wa + wb) else 1
        dfn = 1 - atk
        qa, qb = quem[atk], quem[dfn]
        opcoes = [("soco", 30), ("chute", 22), ("esp", 20)]
        if en[atk] >= 20:
            opcoes.append(("frente", 14))
        if en[atk] >= CUSTO_UNICO[qa]:
            opcoes.append(("unico", 14))
        r = rng.random() * sum(w for _, w in opcoes)
        mov = "soco"
        for nome, w in opcoes:
            r -= w
            if r <= 0:
                mov = nome
                break
        if mov == "frente":
            en[atk] -= 20
        if mov == "unico":
            en[atk] -= CUSTO_UNICO[qa]
        if mov == "unico" and qa == 3:  # rima: cura + energia
            sorte = rng.random()
            cura = 8 if sorte < .25 else 2 if sorte < .5 else 4
            hp[atk] = min(FICHAS[qa]["hp"], hp[atk] + cura)
            en[atk] = min(100, en[atk] +
                          (40 if sorte < .25 else 13 if sorte < .5 else 26))
            if rng.random() < 0.30:  # punido durante a rima
                hp[atk] -= FICHAS[qb]["ds"]
            continue
        bonus = 0.0
        if mov == "unico" and qa == 0:  # teleporte -> soco atras
            mov, bonus = "soco", 0.15
        mi = {"soco": 0, "chute": 1, "esp": 2,
              "unico": 3, "frente": 4}[mov]
        st, _ac, rec, _hs, _bs, _pb = FRAMES[qa][mi]
        dano = {"soco": FICHAS[qa]["ds"], "chute": FICHAS[qa]["dc"],
                "esp": FICHAS[qa]["de"], "unico": DANOS["unico"][qa],
                "frente": DANOS["frente"][qa]}[mov]
        if mov == "frente" and qa == 3 and rng.random() < 0.25:
            dano = DANOS["piu_tropeco"]
        if mov == "esp" and en[atk] >= 50 and rng.random() < 0.5:
            en[atk] -= 50  # baixo+X forte
            dano = DANOS["giro_forte"] if qa == 2 else int(dano * 1.6)
        st_ef = st
        if mov == "esp" and FICHAS[qa]["vp"] > 0:
            st_ef = st + 90 / FICHAS[qa]["vp"]  # viagem do projetil
        agarrao = (mov == "unico" and qa in (1, 2, 4)) or \
            (mov == "frente" and qa == 4)
        sumico = qa == 5 and mov in ("frente", "unico")
        if agarrao:
            p_hit = _clamp(0.40 - 0.01 * (st - 6) +
                           0.03 * (FICHAS[qa]["vel"] - FICHAS[qb]["vel"]),
                           0.15, 0.60) * 0.75  # escape de agarrao
            p_block = 0.0
        else:
            p_hit = _clamp(0.60 - 0.016 * (st_ef - 4) +
                           0.035 * (FICHAS[qa]["vel"] - FICHAS[qb]["vel"]) +
                           bonus + (0.08 if sumico else 0), 0.18, 0.82)
            p_block = _clamp(0.26 + 0.014 * st_ef + bonus_def -
                             (0.10 if sumico else 0), 0.10, 0.55)
            if p_hit + p_block > 0.95:
                p_block = 0.95 - p_hit
        r = rng.random()
        if r < p_hit:
            hp[dfn] -= _dano_piu(rng, qa, dano)
            en[atk] = min(100, en[atk] + 8)
            en[dfn] = min(100, en[dfn] + 6)
            if mov == "frente" and qa == 0:  # garra encadeia
                if rng.random() < 0.85:
                    hp[dfn] -= int(DANOS["garra"][1] * 0.9)
                if rng.random() < 0.75:
                    hp[dfn] -= int(DANOS["garra"][2] * 0.8)
            elif mov in ("soco", "chute") and rng.random() < 0.60:
                d2 = max(FICHAS[qa]["dc"], FICHAS[qa]["ds"]) \
                    if qa == 5 else FICHAS[qa]["dc"]
                if rng.random() < 0.88:
                    hp[dfn] -= int(_dano_piu(rng, qa, d2) * 0.9)
                    if rng.random() < 0.72:
                        ender = FICHAS[qa]["de"]
                        if en[atk] >= 20 and \
                                DANOS["frente"][qa] > ender and qa != 0:
                            en[atk] -= 20
                            ender = DANOS["frente"][qa]
                        hp[dfn] -= int(_dano_piu(rng, qa, ender) * 0.8)
        elif r < p_hit + p_block:
            if dano > 4:
                hp[dfn] -= 1  # chip
            guarda[dfn] -= _clamp(int(dano * 1.6 + 0.5), 4, 22)
            en[atk] = min(100, en[atk] + 4)
            en[dfn] = min(100, en[dfn] + 6)
            if mov == "frente" and qa == 0:  # garra emenda na defesa
                for etapa in DANOS["garra"][1:]:
                    if rng.random() < 0.8:
                        hp[dfn] -= 1
                        guarda[dfn] -= _clamp(int(etapa * 1.6 + 0.5), 4, 22)
            if guarda[dfn] <= 0:  # guarda quebrada: combo livre
                guarda[dfn] = 55
                hp[dfn] -= FICHAS[qa]["ds"] + int(FICHAS[qa]["dc"] * 0.9) \
                    + int(FICHAS[qa]["de"] * 0.8)
        else:  # errou/interrompido
            if mov == "frente" and qa == 1 and rng.random() < 0.6:
                # armadura da Prensa: metade e o golpe sai
                hp[atk] -= max(1, FICHAS[qb]["ds"] // 2)
                hp[dfn] -= dano
            elif rng.random() < _clamp(0.25 + 0.03 * (rec - FRAMES[qb][0][0]),
                                       0.05, 0.75):
                hp[atk] -= int(FICHAS[qb]["ds"] * 1.1 + 0.5)  # puniu +10%
                en[dfn] = min(100, en[dfn] + 8)
        guarda[atk] = min(100, guarda[atk] + 2)
        guarda[dfn] = min(100, guarda[dfn] + 2)
    if hp[0] <= 0 and hp[1] <= 0:
        return 0.5
    if hp[1] <= 0:
        return 1.0
    if hp[0] <= 0:
        return 0.0
    fa, fb = hp[0] / FICHAS[a]["hp"], hp[1] / FICHAS[b]["hp"]
    return 1.0 if fa > fb else 0.0 if fb > fa else 0.5


def simular(n=1500, exp_vel=1.0, bonus_def=0.0, seed=49):
    rng = random.Random(seed)
    matriz = [[None] * 11 for _ in range(11)]
    geral = []
    for a in range(11):
        vitorias = 0.0
        for b in range(11):
            if a == b:
                continue
            w = sum(partida(a, b, rng, exp_vel, bonus_def)
                    for _ in range(n))
            matriz[a][b] = w / n
            vitorias += w
        geral.append(vitorias / (10 * n))
    return geral, matriz


def combo_principal(i):
    """soco -> chute -> especial com escala (Alex: soco x2)."""
    f = FICHAS[i]
    meio = f["ds"] if i == 5 else f["dc"]
    return f["ds"] + int(meio * 0.9) + int(f["de"] * 0.8)


def main():
    # numeros exatos da 0.49.0 (vida/vel/soco/chute/esp)
    esperado = [
        ("DARKNESS", 100, 3.9, 5, 8, 12),   # intocado: ancora
        ("BATUTA", 130, 2.85, 8, 13, 18),
        ("NUSCAS", 110, 3.7, 6, 9, 12),
        ("PIU", 95, 4.5, 5, 7, 11),
        ("MUSHI", 125, 3.2, 7, 12, 17),
        ("ALEX", 100, 4.2, 6, 5, 11),
    ]
    for ficha, (nome, hp, vel, ds, dc, de) in zip(FICHAS, esperado):
        assert (ficha["nome"], ficha["hp"], ficha["vel"], ficha["ds"],
                ficha["dc"], ficha["de"]) == (nome, hp, vel, ds, dc, de), \
            ficha
    assert DANOS["frente"] == [6, 15, 11, 9, 16, 10, 12, 16, 11, 10, 11], DANOS
    assert DANOS["unico"] == [0, 17, 13, 0, 20, 12, 13, 18, 0, 13, 12], DANOS
    assert DANOS["garra"] == [6, 6, 9], DANOS  # Darkness so garra
    assert (DANOS["giro"], DANOS["giro_forte"],
            DANOS["piu_tropeco"]) == (12, 18, 13), DANOS
    print("fichas/direcionais 0.49.0 conferidos da fonte")

    # arquetipos preservados
    hp = [f["hp"] for f in FICHAS]
    vel = [f["vel"] for f in FICHAS]
    assert hp[7] == max(hp) and vel[7] == min(vel)      # Jonathan tank
    assert vel[10] == max(vel)  # PV rushdown rapido
    assert FICHAS[5]["ds"] > FICHAS[5]["dc"]            # Alex soco>chute
    assert DANOS["unico"][4] == max(DANOS["unico"])     # arremesso Mushi
    assert FICHAS[1]["de"] == max(f["de"] for f in FICHAS)  # Punho Batuta
    combos = [combo_principal(i) for i in range(11)]
    assert combos[:6] == [21, 33, 23, 19, 30, 19], combos
    for i in range(11):  # combos principais medios p/ K.O.
        # Batuta (tank lento) 3,83; Piu/Alex (rapidos) 6,17
        media = sum(math.ceil(hp[j] / combos[i]) for j in range(11)) / 11
        assert 3.8 <= media <= 6.5, (FICHAS[i]["nome"], media)
    print("arquetipos ok; combo principal:", combos)

    # chefao e escada intactos; frame data nao foi o ajuste
    for trecho in ("assombradoHpMax[1]=FICHAS[lut[1].quem].hpMax*8/5;",
                   "if(idx==0&&chefaoAtivo&&dano>0)dano=(dano*5+3)/4;",
                   "#define IDX_DARKNESS 0",
                   '#define VERSAO_JOGO "0.162.0"'):
        assert trecho in SRC, trecho
    assert "SystemMode: 64MB" in \
        (BASE / "RealFighters3DS.rsf").read_text()
    with zipfile.ZipFile(BASE / "gfx.zip") as z:
        assert len(z.namelist()) == 1343, len(z.namelist())
    readme = (BASE / "README.md").read_text()
    assert "0.49.0 (BALANCEAMENTO POR SIMULAÇÃO" in readme
    assert "212–214" in readme
    for nome in ("212-balanceamento-matriz.png",
                 "213-balanceamento-antes-depois.png",
                 "214-luta-piu-batuta-balanceamento.png"):
        assert (BASE / "renders" / nome).exists(), nome
    print("chefao/escada/versao/gfx.zip 340/renders 212-214 ok")

    # Monte Carlo central + sensibilidade de velocidade
    geral, matriz = simular(n=1500, exp_vel=1.0)
    for i, f in enumerate(FICHAS):
        linha = " ".join("%4.0f" % (matriz[i][j] * 100) if j != i
                         else "  --" for j in range(11))
        print("  %-9s %5.1f%%  %s" % (f["nome"], geral[i] * 100, linha))
        assert 0.40 <= geral[i] <= 0.60, (f["nome"], geral[i])
        for j in range(11):
            if j != i:
                assert 0.35 <= matriz[i][j] <= 0.65, \
                    (f["nome"], FICHAS[j]["nome"], matriz[i][j])
    geral05, _ = simular(n=800, exp_vel=0.5, seed=50)
    print("  sensibilidade exp.0,5:",
          " ".join("%s %.1f%%" % (FICHAS[i]["nome"], geral05[i] * 100)
                   for i in range(11)))
    for i, f in enumerate(FICHAS):
        assert 0.38 <= geral05[i] <= 0.62, (f["nome"], geral05[i])
    print("test_balanceamento: OK (simulacao da fonte, banda 40-60%, "
          "arquetipos, chefao intacto)")


if __name__ == "__main__":
    main()
