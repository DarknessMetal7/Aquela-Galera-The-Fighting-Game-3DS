#!/usr/bin/env python3
# Renders 0.12.0: menus modernos luar roxo/vermelho (logo
# opcao 1), sem lavaredas nas pontas. Espelha as coordenadas
# 960x540 de source/main.c em 400x240 (tela de cima do 3DS).
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, math
RAIZ = Path(__file__).resolve().parent.parent
R = RAIZ / "renders"; R.mkdir(exist_ok=True)
_FR = json.load(open(Path(__file__).parent / "frames_frac.json"))
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SX, SY = 400/960, 240/540
def X(v): return v*SX
def Y(v): return v*SY
WHITE=(255,255,255,255); GOLD=(250,204,21,255); PURPLE=(139,92,246,255)
LILAC=(216,180,254,255); DIM=(170,155,205,255); RED=(220,38,38,255)
def fonte(t,b=True): return ImageFont.truetype(F if b else FN, max(6,round(t*SY)))
def texto(d,s,x,y,t,cor=WHITE,align="c",b=True):
    f=fonte(t,b); bb=d.textbbox((0,0),s,font=f); w=bb[2]-bb[0]
    px=X(x)-(w/2 if align=="c" else w if align=="r" else 0)
    d.text((px+1,Y(y)-t*SY*.8+1),s,font=f,fill=(0,0,0,255))
    d.text((px,Y(y)-t*SY*.8),s,font=f,fill=cor)
def rect(d,x,y,w,h,cor): d.rectangle([X(x),Y(y),X(x+w),Y(y+h)],fill=cor)
def caixa(d,x,y,w,h,fundo,borda):
    if fundo[3]>0: d.rectangle([X(x),Y(y),X(x+w),Y(y+h)],fill=fundo)
    d.rectangle([X(x),Y(y),X(x+w),Y(y+h)],outline=borda,width=2)
def poly(d,pts,cor): d.polygon([(X(a),Y(b)) for a,b in pts],fill=cor)
def linha(d,x1,y1,x2,y2,cor,w=1): d.line([(X(x1),Y(y1)),(X(x2),Y(y2))],fill=cor,width=w)
def circ(d,cx,cy,r,cor): d.ellipse([X(cx-r),Y(cy-r),X(cx+r),Y(cy+r)],fill=cor)
def elip(d,x,y,w,h,cor): d.ellipse([X(x),Y(y),X(x+w),Y(y+h)],fill=cor)

def fundo(im):
    ov=Image.new("RGBA",(400,240),(0,0,0,0)); d=ImageDraw.Draw(ov,"RGBA")
    for yy in range(0,540,20):
        t=yy/540; rect(d,0,yy,960,21,(10+int(30*t*t),6+int(5*t),36-int(14*t),255))
    for i in range(64):
        sx=(i*173.3)%960; sy=(i*97.7)%340
        circ(d,sx,sy,2.0 if i%8==0 else 1.2,(225,220,255,120))
    circ(d,150,112,96,(139,92,246,20)); circ(d,150,112,68,(168,85,247,26))
    circ(d,150,112,46,(196,164,250,255))
    circ(d,132,98,11,(150,110,220,150)); circ(d,168,128,8,(150,110,220,130))
    elip(d,66,128,180,12,(12,6,30,96)); elip(d,96,144,150,9,(12,6,30,72))
    poly(d,[(560,0),(960,0),(960,54)],(88,36,150,34))
    poly(d,[(700,0),(960,0),(960,118)],(185,28,28,22))
    linha(d,618,150,900,64,(220,38,38,90)); linha(d,646,168,880,96,(168,85,247,80))
    alt=[86,140,64,112,52,150,74,96,58,128,68,104,80,146]
    for i,a in enumerate(alt):
        x=i*72-14; rect(d,x,452-a*0.8,52,a*0.8,(8,5,20,205))
    elip(d,430,410,560,72,(220,38,38,18))
    rect(d,0,452,960,88,(9,5,20,238))
    linha(d,0,452,960,452,(220,38,38,150),2); linha(d,0,453,960,453,(168,85,247,90))
    for i in range(7): linha(d,90+i*128,540,190+i*108,470,(220,70,40,64))
    for i in range(20):
        sd=i*137.5; y=540-((sd*3)%500); x=(sd*7.3)%960
        circ(d,x,y,1.8,(248,113,113,95) if i%2 else (196,132,255,95))
    im.alpha_composite(ov); return ImageDraw.Draw(im,"RGBA")

def placa(d,x,y,w,h,sel):
    incl=min(26,h*0.42); corte=x+w*0.62
    poly(d,[(x+incl+5,y+6),(x+w+5,y+6),(x+w-incl+5,y+h+6),(x+5,y+h+6)],(0,0,0,125))
    poly(d,[(x+incl,y),(corte,y),(corte-incl*0.4,y+h),(x,y+h)],
         (109,40,217,244) if sel else (17,11,36,224))
    poly(d,[(corte,y),(x+w,y),(x+w-incl,y+h),(corte-incl*0.4,y+h)],
         (185,28,28,244) if sel else (30,13,38,224))
    poly(d,[(x+incl,y),(x+w,y),(x+w-incl*0.2,y+5)],(255,255,255,64 if sel else 22))
    borda=GOLD if sel else (120,84,190,190)
    linha(d,x+incl,y,x+w,y,borda,2); linha(d,x,y+h,x+w-incl,y+h,borda,2)
    linha(d,x+incl,y,x,y+h,GOLD if sel else (139,92,246,170),2)
    linha(d,x+w,y,x+w-incl,y+h,(248,113,113,255) if sel else (139,92,246,170),2)
    poly(d,[(x+incl*0.55,y+4),(x+incl*0.55+7,y+4),(x+7,y+h-4),(x,y+h-4)],
         GOLD if sel else (109,40,217,200))
    if sel:
        dx,dy=x+30,y+h/2
        poly(d,[(dx,dy-8),(dx+7,dy),(dx,dy+8)],WHITE)
        poly(d,[(dx,dy-8),(dx,dy+8),(dx-7,dy)],GOLD)

def logo(im,cx,cy,altura):
    d=ImageDraw.Draw(im,"RGBA")
    larg=altura*174/210
    rect(d,cx-larg/2+6,cy-altura/2+7,larg,altura,(0,0,0,110))
    lg=Image.open(RAIZ/"gfx/logo.png").convert("RGBA")
    lg=lg.resize((round(X(larg)),round(Y(altura))),Image.LANCZOS)
    im.paste(lg,(round(X(cx-larg/2)),round(Y(cy-altura/2))),lg)
    d=ImageDraw.Draw(im,"RGBA")
    caixa(d,cx-larg/2,cy-altura/2,larg,altura,(0,0,0,0),(139,92,246,130))
    linha(d,cx-larg/2,cy+altura/2,cx+larg/2,cy+altura/2,(220,38,38,170),2)

NOMES=["darkness","batuta","nuscas","piu","mushi","alex"]
def sprite(im,quem,frame,cx,pes,altura,esp=False):
    pes=pes-altura*_FR["dy"][NOMES[quem]][frame]; altura=altura*_FR["frac"][NOMES[quem]][frame]
    sp=Image.open(RAIZ/"gfx"/f"{NOMES[quem]}_f{frame:02d}.png").convert("RGBA")
    h=round(Y(altura)); w=round(sp.width*Y(altura)/sp.height)
    sp=sp.resize((max(1,w),max(1,h)),Image.LANCZOS)
    if esp: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp,(round(X(cx)-w/2),round(Y(pes)-h)),sp)
def retrato(im,quem,x,y,w,h,esp=False):
    d=ImageDraw.Draw(im,"RGBA"); caixa(d,x,y,w,h,(18,10,38,240),PURPLE)
    sp=Image.open(RAIZ/"gfx"/f"{NOMES[quem]}_f29.png").convert("RGBA")
    sp=sp.crop((round(sp.width*.12),0,round(sp.width*.88),round(sp.height*.36)))
    sp=sp.resize((round(X(w-6)),round(Y(h-6))),Image.LANCZOS)
    if esp: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp,(round(X(x+3)),round(Y(y+3))),sp)
def nova():
    im=Image.new("RGBA",(400,240),(5,3,10,255)); return im,fundo(im)
def salvar(im,nome): im.convert("RGB").save(R/nome); print(nome)

# 43 menu principal
im,d=nova(); logo(im,188,208,372); d=ImageDraw.Draw(im,"RGBA")
texto(d,"By DarknessMetal7",188,424,19,LILAC,b=False)
texto(d,"versao 0.12.0",188,452,15,DIM,b=False)
itens=[("ARCADE","solo, dupla, team"),("VS","CPU ou jogador"),
 ("TREINO","aprenda golpes"),("PONTUACOES","recordes"),
 ("OPCOES","tempo, som, cenario"),("CREDITOS","quem fez")]
for i,(n,ds) in enumerate(itens):
    y=58+i*56; sel=i==0
    placa(d,382 if sel else 394,y,540 if sel else 528,46,sel)
    texto(d,n,468 if sel else 478,y+33,29,WHITE if sel else (226,216,248,255),"l")
    texto(d,ds,896,y+31,16,(255,238,238,255) if sel else (172,158,206,255),"r",b=False)
sprite(im,5,0,810,542,132); sprite(im,4,0,904,542,132,esp=True)
d=ImageDraw.Draw(im,"RGBA")
texto(d,"D-pad escolhe - A confirma - B sai",560,478,16,(205,190,230,255),b=False)
linha(d,392,496,728,496,(220,38,38,130))
texto(d,"1 VS 1 - 2 VS 2 - 3 VS 3 no Arcade e no VS",560,522,15,DIM,b=False)
salvar(im,"43-menu-luar.png")

# 44 arcade formato / 45 VS CPU x Jogador
for nome,titulo,etapa in [("44-arcade-formato-luar.png","ARCADE",0),
                          ("45-vs-cpu-jogador-luar.png","2 VS 2",1)]:
    im,d=nova(); logo(im,480,66,132); d=ImageDraw.Draw(im,"RGBA")
    texto(d,"By DarknessMetal7",480,140,16,LILAC,b=False)
    texto(d,titulo,480,196,44,GOLD)
    if etapa==0:
        for i,(n,ds) in enumerate([("1 VS 1  SOLO","escada + chefao"),
                ("2 VS 2  DUPLA","time de 2 + chefao"),("3 VS 3  TEAM","time de 3 + chefao")]):
            y=216+i*80; sel=i==1
            placa(d,186 if sel else 196,y,588 if sel else 568,64,sel)
            texto(d,n,282 if sel else 292,y+44,32,WHITE if sel else (226,216,248,255),"l")
            texto(d,ds,748,y+44,16,(255,238,238,255) if sel else (172,158,206,255),"r",b=False)
            for k in range(i+1): circ(d,700+k*24,y+18,7,GOLD if sel else (139,92,246,200))
        texto(d,"Vencedor fica com a vida +15% entre lutas",480,478,17,(200,180,230,255),b=False)
        texto(d,"D-pad escolhe - A confirma - B volta",480,506,16,(190,170,225,255),b=False)
    else:
        placa(d,186,232,588,64,True)
        texto(d,"<  VS JOGADOR  >",282,276,32,WHITE,"l")
        texto(d,"Wireless local sem internet ou Wi-Fi com internet",480,348,19,WHITE,b=False)
        texto(d,"Bluetooth/Wi-Fi Direct: so no celular",480,382,16,DIM,b=False)
        placa(d,330,408,300,56,True); texto(d,"CONFIRMAR (A)",480,444,26,WHITE)
        texto(d,"Esquerda/direita muda - B volta",480,502,16,(190,170,225,255),b=False)
    texto(d,"versao 0.12.0",480,530,14,DIM,b=False)
    salvar(im,nome)

# 46 transporte PvP
im,d=nova(); logo(im,480,76,140); d=ImageDraw.Draw(im,"RGBA")
texto(d,"VS JOGADOR 2 VS 2",480,176,40,GOLD)
for i,(n,ds) in enumerate([("WIRELESS LOCAL","sem internet, 2 consoles perto"),
        ("WI-FI COM INTERNET","pelo IP do amigo, porta 7777"),("VOLTAR",None)]):
    y=200+i*74; sel=i==0
    placa(d,194 if sel else 202,y,572 if sel else 556,62,sel)
    texto(d,n,282,y+(30 if ds else 42),29,WHITE if sel else (226,216,248,255),"l")
    if ds: texto(d,ds,284,y+52,14,(255,238,238,255) if sel else (200,180,230,255),"l",b=False)
texto(d,"Cada um no seu 3DS, mesmo lutador pode",480,448,17,(200,180,230,255),b=False)
texto(d,"Bluetooth/Wi-Fi Direct: so no celular",480,476,15,DIM,b=False)
texto(d,"versao 0.12.0",480,524,17,DIM,b=False)
salvar(im,"46-vs-jogador-transporte-luar.png")

# 47 selecao 2 VS 2
im,d=nova(); rect(d,240,0,480,452,(6,3,16,96))
elip(d,16,80,244,430,(168,85,247,30)); elip(d,700,80,244,430,(239,68,68,24))
sprite(im,0,0,138,492,392); sprite(im,1,0,822,492,392,esp=True)
d=ImageDraw.Draw(im,"RGBA")
texto(d,"VS CPU 2 VS 2",480,102,15,LILAC,b=False)
texto(d,"COSTUME",14,24,15,GOLD,"l"); texto(d,"COSTUME CPU",946,24,15,(248,113,113,255),"r")
rect(d,14,30,236,22,GOLD); texto(d,"01 / 05",132,47,18,(30,16,8,255))
rect(d,710,30,236,22,RED); texto(d,"01 / 05",828,47,18,WHITE)
rect(d,6,428,264,44,(8,4,24,195)); linha(d,6,428,270,428,GOLD,2)
rect(d,690,428,264,44,(8,4,24,195)); linha(d,690,428,954,428,(248,113,113,255),2)
texto(d,"DARKNESS",138,462,38,WHITE); texto(d,"BATUTA",822,462,38,WHITE)
linhas=[6,10,10,6]; idx=0
for r,n in enumerate(linhas):
    larg=n*38+(n-1)*2; x0=480-larg/2; y0=150+r*66
    for c in range(n):
        x=x0+c*40
        if idx<6: retrato(im,idx,x,y0,38,64)
        elif idx==6:
            caixa(d,x,y0,38,64,(10,8,30,205),(180,190,255,140)); texto(d,"?",x+19,y0+43,30,(167,139,250,255))
        else:
            caixa(d,x,y0,38,64,(10,8,30,205),(180,190,255,140)); texto(d,"?",x+19,y0+43,30,(167,139,250,200))
        idx+=1
d=ImageDraw.Draw(im,"RGBA")
caixa(d,441,216,78,130,(14,7,30,246),RED)
poly(d,[(441,346),(519,216),(519,252)],(109,40,217,90))
texto(d,"?",480,299,72,WHITE); texto(d,"ALEATORIO",480,338,12,WHITE)
caixa(d,245,348,116,64,(12,6,28,235),GOLD); texto(d,"SEU TIME",303,364,12,GOLD)
texto(d,"1 DARKNESS",303,380,12,WHITE); texto(d,"2 ?",303,394,12,(200,180,230,255))
caixa(d,599,348,116,64,(12,6,28,235),(248,113,113,255)); texto(d,"TIME CPU",657,364,12,(248,113,113,255))
texto(d,"1 BATUTA",657,380,12,(200,180,230,255)); texto(d,"2 PIU",657,394,12,(200,180,230,255))
texto(d,"VS",480,442,36,GOLD)
texto(d,"Lutador 2/2 - L/R skin - B desfaz",480,460,15,(200,180,230,255),b=False)
placa(d,350,468,260,52,True); texto(d,"LUTAR! >",480,503,26,WHITE)
salvar(im,"47-selecao-2vs2-luar.png")

# 48 opcoes
im,d=nova(); caixa(d,150,24,660,492,(12,6,28,218),PURPLE)
texto(d,"OPCOES",480,72,50,WHITE); linha(d,300,88,660,88,(220,38,38,160),2)
rot=[("Tempo do round","60"),("Dificuldade da CPU","Normal"),("Som","Ligado"),
     ("Musica","Ligada"),("Cenario","Aleatorio"),("Hitbox no treino","Desligada")]
for i,(n,v) in enumerate(rot):
    y=122+i*52
    if i==0: placa(d,182,y-28,410,50,True)
    texto(d,n,250,y+11,28,WHITE if i==0 else (226,216,248,255),"l")
    caixa(d,600,y-25,200,50,(20,10,38,200),GOLD if i==0 else PURPLE)
    texto(d,v,700,y+11,28,GOLD)
texto(d,"D-pad muda - baixo+X = golpe forte",480,440,19,(200,180,230,255),b=False)
placa(d,380,452,200,52,False); texto(d,"VOLTAR (B)",480,487,28,WHITE)
salvar(im,"48-opcoes-luar.png")

# praca da intro/titulo (espelho simplificado de pracaNoiteM)
def praca(im,camY):
    ov=Image.new("RGBA",(400,240),(0,0,0,0)); d=ImageDraw.Draw(ov,"RGBA")
    for i in range(18):
        f=i/18; rect(d,0,i*30,960,31,(6+int(14*f),8+int(10*f),34-int(16*f),255))
    for i in range(90):
        sx=(i*173.3)%960; sy=(i*97.7)%330-camY*0.25
        if sy>=-4: circ(d,sx,sy,2.2 if i%7==0 else 1.3,(230,235,255,190))
    circ(d,748,118,92,(220,230,255,46)); circ(d,748,118,64,(230,238,255,70))
    circ(d,748,118,46,(238,242,250,255))
    circ(d,732,108,9,(205,214,230,255)); circ(d,762,134,7,(205,214,230,255))
    oy=camY; palcoY=150+oy
    if palcoY<620:
        caixa(d,300,palcoY,360,62,(16,8,34,235),RED)
        texto(d,"SHOW DE METAL",480,palcoY+44,36,GOLD)
        for lado in range(2):
            bx=742 if lado else 150
            for j in range(3):
                by=palcoY+66+j*62
                caixa(d,bx,by,68,56,(18,18,26,255),(70,70,90,255))
                circ(d,bx+34,by+28,17,(52,52,68,255)); circ(d,bx+34,by+28,9,(28,28,38,255))
    for lado in range(2):
        tx=898 if lado else 62
        rect(d,tx-7,300+oy,14,168,(16,26,20,255))
        circ(d,tx,262+oy,58,(16,26,20,255)); circ(d,tx-40,292+oy,40,(16,26,20,255))
        circ(d,tx+40,292+oy,40,(16,26,20,255))
        px=832 if lado else 128
        rect(d,px-3,252+oy,6,216,(40,42,54,255))
        circ(d,px,244+oy,22,(255,220,150,44)); circ(d,px,244+oy,10,(255,226,160,255))
    rect(d,0,468+oy,960,72,(30,32,46,255))
    elip(d,300,460+oy,360,52,(220,232,255,36))
    im.alpha_composite(ov); return ImageDraw.Draw(im,"RGBA")
def balao(d,x,y,fala):
    bx=min(880,max(80,x))
    caixa(d,bx-70,y-26,140,34,(245,245,250,235),(30,27,45,255))
    poly(d,[(x-8,y+8),(x+10,y+8),(x,y+24)],(245,245,250,235))
    texto(d,fala,bx,y-2,15,(30,27,45,255))

# 49 intro praca: Alex soca Mushi, amigos preocupados
im=Image.new("RGBA",(400,240),(5,3,16,255)); d=praca(im,0); chao=468
amigos=[0,1,2,3]; axs=[104,238,722,856]
falas=["Alex, calma!","Eita!","Carregando","Qua?!"]
for k,ax in enumerate(axs):
    sprite(im,amigos[k],22,ax,chao+4,196,esp=ax>=480)
for k,ax in enumerate(axs): balao(ImageDraw.Draw(im,"RGBA"),ax,chao-272+(k%2)*38,falas[k])
sprite(im,5,15,418,chao+4,242); sprite(im,4,21,612,chao+4,242,esp=True)
d=ImageDraw.Draw(im,"RGBA")
ix,iy=554,chao-218
for i in range(8):
    ang=i*0.7854+0.4
    linha(d,ix+math.cos(ang)*14,iy+math.sin(ang)*14,
          ix+math.cos(ang)*58,iy+math.sin(ang)*58,(255,236,150,255),2)
circ(d,ix,iy,17,(255,236,150,255)); texto(d,"POW!",ix+88,iy-34,30,GOLD)
texto(d,"ALEX x MUSHI",480,62,30,WHITE)
texto(d,"na praca, no show de metal",480,90,17,LILAC,b=False)
salvar(im,"49-intro-praca-soco.png")

# 50 intro camera sobe: lua + logo + APERTE START / 42 titulo
for nome in ["50-intro-camera-lua-start.png","42-titulo-luar.png"]:
    im=Image.new("RGBA",(400,240),(5,3,16,255)); d=praca(im,360)
    if nome.startswith("42"):
        d=ImageDraw.Draw(im,"RGBA"); rect(d,0,452,960,88,(4,2,12,60))
        for i in range(6):
            ax=118+i*145; sprite(im,i,0,ax,542,142,esp=ax>=480)
        logo(im,480,184,348); d=ImageDraw.Draw(im,"RGBA")
        texto(d,"By DarknessMetal7",480,374,21,LILAC,b=False)
        placa(d,340,392,280,54,True); texto(d,"APERTE START",480,430,32,WHITE)
        texto(d,"SELECT pontuacoes - parado entra a demonstracao",480,488,16,(205,190,230,255),b=False)
        texto(d,"versao 0.12.0",480,514,15,DIM,b=False)
    else:
        logo(im,480,238,400); d=ImageDraw.Draw(im,"RGBA")
        texto(d,"By DarknessMetal7",480,446,22,LILAC,b=False)
        placa(d,300,458,360,54,True); texto(d,"APERTE START",480,496,36,WHITE)
        texto(d,"botao pula a abertura",480,24,14,(200,180,230,170),b=False)
    salvar(im,nome)

# 51 tela de baixo: comandos do Darkness
im=Image.new("RGBA",(320,240),(10,6,34,255)); d=ImageDraw.Draw(im,"RGBA")
for yy in range(0,240,12):
    t=yy/240; d.rectangle([0,yy,320,yy+13],fill=(10+int(26*t*t),6+int(4*t),34-int(12*t),255))
d.ellipse([258,-4,326,64],fill=(139,92,246,40)); d.ellipse([272,10,312,50],fill=(196,164,250,120))
d.line([(0,64),(320,64)],fill=RED,width=2); d.line([(0,222),(320,222)],fill=PURPLE)
d.rectangle([6,6,64,64],fill=GOLD); d.rectangle([8,8,62,62],fill=(24,10,46,255))
sp=Image.open(RAIZ/"gfx/darkness_f29.png").convert("RGBA")
sp=sp.crop((round(sp.width*.12),0,round(sp.width*.88),round(sp.height*.36))).resize((50,50),Image.LANCZOS)
im.paste(sp,(10,10),sp); d=ImageDraw.Draw(im,"RGBA")
def tb(s,x,y,t,cor=WHITE,b=True,align="l"):
    f=ImageFont.truetype(F if b else FN,t); bb=d.textbbox((0,0),s,font=f)
    px=x-((bb[2]-bb[0])/2 if align=="c" else 0); d.text((px,y),s,font=f,fill=cor)
tb("Darkness Of The Moon",70,10,14); tb("Trevas - magia das trevas",70,30,11,LILAC,b=False)
tb("Skin: Trevas Profundas",70,46,11,GOLD,b=False)
tb("MOVIMENTOS DELE:",10,66,12,GOLD)
linhas=["A  Soco      B  Chute","X  TREVA: orbe das trevas (30)",
 "Cima+X  Teleporte das Trevas (20)","Frente+X  Garra das Trevas (20)",
 "Tras+X  Passo Sombrio invuln. (20)","Baixo+X  Golpe forte (50)",
 "Y  Taunt sombrio (+energia, provoca)","Aura roxa com 50+ de energia"]
for i,l in enumerate(linhas):
    tb(l,10,81+i*15,12,WHITE if i<2 else LILAC if i<6 else WHITE,b=False)
tb("Tempos: soco 6/4/12 chute 9/5/16 esp 14/6/22",10,201,11,(74,222,128,255),b=False)
tb("Frente frente corre, tras tras dash",10,214,10,(200,180,230,255),b=False)
tb("By DarknessMetal7",160,228,11,DIM,b=False,align="c")
im.convert("RGB").save(R/"51-tela-baixo-comandos.png"); print("51-tela-baixo-comandos.png")

# 52 banner + icone (tamanhos reais e ampliados)
banner=Image.open(RAIZ/"banner.png").convert("RGB")
icon=Image.open(RAIZ/"icon.png").convert("RGB")
im=Image.new("RGB",(560,440),(10,6,24)); d=ImageDraw.Draw(im)
im.paste(banner.resize((512,256),Image.NEAREST),(24,8))
d.text((24,270),"banner ampliado 2x",font=ImageFont.truetype(FN,13),fill=(216,180,254))
im.paste(icon.resize((96,96),Image.NEAREST),(24,292))
im.paste(banner,(150,292)); im.paste(icon,(430,316))
d.text((24,404),"banner 256x128 (ampliado) - icone 48x48 - tamanhos reais ao lado",
       font=ImageFont.truetype(FN,13),fill=(216,180,254))
im.save(R/"52-banner-icone-opcao1.png"); print("52-banner-icone-opcao1.png")
