#!/usr/bin/env python3
"""Renders-espelho 263-265 (0.65.0 TREINO PROFISSIONAL,
NAO sao capturas do 3DS): 263 pausa do treino com os 8
itens; 264 boneco Defende baixo segurando o golpe baixo
com a caixa de dano do combo; 265 tela de baixo com o
historico de comandos. Sprites reais de gfx/."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BASE=Path(__file__).resolve().parent.parent
GFX=BASE/"gfx"; OUT=BASE/"renders"
src=(BASE/"source/main.c").read_text()
assert '#define VERSAO_JOGO "0.65.0"' in src
assert '"Defende tudo"' in src
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO=(250,204,21); BRANCO=(248,246,255); VERDE=(74,222,128)
def fonte(t): return ImageFont.truetype(BOLD,t)
def sprite(nome,frame,altura,espelho=False):
    img=Image.open(GFX/f"{nome}_f{frame:02d}.png").convert("RGBA")
    img=img.resize((max(1,round(img.width*altura/img.height)),
                    altura),Image.LANCZOS)
    return img.transpose(Image.FLIP_LEFT_RIGHT) if espelho else img
def texto(d,x,y,s,cor=BRANCO,tam=24,ancora="la"):
    d.text((x+2,y+2),s,font=fonte(tam),fill=(0,0,0),anchor=ancora)
    d.text((x,y),s,font=fonte(tam),fill=cor,anchor=ancora)
def caixa(d,x,y,w,h,borda=(139,92,246),fundo=(12,6,28,225)):
    d.rectangle([x,y,x+w,y+h],fill=fundo,outline=borda,width=3)
def selo(d,s):
    d.rectangle([14,500,14+11*len(s),530],fill=(0,0,0,200),
                outline=OURO,width=2)
    texto(d,22,505,s,OURO,17)
def colar(img,sp,cx,pes):
    img.alpha_composite(sp,(round(cx-sp.width/2),pes-sp.height))
def cenario():
    img=Image.open(GFX/"cenario_treino.png").convert("RGBA")
    return img.resize((960,540),Image.LANCZOS)

# 263 pausa do treino
img=cenario(); d=ImageDraw.Draw(img,"RGBA")
colar(img,sprite("darkness",30,300),250,470)
colar(img,sprite("mushi",30,300,True),710,470)
d.rectangle([0,0,960,540],fill=(0,0,0,70))
caixa(d,250,52,460,454,OURO,(14,7,30,235))
texto(d,480,72,"PAUSADO",BRANCO,44,"ma")
itens=["CONTINUAR","COMANDOS","Boneco: Defende tudo",
 "Energia: Cheia","Vida dele: Regenera",
 "Resetar posição (SELECT)","OPÇÕES","SAIR PRO MENU"]
for i,it in enumerate(itens):
    y=128+i*46
    d.rectangle([272,y,688,y+40],
        fill=(90,40,140,235) if i==2 else (30,18,55,220),
        outline=OURO if i==2 else (139,92,246),width=2)
    texto(d,480,y+8,it,BRANCO if i==2 else (226,216,248),23,"ma")
texto(d,700,512,"setas giram o ajuste",(170,155,205),15,"ma")
selo(d,"ESPELHO 0.65.0 - nao e captura")
img.convert("RGB").save(OUT/"263-treino-pausa-boneco.png")

# 264 boneco defendendo baixo + dano do combo
img=cenario(); d=ImageDraw.Draw(img,"RGBA")
colar(img,sprite("darkness",42,290),330,470)
colar(img,sprite("mushi",23,260,True),640,470)
caixa(d,18,452,340,44,VERDE,(8,2,20,220))
texto(d,188,463,"Combo 4 · dano 21 · recorde 34",
      (190,242,200),19,"ma")
caixa(d,540,60,400,44,VERDE,(8,2,20,220))
texto(d,740,71,"Boneco: Defende baixo (alto fura!)",
      (190,242,200),20,"ma")
selo(d,"ESPELHO 0.65.0 - nao e captura")
img.convert("RGB").save(OUT/"264-treino-boneco-defende-baixo.png")

# 265 tela de baixo: historico
img=Image.new("RGBA",(960,540),(13,7,30,255))
d=ImageDraw.Draw(img,"RGBA")
caixa(d,60,40,840,460)
texto(d,480,62,"TELA DE BAIXO · TREINO",OURO,30,"ma")
linhas=["COMANDOS DELE: Darkness (só garra)",
 "A soco/garra · B chute (agachado = baixo)",
 "X TREVA · Frente+X x3 garra encadeada",
 "SUPER 70 GARRAS DO ECLIPSE: baixo,frente x2+X",
 "Guarda 100/100: drena defendendo, regen. ~2s"]
for i,l in enumerate(linhas):
    texto(d,110,140+i*52,l,BRANCO,26)
caixa(d,110,420,740,52,VERDE,(8,2,20,220))
texto(d,480,433,"Comandos: 2 3 6X 5A 2B 3 6X 6A",
      (190,242,200),26,"ma")
selo(d,"ESPELHO 0.65.0 - nao e captura")
img.convert("RGB").save(OUT/"265-treino-historico-comandos.png")
print("renders 263-265 ok")
