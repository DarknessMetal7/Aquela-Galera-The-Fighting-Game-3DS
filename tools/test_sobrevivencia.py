#!/usr/bin/env python3
"""Teste focado 0.71.0 MODO SOBREVIVENCIA: ondas sem
fim 1 VS 1 sobre o VS CPU (flag), ciclo de 7 (5
amigos + Darkness penultimo + Assombrado), 1 round
por onda, vida/energia carregadas com cura, escala
de vida do oponente, pontos proprios e recorde em
arquivo proprio RFSV1.

Espelha as formulas do main.c, simula corridas e o
formato do save, e confere na fonte todos os
caminhos: menu 9 itens, selecao (onda fixa, X nao
troca, B menu), iniciarLuta, fim de round/luta,
pausa (reiniciar onda sem farm, sair registrando),
HUD/VS/intro/fim, tela de baixo, COMANDOS,
PONTUACOES, replay por onda, flags que nao vazam
(attract/replay/treino/formato) e intocaveis."""
import random
import zipfile
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
main = (BASE / "source/main.c").read_text()
readme = (BASE / "README.md").read_text()
rsf = (BASE / "RealFighters3DS.rsf").read_text()
falhas = []
total = 0

def chk(nome, cond):
    global total
    total += 1
    if not cond:
        falhas.append(nome)
        print("FALHA", nome)

# --- espelho das formulas do main.c ---
def ciclo(onda):
    return 0 if onda < 1 else (onda - 1) // 7

def hp_pct(onda):
    pct = 100 + 10 * ciclo(onda)
    if pct > 160:
        pct = 160
    if onda % 7 == 0:
        pct = pct * 130 // 100
    return pct

def cura_pct(onda_vencida):
    pct = 30 - 5 * ciclo(onda_vencida)
    if pct < 15:
        pct = 15
    if onda_vencida % 7 == 0:
        pct += 10
    return pct

def bonus_onda(onda):
    return 250 * onda + (1000 if onda % 7 == 0 else 0)

def ordem(sel, rng):
    o = [i for i in range(1, 6) if i != sel]
    if len(o) < 5:
        o.append(sel)  # espelho do amigo
    rng.shuffle(o)
    return o

def oponente(onda, o):
    pos = (onda - 1) % 7
    if pos < 5:
        return o[pos]
    return 0 if pos == 5 else 6

# --- ciclo: composicao pra todo lutador, 200 embaralhos ---
for sel in range(7):
    for semente in range(200):
        rng = random.Random(sel * 1000 + semente)
        o = ordem(sel, rng)
        ondas = [oponente(w, o) for w in range(1, 8)]
        chk(f"ciclo sel{sel} s{semente} 5 amigos sem repetir",
            len(set(ondas[:5])) == 5 and
            all(1 <= x <= 5 for x in ondas[:5]))
        chk(f"ciclo sel{sel} s{semente} Darkness penultimo",
            ondas[5] == 0)
        chk(f"ciclo sel{sel} s{semente} Assombrado fecha",
            ondas[6] == 6)
        if sel == 0 or sel == 6:
            chk(f"ciclo sel{sel} s{semente} 5 amigos todos",
                set(ondas[:5]) == {1, 2, 3, 4, 5})
        else:
            chk(f"ciclo sel{sel} s{semente} espelho 1x",
                ondas[:5].count(sel) == 1)
# ciclos seguintes repetem o padrao (onda 8 = novo ciclo)
o = ordem(0, random.Random(7))
for w in range(1, 71):
    pos = (w - 1) % 7
    chk(f"onda {w} posicao do ciclo",
        (oponente(w, o) == 0) == (pos == 5) and
        (oponente(w, o) == 6) == (pos == 6))

# --- escala de vida do oponente ---
esperado = {1: 100, 6: 100, 7: 130, 8: 110, 13: 110,
            14: 143, 21: 156, 28: 169, 35: 182,
            42: 195, 43: 160, 49: 208, 70: 208,
            700: 208}
for onda, pct in esperado.items():
    chk(f"hp_pct onda {onda} = {pct}", hp_pct(onda) == pct)
chk("hp_pct nunca passa de 208",
    all(hp_pct(w) <= 208 for w in range(1, 2000)))
chk("hp_pct nao diminui entre ciclos (mesma posicao)",
    all(hp_pct(w + 7) >= hp_pct(w) for w in range(1, 500)))
# vida real: ficha x pct (Batuta 130, Piu 95, Darkness 100)
chk("Batuta onda 8 = 143", 130 * hp_pct(8) // 100 == 143)
chk("Piu onda 7 (estilo) = 123", 95 * hp_pct(7) // 100 == 123)
chk("Darkness onda 13 = 110", 100 * hp_pct(13) // 100 == 110)
chk("teto: Batuta onda 49 = 270 < 300 do snapshot",
    130 * hp_pct(49) // 100 == 270)

# --- cura ao vencer ---
esperado_cura = {1: 30, 6: 30, 7: 40, 8: 25, 14: 35,
                 15: 20, 21: 30, 22: 15, 28: 25,
                 35: 25, 700: 25}
for onda, pct in esperado_cura.items():
    chk(f"cura onda {onda} = {pct}%", cura_pct(onda) == pct)
chk("cura sempre entre 15 e 40",
    all(15 <= cura_pct(w) <= 40 for w in range(1, 2000)))

# --- bonus de onda ---
chk("bonus onda 1 = 250", bonus_onda(1) == 250)
chk("bonus onda 6 = 1500", bonus_onda(6) == 1500)
chk("bonus onda 7 = 2750", bonus_onda(7) == 2750)
chk("bonus onda 14 = 4500", bonus_onda(14) == 4500)

# --- simulacao de corrida: vida carrega + cura com teto ---
def corrida(hp_max, hp_final_onda):
    """hp_final_onda: vida ao fim de cada onda vencida.
    Devolve a vida no inicio da proxima onda."""
    inicios = []
    hp = hp_max
    for i, fim in enumerate(hp_final_onda, start=1):
        inicios.append(hp)
        hp = min(hp_max, fim + hp_max * cura_pct(i) // 100)
    inicios.append(hp)
    return inicios

# Darkness 100: vence a 1 com 40 -> 70; a 2 com 10 -> 40;
# perfeito na 3 (100) -> teto 100 (cura nao passa do max)
chk("corrida Darkness cura e teto",
    corrida(100, [40, 10, 100]) == [100, 70, 40, 100])
# Batuta 130: vence a 7 (Assombrado) com 13 -> +40% = 65
inicios = corrida(130, [130] * 6 + [13])
chk("corrida Batuta cura do Assombrado",
    inicios[-1] == 13 + 130 * 40 // 100)
# energia carregada: minimo 30, teto 100
def energia_carregada(e):
    return 30 if e < 30 else 100 if e > 100 else e
chk("energia 0 -> 30", energia_carregada(0) == 30)
chk("energia 55 -> 55", energia_carregada(55) == 55)
chk("energia 100 -> 100", energia_carregada(100) == 100)

# --- recorde: ondas mandam, pontos desempatam, 1x ---
def registrar(rec, vencidas, pontos, registrado):
    if registrado:
        return rec, registrado, False
    registrado = True
    if vencidas > rec[0] or (vencidas == rec[0]
                             and pontos > rec[1]):
        return (vencidas, pontos), registrado, True
    return rec, registrado, False

rec, reg, novo = registrar((0, 0), 3, 9000, False)
chk("recorde novo 3 ondas", rec == (3, 9000) and novo)
rec2, reg, novo = registrar(rec, 9, 99999, reg)
chk("registrar 1x por corrida", rec2 == (3, 9000)
    and not novo)
rec, _, novo = registrar((3, 9000), 3, 9500, False)
chk("empate de ondas: pontos desempatam",
    rec == (3, 9500) and novo)
rec, _, novo = registrar((3, 9500), 2, 99999, False)
chk("menos ondas nao passa mesmo com pontos",
    rec == (3, 9500) and not novo)
rec, _, novo = registrar((3, 9500), 4, 100, False)
chk("mais ondas passa mesmo com poucos pontos",
    rec == (4, 100) and novo)

# --- formato RFSV1: checksum FNV igual ao saveChecksum ---
def checksum(txt):
    h = 2166136261
    for b in txt.encode():
        h ^= b
        h = (h * 16777619) & 0xFFFFFFFF
    return h

def montar(quem, ondas, pontos):
    corpo = f"RFSV1\nRECORDE {quem} {ondas} {pontos}\n"
    return corpo + f"CHK {checksum(corpo):08x}\n"

def ler(txt):
    if not txt.startswith("RFSV1\n"):
        return None
    linhas = txt.split("\n")
    if len(linhas) != 4 or linhas[3] != "":
        return None
    partes = linhas[1].split(" ")
    if len(partes) != 4 or partes[0] != "RECORDE":
        return None
    q, o, pt = (int(x) for x in partes[1:])
    if not (0 <= q < 7 and 0 <= o <= 9999
            and 0 <= pt <= 9999999):
        return None
    corpo = txt[:txt.index("CHK ")]
    if linhas[2] != f"CHK {checksum(corpo):08x}":
        return None
    return q, o, pt

chk("RFSV1 ida e volta", ler(montar(0, 12, 345678))
    == (0, 12, 345678))
chk("RFSV1 Assombrado/zero", ler(montar(6, 0, 0))
    == (6, 0, 0))
bom = montar(4, 7, 21000)
chk("RFSV1 checksum adulterado recusa",
    ler(bom.replace("21000", "99999")) is None)
chk("RFSV1 lixo no fim recusa", ler(bom + "lixo") is None)
chk("RFSV1 quem fora de faixa recusa",
    ler(montar(7, 1, 1)) is None)
chk("RFSV1 ondas fora de faixa recusa",
    ler(montar(0, 10000, 1)) is None)
chk("RFSV1 magic errado recusa",
    ler(bom.replace("RFSV1", "RFPT3")) is None)
chk("RFSV1 arquivo curto cabe no buffer de 256",
    len(montar(6, 9999, 9999999)) < 256)

# --- asserts na fonte: nucleo e formulas ---
for trecho in [
    '#define VERSAO_JOGO "0.162.0"',
    "static int sobrevivenciaAtivo=0,ondaAtual=1,ondasVencidas=0;",
    "static void prepararSobrevivencia(void){",
    "if(k<10)sobrevivenciaOrdem[k++]=selJogador; /* espelho */",
    "return pos==10?IDX_DARKNESS:IDX_ASSOMBRADO;}",
    "int pct=100+10*sobrevivenciaCiclo(onda);",
    "if(pct>160)pct=160;",
    "if(onda%12==0)pct=pct*130/100;",
    "int pct=30-5*sobrevivenciaCiclo(ondaVencida);",
    "if(pct<15)pct=15;",
    "if(ondaVencida%12==0)pct+=10;",
    "return 250*onda+(onda%12==0?1000:0);}",
    '#define SOBREV_ARQ "sdmc:/real-fighters-sobrevivencia.txt"',
    'if(!lerMagic(&p,tudo,"RFSV1"))return 0;',
    "if(q<0||q>=N_SELECAO||o<0||o>9999||pt<0||pt>9999999)",
    "static void registrarSobrevivencia(void){",
    "if(sobrevivenciaRegistrado||!sobrevivenciaAtivo)return;",
    "carregarSobrevivencia(); /* 0.71.0 recorde (RFSV1) */",
]:
    chk(f"fonte: {trecho[:52]}", trecho in main)

# --- pontos proprios sem vazar pro Arcade ---
chk("somarPontos sobrevivencia",
    "if(sobrevivenciaAtivo)sobrevivenciaPontos+=n;" in main)
chk("somarPontos arcade intacto",
    "else if(modo==MODO_ARCADE)pontosArcade+=n;}" in main)

# --- iniciarLuta: oponente, escala, carga, foto da onda ---
for trecho in [
    "else if(sobrevivenciaAtivo){ /* 0.71.0 onda atual */",
    "definirLutador(1,sobrevivenciaOponente(),0);",
    "sobrevivenciaHpPct(ondaAtual)/100;}",
    "lut[0].energia=sobrevivenciaEnergiaGuardada;",
    "sobrevivenciaAtivo?ondaAtual:1;pausado=0;",
    "sobrevivenciaPontosOndaInicio=sobrevivenciaPontos;",
    "sobrevivenciaHpOndaInicio=lut[0].hp;",
    "sobrevivenciaEnergiaOndaInicio=lut[0].energia;}",
    # vida maxima por override (snapshot sem campo novo)
    "static int hpMaxLut(int idx){return assombradoHpMax[idx]>0?",
]:
    chk(f"luta: {trecho[:52]}", trecho in main)
# chefao do Arcade intacto (x1,6 + flag propria)
chk("chefao arcade x1.6 intacto",
    main.count("FICHAS[lut[1].quem].hpMax*8/5") == 2)
chk("sobrevivencia nao liga chefaoAtivo",
    "sobrevivenciaAtivo){ /* 0.71.0 onda atual */\n"
    "   definirLutador(1,sobrevivenciaOponente(),0);"
    in main and "chefaoAtivo=1;definirLutador(1,"
    "sobrevivenciaOponente" not in main)

# --- fluxo: avancar, encerrar, pausa, fim da luta ---
for trecho in [
    "static void avancarOndaSobrevivencia(void){",
    "sobrevivenciaPontos+=sobrevivenciaBonusOnda(ondaAtual);",
    "int hp=lut[0].hp+mx*sobrevivenciaCuraPct(ondaAtual)/100;",
    "if(replayGravando){replaySalvarArquivo();",
    "if((ondaAtual-1)%7==0)prepararSobrevivencia();",
    "static void iniciarSobrevivencia(int reembaralhar){",
    "if(reembaralhar||sobrevivenciaOrdemSel!=selJogador)",
    "if(vencedorRound==0)avancarOndaSobrevivencia();",
    "else{registrarSobrevivencia(); /* derrota/empate */",
    "if(sobrevivenciaAtivo){iniciarSobrevivencia(1);",
    "sobrevivenciaPontos=sobrevivenciaPontosOndaInicio;",
    "sobrevivenciaHpGuardado=sobrevivenciaHpOndaInicio;",
    'sobrevivenciaAtivo?"REINICIAR ONDA":"REINICIAR LUTA"',
]:
    chk(f"fluxo: {trecho[:52]}", trecho in main)
chk("sair da pausa registra e limpa flag",
    main.count("registrarSobrevivencia();\n"
               "     sobrevivenciaAtivo=0;}") == 1)
chk("B do fim registra e limpa flag",
    main.count("registrarSobrevivencia();\n"
               "    sobrevivenciaAtivo=0;}") == 1)

# --- menu 9 itens e indices novos ---
for trecho in [
    'const char*itens[9]={"ARCADE","VS","SOBREVIVÊNCIA",',
    "for(int i=0;i<9;i++){float y=198+i*35;int sel=i==menuSel;",
    "menuSel=(menuSel+8)%9",
    "menuSel=(menuSel+1)%9",
    "else if(menuSel==2){ /* 0.71.0 SOBREVIVENCIA */",
    "else if(menuSel==3||menuSel==4){",
    "desafiosAtivo=menuSel==4;desafioEntrando=desafiosAtivo;",
    "else if(menuSel==5){ /* 0.76.0 BIBLIOTECA DE REPLAYS */",
    "else if(menuSel==6){pontosAuto=0;pontosNovoIdx=-1;",
    "tela=menuSel==7?TELA_OPCOES:TELA_CREDITOS;}}",
    "else{menuSel=5;tela=TELA_MENU;}} /* 0.71.0 */",
    '"recorde: %d ondas",sobrevivenciaRecordeOndas);',
    '"ondas sem fim · cura ao vencer");',
]:
    chk(f"menu: {trecho[:52]}", trecho in main)
# ultima placa termina antes da versao (532)
chk("menu 9 placas cabem (478+31=509 < 532)",
    198 + 8 * 35 + 31 == 509 and 509 < 532)

# --- selecao: onda fixa ---
for trecho in [
    "sobrevivenciaAtivo?sobrevivenciaOponente():",
    '"MODO SOBREVIVÊNCIA");',
    'sobrevivenciaAtivo?"ONDA 1":"OPONENTE"',
    'sobrevivenciaAtivo?"ONDA FIXA":"X TROCAR"',
    '"Ondas sem fim · 1 round · cura ao vencer · recorde no SD"',
    "if(modo==MODO_ARCADE||sobrevivenciaAtivo)",
    "if(sobrevivenciaAtivo)iniciarSobrevivencia(0);",
    "else if(sobrevivenciaAtivo){sobrevivenciaAtivo=0;",
]:
    chk(f"selecao: {trecho[:52]}", trecho in main)
chk("trocar lutador reembaralha (roleta+setas)",
    main.count("if(sobrevivenciaAtivo)prepararSobrevivencia();")
    == 4)

# --- VS/HUD/intro/fim/baixo/comandos/pontuacoes ---
for trecho in [
    '"ONDA %d · SOMBRA":pos==5?',
    '"SOBREVIVÊNCIA · ONDA %d",',
    '"PONTOS %06d · RECORDE %d ONDAS",',
    '"SOBREVIVÊNCIA · ONDA %d",\n   ondaAtual);',
    "if(!ehTime()&&!sobrevivenciaAtivo)for(int i=0;i<2;i++){",
    '"ONDA %d":ehTime()?"LUTA %d":"ASSALTO %d",',
    '"ONDA %d VENCIDA!",ondaAtual);',
    '"cura +%d%% · próxima onda vem aí",',
    '"FIM DA SOBREVIVÊNCIA",655,112,40,',
    '"caiu na onda %d",ondaAtual);',
    '"ondas vencidas: %d",',
    'sobrevivenciaAtivo?"DE NOVO (A)":',
    '"Treino grava o boneco · Sobrevivência cura ao vencer",',
    '"SOBREVIVÊNCIA: %d ONDAS · %06d",',  # 0.146.0 + ZERADAS,
    '"Sobrevivência onda %d · cura +%d%% ao vencer · recorde %d",',
    '"onda %d · vencidas %d · pontos %06d · recorde %d",',
]:
    chk(f"tela: {trecho[:52]}", trecho in main)

# --- flags nao vazam ---
chk("attract limpa flag",
    "sobrevivenciaAtivo=0; /* 0.71.0 demo nao e corrida */"
    in main)
chk("replay limpa flag",
    "sobrevivenciaAtivo=0; /* 0.71.0 playback e VS CPU */"
    in main)
chk("formato limpa flag",
    "desafiosAtivo=0;sobrevivenciaAtivo=0; /* flags nao vazam */"
    in main)
chk("treino/desafios limpa flag",
    "modo=MODO_TREINO;tamTime=1;sobrevivenciaAtivo=0;" in main)
chk("replay etapa=onda com teto, total=ciclo",
    "sobrevivenciaAtivo?(ondaAtual>8?8:ondaAtual):arcadeIdx,"
    in main and "sobrevivenciaAtivo?7:arcadeTotal," in main)

# --- intocaveis e orcamento ---
chk("gfx.zip 1343 integro",
    len(zipfile.ZipFile(BASE / "gfx.zip").namelist()) == 1343)
chk("SystemMode 64MB", "SystemMode: 64MB" in rsf)
chk("README 0.71.0", "**0.71.0 (MODO SOBREVIVÊNCIA" in readme)
chk("README renders 281-283", "281–283" in readme
    or "281-283" in readme)
for nome in ["281-sobrevivencia-menu-selecao.png",
             "282-sobrevivencia-onda-hud.png",
             "283-sobrevivencia-fim-recorde.png"]:
    chk(f"render {nome}", (BASE / "renders" / nome).exists())

print(f"\n{total - len(falhas)}/{total} ok")
if falhas:
    raise SystemExit(f"{len(falhas)} falhas: {falhas[:10]}")
print("test_sobrevivencia: OK")
