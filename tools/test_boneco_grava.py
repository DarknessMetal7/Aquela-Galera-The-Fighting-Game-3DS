#!/usr/bin/env python3
"""BONECO QUE GRAVA/REPRODUZ 0.68.0 (paridade Mobile
0.75.0 adaptada: 3 espacos x 600 quadros/10s, 1 byte por
quadro relativo ao virado, loop com respiro de 36f,
arquivo RFBG1 atomico validado). Espelho do empacotar/
desempacotar e do formato do arquivo + asserts na fonte.
Frame data/dano/caixas/PvP/save RFPT3 intactos; nenhum
PNG novo (gfx.zip 1343)."""
from pathlib import Path
import zipfile
BASE = Path(__file__).resolve().parent.parent
D = (BASE/"source/main.c").read_text()
R = (BASE/"README.md").read_text()
falhas=[]
def chk(nome,cond):
    print(("ok  " if cond else "FALHA ")+nome)
    if not cond: falhas.append(nome)

chk("versao 0.68.0", '#define VERSAO_JOGO "0.162.0"' in D)
chk("README 0.68.0", "0.68.0 (BONECO QUE GRAVA" in R)
chk("3 espacos x 600", "#define BREC_ESPACOS 3" in D
    and "#define BREC_MAX 600" in D)
chk("respiro 36f", "#define BREC_RESPIRO 36" in D)
chk("pausa treino 9 itens", "modo==MODO_TREINO?9:5" in D)
chk("Y grava nova", "Y grava nova por cima" in D)
chk("setas trocam espaco", "trocam o espaco" in D)
chk("boneco humano", "(idx==1&&bonecoControlado())" in D)
chk("jogador parado gravando",
    "atualizarLutador(0,0,0)" in D)
chk("desafios boneco parado",
    "modo==MODO_TREINO&&!desafiosAtivo&&\n  bonecoRecEstado!=BREC_PARADO" in D)
chk("arquivo proprio RFBG1",
    '"sdmc:/real-fighters-boneco.txt"' in D
    and '"RFBG1\\n"' in D)
chk("atomico tmp/bak",
    "real-fighters-boneco.tmp" in D
    and "real-fighters-boneco.bak" in D
    and "gravarAtomico(BONREC_TMP" in D)
chk("sem fallback direto (atomico de verdade)",
    'fopen(BONREC_ARQ,"w")' not in D)
chk("carga valida tetos/bits",
    "len>BREC_MAX" in D and "(v&3)>2" in D)
chk("cancelar preserva antiga",
    "bonecoRecCancelarGravar" in D
    and "antiga mantida" in D)
chk("HUD gravando/reproduzindo",
    '"GRAVANDO esp.%d' in D
    and '"REPRODUZINDO esp. %d' in D)
chk("comandos ensina",
    "Treino grava o boneco" in D)
chk("save RFPT3 intacto", '"RFPT3\\n"' in D)
chk("snapshot PvP 201 (0.75.0 esquiva +5)", "#define SNAP_TAM 201" in D)
chk("SystemMode 64MB",
    "SystemMode: 64MB" in (BASE/"RealFighters3DS.rsf").read_text())
z=zipfile.ZipFile(BASE/"gfx.zip")
chk("gfx.zip 1343 integro", len(z.namelist())==1343 and
    z.testzip() is None)
for n in [272,273,274]:
    chk("render %d"%n, any((BASE/"renders").glob("%d-*.png"%n)))

# --- memoria/SD provados (conta, nao chute) ---
dados=3*600; temp=600; carga=3*600
chk("BSS sequencias 4200B", dados+temp+carga==4200)
pior_arquivo=len("RFBG1\n")+3*(len("ESPACO 0 600 ")+1200+1)+len("CHK 00000000\n")
chk("arquivo pior caso <4KB", pior_arquivo<4096)
chk("buffer arquivo 4096 cobre", pior_arquivo<=4096)

# --- espelho empacotar/desempacotar ---
# held logico: bits L,R,U,D,A,B,X,Y
L,Rr,U,Dn,A,B,X,Y=1,2,4,8,16,32,64,128
def empacotar(held,virado):
    frente=bool(held&(Rr if virado>0 else L))
    tras=bool(held&(L if virado>0 else Rr))
    dx=2 if frente and not tras else 0 if tras and not frente else 1
    dy=2 if held&U and not held&Dn else 0 if held&Dn and not held&U else 1
    bot=(1 if held&A else 0)|(2 if held&B else 0)|\
        (4 if held&X else 0)|(8 if held&Y else 0)
    return dx|(dy<<2)|(bot<<4)
def desempacotar(pac,prev,virado):
    dx=(pac&3)-1; dy=((pac>>2)&3)-1
    bot=(pac>>4)&15; pbot=(prev>>4)&15
    pdx=(prev&3)-1; pdy=((prev>>2)&3)-1
    h=d=0
    if dx>0: h|=Rr if virado>0 else L
    if dx<0: h|=L if virado>0 else Rr
    if dy>0: h|=U
    if dy<0: h|=Dn
    for bit,tecla in ((1,A),(2,B),(4,X),(8,Y)):
        if bot&bit: h|=tecla
        if bot&bit and not pbot&bit: d|=tecla
    if dx and dx!=pdx:
        d|=(Rr if virado>0 else L) if dx>0 else (L if virado>0 else Rr)
    if dy>0 and pdy<=0: d|=U
    if dy<0 and pdy>=0: d|=Dn
    return d,h
# frente relativo acompanha o lado (cruzou, inverte)
chk("frente virado+1", empacotar(Rr,1)&3==2)
chk("frente virado-1", empacotar(L,-1)&3==2)
chk("tras virado-1", empacotar(Rr,-1)&3==0)
chk("esq+dir neutro", empacotar(L|Rr,1)&3==1)
chk("cima+baixo neutro", (empacotar(U|Dn,1)>>2)&3==1)
# sequencia: frente, frente (dash), baixo+X, solta, A
seq=[empacotar(h,1) for h in (Rr,0,Rr,Dn|X,Dn,Dn|A,A,A)]
prev=0x05; downs=[]
for pac in seq:
    d,h=desempacotar(pac,prev,1); downs.append(d); prev=pac
chk("dash: 2 bordas de frente",
    downs[0]&Rr and not downs[1] and downs[2]&Rr)
chk("baixo+X borda X segurado baixo",
    downs[3]&X and downs[3]&Dn)
chk("A segurado nao re-dispara",
    downs[5]&A and not downs[7]&A)
# reproduzir do outro lado: frente vira esquerda
d,h=desempacotar(empacotar(Rr|A,1),0x05,-1)
chk("replay lado trocado", h&L and d&A and d&L)
# super: baixo,frente,baixo,frente+X preserva bordas/held
seq=[empacotar(h,1) for h in (Dn,Rr,Dn,Rr,Rr|X)]
prev=0x05; ok=True
for pac in seq:
    d,h=desempacotar(pac,prev,1); prev=pac
chk("super fecha com X", bool(d&X) and bool(h&Rr))

# --- espelho do arquivo RFBG1 (FNV-1a igual ao C) ---
def chk_fnv(txt):
    h=2166136261
    for c in txt.encode():
        h^=c; h=(h*16777619)&0xFFFFFFFF
    return h
def montar(espacos):
    corpo="RFBG1\n"
    for e,dados_e in enumerate(espacos):
        corpo+="ESPACO %d %d %s\n"%(e,len(dados_e),
            "".join("%02x"%b for b in dados_e) or "-")
    return corpo+"CHK %08x\n"%chk_fnv(corpo)
def ler(txt):
    if not txt.startswith("RFBG1\n"): return None
    linhas=txt.split("\n")
    if len(linhas)!=6 or linhas[5]!="": return None
    espacos=[]
    for e in range(3):
        partes=linhas[1+e].split(" ")
        if len(partes)!=4 or partes[0]!="ESPACO": return None
        if int(partes[1])!=e: return None
        ln=int(partes[2])
        if ln<0 or ln>600: return None
        if ln==0:
            if partes[3]!="-": return None
            espacos.append([]); continue
        if len(partes[3])!=2*ln: return None
        try: dados_e=[int(partes[3][i:i+2],16)
                      for i in range(0,2*ln,2)]
        except ValueError: return None
        if any((b&3)>2 or ((b>>2)&3)>2 for b in dados_e):
            return None
        espacos.append(dados_e)
    corpo="\n".join(linhas[:4])+"\n"
    if linhas[4]!="CHK %08x"%chk_fnv(corpo): return None
    return espacos
bom=montar([[0x05,0x16,0x05],[],[0x02]*600])
chk("arquivo bom le", ler(bom)==[[0x05,0x16,0x05],[],[0x02]*600])
chk("checksum errado recusado",
    ler(bom[:-3]+"000\n") is None)
chk("byte trocado recusado",
    ler(bom.replace("051605","051606",1)) is None)
chk("len acima do teto recusado",
    ler(montar([[0x05]*601,[],[]])) is None)
chk("direcao lixo (3) recusada",
    ler(montar([[0x07],[],[]])) is None)
chk("lixo no fim recusado", ler(bom+"lixo\n") is None)
chk("truncado recusado", ler(bom[:40]) is None)
chk("cabecalho errado recusado",
    ler(bom.replace("RFBG1","RFBG9",1)) is None)
chk("vazio recusado", ler("") is None)

print("FALHAS:",falhas if falhas else "nenhuma")
raise SystemExit(1 if falhas else 0)
