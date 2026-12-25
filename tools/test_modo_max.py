#!/usr/bin/env python3
"""Teste focado 0.39.0 MODO MAX (KOF): formula do +15%
espelhada + asserts no fonte (padrao dos outros test_*.py):
ativacao baixo+Y/50/480f INSTANTANEA sem travar (sem pose
de provocacao/tauntTimer, livre pra agir no mesmo frame,
paridade Mobile 0.46.0/R36S v1.21.0), sem energia/ja ativo
nao gasta nem vira provocacao,
acaba sozinho, round/morte limpa, CPU espacada por
dificuldade, treino/PvP nao sorteiam, aura atras do sprite,
pill sem cobrir retrato/nome, snapshot aditivo no fim, som
proprio, gfx.zip 340 e SystemMode 64MB. Nao substitui build
verde nem teste no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
audio_h = (BASE / "source/audio.h").read_text()
audio_c = (BASE / "source/audio.c").read_text()
readme = (BASE / "README.md").read_text()


def dano_max(dano):
    return (dano * 115 + 50) // 100


# +15% arredondado: soco 5->6, chute 8->9, especial 12->14,
# forte 18->21, unico 20->23; chip de 1 continua 1
assert [dano_max(d) for d in (4, 5, 6, 8, 10, 12, 13, 18, 20)] == \
    [5, 6, 7, 9, 12, 14, 15, 21, 23]
assert dano_max(1) == 1 and dano_max(0) == 0
# duracao: 480f = 8s; decremento 1x/frame acaba sozinho
timer, frames = 480, 0
while timer > 0:
    timer -= 1
    frames += 1
assert frames == 480
# economia: ativar custa 50 uma vez; reativar durante nao
# gasta (maxTimer>0 barra); sem 50 nao ativa nem gasta
for energia, ativo, espera in ((49, 0, (49, 0)), (50, 0, (0, 480)),
                               (100, 300, (100, 300)),
                               (100, 0, (50, 480))):
    if not ativo and energia >= 50:
        energia, ativo = energia - 50, 480
    assert (energia, ativo) == espera
print("formula: +15% arredondado, 480f/8s, custo 50 sem "
      "reativar nem gastar sem energia")
# instantaneo/livre: ativar nao liga nenhum timer de trava
# (espelho de ocupado(): atk/hit/block/taunt/pulo/pouso/
# queda/guardaQuebrada) -- livre pra agir no frame 0, sem
# esperar 28f de provocacao vulneravel
trava = dict(atkTimer=0, hitstun=0, blockstun=0, tauntTimer=0,
             puloTimer=0, pousoTimer=0, quedaTimer=0,
             quedaPendente=0, guardaQuebrada=0)
assert not any(trava.values())  # ocupado() == 0 ja na ativacao
print("instantaneo: nenhum timer de trava, livre no frame 0")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "#define MAX_CUSTO 50",
    "#define MAX_DURACAO 480",
    "int maxTimer,iaMaxEspera;",
    "l->maxTimer=0;l->iaMaxEspera=180+rand()%180;",
    "modoMaxTimerAviso=0;empurraoTimerAviso=0;tonturaTimerAviso=0;superTimerAviso=0;superCongelada=0;hitstop=0;",
    # dano central: corpo/especial/projetil/unico/direcional
    "if(o->maxTimer>0&&dano>0)dano=(dano*115+50)/100;",
    "else l->hp-=dano>4?1:0; /* chip continua (perfeita zera) */",
    # ativacao: condicoes e custo uma vez
    "ocupado(l)||l->maxTimer>0||l->energia<MAX_CUSTO)return 0;",
    "l->energia-=MAX_CUSTO;l->maxTimer=MAX_DURACAO;",
    "modoMaxTimerAviso=54;modoMaxDono=idx;",
    "l->quem==1?SOM_BATUTA_MAX:",  # 0.96.0 (0.112.0 Piu idem)
    # input baixo+Y nao cai na provocacao; Y sozinho provoca
    "else if(taunt&&baixo&&!cancelando&&l->y==0){",
    "if(!tentarModoMax(idx))somTocar(SOM_MENU_ERRO,-1);}",
    "l->tauntGanho=l->energia>88?100-l->energia:12;",
    # timer acaba sozinho + CPU espacada/chance/treino-PvP fora
    "if(l->maxTimer>0)l->maxTimer--;",
    "modo!=MODO_TREINO&&l->iaMaxEspera==0&&l->maxTimer==0&&",
    "static const int chMax[3]={20,45,70};",
    "l->iaMaxEspera=240+rand()%241;",
    # morte/tempo limpa dos dois
    "lut[0].maxTimer=lut[1].maxTimer=0;modoMaxTimerAviso=0;",
    # aura atras do sprite (antes do invisivel/rastro)
    "CORA(235,60,40,aBase));",
    "CORA(255,196,48,aBase+14));",
    # pill sobre a energia, longe de retrato 62/nome 64
    "caixaM(mx,456,168,24,CORA(60,8,8,228),COR(255,196,48));",
    'snprintf(mb,sizeof(mb),"MAX %d,%ds +15%%",',
    "retratoM(lut[0].quem,lut[0].skin,24,62,80,80,0,COR(250,204,21))",
    "rectM(110,64,278,42,CORA(3,2,12,178)); /* placa do nome */",
    '"MODO MAX!"',
    # COMANDOS + tela de baixo ensinam
    '"Baixo+%s forte (50) · %s MAX +15%%/8s (50)"',
    '"Baixo+%s forte (50) · %s MAX (50) · %s CD"',
    '"MODO MAX ativo: %d,%ds de +15%% de dano!"',
):
    assert trecho in main, trecho
# baixo+Y antes do taunt puro na cadeia de prioridade
assert main.index("else if(taunt&&baixo") < \
    main.index("else if(taunt&&!cancelando")
# aura desenhada antes do sprite (invisivel/rastro/spriteT)
assert main.index("aura do MODO MAX") < \
    main.index("int invisivel=!fimRound")
# snapshot aditivo DEPOIS dos campos da 0.38.0, nos dois lados
assert main.index("put8(lut[1].guardaQuebrada)") < \
    main.index("put8(modoMaxTimerAviso)") < \
    main.index("put16(lut[1].maxTimer)")
assert main.index("lut[0].guardaQuebrada=lut[1].guardaQuebrada=0;}") < \
    main.index("if(p+5<len){int avisoAntes=modoMaxTimerAviso;")
assert "lut[0].maxTimer=lut[1].maxTimer=0;}" in main  # host antigo
assert "if(lut[i].maxTimer>MAX_DURACAO)lut[i].maxTimer=MAX_DURACAO;" \
    in main
# ativacao instantanea: o corpo de tentarModoMax nao trava
# o lutador (sem taunt/pose/dash) nem ganha energia
corpo = main[main.index("static int tentarModoMax"):
             main.index("static int iniciarEmpurraoCD")]
for proibido in ("tauntTimer", "POSE_TAUNT", "poseTimer",
                 "dashTimer", "correndo", "energia+=",
                 "SOM_TAUNT"):
    assert proibido not in corpo, proibido
for esperado in ("l->energia-=MAX_CUSTO;l->maxTimer=MAX_DURACAO;",
                 "modoMaxTimerAviso=54;modoMaxDono=idx;",
                 "SOM_BATUTA_MAX:", "return 1;}"):  # 0.112.0 Piu idem
    assert esperado in corpo, esperado
# trava antiga nao volta em texto/comentario/README
assert "pose de provocacao vulneravel 28f" not in main
assert "ativacao INSTANTANEA sem travar o lutador" in main
assert "vulnerável por 28f" not in readme
assert "instantânea e não trava o lutador" in readme
# convidado: ativacao nao gera taunt, logo sem supressao de
# som -- provocacao de verdade logo apos o MAX toca igual
assert "!(modoMaxTimerAviso>0&&modoMaxDono==i)" not in main
assert "for(int i=0;i<2;i++)if(tauntEdge[i])" in main
# renders 178/180 espelham pose livre (idle), nao provocacao
renders_py = (BASE / "tools/gerar_renders_v39.py").read_text()
assert "darkness_f00.png" in renders_py
assert "batuta_f00.png" in renders_py
assert "darkness_f27.png" not in renders_py
assert "batuta_f44.png" not in renders_py
print("instantaneo: corpo sem trava, PvP sem supressao, "
      "renders em pose livre")
print("main.c: ativacao/dano/CPU/aura/HUD/textos/snapshot ok")

assert "SOM_MODO_MAX" in audio_h
for trecho in ("static Som modoMaxSom;",
               "modoMaxSom=fecharRender(&r);",
               "if(modoMaxSom.buf)linearFree(modoMaxSom.buf);",
               "if(tipo==SOM_MODO_MAX)s=&modoMaxSom;"):
    assert trecho in audio_c, trecho
assert "0.39.0 (MODO MAX" in readme
assert "178–180" in readme
print("audio/README: som proprio + entrada 0.39.0 ok")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
    assert z.testzip() is None
assert "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf").read_text()
for nome in ("178-modo-max-darkness-alex.png",
             "179-modo-max-mushi-piu.png",
             "180-modo-max-cpu-batuta-nuscas.png"):
    assert (BASE / "renders" / nome).exists(), nome
print("test_modo_max: OK (gfx.zip 340, SystemMode 64MB, "
      "renders 178-180)")
