#!/usr/bin/env python3
# Renders 0.11.0: menu sem redundancia, formatos 1/2/3,
# VS CPU x VS JOGADOR, transporte, selecao e HUD de time.
# Espelha as coordenadas 960x540 de source/main.c em 400x240.
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, math
RAIZ=Path(__file__).resolve().parent.parent
R=RAIZ/"renders";R.mkdir(exist_ok=True)
_FR=json.load(open(Path(__file__).parent/"frames_frac.json"))
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FN="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SX,SY=400/960,240/540
def X(v): return v*SX
def Y(v): return v*SY
WHITE=(255,255,255,255);GOLD=(250,204,21,255);PURPLE=(139,92,246,255)
LILAC=(216,180,254,255);DIM=(150,130,185,255);RED=(220,38,38,255);PINK=(248,113,113,255)
def fonte(t,b=True): return ImageFont.truetype(F if b else FN,max(6,round(t*SY)))
def texto(d,s,x,y,t,cor=WHITE,align="c",b=True):
    f=fonte(t,b);bb=d.textbbox((0,0),s,font=f);w=bb[2]-bb[0]
    px=X(x)-(w/2 if align=="c" else w if align=="r" else 0)
    d.text((px+1,Y(y)-t*SY*.8+1),s,font=f,fill=(0,0,0,255))
    d.text((px,Y(y)-t*SY*.8),s,font=f,fill=cor)
def rect(d,x,y,w,h,cor): d.rectangle([X(x),Y(y),X(x+w),Y(y+h)],fill=cor)
def caixa(d,x,y,w,h,fundo,borda):
    d.rounded_rectangle([X(x),Y(y),X(x+w),Y(y+h)],radius=4,fill=fundo,outline=borda,width=2)
def grade(im):
    d=ImageDraw.Draw(im,"RGBA")
    for yy in range(240):
        t=yy/240;d.line([(0,yy),(400,yy)],fill=(round(20-13*t),round(8-5*t),round(38-22*t),255))
    for x in range(0,961,80): d.line([(X(x),0),(X(x),Y(452))],fill=(139,92,246,42))
    for y in range(0,453,80): d.line([(0,Y(y)),(400,Y(y))],fill=(139,92,246,42))
    d.line([(0,Y(452)),(400,Y(452))],fill=(168,85,247,170),width=2)
def chamas(im,forca=.72):
    ov=Image.new("RGBA",(400,240),(0,0,0,0));d=ImageDraw.Draw(ov,"RGBA");t=1.3
    for i in range(26):
        x=i*(960/25);onda=math.sin(t*3.1+i*1.7)*.5+math.sin(t*5.3+i*.9)*.5
        h=(30+20*(.5+.5*onda))*forca
        d.polygon([(X(x-34),240),(X(x+onda*10),Y(540-h)),(X(x+34),240)],fill=(220,38,38,72))
        d.polygon([(X(x-18),240),(X(x+onda*7),Y(540-h*.6)),(X(x+18),240)],fill=(249,115,22,92))
    im.alpha_composite(ov)
def logo(im,centroY,altura):
    larg=altura*174/210
    lg=Image.open(RAIZ/"gfx/logo.png").convert("RGBA")
    lg=lg.resize((round(X(larg)),round(Y(altura))),Image.LANCZOS)
    im.paste(lg,(round(X(480-larg/2)),round(Y(centroY-altura/2))),lg)
def base(logoY=74,logoH=150):
    im=Image.new("RGBA",(400,240),(5,3,10,255));grade(im);chamas(im);logo(im,logoY,logoH)
    d=ImageDraw.Draw(im,"RGBA");texto(d,"By DarknessMetal7",480,160 if logoY==74 else 140,17 if logoY==74 else 16,LILAC,b=False)
    return im,d
def placa(d,y,nome,desc,sel,x0=262,x1=722,h=38,tx=322,dx=688,ts=28):
    pts=[(x0,y),(x1,y),(x1-22,y+h),(x0-22,y+h)]
    d.polygon([(X(a),Y(b)) for a,b in pts],fill=(88,36,150,235) if sel else (18,10,38,215),
              outline=GOLD if sel else (120,84,190,255),width=2)
    if sel:
        rect(d,x0,y-3,x1-x0,3,(250,204,21,170))
        texto(d,">",tx-30,y+h-7,ts,GOLD)
    texto(d,nome,tx,y+h-7,ts,WHITE if sel else (220,210,245,255),"l")
    if desc: texto(d,desc,dx,y+h-9,16,(240,220,255,255) if sel else (170,155,205,255),"r",b=False)
def sprite(im,quem,frame,cx,pes,altura,esp=False):
    pes=pes-altura*_FR["dy"][quem][frame];altura=altura*_FR["frac"][quem][frame]
    sp=Image.open(RAIZ/"gfx"/f"{quem}_f{frame:02d}.png").convert("RGBA")
    h=round(Y(altura));w=round(sp.width*Y(altura)/sp.height)
    sp=sp.resize((max(1,w),max(1,h)),Image.LANCZOS)
    if esp: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp,(round(X(cx)-w/2),round(Y(pes)-h)),sp)
def retrato(im,quem,x,y,w,h,esp=False):
    d=ImageDraw.Draw(im,"RGBA");caixa(d,x,y,w,h,(18,10,38,240),PURPLE)
    sp=Image.open(RAIZ/"gfx"/f"{quem}_f29.png").convert("RGBA")
    sp=sp.crop((round(sp.width*.12),0,round(sp.width*.88),round(sp.height*.36)))
    sp=sp.resize((round(X(w-6)),round(Y(h-6))),Image.LANCZOS)
    if esp: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp,(round(X(x+3)),round(Y(y+3))),sp)

# 36 menu (6 itens)
im,d=base()
itens=[("ARCADE","solo, dupla, team"),("VS","CPU ou jogador"),
 ("TREINO","aprenda golpes"),("PONTUACOES","recordes"),
 ("OPCOES","tempo, som, cenario"),("CREDITOS","quem fez")]
for i,(n,ds) in enumerate(itens): placa(d,178+i*48,n,ds,i==0)
texto(d,"D-pad escolhe - A confirma - B sai",480,496,16,(190,170,225,255),b=False)
texto(d,"versao 0.11.0",480,520,16,DIM,b=False)
im.convert("RGB").save(R/"36-menu-formatos.png")

# 37 arcade formato
im,d=base(66,132);texto(d,"ARCADE",480,196,44,GOLD)
for i,(n,ds) in enumerate([("1 VS 1  SOLO","escada + chefao"),
 ("2 VS 2  DUPLA","time de 2 + chefao"),("3 VS 3  TEAM","time de 3 + chefao")]):
    placa(d,216+i*80,n,ds,i==1,x0=212,x1=772,h=64,tx=272,dx=724,ts=32)
texto(d,"Vencedor fica com a vida +15% entre lutas",480,478,17,(200,180,230,255),b=False)
texto(d,"D-pad escolhe - A confirma - B volta",480,506,16,(190,170,225,255),b=False)
im.convert("RGB").save(R/"37-arcade-formato.png")

# 38 VS CPU x VS JOGADOR
im,d=base(66,132);texto(d,"2 VS 2",480,196,44,GOLD)
placa(d,232,"<  VS JOGADOR  >","",True,x0=212,x1=772,h=64,tx=272,dx=724,ts=32)
texto(d,"Wireless local sem internet ou Wi-Fi com internet",480,348,19,WHITE,b=False)
texto(d,"Bluetooth/Wi-Fi Direct: so no celular",480,382,16,(170,155,205,255),b=False)
caixa(d,330,408,300,56,(109,40,217,255),GOLD);texto(d,"CONFIRMAR (A)",480,444,26,WHITE)
texto(d,"Esquerda/direita muda - B volta",480,502,16,(190,170,225,255),b=False)
im.convert("RGB").save(R/"38-vs-cpu-jogador.png")

# 39 transporte VS Jogador
im,d=base();texto(d,"VS JOGADOR 2 VS 2",480,176,40,GOLD)
for i,(n,ds) in enumerate([("WIRELESS LOCAL","sem internet, 2 consoles perto"),
 ("WI-FI COM INTERNET","pelo IP do amigo, porta 7777"),("VOLTAR",None)]):
    y=200+i*74;pts=[(224,y),(736,y),(714,y+62),(202,y+62)]
    d.polygon([(X(a),Y(b)) for a,b in pts],fill=(38,18,66,235) if i==0 else (20,10,38,215),
              outline=GOLD if i==0 else PURPLE,width=2)
    if i==0: texto(d,">",252,y+42,28,GOLD)
    texto(d,n,282,y+(30 if ds else 42),29,WHITE,"l")
    if ds: texto(d,ds,284,y+52,14,(200,180,230,255),"l",b=False)
texto(d,"Cada um no seu 3DS, mesmo lutador pode",480,448,17,(200,180,230,255),b=False)
texto(d,"Bluetooth/Wi-Fi Direct: so no celular",480,476,15,(170,155,205,255),b=False)
im.convert("RGB").save(R/"39-vs-jogador-transporte.png")

# 40 selecao 2 VS 2 (simplificada fiel: grandes, times, grade)
im=Image.new("RGBA",(400,240),(5,3,16,255));d=ImageDraw.Draw(im,"RGBA")
for yy in range(240):
    t=yy/240;d.line([(0,yy),(400,yy)],fill=(round(18-13*t),round(14-11*t),round(48-32*t),255))
rect(d,0,452,960,88,(10,5,26,130));rect(d,0,452,960,3,(168,85,247,200))
sprite(im,"darkness",1,138,492,392);sprite(im,"batuta",2,822,492,392,True)
d=ImageDraw.Draw(im,"RGBA");texto(d,"VS CPU 2 VS 2",480,102,15,LILAC,b=False)
texto(d,"COSTUME",14,24,15,GOLD,"l");rect(d,14,30,236,22,GOLD);texto(d,"01 / 05",132,47,18,(30,16,8,255))
texto(d,"Trevas Profundas",14,72,15,LILAC,"l",b=False)
texto(d,"COSTUME CPU",946,24,15,PINK,"r");rect(d,710,30,236,22,RED);texto(d,"01 / 05",828,47,18,WHITE)
texto(d,"Classic",946,72,15,LILAC,"r",b=False)
chars=["darkness","batuta","nuscas","piu","mushi","alex"]
for r,cols in enumerate([6,10,10,6]):
    larg=cols*38+(cols-1)*2;x0=480-larg/2;y0=150+r*66;idx=sum([6,10,10,6][:r])
    for c in range(cols):
        x=x0+c*40;i=idx+c
        if i<6:
            rect(d,x,y0,38,64,(24,10,46,255))
            sp=Image.open(RAIZ/"gfx"/f"{chars[i]}_f29.png").convert("RGBA")
            sp=sp.crop((round(sp.width*.12),0,round(sp.width*.88),round(sp.height*.44)))
            sp=sp.resize((round(X(36)),round(Y(62))),Image.LANCZOS)
            im.paste(sp,(round(X(x+1)),round(Y(y0+1))),sp);d=ImageDraw.Draw(im,"RGBA")
            d.rectangle([X(x),Y(y0),X(x+38),Y(y0+64)],outline=(220,228,255,220),width=1)
            if i==0: d.rectangle([X(x-2),Y(y0-2),X(x+40),Y(y0+66)],outline=GOLD,width=2)
            if i==1: d.rectangle([X(x-2),Y(y0-2),X(x+40),Y(y0+66)],outline=PINK,width=2)
        else:
            rect(d,x,y0,38,64,(10,8,30,205));texto(d,"?",x+19,y0+43,30,(167,139,250,200))
caixa(d,245,348,116,64,(12,6,28,235),GOLD);texto(d,"SEU TIME",303,364,12,GOLD)
rect(d,248,366,110,14,(250,204,21,52))
texto(d,"1 DARKNESS",303,380,12,WHITE);texto(d,"2 ?",303,394,12,WHITE)
caixa(d,599,348,116,64,(12,6,28,235),PINK);texto(d,"TIME CPU",657,364,12,PINK)
texto(d,"1 BATUTA",657,380,12,(200,180,230,255));texto(d,"2 PIU",657,394,12,(200,180,230,255))
texto(d,"X OUTRO TIME",657,424,11,LILAC,b=False)
texto(d,"VS",480,442,36,GOLD)
texto(d,"Lutador 2/2 - L/R skin - B desfaz",480,460,15,(200,180,230,255),b=False)
caixa(d,350,468,260,52,(109,40,217,255),GOLD);texto(d,"LUTAR! >",480,503,26,WHITE)
rect(d,6,428,264,44,(8,4,24,195));rect(d,690,428,264,44,(8,4,24,195))
texto(d,"DARKNESS",138,462,38,WHITE);texto(d,"BATUTA",822,462,38,WHITE)
im.convert("RGB").save(R/"40-selecao-2vs2.png")

# 41 luta 2 VS 2 com HUD de times
im=Image.new("RGBA",(400,240),(4,3,10,255))
bg=Image.open(RAIZ/"gfx/cenario_bar.png").convert("RGBA")
dw=round(400*1.16);dh=round(dw*bg.height/bg.width)
im.paste(bg.resize((dw,dh),Image.LANCZOS),(-(dw-400)//2,-round((dh-240)*.62)))
sprite(im,"batuta",1,655,452,373,True);sprite(im,"darkness",15,315,452,354)
d=ImageDraw.Draw(im,"RGBA")
for lado,(x0,frac) in enumerate([(86,.82),(536,.55)]):
    rect(d,x0,12,338,26,(74,12,16,255));rect(d,x0 if lado==0 else x0+338*(1-frac),12,338*frac,26,(62,205,105,255))
retrato(im,"darkness",24,62,64,64);retrato(im,"batuta",872,62,64,64,True)
d=ImageDraw.Draw(im,"RGBA");caixa(d,436,8,88,74,(8,6,20,235),GOLD);texto(d,"47",480,66,50,WHITE)
texto(d,"DARKNESS",96,98,27,WHITE,"l");texto(d,"BATUTA",864,98,27,WHITE,"r")
texto(d,"VS CPU 2 VS 2",480,96,17,GOLD)
for lado,times in enumerate([["darkness","piu"],["batuta","mushi"]]):
    nomes=["DARKNESS","PIU"] if lado==0 else ["BATUTA","MUSHI"]
    for k,q in enumerate(times):
        x=(28 if lado==0 else 608)+k*164
        caixa(d,x,130,160,42,(12,6,28,205),GOLD if lado==0 and k==0 else PINK if lado==1 and k==0 else (90,70,130,255))
        retrato(im,q,x+3,133,34,36,lado==1);d=ImageDraw.Draw(im,"RGBA")
        texto(d,nomes[k],x+40,156,13,WHITE,"l")
im.convert("RGB").save(R/"41-luta-2vs2-hud.png")
print("renders formatos gerados")
