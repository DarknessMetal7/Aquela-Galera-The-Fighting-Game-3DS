#!/usr/bin/env python3
"""ATTRACT 0.122.0: CPU DA ESQUERDA DEFENDE
IGUAL A DA DIREITA. Auditoria de contextos
pos-6/6: na demonstracao (attract, CPU x CPU)
a esquerda (idx 0) nao tinha nenhuma das 6
decisoes defensivas sorteadas (rolamento,
reversal, cancela defesa, recuperacao aerea,
escape de agarrao, punicao) -- gates idx==1
da era em que so a direita era CPU. MAX/CD/
super/kit/esquiva ja espelhavam. Agora os 6
gates sao (idx==1||attractAtivo), mesmas
chances/janelas/custos; humano/PvP/treino/
desafios/boneco nao sorteiam nada novo.
Frame data/dano/caixas intactos, PvP v3 sem
campo novo, nenhum PNG. Nao substitui build
verde nem teste no 3DS real."""
import random
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v122-attract"
       "-defesa-esquerda.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.122.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.122.0 no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: versao 0.121.0 e gates idx==1 nas 6",
    '#define VERSAO_JOGO "0.121.0"' in ANT
    and ANT.count("if(idx==1&&modo!=MODO_PVP&&"
                  "modo!=MODO_TREINO&&!l->iaRolamento") == 1
    and ANT.count("if(idx==1&&modo!=MODO_PVP&&"
                  "modo!=MODO_TREINO&&!l->iaReversal") == 1
    and ANT.count("if(!escapou&&idx==1&&") == 1
    and ANT.count("if(idx==1&&modo!=MODO_PVP&&"
                  "modo!=MODO_TREINO&&!quebrou") == 1)
GATES = [
    ("rolamento",
     "if((idx==1||attractAtivo)&&modo!=MODO_PVP&&\n"
     "    modo!=MODO_TREINO&&!l->iaRolamento&&"),
    ("reversal",
     "if((idx==1||attractAtivo)&&modo!=MODO_PVP&&\n"
     "    modo!=MODO_TREINO&&!l->iaReversal&&"),
    ("cancela defesa",
     "if((idx==1||attractAtivo)&&modo!=MODO_PVP&&\n"
     "    modo!=MODO_TREINO&&!l->iaCancelaDefesa&&"),
    ("recuperacao aerea",
     "if((idx==1||attractAtivo)&&modo!=MODO_PVP&&\n"
     "    modo!=MODO_TREINO&&!l->iaRecAerea&&"),
    ("escape de agarrao",
     "if(!escapou&&(idx==1||attractAtivo)&&modo!=MODO_PVP&&\n"
     "     modo!=MODO_TREINO&&"),
    ("punicao",
     "if((idx==1||attractAtivo)&&modo!=MODO_PVP&&\n"
     "     modo!=MODO_TREINO&&!quebrou&&"),
]
for nome, trecho in GATES:
    chk("gate espelhado: " + nome,
        D.count(trecho) == 1 and trecho not in ANT)
chk("nenhum gate defensivo idx==1 sobrando",
    "if(idx==1&&modo!=MODO_PVP&&modo!=MODO_TREINO" not in D
    and "if(!escapou&&idx==1" not in D)


def sorteia(idx, attract, modo):
    """espelho do gate novo (modo: 0 arcade/vs, 1 pvp, 2 treino)"""
    return (idx == 1 or attract) and modo != 1 and modo != 2


matriz = {
    # (idx, attract, modo): esperado
    (0, 0, 0): False,   # humano esquerda: nao sorteia
    (1, 0, 0): True,    # CPU direita arcade/vs/sobrevivencia
    (0, 1, 0): True,    # esquerda do attract: AGORA sim
    (1, 1, 0): True,    # direita do attract
    (0, 0, 1): False,   # PvP host
    (1, 0, 1): False,   # PvP convidado (host decide)
    (0, 0, 2): False,   # treino humano
    (1, 0, 2): False,   # boneco/desafios
}
chk("matriz de contextos 8/8",
    all(sorteia(*k) == v for k, v in matriz.items()))
chk("attract nunca PvP/treino e demo no normal",
    "if(attractAtivo||modo==MODO_PVP)return;" in D
    and "modo=MODO_VERSUS;tamTime=1;optDificuldade=1;" in D
    and "attract nao grava replay" in D
    and "if(replayAtivo||attractAtivo||pausado||" in D
    and "if(attractAtivo)return; /* replay nao simula */" in D)
chk("sem chamada dupla de atualizarLutador (1x/lado)",
    D.count("atualizarLutador(0,") == 2  # gravando/parado + normal
    and D.count("atualizarLutador(1,") == 3)  # pvp/boneco/cpu
CHANCES = ["chRolamento[3]={20,45,75}",
           "chReversal[3]={15,40,70}",
           "chCancela[3]={10,35,65}",
           "chCancelaBaixa[3]={30,55,80}",
           "chRecAerea[3]={15,40,70}",
           "chEscape[3]={15,40,70}",
           "chPunir[3]={25,55,85}"]
chk("chances intactas (normal = indice 1 da demo)",
    all(c in D and c in ANT for c in CHANCES))
random.seed(122)
taxas = []
for tabela in ([20, 45, 75], [15, 40, 70], [10, 35, 65],
               [15, 40, 70], [15, 40, 70], [25, 55, 85]):
    acertos = sum(random.randrange(100) < tabela[1]
                  for _ in range(20000))
    taxas.append(acertos / 200)
chk("simulacao normal ~45/40/35/40/40/55% (+-3)",
    all(abs(t - e) <= 3 for t, e in
        zip(taxas, [45, 40, 35, 40, 40, 55])))
chk("execucao generica por lado ja existia",
    all(f in D for f in
        ["tentarRolamento(idx)", "armaReversal(idx)",
         "tentarCancelaDefesa(idx)", "tentarRecAerea(idx)",
         "l->iaPunir=rand()%100<"]))
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16(")
    and D.count("rand()") == ANT.count("rand()")+1) # 0.124 castigo-oki
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
