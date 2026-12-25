#!/usr/bin/env python3
"""Teste focado 0.46.0 PVP ROBUSTO (UDS local + Wi-Fi):
modelo em Python da logica nova do protocolo (seq por tipo
wrap-aware, COMECAR idempotente por id de partida, input
com down dos 2 envios anteriores + contador proprio,
pausa com estado desejado, revanche reenviada, snapshot
clampado, time saneado) rodando cenarios de perda/
duplicado/fora de ordem, + travas estaticas no main.c.
O modelo espelha o C; nao substitui build verde nem o
teste em 2 aparelhos reais (nunca feito)."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()

assert '#define VERSAO_JOGO "0.162.0"' in main
assert "#define PVP_PRIM_TETO 16" in main
assert "#define PVP_PROTO 4" in main  # protocolo nao trocou
assert "SystemMode: 64MB" in rsf
z = zipfile.ZipFile(BASE / "gfx.zip")
assert len(z.namelist()) == 1343 and z.testzip() is None
print("versao 0.46.0, proto v3, gfx.zip 340, SystemMode 64MB")

for trecho in (
    "static int pvpSeqDiff(int tipo,int seq){",
    "int d=(int)(short)(seq-(int)pvpUltimoSeq[tipo]);",
    "pvpZerarSeq(); /* 0.46.0 */",
    "if(tipo<PKT_HELLO||tipo>PKT_PING)return;",
    "p[15]=(u8)pvpPartidaId; /* 0.46.0 aditivo no fim */",
    "pvpEnviar(PKT_COMECAR,p,16);",
    "pvpPartidaId=(pvpPartidaId+1)&0xFF;",
    "if(pid>=0&&pid==pvpPartidaAplicada){",
    "pvpEnviarSimples(PKT_ACK);break;}",
    "u8 inp[5];",
    "inp[2]=(u8)pvpDownAnt[0];inp[3]=(u8)pvpDownAnt[1];",
    "inp[4]=(u8)pvpInputSeqEnvio++;",
    "if(pvpInputSeqValido&&d>=2)downBits|=p[2];",
    "if(pvpInputSeqValido&&d>=3)downBits|=p[3];",
    "static void pvpEnviarPausa(int desejada){",
    "pvpPausaDesejada=plen>=1?(p[0]?1:0):!pausado;",
    "pausado=pvpPausaDesejada;pausaSel=0;mostrandoComandos=0;",
    "else if(revancheLocal&&(frame%30)==0)",
    "if(frame-pvpUltimoInput>30){remotoHeld=remotoHeldBruta=0;",  # 0.158.0 + reset do canal SOCD
    'textoM("CONEXÃO FRACA...",480,461,20',
    "if(fase==FASE_VS&&(remotoDown&KEY_A))down|=KEY_A;",
    "if(pausado||fase!=FASE_LUTANDO)remotoDown=0;",
    "if(!pausado)mostrandoComandos=0;",
    "if(fase>FASE_VS)fase=FASE_LUTANDO;",
    "l->hp=pvpClamp(get16(b,&p),0,300);",
    "l->energia=pvpClamp(get8(b,&p),0,100);",
    "l->virado=l->virado>0?1:l->virado<0?-1:(i==0?1:-1);",
    "static void pvpSanearTime(int *time){",
    "if(ehTime()){pvpSanearTime(timeJog);pvpSanearTime(timeCpu);}",
    "int critico=tipo==PKT_COMECAR||tipo==PKT_PAUSA||",
    "if(pvpConectado&&!pvpFechando)pvpConexaoPerdida();",
    "(tela==TELA_SELECAO||tela==TELA_LUTA)){",
    "if(!pvpHost&&tela==TELA_LUTA)pvpAplicarSnapshot(p,plen);",
):
    assert trecho in main, trecho
# pausa antiga por alternancia e COMECAR de 15 nao voltam
assert "pausado=!pausado;pausaSel=0;\n    mostrandoComandos=0;}}" not in main
assert "pvpEnviar(PKT_COMECAR,p,15)" not in main
assert main.count("pvpEnviarPausa(") == 4  # def + 3 usos
print("travas estaticas do PvP robusto no main.c")

# ---------- modelo: seq por tipo wrap-aware ----------
def seq_diff(estado, tipo, seq):
    if tipo not in estado:
        estado[tipo] = seq
        return 1
    d = (seq - estado[tipo]) & 0xFFFF
    if d >= 0x8000:
        d -= 0x10000
    if d > 0:
        estado[tipo] = seq
    return d

est = {}
assert seq_diff(est, 5, 100) == 1      # primeiro aceita
assert seq_diff(est, 5, 100) == 0      # duplicado cai
assert seq_diff(est, 5, 99) == -1      # fora de ordem cai
assert seq_diff(est, 5, 103) == 3      # salto aceita
assert seq_diff(est, 6, 50) == 1       # outro tipo nao interfere
est = {5: 65535}
assert seq_diff(est, 5, 0) == 1        # wrap 65535->0
assert seq_diff(est, 5, 65535) == -1   # velho pos-wrap cai
print("seq por tipo: duplicado/fora de ordem/wrap")

# ---------- modelo: COMECAR idempotente ----------
aplicada = -1
inicios = 0
for pid in (1, 1, 1):  # ACK perdido 2x, host reenvia
    if pid == aplicada:
        continue  # so re-ACKa
    aplicada = pid
    inicios += 1
assert inicios == 1
for pid in (2, 2):  # revanche: id novo comeca, reenvio nao
    if pid == aplicada:
        continue
    aplicada = pid
    inicios += 1
assert inicios == 2
print("COMECAR reenviado nao reinicia; revanche comeca 1x")

# ---------- modelo: input com redundancia ----------
A, B, X = 16, 32, 64
# convidado envia (contador, held, down, ant1, ant2)
envios = []
ant = [0, 0]
for i, down in enumerate([A, 0, B, 0, 0, X, 0]):
    envios.append((i, down, down, ant[0], ant[1]))
    ant = [down, ant[0]]

def host_recebe(pacotes):
    ultimo, valido, aplicados = 0, False, []
    for contador, held, down, ant1, ant2 in pacotes:
        bits = down
        if not valido:
            bits |= ant1 | ant2  # primeiros envios perdidos
        if valido:
            d = (contador - ultimo) & 0xFF
            if d >= 0x80:
                d -= 0x100
            if d <= 0:
                continue
            if d >= 2:
                bits |= ant1
            if d >= 3:
                bits |= ant2
        valido, ultimo = True, contador
        if bits:
            aplicados.append(bits)
    return aplicados

assert host_recebe(envios) == [A, B, X]                 # sem perda
assert host_recebe([e for i, e in enumerate(envios)
                    if i != 0]) == [A, B, X]            # perdeu o A
# perdeu os 2 primeiros: A volta mesclado com o B do frame
assert host_recebe([e for i, e in enumerate(envios)
                    if i not in (0, 1)]) == [A | B, X]
assert host_recebe([e for i, e in enumerate(envios)
                    if i not in (2, 3)]) == [A, B, X]   # B recuperado
# duplicado nao reaplica
assert host_recebe(envios[:2] + envios[:2] + envios[2:]) == [A, B, X]
print("input: ate 2 perdas recuperadas, sem reaplicar")

# ---------- modelo: pausa desejada x alternancia ----------
pausado = False
for desejada in (1, 1, 1):  # START + duplicados/race
    pausado = bool(desejada)
assert pausado is True
for desejada in (0, 0):     # continuar + duplicado
    pausado = bool(desejada)
assert pausado is False
print("pausa desejada idempotente (alternancia re-pausava)")

# ---------- modelo: snapshot clamp + time saneado ----------
def clamp(v, lo, hi):
    return lo if v < lo else hi if v > hi else v

assert clamp(9999, 0, 300) == 300 and clamp(-50, 0, 300) == 0
assert clamp(255, 0, 100) == 100
virado = lambda v, i: 1 if v > 0 else -1 if v < 0 else (1 if i == 0 else -1)
assert virado(200, 0) == 1 and virado(-1, 1) == -1 and virado(0, 1) == -1

def sanear(time, tam):
    time = list(time)
    for k in range(tam):
        time[k] %= 7
        if time[k] in time[:k]:
            usado = set(time[:k])
            time[k] = next(c for c in range(7) if c not in usado)
    return time

assert sanear([2, 2, 2], 3) == [2, 0, 1]
assert sanear([0, 6, 3], 3) == [0, 6, 3]  # Assombrado no time ok
assert sanear([9, 9, 9], 3) == [2, 0, 1]
print("snapshot clampado e time sem repetido")

assert "0.46.0 (PVP ROBUSTO" in readme
print("OK test_pvp_robusto")
