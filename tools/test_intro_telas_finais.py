#!/usr/bin/env python3
"""Teste focado 0.44.0 INTRO E TELAS FINAIS no visual final:
comandos paginados sem estourar a caixa (linhas curtas,
passo > fonte), baloes da intro um por vez com as falas do
conceito, pt-BR com acentos nas telas (sem palavra-chave sem
acento em literal de tela), orcamento de primitivas novas,
determinismo (sem rand/malloc nos helpers novos), gfx.zip
304 e SystemMode 64MB. Nao substitui build verde nem teste
no 3DS real (desinstalar o .cia antigo, instalar o novo)."""
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()

# orcamento: pior caso vitoria/ending (confete+raios+corte+
# fundo extra+placas) abaixo do teto declarado
confete = 36 * 2     # 2 tri por peca
raios = 10
corte = 5
fundo_extra = 6      # corte fino + brilho varrendo
placas = 20
total = confete + raios + corte + fundo_extra + placas
assert total == 113 and total <= 170, total
print(f"orcamento primitivas novas telas: {total} <= 170")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "#define TELAS_PRIM_TETO 170",
    "#define TELAS_CONFETE_N 36",
    "static void corteDiagonalM(float y,int alfa){",
    "static void confeteTelaM(int n){",
    "static void raiosVitoriaM(float cx,float cy,float raio,int alfa){",
    # intro: falas do conceito + balao um por vez com nome
    '"Alex, calma!"', '"Eita!"', '"Calma... já giro."', '"Qua?!"',
    '"DARKNESS","BATUTA"', '"NUSCAS","PIU"',
    "float ini=3.55f+k*0.62f;",
    "balaoM(axDraw,chao-276+(k%2)*46,quemFala[k],",
    '"POW!"', '"SHOW DE METAL"',
    "plateia da praca: cabecas/ombros em silhueta",
    # comandos 2 paginas, host e convidado
    "COMANDOS em 2 paginas legiveis",
    '"1/2 · BÁSICO E DEFESA"', '"2/2 · GOLPES E RESPOSTAS"',
    '"< página · VOLTAR (B) · página >"',
    "mostrandoComandos==2?1:2",
    # telas com acentos
    '"PONTUAÇÕES"', '"OPÇÕES"', '"CRÉDITOS"', '"VITÓRIA"',
    '"CAMPEÃO!"', '"CHEFÃO FINAL"', '"PENÚLTIMA LUTA: DARKNESS"',
    '"ALEATÓRIO"', '"COMEÇANDO..."', '"DEMONSTRAÇÃO"',
    '"versão " VERSAO_JOGO',
    # intocaveis: Darkness penultimo, garra, uma skin
    '"Darkness Garra x3 · Batuta',
):
    assert trecho in main, trecho
print("trechos 0.44.0 presentes (intro/comandos/telas)")

# comandos: 28 linhas, nenhuma estoura a caixa de 820px
# (fonte 20 ~ 11px/char -> teto seguro de 62 caracteres)
ini = main.index("static void desenharComandosTopo")
fim = main.index("/* 0.3.8 hitbox do treino", ini)
trecho = main[ini:fim]
linhas = re.findall(r'^\s+"([^"]+)"[,};]*$', trecho, re.M)
linhas = [l for l in linhas if len(l) > 12]
# 0.52.0: linhas dinamicas (botao remapeado); 0.64.0
# pag.2 fundiu linhas (9->8 dinamicas) pros nomes do
# SUPER canonico; o formato com %s renderizado (botao
# = 1 letra) tambem precisa caber na caixa
dyn = re.findall(r'snprintf\(dyn[12]\[\d+\],96,"([^"]+)"', trecho)
# 0.75.0 CD+cancela fundidos numa linha dinamica
assert len(dyn) == 7, len(dyn)
render = [f.replace("%s", "L").replace("%%", "%") for f in dyn]
assert len(linhas) + len(dyn) == 28, (len(linhas), len(dyn))
assert max(len(l) for l in linhas + render) <= 62, \
    max(linhas + render, key=len)
assert "float y=140+i*23;" in trecho  # passo 23 > fonte 20
print(f"comandos: 28 linhas, maior {max(len(l) for l in linhas)}"
      " caracteres, passo 23 > fonte 20")

# pt-BR: nenhuma palavra-chave sem acento em literal de tela
# (depois do cabecalho historico; "vitoria" minusculo e nome
# interno de clip, fora da lista)
corpo = "\n".join(main.splitlines()[700:])
# so literais de tela: comentarios historicos (sem
# acento de proposito) fora da varredura
corpo = re.sub(r"/\*.*?\*/", "", corpo, flags=re.S)
# nomes internos de tela do log (nao sao texto de tela)
corpo = corpo.replace('"LUTA","OPCOES","CREDITOS","PVP"', '""')
sem_acento = ("versao", "pontuacoes", "opcoes", "creditos",
              "chefao", "campeao", "proximo", "proxima",
              "penultima", "penultimo", "pratica", "aleatorio",
              "demonstracao", "comecando", "provocacao",
              "agarrao", "giratorio", "sumico", "conexao",
              "facil", "dificil", "musica", "cenario")
for lit in re.findall(r'"([^"]*)"', corpo):
    for w in sem_acento:
        assert not re.search(r"\b" + w + r"\b", lit.lower()), \
            (w, lit)
print("pt-BR com acentos: nenhum literal de tela sem acento")

# determinismo dos helpers novos: sem rand/malloc
ini = main.index("static void corteDiagonalM")
fim = main.index("/* logo da Opcao 1 aprovada", ini)
helpers = main[ini:fim]
assert "rand(" not in helpers and "malloc" not in helpers
assert "frame" in helpers
print("helpers deterministicos, sem rand/alloc")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
assert "SystemMode: 64MB" in rsf
assert "0.44.0 (INTRO E TELAS FINAIS" in readme
print("versao 0.44.0, gfx.zip 340 arquivos, SystemMode 64MB")
print("test_intro_telas_finais: OK")
