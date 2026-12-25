#!/usr/bin/env python3
"""MODO DESAFIOS / combo trials (3DS 0.66.0, paridade
Mobile 0.73.0): 5 desafios x 7 lutadores = 35, so
sequencias que o podeCancelar permite; deteccao so em
acerto limpo, 1 passo por instancia, janela do combo,
golpe errado reinicia/recomeca, CD nao conta, BAIXO+
SOCO/GARRA exige agachado, projetil tardio vira
instancia propria; boneco sempre parado, energia/vida
cheias, sem replay/pontos/PvP, progresso em arquivo
proprio RFDS1 atomico (RFPT3 intacto). Simulacao
espelhada + asserts na fonte. Nenhum PNG novo."""
from pathlib import Path
import zipfile
BASE = Path(__file__).resolve().parent.parent
D = (BASE/"source/main.c").read_text()
R = (BASE/"README.md").read_text()
falhas = []
def chk(nome, cond):
    print(("ok  " if cond else "FALHA ")+nome)
    if not cond:
        falhas.append(nome)

chk("versao 0.66.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.66.0", "0.66.0 (MODO DESAFIOS" in R)
chk("menu 9 itens DESAFIOS entre TREINO e REPLAY",
    '"TREINO","DESAFIOS","REPLAYS","PONTUAÇÕES","OPÇÕES",' in D
    and "menuSel=(menuSel+8)%9" in D
    and "menuSel=(menuSel+1)%9" in D)
chk("replay volta pro item 5",
    "menuSel=5;tela=TELA_MENU" in D)
chk("flag sobre o treino",
    "desafiosAtivo=menuSel==4" in D
    and "modo=MODO_TREINO;tamTime=1;sobrevivenciaAtivo=0;\n     desafiosAtivo"
    in D)
chk("flag limpa arcade/vs/replay/attract/sair",
    D.count("desafiosAtivo=0") >= 5)
chk("boneco sempre parado",
    "idx==1&&desafiosAtivo" in D
    and "modo==MODO_TREINO&&!desafiosAtivo&&" in D
    and "!desafiosAtivo&&treinoBoneco==BONECO_PULA" in D)
chk("energia e vida cheias",
    "(treinoEnergiaCheia||desafiosAtivo)" in D
    and "(treinoVidaCheia||desafiosAtivo)" in D)
chk("comeca perto 168/232", "l->x=i==0?168:232" in D)
chk("SELECT reposiciona desafio",
    "if(desafiosAtivo)reposicionarDesafio();" in D)
chk("pausa desafios 7 itens troca/reposiciona",
    "desafiosAtivo?7:" in D
    and '"Próximo desafio"' in D
    and "desafioIdx=(desafioIdx+1)%5" in D)
chk("painel chips+dica", "DESAFIO %d/5" in D
    and "START troca · SELECT reposiciona" in D)
chk("aviso completo 156f",
    "DESAFIO COMPLETO!" in D and "desafioAvisoTimer=156" in D)
chk("deteccao no ramo limpo",
    "if(idx==1)registrarAcertoDesafio(altura);" in D)
chk("CD nao conta", "if(o->empurraoCD)return;" in D)
chk("janela do combo zera",
    "if(desafioProgresso<dd.n)desafioProgresso=0;" in D)
chk("save proprio RFDS1 atomico",
    "real-fighters-desafios.txt" in D
    and '"RFDS1\\nFEITOS %llx\\n"' in D
    and "caminhoSlot(arq,sizeof(arq),\"real-fighters-desafios\"" in D
    and "v>=1ULL<<60" in D)
chk("RFPT3 intacto", '"RFPT3\\n"' in D
    and "desafiosFeitos" not in
    D.split("static void salvarPontos")[1]
     .split("static void registrarPontos")[0]
     .split("desafioDef")[0])
chk("snapshot PvP 201 (0.75.0 esquiva +5)", "#define SNAP_TAM 201" in D)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in
    (BASE/"RealFighters3DS.rsf").read_text())
z = zipfile.ZipFile(BASE/"gfx.zip")
chk("gfx.zip 1343 integro",
    len(z.namelist()) == 1343 and z.testzip() is None)
for n in (266, 267, 268):
    chk("render %d" % n,
        any((BASE/"renders").glob("%d-*.png" % n)))

# --- estrutura espelhada (tipos 1 soco/garra, 2 chute,
# 3 especial X, 7 frente+especial, 10 super) ---
LUT = ["DARKNESS", "BATUTA", "NUSCAS", "PIU",
       "MUSHI", "ALEX", "ASSOMBRADO"]
ESP = {"DARKNESS": "TREVA", "BATUTA": "SÍSMICO",
       "NUSCAS": "GIRO", "PIU": "BEAT",
       "MUSHI": "TREMOR", "ALEX": "SOCÃO",
       "ASSOMBRADO": "ESPECIAL"}
SUPER = ["GARRAS DO ECLIPSE", "ONDA SÍSMICA GIGANTE",
         "GIRO SAMAMBAIA TOTAL", "BEAT FINAL DA TURMA",
         "JUDÔ QUE JOGA LONGE", "CORTE PELAS COSTAS"]
for nome in ESP.values():
    chk("rotulo especial "+nome, '"%s"' % nome in D)
for nome in SUPER:
    chk("super canonico "+nome, nome in D)

def desafios(lut):
    soco = "GARRA" if lut == "DARKNESS" else "SOCO"
    if lut == "DARKNESS":
        ass = ("Garras em sequência",
               [(7, "FRENTE+GARRA", False)]*3)
    elif lut == "ASSOMBRADO":
        ass = ("Estilo copiado",
               [(1, "SOCO", False), (3, "ESPECIAL", False)])
    else:
        ass = ("Avanço da assinatura",
               [(1, soco, False), (7, "FRENTE+X", False)])
    return [
        ("Aquecimento", [(1, soco, False),
                         (2, "CHUTE", False)]),
        ("Cancelamento", [(2, "CHUTE", False),
                          (3, ESP[lut], False)]),
        ("Sequência da turma",
         [(1, "BAIXO+"+soco, True), (1, soco, False),
          (2, "CHUTE", False)]),
        ass,
        ("Golpe de desespero",
         [(1, soco, False), (10, "SUPER", False)]),
    ]

todos = {lut: desafios(lut) for lut in LUT}
chk("35 desafios (5 x 7)",
    sum(len(v) for v in todos.values()) == 35)
chk("Darkness so garra",
    all("SOCO" not in r for _, ps in todos["DARKNESS"]
        for _, r, _ in ps))
chk("builder com os 5 nomes",
    all('"%s"' % n in D for n in
        ["Aquecimento", "Cancelamento",
         "Sequência da turma", "Garras em sequência",
         "Estilo copiado", "Avanço da assinatura",
         "Golpe de desespero"]))

# podeCancelar do 3DS: soco/chute que acertou cancela;
# garra etapa 1/2 que tocou emenda a proxima
def cancela(de, para, lut):
    if de == 1:
        return para in (1, 2, 3, 5, 7, 8, 10)
    if de == 2:
        return para in (1, 2, 3, 5, 7, 8, 10)
    if de == 7 and lut == "DARKNESS":
        return para == 7
    return False

for lut in LUT:
    for nome, passos in todos[lut]:
        chk("%s %s cancelavel" % (lut, nome),
            all(cancela(a[0], b[0], lut)
                for a, b in zip(passos, passos[1:])))
# energia: especial X 0, frente+X 20 (garra 20 no total),
# super 70; comeca com 100 e recarrega sempre
CUSTO = {1: 0, 2: 0, 3: 0, 7: 20, 10: 70}
for lut in LUT:
    for nome, passos in todos[lut]:
        custo = sum(CUSTO[p[0]] for p in passos)
        if lut == "DARKNESS" and nome.startswith("Garras"):
            custo = 20
        chk("%s %s energia<=100" % (lut, nome), custo <= 100)

# --- maquina de deteccao espelhada ---
class Sim:
    def __init__(self, passos):
        self.passos = passos
        self.progresso = 0
        self.instancia = 0
        self.tipo = 0
        self.agachado = False
        self.ultima = -1
        self.completo = False
    def comecou(self, tipo, agachado=False):
        self.instancia += 1
        self.tipo = 0
        self.agachado = agachado
    def acerto(self, tipo, altura=0, cd=False,
               projetil=False):
        if cd:
            return
        if self.tipo != tipo:
            self.instancia += 1
            self.tipo = tipo
            if not projetil:
                self.agachado = False
        if self.instancia == self.ultima:
            return
        self.ultima = self.instancia
        if self.progresso >= len(self.passos):
            return
        ag = self.agachado or (tipo == 1 and altura == 1)
        def casa(p):
            return p[0] == tipo and (not p[2] or ag)
        if casa(self.passos[self.progresso]):
            self.progresso += 1
        elif casa(self.passos[0]):
            self.progresso = 1
        else:
            self.progresso = 0
        if self.progresso >= len(self.passos):
            self.completo = True
    def janela_fechou(self):
        if self.progresso < len(self.passos):
            self.progresso = 0

def joga(lut, idx, golpes):
    sim = Sim(todos[lut][idx][1])
    for tipo, ag, acertos in golpes:
        sim.comecou(tipo, ag)
        for _ in range(acertos):
            sim.acerto(tipo, altura=1 if ag else 0)
    return sim

for lut in LUT:
    for idx, (nome, passos) in enumerate(todos[lut]):
        sim = joga(lut, idx,
                   [(t, ag, 1) for t, _, ag in passos])
        chk("completa %s #%d" % (lut, idx+1), sim.completo)
sim = joga("DARKNESS", 4, [(1, False, 1), (10, False, 4)])
chk("super multi-acerto conta 1",
    sim.completo and sim.progresso == 2)
sim = joga("DARKNESS", 3, [(7, False, 3)])
chk("garra exige 3 apertos", sim.progresso == 1)
sim = joga("ALEX", 2, [(1, False, 1)])
chk("baixo+soco exige agachado", sim.progresso == 0)
sim = Sim(todos["PIU"][0][1])
sim.comecou(2); sim.acerto(2, cd=True)
chk("CD nao conta nem quebra", sim.progresso == 0)
sim.comecou(1); sim.acerto(1)
sim.comecou(1); sim.acerto(1)
chk("golpe errado recomeca se for o 1o",
    sim.progresso == 1)
sim.comecou(3); sim.acerto(3)
chk("golpe errado zera", sim.progresso == 0)
sim = joga("BATUTA", 1, [(2, False, 1)])
sim.comecou(1)              # apertou soco...
sim.acerto(3, projetil=True)  # ...mas a onda acertou
chk("projetil tardio instancia propria", sim.completo)
sim = joga("MUSHI", 0, [(1, False, 1)])
sim.janela_fechou()
chk("janela do combo zera", sim.progresso == 0)
sim = joga("NUSCAS", 0, [(1, False, 1), (2, False, 1)])
sim.janela_fechou()
chk("completo nao zera", sim.completo and sim.progresso == 2)

# --- save RFDS1 espelhado (checksum FNV do main.c) ---
def checksum(txt):
    h = 2166136261
    for b in txt:
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return h
def grava(feitos):
    buf = ("RFDS1\nFEITOS %x\n" % feitos).encode()
    return buf + ("CHK %08x\n" % checksum(buf)).encode()
def le(dados):
    if not dados.startswith(b"RFDS1\n"):
        return None
    linhas = dados.decode().splitlines()
    if len(linhas) != 3:
        return None
    v = int(linhas[1].split()[1], 16)
    if v >= 1 << 35:
        return None
    corpo = ("\n".join(linhas[:2])+"\n").encode()
    if int(linhas[2].split()[1], 16) != checksum(corpo):
        return None
    return v
chk("RFDS1 roundtrip 35 bits",
    le(grava((1 << 35)-1)) == (1 << 35)-1)
chk("RFDS1 vazio", le(grava(0)) == 0)
chk("RFDS1 bit fora rejeitado", le(grava(1 << 35)) is None)
corrompido = bytearray(grava(0b101))
corrompido[8] ^= 1
chk("RFDS1 checksum rejeita", le(bytes(corrompido)) is None)
chk("RFDS1 lixo rejeitado", le(grava(1)+b"lixo") is None)

print("FALHAS:", falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
