#!/usr/bin/env python3
"""Teste focado 0.67.0 SUPER MULTI-HIT CINEMATOGRAFICO:
acerto limpo no chao vira sequencia de 5 golpes na grade
dec 12/21/30/39/48 com o MESMO dano total canonico
(particao cumulativa 15/15/20/20/30%, escala do combo
congelada no 1o acerto); defendido/escudo/no ar/whiff
seguem golpe unico de 48f; recuperacao pos-final igual;
tontura/energia/pontos sem farm; clip cicla 9 tempos
derivado do snapshot (PvP v3 e SNAP_TAM intactos).
Nao substitui build verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()

CUM = [0, 15, 30, 50, 70, 100]


def parte(total, pct, etapa):
    return max(1, total * CUM[etapa] * pct // 10000
               - total * CUM[etapa - 1] * pct // 10000)


def sequencia(total, pct):
    return [parte(total, pct, e) for e in range(1, 6)]


SUPER_DANO = [24, 24, 22, 23, 25, 23]
SDM = [32, 32, 30, 31, 34, 31]
# standalone: soma EXATA do golpe unico, final e o maior
for total in SUPER_DANO + SDM:
    seq = sequencia(total, 100)
    assert sum(seq) == total, (total, seq)
    assert seq[-1] == max(seq) and all(p >= 3 for p in seq), seq
print("particao standalone:", {t: sequencia(t, 100)
                               for t in (22, 24, 25, 32)})
# cancelando/combo fundo: escala congelada, soma exata
# do golpe unico escalado (90/80/68/56/45%)
for total in SUPER_DANO + SDM:
    for pct in (90, 80, 68, 56, 45):
        seq = sequencia(total, pct)
        assert sum(seq) == total * pct // 100, (total, pct, seq)
        assert all(p >= 1 for p in seq), seq
assert sequencia(24, 90) == [3, 3, 4, 5, 6]  # soma 21 = 24*90%
print("escala congelada: soma exata em 90/80/68/56/45%")
# modificadores capturados no 1o contato (MAX +15%,
# chefao +25%, contra +20%, puniu +10%): total muda,
# a reparticao continua somando o total modificado
for total in SUPER_DANO:
    for mod in (lambda d: (d * 115 + 50) // 100,
                lambda d: (d * 5 + 3) // 4,
                lambda d: (d * 6 + 4) // 5,
                lambda d: (d * 11 + 5) // 10):
        t = mod(total)
        assert sum(sequencia(t, 100)) == t
        assert sum(sequencia(t, 90)) == t * 90 // 100
print("MAX/chefao/contra/puniu: total capturado reparte exato")

# grade fixa e frame data: startup 12, golpes em
# 12/21/30/39/48, extensao +36 so na sequencia,
# recuperacao depois do final = 36f (a de antes);
# whiff/defendido/no ar = 48f sem extensao
STARTUP, ATIVO, REC, GAP, HITS = 12, 6, 30, 9, 5
assert [STARTUP + GAP * k for k in range(HITS)] == \
    [12, 21, 30, 39, 48]
assert STARTUP + ATIVO + REC == 48
total_seq = 48 + (HITS - 1) * GAP
assert total_seq == 84 and total_seq - 48 == 36
# 1o contato pode atrasar ate dec 17 (ativo 6): o 2o
# golpe continua na grade (dec 21), gap minimo 4f
assert 21 - 17 == 4 and 21 - 12 == 9
# hitstun 26 > gap 9 + hitstop 3: defensor nao escapa
assert 26 > GAP + 3
# janela de contato por golpe: q5/q6/q7 tem hitbox,
# q8 (meio) nao: 3f por golpe da grade
ciclo = [5, 6, 7, 8, 9, 1, 2, 3, 4]
assert ciclo[0] == 5 and ciclo[-1] == 4  # impacto/ant.ativo
print("grade dec 12/21/30/39/48, total 84, rec. pos-final 36f")

# sem farm: energia do defensor +6 uma vez (nao 30),
# tontura so no final pelo total (ganho cap 20, nao a
# soma dos clamps minimos golpe a golpe), pontos do
# combo so no 1o golpe, +300 do super uma vez
assert 6 != 6 * HITS
ganho = lambda d: min(20, max(3, (d * 135 + 50) // 100))
assert ganho(24) == 20
assert sum(ganho(p) for p in sequencia(24, 100)) > ganho(24)
print("sem farm: energia +6, tontura pelo total, pontos 1x")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "#define SUPER_HITS 5",
    "#define SUPER_HIT_GAP 9",
    "#define SUPER_SEQ_EXTRA ((SUPER_HITS-1)*SUPER_HIT_GAP)",
    "#define SUPER_CUSTO 70",
    "#define SUPER_CONGELADA 30",
    "#define SUPER_STARTUP 12",
    "#define SUPER_ATIVO 6",
    "#define SUPER_RECUPERACAO 30",
    "#define SUPER_ALCANCE 78",
    "{24,24,22,23,25,23,23,23,25,22,23,22}",
    "int superEtapa; /* 0.67.0 0 nao conectou, 1..5 da sequencia */",
    "static const int cum[SUPER_HITS+1]={0,15,30,50,70,100};",
    # so limpo no chao, projetil antigo nao abre
    "int superSeq=o->superGolpe&&!desafioContatoProjetil&&",
    "(o->superEtapa>0||l->y==0); /* projetil antigo nao abre */",
    "o->superDanoTotal=dano;o->superContra=contraAtaque;",
    "dano=superDanoParte(o->superDanoTotal,",
    "if(superSeq&&o->superEtapa<SUPER_HITS&&hs>3)hs=3;",
    "if(!superSeq||o->superEtapa>=SUPER_HITS)",
    "if(!(o->superGolpe&&o->superEtapa>1))l->energia+=6;",
    # re-arma na grade, extensao uma vez, lanca so no final/unico
    "SUPER_STARTUP+SUPER_HIT_GAP*l->superEtapa){",
    "l->superEtapa++;l->atkTocou=0;}",
    "l->atkTotal+=SUPER_SEQ_EXTRA;l->atkTimer+=SUPER_SEQ_EXTRA;",
    "l->atkActive+=SUPER_SEQ_EXTRA;l->dirTotal+=SUPER_SEQ_EXTRA;",
    "l->superEtapa>=SUPER_HITS)){ /* lanca e derruba */",
    "l->superEtapa<=1)somarPontos(300);",
    # meio tipo 2 empurrao curto; passo pra dentro
    "l->superEtapa<SUPER_HITS?2:3):",
    "l->superEtapa<SUPER_HITS?6.0f:l->dirEmpurrao)",
    "SUPER_HIT_GAP*(SUPER_HITS-1)&&faseS>=6)?1.7f:0);}",
    # clip derivado do snapshot, protocolo intacto
    "static int superSeqQuadro(const Lutador*l,int dec){",
    "if(!l->superGolpe||l->atkActive<=SUPER_ATIVO)return -1;",
    "static const int ciclo[SUPER_HIT_GAP]={5,6,7,8,9,1,2,3,4};",
    "#define SNAP_TAM 201",
    "put8(lut[0].superGolpe);put8(lut[1].superGolpe);",
    # COMANDOS ensina; Darkness so garra (pose especial dele)
    '"SUPER (70): baixo,frente x2 + %s · 5 golpes no chão"',
    '"GARRAS DO ECLIPSE","ONDA SÍSMICA GIGANTE",',
):
    assert trecho in main, trecho
# snapshot nao ganhou campo novo: super continua +7 aditivo
assert main.count("put8(superCongelada)") == 1
assert "0.67.0" in readme and "MULTI-HIT" in readme
print("fonte: grade/particao/extensao/clip/snapshot conferidos")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
    assert z.testzip() is None
rsf = (BASE / "RealFighters3DS.rsf").read_text()
assert "SystemMode: 64MB" in rsf
for t3s in ("alex.t3s", "nuscas2.t3s", "darkness.t3s"):
    assert "rgba5551" in (BASE / "gfx" / t3s).read_text()
print("gfx.zip 1343 integro, SystemMode 64MB, RGBA5551, sem PNG novo")
print("test_super_multihit: OK")
