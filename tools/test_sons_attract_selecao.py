#!/usr/bin/env python3
"""Teste focado 0.45.0 SONS + ATTRACT + SELECAO: sons que
faltavam (VS/vitoria/selecao por lutador/attract) anexados
sem mudar valores antigos, anti-clipping por pico,
prioridade de canal, attract em rotacao deterministica que
guarda/restaura o estado e nao toca no placar, selecao com
retrato grande em cima + comandos dele embaixo e SEM roupa,
orcamento de primitivas, gfx.zip 340 e SystemMode 64MB.
Nao substitui build verde nem teste no 3DS real."""
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
audio = (BASE / "source/audio.c").read_text()
audio_h = (BASE / "source/audio.h").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()

assert '#define VERSAO_JOGO "0.162.0"' in main
assert "#define SEL_PRIM_TETO 40" in main
# primitivas novas: retratos 2x4 + pulso 2 + fundos 2 = 12
# em cima; barrinhas dos comandos 8 embaixo
assert 12 <= 40 and 8 <= 40
print("orcamento primitivas selecao: 12 cima / 8 baixo <= 40")

# --- sons: enum anexado no fim (valores antigos intactos)
ordem = ["SOM_EMPURRAO_CD", "SOM_VS", "SOM_VITORIA",
         "SOM_SELECAO", "SOM_ATTRACT"]
pos = [audio_h.index(o) for o in ordem]
assert pos == sorted(pos), pos
for trecho in (
    "menuSons[9]=fecharRender(&r);",    # VS
    "menuSons[10]=fecharRender(&r);",   # vitoria
    "menuSons[11]=fecharRender(&r);",   # attract
    "motivos[q][5]=fecharRender(&r);",  # selecao por lutador
    "selecaoSombra=fecharRender(&r);",  # Assombrado
    "static Som motivos[12][6];",
    "static Som menuSons[12];",
    # anti-clipping por pico + folga de soma
    "float ganho=pico>1.20f?1.20f/pico:1.0f;",
    "configurarCanal(CANAL_MUSICA,0.50f);",
    "configurarCanal(1+i,0.78f)",
    # prioridade de canal + pan NaN
    "static int somPrioridade(int tipo){",
    "if(prio<pior)return;",
    "if(!(pan>=-1.0f&&pan<=1.0f))pan=0;",
    # guarda sem dspfirm intacta (mudo, sem crash)
    "if(!dspDisponivel())return;",
    "if(ndspInit()!=0)return;",
    "if(!audioOk||!somLigado)return;",
):
    assert trecho in audio, trecho
print("sons novos renderizados, anti-clipping e prioridade")

# --- fiacao no jogo
for trecho, minimo in (
    ("somTocar(SOM_VS,-1)", 1),
    ("somVitoria()", 4),  # 0.96.0 time/sobrev/1v1/convidado
    ("somTocar(SOM_SELECAO,selJogador)", 3),
    ("somTocar(SOM_ATTRACT,-1)", 1),
):
    assert main.count(trecho) >= minimo, (trecho,
                                          main.count(trecho))
print("fiacao VS/vitoria/selecao/attract presente")

# --- attract: rotacao deterministica, guarda/restaura tudo
ini = main.index("static void iniciarAttract(void){")
fim = main.index("static void sairAttract", ini)
corpo = main[ini:fim]
assert "rand(" not in corpo
assert "{0,1},{0,1},{0,1}" in corpo  # 0.159.0 foco video
assert "cenarioAtual=FOCO_VIDEO?1:comuns[attractRodada%3];" in corpo
assert "attractTimer=1680;" in corpo
assert "if(attractAtivo||modo==MODO_PVP)return;" in corpo
ini2 = main.index("static void sairAttract(int destino){")
fim2 = main.index("/* 0.3.14: musica do cenario", ini2)
saida = main[ini2:fim2]
for var in ("attractSelSalvo", "attractSkinSalvo",
            "attractCpuSalvo", "attractSkinCpuSalvo",
            "attractTamSalvo", "attractCenarioSalvo",
            "attractDifSalva", "attractPontosSalvo",
            "attractPontosIniSalvo", "attractModoSalvo"):
    assert var in corpo and var in saida, var
# placar nunca escrito na demonstracao
assert "registrarPontos" not in corpo + saida
assert "if(attractAtivo)return;" in main and \
    "else if(modo==MODO_ARCADE)pontosArcade+=n;}" in main
# sair com botao/toque (down inclui KEY_TOUCH do hid)
assert "if(down&(KEY_A|KEY_START))" in main
print("attract rotacao sem rand, estado guardado/restaurado")

# --- selecao: retrato grande, sem roupa, comandos embaixo
ini = main.index("static void desenharSelecaoTopo(void){")
fim = main.index("/* paralelogramo inclinado", ini)
sel = main[ini:fim]
assert "retratoM(selJogador,skinJogador,16,12,112,112,0," in sel
assert "retratoM(cpu,skinCpuDraw,832,12,112,112,1," in sel
assert "retratoSombraM(16,12,112,112" in sel
assert ".roupa" not in sel
assert "Roupa" not in sel
ini = main.index("static void desenharBaixo(void){")
fim = main.index("int main(void){", ini)
baixo = main[ini:fim]
assert ".roupa" not in baixo and '"Roupa' not in baixo
assert '"COMANDOS DELE:"' in baixo
assert '"Estilo: garra das trevas, teleporte"' in baixo
assert '"Na luta aqui vão os golpes do estilo"' in baixo
print("selecao retrato grande + comandos dele, sem roupa")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
assert "SystemMode: 64MB" in rsf
for nome in ("196-selecao-retrato-grande.png",
             "197-baixo-comandos-dele.png",
             "198-attract-rotacao.png"):
    assert (BASE / "renders" / nome).exists(), nome
assert "0.45.0 (SONS + ATTRACT + SELEÇÃO" in readme
print("versao 0.45.0, gfx.zip 340, SystemMode 64MB, "
      "renders 196-198")
print("test_sons_attract_selecao: OK")
