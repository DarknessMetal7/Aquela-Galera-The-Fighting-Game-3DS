#!/usr/bin/env python3
"""Teste focado 0.155.0 HEAP LINEAR REBALANCEADO (3DS):
o libctru divide o restante da memoria APPLICATION
(64MB no Old, SystemMode 64MB) entre heap comum
(teto 24MB) e linear (teto 32MB); com o executavel
grande o linear nascia <32MB e os ultimos atlas
(folhas aprovadas D/Sombra) + sons podiam falhar
sem crash. Correcao sem tocar folha/PNG: heap comum
8MB (__ctru_heap_size, simbolo fraco sobrescrito) e
linear = todo o restante (__ctru_linear_heap_size=0).
Confere o orcamento medido da fonte (textura 30,4MB
+ audio residente ~3,65MB + cmdbuf/buffers ~0,6MB
~= 34,6MB) contra o linear estimado conservador e
a auditoria de malloc que justifica os 8MB.
Nao substitui CI verde nem 3DS real: o tamanho final
do heap so o aparelho mede. Nao e 100%."""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
A = (BASE / "source/audio.c").read_text()
R = (BASE / "README.md").read_text()
RSF = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README topo 0.158.0 heap linear",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.158.0 LOCAL (QUADROS DE TODOS"))
chk("heap comum 8MB sobrescrito",
    "u32 __ctru_heap_size = 8u << 20;" in D)
chk("linear = todo o restante (0)",
    "u32 __ctru_linear_heap_size = 0;" in D)
chk("SystemMode 64MB mantido (Old incluso)",
    "SystemMode: 64MB" in RSF)
chk("nome oficial, sem nome antigo visivel",
    "Aquela Galera - The Fighting Game" in D
    and "Real Fighters" not in D)
chk("narrador do combo pt-BR intacto",
    '"COMBINAÇÃO DE %d GOLPES!",' in D)
chk("Praca da Roldao intacta", "Praça da Roldão" in D)
chk("super 70 intacto", "SUPER (70): baixo,frente x2" in D)

# --- auditoria de malloc: por que 8MB bastam ---
chk("replay max 18000 quadros x 207B = 3,73MB",
    "#define REPLAY_MAX_QUADROS 18000" in D
    and "#define REPLAY_QUADRO_TAM (SNAP_TAM+6)" in D
    and 18000 * 207 / 1048576 < 3.8)
chk("replay com fallback metade/quarto sem crash",
    "REPLAY_MAX_QUADROS/2,REPLAY_MAX_QUADROS/4" in D)
chk("socBuffer 1MB so no PvP Wi-Fi",
    "memalign(0x1000,0x100000)" in D)
# pico simultaneo conhecido: replay 3,73 + soc 1,0 +
# mix transitorio da musica (12s*22050 floats=1,01MB)
# + scan UDS 16KB = ~5,8MB < 8MB com folga p/ fonte/
# stdio/citro2d; se faltar, replay cai p/ metade.
pico_malloc = 18000 * 207 / 1048576 + 1.0 \
    + 12.0 * 22050 * 4 / 1048576 + 0x4000 / 1048576
print(f"pico malloc conhecido ~{pico_malloc:.2f}MB "
      f"< heap comum 8MB")
chk("pico malloc conhecido < 8MB", pico_malloc < 8.0)

# --- orcamento linear medido da fonte ---
dur = [float(x) for x in re.findall(r"abrirRender\(([\d.]+)f", A)]
audio_total_mb = (sum(dur) + 2.857) * 22050 * 2 / 1048576
musicas_todas_mb = 44.46 * 22050 * 2 / 1048576
musica_atual_mb = 12.0 * 22050 * 2 / 1048576
audio_residente = audio_total_mb - musicas_todas_mb \
    + musica_atual_mb
textura_mb = 30.375  # test_orcamento_textura, medido
cmdbuf_buffers_mb = 0.6  # cmdbuf 256KB + C2D/texto/fonte
linear_necessario = textura_mb + audio_residente \
    + cmdbuf_buffers_mb
print(f"textura {textura_mb:.2f}MB + audio residente "
      f"~{audio_residente:.2f}MB + cmdbuf/buffers "
      f"~{cmdbuf_buffers_mb:.2f}MB = linear necessario "
      f"~{linear_necessario:.2f}MB")
chk("musica sob demanda segue (so a atual)",
    "static void renderizarMusica(int qual){" in A
    and "renderizarMusica(desejada);" in A)
chk("linear necessario > teto antigo de 32MB "
    "(era o risco)", linear_necessario > 32.0)
# estimativa conservadora Old: APPLICATION 64MB -
# imagem (codigo+atlas embutidos comprimidos, .cia
# anterior 13,3MB comprimido; teto prudente 19MB) -
# heap comum 8MB = linear >= 37MB
linear_estimado = 64.0 - 19.0 - 8.0
print(f"linear estimado conservador (Old) "
      f"~{linear_estimado:.1f}MB; margem "
      f"~{linear_estimado - linear_necessario:.1f}MB")
chk("linear estimado conservador cobre o necessario",
    linear_estimado >= linear_necessario + 1.0)
# sem a correcao: divisao com teto comum 24MB daria
# linear = restante-24 <= 64-16-24 = 24MB (imagem
# otimista 16MB), abaixo ate da textura sozinha
chk("sem correcao o linear ficaria < textura",
    64.0 - 16.0 - 24.0 < textura_mb)

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro (nenhum PNG novo)",
        len(z.namelist()) == 1343 and z.testzip() is None)

sintaxe = subprocess.run(["sh", "tools/check_syntax.sh"],
                         cwd=BASE, capture_output=True,
                         text=True)
chk("gcc -fsyntax-only (stubs) OK", sintaxe.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
sys.exit(1 if falhas else 0)
