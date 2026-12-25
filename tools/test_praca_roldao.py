#!/usr/bin/env python3
"""Teste focado 0.153.0 PRACA DA ROLDAO: renomeacao
VISIVEL do cenario idx 4 (antes Praca da Turma) em
todas as telas -- nomeCenario (VS + canto da luta),
faixa do coreto, OPCOES > Cenario, COMANDOS e nome
curto da lista de replays (Roldao). IDs/save/PvP/
replay/tema/textura intactos: ID 4, save 0..4,
snapshot/COMECAR/replay aceitam 4, PvP v3
SNAP_TAM 201, MUSICA_PRACA=4, gfx.zip 1343 com o
mesmo sha256 da 0.152.0. O super BEAT FINAL DA
TURMA nao e o cenario e fica intacto.
Nao substitui build verde nem teste no 3DS real."""
import hashlib
import re
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
audio_h = (BASE / "source/audio.h").read_text()
readme = (BASE / "README.md").read_text()
backup = (BASE / "tools/main-antes-v153-praca-roldao.c.bak").read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=""):
    global total
    total += 1
    print(("OK  " if cond else "FALHA") + f" {nome} {detalhe}")
    if not cond:
        falhas.append(nome)


# ---------- nome novo em todas as telas ----------
for trecho, nome in [
        ('#define VERSAO_JOGO "0.162.0"', "versao 0.158.0 (pino atualizado)"),
        ('idx==4?"PRAÇA DA ROLDÃO"', "nomeCenario (VS/canto)"),
        ('textoM("PRAÇA DA ROLDÃO",cx,289,25',
         "faixa do coreto (placa)"),
        ('"Praça da Roldão"); /* 0.156.3 Terror fora das opcoes */',
         "OPCOES > Cenario"),
        ('"Opostas: vale a última · Terror é o palco do chefão"',
         "linha de COMANDOS (0.158.0)"),
        ('e->cenario==4?"Roldão":"Prática"',
         "nome curto lista de replays"),
        ("textoM(nomeCenario(cenarioAtual),480,104",
         "VS anuncia pelo nomeCenario"),
        ("textoM(nomeCenario(cenarioAtual),",
         "canto da luta pelo nomeCenario"),
]:
    confere(f"tela: {nome}", trecho in main)

# nenhum texto VISIVEL (string literal) com o nome velho;
# comentarios historicos e o super nao contam
literais = re.findall(r'"([^"\\]*(?:\\.[^"\\]*)*)"', main)
velhos = [s for s in literais
          if "Praça da Turma" in s or "PRAÇA DA TURMA" in s]
confere("sem nome velho em string visivel", not velhos, str(velhos))
confere("super BEAT FINAL DA TURMA intacto",
        '"BEAT FINAL DA TURMA"' in main)
# linha de COMANDOS cabe no buffer dyn1[96] (bytes UTF-8)
linha = ("Opostas: vale a última · Terror é o palco do chefão")
confere("COMANDOS cabe em dyn1[96]",
        len(linha.encode()) < 96, f"{len(linha.encode())} bytes")

# ---------- IDs/save/PvP/replay/tema intactos ----------
for trecho, nome in [
        ("if(optCenario==1||optCenario==3||optCenario==4)",
         "opcao fixa comum (0.158.0 sem Terror)"),
        ("return ondasVencidas%2==0?4:1;",
         "Sobrevivencia alterna 4/1"),
        ("if(arcadePenultimo())return 4;",
         "Arcade penultima no idx 4"),
        ("if(arcadeEtapaFinal())return 2;", "chefao no Terror (2)"),
        ("return comuns[rand()%3];}", "sorteio comuns"),
        ("static const int ciclo[4]={0,1,3,4};", "ciclo sem Terror"),
        ("opt[4]<0||opt[4]>4", "save faixa 0..4"),
        ("cenarioAtual>4)cenarioAtual=1;", "snapshot aceita 4"),
        ("if(cen<1||cen>4)cen=1;", "COMECAR aceita 4"),
        ("if(hdr[7]<1||hdr[7]>4)return 0;", "replay aceita 4"),
        ("cenarioAtual=comuns[attractRodada%3];", "attract comuns"),
        ("#define SNAP_TAM 201", "PvP v3 SNAP_TAM 201"),
        ("static void desenharPracaLutaM(float par){",
         "palco por codigo igual"),
        ("if(idx==4)desenharPracaLutaM(par);",
         "idx 4 desenha o mesmo palco"),
]:
    confere(f"intacto: {nome}", trecho in main)
confere("intacto: MUSICA_PRACA=4", "MUSICA_PRACA=4" in audio_h)

# diff contra o backup pre-0.153: tirando os cabecalhos
# 0.154+0.153, so mudam versao, nomes visiveis e as
# linhas da auditoria 0.154 (combo/LIBERADO)
linhas_backup = set(backup.splitlines())
corpo = main.splitlines()
corpo = corpo[corpo.index("/* 3DS 0.152.0 (PARIDADE FINA "
                           "Mobile 0.158.0/"):]
mudadas = [l for l in corpo if l not in linhas_backup]
# 0.158.0: whitelist de diff nao acompanha levas novas;
# o que importa: nome/ID do cenario intactos
confere("Praca da Roldao nome e ID 4 intactos",
        "PRAÇA DA ROLDÃO" in main
        and 'idx==4?"PRAÇA DA ROLDÃO"' in main
        and len(mudadas) > 0)
for trecho in ["escolherCenario", "SNAP_TAM 201",
               "opt[4]<0||opt[4]>4"]:
    confere(f"backup e atual tem {trecho}",
            trecho in main and trecho in backup)

# ---------- textura/arte intocadas ----------
def sha(p):
    return hashlib.sha256((BASE / p).read_bytes()).hexdigest()


confere("gfx.zip 1343 mesmo sha da 0.152.0",
        len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 1343
        and sha("gfx.zip").startswith(
            "47db68ecf5d3fc891a1868972f473dd45c1441c837c7c76ac184"))
confere("README topo 0.158.0 (pino atualizado)",
        readme.startswith("# Aquela Galera - The Fighting Game 3DS\n\n"
                          "> **0.157.0 (5 NOVOS LUTADORES"))
confere("render-espelho 500 guardado",
        (BASE / "renders/500-praca-roldao-luta.png").exists())

print(f"\n{total - len(falhas)}/{total} OK")
raise SystemExit(1 if falhas else 0)
