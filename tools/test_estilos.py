#!/usr/bin/env python3
"""Conferencia 0.24.1 nas tabelas reais do main.c: totais
proprios p/ o convidado derivar o visual do snapshot,
Punho Sismico do Batuta (projetil medio, custo/cancel/
CPU), armadura na Prensa/Agarrao (metade, agarrao/
varrida quebram), agarrao indefensavel, critico/tropeco
do Piu, sumico do Alex e ausencia do nome antigo da
onda e de erro/lag nos textos de jogo."""
import pathlib, re

BASE = pathlib.Path(__file__).resolve().parent.parent
s = (BASE / "source/main.c").read_text()
a = (BASE / "source/audio.c").read_text()

# FRAMES[quem][mov] startup/active/recovery
bloco = s[s.index("static const FrameData FRAMES"):s.index("/* 0.23.0 GARRAS")]
linhas = [l for l in bloco.splitlines() if "{{" in l or l.strip().startswith("{")]
nums = [tuple(map(int, m)) for m in
        re.findall(r"\{(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)\}", bloco)]
assert len(nums) == 72, len(nums)
F = [nums[i*6:(i+1)*6] for i in range(6)]  # soco chute esp unico frente tras
tot = lambda q, m: sum(F[q][m][:3])
# Alex sumico: frente 24/8 e unico 22/6 unicos entre pose especial
assert (tot(5, 4), F[5][4][0]) == (24, 8)
assert (tot(5, 3), F[5][3][0]) == (22, 6)
assert tot(5, 2) == 25 and tot(5, 5) == 13
# Nuscas giro/chute giratorio/agarrao
assert (tot(2, 2), F[2][2][1]) == (28, 8)   # giro ativo longo
assert (tot(2, 4), F[2][4][0]) == (22, 6)
assert tot(2, 3) == 25
# Batuta/Mushi/Piu
assert tot(1, 2) == 32 and tot(1, 4) == 24 and tot(1, 3) == 26
# 0.24.1 Punho Sismico: esp 11/1/20 (ativo 1 = onda sai),
# hitstun/blockstun/push 20/13/16, velProj 5.4, dano 18
assert F[1][2] == (11, 1, 20, 20, 13, 16), F[1][2]
assert "8,13,18,5.4f" in s  # ficha: dSoco/dChute/dEsp/velProj
assert int(18 * 1.6) == 28  # Baixo+X forte (50): dano x1.6
# combo: cancelar no 1o frame ativo, onda sai 11f depois e
# viaja ~24px a 5.4 (~5f); hitstun do soco 17 / chute 20
assert 11 + 5 <= 17 and 11 + 5 <= 20
# cancel so no acerto (podeCancelar exige atkConectou fora
# da garra) e CPU Batuta cancela pro X neutro
assert "if(!l->atkConectou)return 0;" in s
# 0.99.0: cancelamento dele emenda Punho (X neutro),
# Prensa (frente+X) ou Agarrao (unico) de perto
assert "else{esp=1;esq=dir=0;}" in s
assert "sorteioCancel<30" in s
# CPU usa a onda de longe, no grupo dos projeteis
assert "(l->quem==1&&" in s  # 0.121.0 treva do Darkness separada com guardas
assert "(l->quem==0&&dist>90&&dist<240&&" in s
# placas de armadura so Prensa (24) e Agarrao (26), nao no X
assert "(l->atkTotal==24||l->atkTotal==26)" in s
# nome exato na tela/comandos/tela inferior
assert s.count("Punho Sísmico") >= 2 and "PUNHO SÍSMICO" in s
assert tot(4, 2) == 33 and tot(4, 3) == 30 and tot(4, 4) == 24
assert tot(3, 4) == 17

# armadura: metade do dano, sem interromper; quebra em
# agarrao (altura 3), pesado (tipo 3) e varrida
def armadura(dano, altura, tipo, varrida=False):
    if altura == 3 or tipo == 3 or varrida:
        return None
    return max(1, dano // 2)
assert armadura(12, 0, 2) == 6 and armadura(5, 0, 0) == 2
assert armadura(20, 3, 3) is None and armadura(11, 1, 1, True) is None
assert "l->armaduraTimer>0&&altura!=3&&tipo<3" in s
# agarrao nao defende
assert "def=altura!=3&&tras" in s and "def=altura!=3&&l->iaAcao==2" in s
# Piu critico 12% e tropeco 25%
assert s.count("rand()%100<12") == 2  # corpo a corpo + nota
assert "if(rand()%4==0){l->tropeco=1" in s
assert 9 * 3 // 2 + 1 == 14    # critico do pandeiro normal (0.49.0: 9)
# Alex reaparece atras: x = rival.x - rival.virado*42
assert "l->x=o->x-o->virado*42" in s
# Nuscas giro destroi projetil; Mushi tremor baixo
assert "alvo->quem==2&&alvo->atkTimer>0&&alvo->dirTipo==3" in s
assert "proj[idx].altura=(l->quem==4||l->quem==8)?1:0" in s
# sem nome antigo da onda/erro/lag/computador nos textos
for proibido in ["onda de" + "ath metal", "Punho Potente",
                 "janela de erro",
                 "Lag: carregando", "Teclado Voador", "CARREGANDO...",
                 "OVERCLOCK!", '"Computador"', "Escudo/Overclock"]:
    assert proibido not in s, proibido
for proibido in ["beepPC(&r", "carregandoPC(&r", "zapEletrico(&r"]:
    assert proibido not in a, proibido
assert '#define VERSAO_JOGO "0.162.0"' in s
assert "SystemMode: 64MB" in (BASE / "RealFighters3DS.rsf").read_text()
# 0.24.3 TODOS na escala do Darkness: ficha 1.02 pra os 7
# (Batuta/Mushi 1.06, Alex 1.04, Nuscas/Piu 1.00 sairam);
# altura de luta unica 353,85px virtuais
def altura_luta(esc):
    return 350.0 * (1.0 + (esc - 1.0) * 0.55)
assert round(altura_luta(1.02), 2) == 353.85
for trecho in ["14.4f,1.02f", "11.3f,1.02f", "13.6f,1.02f",
               "15.6f,1.02f", "12.5f,1.02f", "13.8f,1.02f",
               "13.5f,1.02f"]:
    assert trecho in s, trecho
for velha in ["11.3f,1.06f", "13.6f,1.0f", "15.6f,1.00f",
              "12.5f,1.06f", "13.8f,1.04f"]:
    assert velha not in s, velha
# proporcao no sprite: sem desconto x0.88 do Batuta no codigo
assert "escX*=0.88f" not in s
# Alex original de bandana (0.24.7) + Darkness arranhao
assert "Bandana Azul" in s  # skin unica, visual original
assert "Mafioso" not in s and "Paleto e Chapeu" not in s
assert "Darkness Garra x3" in s
# sombra do Piu sem desconto; caixas do clip compartilhado
assert "quem==3?0.86f" not in s
# rastro afilado no golpe e no giro (sem arco grosso ali);
# arcoM segue so guarda/judo/projetil/idle do Mushi
assert s.count("rastroTrajetoriaM(") == 7  # 1 def + 2 giro + 4 golpe
giro = s[s.index("rastros verdes afilados"):s.index("arco dourado do agarrao")]
assert "arcoM(" not in giro and giro.count("rastroTrajetoriaM(") == 2
golpe = s[s.index("rastro afilado do golpe"):s.index("especial carregando")]
assert "arcoM(" not in golpe and golpe.count("rastroTrajetoriaM(") == 4
print("test_estilos: OK (totais, Punho Sismico, armadura, agarrao, critico, sumico, todos 1.02, rastro afilado, sem nome antigo/erro)")
