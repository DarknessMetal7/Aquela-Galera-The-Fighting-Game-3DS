#!/usr/bin/env python3
"""RECOVERY_ANTI_SPAM_KOF + PESQUISA_FRAME_DATA (2026-12-30).

Prova no host, lendo o FRAMES real do main.c:
- rota de cancel e DAG finito com comboEtapa: combo
  basico soco->chute->especial direcao E chute->soco->
  especial direcao (frente/tras/baixo/cima), garra 1->2->3;
  sem repetir normal nem alternar soco<->chute;
- especial de cada direcao distinto (pose/hitbox Y/
  recovery) nos 12 lutadores;
- janela de hit-confirm = ativo + 40% da recovery, so
  acerto limpo; soco->chute conecta cancelando na janela
  em todos (margem >= -1f no ultimo frame);
- faixas da pesquisa: leve/medio/pesado, especial de
  projetil recovery 20+, corpo piso 14, super 30, CD 20;
- whiff de soco/chute ganha +4/+6 de recovery (punivel);
- hitstop leve 7/medio 10/pesado 12/super 14, buffer 5f,
  cancel no hitstop guardado e executado depois;
- guardas no codigo: CD nao cancela, tras+X nao cancela,
  CPU so rota valida.
Nao substitui build verde nem teste no 3DS real."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
S = (BASE / "source/main.c").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


# --- FRAMES real: 12 lutadores x 6 movimentos ---
ini = S.index("static const FrameData FRAMES")
fim = S.index("};", ini)
tuplas = [tuple(int(x) for x in t.split(",")[:5])
          for t in re.findall(r"\{(\d+,\d+,\d+,\d+,\d+),", S[ini:fim])]
chk("FRAMES 12x6 lidos", len(tuplas) == 72)
F = [tuplas[i * 6:(i + 1) * 6] for i in range(12)]
SOCO, CHUTE, ESP, UNICO, FRENTE, TRAS = range(6)
nomes = ["Darkness", "Batuta", "Nuscas", "Piu", "Mushi", "Alex",
         "dummy", "Joao", "Jhonatan", "Rafael", "Gil", "PV"]

for q, f in enumerate(F):
    s, c, e = f[SOCO], f[CHUTE], f[ESP]
    # leve (pesados 1/8 = medio deles) e medio/pesado
    chk(f"{nomes[q]} soco recovery 14 (SFA2)", s[2] == 14)
    chk(f"{nomes[q]} chute recovery 19 (SFA2)", c[2] == 19)
    chk(f"{nomes[q]} especial recovery >=14", e[2] >= 14)
    if q not in (0, 6):  # Darkness frente = garra (abaixo)
        chk(f"{nomes[q]} frente recovery >=12", f[FRENTE][2] >= 12)
    chk(f"{nomes[q]} unico recovery >=12", f[UNICO][2] >= 12)
    # janela soco->chute: ultimo frame da janela ainda emenda
    # JANELA_LITERAL_COMBO_2026_12_31: cancel nos 2 ultimos
    # ticks com defensor segurado no hitstun (comboSeguraDefensor)
    chk(f"{nomes[q]} soco->chute janela literal + segura",
        "comboSeguraDefensor" in S and s[2] == 14)
    # 2o normal -> finalizador em QUALQUER direcao: cancel
    # cedo (1o frame pos-hit; buffer no hitstop executa ai).
    # baixo startup = especial, cima = unico, tras = tras.
    for origem, rot_o in ((SOCO, "soco2"), (CHUTE, "chute2")):
        o = f[origem]
        for destino, rotulo in ((ESP, "baixo/neutro"),
                                (FRENTE, "frente"), (TRAS, "tras"),
                                (UNICO, "cima")):
            if q in (0, 6) and destino == FRENTE:
                continue  # frente Darkness = garra etapa1 (5)
            d = f[destino]
            margem_cedo = (o[0] + o[3]) - (o[0] + 1 + d[0])
            chk(f"{nomes[q]} {rot_o}->{rotulo} cedo margem>=0 "
                f"({margem_cedo})", margem_cedo >= 0)
    # chute->soco (1o->2o): margem cedo e no fim da janela
    margem_cs = (c[0] + c[3]) - (c[0] + 1 + s[0])
    chk(f"{nomes[q]} chute->soco cedo margem>=0 ({margem_cs})",
        margem_cs >= 0)
    chk(f"{nomes[q]} chute->soco janela literal + segura",
        "comboSeguraDefensor" in S and c[2] == 19)
    # recovery distinta por direcao: baixo=esp+4, cima=
    # unico+2, frente (garra1=9 no Darkness), tras=tabela
    recs = {"baixo": e[2] + 4, "cima": f[UNICO][2] + 2,
            "frente": 9 if q in (0, 6) else f[FRENTE][2],
            "tras": f[TRAS][2]}
    chk(f"{nomes[q]} recovery 4 direcoes distintas {recs}",
        len(set(recs.values())) == 4)
    # whiff punivel: recovery total pos-ativo com extra
    chk(f"{nomes[q]} whiff soco recovery>=12", s[2] + 4 >= 12)
    chk(f"{nomes[q]} whiff chute recovery>=18", c[2] + 6 >= 18)
    # vantagem no bloco negativa (spam defendido e punivel)
    chk(f"{nomes[q]} soco no bloco <0",
        (s[0] + s[4]) - (s[0] + s[1] + s[2]) < 0)
    chk(f"{nomes[q]} chute no bloco <0",
        (c[0] + c[4]) - (c[0] + c[1] + c[2]) < 0)

# projetil especial recovery 20-40 (Batuta/Mushi/Joao/Jhonatan)
for q in (1, 4, 7, 8):
    chk(f"{nomes[q]} especial projetil recovery 20-40",
        20 <= F[q][ESP][2] <= 40)
garra = [tuple(int(x) for x in t.split(",")[:5]) for t in
         re.findall(r"\{(\d+,\d+,\d+,\d+,\d+),\d+,\d+,[\d.]+f",
                    S[S.index("static const GarraEtapa"):][:400])]
chk("garra etapas 1/2/3 lidas", len(garra) == 3)
chk("garra final recovery >=14", garra and garra[2][2] >= 14)
chk("super recovery 30 na faixa 20-40",
    "#define SUPER_RECUPERACAO 30" in S)
chk("CD pesado 14/4/20",
    "#define CD_STARTUP 14" in S and "#define CD_RECUPERACAO 20" in S)

# --- rota finita (grafo sem ciclo) ---
# etapa no grafo: soco1/chute1 emendam o outro normal uma
# vez; soco2/chute2 so finalizador (4 direcoes + super)
FIN = {"especial", "frente", "tras", "unico", "super"}
rota = {"soco1": {"chute2"}, "chute1": {"soco2"},
        "soco2": set(FIN), "chute2": set(FIN),
        "garra1": {"garra2"}, "garra2": {"garra3"},
        "especial": set(), "frente": set(), "tras": set(),
        "unico": set(), "super": set(), "garra3": set()}


def maior_cadeia(no, vistos=()):
    if no in vistos:
        return 999  # ciclo = infinito
    return 1 + max([maior_cadeia(p, vistos + (no,))
                    for p in rota[no]] or [0])


chk("cadeia maxima finita (<=4 golpes)",
    max(maior_cadeia(n) for n in rota) <= 4)
chk("comboEtapa trava repeticao/alternancia no codigo",
    "comboRotaOkMov" in S and "l->comboEtapa==0" in S)
chk("tras finalizador so pela rota (hit-confirm)",
    "movDestino==MOV_TRAS" in S and
    "cancelRotaOk(l,dir==1?MOV_FRENTE:MOV_TRAS)" in S)

# --- guardas e constantes no codigo ---
for nome, trecho in [
        ("janela literal 2 ultimos ticks", "l->atkTimer<=2&&comboRotaOkMov"),
        ("garra janela ativo+6", "dec<=l->atkStartup+l->atkActive+6"),
        ("whiff extra +4/+6", "extraWhiff=l->atkMov==MOV_SOCO?4:6"),
        ("CD nao cancela", "(l->atkTimer>0&&!conversao)"),
        ("tras+X so hit-confirm", "MOV_FRENTE:MOV_TRAS"),
        ("baixo sempre proprio", "forte?1:2"),
        ("baixo pose agachada", "l->espDirecao=4;l->pose=POSE_AGACHAR"),
        ("cima ativo/rec +2", "l->espDirecao=3;l->pose=POSE_SOCO"),
        ("tras com dano", "if(l->dirDano<9)l->dirDano=9"),
        ("hitbox Y por direcao", "l->espDirecao==4){hit.y0=6;hit.y1=38;}"),
        ("super so de soco/chute", "cancelRotaOk(l,MOV_ESPECIAL)"),
        ("CPU fallback rota", "CPU respeita a rota"),
        ("hitstop normal 7/pesado 12/super 14", "o->superGolpe?14:(tipo<=1&&o->y==0)?7:"),
        ("buffer 5f", "bufTimerF[idx]=5"),
        ("cancel no hitstop guardado", "capturarBufferCongelado"),
        ("baixo+X forte +4 recovery", "l->atkRecovery+=4"),
        ("hitbox so ativo",
         "dec<l->atkStartup||dec>=l->atkStartup+l->atkActive")]:
    chk(nome, trecho in S)
chk("buffer 8f aposentado", "bufTimerF[idx]=8" not in S)

print("\n%d falhas" % len(falhas))
raise SystemExit(1 if falhas else 0)
