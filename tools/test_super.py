#!/usr/bin/env python3
"""Teste focado 0.62.0 SUPER / GOLPE DE DESESPERO (KOF)
+ 0.64.0 alinhamento canonico Mobile/R36S (nomes e
dano total 22-25, SDM +35%):
simulacao espelhada da sequencia baixo,baixo-frente,
frente x2 (leniancia baixo,frente; 20f/passo; janela
18f), custo 70 sem gastar sem energia, congelada 30f,
dano por estilo + SDM vida<=25% (+35%), cancel so de
soco/chute que acertou, CPU espacada com teto, HUD
marca 70/SUPER PRONTO, COMANDOS/tela de baixo, snapshot
PvP aditivo +7 no fim, som proprio, gfx.zip 1343 e
SystemMode 64MB. Nao substitui build verde nem teste
no 3DS real."""
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
audio_h = (BASE / "source/audio.h").read_text()
audio_c = (BASE / "source/audio.c").read_text()
readme = (BASE / "README.md").read_text()

# --- espelho da maquina de sequencia (alimentarSequenciaSuper)
ESPERA = [1, 2, 3, 1, 2, 3]  # baixo, baixo-frente, frente x2


class Seq:
    def __init__(self):
        self.seq = 0
        self.timer = 0
        self.token = 0

    def feed(self, token):
        if self.timer > 0:
            self.timer -= 1
            if self.timer == 0:
                self.seq = 0
        if token == self.token:
            return
        self.token = token
        if self.seq < 6 and token == ESPERA[self.seq]:
            self.seq += 1
            self.timer = 18 if self.seq >= 6 else 20
        elif self.seq < 6 and self.seq in (1, 4) and token == 3:
            self.seq += 2  # baixo,frente pula a diagonal
            self.timer = 18 if self.seq >= 6 else 20
        elif token == 1:
            self.seq, self.timer = 1, 20
        elif token != 0:
            self.seq = 0


def roda(tokens):
    """tokens por frame (0 neutro 1 baixo 2 diag 3 frente 4 outro)"""
    s = Seq()
    for t in tokens:
        s.feed(t)
    return s


# comando limpo: 6 tokens em 12f (2f cada) completa
assert roda([1, 1, 2, 2, 3, 3, 1, 1, 2, 2, 3, 3]).seq == 6
# leniencia: baixo,frente x2 tambem completa
assert roda([1, 3, 1, 3]).seq == 6
# segurar baixo 15f e seguir: passo de 20f aguenta
assert roda([1] * 15 + [2, 3, 1, 2, 3]).seq == 6
# passo lento demais (21f neutro) expira e recomeca do baixo
assert roda([1] + [0] * 21 + [2, 3]).seq == 0
assert roda([1] + [0] * 21 + [1, 2, 3, 1, 2, 3]).seq == 6
# tras/cima (token 4) no meio reseta
assert roda([1, 2, 4, 3, 1, 2, 3]).seq == 3
# janela do botao: completa e espera 17f ainda vale, 19f nao
s = roda([1, 2, 3, 1, 2, 3])
for _ in range(17):
    s.feed(3)
assert s.seq == 6
for _ in range(2):
    s.feed(3)
assert s.seq == 0
print("sequencia: QCFx2 limpo/leniente completa, passo "
      "20f, janela 18f, tras/cima reseta")

# --- custo/SDM/dano (espelho de iniciarSuper)
SUPER_DANO = [24, 24, 22, 23, 25, 23]  # Darkness..Alex (0.64.0 canonico)
HP_MAX = [100, 130, 110, 95, 125, 100]


def dano_super(quem, hp):
    d = SUPER_DANO[quem]
    if hp * 4 <= HP_MAX[quem]:  # SDM vida <= 25%
        d = (d * 135 + 50) // 100
    return d


assert [dano_super(q, HP_MAX[q]) for q in range(6)] == SUPER_DANO
sdm = [dano_super(q, HP_MAX[q] // 4) for q in range(6)]
assert sdm == [32, 32, 30, 31, 34, 31], sdm
# limiar exato: 25/100 e SDM, 26/100 nao
assert dano_super(0, 25) == 32 and dano_super(0, 26) == 24
# banda canonica 22-25 / SDM 30-34 (sem MAX/chefao)
assert all(22 <= d <= 25 for d in SUPER_DANO)
assert all(30 <= d <= 34 for d in sdm)
frac = [SUPER_DANO[q] / HP_MAX[q] for q in range(6)]
# fracao da propria vida: tanque (Batuta 130) sente menos
assert all(0.18 < f < 0.26 for f in frac), frac
# combo: cancel de soco = 2o hit, escala 90% no super
assert int(24 * 0.9) == 21
# economia: 69 nao sai nem gasta; 70 sai e zera; 100 sobra 30
for energia, sai, sobra in ((69, False, 69), (70, True, 0),
                            (100, True, 30)):
    assert (energia >= 70) == sai
    assert energia - (70 if sai else 0) == sobra
print(f"dano: base {SUPER_DANO}, SDM {sdm} (+35%), "
      f"{min(frac)*100:.0f}-{max(frac)*100:.0f}% da vida, custo 70")

# --- congelada: 30f param tudo, aviso 84f no total
congelada, aviso, frames = 30, 84, 0
while congelada > 0:
    congelada -= 1
    aviso -= 1
    frames += 1
assert frames == 30 and aviso == 54
# frame data total 48f; alcance: hitbox x1=72 + hurt 14
assert 12 + 6 + 30 == 48 and 78 - 6 + 14 == 86
# avanco: 18f x 4,6 = 82,8px (de 150 da CPU encosta)
assert abs(18 * 4.6 - 82.8) < 0.01
print("congelada 30f, aviso 84f, total 48f, contato <86px")

# --- cancel: so soco/chute que ACERTOU (podeCancelar)
def pode_cancelar(mov, conectou, dec, startup, ativo):
    if not conectou or mov not in ("soco", "chute"):
        return False
    return startup <= dec <= startup + ativo + 3


assert pode_cancelar("soco", True, 5, 4, 3)
assert not pode_cancelar("soco", False, 5, 4, 3)  # defesa/whiff
assert not pode_cancelar("especial", True, 12, 10, 3)
assert not pode_cancelar("chute", True, 20, 7, 4)  # tarde
print("cancel: so soco/chute que acertou, na janela")

# --- CPU com teto: decisao no maximo a cada 300f (neutro)
# ou 360f (cancel); em 3600f (60s) <= 12 decisoes, e a
# chance nunca e 100%
assert 3600 // 300 == 12
assert max(12, 30, 55) < 100 and max(10, 35, 60) < 100
print("CPU: teto 5-10s/decisao, chance max 55/60%, nunca sempre")

for trecho in (
    '#define VERSAO_JOGO "0.162.0"',
    "#define SUPER_CUSTO 70",
    "#define SUPER_CONGELADA 30",
    "#define SUPER_PRIM_TETO 140",
    '"GARRAS DO ECLIPSE","ONDA SÍSMICA GIGANTE",',
    '"GIRO SAMAMBAIA TOTAL","BEAT FINAL DA TURMA",',
    '"NÃO PARA DE FALAR","MARVILA TOTAL","PV NO TALO"};',
    "{24,24,22,23,25,23,23,23,25,22,23,22}",
    # 0.64.0 COMANDOS pag.2 lista os 6 nomes canonicos
    '"SUPER: GARRAS DO ECLIPSE · ONDA SÍSMICA GIGANTE",',
    '"GIRO SAMAMBAIA TOTAL · BEAT FINAL DA TURMA · FORMATAÇÃO",',
    '"TURNO COMPLETO · NÃO PARA DE FALAR · PV NO TALO"};', 
    "int superGolpe; /* 0.62.0 0 nenhum, 1 super, 2 SDM */",
    "static int superCongelada=0;",
    # ativacao: custo uma vez, SDM, congelada, nome/som
    "l->energia<SUPER_CUSTO||l->hitstun>0||l->blockstun>0||",
    "if(ocupado(l)&&!podeCancelar(l))return 0;",
    "l->energia-=SUPER_CUSTO;",
    "int sdm=l->hp*4<=hpMaxLut(idx);",
    "if(sdm)dano=(dano*135+50)/100; /* SDM +35% */",
    "superCongelada=SUPER_CONGELADA;",
    "superTimerAviso=SUPER_CONGELADA+54;superDono=idx;",
    "SOM_BATUTA_SUPER):l->quem==3?(sdm?SOM_PIU_SDM:",  # 0.96.0/0.112.0
    # sequencia: tokens, leniencia, prazos
    "static const int espera[6]={1,2,3,1,2,3};",
    "l->superSeq+=2;l->superSeqTimer=l->superSeq>=6?18:20;",
    "alimentarSequenciaSuper(idx,held); /* 0.62.0 comando */",
    # prioridade do X + sem 70 cai no normal
    "else if(esp&&l->superSeq>=6&&l->energia>=SUPER_CUSTO&&",
    # congelada no loop + cena + frame da ativacao
    "if(superCongelada>0&&fase==FASE_LUTANDO){",
    "if(hitstop<=0&&superCongelada<=0){",
    "if(hitstop<=0&&superCongelada<=0)frameCena++;",
    # acerto: tipo 3, sem critico, sem refund, lanca+pontos
    "int tipo=l->superGolpe?(l->superEtapa>=2&&",  # 0.67.0 meio tipo 2
    "int critico=dano>0&&!l->empurraoCD&&!l->superGolpe&&",
    "l->energia+=l->superGolpe?0:limpo?8:4;",
    "l->superEtapa<=1)somarPontos(300);",  # 0.67.0 +300 uma vez
    # flag limpa: golpe novo/apanhou/tontura/cancela/fim
    "l->superGolpe=0; /* 0.62.0 idem: so iniciarSuper liga */",
    "l->superGolpe=0; /* apanhou: super interrompido */",
    # CPU espacada com teto + cancel, treino/PvP fora
    "static const int chSuper[3]={12,30,55};",
    "l->iaSuperEspera=300+rand()%301;",
    "static const int chSuperCancel[3]={10,35,60};",
    "l->iaSuperEspera=360;",
    # HUD marca 70 + pill sem cobrir MAX/retrato
    "float mx70=idx==0?ex+ew*0.70f:ex+ew*0.30f;",
    'sdmHud?"SDM PRONTO!":"SUPER PRONTO!"',
    # faixa com nome + aura atras do sprite
    "textoContornoM(SUPER_NOME[superQuem],480,",
    '"SDM · GOLPE DE DESESPERO!":"SUPER!"',
    "if(l->superGolpe&&l->atkTimer>0&&!fimRound){",
    # COMANDOS + tela de baixo ensinam com botao atual
    '"SUPER (70): baixo,frente x2 + %s · 5 golpes no chão"',  # 0.67.0
    '"Vida até 25%: SDM +35% · cancela soco/chute que acertou"',
    '"SUPER 70 %s: baixo,frente x2+%s"',
    '"%s PRONTO! baixo,frente x2 + %s"',
    # snapshot aditivo +7 no fim, clamp no convidado
    "put8(superCongelada);put8(superTimerAviso);",
    "put8(lut[0].superGolpe);put8(lut[1].superGolpe);",
    "superCongelada=pvpClamp(get8(b,&p),0,SUPER_CONGELADA);",
    "whooshEdge[superDono]=0; /* som do super manda */",
):
    assert trecho in main, trecho
# snapshot: campo do super DEPOIS do skid (aditivo no fim)
assert main.index("put8(lut[0].skidTimer)") < \
    main.index("put8(superCongelada)")
assert main.index("lut[0].skidTimer=pvpClamp") < \
    main.index("superCongelada=pvpClamp")
# Assombrado nao alterna no super (sem alternarAssombrado
# dentro de iniciarSuper)
ini = main.index("static int iniciarSuper(int idx){")
fim = main.index("static void alimentarSequenciaSuper")
assert "alternarAssombrado" not in main[ini:fim]
# sem bola roxa/raposa no super: aura e elipse larga
assert "bola" not in main[ini:fim].lower()
for trecho in ("SOM_SUPER,", "superSom=fecharRender(&r);",
               "tipo==SOM_TONTURA||tipo==SOM_SUPER||",
               "else if(tipo==SOM_SUPER){s=&superSom;"):
    assert trecho in audio_h + audio_c, trecho
# SOM_SUPER anexado no fim do enum (valores antigos intactos)
assert audio_h.index("SOM_TONTURA,") < audio_h.index("SOM_SUPER,")
assert "0.62.0" in readme and "SUPER" in readme
# nomes antigos fora do SUPER_NOME/COMANDOS (o historico
# 0.62.0 no cabecalho pode citar o nome da epoca)
bloco_nome = main[main.index("SUPER_NOME[N_LUTADORES]"):]
bloco_nome = bloco_nome[:bloco_nome.index("SUPER_DANO")]
for antigo in ("Terremoto Death Metal", "Redemoinho Samambaia",
               "Beat do Pato Supremo", "Técnica Suprema do Judô",
               "Sumiço Dramático Final", "Garras do Eclipse"):
    assert antigo not in bloco_nome, antigo
print("fonte: comando/custo/congelada/SDM/cancel/CPU/HUD/"
      "comandos/baixo/snapshot aditivo/som conferidos")

with zipfile.ZipFile(BASE / "gfx.zip") as z:
    assert len(z.namelist()) == 1343, len(z.namelist())
    assert z.testzip() is None
rsf = (BASE / "RealFighters3DS.rsf").read_text()
assert "SystemMode: 64MB" in rsf
print("versao 0.62.0, gfx.zip 1343 integro, SystemMode 64MB")
print("test_super: OK")
