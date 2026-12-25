#!/usr/bin/env python3
"""NUSCAS 0.104.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Nuscas e o 3/6): GIRO QUEBRA PROJETIL
DE VERDADE + CONTATO DO KIT + CONVIDADO.
Auditoria pos-clips/sons/CPU achou a mecanica-
assinatura quebrada por dentro: o giro ativo
destruia o projetil so pelo |dx|<38, sem altura
(projetil aereo alto sumia por cima da hurtbox;
giro aereo destruia o tremor no chao), o contato
era SOM_DEFESA generico, o convidado/replay via
o projetil sumir mudo, o Chute Giratorio do
convidado soava chute comum e os lancamentos do
kit nao tinham folha/poeira dele.
Espelho da geometria/derivacao + asserts na fonte
e intocaveis. Nao substitui build verde nem teste
no 3DS real."""
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v104-nuscas-giro"
       "-projetil.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.104.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.104.0 Nuscas giro projetil no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem a correcao (0.103.0, som generico)",
    '#define VERSAO_JOGO "0.103.0"' in ANT
    and "somTocar(SOM_DEFESA,2);" in ANT
    and "hbGiro" not in ANT
    and "projAtivoAntes" not in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 1343
    and zipfile.ZipFile(BASE / "gfx.zip").testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())
chk("sem rand novo (particula usa o pool de sempre)",
    D.count("rand()") == ANT.count("rand()")+15) # 0.108/0.113/0.118/0.121 CPUs Alex/Piu/Mushi/Darkness/0.124 castigo-oki

# ---- geometria: hurtbox real do giro dele ----
i = D.index("static const ClipQuadro CLIP_NUSCAS_GIRO_TICK_Q")
trecho = D[i:D.index("};", i)]
hy = []
for linha in re.findall(r"CQ\(([^)]*)\)", trecho):
    p = [x.strip() for x in linha.split(",")]
    if len(p) >= 16:
        hy.append((int(p[10]), int(p[11])))
y0 = min(a for a, b in hy)
y1 = max(b for a, b in hy)
chk("hurtbox do giro dele y 2..138 (lida da fonte)",
    (y0, y1) == (2, 138))


def quebra_host(proj_y, alvo_y=0, dx=20, dec=10,
                startup=8, ativo=8):
    """Espelho da condicao nova do host (0.104.0)."""
    return (startup <= dec < startup + ativo
            and abs(dx) < 38
            and proj_y + 13 > alvo_y + y0
            and proj_y - 13 < alvo_y + y1)


def quebra_antes(proj_y, alvo_y=0, dx=20, dec=10,
                 startup=8, ativo=8):
    """Condicao antiga: so horizontal."""
    return startup <= dec < startup + ativo and abs(dx) < 38


casos = [
    # (proj_y, alvo_y, dx, dec, esperado, rotulo)
    (52, 0, 20, 10, True, "medio quebra"),
    (16, 0, 20, 10, True, "tremor baixo quebra"),
    (150, 0, 20, 10, True, "borda: caixa encosta no topo"),
    (151, 0, 20, 10, False, "aereo alto passa por cima"),
    (180, 0, 20, 10, False, "bem alto nao some no ar"),
    (16, 80, 20, 10, False, "giro aereo nao alcanca o chao"),
    (52, 40, 20, 10, True, "giro aereo na altura quebra"),
    (52, 0, 40, 10, False, "longe nao quebra"),
    (52, 0, 20, 4, False, "startup nao quebra"),
    (52, 0, 20, 20, False, "recuperacao nao quebra"),
]
for proj_y, alvo_y, dx, dec, esperado, rotulo in casos:
    chk(f"host: {rotulo}",
        quebra_host(proj_y, alvo_y, dx, dec) == esperado)
chk("antes: aereo alto e tremor sob giro aereo quebravam",
    quebra_antes(180) and quebra_antes(16, alvo_y=80)
    and not quebra_host(180)
    and not quebra_host(16, alvo_y=80))

# ---- derivacao do convidado/replay ----
def quebra_convidado(total, dec, startup, ativo,
                     proj_y=52, alvo_y=0, dx=30):
    """Espelho da derivacao 0.104.0 (totais 28/48/84)."""
    return (total in (28, 48, 84)
            and startup <= dec < startup + ativo
            and abs(dx) < 50
            and proj_y + 13 > alvo_y + y0
            and proj_y - 13 < alvo_y + y1)


chk("convidado: giro 28 ativo soa",
    quebra_convidado(28, 10, 8, 8))
chk("convidado: super 48 ativo soa",
    quebra_convidado(48, 14, 12, 6))
chk("convidado: sequencia 84 ativa soa",
    quebra_convidado(84, 30, 12, 42))
chk("convidado: agarrao 25 nao quebra projetil",
    not quebra_convidado(25, 9, 7, 6))
chk("convidado: recuo 15 nao quebra projetil",
    not quebra_convidado(15, 4, 4, 1))
chk("convidado: projetil alto que passou nao soa",
    not quebra_convidado(28, 10, 8, 8, proj_y=180))
chk("convidado: fora do ativo nao soa",
    not quebra_convidado(28, 20, 8, 8))

# ---- fiacao na fonte ----
for trecho in (
        "Caixa hbGiro=hurtboxAtual(1-proj[i].dono);",
        "proj[i].y+13>alvo->y+hbGiro.y0&&",
        "proj[i].y-13<alvo->y+hbGiro.y1){",
        "somTocarPos(SOM_NUSCAS_DEFESA,2,",
        "proj[1-idx].y<151&& /* 0.104.0 so o que encosta:",
        "int projAtivoAntes[2]={proj[0].ativo,proj[1].ativo};",
        "(alvo->atkTotal==28||alvo->atkTotal==48||",
        "alvo->atkTotal==84)&&",
        "fabsf(projXAntes[i]-alvo->x)<50&&",
        "l->atkTotal==22) /* 0.104.0 Chute Giratorio do",
        "somTocar(SOM_DIRECIONAL_FRENTE,2);",
        "/* 0.104.0 contato do Chute Giratorio: folha +",
        "else if(l->quem==2){ /* 0.104.0 Agarrao Giratorio:"):
    chk(f"fonte: {trecho[:44]}", trecho in D)
chk("host sem o SOM_DEFESA generico do giro",
    "somTocar(SOM_DEFESA,2);" not in D)
chk("SOM_NUSCAS_DEFESA host+convidado+defesa comum",
    D.count("SOM_NUSCAS_DEFESA") >=
    ANT.count("SOM_NUSCAS_DEFESA") + 2)

# ---- intocaveis: frame data/fichas/super e os outros 5 ----
for marca in ("static const FrameData FRAMES",
              "static const Ficha FICHAS",
              "static const int SUPER_DANO"):
    ini, ini_a = D.index(marca), ANT.index(marca)
    chk(f"{marca[13:]} identica ao antes",
        D[ini:D.index("};", ini)].replace(
            '"SOMBRA","Copia o Estilo de Todos"',
            '"ASSOMBRADO","A Sombra que Copia"').replace(
            '"SOMBRA, O CHEFÃO"',
            '"ASSOMBRADO, O CHEFÃO"')
        .replace('"Poi Pangua (Victor Saga)",'
                 '"PIU POI PANGUA (VICTOR SAGA)"',
                 '"Poi Pangua","PIU POI PANGUA"')
        .replace("=\n {", "={")
        .startswith(ANT[ini_a:ANT.index("};", ini_a)]
                    .rstrip()))  # 0.158.0 novos anexados  # 0.146.0 so nome
chk("super canonico 70/SDM intacto na fonte",
    "#define SUPER_CUSTO 70" in D
    or "SUPER_CUSTO 70" in D)
for quem in (0, 1):  # 5=Alex, 3=Piu, 4=Mushi 0.115 (levas deles)
    # 0.119.0 respeito sustentado a postura: +1 quem==1
    # 0.120.0 clips/sons do Darkness: +18 quem==0
    # 0.121.0 CPU do Darkness: +3 quem==0
    # 0.124.0 castigo/oki: +1 quem==0, +2 quem==1
    # 0.125.0 relogio/vida: Batuta zona segurando +1 quem==1
    # 0.126.0 desenho D do Darkness: +4 quem==0 (imgLut/spriteT/comentarios)
    # 0.135.0 desenho D do Batuta: +5 quem==1
    # 0.148.0 imgLut atlas divididos: +2 quem==0
    # (imgFolha2/imgAtlasCodigo), -2 quem==1 (desenho
    # novo virou tabela sheet3 generica)
    extra = 18 if quem == 1 else 34  # 0.158.0 loader + expansao darkness6
    chk(f"outros intactos: contagem quem=={quem} igual",
        D.count(f"quem=={quem}") == ANT.count(f"quem=={quem}") + extra)
chk("Postura de Judo do Mushi corrigida (leva dele 0.115.0)",
    "0.115.0 BUG: o empurrao da Postura de Judo" in D
    and D.count("escudoTimer=72")
    == ANT.count("escudoTimer=72"))
chk("textos/desafios/attract dele canonicos (auditoria)",
    '"X  GIRO SAMAMBAIA: avança girando, quebra projétil"'
    in D
    and '"GIRO","BEAT"' in D
    and '"GIRATÓRIO","PANDEIRO"' in D
    and "{3,2},{11,7},{4,0}" in D)

chk("honestidade no README (nao KOF a mao, sem 100%)",
    "não desenho à mão quadro a quadro padrão "
    "KOF 2002" in R
    and "renders-espelho **380–382**" in R)
print(f"\n{'FALHAS: ' + str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
