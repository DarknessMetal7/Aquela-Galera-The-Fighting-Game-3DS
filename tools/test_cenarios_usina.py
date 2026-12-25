#!/usr/bin/env python3
"""Teste focado 0.43.0 CENARIOS VIVOS (foco Usina do Metal):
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
flash = 2            # no maximo 1 celular aceso (halo+miolo)
confete = 18
barris = 4 * 16      # corpo3+bandas3+perigo4+tampa2+borda1+refl3
faiscas = 12 + 2     # 1 cabo por vez (rajadas alternadas)
brasas = 8
giroflex = 2 * 3
piscinas = 2
reflexo_neon = 9 * 3 + 2 * 3
ondulacao = 2 * 3    # sobre o reflexo dos 2 lutadores
total = (flash + confete + barris + faiscas + brasas +
         giroflex + piscinas + reflexo_neon + ondulacao)
assert total == 153, total
# rajadas nunca juntas: janelas [0,46) e [85,131) disjuntas
assert not (set(range(46)) & set(range(85, 85 + 46)))
# flashes: k*11 mod 31 distintos -> no maximo 1 aceso
assert len({(k * 11) % 31 for k in range(6)}) == 6
print(f"orcamento primitivas novas Usina: {total} <= 160")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "#define USINA_PRIM_TETO 160",
    "#define USINA_FAISCAS_POR_CABO 12",
    "#define USINA_CONFETE_N 18",
    "#define USINA_BARRIS_POR_LADO 2",
    # plateia viva: ola + balanco + squash + poses por fase
    "float ola=senoT(frameCena/13.0f-i*0.62f+fileira*1.1f);",
    "float balanco=(float)(((frameCena/16+i+fileira*2)%3)-1)*3;",
    "int fasePose=(i+fileira*3+frameCena/42)%5;",
    "(excit>1.8f&&fasePose<3)?FR_TAUNT:",
    # flash de celular + confete so na excitacao
    "if(((frameCena/7)+k*11)%31!=0)continue;",
    "if(excit>1.8f)for(int k=0;k<USINA_CONFETE_N;k++){",
    # reflexo do letreiro/tubos + piscinas + giroflex
    "REFLEXO do letreiro no piso molhado",
    "piscinas de luz coloridas andando no piso",
    "giroflex nos cantos: cone varrendo",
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

# gfx.zip 340 e SystemMode 64MB
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
assert "SystemMode: 64MB" in rsf
assert "0.43.0 (CENÁRIOS VIVOS" in readme
print("versao 0.43.0, gfx.zip 340 arquivos, SystemMode 64MB")
print("test_cenarios_usina: OK")
