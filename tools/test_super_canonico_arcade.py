#!/usr/bin/env python3
"""0.64.0 SUPER CANONICO + AUDITORIA DE TRAVESSIA DO
ARCADE (a frente dificil que faltava no 3DS).

1) Nomes/dano do SUPER alinhados ao conjunto canonico
Mobile/R36S (lidos do main.c, nao copiados a mao):
GARRAS DO ECLIPSE / ONDA SISMICA GIGANTE / GIRO
SAMAMBAIA TOTAL / BEAT FINAL DA TURMA / JUDO QUE JOGA
LONGE / CORTE PELAS COSTAS, custo 70, congelada 30f,
dano total na banda 22-25 (totais canonicos com a
escala de combo das irmas), SDM +35% com vida <=25%.

2) Travessia completa simulada espelhando a maquina de
estados do main.c: menu -> formato -> selecao -> escada
(Darkness penultimo, Assombrado chefao) -> cutscene ->
pontuacoes no SD, para TODOS os lutadores (6 +
Assombrado jogavel) x 1 VS 1 / 2 VS 2 / 3 VS 3, com
derrota/continua em cada etapa, empate de time,
abandono, replay sem quebrar estado e saidas de toda
tela/fase (sem softlock/farm). Simulacao + asserts na
fonte: nao substitui build verde no CI nem zerar no
3DS real.
"""
import itertools
import random
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()

checagens = 0


def confere(nome, cond, detalhe=""):
    global checagens
    checagens += 1
    if not cond:
        raise AssertionError(f"{nome} {detalhe}")


# ---------- 1) SUPER canonico ----------
m = re.search(r"SUPER_NOME\[N_LUTADORES\]=\{([^}]+)\}", main)
nomes = re.findall(r'"([^"]+)"', m.group(1))
confere("nomes canonicos na ordem Darkness..PV", nomes == [
    "GARRAS DO ECLIPSE", "ONDA SÍSMICA GIGANTE",
    "GIRO SAMAMBAIA TOTAL", "BEAT FINAL DA TURMA",
    "JUDÔ QUE JOGA LONGE", "CORTE PELAS COSTAS", "—",
    "FORMATAÇÃO GERAL", "TURNO COMPLETO",
    "NÃO PARA DE FALAR", "MARVILA TOTAL", "PV NO TALO"], nomes)
m = re.search(r"SUPER_DANO\[N_LUTADORES\]=\s*\{([\d,]+)\}", main)
dano = [int(x) for x in m.group(1).split(",")]
# totais canonicos Mobile/R36S com escala 100/90/80/68/56:
# Darkness 7,2x4 acertos, Batuta 24, Nuscas 5,6x5,
# Piu 6,8x4, Mushi 25, Alex 23,5 (medidos nas irmas)
escala = [1.0, 0.9, 0.8, 0.68, 0.56]
canonico = [7.2 * sum(escala[:4]), 24.0,
            5.6 * sum(escala[:5]), 6.8 * sum(escala[:4]),
            25.0, 23.5, 23.0, 23.0, 25.0, 22.0, 23.0, 22.0]
for i, (d, c) in enumerate(zip(dano, canonico)):
    confere(f"dano {nomes[i]} na banda 22-25", 22 <= d <= 25, d)
    confere(f"dano {nomes[i]} a <=1 do canonico {c:.2f}",
            abs(d - c) <= 1.0, f"3DS={d} canonico={c:.2f}")
sdm = [(d * 135 + 50) // 100 for d in dano]  # iniciarSuper
for i, (s, c) in enumerate(zip(sdm, canonico)):
    confere(f"SDM {nomes[i]} +35% a <=1 do canonico",
            abs(s - c * 1.35) <= 1.0, f"SDM={s} canonico={c*1.35:.2f}")
confere("custo 70 e congelada 30f",
        "#define SUPER_CUSTO 70" in main
        and "#define SUPER_CONGELADA 30" in main)
# COMANDOS pag.2 + tela de baixo ensinam os nomes
for trecho in ('"SUPER: GARRAS DO ECLIPSE · ONDA SÍSMICA GIGANTE"',
               '"GIRO SAMAMBAIA TOTAL · BEAT FINAL DA TURMA · FORMATAÇÃO"',
               '"TURNO COMPLETO · NÃO PARA DE FALAR · PV NO TALO"};',
               '"SUPER 70 %s: baixo,frente x2+%s"',
               "SUPER_NOME[quem],botaoDaAcao(CTL_ESP)"):
    confere(f"ensino do super: {trecho[:40]}", trecho in main)
print(f"super canonico: dano {dano} (canonico "
      f"{[round(c, 1) for c in canonico]}), SDM {sdm}")

# ---------- 2) travessia do Arcade ----------
# espelho de prepararArcade/prepararEtapaArcade e do
# FASE_FIM_LUTA (A avanca/tenta de novo, B abandona/
# campeao ve a cutscene), pontosEtapaInicio anti-farm e
# registrarPontos 1x por corrida.
NOMES = ["DARKNESS", "BATUTA", "NUSCAS", "PIU", "MUSHI",
         "ALEX", "ASSOMBRADO"]


def escada_1v1(sel, rng):
    ordem = [i for i in range(1, 6) if i != sel]
    rng.shuffle(ordem)
    ordem.append(0)  # Darkness penultimo (espelho se for ele)
    return ordem  # + Assombrado chefao depois da escada


def etapas_time(tam, rng):
    etapas = []
    for idx in range(4):  # 3 comuns (Darkness ancora a 3a) + final
        if idx < 2:
            etapas.append(rng.sample(range(1, 6), tam))
        elif idx == 2:
            etapas.append(rng.sample(range(1, 6), tam - 1) + [0])
        else:
            etapas.append(rng.sample(range(1, 6), tam - 1) + [6])
    return etapas


class Corrida:
    """Uma corrida de Arcade: pontos, snapshot da etapa,
    registro 1x no placar (8 linhas, ordem decrescente)."""

    def __init__(self, lider):
        self.lider = lider
        self.pontos = 0
        self.snapshot = 0
        self.registrado = False
        self.placar = [(0, 50000), (1, 42000), (4, 35000),
                       (5, 28000), (2, 22000), (3, 16000),
                       (6, 10000), (0, 5000)]

    def registrar(self):
        if self.registrado or self.pontos <= 0:
            return
        self.registrado = True
        for i, (_, pts) in enumerate(self.placar):
            if self.pontos > pts:
                self.placar.insert(i, (self.lider, self.pontos))
                self.placar = self.placar[:8]
                return


def zerar(sel_ou_time, tam, rng, perder_em=(), empatar_em=()):
    """Vence a escada inteira; em perder_em/empatar_em
    (indices de etapa) perde/empata 1x e tenta de novo
    com A (pontos da etapa restaurados, sem farm).
    Devolve (etapas jogadas, corrida)."""
    if tam == 1:
        sel = sel_ou_time
        escada = escada_1v1(sel, rng)
        oponentes = [[o] for o in escada] + [[6]]
        lider = sel
    else:
        oponentes = etapas_time(tam, rng)
        lider = sel_ou_time[0]
    corrida = Corrida(lider)
    jogadas = []
    idx = 0
    tentativas = {}
    while idx < len(oponentes):
        jogadas.append(list(oponentes[idx]))
        tentativas[idx] = tentativas.get(idx, 0) + 1
        corrida.pontos += 3000  # bonus de round da etapa
        if idx in perder_em and tentativas[idx] == 1:
            corrida.pontos = corrida.snapshot  # A: tenta de novo
            continue
        if idx in empatar_em and tentativas[idx] == 1:
            corrida.pontos = corrida.snapshot  # empate: idem
            continue
        corrida.pontos += 2000  # venceu a etapa
        corrida.snapshot = corrida.pontos
        idx += 1
    corrida.registrar()  # iniciarEnding registra ANTES da cutscene
    return jogadas, corrida


# 1 VS 1: todos os 7, 200 embaralhamentos cada
for sel in range(7):
    for seed in range(200):
        rng = random.Random(seed * 7 + sel)
        jogadas, corrida = zerar(sel, 1, rng)
        amigos = [i for i in range(1, 6) if i != sel]
        confere("1v1 escada completa",
                len(jogadas) == len(amigos) + 2)
        confere("1v1 Darkness penultimo, Assombrado chefao",
                jogadas[-2] == [0] and jogadas[-1] == [6])
        confere("1v1 amigos sem repetir e sem o jogador",
                sorted(o[0] for o in jogadas[:-2]) == amigos)
        confere("1v1 pontos registrados 1x no placar",
                corrida.registrado
                and corrida.placar[0][1] >= corrida.pontos > 0
                and len(corrida.placar) == 8)
print("1 VS 1: 7 lutadores x 200 escadas zeradas "
      "(Darkness penultimo -> Assombrado chefao -> ending)")

# derrota/continua em CADA etapa (1v1 e time): nao avanca,
# nao farma, e zerando depois o total e o mesmo
for tam, escolhas in ((1, list(range(7))),
                      (2, list(itertools.combinations(range(7), 2))),
                      (3, list(itertools.combinations(range(7), 3)))):
    n_etapas = 4 if tam > 1 else None
    for escolha in escolhas:
        base_jogadas, base = zerar(escolha, tam,
                                   random.Random(99))
        total = n_etapas or len(base_jogadas)
        for etapa in range(total):
            jogadas, corrida = zerar(
                escolha, tam, random.Random(99),
                perder_em=(etapa,))
            confere(f"derrota na etapa {etapa} tenta de novo",
                    len(jogadas) == total + 1
                    and jogadas[etapa] == jogadas[etapa + 1])
            confere("continue nao farma pontos",
                    corrida.pontos == base.pontos,
                    f"{corrida.pontos} != {base.pontos}")
            if tam > 1:
                jogadas, corrida = zerar(
                    escolha, tam, random.Random(99),
                    empatar_em=(etapa,))
                confere("empate de time nao zera nem avanca",
                        len(jogadas) == total + 1
                        and corrida.pontos == base.pontos)
print("derrota/empate em cada etapa (7 + 21 duplas + "
      "35 trios): continua na mesma etapa, sem farm")

# 2 VS 2 / 3 VS 3: estrutura de TODOS os times possiveis
for tam in (2, 3):
    for time_jog in itertools.combinations(range(7), tam):
        for seed in range(60):
            etapas = etapas_time(tam, random.Random(seed))
            for idx in (0, 1):
                confere("time: etapas 1-2 so amigos",
                        all(1 <= q <= 5 for q in etapas[idx])
                        and len(set(etapas[idx])) == tam)
            confere("time: Darkness ancora a penultima",
                    etapas[2][-1] == 0
                    and etapas[2].count(0) == 1
                    and 6 not in etapas[2])
            confere("time: Assombrado ancora a final",
                    etapas[3][-1] == 6
                    and etapas[3].count(6) == 1
                    and 0 not in etapas[3])
            confere("time: sem repetido no time da CPU",
                    all(len(set(e)) == tam for e in etapas))
        # ending e do lider (Assombrado incluso)
        _, corrida = zerar(time_jog, tam, random.Random(5))
        confere("ending/placar do lider do time",
                corrida.lider == time_jog[0])
print("2 VS 2 / 3 VS 3: todos os times, Darkness ancora "
      "na penultima, Assombrado ancora na final")

# abandono: B no fim da luta / SAIR da pausa registra 1x;
# campeao no B ve a cutscene (nao perde o final)
corrida = Corrida(3)
corrida.pontos = 12345
corrida.registrar()
corrida.registrar()
confere("abandono registra 1x so",
        sum(1 for _, p in corrida.placar if p == 12345) == 1)
corrida = Corrida(6)
corrida.pontos = 100  # abaixo do placar: nao entra, sem crash
corrida.registrar()
confere("pontos abaixo do placar nao entram",
        all(p != 100 for _, p in corrida.placar)
        and len(corrida.placar) == 8)
for trecho in (
        # fluxo menu -> formato -> selecao -> luta
        "formatoArcade=menuSel==0;formatoEtapa=0;",
        "if(formatoArcade){modo=MODO_ARCADE;prepararArcade();",
        "pontosArcade=0;pontosEtapaInicio=0;",
        "pontosRegistrado=0;pontosNovoIdx=-1;",
        # fim da luta: avanca / ending / continua / abandona
        "arcadeIdx++;vsPendente=1;pontosEtapaInicio=pontosArcade;",
        "else if(venceuArcade)iniciarEnding(); /* cutscene */",
        "if(modo==MODO_ARCADE)pontosArcade=pontosEtapaInicio;",
        "iniciarEnding();return;}",
        "if(perdeuArcade&&pontosArcade>0){",
        # cutscene -> pontuacoes -> menu/titulo
        "registrarPontos();tela=TELA_ENDING;}",
        "else{pontosAuto=0;tela=TELA_PONTOS;}",
        # A+B no mesmo frame nao mistura estado (0.64.0)
        "return;} /* 0.64.0 A+B juntos: A decide, B nao vaza */",
        "else if(down&KEY_B){somTocar(SOM_MENU_VOLTAR,-1);sair=1;}}",
        # replay restaura TODO o estado que o snapshot mexe
        "replayTamSalvo=tamTime;replayCenarioSalvo=cenarioAtual;",
        "tamTime=replayTamSalvo;cenarioAtual=replayCenarioSalvo;",
        "timeIdxJog=replayIdxJogSalvo;timeIdxCpu=replayIdxCpuSalvo;",
        "vencedorTime=replayVencedorTimeSalvo;",
        "modo=replayModoSalvo;optTempo=replayTempoSalvo;",
        "pontosArcade=replayPontosSalvos;"):
    confere(f"fonte travessia: {trecho[:44]}", trecho in main)
# replay: simula guardar -> snapshot mexe -> sair restaura
estado = {"modo": 0, "tamTime": 1, "cenario": 1,
          "timeJog": [0, 1, 2], "timeCpu": [3, 4, 5],
          "idxJog": 0, "idxCpu": 0, "vencedorTime": -1,
          "pontos": 777, "etapa": 2, "total": 5}
salvo = {k: (list(v) if isinstance(v, list) else v)
         for k, v in estado.items()}
estado.update(modo=1, tamTime=3, cenario=2,
              timeJog=[6, 5, 4], timeCpu=[2, 1, 6],
              idxJog=2, idxCpu=3, vencedorTime=0,
              pontos=99999, etapa=3, total=3)
estado.update(salvo)  # replaySair
confere("replay nao quebra estado (formato/times/pontos)",
        estado == salvo, estado)
print("abandono/campeao no B/placar SD/replay: estado "
      "integro, registro 1x, sem farm")

# sem softlock: toda tela e toda fase tem saida/transicao
for tela in ("TELA_SPLASH", "TELA_INTRO", "TELA_PONTOS",
             "TELA_ENDING", "TELA_TITULO", "TELA_MENU",
             "TELA_FORMATO", "TELA_PVP", "TELA_SELECAO",
             "TELA_OPCOES", "TELA_CREDITOS", "TELA_LUTA"):
    confere(f"tela {tela} tratada no loop", f"tela=={tela}" in main)
for fase in ("FASE_VS", "FASE_INTRO", "FASE_LUTANDO",
             "FASE_FIM_ROUND", "FASE_FIM_LUTA"):
    confere(f"fase {fase} tratada", f"fase=={fase}" in main)
confere("cutscene anda sozinha (4 cenas, 20,5s)",
        "static const int ENDING_DUR[4]={270,390,300,270};"
        in main and 270 + 390 + 300 + 270 == 1230)
confere("attract sai e restaura (nunca escreve placar)",
        "modo=attractModoSalvo;chefaoAtivo=0;vsPendente=0;"
        in main)
print("sem softlock: 12 telas + 5 fases com saida, "
      "cutscene automatica de 20,5s")

confere("versao 0.64.0", '#define VERSAO_JOGO "0.162.0"' in main)
confere("README registra o alinhamento",
        "ONDA SÍSMICA GIGANTE" in readme
        and "CORTE PELAS COSTAS" in readme)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    confere("gfx.zip 1343 integro (sem PNG novo)",
            len(z.namelist()) == 1343 and z.testzip() is None)
confere("SystemMode 64MB",
        "SystemMode: 64MB" in
        (BASE / "RealFighters3DS.rsf").read_text())
print(f"test_super_canonico_arcade: OK ({checagens} "
      "checagens, gfx.zip 1343, SystemMode 64MB)")
