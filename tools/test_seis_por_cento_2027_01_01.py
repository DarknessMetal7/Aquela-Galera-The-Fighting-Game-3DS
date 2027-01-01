#!/usr/bin/env python3
"""SEIS_POR_CENTO 2027-01-01 (3DS 0.596.0, local, sem subir).

Apresentacao sequenciada round1 / curto rounds2+,
defesa firme congelada, Piu so real (sem beat),
historia sem nomear copia, mapa de voz, Rafael
correr amplitude, custos tabela, hitbox/0,65x/
janela literal intactos (pinos textuais + medidas).
"""
import json
import pathlib
import struct
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAIN = (ROOT / "3ds/source/main.c").read_text(errors="ignore")
AUDIO = (ROOT / "3ds/source/audio.c").read_text(errors="ignore")
falhas = []


def chk(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.598.0 (seis no historico)", '#define VERSAO_JOGO "0.598.0"' in MAIN and "SEIS_POR_CENTO_2027_01_01" in MAIN)
# apresentacao sequenciada
chk("frases por lado", "introFraseTicks[2]" in MAIN)
chk("round2+ curto 75 sem frase",
    "if(roundAtual>1){introFraseTicks[0]=introFraseTicks[1]=0;" in MAIN)
chk("sequencia esq+12+dir+12+75",
    "return introFraseTicks[0]+12+introFraseTicks[1]+12+75;" in MAIN)
chk("voz direita apos frase esquerda inteira",
    "vozEntradaDireitaTimer=introFraseTicks[0]+12;" in MAIN)
chk("pulavel A/START frase->ROUND->luta",
    "SEIS_POR_CENTO pulavel" in MAIN and "faseTimer=75;" in MAIN)
chk("PRONTO so no ROUND", "introProntoTocou" in MAIN
    and "faseTimer<=75" in MAIN)
chk("nome de quem fala", "int falante=" in MAIN)
chk("entrada por lado", "introClipDecIdx(idx)" in MAIN
    and "introInicioLado(idx)" in MAIN)
# duracoes conferem com o pacote de vozes
d = (ROOT / "3ds/data/vozes_personagens.bin").read_bytes()
taxa = struct.unpack_from("<H", d, 6)[0]
amostras = {}
for i in range(d[5]):
    e = 8 + i * 16
    amostras[d[e]] = struct.unpack_from("<I", d, e + 4)[0]
# quem jogo -> voz: dark0 bat1 nus2 piu3 mushi4 alex5 sombra11
# jao6 rafael8 gil9 pv10 (entrada tipo 0)
esperado = {0: 138, 1: 185, 2: 170, 3: 119, 4: 131, 5: 142,
            6: 180, 7: 143, 9: 206, 10: 139, 11: 91}
voz = {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 11, 7: 6,
       9: 8, 10: 9, 11: 10}
for quem, ticks in esperado.items():
    real = -(-amostras[voz[quem] * 3] * 60 // taxa)
    chk(f"frase quem{quem} {ticks}t >= real {real}t",
        ticks >= real and ticks - real <= 2)
chk("mapa voz novos", "{0,1,2,3,4,5,11,6,-1,8,9,10}" in MAIN)
# defesa firme
chk("defesa firme congelada q5",
    "defesa firme congelada" in MAIN and "return &CLIPS[idDef].q[5];" in MAIN)
chk("defesa firme so desenho (guardaIdade)",
    "l->guardaIdade<999" in MAIN)
chk("transform defesa alpha 0 sem blockstun",
    "*alpha=l->blockstun>0?0.5f:0.0f;" in MAIN)
# Piu so real
chk("Piu entrada sem beat", "SOM_PIU_ENTRADA,3" not in MAIN)
chk("Piu vitoria sem beat", "SOM_PIU_VITORIA,3" not in MAIN)
chk("Piu taunt sempre pato real",
    "if(quem==3){s=&piuPato;rate=1.0f;}" in AUDIO)
chk("sem reserva pato sintetizado",
    "reserva sintetizada de sempre" not in AUDIO
    and "carregarPatoRealPiu(&piuPato);}" in AUDIO)
chk("sem beatRap/patoQuack sintetizado",
    "beatRap(" not in AUDIO and "patoQuack(" not in AUDIO)
chk("buffers entrada/vitoria Piu silenciosos",
    "piuSons[7]=fecharRender(&r);" in AUDIO
    and "beat saltitante entrando" not in AUDIO)
# historia sem nomear copia
for txt in ("A sombra copiou", "Quem ele vai copiar",
            "Ele copiou a gente"):
    chk(f"sem texto copia: {txt}", txt not in MAIN)
# custos especial (tabela atual 3DS)
chk("custo neutro 30 / baixo 50",
    "int custoEsp=forte==2?50:30;" in MAIN)
chk("custo cima 20 (Mushi/Jao 25)",
    "int custoUnico=(qUnico==4||qUnico==7)?25:20;" in MAIN)
chk("custo frente/tras 20 (PV frente 30)", "custoDir=(dir==1&&l->quem==11)?30:20" in MAIN)
chk("super 70 / MAX 50",
    "#define SUPER_CUSTO 70" in MAIN and "#define MAX_CUSTO 50" in MAIN)
chk("cancela defesa 30", "l->energia-=30;l->cancelaDefesaCd=150" in MAIN)
# intactos
chk("janela literal combo", "JANELA_LITERAL_COMBO_2026_12_31" in MAIN)
chk("Rafael bob correr", "ac==2?2.2f:1.7f" in MAIN)
# Rafael correr medidas
man = json.loads((ROOT / "docs/seis-por-cento-2027-01-01"
                  / "manifest-rafael-correr-seis.json").read_text())
st = man["stats_correr"]
chk("Rafael correr amplitude >=0,20",
    max(st["stance"]) - min(st["stance"]) >= 0.20)
chk("Rafael correr contato A >=0,52", st["stance"][0] >= 0.52)
chk("Rafael correr altura/baseline constantes",
    st["altura_min"] == st["altura_max"] == 86
    and st["base_min"] == st["base_max"] == 103)
bk = zipfile.ZipFile(
    ROOT / "3ds/tools/backup-antes-rafael-correr-seis-2027-01-01.zip")
mud = [n for n in bk.namelist()
       if bk.read(n) != (ROOT / "3ds" / n).read_bytes()]
chk("Rafael cr slots mudaram (17-18/18)", len(mud) >= 17)
# gfx remontado confere (constantes do remontar)
rem = (ROOT / "3ds/tools/remontar_gfx.py").read_text()
chk("remontar gfx atualizado seis",
    "85574086" in rem and "4353441" in rem)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
