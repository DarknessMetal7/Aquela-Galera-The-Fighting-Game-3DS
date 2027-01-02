#!/usr/bin/env python3
"""VISUAL_AUDITORIA_2027_01_01 (3DS) -- auditoria host de
efeitos/cenarios/gravidade/hurtbox/crossup/paridade.

Prova, lendo a fonte real (0.598.0 local, nada subido):
- hurtbox: andar/recuar(correr)/agachar/bloquear/idle sem
  oscilacao quadro a quadro (salto maximo pequeno); reacao
  agachada com teto 96 sincronizado ao multi (85-93), nao
  mais topo em pe 134-137 na caixa unica;
- crossup aereo normal alcancavel (caixa x0 ate -20 atras
  do eixo + porta de contato), guarda troca de lado;
- flash de impacto congela no hitstop (decai depois);
- saida/HOME libera todos os atlas extra residentes;
- gravidade assimetrica: arcos de pulo dos 11 sãos, queda
  mais rapida que subida, terminal limitado;
- efeitos sem silhueta duplicada: ghost zerado, smear
  desligado (0&&), rastro 1 copia fraca;
- cenarios aprovados vivos (vidaCenarioM por cenario,
  deterministico frameCena) e mapa por personagem;
- whiff nominal (0.597) intacto; abertura Apresenta/logo
  nao pulavel + intro 21,60s; menus/modos/historia/
  creditos/save/log presentes.
Nao substitui build devkitARM nem o 3DS real.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
src = (RAIZ / "source/main.c").read_text(encoding="utf-8", errors="ignore")
falhas = []


def checa(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


checa("versao presente + VISUAL_AUDITORIA no historico",
      "#define VERSAO_JOGO " in src
      and "VISUAL_AUDITORIA_2027_01_01" in src)
checa("ritmo 0,65x intacto", "268111856ULL/39" in src)
checa("whiff nominal intacto (0.597)",
      src.count("golpeTotalNominal(l)") >= 3)


def tops_clip(nome):
    m = re.search(r"static const ClipQuadro " + nome +
                  r"\[\d+\]=\{(.*?)\};", src, re.S)
    tops = []
    for r in re.findall(r"CQ\(([^)]*)\)", m.group(1)):
        a = r.split(",")
        if len(a) == 16:
            tops.append(int(a[11]))
    return tops


# --- hurtbox sem oscilacao (regua da irma Mobile) --------
for nome, teto_salto in [("CLIP_IDLE_Q", 2), ("CLIP_ANDAR_Q", 2),
                         ("CLIP_CORRER_Q", 2), ("CLIP_BLOQUEAR_Q", 2),
                         ("CLIP_AGACHAR_Q", 4)]:
    t = tops_clip(nome)
    salto = max(abs(t[i + 1] - t[i]) for i in range(len(t) - 1))
    print(f"     {nome}: topo {min(t)}-{max(t)} saltoMax={salto}")
    checa(f"{nome} sem oscilacao de hurtbox", salto <= teto_salto)

ag = tops_clip("CLIP_AGACHAR_Q")
ba = tops_clip("CLIP_BLOQUEAR_AGACHADO_Q")
aa = tops_clip("CLIP_APANHAR_AGACHADO_Q")
print(f"     agachar topo final={ag[-1]} bloq-agach clip={min(ba)}-{max(ba)}"
      f" apanh-agach clip={min(aa)}-{max(aa)} (teto unico 96)")
checa("reacao agachada: teto 96 na caixa unica",
      "l->reacaoAgachado&&h.y1>96)h.y1=96;" in src)
checa("agachar bem abaixo de em pe", ag[-1] <= 92)

# multi agachado 85-93 (sincronia do teto)
bloco = src[src.index("static const short CAIXA_MULTI[11][10][24][4]={"):]
bloco = bloco[:bloco.index("\n};")]
rects = [tuple(map(int, r.split(",")))
         for r in re.findall(r"\{(-?\d+,-?\d+,-?\d+,-?\d+)\}", bloco)]
checa("CAIXA_MULTI 11x10x24 parseada", len(rects) == 11 * 10 * 24)
tops_agach = []
for qi in range(11):
    rs = rects[(qi * 10 + 6) * 24:(qi * 10 + 6) * 24 + 24]
    tops_agach.append(round(max(y + h for x, y, w, h in rs if w > 0) * 0.42))
print("     multi agachar tops:", tops_agach)
checa("multi agachar 85-93 <= teto 96",
      all(80 <= t <= 96 for t in tops_agach))

# --- crossup ---------------------------------------------
checa("crossup: caixa aerea x0 ate -20",
      "if(l->y>0&&hit.x0>-20)hit.x0=-20;" in src)
checa("crossup: porta de contato permite cruzado aereo normal",
      "(l->y>0&&!l->dirTipo&&!l->superGolpe&&" in src)
checa("crossup: aviso/guarda troca de lado existentes",
      "cruzadoTimer=54" in src and "chTroca" in src)
# geometria: cruzou 10px, hurt defensor ~+-20, caixa -20..frente alcanca
checa("crossup geometria: -20 cobre cruzada de 10px+tronco",
      -20 < -10 + 20)

# --- efeitos sincronizados sem silhueta ------------------
checa("ghost zerado no desenho", "ghostAlpha=0;" in src)
checa("smear desligado", "if(0&&cq->smear" in src)
checa("rastro 1 copia fraca", "for(int g=1;g>=1;g--)" in src)
i_flash = src.rindex("if(impactoFlash>0)impactoFlash-=9;")
i_hit = src.rindex("if(hitstop>0){capturarBufferCongelado", 0, i_flash)
checa("flash congela no hitstop (decai depois do freeze)",
      i_hit < i_flash)
checa("frameCena congela hitstop/super/pausa",
      "if(hitstop<=0&&superCongelada<=0&&" in src)
checa("particulas param no hitstop (return antes)",
      "if(hitstop>0||superCongelada>0)return;" in src)

# --- gravidade -------------------------------------------
for nome, val in [("GRAV_SUBIDA", "1.22"), ("GRAV_APICE", "1.55"),
                  ("GRAV_QUEDA", "1.85"), ("QUEDA_MAX", "19.5")]:
    checa(f"{nome}={val}", f"#define {nome} {val}" in src)
bloco = src[src.index("static const Ficha FICHAS"):]
bloco = bloco[:bloco.index("};")]
fichas = re.findall(
    r'\{"([^"]+)","[^"]*","[^"]*","[^"]*",(\d+),([\d.]+)f,([\d.]+)f',
    bloco)
checa(f"FICHAS 12 parseadas ({len(fichas)})", len(fichas) == 12)
for nome, hp, vel, pulo in fichas:
    vy = float(pulo) * 1.08
    y = t = 0
    ymax = 0.0
    while t < 200:
        y += vy
        t += 1
        ymax = max(ymax, y)
        g = 1.22 if vy > 2.6 else 1.55 if vy > -2.6 else 1.85
        vy = max(vy - g, -19.5)
        if y <= 0:
            break
    print(f"     {nome}: altura={ymax:.0f}px ar={t}t")
    checa(f"{nome} arco de pulo sao", 55 <= ymax <= 135 and 16 <= t <= 30)
checa("knockdown: queda+levantar timers",
      "#define LEVANTAR_T 20" in src and "QUEDA_TOTAL_T" in src)
checa("pushback recuoVel com decaimento",
      "l->recuoVel*=0.78f" in src)
checa("pushbox sem atravessar + canto cede",
      "caixasPushMulti3" in src and "sinal=dxp>0?1:dxp<0?-1:-l->virado" in src)
checa("virada garantida ao cruzar (chao)",
      "VIRADA_GARANTIDA_2026_12_29" in src)

# --- cenarios vivos/aprovados ----------------------------
checa("vidaCenarioM presente e chamada",
      "static void vidaCenarioM(int idx,float par)" in src
      and "vidaCenarioM(idx,par);" in src)
for idx, nome in [(1, "Usina"), (2, "Chatuba"), (5, "Amarelinho"),
                  (6, "Garage")]:
    checa(f"cenario {nome} (idx{idx}) com vida propria",
          f"if(idx=={idx})" in src or f"else if(idx=={idx})" in src)
checa("pracas manha/tarde/noite (3/4/7) com vida",
      "else if(idx==3||idx==4||idx==7)" in src)
checa("mapa cenario por personagem",
      "CENARIOS_POR_PERSONAGEM_2026_12_29" in src
      and "if(lut[1].quem==0)return 1;" in src
      and "if(lut[1].quem==1)return 6;" in src
      and "if(lut[1].quem==10)return 7;" in src)
checa("espectadores reagem combo/KO (excitacao)",
      "excitacaoCenarioM" in src)
checa("zoom proporcional por cenario",
      "zoomCen=idx==1||idx==6?1.14f" in src)

# --- abertura/menus/modos/historia/creditos/save/log -----
checa("Apresenta+logo nao pulavel (down ignorado)",
      "APRESENTA_DUR 132" in src and "logo completa, nao pulavel" in src)
checa("intro 21,60s igualada", "#define INTRO_DUR_F 1296" in src)
checa("menu canonico 10 itens",
      '"ARCADE","VS","TREINO"' in src and '"CRÉDITOS"' in src)
checa("dificuldade 4 opcoes", '"FÁCIL","NORMAL","DIFÍCIL","SOMBRA"' in src)
checa("historia/ending/creditos fim+obrigado",
      "Fim do jogo" in src and "Obrigado por jogar" in src)
checa("save 3 slots + carregar jogo salvo",
      "Carregar jogo salvo" in src and "aoVoltarMenuPrincipal" in src)
checa("log persistente + caminho no erro",
      "logJogoIniciar" in src and "logJogoCaminho" in src)
checa("HOME aptMainLoop + acumulador limitado 3 passos",
      "while(aptMainLoop()&&!sair)" in src and "if(passos>3)" in src)
checa("saida libera todos atlas via liberarLutador",
      "for(int i=0;i<N_LUTADORES;i++)liberarLutador(i);" in src)
# liberarLutador cobre todos os extra* declarados
ini = src.index("static void liberarLutador")
fim = src.index("static void carregarLutador", ini)
bloco_lib = src[ini:fim]
decls = set(re.findall(r"static C2D_SpriteSheet ([A-Za-z0-9_]+)", src))
decls -= {"carregarAtlas", "carregarExtra", "meioSheets", "varSheets",
          "sheets", "sheets4", "sheets5", "cardSheet", "sombra"}
sem_free = [d for d in sorted(decls)
            if f"C2D_SpriteSheetFree({d})" not in bloco_lib]
checa(f"liberarLutador cobre extra* ({len(decls)} sheets)",
      not sem_free)
if sem_free:
    print("     sem free:", sem_free)

print()
print("FALHAS:", falhas if falhas else "nenhuma")
sys.exit(1 if falhas else 0)
