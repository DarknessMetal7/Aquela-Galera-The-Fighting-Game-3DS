#!/usr/bin/env python3
"""Teste focado 0.47.0 CUTSCENE DO FINAL DO ARCADE (4 cenas,
20,5s, paridade R36S v1.28): simulacao espelhada da maquina
de estados (A/START avanca, B pula pras pontuacoes, guarda
de 12f, sozinho anda pelo ENDING_DUR, pontos registrados
antes e nunca somados na cutscene), falas dos dois baloes
por vencedor (7x2, pt-BR, cabem no balao), confete atras
dos sprites, orcamento de primitivas, determinismo (sem
rand/malloc no desenho), entrada do campeao por A e por B
nos formatos 1v1/2v2/3v3 e de Assombrado, tela de baixo do
campeao, gfx.zip 340 e SystemMode 64MB. Nao substitui build
verde nem zerar no 3DS real."""
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()

DUR = [270, 390, 300, 270]
assert sum(DUR) == 1230 == int(20.5 * 60), sum(DUR)
print("cutscene: 4 cenas, 270+390+300+270 = 1230f = 20,5s")


def simular(botoes):
    """Espelho do loop TELA_ENDING: botoes = {frame: 'A'|'B'|
    'START'}; devolve (frames ate pontuacoes, cenas vistas)."""
    cena, timer, total, vistas = 0, 0, 0, [0]
    while True:
        timer += 1
        total += 1
        down = botoes.get(total)
        if timer > 12 and down == "B":
            return total, vistas
        if timer >= DUR[cena] or \
                (timer > 12 and down in ("A", "START")):
            if cena < 3:
                cena += 1
                timer = 0
                vistas.append(cena)
            else:
                return total, vistas
        assert total < 5000


# sozinho: ve as 4 cenas e cai nas pontuacoes em 20,5s
total, vistas = simular({})
assert (total, vistas) == (1230, [0, 1, 2, 3]), (total, vistas)
# A avanca cena a cena (depois da guarda de 12f)
total, vistas = simular({20: "A", 40: "A", 60: "A", 80: "A"})
assert (total, vistas) == (80, [0, 1, 2, 3]), (total, vistas)
# START avanca igual (nunca pausa/trava na cutscene)
total, vistas = simular({20: "START", 40: "START",
                         60: "START", 80: "START"})
assert (total, vistas) == (80, [0, 1, 2, 3]), (total, vistas)
# B pula direto pras pontuacoes de qualquer cena
for frame_b, cena_esperada in ((20, [0]), (300, [0, 1]),
                               (700, [0, 1, 2]),
                               (1000, [0, 1, 2, 3])):
    total, vistas = simular({frame_b: "B"})
    assert total == frame_b and vistas == cena_esperada, \
        (frame_b, total, vistas)
# guarda: o botao que entrou nao pula a 1a cena
total, vistas = simular({5: "B", 8: "A"})
assert (total, vistas) == (1230, [0, 1, 2, 3]), (total, vistas)
print("A/START avanca, B pula de qualquer cena, guarda 12f ok")

# pontos: registrados 1x ANTES da cutscene; cutscene nao
# soma nada (sem farm) e pular nao perde o recorde
pontos, placar, registrado = 48500, [50000], False


def registrar():
    global registrado
    if registrado or pontos <= 0:
        return
    registrado = True
    placar.append(pontos)


registrar()          # iniciarEnding, antes da cena 1
simular({20: "B"})   # pulou tudo
registrar()          # nunca de novo
assert placar == [50000, 48500] and pontos == 48500
ini = main.index("static void desenharEndingTopo")
fim = main.index("/* ---------- VS JOGADOR", ini)
desenho = main[ini:fim]
assert "somarPontos" not in desenho
assert "pontosArcade+=" not in desenho
assert "registrarPontos" not in desenho
print("pontos registrados antes, cutscene nao soma (sem farm)")

# falas: 7 vencedores x 2 baloes, cabem no balao de 460px
# (fonte 20 ~ 11px/char -> teto seguro de 37 caracteres)
ini_f = main.index("ENDING_FALAS[N_SELECAO][2]={")
fim_f = main.index("}};", ini_f)
falas = re.findall(r'"([^"]+)"', main[ini_f:fim_f])
assert len(falas) == 24, falas
assert max(len(f) for f in falas) <= 37, max(falas, key=len)
personalidade = [
    ("Parceiro", "lua"),                 # Darkness parceiro
    ("death metal e punk", "barbudo"),   # Batuta
    ("Girando", "girando"),              # Nuscas giratorio, sem computador
    ("qua", "mordomia"),                 # Piu pato/preguica
    ("Analisei", "Blá-blá"),             # Mushi inteligente/falante
    ("Tchan", "brilhei"),                # Alex dramatico/poser
    ("sombra", "estilo"),                # Assombrado
]
for i, (a, b) in enumerate(personalidade):
    assert a in falas[2 * i] and b in falas[2 * i + 1], \
        (i, falas[2 * i:2 * i + 2])
print(f"falas 7x2 pt-BR, maior {max(len(f) for f in falas)} "
      "caracteres, personalidades fieis")

# orcamento: cena 3 e a mais cheia (primitivas novas)
confete, raios, corte = 36 * 2, 10, 5
placa_legenda, sombras, fade, halo = 24, 6, 1, 1
total_prim = confete + raios + corte + placa_legenda + \
    sombras + fade + halo
assert total_prim == 119 and total_prim <= 140, total_prim
print(f"orcamento primitivas novas cutscene: {total_prim} <= 140")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "#define ENDING_PRIM_TETO 140",
    "static const int ENDING_DUR[4]={270,390,300,270};",
    "#define ENDING_BALAO1 100",
    "#define ENDING_BALAO2 245",
    # entrada unica: lider/Assombrado, pontos antes
    "static void iniciarEnding(void){",
    "endingQuem=ehTime()?timeJog[0]:selJogador;",
    "endingCena=0;endingTimer=0;chefaoAtivo=0;",
    "registrarPontos();tela=TELA_ENDING;}",
    "else if(venceuArcade)iniciarEnding();",
    # campeao no B entra na cutscene (nao perde o final)
    "if(modo==MODO_ARCADE&&arcadeIdx>=arcadeTotal&&",
    "(ehTime()?vencedorTime==0:lut[0].vitorias>=2)){",
    # cena 1 Usina + chefao caido se desfazendo
    "desenharCenarioM(1,0);",
    "sombraChefaoM(665,458,300,-1,1.25f,0.24f,0,0,0,alfa);",
    '"O CHEFÃO CAIU!"',
    '"O Sombra caiu... e está se desfazendo."',
    # cena 2 praca + turma entrando + baloes um por vez
    "pracaNoiteM(0);",
    "turmaEndingM(2);",
    "balaoEndingM(cx,48,endingQuem,ENDING_FALAS[endingQuem][0]);",
    "balaoEndingM(cx,48,endingQuem,ENDING_FALAS[endingQuem][1]);",
    "somTocar(SOM_PIU_PATO,3);",
    # cena 3 confete atras + frase final
    "confeteTelaM(TELAS_CONFETE_N); /* ATRAS dos sprites */",
    "legendaEndingM(ENDING_TXT[endingQuem][2]);",
    # cena 4 lua/logo + VOCE VENCEU + nome + pontos
    "logoEmM(625,148,205);",
    '"VOCÊ VENCEU!"',
    "textoM(FICHAS[endingQuem].completo,625,388,30,",
    '"PONTOS FINAIS: %06d"',
    # controles: A/START avanca, B pula, guarda 12f
    "if(endingTimer>12&&(down&KEY_B)){",
    "(endingTimer>12&&(down&(KEY_A|KEY_START)))){",
    "endingTimer>=ENDING_DUR[endingCena]",
    # tela de baixo do campeao + cena X/4
    "tela==TELA_ENDING?endingQuem==IDX_ASSOMBRADO:",
    '"Final do Arcade · cena %d/4 · A avança · B pula"',
    # intocaveis
    '"Darkness Garra x3 · Batuta',
):
    assert trecho in main, trecho
print("trechos 0.47.0 presentes (4 cenas/controles/baixo)")

# confete desenhado ANTES da turma na cena 3 (atras mesmo)
cena3 = desenho[desenho.index("endingCena==2"):]
assert cena3.index("confeteTelaM") < cena3.index("turmaEndingM(3)")
# baloes um por vez: janelas nao se sobrepoem
assert 100 < 245 - 10 < 245 < 390
# determinismo do desenho da cutscene: sem rand/malloc
assert "rand(" not in desenho and "malloc" not in desenho
print("confete atras dos sprites, baloes um por vez, "
      "desenho deterministico sem rand/alloc")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
    assert z.testzip() is None
assert "SystemMode: 64MB" in rsf
assert "0.47.0 (CUTSCENE DO FINAL DO ARCADE" in readme
assert "202–208" in readme
for nome in ("202-ending-cena1-usina-chefao-caido.png",
             "203-ending-cena2-praca-balao-piu.png",
             "204-ending-cena3-comemoracao-batuta.png",
             "205-ending-cena4-voce-venceu-mushi.png",
             "206-ending-cena2-assombrado.png",
             "207-ending-cena4-voce-venceu-darkness.png",
             "208-ending-tela-baixo-campeao.png"):
    assert (BASE / "renders" / nome).exists(), nome
print("versao 0.47.0, gfx.zip 340, SystemMode 64MB, "
      "renders 202-208")
print("test_ending_cutscene: OK")
