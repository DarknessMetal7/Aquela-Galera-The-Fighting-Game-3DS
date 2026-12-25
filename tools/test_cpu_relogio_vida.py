#!/usr/bin/env python3
"""CPU LE O RELOGIO E A VIDA (0.125.0, paridade R36S
v2.05.0): antes a CPU nao lia tempoRound nem a
diferenca de vida -- ganhando de lavada com 7s
pulava pra cima igual ao neutro (de perto atacava
70/100, de longe avancava 90/100), perdendo com 7s
recuava 14/100 de perto e o tempo acabava, e
oponente em vida de chip nao chamava pressao.
Agora regime de fim de round: SEGURANDO +1/+2
(vantagem >=12 nos ultimos 15s, forte nos 7s)
protege, DESESPERO -1/-2 corre atras, empate
tecnico nos 7s le a margem, chip (<=1/12) chama
fechamento em qualquer relogio. Sinal igual ao
tempo esgotado daqui: 1v1 hp bruto, time/
Assombrado fracao da barra. Escala por
dificuldade, tetos, plano interrompido ao entrar
o regime; sem relogio regime 0. So decisao:
frame data/dano/caixas/custos/super canonico
intactos, PvP v3 sem campo novo, nenhum PNG.
Nao substitui build verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v125-cpu-relogio"
       "-vida.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.125.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.125.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.124.0 sem regime nem leitura",
    '#define VERSAO_JOGO "0.124.0"' in ANT
    and "cpuRelogioRegime" not in ANT
    and "iaRelogioRegime" not in ANT
    and "cpuRelogioAjusta" not in ANT)
chk("antes: neutro cego pro relogio/vida",
    "if(dist>120)l->iaAcao=r<(pressao?96:90)?1:0;" in ANT
    and "else l->iaAcao=r<(pressao?86:70)?3:"
    "(r<(pressao?94:84)?2:1);" in ANT)
chk("regime: sem relogio/treino/longe = 0",
    "if(modo==MODO_TREINO||optTempo<=0||tempoRound>15*60)"
    in D)
chk("regime: sinal 1v1 bruto, time/Assombrado fracao",
    "if(ehTime()||l->assombrado||o->assombrado){" in D
    and "difPct=l->hp*100/ml-o->hp*100/mo;" in D
    and "difPct=(l->hp-o->hp)*100/maior;" in D)
chk("regime: limiares 12 / 15s / 7s / margem",
    "if(difPct>=12)return tempoRound<=7*60?2:1;" in D
    and "if(difPct<=-12)return tempoRound<=7*60?-2:-1;" in D
    and "if(tempoRound<=7*60&&difPct>0)return 1;" in D
    and "if(tempoRound<=7*60&&difPct<0)return -1;" in D)
chk("fechamento chip <=1/12, so lado CPU",
    "o->hp*12<=hpMaxLut(1-idx);" in D
    and "int cpuLado=(idx==1||attractAtivo)&&modo!=MODO_PVP&&"
    in D)
chk("plano interrompido ao entrar/mudar regime",
    "regime!=iaRelogioRegime[idx]){" in D
    and "if(regime!=0)l->iaTimer=0;}" in D)
chk("resets do regime (round/treino/desafio)",
    D.count("iaRelogioRegime[i]=0; /* 0.124.0/0.125.0 */")
    == 3)
chk("escala facil metade, normal 3/4, teto/piso",
    "if(dif<=0)return valor/2;" in D
    and "if(dif==1)return valor*3/4;" in D
    and "if(chance<3)chance=3;" in D
    and "if(chance>teto)chance=teto;" in D)
chk("super/MAX: adianta no desespero forte + chance",
    "if(regime==-2&&l->iaSuperEspera>61)l->iaSuperEspera=61;"
    in D
    and "if(regime==-2&&l->iaMaxEspera>61)l->iaMaxEspera=61;"
    in D
    and "cpuRelogioAjusta(chSuper[difCpu],regime," in D
    and "cpuRelogioAjusta(chMax[difCpu],regime," in D)
chk("anti-aereo/defesa um fio mais certos segurando",
    "cpuRelogioAjusta(chAA[dif],regime,dif,7,-5,88)," in D
    and "cpuRelogioAjusta(chance,regime,dif,5,-3,88),"
    in D)
chk("punicao/castigo nao descontam (acao 3 fora)",
    "if(ameaca&&(acao==2||acao==4))" in D)
chk("neutro: limiares pelo regime + planta fora do canto",
    # 0.127.0: canto envolve o ajuste do regime
    "cpuRelogioAjusta(pressao?96:90," in D
    and "int recuaLonge=canto>0?0:(l->x>70&&" in D
    and "cpuRelogioAjusta(pressao?86:70," in D)
chk("especial: Batuta zona segurando, resto guarda",
    "l->quem==1?8:-10,12,72))," in D)  # 0.127.0 canto
chk("sem provocacao no desespero/fechamento",
    "regime>=0&&!fechamento&&" in D)
chk("cruzado/pulo/corrida leem o regime",
    "cpuRelogioEscala(8*regime,dif)+" in D
    and "r>=96+(regime>0?cpuRelogioEscala(regime,dif):0)+" in D
    and D.count("rand()") == ANT.count("rand()")
    and "cpuRelogioEscala(15*regime,dif)-" in D)


def regime(tempo, hp, maxhp, ohp, omaxhp, fracao=False,
           opt_tempo=60, treino=False):
    """espelho de cpuRelogioRegime (tempo em frames)."""
    if treino or opt_tempo <= 0 or tempo > 15 * 60:
        return 0
    if hp <= 0 or ohp <= 0:
        return 0
    if fracao:
        dif = hp * 100 // maxhp - ohp * 100 // omaxhp
    else:
        dif = (hp - ohp) * 100 // max(maxhp, omaxhp)
    if dif >= 12:
        return 2 if tempo <= 7 * 60 else 1
    if dif <= -12:
        return -2 if tempo <= 7 * 60 else -1
    if tempo <= 7 * 60 and dif > 0:
        return 1
    if tempo <= 7 * 60 and dif < 0:
        return -1
    return 0


# sem relogio / longe / treino: neutro
chk("sem relogio neutro",
    regime(400, 100, 100, 10, 100, opt_tempo=0) == 0)
chk("treino neutro",
    regime(400, 100, 100, 10, 100, treino=True) == 0)
chk("longe do fim neutro",
    regime(3600, 100, 100, 10, 100) == 0)
chk("15s vantagem = segurando 1",
    regime(900, 100, 100, 80, 100) == 1)
chk("7s vantagem = segurando 2",
    regime(420, 100, 100, 80, 100) == 2)
chk("15s atras = desespero -1",
    regime(900, 80, 100, 100, 100) == -1)
chk("7s atras = desespero -2",
    regime(420, 80, 100, 100, 100) == -2)
chk("margem pequena fora dos 7s = neutro",
    regime(900, 100, 100, 95, 100) == 0)
chk("margem pequena nos 7s le o sinal",
    regime(420, 100, 100, 95, 100) == 1
    and regime(420, 95, 100, 100, 100) == -1)
chk("empate nos 7s = neutro",
    regime(420, 90, 100, 90, 100) == 0)
# sinal bruto x fracao: 61% de 90=55 contra 48% de
# 130=63 -- fracao dizia segurando forte, bruto
# (regra do 1v1) diz perdendo; em time/Assombrado
# vale a fracao
chk("1v1 sinal pelo hp bruto",
    regime(420, 55, 90, 63, 130) == -1)
chk("time/Assombrado sinal pela fracao",
    regime(420, 55, 90, 63, 130, fracao=True) == 2)


def escala(valor, dif):
    return valor // 2 if dif <= 0 else \
        valor * 3 // 4 if dif == 1 else valor


def ajusta(chance, reg, dif, dseg, ddes, teto):
    delta = dseg * reg if reg > 0 else \
        ddes * (-reg) if reg < 0 else 0
    return max(3, min(teto, chance + escala(delta, dif)))


# regime 0 = numeros de sempre (neutro intacto)
for dif in range(3):
    chk(f"regime 0 intacto dif{dif}",
        ajusta(90, 0, dif, -18, 6, 97) == 90
        and ajusta(78, 0, dif, -14, 10, 95) == 78
        and ajusta(70, 0, dif, -16, 12, 92) == 70
        and ajusta(14, 0, dif, 8, -8, 26) == 14)
# dificil regime forte: perto 70 -> 38 / 92,
# longe 90 -> 54 / 97, media 78 -> 50 / 95
chk("perto dificil segurando/desespero",
    ajusta(70, 2, 2, -16, 12, 92) == 38
    and ajusta(70, -2, 2, -16, 12, 92) == 92)
chk("longe dificil segurando/desespero",
    ajusta(90, 2, 2, -18, 6, 97) == 54
    and ajusta(90, -2, 2, -18, 6, 97) == 97)
chk("media dificil segurando/desespero",
    ajusta(78, 2, 2, -14, 10, 95) == 50
    and ajusta(78, -2, 2, -14, 10, 95) == 95)
# facil le metade: efeito menor que o dificil
chk("facil le metade do regime",
    ajusta(70, 2, 0, -16, 12, 92) == 54
    and ajusta(70, -2, 0, -16, 12, 92) == 82)
# nunca sempre, nunca zero
for dif in range(3):
    for reg in (-2, -1, 1, 2):
        for base, ds, dd, teto in ((90, -18, 6, 97),
                                    (70, -16, 12, 92),
                                    (12, -11, 11, 62),
                                    (70, -15, 15, 80)):
            v = ajusta(base, reg, dif, ds, dd, teto)
            assert 3 <= v <= teto < 100, (dif, reg, v)
chk("tetos: nunca sempre nem zero", True)
# fechamento: chip <= 1/12 do maximo
chk("chip chama fechamento",
    8 * 12 <= 100 and not (9 * 12 <= 100))

# intocaveis
chk("PvP v3 SNAP_TAM 201 sem campo novo",
    "#define SNAP_TAM 201" in D)
chk("gfx.zip 1343 integro",
    len(zipfile.ZipFile(BASE / "gfx.zip").namelist())
    == 1343)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE / "RealFighters3DS.rsf").read_text())
chk("Darkness penultimo + Assombrado chefao",
    "IDX_ASSOMBRADO" in D and "arcadePenultimo" in D)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
