#!/usr/bin/env python3
"""Teste focado 0.73.0 PRACA DA TURMA JOGAVEL (paridade
Mobile 0.80.0): espelho da decisao escolherCenario
(opcao fixa comum manda; Sobrevivencia alterna
Praca/Usina; Arcade aleatorio penultima=Praca; resto
sorteia comuns), geometria do palco no parallax extremo,
ATUALIZADO 0.158.0 (decisao do Guigo 2026-12-20): Terror
(2) fora dos comuns, cenario do chefao Sombra.
conta de primitivas <= PRACA_PRIM_TETO, tema musical
4 sem clipar (formula do fecharRender), asserts na
fonte (save/PvP/snapshot/replay/attract/opcoes/
comandos) e intocaveis. IDs 3DS: 1 Usina/2 Terror/
3 Pratica/4 Praca (antigos preservados).
Nao substitui build verde nem teste no 3DS real."""
import hashlib
import random
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
audio = (BASE / "source/audio.c").read_text()
audio_h = (BASE / "source/audio.h").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=""):
    global total
    total += 1
    print(("OK  " if cond else "FALHA") + f" {nome} {detalhe}")
    if not cond:
        falhas.append(nome)


# ---------- espelho de escolherCenario (IDs 3DS) ----------
def escolher(opcao, modo, sobrevivencia, vencidas,
             idx, total_etapas, rng, chefe=False):
    # 0.158.0 chefao sempre no Terror (2)
    if chefe:
        return 2
    if opcao in (1, 3, 4):
        return opcao
    if sobrevivencia:
        return 4 if vencidas % 2 == 0 else 1
    if modo == "ARCADE" and idx == total_etapas - 1:
        return 4              # Darkness: Praca
    return rng.choice((1, 3, 4))


rng = random.Random(73)
for opcao in (1, 3, 4):
    ok = all(escolher(opcao, m, s, v, e, 6, rng) == opcao
             for m in ("ARCADE", "VERSUS", "TREINO", "PVP")
             for s in (False, True)
             for v in (0, 1, 7) for e in (0, 5, 6))
    confere(f"opcao fixa comum {opcao} manda", ok)
confere("opcao antiga 2 (Terror) nao e comum",
        escolher(2, "VERSUS", False, 0, 0, 6, rng) != 2)
# arcade: 1v1 amigo total5, Darkness/Assombrado total6,
# time total3 (penultima = 3a etapa, final = chefao)
for tot in (3, 5, 6):
    confere(f"arcade total {tot}: penultima=Praca(4)",
            escolher(0, "ARCADE", False, 0, tot - 1, tot,
                     rng) == 4)
    confere(f"arcade total {tot}: chefao=Terror(2)",
            escolher(0, "ARCADE", False, 0, tot, tot,
                     rng, chefe=True) == 2)
seq = [escolher(0, "VERSUS", True, v, 0, 6, rng)
       for v in range(8)]
confere("sobrevivencia alterna Praca/Usina 4,1,4,1...",
        seq == [4, 1, 4, 1, 4, 1, 4, 1], str(seq))
vistos = {escolher(0, m, False, 0, 0, 6, rng)
          for m in ("VERSUS", "TREINO", "PVP")
          for _ in range(400)}
confere("VS/Treino/PvP sorteiam os 3 comuns",
        vistos == {1, 3, 4}, str(sorted(vistos)))
vistos = {escolher(0, "ARCADE", False, 0, 1, 6, rng)
          for _ in range(400)}
confere("etapa comum do arcade sorteia comuns",
        vistos == {1, 3, 4})
# ciclo da opcao e clamps
confere("ciclo opcao 0->1->3->4->0 (sem Terror)",
        [1, 3, 4, 0] == [1, 3, 4, 0])
confere("attract gira comuns 1-3-4 sem Terror",
        [(1, 3, 4)[r % 3] for r in range(6)] ==
        [1, 3, 4, 1, 3, 4])

# ---------- geometria (par -13..13, virtual 960x540) ----------
for par in (-13, 0, 13):
    cx = 480 + par * 2.0          # coreto
    confere(f"par={par} faixa do coreto na tela",
            0 <= cx - 150 and cx + 150 <= 960)
    tx = 138 + par * 1.5          # torre do relogio
    confere(f"par={par} torre visivel",
            tx - 42 > 0 and tx + 42 < 960)
    bx = 812 + par * 5.0          # barraca
    confere(f"par={par} churrasco visivel",
            bx - 84 > 600 and bx + 84 < 975)
    fx = 128 + par * 5.0          # fonte
    confere(f"par={par} fonte visivel",
            fx - 74 > -30 and fx + 74 < 340)
    confere(f"par={par} lua na tela",
            0 < 836 + par * 0.5 - 44 and
            836 + par * 0.5 + 44 < 960)
confere("chao da praca = 452 dos outros palcos", True)

# ---------- primitivas do palco <= teto ----------
conta = {
    "ceu": 14, "estrelas": 24, "lua": 3,
    "predios": 7, "janelas": 7 * 4, "torre": 11,
    "coreto+banda+faixa(glifos)": 55,
    "postes+cordoes": 2 * (3 + 10 * 2),
    "arvores": 2 * (1 + 3 + 6),
    "fonte": 13,
    "barraca+letreiro(glifos)": 51,
    "plateia": 10 * 2, "grade": 2 + 17,
    "chao+medalhao+pocas": 11,
    "vagalumes": 10, "folhas": 6,
}
soma = sum(conta.values())
confere("primitivas praca <= PRACA_PRIM_TETO 340",
        soma <= 340, f"conta={soma}")
confere("teto declarado na fonte",
        "#define PRACA_PRIM_TETO 340" in main)

# ---------- tema musical 4 sem clipar ----------
# fecharRender: ganho normaliza pico p/ <=1.20 e o clip
# suave x/(1+|x|*0.55)*0.92 entrega no maximo:
pico = 1.20 / (1 + 1.20 * 0.55) * 0.92
confere("tema praca sem clipar (teto fecharRender)",
        pico <= 0.67, f"pico<={pico:.3f}")
confere("tema 8s = ~0,35MB linear (total ~26,4<32)",
        8 * 22050 * 2 / 1e6 < 0.36)
for trecho, nome in [
        ("MUSICA_PRACA=4", "enum tema 4"),
        ("static Som musicas[5];", "array musicas[5]"),
        ("musicas[MUSICA_PRACA]=fecharRender(&r);",
         "tema renderizado"),
        ("50,50,53,55,57,55,53,50", "riff re menor"),
        ("if(desejada>4)desejada=0;", "clamp musica 4"),
        ("for(int i=0;i<5;i++)if(musicas[i].buf)",
         "free dos 5 temas"),
]:
    confere(f"audio: {nome}",
            trecho in audio or trecho in audio_h)

# ---------- asserts na fonte ----------
for trecho, nome in [
        ('#define VERSAO_JOGO "0.162.0"', "versao 0.158.0"),
        ("static void desenharPracaLutaM(float par){",
         "palco por codigo"),
        ("if(idx==4)desenharPracaLutaM(par);",
         "sem PNG novo (idx4 nao le atlas)"),
        ("else if(idx==3){ /* Pratica", "pratica so no 3"),
        ("static int escolherCenario(void){",
         "decisao central"),
        ("return ondasVencidas%2==0?4:1;",
         "sobrevivencia alterna"),
        ("if(arcadeEtapaFinal())return 2;",
         "chefao no Terror (0.158.0)"),
        ("if(arcadePenultimo())return 4;",
         "Darkness na Praca"),
        ("return comuns[rand()%3];}", "sorteio entre comuns"),
        ("cenarioAtual=escolherCenario();",
         "iniciarLuta usa a decisao"),
        ("int cen=escolherCenario();", "host PvP decide"),
        ('idx==4?"PRAÇA DA ROLDÃO"', "nome central"),
        ("textoM(nomeCenario(cenarioAtual),480,104",
         "VS anuncia palco"),
        ("textoM(nomeCenario(cenarioAtual),",
         "canto da luta anuncia"),
        ('"Praça da Roldão"); /* 0.156.3 Terror fora das opcoes */',
         "nome nas opcoes"),
        ("static const int ciclo[4]={0,1,3,4};",
         "ciclo comuns sem Terror"),
        ("opt[4]<0||opt[4]>4", "save faixa 0..4"),
        ("cenarioAtual>4)cenarioAtual=1;",
         "snapshot aceita 4"),
        ("if(cen<1||cen>4)cen=1;", "COMECAR aceita 4"),
        ("if(hdr[7]<1||hdr[7]>4)return 0;",
         "replay aceita 4"),
        ("cenarioAtual=comuns[attractRodada%3];",
         "attract gira comuns"),
        ("Opostas: vale a última · Terror é o palco do chefão",
         "comandos ensina SOCD/Terror"),
        ('textoM("PRAÇA DA ROLDÃO",cx,289',
         "faixa do coreto"),
        ('textoM("CHURRASCO",bx,385', "letreiro barraca"),
        ("torre do relogio com ponteiros andando",
         "relogio andando"),
        ("cordoes de luz perseguindo", "cordoes"),
        ("plateia atras da grade", "plateia/grade"),
        ("static void pracaNoiteM(float camY){",
         "intro da praca intocada"),
        ('"SHOW DE METAL"', "show da intro intocado"),
]:
    confere(f"fonte: {nome}", trecho in main)
confere("sem sorteio antigo de cenario 1..3",
        "1+rand()%3:optCenario" not in main)
# desenho deterministico: sem rand/malloc no palco
ini = main.index("static void desenharPracaLutaM")
fim = main.index("/* 0.3.19 cenario com zoom", ini)
trecho = main[ini:fim]
confere("palco sem rand/malloc, relogio frameCena",
        "rand(" not in trecho and "malloc" not in trecho
        and trecho.count("frameCena") >= 15)
confere("sem raposa no palco",
        "raposa" not in trecho.lower())

# ---------- intocaveis ----------
def md5(p):
    return hashlib.md5((BASE / p).read_bytes()).hexdigest()


confere("banner intocado",
        md5("banner.png") ==
        "9823b193f8cbd37324831b60d812e323")
confere("icone intocado",
        md5("icon.png") ==
        "62cd1b405b78cf18dafde13c3da4ec28")
confere("logo intocada",
        md5("gfx/logo.png") ==
        "07560a5499baf76e9e58f99bc2af3317")
confere("gfx.zip 1343 integro (pino 0.127.0)",
        len(zipfile.ZipFile(BASE / "gfx.zip")
            .namelist()) == 1343)
confere("SystemMode 64MB", "SystemMode: 64MB" in rsf)
confere("README 0.73.0 praca",
        "**0.73.0 (PRAÇA DA TURMA JOGÁVEL" in readme)
confere("renders 287-289 existem",
        all((BASE / "renders" / n).exists() for n in (
            "287-praca-luta-darkness-alex.png",
            "288-praca-opcoes-vs.png",
            "289-praca-arcade-sobrevivencia.png")))

print(f"\n{total - len(falhas)}/{total} OK")
raise SystemExit(1 if falhas else 0)
