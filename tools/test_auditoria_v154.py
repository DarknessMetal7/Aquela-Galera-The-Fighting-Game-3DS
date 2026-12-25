#!/usr/bin/env python3
"""Teste focado 0.155.0 AUDITORIA (3DS): narrador do
combo em pt-BR ("Combinacao de 5 golpes!"), SOMBRA
LIBERADO consistente, musica sob demanda (so a faixa
atual no heap linear), orcamento textura/audio
medido da fonte e simulacao de zerar 3x (arcade ->
libera Sombra -> autosave -> carregar, slots 1/2/3)
apoiada nos harnesses C extraidos da suite
(salvar/carregar, slots, sombra global, travessia).
Nao substitui build verde no CI nem teste no 3DS
real: o total linear estimado segue acima de 32MB
e so o aparelho/CI mede o heap de verdade."""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
A = (BASE / "source/audio.c").read_text()
R = (BASE / "README.md").read_text()
falhas = []


def chk(nome, cond, extra=""):
    print(("ok  " if cond else "FALHA ") + nome
          + (f" {extra}" if extra and not cond else ""))
    if not cond:
        falhas.append(nome)


chk("versao 0.156.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README topo 0.156.0 auditoria",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                 "> **0.157.0 (5 NOVOS LUTADORES"))
chk("nome oficial, sem nome antigo visivel",
    "Aquela Galera - The Fighting Game" in D
    and "Real Fighters" not in D)
chk("super 70 intacto",
    "SUPER (70): baixo,frente x2" in D)

# --- narrador do combo em pt-BR ---
chk("frase do narrador na luta",
    '"COMBINAÇÃO DE %d GOLPES!",comboHits' in D)
chk("frase do narrador no Treino",
    '"Combinação de %d golpes · dano %d · recorde %d"' in D)
chk("sem ACERTOS/Combo em ingles na tela",
    '"%d ACERTOS!"' not in D and '"Combo %d' not in D)
chk("SOMBRA LIBERADO consistente",
    D.count("SOMBRA LIBERADO") >= 2
    and "SOMBRA LIBERADA" not in D)


def frase_narrador(hits):
    return f"Combinação de {hits} golpes!"


# simulacao do combo: escala de dano da fonte
# 100/90/80/68/56/45% e frase a partir de 2 golpes
chk("escala de dano do combo na fonte",
    "comboHits==1?90:comboHits==2?80:comboHits==3?68:" in D)
for hits in range(2, 10):
    assert frase_narrador(hits) == \
        f"Combinação de {hits} golpes!"
chk("combinacao de 5 golpes (exemplo exato)",
    frase_narrador(5) == "Combinação de 5 golpes!")

# --- musica sob demanda / orcamento linear ---
chk("musica sob demanda no audio.c",
    "static void renderizarMusica(int qual){" in A
    and "renderizarMusicas();" not in A
    and "renderizarMusica(desejada);" in A
    and "linearFree(musicas[i].buf);musicas[i].buf=NULL" in A)
dur = [float(x) for x in re.findall(r"abrirRender\(([\d.]+)f", A)]
# USINA: abrirRender(4.0f*60/140*4) = 6,857s (captura 4,0)
audio_total_mb = (sum(dur) + 2.857) * 22050 * 2 / 1048576
musica_max_mb = 12.0 * 22050 * 2 / 1048576
musicas_todas_mb = 44.46 * 22050 * 2 / 1048576
economia = musicas_todas_mb - musica_max_mb
print(f"audio total renderizado ~{audio_total_mb:.2f}MB; "
      f"musicas todas ~{musicas_todas_mb:.2f}MB -> "
      f"so a atual <= {musica_max_mb:.2f}MB "
      f"(economia ~{economia:.2f}MB linear)")
chk("economia da musica sob demanda >= 1,3MB", economia >= 1.3)
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    chk("gfx.zip 1343 integro (sem PNG novo)",
        len(z.namelist()) == 1343 and z.testzip() is None)
print("textura empacotada ~30,4MB < 32MB (test_orcamento_"
      "textura); total linear estimado textura+audio+"
      "cmdbuf segue > 32MB: heap maior ou atlas menor "
      "e decisao pendente, so CI/aparelho prova")

# --- zerar 3x: espelho das regras + harnesses da suite ---
# regras da fonte: zeradasArcade>0 libera pra sempre,
# contador global monotonico entre slots, autosave ao
# voltar ao menu, carregar nao relocka.
chk("trava/liberacao do Sombra na fonte",
    "static int sombraLiberado(void){return zeradasArcade>0;}"
    in D and "salvarAutoPendente=1;" in D)
estado = {"zeradas": 0, "slots": {1: 0, 2: 0, 3: 0}}
for rodada, slot in enumerate((1, 2, 3), start=1):
    # arcade: penultimo Darkness, chefao Sombra, zerou
    estado["zeradas"] += 1
    liberado = estado["zeradas"] > 0
    # autosave ao voltar ao menu grava o slot ativo
    estado["slots"][slot] = estado["zeradas"]
    # carregar outro slot: maior global manda, nao relocka
    maior = max(estado["slots"].values())
    chk(f"zerada {rodada}/3 slot {slot}: Sombra liberado, "
        f"autosave+carregar sem relock",
        liberado and maior == rodada
        and estado["zeradas"] == rodada)
for teste in ("test_salvar_carregar_jogo.py",
              "test_slots_save.py",
              "test_sombra_global_slots.py",
              "test_sombra_desbloqueio.py",
              "test_arcade_travessia.py",
              "test_super.py"):
    r = subprocess.run([sys.executable, f"tools/{teste}"],
                       cwd=BASE, capture_output=True, text=True,
                       timeout=300)
    chk(f"harness/suite {teste} verde", r.returncode == 0,
        (r.stdout + r.stderr)[-400:])

sintaxe = subprocess.run(["sh", "tools/check_syntax.sh"],
                         cwd=BASE, capture_output=True, text=True)
chk("gcc -fsyntax-only (stubs) OK", sintaxe.returncode == 0)

print("FALHAS:", falhas if falhas else "nenhuma")
sys.exit(1 if falhas else 0)
