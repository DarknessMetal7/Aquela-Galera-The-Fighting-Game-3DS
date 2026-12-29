#!/usr/bin/env python3
"""Teste focado CENARIOS VIVOS (foco Usina do Metal).

ATUALIZADO 2026-12-26 (CENARIOS_2026_12_26): o teste era da
0.43.0 e pinava a versao 0.162.0 e elementos removidos de
proposito em 2026-12-22 (plateia das tribos com poses,
confete e giroflex de codigo competindo com os lutadores;
a plateia virou silhueta generica atras da grade, igual ao
video) e a contagem antiga do gfx.zip (1343). As assercoes
abaixo conferem a forma ATUAL com a mesma intencao:
orcamento de primitivas, determinismo, elementos vivos
presentes, frame data intacto e gfx.zip atual. Nao e defeito
do jogo: e o teste que ficou obsoleto.
asserts no fonte + conta de orcamento de primitivas novas
(pior caso combo+K.O.) + determinismo (frameCena, sem rand
no desenho do cenario) + gfx.zip 340 + SystemMode 64MB +
frame data/CD intactos. Nao substitui build verde nem
teste no 3DS real."""
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()

# orcamento: conta real das primitivas novas no pior caso
flash = 2            # flashes de celular raros (halo+miolo)
barris = 4 * 16      # corpo3+bandas3+perigo4+tampa2+borda1+refl3
faiscas = 12 + 2     # 1 cabo por vez (rajadas alternadas)
brasas = 8
piscinas = 2
reflexo_neon = 9 * 3 + 2 * 3
ondulacao = 2 * 3    # sobre o reflexo dos 2 lutadores
# confete/giroflex/plateia das tribos sairam em 2026-12-22
total = (flash + barris + faiscas + brasas +
         piscinas + reflexo_neon + ondulacao)
assert total == 129, total
# rajadas nunca juntas: janelas [0,46) e [85,131) disjuntas
assert not (set(range(46)) & set(range(85, 85 + 46)))
# flashes: k*11 mod 31 distintos -> no maximo 1 aceso
assert len({(k * 11) % 31 for k in range(6)}) == 6
print(f"orcamento primitivas novas Usina: {total} <= 160")

for trecho in (
    '#define VERSAO_JOGO "0.240.0"',  # bump CENARIOS_2026_12_26
    "#define USINA_PRIM_TETO 160",
    "#define USINA_FAISCAS_POR_CABO 12",
    "#define USINA_CONFETE_N 18",
    "#define USINA_BARRIS_POR_LADO 2",
    # plateia viva atual: silhueta atras da grade pulando
    # com a excitacao (tribos/poses sairam em 2026-12-22)
    "plateia em silhueta atras da grade do palco",
    "float pulo=fabsf(senoT(frameCena/(17.0f-(i%4)*2)+",
    # flash de celular deterministico e raro
    "if(((frameCena/7)+k*11)%31!=0)continue;",
    # reflexo do letreiro/tubos + piscinas
    "REFLEXO do letreiro no piso molhado",
    "piscinas de luz coloridas andando no piso",
    # barris: tremem no hitstop, brilho, reflexo
    "BARRIS de metal dos dois lados do palco",
    "if(hitstop>0)bx+=(hitstop%2)?2:-2;",
    # faiscas: rajadas alternadas, arco com gravidade
    "FAISCAS de cabos rompidos",
    "int ciclo=(frameCena+lado*85)%170;",
    "float fy=ey-34*t+150*t*t;",
    # outros cenarios
    "aneis de goteira",
    "grade de piso pulsante + pilares holograficos",
    # ondulacao neon so na Usina, sprite intacto
    "if(cenarioAtual==1)for(int v=0;v<3;v++){",
    # frame data / CD intactos
    "#define CD_STARTUP 14", "#define CD_ATIVO 4",
    "#define CD_RECUPERACAO 20", "#define CD_DANO 9",
):
    assert trecho in main, trecho
print("trechos 0.43.0 presentes, CD/frame data intactos")

# determinismo: trecho do cenario sem rand/malloc
ini = main.index("static void desenharCenarioM")
fim = main.index("static void faixaHudM")
trecho_cenario = main[ini:fim]
assert "rand(" not in trecho_cenario
assert "malloc" not in trecho_cenario
assert trecho_cenario.count("frameCena") >= 20
# sem raposa/bola roxa no trecho novo
assert "raposa" not in trecho_cenario.lower()
print("cenario deterministico (frameCena), sem rand/alloc")

# gfx.zip atual (1962 entradas com cenario_praca.png) e
# SystemMode 64MB; historico 0.43.0 segue no README
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
    assert len(nomes) == 1962, len(nomes)
    assert "gfx/cenario_praca.png" in nomes
    assert "gfx/cenario_treino.png" in nomes
assert "SystemMode: 64MB" in rsf
assert "0.43.0 (CENÁRIOS VIVOS" in readme
print("gfx.zip 1962 entradas, SystemMode 64MB")
print("test_cenarios_usina: OK")
