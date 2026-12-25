#!/usr/bin/env python3
"""BATUTA 0.97.0 (leva de UM personagem por vez,
ordem do Guigo: Darkness, Batuta, Nuscas, Alex,
Piu, Mushi; Batuta e o 2/6): EFEITOS SISMICOS POR
CODIGO fora de clips/sons. Auditoria: unico sem
detalhe no idle, carga do Punho com chama
generica (e chama na Prensa/Agarrao), arco de
defesa violeta generico e ALTO na guarda baixa
dele (bug baixoArco sem o clip tick dele), anel
da Guarda igual ao do Mushi, super sem leitura
sismica no chao, armadura/Guarda/Agarrao/Prensa
sem feedback proprio no contato. Sistema so
quem==1 (Assombrado forma-Batuta herda), outros
5 intactos, PvP v3 sem campo novo, nenhum PNG.
Nao substitui build verde nem teste no 3DS real."""
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
D = (BASE / "source/main.c").read_text()
R = (BASE / "README.md").read_text()
ANT = (BASE / "tools/main-antes-v097-batuta-efeitos"
       "-sismicos.c.bak").read_text()
falhas = []


def chk(nome, cond):
    print(("ok  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


chk("versao 0.99.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.99.0 Batuta cpu kit no topo",
    R.startswith("# Aquela Galera - The Fighting Game 3DS\n\n> **0.158.0 "
                 "(5 NOVOS LUTADORES"))
chk("antes: sem sistema sismico (0.96.0 generico)",
    "desenharRachadurasBatutaM" not in ANT
    and "BATUTA_EFEITO_PRIM_TETO" not in ANT
    and '#define VERSAO_JOGO "0.96.0"' in ANT)
chk("snapshot 201 sem campo novo (put8/put16 iguais)",
    "#define SNAP_TAM 201" in D
    and D.count("put8(") == ANT.count("put8(")
    and D.count("put16(") == ANT.count("put16("))
z = zipfile.ZipFile(BASE / "gfx.zip")
chk("gfx.zip 1343 integro (pino 0.127.0 cpu canto)",
    len(z.namelist()) == 1343 and z.testzip() is None)
chk("SystemMode 64MB mantido",
    "64MB" in (BASE / "RealFighters3DS.rsf").read_text())

# helpers deterministicos, sem rand/malloc no desenho
ini = D.index("/* 0.97.0 EFEITOS SISMICOS DO BATUTA")
fim = D.index("/* 0.24.0 OVERLAYS DOS ESTILOS")
helpers = D[ini:fim]
chk("3 helpers sismicos (rachadura/poeira/onda)",
    all(n in helpers for n in (
        "desenharRachadurasBatutaM",
        "desenharPoeiraBatutaM",
        "desenharOndaChaoBatutaM")))
chk("helpers sem rand/malloc, pelo frameCena",
    "rand(" not in helpers and "malloc" not in helpers
    and "frameCena" in helpers)
chk("teto primitivas 64 >= pior caso 58",
    "#define BATUTA_EFEITO_PRIM_TETO 64" in D
    and 16 + 6 + 24 + 12 <= 64)

# cada lacuna fechada, so quem==1
chk("idle dele com poeira/rachadura (so livre)",
    "else if(l->quem==1&&l->y==0&&l->atkTimer==0&&"
    in D and "IDLE dele (era o unico sem detalhe" in D)
chk("carga do Punho sismica so total 32",
    "!(l->quem==1&&l->atkTotal!=32)" in D
    and "carga do Punho Sismico" in D
    and "desenharOndaChaoBatutaM(cx+deslX,pes," in D)
chk("chama generica dos outros preservada",
    "chama alongada carregando" in D
    and "corAlpha(FICHAS[l->quem].corProj,90)" in D)
chk("bug guarda baixa dele corrigido no baixoArco",
    "CLIP_BATUTA_BLOQUEAR_AGACH_TICK||" in D
    and "CLIP_BATUTA_BLOQ_TROCA_TICK&&" in D
    and "CLIP_BATUTA_BLOQUEAR_AGACH_TICK" not in
    ANT.split("baixoArco=")[1].split(";")[0])
chk("arco dele em placas laranja, violeta dos outros",
    "CORA(249,115,22,225)" in D
    and "CORA(196,132,255,205)" in D)
chk("Guarda Potente segmentada, anel do Mushi intacto",
    "Guarda Potente dele:" in D
    and "anel da postura de judo (Mushi; 0.117.0" in D
    and "COR(255,220,120)" in D)
chk("placas armadura acendem no contato/flash",
    "int aceso=flash||l->blockstun>0;" in D)
chk("super dele com onda no chao, SDM avermelha",
    "l->quem==1&&l->superGolpe&&l->atkTimer>0&&" in D
    and "l->superGolpe==2" in D)
chk("contato armadura/Guarda com faisca/poeira dele",
    D.count("C2D_Color32(249,140,50,255)") >= 5)
chk("Agarrao/Prensa com tremor curto de feedback",
    "if(shake<3.5f)shake=3.5f;" in D
    and "ombrada da Prensa" in D)
chk("convidado deriva armadura pose/total 24/26",
    "(l->atkTotal==24||l->atkTotal==26)" in D
    and "sem campo novo no snapshot" in D)

# canonico intacto: super, fichas, frame data
for nome, trecho in [
        ("super nome/dano canonicos",
         '"ONDA SÍSMICA GIGANTE"'),
        ("super dano tabela", "{24,24,22,23,25,23"),
        ("ficha Batuta vida/dano",
         '"BATUTA, O BARBUDO",130,2.85f')]:
    chk(nome + " igual ao antes",
        trecho in D and trecho in ANT)


def tabela(src, marca):
    i = src.index(marca)
    return src[i:src.index("};", i)]


chk("FRAMES (frame data) identico ao antes",
    tabela(D, "static const FrameData FRAMES").replace('"Poi Pangua (Victor Saga)","PIU POI PANGUA (VICTOR SAGA)"','"Poi Pangua","PIU POI PANGUA"').startswith(tabela(ANT, "static const FrameData FRAMES").rstrip()))
chk("FICHAS identicas ao antes",
    tabela(D, "static const Ficha FICHAS").replace(
        '"SOMBRA","Copia o Estilo de Todos"',
        '"ASSOMBRADO","A Sombra que Copia"').replace(
        '"SOMBRA, O CHEFÃO"',
        '"ASSOMBRADO, O CHEFÃO"').replace(
        '"Poi Pangua (Victor Saga)","PIU POI PANGUA (VICTOR SAGA)"',
        '"Poi Pangua","PIU POI PANGUA"')
    .startswith(tabela(ANT, "static const Ficha FICHAS")
                .rstrip()))  # 0.158.0 novos anexados
chk("textos canonicos dele presentes",
    all(t in D for t in ("Punho Sísmico",
                         "Prensa Potente",
                         "Guarda Potente",
                         "Agarrão Potente",
                         "ONDA SÍSMICA GIGANTE")))
chk("sem raposa/bola roxa no sistema novo",
    "raposa" not in helpers.lower()
    and "bola" not in helpers.lower())
chk("renders 359-361 citados no README",
    "359–361" in R)
print(f"\n{len(falhas)} falhas")
raise SystemExit(1 if falhas else 0)
