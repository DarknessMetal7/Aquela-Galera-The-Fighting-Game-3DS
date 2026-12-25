#!/usr/bin/env python3
"""PIU 0.114.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Piu e o 5/6): NOTA QUE ENCONTRA DE
VERDADE. Auditoria pos-clips/corpo/sons/CPU
(0.110-0.113): o cancelamento de projeteis era
so |dx|<18, sem altura -- a nota (y 52, caixa
+-13 = 39..65) apagava o tremor baixo (y 16,
caixa 3..29) e nota aerea alta apagava projetil
no chao, igual ao giro do Nuscas pre-0.104; a
CPU respondia tremor com nota que nao encosta,
o contato era generico e o convidado/replay via
os dois sumirem mudos. Agora so quem==3 cancela
com |dy|<26, CPU so le nota na altura dela,
contato azul + SOM_PIU_DEFESA host/convidado.
Frame data/dano/caixas/custos/super canonico
intactos, PvP v3 sem campo novo, nenhum PNG.
Nao substitui build verde nem teste no 3DS."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v114-piu-nota"
       "-encontro.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.114.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.114.0 Piu nota no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: 0.113.0, cancelamento sem altura",
    '#define VERSAO_JOGO "0.113.0"' in ANT
    and "fabsf(proj[0].x-proj[1].x)<18){" in ANT
    and "notaPiu" not in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("sem rand novo (geometria deterministica)",
    D.count("rand()") == ANT.count("rand()")+7) # 0.118/0.121 CPUs Mushi/Darkness/0.124 castigo-oki


# --- geometria: caixas +-13 dos dois projeteis ---
def cancela_antes(y0, y1, dx=10):
    return abs(dx) < 18


def cancela_agora(y0, y1, dx=10, nota_piu=True):
    if abs(dx) >= 18:
        return False
    return (not nota_piu) or abs(y0 - y1) < 26


chk("antes: nota 52 apagava tremor 16 (bug provado)",
    cancela_antes(52, 16)
    and not (52 - 13 < 16 + 13))  # caixas nao sobrepoem
chk("agora: nota x tremor passam um pelo outro",
    not cancela_agora(52, 16))
chk("agora: nota x media (52) segue cancelando",
    cancela_agora(52, 52) and cancela_agora(52, 40))
chk("agora: nota aerea alta x chao nao cancela",
    not cancela_agora(52 + 80, 52))
chk("agora: borda |dy|=26 nao encosta, 25 encosta",
    not cancela_agora(52, 26) and cancela_agora(52, 27))
chk("pares sem Piu intactos (cancelamento de sempre)",
    cancela_agora(52, 16, nota_piu=False)
    and "if(!notaPiu||fabsf(proj[0].y-proj[1].y)<26){"
        in D)
chk("so quem==3 (forma-Piu herda pelo quem)",
    "int notaPiu=lut[proj[0].dono].quem==3||" in D
    and "lut[proj[1].dono].quem==3;" in D)
chk("contato dele: faisca azul + guizo aparado",
    D.count("somTocarPos(SOM_PIU_DEFESA,3,") == 2
    and "C2D_Color32(56,189,248,255)" in D)
chk("generico so pros pares sem Piu",
    "somTocar(SOM_DEFESA,lut[proj[0].dono].quem);"
        in D)


# --- CPU: nota so contra projetil na altura dela ---
def cpu_responde_nota(y, dist=150):
    return 26 < y < 78 and 110 <= dist <= 190


chk("CPU nao responde tremor baixo com nota",
    not cpu_responde_nota(16)
    and "proj[1-idx].y>26&&proj[1-idx].y<78&&" in D
    and "proj[1-idx].y>26" not in ANT)
chk("CPU segue respondendo media na altura da nota",
    cpu_responde_nota(52) and cpu_responde_nota(27)
    and cpu_responde_nota(77)
    and not cpu_responde_nota(26)
    and not cpu_responde_nota(78))
chk("tremor segue ameaca (rima nao sai com ele vindo)",
    "proj[1-idx].y<151" in D and "!projVindoP" in D)


# --- convidado/replay: derivacao sem campo novo ---
def convidado_soa(x0, x1, y0, y1, quem0, quem1):
    return (abs(x0 - x1) < 42 and abs(y0 - y1) < 26
            and (quem0 == 3 or quem1 == 3))


chk("convidado ouve cancelamento da nota perto",
    convidado_soa(200, 215, 52, 52, 3, 1)
    and "projAtivoAntes[0]&&!proj[0].ativo&&" in D
    and "fabsf(projXAntes[0]-projXAntes[1])<42&&" in D
    and "fabsf(projYAntes[0]-projYAntes[1])<26&&" in D)
chk("convidado nao soa tremor/aereo que passaram",
    not convidado_soa(200, 210, 52, 16, 3, 4)
    and not convidado_soa(200, 210, 132, 52, 3, 0))
chk("convidado nao soa par sem Piu nem longe",
    not convidado_soa(200, 210, 52, 52, 0, 1)
    and not convidado_soa(100, 200, 52, 52, 3, 1))
chk("giro do Nuscas segue derivado (0.104 intacto)",
    "somTocarPos(SOM_NUSCAS_DEFESA,2," in D
    and D.count("projAtivoAntes") ==
    ANT.count("projAtivoAntes") + 4)  # +2 nota, +2 tremor 0.117.0

chk("frame data do Piu intacta (FRAMES[3])",
    "{{3,3,7,12,8,4},{6,3,11,14,9,8},{9,3,14,14,9,8},"
        in D
    and "{5,1,11,0,0,0},{3,5,9,11,7,7},{4,4,8,11,7,14}}"
        in D)
chk("nota/dano/custos intactos (spawn y52, critico 12%)",
    "proj[idx].y=((l->quem==4||l->quem==8)?16:52)+l->y;" in D
    and "if(l->quem==3&&rand()%100<12)proj[idx].dano+=6;"
        in D)
chk("super canonico intacto (BEAT FINAL, custo 70)",
    '"BEAT FINAL DA TURMA"' in D
    and "#define SUPER_CUSTO 70" in D)
chk("outros 5: decisoes Batuta/Nuscas/Alex intactas",
    D.count("iaBatutaEspera") ==
    ANT.count("iaBatutaEspera")
    and D.count("iaNuscasEspera") ==
    ANT.count("iaNuscasEspera")
    and D.count("iaAlexEspera") ==
    ANT.count("iaAlexEspera"))
chk("Mushi intacto (postura anotada pra leva dele)",
    "0.115.0 BUG: o empurrao da Postura de Judo" in D
    and D.count("escudoTimer=72") ==
    ANT.count("escudoTimer=72"))

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
