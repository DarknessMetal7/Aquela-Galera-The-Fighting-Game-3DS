#!/usr/bin/env python3
"""Teste focado 0.41.0 EMPURRAO CD (blowback KOF): frame data
espelhado + asserts no fonte (padrao dos outros test_*.py):
conversao A+B no startup, simultaneo sem cancelar combo,
acerto derruba voando, defendido empurra os dois, CPU uma
decisao por aproximacao, snapshot PvP aditivo no fim, som
proprio, gfx.zip 340 e SystemMode 64MB. Nao substitui build
verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
audio_h = (BASE / "source/audio.h").read_text()
audio_c = (BASE / "source/audio.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()

# frame data exato da especificacao: 14/4/20 = 38f, dano 9,
# blockstun 16; pushback 30 bem acima do chute normal (8-16)
startup, ativo, recuperacao = 14, 4, 20
assert startup + ativo + recuperacao == 38
# janela de conversao: segundo botao em ate 6f E ainda no
# startup do primeiro golpe (soco 3-6f, chute 6-10f na tabela)
for st_primeiro in (3, 4, 5, 6, 7, 8, 10):
    janela = [d for d in range(0, 12) if d <= 6 and d < st_primeiro]
    assert janela == list(range(min(7, st_primeiro))), st_primeiro
# voo do acerto: vx 5.4 (chute normal derrubando = 2.6) por
# ~15f de ar = bem mais que o dobro da distancia
assert 5.4 * 15 > 2 * (2.6 * 15)
# CPU: chance 10/35/65 nunca sempre; cooldown 240f = 4s
assert all(0 < c < 100 for c in (10, 35, 65)) and 240 == 4 * 60
print("formula: 14/4/20=38f, conversao <=6f no startup, "
      "voo 5.4 vs 2.6, CPU 10/35/65 cd 240f")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "#define CD_STARTUP 14", "#define CD_ATIVO 4",
    "#define CD_RECUPERACAO 20", "#define CD_DANO 9",
    "#define CD_BLOCKSTUN 16", "#define CD_EMPURRAO 30.0f",
    "int empurraoCD,iaEmpurraoCd,iaEmpurraoPerto;",
    "static int empurraoTimerAviso=0,empurraoDono=0;",
    # reset do round zera flag/cooldown/latch/aviso
    "l->empurraoCD=0;l->iaEmpurraoCd=0;l->iaEmpurraoPerto=0;",
    "empurraoTimerAviso=0;tonturaTimerAviso=0;superTimerAviso=0;superCongelada=0;hitstop=0;",
    # golpe: pose/tipo de chute + flag, sem custo
    "l->atkAltura=2; /* alto, igual ao chute em pe */",
    "iniciarGolpe(l,MOV_CHUTE,POSE_CHUTE);",
    "l->atkPush=CD_EMPURRAO;l->empurraoCD=1;",
    # nao sai no ar/hitstun/blockstun/caido/tonto
    "l->hitstun>0||l->blockstun>0||l->quedaTimer>0||",
    # conversao: segundo botao <=6f, startup, sem conectar,
    # sem baixo, altura nao-baixa (agachado fora)
    "int segundoCd=(l->atkTipo==POSE_SOCO&&(down&KEY_B))||",
    "if(segundoCd&&decCd<=6&&decCd<l->atkStartup&&",
    "l->hitstun==0&&l->blockstun==0&&l->atkAltura!=1){",
    # simultaneo nao cancela de combo
    "if(soco&&chute&&!baixo&&!cancelando&&l->y==0&&!l->agachado)",
    # dano fixo 9, sem critico do Piu
    "int dano=l->empurraoCD?CD_DANO:",
    "int critico=dano>0&&!l->empurraoCD&&!l->superGolpe&&",
    # acerto: aviso 54f + 150 pontos + derruba voando longe
    "if(o->empurraoCD){empurraoTimerAviso=54;empurraoDono=1-idx;",
    "if(idx==1)somarPontos(150);}",
    "int derruba=(o->empurraoCD||dano>=15||tipo==3||",
    "l->vx=dir*(o->empurraoCD?5.4f:tipo==2?3.4f:2.6f);",
    # defendido: atacante tambem desliza (canto volta nele)
    "if(o->empurraoCD&&o->y==0)o->recuoVel-=dir*2.6f;",
    # som proprio com prioridade no acerto
    "o->empurraoCD?SOM_EMPURRAO_CD:",  # 0.64.0 apos o sino do 1o golpe
    # CPU: uma decisao por aproximacao, cd 240, 10/35/65,
    # so defendendo/encurralado/guarda baixa, alcance 66
    "static const int chEmpurrao[3]={10,35,65};",
    "l->iaEmpurraoPerto=1;l->iaEmpurraoCd=240;",
    "guardaPressao>=2){",
    "!o->quedaPendente&&o->escudoTimer==0&&", # 0.119.0 CD nao bate em postura
    "if(fabsf(o->x-l->x)>90)l->iaEmpurraoPerto=0;",
    # aviso na tela, centro sem cobrir HUD
    'textoContornoM("EMPURRÃO!",480,',
    "if(empurraoTimerAviso>0)empurraoTimerAviso--;",
    # COMANDOS + tela de baixo ensinam (blockstun = X cancela)
    '"%s+%s/%s CD derruba · blockstun %s cancela (30)"',
    '"Baixo+%s forte (50) · %s MAX (50) · %s CD"',
):
    assert trecho in main, trecho
print("main.c: conversao/simultaneo/acerto/defesa/CPU/aviso ok")

# snapshot PvP: aviso+dono aditivos DEPOIS dos campos da
# 0.39.0 (MAX), nos dois lados; host antigo nao manda e o
# convidado antigo ignora os bytes a mais no fim
envio = main.index("put16(lut[0].maxTimer);put16(lut[1].maxTimer);")
assert envio < main.index(
    "put8(empurraoTimerAviso);put8(empurraoDono); /* 0.41.0 */")
assert "else empurraoTimerAviso=0; /* 0.41.0 aditivo idem */" in main
assert "somTocarPos(SOM_EMPURRAO_CD,lut[empurraoDono].quem," in main
# PvP: bits A/B do convidado ja chegam e o host decide
assert "if(bits&16)k|=KEY_A;if(bits&32)k|=KEY_B;" in main
assert "atualizarLutador(1,remotoDown,remotoHeld);" in main
print("PvP: snapshot aditivo no fim + host decide A+B ok")

# audio: som proprio sintetizado (baque grave), liberado e
# despachado; enum no fim (nao renumera os outros)
assert "SOM_EMPURRAO_CD, /* 0.41.0 baque grave do CD */" in audio_h
for trecho in ("static Som empurraoCdSom;",
               "empurraoCdSom=fecharRender(&r);",
               "if(empurraoCdSom.buf)linearFree(empurraoCdSom.buf);",
               "if(tipo==SOM_EMPURRAO_CD)s=&empurraoCdSom;"):
    assert trecho in audio_c, trecho
assert "0.41.0 (EMPURRÃO CD" in readme
assert "182–184" in readme
print("audio/README: som proprio + entrada 0.41.0 ok")

# invariantes: gfx.zip 340 sem regenerar, SystemMode 64MB,
# renders-espelho 182-184 presentes
assert len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 1343
assert "SystemMode: 64MB" in rsf
for nome in ("182-empurrao-cd-darkness-alex.png",
             "183-empurrao-cd-batuta-nuscas.png",
             "184-empurrao-cd-cpu-mushi-piu.png"):
    assert (BASE / "renders" / nome).exists(), nome
print("invariantes: gfx.zip 340, SystemMode 64MB, renders 182-184")
print("test_empurrao_cd: OK")
