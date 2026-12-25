#!/usr/bin/env python3
"""Renders-espelho 272-274 (0.68.0 BONECO QUE GRAVA/
REPRODUZ, NAO sao capturas do 3DS): 272 GRAVANDO (voce
controla o boneco Darkness, seu lutador parado);
273 REPRODUZINDO em loop com respiro (treinar defesa);
274 pausa do treino com 9 itens e o item do boneco.
Sprites reais de gfx/, HUD simplificado no espelho."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BASE = Path(__file__).resolve().parent.parent
GFX = BASE / "gfx"; OUT = BASE / "renders"
src = (BASE / "source/main.c").read_text()
assert '#define VERSAO_JOGO "0.68.0"' in src
assert "#define BREC_MAX 600" in src
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OURO=(250,204,21); BRANCO=(248,246,255); VERM=(248,113,113)
VERDE=(74,222,128); ROXO=(139,92,246)
def fonte(t): return ImageFont.truetype(BOLD,t)
def sprite(nome,frame,altura,espelho=False):
    img=Image.open(GFX/f"{nome}_f{frame:02d}.png").convert("RGBA")
    img=img.resize((max(1,round(img.width*altura/img.height)),
                    altura),Image.LANCZOS)
    return img.transpose(Image.FLIP_LEFT_RIGHT) if espelho else img
def texto(d,x,y,s,cor=BRANCO,tam=24,ancora="la"):
    d.text((x+2,y+2),s,font=fonte(tam),fill=(0,0,0),anchor=ancora)
    d.text((x,y),s,font=fonte(tam),fill=cor,anchor=ancora)
def caixa(d,x,y,w,h,borda=ROXO,fundo=(8,2,20,215)):
    d.rectangle([x,y,x+w,y+h],fill=fundo,outline=borda,width=3)
def selo(d,s):
    d.rectangle([14,500,14+11*len(s),530],fill=(0,0,0,200),
                outline=OURO,width=2)
    texto(d,22,505,s,OURO,17)
def colar(img,sp,cx,pes):
    img.alpha_composite(sp,(round(cx-sp.width/2),pes-sp.height))
def cenario():
    img=Image.open(GFX/"cenario_treino.png").convert("RGBA") \
        if (GFX/"cenario_treino.png").exists() else \
        Image.open(GFX/"cenario_bar.png").convert("RGBA")
    return img.resize((960,540),Image.LANCZOS)
def hud(d,ne,ve,nd,vd):
    for x,nome,vida,lado in ((24,ne,ve,0),(936,nd,vd,1)):
        w=360; x0=x if lado==0 else x-w
        caixa(d,x0,18,w,44)
        d.rectangle([x0+8,44,x0+8+(w-16)*vida,54],
                    fill=(82,230,142))
        texto(d,x0+10 if lado==0 else x0+w-10,22,nome,BRANCO,20,
              "la" if lado==0 else "ra")
    texto(d,480,20,"99",OURO,30,"ma")
def faixa(d,txt,cor):
    caixa(d,18,404,470,40,cor)
    texto(d,34,415,txt,cor,19)
    caixa(d,18,452,330,40,VERDE)
    texto(d,34,461,"Boneco: Parado · SELECT reseta",
          (190,242,200),18)

# 272 GRAVANDO: boneco Darkness de garra, jogador parado
img=cenario(); d=ImageDraw.Draw(img,"RGBA")
hud(d,"MUSHI",1.0,"DARKNESS",1.0)
colar(img,sprite("mushi",0,300),300,470)
colar(img,sprite("darkness",19,330,True),610,470)
faixa(d,"● GRAVANDO esp.1 · 3,2/10s · você é o boneco",VERM)
selo(d,"272 espelho: gravando, jogador parado")
img.save(OUT/"272-boneco-gravando-darkness.png")

# 273 REPRODUZINDO respiro: jogador defendendo
img=cenario(); d=ImageDraw.Draw(img,"RGBA")
hud(d,"MUSHI",0.9,"DARKNESS",1.0)
colar(img,sprite("mushi",2,300),340,470)
colar(img,sprite("darkness",0,330,True),640,470)
faixa(d,"REPRODUZINDO esp. 1 · respiro · volta 2",VERDE)
selo(d,"273 espelho: loop com respiro de 0,6s")
img.save(OUT/"273-boneco-reproduzindo-respiro.png")

# 274 pausa do treino: 9 itens, item do boneco destacado
img=cenario(); d=ImageDraw.Draw(img,"RGBA")
d.rectangle([0,0,960,540],fill=(0,0,0,170))
caixa(d,250,52,460,454,OURO,(14,7,30,235))
texto(d,480,72,"PAUSADO",BRANCO,40,"ma")
itens=["CONTINUAR","COMANDOS","Boneco: Parado",
 "Energia: Cheia","Vida dele: Regenera",
 "Reproduzir esp. 1 · 4,5s (Y grava)",
 "Resetar posição (SELECT)","OPÇÕES","SAIR PRO MENU"]
for i,rot in enumerate(itens):
    y=122+i*42
    caixa(d,262 if i==5 else 270,y,436 if i==5 else 420,36,
          OURO if i==5 else ROXO,
          (60,40,10,235) if i==5 else (20,12,40,225))
    texto(d,480,y+7,rot,BRANCO if i==5 else (226,216,248),21,"ma")
texto(d,640,514,"START continua · B volta · setas trocam espaço",
      (170,155,205),15,"ma")
selo(d,"274 espelho: pausa treino 9 itens")
img.save(OUT/"274-pausa-treino-boneco-grava.png")
print("renders 272-274 ok")
