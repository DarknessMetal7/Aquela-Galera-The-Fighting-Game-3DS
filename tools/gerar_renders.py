#!/usr/bin/env python3
# Renders Aquela Galera The Fighting Game 3DS 0.9.0 (400x240 + tela de baixo),
# espelhando main.c: frames grandes fieis do Mobile f00-f29
# (recortados, FR_FRAC/FR_DY de tools/frames_frac.json), cenarios
# pintados novos, HUD/menus/selecao/vitoria/comandos/creditos.
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, math
_FR=json.load(open(Path(__file__).parent/"frames_frac.json"))
RAIZ=Path(__file__).resolve().parent.parent
R=RAIZ/"renders";R.mkdir(exist_ok=True)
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
_im=[None]
def rect(d,x,y,w,h,cor):
    if len(cor)>3 and cor[3]<255 and _im[0] is not None:
        ov=Image.new("RGBA",(400,240),(0,0,0,0))
        ImageDraw.Draw(ov,"RGBA").rectangle([X(x),Y(y),X(x+w),Y(y+h)],fill=cor)
        _im[0].alpha_composite(ov)
    else: d.rectangle([X(x),Y(y),X(x+w),Y(y+h)],fill=cor)
def caixa(d,x,y,w,h,fundo,borda):
    d.rounded_rectangle([X(x),Y(y),X(x+w),Y(y+h)],radius=4,fill=fundo,outline=borda,width=2)
def elipse(d,x,y,w,h,cor):
    if len(cor)>3 and cor[3]<255 and _im[0] is not None:
        ov=Image.new("RGBA",(400,240),(0,0,0,0))
        ImageDraw.Draw(ov,"RGBA").ellipse([X(x),Y(y),X(x+w),Y(y+h)],fill=cor)
        _im[0].alpha_composite(ov)
    else: d.ellipse([X(x),Y(y),X(x+w),Y(y+h)],fill=cor)
def linha(d,x1,y1,x2,y2,cor,w=1): d.line([(X(x1),Y(y1)),(X(x2),Y(y2))],fill=cor,width=w)
def grade(im):
    d=ImageDraw.Draw(im,"RGBA")
    for yy in range(240):
        t=yy/240;d.line([(0,yy),(400,yy)],fill=(round(24-16*t),round(10-6*t),round(44-26*t),255))
    for x in range(0,961,80): linha(d,x,0,x,452,(139,92,246,42))
    for y in range(0,453,80): linha(d,0,y,960,y,(139,92,246,42))
    linha(d,0,452,960,452,(168,85,247,170),2)
    for i in range(-8,9): linha(d,480+i*60,452,480+i*150,540,(168,85,247,90))
def chamas(im,forca=1.0):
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
def sprite(im,quem,frame,cx,pes,altura,esp=False,tint=None,forca=0.0):
    # 0.7.0 frames recortados: mesma fracao/dy do spriteT
    pes=pes-altura*_FR["dy"][quem][frame]
    altura=altura*_FR["frac"][quem][frame]
    sp=Image.open(RAIZ/"gfx"/f"{quem}_f{frame:02d}.png").convert("RGBA")
    h=round(Y(altura));w=round(sp.width*Y(altura)/sp.height)
    sp=sp.resize((max(1,w),max(1,h)),Image.LANCZOS)
    if esp: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    if tint and forca>0:
        ov=Image.new("RGBA",sp.size,tint[:3]+(255,))
        ov.putalpha(sp.split()[3].point(lambda a:round(a*forca)))
        sp.alpha_composite(ov)
    if forca<0.2:
        sil=Image.new("RGBA",sp.size,(6,3,12,255));sil.putalpha(sp.split()[3])
        for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            im.paste(sil,(round(X(cx)-w/2)+dx,round(Y(pes)-h)+dy),sil)
    im.paste(sp,(round(X(cx)-w/2),round(Y(pes)-h)),sp)
def retrato(im,quem,x,y,w,h,esp=False):
    d=ImageDraw.Draw(im,"RGBA")
    rect(d,x-3,y-3,w+6,h+6,(178,186,205,255));rect(d,x-1,y-1,w+2,h+2,(52,40,84,255))
    caixa(d,x,y,w,h,(18,10,38,240),PURPLE)
    sp=Image.open(RAIZ/"gfx"/f"{quem}_f29.png").convert("RGBA")
    sp=sp.crop((round(sp.width*.12),0,round(sp.width*.88),round(sp.height*.36)))
    sp=sp.resize((round(X(w-6)),round(Y(h-6))),Image.LANCZOS)
    if esp: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp,(round(X(x+3)),round(Y(y+3))),sp)
def cenario(nome):
    im=Image.new("RGBA",(400,240),(4,3,10,255))
    bg=Image.open(RAIZ/"gfx"/nome).convert("RGBA")
    dw=round(400*1.16);dh=round(dw*bg.height/bg.width)
    im.paste(bg.resize((dw,dh),Image.LANCZOS),(-(dw-400)//2,-round((dh-240)*0.62)))
    d=ImageDraw.Draw(im,"RGBA")
    for i in range(8): rect(d,0,452+i*11,960,11,(0,0,0,8+i*5))
    rect(d,0,450,960,4,(255,220,150,110))
    for i in range(6):
        rect(d,i*10,0,10,540,(0,0,0,86-i*14));rect(d,960-(i+1)*10,0,10,540,(0,0,0,86-i*14))
    return im
def sombra(d,cx,cor=(170,90,255)):
    elipse(d,cx-88,440,176,24,cor+(34,))
    elipse(d,cx-76,442,152,21,(0,0,0,68));elipse(d,cx-50,445,100,16,(0,0,0,136))
    elipse(d,cx-30,448,60,11,(0,0,0,205))
def hud(im,n1,n2,q1,q2,hp1=0.82,hp2=0.55,en1=70,en2=45,extra="ARCADE 1/6"):
    d=ImageDraw.Draw(im,"RGBA")
    for i in range(7): rect(d,0,i*10,960,10,(3,2,12,150-i*20))
    for i in range(5): rect(d,0,540-(i+1)*9,960,9,(3,2,12,100-i*18))
    for idx,(frac,en) in enumerate([(hp1,en1),(hp2,en2)]):
        x=86 if idx==0 else 536;w=338;y=12;h=26;incl=18 if idx==0 else -18
        def par(xx,yy,ww,hh,ii,cor):
            pts=[(xx,yy+hh),(xx+ii,yy),(xx+ww,yy),(xx+ww-ii,yy+hh)]
            d.polygon([(X(a),Y(b)) for a,b in pts],fill=cor)
        par(x-4,y-4,w+8,h+8,incl,(178,186,205,255));par(x-2,y-2,w+4,h+4,incl,(40,34,58,255))
        par(x,y,w,h,incl,(74,12,16,255))
        fw=w*frac;fx=x if idx==0 else x+w-fw
        par(fx,y,fw,h*.38,incl*.38,(150,245,170,255));par(fx,y+h*.38,fw,h*.34,incl*.34,(62,205,105,255))
        par(fx,y+h*.72,fw,h*.28,incl*.28,(24,130,62,255))
        for i in range(1,10): rect(d,x+w*i/10-1,y,2,h,(0,0,0,80))
        ex=24 if idx==0 else 624;ew=312;ey=498;eh=28
        par(ex-4,ey-4,ew+8,eh+8,14 if idx==0 else -14,(150,162,190,255))
        par(ex,ey,ew,eh,14 if idx==0 else -14,(8,16,34,255))
        for seg in range(3):
            sx=ex+4+seg*(ew-8)/3;sw=(ew-8)/3-5;sf=min(1,max(0,en/100*3-seg))
            if sf>0:
                fillX=sx if idx==0 else sx+sw-sw*sf
                par(fillX,ey+4,sw*sf,eh-8,8,(255,196,48,255) if en>=50 else (56,189,248,255))
        rect(d,(ex+6 if idx==0 else ex+ew-156),ey+4,150,22,(3,2,12,175))
        texto(d,f"ENERGIA {en}",(ex+14 if idx==0 else ex+ew-14),ey+22,17,WHITE,"l" if idx==0 else "r")
    rect(d,442,4,76,54,(178,186,205,255));caixa(d,446,8,68,46,(8,5,20,235),GOLD)
    texto(d,"47",480,48,38,WHITE)
    retrato(im,q1,12,8,56,56);retrato(im,q2,892,8,56,56,True)
    d=ImageDraw.Draw(im,"RGBA")
    rect(d,76,42,348,24,(5,3,16,165));rect(d,536,42,348,24,(5,3,16,165))
    texto(d,n1,84,62,23,WHITE,"l");texto(d,n2,876,62,23,WHITE,"r")
    texto(d,extra,84,88,16,GOLD,"l")
CHARS=["darkness","batuta","nuscas","piu","mushi","alex"]
im=Image.new("RGBA",(400,240),(5,3,10,255));grade(im);chamas(im);logo(im,208,380)
for k,q in enumerate(CHARS): sprite(im,q,k%3,110+k*148,545,205,k>=3,tint=(30,20,50),forca=0.38)
d=ImageDraw.Draw(im,"RGBA")
texto(d,"By DarknessMetal7",480,424,22,LILAC,b=False)
texto(d,"APERTE A PARA COMECAR",480,468,40,GOLD)
texto(d,"SELECT pontuacoes - parado entra a demonstracao",480,494,15,DIM,b=False)
texto(d,"versao 0.9.0",480,520,17,DIM,b=False)
im.convert("RGB").save(R/"00-titulo.png")
im=Image.new("RGBA",(400,240),(5,3,10,255));grade(im);chamas(im,.72);logo(im,74,150)
d=ImageDraw.Draw(im,"RGBA");texto(d,"By DarknessMetal7",480,160,17,LILAC,b=False)
itens=[("ARCADE","venca todos + chefao"),("3 CONTRA 3","times estilo KOF"),
 ("VERSUS","escolha o oponente"),("2 JOGADORES","contra um amigo"),
 ("TREINO","aprenda os golpes"),("PONTUACOES","recordes"),
 ("OPCOES","tempo, som e cenario"),("CREDITOS","quem fez o jogo")]
for i,(nome,desc) in enumerate(itens):
    y=166+i*40;sel=i==0;pts=[(262,y),(722,y),(700,y+33),(240,y+33)]
    d.polygon([(X(a),Y(b)) for a,b in pts],fill=(88,36,150,235) if sel else (20,10,38,215),
              outline=GOLD if sel else (120,84,190,255),width=2)
    if sel: texto(d,">",292,y+27,26,GOLD)
    texto(d,nome,322,y+27,26,WHITE if sel else (220,210,245,255),"l")
    texto(d,desc,688,y+25,16,(240,220,255,255) if sel else (170,155,205,255),"r",b=False)
texto(d,"versao 0.9.0",480,520,16,DIM,b=False)
im.convert("RGB").save(R/"01-menu.png")
im=Image.new("RGBA",(400,240),(5,3,16,255));_im[0]=im;d=ImageDraw.Draw(im,"RGBA")
for yy in range(240):
    t=yy/240;d.line([(0,yy),(400,yy)],fill=(round(18-13*t),round(14-11*t),round(48-32*t),255))
elipse(d,16,80,244,430,(168,85,247,52));elipse(d,700,80,244,430,(239,68,68,44))
rect(d,0,452,960,88,(10,5,26,130));rect(d,0,452,960,3,(168,85,247,200))
elipse(d,48,482,180,20,(0,0,0,175));elipse(d,732,482,180,20,(0,0,0,175))
sprite(im,"darkness",1,138,492,392);sprite(im,"batuta",2,822,492,392,True)
d=ImageDraw.Draw(im,"RGBA")
caixa(d,424,8,112,30,(12,6,28,220),PURPLE);texto(d,"= VOLTAR",480,29,17,WHITE)
texto(d,"ARCADE",480,102,15,LILAC,b=False)
texto(d,"COSTUME",14,24,15,GOLD,"l");texto(d,"Trevas Profundas",14,72,15,LILAC,"l",b=False)
rect(d,14,30,236,22,GOLD);texto(d,"01 / 05",132,47,18,(30,16,8,255))
texto(d,"COSTUME CPU",946,24,15,PINK,"r");texto(d,"Classic",946,72,15,LILAC,"r",b=False)
rect(d,710,30,236,22,RED);texto(d,"01 / 05",828,47,18,WHITE)
for x0,cor in [(6,GOLD),(690,PINK)]:
    rect(d,x0,428,264,44,(8,4,24,195));rect(d,x0,428,264,3,cor);rect(d,x0,469,264,3,cor)
texto(d,"DARKNESS",138,462,38,WHITE);texto(d,"BATUTA",822,462,38,WHITE)
texto(d,"Of The Moon - Magia das Trevas",138,488,13,LILAC,b=False)
texto(d,"O Barbudo - Death Metal Punk",822,488,13,LILAC,b=False)
idx=0
for li,colunas in enumerate([6,10,10,6]):
    larg=colunas*38+(colunas-1)*2;x0=480-larg/2;y0=150+li*66
    for coluna in range(colunas):
        x=x0+coluna*40
        if idx<6:
            rect(d,x,y0,38,64,(24,10,46,255))
            sp=Image.open(RAIZ/"gfx"/f"{CHARS[idx]}_f29.png").convert("RGBA")
            sp=sp.crop((round(sp.width*.12),0,round(sp.width*.88),round(sp.height*.44)))
            sp=sp.resize((round(X(36)),round(Y(62))),Image.LANCZOS)
            im.paste(sp,(round(X(x+1)),round(Y(y0+1))),sp);d=ImageDraw.Draw(im,"RGBA")
            d.rectangle([X(x),Y(y0),X(x+38),Y(y0+64)],outline=(220,228,255,220),width=1)
            if idx==0:
                d.rectangle([X(x-2),Y(y0-2),X(x+40),Y(y0+66)],outline=GOLD,width=2)
                rect(d,x,y0,20,16,GOLD);texto(d,"1P",x+10,y0+13,11,(30,16,8,255))
            if idx==1:
                d.rectangle([X(x-2),Y(y0-2),X(x+40),Y(y0+66)],outline=PINK,width=2)
                rect(d,x+18,y0,20,16,RED);texto(d,"2P",x+28,y0+13,11,WHITE)
        elif idx==6:
            rect(d,x,y0,38,64,(3,1,10,245))
            d.rectangle([X(x),Y(y0),X(x+38),Y(y0+64)],outline=RED,width=1)
            texto(d,"?",x+19,y0+43,30,(235,60,60,255))
        else:
            rect(d,x,y0,38,64,(10,8,30,205))
            d.rectangle([X(x),Y(y0),X(x+38),Y(y0+64)],outline=(180,190,255,140),width=1)
            texto(d,"?",x+19,y0+43,30,(167,139,250,200))
        idx+=1
texto(d,"VS",480,438,28,GOLD)
caixa(d,370,472,220,46,(109,40,217,255),GOLD);texto(d,"LUTAR! >",480,503,24,WHITE)
texto(d,"versao 0.9.0",480,533,12,DIM,b=False)
im.convert("RGB").save(R/"02-selecao.png")
def luta(nome_bg,arquivo,q1,f1,q2,f2,n1,n2,combo=None):
    im=cenario(nome_bg);_im[0]=im;d=ImageDraw.Draw(im,"RGBA")
    sombra(d,315);sombra(d,655,(255,150,50))
    sprite(im,q2,f2,655,452,373,True);sprite(im,q1,f1,315,452,354)
    d=ImageDraw.Draw(im,"RGBA")
    if combo: texto(d,combo,120,150,34,GOLD,"l")
    hud(im,n1,n2,q1,q2);im.convert("RGB").save(R/arquivo)
luta("cenario_bar.png","03-luta.png","darkness",15,"batuta",20,"DARKNESS","BATUTA","3 HITS!")
luta("cenario_terror.png","20-luta-terror.png","piu",19,"nuscas",22,"PIU","NUSCAS")
luta("cenario_treino.png","21-luta-treino.png","mushi",17,"alex",20,"MUSHI","ALEX","2 HITS!")
im=cenario("cenario_bar.png");_im[0]=im;d=ImageDraw.Draw(im,"RGBA");rect(d,0,0,960,540,(0,0,0,165))
sprite(im,"mushi",28,480,340,300);d=ImageDraw.Draw(im,"RGBA")
rect(d,180,36,600,126,(5,3,16,175));texto(d,"VITORIA",480,84,40,GOLD);texto(d,"MUSHI SALES MUSHIMBA",480,118,36,WHITE)
texto(d,"Talento venceu o drama: bla-bla!",480,150,22,(255,230,120,255))
caixa(d,280,362,400,62,(109,40,217,255),GOLD);texto(d,"REVANCHE (A)",480,403,32,WHITE)
caixa(d,340,438,280,54,(20,10,38,220),PURPLE);texto(d,"MENU (B)",480,475,30,WHITE)
im.convert("RGB").save(R/"04-vitoria.png")
im=cenario("cenario_treino.png");_im[0]=im;d=ImageDraw.Draw(im,"RGBA");rect(d,0,0,960,540,(0,0,0,170))
caixa(d,90,54,780,432,(14,7,30,238),GOLD);texto(d,"COMANDOS",480,102,42,GOLD)
linhas=["D-pad anda/pula/abaixa - tras defende","A soco - B chute - X especial - Y taunt",
 "PIU pato/preguica, MUSHI bla-bla/drama","Frente frente corre - tras tras dash",
 "Baixo+X golpe forte (50) - Cima+X unico","Frente+X / Tras+X direcionais",
 "BATUTA death metal/punk - PIU rap e mordomia","MUSHI talento/codigo - ALEX dramatico",
 "NUSCAS programador: faz o que pode, carregando"]
for i,l in enumerate(linhas): texto(d,l,480,150+i*38,22,WHITE if i%2==0 else LILAC,b=False)
im.convert("RGB").save(R/"05-comandos.png")
im=Image.new("RGBA",(640,720),(10,6,24,255));d=ImageDraw.Draw(im,"RGBA")
exemplos=[("darkness","DARKNESS OF THE MOON","Of The Moon - Magia das Trevas","Y  Taunt sombrio (+energia)"),
 ("batuta","BATUTA, O BARBUDO","O Barbudo - Death Metal Punk","Y  Taunt gutural (+energia)"),
 ("nuscas","NUSCAS SAMAMBAIA","Samambaia - Serio, Lerdo, Programador","Y  Taunt serio: carregando..."),
 ("piu","PIU POI PANGUA","Poi Pangua - Rap, Beat e Mordomia","Y  Taunt rima/pato/preguica"),
 ("mushi","MUSHI SALES MUSHIMBA","Sales Mushimba - Talento, Drama e Bla-Bla","Y  Taunt bla-bla, birra e drama"),
 ("alex","ALEX FREIRE","Freire - Dramatico, Estressa do Nada","Y  Taunt dramatico: tchan!")]
for i,(q,nome,sub,taunt) in enumerate(exemplos):
    x0,y0=(i%2)*320,(i//2)*240
    sp=Image.open(RAIZ/"gfx"/f"{q}_f29.png").convert("RGBA")
    sp=sp.crop((round(sp.width*.12),0,round(sp.width*.88),round(sp.height*.36)))
    sp=sp.resize((50,50),Image.LANCZOS);im.paste(sp,(x0+10,y0+10),sp)
    d=ImageDraw.Draw(im,"RGBA")
    d.text((x0+70,y0+10),nome,font=ImageFont.truetype(F,15),fill=WHITE)
    d.text((x0+70,y0+32),sub,font=ImageFont.truetype(FN,11),fill=LILAC)
    for j,l in enumerate(["A  Soco      B  Chute","X  Especial (30)","Cima+X  Unico (20)",
                          "Frente+X / Tras+X","Baixo+X  Golpe forte (50)",taunt]):
        d.text((x0+12,y0+78+j*24),l,font=ImageFont.truetype(FN,13),fill=WHITE)
im.convert("RGB").save(R/"06-tela-baixo.png")
rot=["idle","idle","idle","andar","andar","andar","andar","correr","correr","correr","correr",
 "pular","pular","pular","socoA","soco","chuteA","chute","espA","esp","hit","hit","block",
 "agach","cair","chao","levant","taunt","vitoria","retrato"]
im=Image.new("RGBA",(15*110,12*190+40),(14,10,26,255));d=ImageDraw.Draw(im,"RGBA")
d.text((16,10),"AQUELA GALERA 3DS 0.9.0 - FRAMES GRANDES FIEIS DO MOBILE (30 POR LUTADOR, 208PX)",
       font=ImageFont.truetype(F,20),fill=WHITE)
for r,q in enumerate(CHARS):
    for k in range(30):
        sp=Image.open(RAIZ/"gfx"/f"{q}_f{k:02d}.png").convert("RGBA")
        alt=160*_FR["frac"][q][k];esc=alt/sp.height
        sp=sp.resize((max(1,round(sp.width*esc)),round(alt)),Image.LANCZOS)
        x,y=(k%15)*110,40+(r*2+k//15)*190
        base=y+184-round(160*_FR["dy"][q][k])
        im.paste(sp,(x+55-sp.width//2,base-sp.height),sp)
        d.text((x+3,y+4),rot[k],font=ImageFont.truetype(F,11),fill=GOLD)
        d.text((x+62,y+4),q[:4],font=ImageFont.truetype(F,11),fill=LILAC)
im.convert("RGB").save(R/"18-frames.png")
im=Image.new("RGBA",(400,240),(5,3,10,255));grade(im);chamas(im,.5);logo(im,80,150)
d=ImageDraw.Draw(im,"RGBA");texto(d,"CREDITOS",480,190,36,GOLD)
for i,l in enumerate(["Aquela Galera - por DarknessMetal7",
  "Darkness Of The Moon - Batuta, O Barbudo (death metal/punk)",
  "Nuscas Samambaia (programador) - Piu Poi Pangua (rap/mordomia)",
  "Mushi Sales Mushimba (talento/codigo) - Alex Freire (dramatico)",
  "Assombrado, O Chefao - arte e sons originais nossos"]):
    texto(d,l,480,240+i*44,20,WHITE if i==0 else LILAC,b=False)
im.convert("RGB").save(R/"19-creditos.png")
print("renders base gerados")

# ---- 0.6.0 fluxo arcade: splash, VS, pontuacoes, ending, attract ----
im=Image.new("RGBA",(400,240),(5,3,10,255));grade(im);chamas(im);logo(im,215,400)
for k,q in enumerate(CHARS): sprite(im,q,k%3,110+k*148,545,205,k>=3,tint=(30,20,50),forca=0.38)
d=ImageDraw.Draw(im,"RGBA");rect(d,280,420,400,72,(5,3,16,190));texto(d,"By DarknessMetal7",480,448,30,LILAC,b=False)
texto(d,"versao 0.9.0",480,482,18,DIM,b=False)
im.convert("RGB").save(R/"22-splash.png")
im=Image.new("RGBA",(400,240),(5,3,10,255));grade(im);chamas(im,.85);_im[0]=im
d=ImageDraw.Draw(im,"RGBA")
d.polygon([(X(0),Y(0)),(X(560),Y(0)),(X(400),Y(540))],fill=(88,36,150,120))
d.polygon([(X(560),Y(0)),(X(960),Y(0)),(X(960),Y(540)),(X(400),Y(540))],fill=(120,20,30,110))
linha(d,560,0,400,540,GOLD,2)
elipse(d,120,84,260,368,(170,90,255,44));elipse(d,580,84,260,368,(255,150,50,44))
sprite(im,"darkness",1,250,452,370);sprite(im,"batuta",1,710,452,370,True)
d=ImageDraw.Draw(im,"RGBA")
for cx,nome,tit in [(250,"DARKNESS OF THE MOON","Magia das Trevas"),(710,"BATUTA, O BARBUDO","Death Metal Punk")]:
    rect(d,cx-190,452,380,58,(5,3,16,205));texto(d,nome,cx,486,27,WHITE);texto(d,tit,cx,506,16,LILAC,b=False)
texto(d,"VS",480,292,110,GOLD);texto(d,"ARCADE - LUTA 1/6",480,70,30,GOLD)
texto(d,"USINA DO METAL",480,104,20,LILAC,b=False);texto(d,"PONTOS 000000",480,140,22,GOLD)
texto(d,"A pula",480,532,15,DIM,b=False)
im.convert("RGB").save(R/"23-vs.png")
im=Image.new("RGBA",(400,240),(5,3,10,255));grade(im);chamas(im,.6);_im[0]=im
d=ImageDraw.Draw(im,"RGBA");texto(d,"PONTUACOES",480,66,52,GOLD)
texto(d,"MELHORES DO ARCADE",480,96,19,LILAC,b=False)
placar=[("darkness","DARKNESS",52340,True),("batuta","BATUTA",42000,False),
 ("mushi","MUSHI",35000,False),("alex","ALEX",28000,False),
 ("nuscas","NUSCAS",22000,False),("piu","PIU",16000,False),
 (None,"ASSOMBRADO",10000,False),("darkness","DARKNESS",5000,False)]
for i,(q,nome,pt,novo) in enumerate(placar):
    y=112+i*46;caixa(d,190,y,580,40,(109,40,217,240) if novo else (18,10,38,220),
                      GOLD if novo else (91,55,160,255))
    texto(d,str(i+1),222,y+29,24,GOLD if i==0 else (200,180,230,255))
    if q: retrato(im,q,248,y+3,34,34)
    else:
        d=ImageDraw.Draw(im,"RGBA");rect(d,248,y+3,34,34,(3,1,10,255))
        linha(d,256,y+20,274,y+14,(255,70,70,255),2)
    d=ImageDraw.Draw(im,"RGBA");texto(d,nome,296,y+29,24,WHITE,"l")
    texto(d,f"{pt:06d}",742,y+29,24,GOLD if novo else LILAC,"r")
texto(d,"NOVO RECORDE!",480,498,24,GOLD);texto(d,"A/B volta",480,534,16,DIM,b=False)
im.convert("RGB").save(R/"24-pontuacoes.png")
im=Image.new("RGBA",(400,240),(5,3,10,255));grade(im);chamas(im,.8);_im[0]=im
d=ImageDraw.Draw(im,"RGBA");elipse(d,310,60,340,400,(249,115,22,36))
sprite(im,"darkness",28,480,420,320)
d=ImageDraw.Draw(im,"RGBA");rect(d,120,24,720,104,(5,3,16,190))
texto(d,"FINAL",480,68,44,GOLD);texto(d,"DARKNESS OF THE MOON",480,104,30,WHITE)
rect(d,90,424,780,116,(5,3,16,215))
for i,l in enumerate(["A lua cheia olha o campeao em silencio.",
  "As trevas guardam a Usina do Metal.",
  "Darkness Of The Moon venceu a sombra."]):
    texto(d,l,480,456+i*26,21,(240,230,255,255),b=False)
texto(d,"PONTOS FINAIS: 052340",480,412,24,GOLD)
texto(d,"APERTE A - PONTUACOES",480,532,17,LILAC,b=False)
im.convert("RGB").save(R/"25-ending.png")
im=cenario("cenario_bar.png");_im[0]=im;d=ImageDraw.Draw(im,"RGBA")
sombra(d,300);sombra(d,660,(255,150,50))
sprite(im,"darkness",15,300,452,350);sprite(im,"batuta",20,660,452,373,True)
hud(im,"DARKNESS","BATUTA","darkness","batuta",extra="DEMONSTRACAO")
d=ImageDraw.Draw(im,"RGBA");rect(d,0,452,960,44,(5,3,16,205))
texto(d,"DEMONSTRACAO - APERTE A PARA JOGAR",480,484,26,GOLD)
im.convert("RGB").save(R/"26-attract.png")
print("renders 0.9.0 gerados")
