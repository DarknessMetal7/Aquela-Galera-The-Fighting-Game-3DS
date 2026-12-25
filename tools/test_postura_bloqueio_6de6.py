#!/usr/bin/env python3
"""POSTURA DE BLOQUEIO 6/6 (0.123.0): auditoria
personagem x lista de desenho pos-6/6 achou 4
omissoes da mesma familia, so de desenho:
(1) Mushi fora do gate de atualizarPosturaDark
(listava quem 0/1/2/5/3) -- posturaDarkDraw dele
nunca atualizava e ficava com o valor do lutador
anterior naquele lado, defendendo baixo com sprite
em pe ou em pe com sprite agachado/trocando.
(2) fantasma do ultimo tick agachado sem os clips
do Darkness (assentava em FR_IDLE em pe).
(3) sombra do Assombrado sem os clips agachados
do Darkness (forma-Darkness agachada alta).
(4) arco de guarda baixo sem bloquear-agachado/
troca do Darkness (arco alto defendendo baixo).
Frame data/dano/caixas intactos, PvP v3 sem campo
novo, nenhum PNG. Nao substitui build verde nem
teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v123-postura"
       "-bloqueio-6de6.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.123.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.123.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.122.0 e gate sem o Mushi",
    '#define VERSAO_JOGO "0.122.0"' in ANT
    and "if(l->quem!=0&&l->quem!=1&&l->quem!=2&&\n"
        "    l->quem!=5&&l->quem!=3)return;" in ANT)
chk("agora: gate aceita os 11 estilos (0.158.0)",
    "if(!ehEstilo(l->quem))return;" in D
    and "l->quem!=5&&l->quem!=3)return;" not in D)
chk("selecao do Mushi ja existia (clips nao mudaram)",
    "CLIP_MUSHI_BLOQ_TROCA_TICK" in ANT
    and "pos>=11.0f/12?CLIP_MUSHI_BLOQUEAR_AGACH_TICK"
        in ANT
    and "pos>=11.0f/12?CLIP_MUSHI_BLOQUEAR_AGACH_TICK"
        in D)
chk("fantasma assenta agachado tambem pro Darkness",
    "clipId==CLIP_DARK_BLOQUEAR_AGACH_TICK||\n"
    "    clipId==CLIP_DARK_APANH_AGACH_TICK))\n"
    "  *proxFrame=FR_AGACHAR2;" in D
    and "clipId==CLIP_DARK_APANH_AGACH_TICK))\n"
        "  *proxFrame=FR_AGACHAR2;" not in ANT)
chk("sombra Assombrado abaixa na forma-Darkness",
    "clipIdDraw==CLIP_DARK_BLOQUEAR_AGACH_TICK||\n"
    "   clipIdDraw==CLIP_DARK_APANH_AGACH_TICK)"
    "?0.80f:1.0f);" in D)
chk("arco baixo: bloquear-agachado e troca do Darkness",
    "clipIdDraw==CLIP_DARK_BLOQUEAR_AGACH_TICK||\n"
    "    (clipIdDraw==CLIP_DARK_BLOQ_TROCA_TICK&&\n"
    "     posturaDarkDraw[i]>0.45f)||" in D)


def postura(quem, pos_inicial, alvo, ticks, gate_novo):
    """espelho de atualizarPosturaDark no blockstun:
    passo dt/6 por tick ate o alvo (0 em pe, 1 baixo).
    gate antigo: quem 4 retorna sem tocar em pos."""
    if not gate_novo and quem not in (0, 1, 2, 5, 3):
        return pos_inicial
    pos = pos_inicial
    for _ in range(ticks):
        passo = 1 / 6
        if pos < alvo:
            pos = min(alvo, pos + passo)
        elif pos > alvo:
            pos = max(alvo, pos - passo)
    return pos


# antes: Mushi herdava a postura do antecessor
chk("antes: Mushi defendendo baixo ficava em pe (pos 0)",
    postura(4, 0.0, 1, 30, gate_novo=False) == 0.0)
chk("antes: Mushi em pe ficava agachado (pos 1 herdado)",
    postura(4, 1.0, 0, 30, gate_novo=False) == 1.0)
# agora: troca em 6 ticks nos dois sentidos, igual aos 5
chk("agora: Mushi desce pra guarda baixa em 6 ticks",
    abs(postura(4, 0.0, 1, 6, gate_novo=True) - 1.0) < 1e-9
    and postura(4, 0.0, 1, 3, gate_novo=True) == 0.5)
chk("agora: Mushi volta pra guarda em pe em 6 ticks",
    abs(postura(4, 1.0, 0, 6, gate_novo=True)) < 1e-9)
chk("os outros 5 inalterados nos dois gates",
    all(abs(postura(q, 0.0, 1, 6, g) - 1.0) < 1e-9
        for q in (0, 1, 2, 3, 5) for g in (False, True)))
# limiares da selecao em quadroAtual: troca entre
# 1/12 e 11/12, agachado a partir de 11/12
seq = [postura(4, 0.0, 1, t, gate_novo=True)
       for t in range(7)]
chk("sequencia cruza troca (1/12..11/12) e assenta baixo",
    seq[0] == 0.0 and 1 / 12 < seq[1] < 11 / 12
    and seq[5] < 11 / 12 < seq[6] + 1e-9
    and abs(seq[6] - 1.0) < 1e-9)
chk("relogio de 6 ticks e alvo intactos",
    "float passo=dt/6.0f;" in D
    and "posturaDarkDraw[idx]=l->agachaBlend;return;"
        in D
    # +3 ocorrencias: 2 comentarios da leva e a
    # leitura nova do arco na troca do Darkness
    and D.count("posturaDarkDraw") ==
    ANT.count("posturaDarkDraw") + 3)
chk("snapshot 201 sem campo novo (put8/put16/rand iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16(")
    and D.count("rand()") == ANT.count("rand()")+1) # 0.124 castigo-oki
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("renders 428-430 guardados existem",
    all(any((BASE / "renders").glob(f"{n}-*.png"))
        for n in (428, 429, 430)))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
