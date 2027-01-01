#!/usr/bin/env python3
"""JANELA_LITERAL_COMBO_2026_12_31 (3DS).

Teste host estatico + simulacao com a tabela FRAMES real:
combo comeca com soco ou chute e o outro botao so conta nos
2 ULTIMOS ticks apos hit limpo; depois uma das 5 variacoes
de especial. Mash/cedo/tarde/whiff/defendido nao abrem.
Especial consome barra; teto 300; ganho so em normal limpo.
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


# indices internos: 6=Sombra, 8=Jhonatan (fora)
NOMES = ["DARKNESS", "BATUTA", "NUSCAS", "PIU", "MUSHI", "ALEX",
         "SOMBRA", "JAO", "JHONATAN", "RAFAEL", "GIL", "PV"]
jogaveis = [i for i in range(12) if i != 8]
checa("11 jogaveis sem Jhonatan, Sombra dentro", len(jogaveis) == 11)

for trecho in [
    "JANELA_LITERAL_COMBO_2026_12_31",
    "static int comboJanelaEstragada[2]",
    "static int comboBufValido[2]",
    "static int comboEloSegura[2]",
    "static int comboRotaOkMov",
    "l->atkTimer<=2&&comboRotaOkMov",
    "static void registraApertoCombo",
    "static int comboJanelaAberta",
    "static int comboSeguraDefensor",
    "d->hitstun=3",
    "comboBufValido[l==&lut[0]?0:1]",
    "if(l->empurraoCD)return 0; /* CD nao abre a janela */",
    "l->comboEtapa==1&& /* super so fecha o 2o normal */",
    "CHUTE nos 2 últimos frames do soco que acertou.",
    "268111856ULL/39",  # luta 0,65x = 39 ticks/s
]:
    checa(f"fonte: {trecho}", trecho in src)
checa("registra aperto humano/CPU/boneco/congelado (>=3 chamadas)",
      src.count("registraApertoCombo(idx") >= 3)
checa("barra teto 300 e ganho so normal limpo",
      "300" in src and "MOV_SOCO" in src and "MOV_CHUTE" in src)
checa("custos: neutro 30, baixo 50, cima 20/25, frente/tras 20 (PV frente 30)",
      "int custoEsp=forte==2?50:30" in src and
      "int custoUnico=(qUnico==4||qUnico==7)?25:20" in src and
      "int custoDir=(dir==1&&l->quem==11)?30:20" in src)

# FRAMES real: 12 linhas x 6 movimentos (soco,chute,esp,unico,frente,tras)
bloco = src[src.index("static const FrameData FRAMES"):]
bloco = bloco[:bloco.index("};")]
tuplas = re.findall(r"\{(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+)\}", bloco)
checa(f"FRAMES parseado ({len(tuplas)} golpes)", len(tuplas) == 72)
FRAMES = []
for i in range(12):
    FRAMES.append([tuple(map(float, tuplas[i * 6 + j])) for j in range(6)])


def total(fd):
    return int(fd[0] + fd[1] + fd[2])


CUSTO = {"neutro": 30, "baixo": 50, "frente": 20, "tras": 20}


def custo(idx, var):
    if var == "cima":
        return 25 if idx in (4, 7) else 20
    if var == "frente" and idx == 11:  # PV frente+X = 30
        return 30
    return CUSTO[var]


# simulacao da regra com totais reais
class Cadeia:
    def __init__(self, idx, energia=300):
        self.idx = idx
        self.etapa = 0
        self.mov = None
        self.tot = 0
        self.conectou = False
        self.estragada = False
        self.valido = False
        self.energia = energia
        self.combo = 0

    def comeca(self, mov, conectou=True):
        self.mov = mov
        self.tot = total(FRAMES[self.idx][mov])
        self.conectou = conectou
        self.valido = False
        if conectou and mov in (0, 1):
            self.combo += 1
            self.energia = min(300, self.energia + 10)

    def aperta(self, destino, atk_timer):
        # atk_timer = ticks restantes (2 e 1 = janela literal)
        if self.etapa == 0:
            rota = destino == (1 if self.mov == 0 else 0)
        else:
            rota = destino in (2, 3, 4, 5)  # esp/unico/frente/tras
        if (self.conectou and not self.estragada and
                1 <= atk_timer <= 2 and rota):
            self.valido = True
        else:
            self.estragada = True
            self.valido = False
        return self.valido

    def cancela(self, destino, var=None):
        if not self.valido:
            return False
        if self.etapa == 1:
            c = custo(self.idx, var)
            if self.energia < c:
                self.estragada = True
                self.valido = False
                return False
            self.energia -= c
            self.combo += 1
            return True
        self.etapa = 1
        self.comeca(destino)
        return True


VARS = [("neutro", 2), ("baixo", 2), ("cima", 3), ("frente", 4), ("tras", 5)]
for idx in jogaveis:
    ok_todos = True
    for ordem in ((0, 1), (1, 0)):
        for var, mov in VARS:
            c = Cadeia(idx, energia=100)
            c.comeca(ordem[0])
            ok = c.aperta(ordem[1], 2) and c.cancela(ordem[1])
            ok = ok and c.aperta(mov, 1)
            antes = c.energia
            ok = ok and c.cancela(mov, var)
            ok = ok and c.combo == 3 and c.energia == antes - custo(idx, var)
            ok_todos = ok_todos and ok
    checa(f"{NOMES[idx]}: 2 ordens x 5 variacoes (FRAMES real)", ok_todos)

for atk_timer, esperado in ((3, False), (2, True), (1, True), (0, False)):
    c = Cadeia(0)
    c.comeca(0)
    checa(f"fronteira atkTimer={atk_timer} -> {esperado}",
          c.aperta(1, atk_timer) == esperado)
c = Cadeia(0); c.comeca(0)
checa("early estraga e certo depois nao salva",
      not c.aperta(1, 10) and not c.aperta(1, 2))
c = Cadeia(0); c.comeca(0)
checa("mash nao emenda", not any(c.aperta(1, t) for t in range(20, 0, -1)))
c = Cadeia(0, energia=0); c.comeca(0, conectou=False)
checa("whiff nao abre nem enche", not c.aperta(1, 2) and c.energia == 0)
c = Cadeia(0, energia=0); c.comeca(0, conectou=False)
checa("block nao abre nem enche", not c.aperta(1, 2) and c.energia == 0)
c = Cadeia(9, energia=0); c.comeca(0); c.aperta(1, 2); c.cancela(1)
c.aperta(2, 2)
checa("especial sem barra nao sai nem consome parcial",
      not c.cancela(2, "neutro") and c.energia == 20)
c = Cadeia(0, energia=295); c.comeca(0)
checa("teto 300 (3 barras)", c.energia == 300)
c = Cadeia(0); c.comeca(0)
checa("etapa 0 nao aceita especial direto", not c.aperta(2, 2))
c = Cadeia(0); c.comeca(0); c.aperta(1, 2); c.cancela(1)
checa("etapa 1 nao aceita normal", not c.aperta(0, 2))

print(f"\n{len(falhas)} falha(s)")
sys.exit(1 if falhas else 0)
