#!/usr/bin/env python3
"""Pranchas de conceito: personagens e cenários originais (desenho por código)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

BASE = os.path.expanduser("~/workspace/jogo-luta-3ds/opcoes")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(sz, bold=True): return ImageFont.truetype(FB if bold else FR, sz)

BG=(14,8,28); PANEL=(34,20,64); LINE=(123,63,228); TXT=(240,235,255); SUB=(190,175,225)

def center(d, cx, y, s, f, fill=TXT):
    w=d.textlength(s,font=f); d.text((cx-w/2,y),s,font=f,fill=fill)

def outline(d, box, r=14, fill=PANEL, line=LINE, w=3):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=line, width=w)

# ---------- personagens (silhuetas originais por formas) ----------
def char_kael(d,cx,cy,s):  # equilibrado, capuz roxo, esfera de energia
    d.polygon([(cx-38*s,cy+70*s),(cx,cy-78*s),(cx+38*s,cy+70*s)],fill=(90,45,180))
    d.ellipse([cx-26*s,cy-58*s,cx+26*s,cy-6*s],fill=(240,205,170))
    d.pieslice([cx-30*s,cy-66*s,cx+30*s,cy-10*s],180,360,fill=(60,25,120))
    d.ellipse([cx-14*s,cy-38*s,cx-4*s,cy-28*s],fill=(30,20,50)); d.ellipse([cx+5*s,cy-38*s,cx+15*s,cy-28*s],fill=(30,20,50))
    d.rectangle([cx-20*s,cy+8*s,cx+20*s,cy+18*s],fill=(255,200,60))
    d.ellipse([cx+34*s,cy-2*s,cx+66*s,cy+30*s],fill=(120,220,255),outline=(255,255,255),width=max(2,int(3*s)))
    d.line([cx-34*s,cy+20*s,cx-52*s,cy+48*s],fill=(90,45,180),width=int(13*s))

def char_lina(d,cx,cy,s):  # espadachim rápida, cabelo ciano, katana
    d.polygon([(cx-26*s,cy+72*s),(cx-18*s,cy-8*s),(cx+18*s,cy-8*s),(cx+30*s,cy+72*s)],fill=(20,140,160))
    d.ellipse([cx-24*s,cy-60*s,cx+24*s,cy-12*s],fill=(245,215,185))
    d.pieslice([cx-28*s,cy-68*s,cx+28*s,cy-16*s],180,360,fill=(40,220,230))
    d.polygon([(cx+16*s,cy-62*s),(cx+44*s,cy-30*s),(cx+22*s,cy-34*s)],fill=(40,220,230))
    d.ellipse([cx-13*s,cy-40*s,cx-4*s,cy-31*s],fill=(25,30,60)); d.ellipse([cx+5*s,cy-40*s,cx+14*s,cy-31*s],fill=(25,30,60))
    d.line([cx+24*s,cy+22*s,cx+78*s,cy-34*s],fill=(225,235,245),width=int(7*s))
    d.line([cx+18*s,cy+28*s,cx+30*s,cy+16*s],fill=(60,40,30),width=int(9*s))

def char_bruto(d,cx,cy,s):  # peso-pesado agarrador
    d.ellipse([cx-52*s,cy-20*s,cx+52*s,cy+74*s],fill=(200,95,35))
    d.ellipse([cx-30*s,cy-72*s,cx+30*s,cy-16*s],fill=(235,190,150))
    d.rectangle([cx-30*s,cy-74*s,cx+30*s,cy-58*s],fill=(70,45,30))
    d.ellipse([cx-16*s,cy-50*s,cx-5*s,cy-40*s],fill=(35,25,20)); d.ellipse([cx+6*s,cy-50*s,cx+17*s,cy-40*s],fill=(35,25,20))
    d.arc([cx-14*s,cy-42*s,cx+14*s,cy-20*s],15,165,fill=(120,60,35),width=int(4*s))
    d.ellipse([cx-78*s,cy-6*s,cx-44*s,cy+34*s],fill=(220,120,50)); d.ellipse([cx+44*s,cy-6*s,cx+78*s,cy+34*s],fill=(220,120,50))
    d.rectangle([cx-34*s,cy+34*s,cx+34*s,cy+46*s],fill=(60,40,25)); d.rectangle([cx-10*s,cy+34*s,cx+10*s,cy+46*s],fill=(255,205,70))

def char_nox(d,cx,cy,s):  # sombra furtiva, orelhas, garras
    d.polygon([(cx-24*s,cy-46*s),(cx-34*s,cy-88*s),(cx-6*s,cy-60*s)],fill=(35,25,60))
    d.polygon([(cx+24*s,cy-46*s),(cx+34*s,cy-88*s),(cx+6*s,cy-60*s)],fill=(35,25,60))
    d.ellipse([cx-28*s,cy-62*s,cx+28*s,cy-8*s],fill=(45,35,80))
    d.ellipse([cx-16*s,cy-42*s,cx-5*s,cy-30*s],fill=(255,215,70)); d.ellipse([cx+6*s,cy-42*s,cx+17*s,cy-30*s],fill=(255,215,70))
    d.polygon([(cx-30*s,cy+72*s),(cx-20*s,cy-6*s),(cx+20*s,cy-6*s),(cx+30*s,cy+72*s)],fill=(55,40,95))
    d.ellipse([cx-8*s,cy+16*s,cx+8*s,cy+32*s],fill=(170,90,255))
    for i in range(3):
        d.line([cx+40*s,cy+30*s+i*9*s,cx+70*s,cy+18*s+i*9*s],fill=(230,230,240),width=int(4*s))
    d.arc([cx-70*s,cy+20*s,cx-20*s,cy+78*s],90,270,fill=(45,35,80),width=int(10*s))

def char_pirra(d,cx,cy,s):  # pirata do canhão
    d.polygon([(cx-28*s,cy+72*s),(cx-20*s,cy-6*s),(cx+20*s,cy-6*s),(cx+28*s,cy+72*s)],fill=(165,40,55))
    d.ellipse([cx-25*s,cy-58*s,cx+25*s,cy-10*s],fill=(240,200,160))
    d.pieslice([cx-38*s,cy-76*s,cx+38*s,cy-28*s],180,360,fill=(40,35,45))
    d.rectangle([cx-38*s,cy-54*s,cx+38*s,cy-46*s],fill=(40,35,45))
    d.ellipse([cx-8*s,cy-72*s,cx+8*s,cy-58*s],fill=(245,245,245))
    d.ellipse([cx+4*s,cy-42*s,cx+15*s,cy-32*s],fill=(30,25,25))
    d.line([cx-22*s,cy-48*s,cx+2*s,cy-30*s],fill=(20,20,20),width=int(5*s))
    d.rectangle([cx+30*s,cy+18*s,cx+76*s,cy+42*s],fill=(70,70,85)); d.ellipse([cx+62*s,cy+14*s,cx+84*s,cy+46*s],fill=(45,45,60))
    d.ellipse([cx-4*s,cy+14*s,cx+8*s,cy+26*s],fill=(255,205,70))

def char_yara(d,cx,cy,s):  # maga elemental
    d.polygon([(cx-40*s,cy+74*s),(cx,cy-30*s),(cx+40*s,cy+74*s)],fill=(200,60,140))
    d.ellipse([cx-24*s,cy-62*s,cx+24*s,cy-14*s],fill=(250,220,195))
    d.polygon([(cx-34*s,cy-52*s),(cx+6*s,cy-96*s),(cx+34*s,cy-52*s)],fill=(120,40,160))
    d.ellipse([cx-36*s,cy-58*s,cx+36*s,cy-44*s],fill=(90,30,130))
    d.ellipse([cx-13*s,cy-42*s,cx-4*s,cy-33*s],fill=(60,25,80)); d.ellipse([cx+5*s,cy-42*s,cx+14*s,cy-33*s],fill=(60,25,80))
    d.line([cx+34*s,cy+64*s,cx+52*s,cy-44*s],fill=(120,80,45),width=int(6*s))
    d.polygon([(cx+52*s,cy-78*s),(cx+66*s,cy-50*s),(cx+52*s,cy-34*s),(cx+38*s,cy-50*s)],fill=(255,170,60),outline=(255,240,200))
    d.ellipse([cx-52*s,cy+6*s,cx-30*s,cy+28*s],fill=(90,200,255))

def char_robo(d,cx,cy,s):  # robô elétrico
    d.rounded_rectangle([cx-34*s,cy-8*s,cx+34*s,cy+58*s],radius=int(12*s),fill=(90,105,135))
    d.rounded_rectangle([cx-30*s,cy-66*s,cx+30*s,cy-12*s],radius=int(14*s),fill=(140,160,190))
    d.line([cx,cy-66*s,cx,cy-86*s],fill=(140,160,190),width=int(5*s)); d.ellipse([cx-7*s,cy-98*s,cx+7*s,cy-84*s],fill=(255,220,60))
    d.rounded_rectangle([cx-20*s,cy-52*s,cx+20*s,cy-30*s],radius=int(8*s),fill=(15,25,45))
    d.ellipse([cx-14*s,cy-47*s,cx-5*s,cy-38*s],fill=(80,230,255)); d.ellipse([cx+6*s,cy-47*s,cx+15*s,cy-38*s],fill=(80,230,255))
    d.polygon([(cx+2*s,cy+6*s),(cx-12*s,cy+30*s),(cx-1*s,cy+30*s),(cx-6*s,cy+48*s),(cx+14*s,cy+22*s),(cx+3*s,cy+22*s)],fill=(255,220,60))
    d.ellipse([cx-58*s,cy+2*s,cx-36*s,cy+26*s],fill=(110,125,155)); d.ellipse([cx+36*s,cy+2*s,cx+58*s,cy+26*s],fill=(110,125,155))
    d.rectangle([cx-26*s,cy+58*s,cx-8*s,cy+74*s],fill=(70,85,115)); d.rectangle([cx+8*s,cy+58*s,cx+26*s,cy+74*s],fill=(70,85,115))

def char_flora(d,cx,cy,s):  # lutadora planta, chicote de vinha
    d.polygon([(cx-30*s,cy+74*s),(cx-16*s,cy-6*s),(cx+16*s,cy-6*s),(cx+30*s,cy+74*s)],fill=(45,150,80))
    d.ellipse([cx-24*s,cy-60*s,cx+24*s,cy-12*s],fill=(245,215,180))
    for ang in range(-70,75,28):
        x=cx+30*s*math.sin(math.radians(ang)); y=cy-58*s-16*s*math.cos(math.radians(ang))
        d.ellipse([x-13*s,y-9*s,x+13*s,y+9*s],fill=(255,120,170))
    d.ellipse([cx-8*s,cy-72*s,cx+8*s,cy-56*s],fill=(255,220,80))
    d.ellipse([cx-13*s,cy-42*s,cx-4*s,cy-33*s],fill=(35,60,35)); d.ellipse([cx+5*s,cy-42*s,cx+14*s,cy-33*s],fill=(35,60,35))
    pts=[(cx+30*s+ i*7*s, cy+26*s+22*s*math.sin(i/2.2)) for i in range(9)]
    d.line(pts,fill=(60,180,95),width=int(6*s))
    d.ellipse([pts[-1][0]-8*s,pts[-1][1]-8*s,pts[-1][0]+8*s,pts[-1][1]+8*s],fill=(255,120,170))

FIGHTERS=[
 ("KAEL","Lutador equilibrado","Projétil + recuperação versátil",char_kael),
 ("LINA","Espadachim rápida","Alcance de lâmina, combos velozes",char_lina),
 ("BRUTO","Peso-pesado agarrador","Lento, dano e agarrão fortes",char_bruto),
 ("NOX","Sombra furtiva","Velocidade e ataques surpresa",char_nox),
 ("PIRRA","Pirata do canhão","Projéteis pesados de longe",char_pirra),
 ("YARA","Maga elemental","Magia forte, corpo frágil",char_yara),
 ("VOLT","Robô elétrico","Choques e controle de espaço",char_robo),
 ("FLORA","Guardiã da floresta","Chicote de vinha, alcance longo",char_flora),
]

W,H=1600,980
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
center(d,W/2,28,"OPÇÕES DE PERSONAGENS — JOGO DE LUTA 3DS",font(40))
center(d,W/2,82,"Personagens 100% originais nossos • escolha os que achar mais legais",font(24,False),SUB)
cw,ch=370,390
for i,(name,arch,style,fn) in enumerate(FIGHTERS):
    x=30+(i%4)*(cw+18); y=130+(i//4)*(ch+18)
    outline(d,[x,y,x+cw,y+ch])
    d.ellipse([x+cw/2-95,y+18,x+cw/2+95,y+208],fill=(52,32,96))
    fn(d,x+cw/2,y+118,1.05)
    center(d,x+cw/2,y+232,name,font(34))
    center(d,x+cw/2,y+278,arch,font(23), (200,170,255))
    center(d,x+cw/2,y+318,style,font(20,False),SUB)
img.save(f"{BASE}/personagens.png")
print("personagens ok")

# ---------- cenários ----------
def arena(d,box,kind):
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0
    if kind==0: sky=(30,16,70); plat=(95,60,170); top=(180,140,255); acc=(255,205,90)
    elif kind==1: sky=(16,42,84); plat=(70,110,160); top=(150,215,255); acc=(255,170,80)
    else: sky=(10,52,44); plat=(45,120,80); top=(140,240,170); acc=(255,130,190)
    d.rounded_rectangle(box,radius=16,fill=sky,outline=LINE,width=3)
    # lua/sol + estrelas/pontos
    d.ellipse([x1-110,y0+26,x1-46,y0+90],fill=acc)
    for i in range(26):
        px=x0+24+(i*67)%int(w-48); py=y0+22+(i*41)%int(h*0.45)
        d.ellipse([px,py,px+4,py+4],fill=(235,230,255))
    def platform(px,py,pw):
        d.rounded_rectangle([px,py,px+pw,py+20],radius=8,fill=plat)
        d.rectangle([px,py,px+pw,py+6],fill=top)
    if kind==0:  # ilha eclipse: base larga + 2 laterais + topo
        platform(x0+w*0.16,y1-96,w*0.68); platform(x0+w*0.08,y1-196,w*0.26); platform(x0+w*0.66,y1-196,w*0.26); platform(x0+w*0.37,y1-282,w*0.26)
        d.polygon([(x0+w*0.30,y1-76),(x0+w*0.70,y1-76),(x0+w*0.5,y1-18)],fill=plat)
    elif kind==1:  # porto celeste: navios/plataformas desencontradas
        platform(x0+w*0.06,y1-110,w*0.34); platform(x0+w*0.60,y1-110,w*0.34); platform(x0+w*0.33,y1-216,w*0.34); platform(x0+w*0.40,y1-312,w*0.20)
        d.line([x0+w*0.23,y1-110,x0+w*0.23,y1-250],fill=(150,110,70),width=7)
        d.polygon([(x0+w*0.23,y1-250),(x0+w*0.23,y1-180),(x0+w*0.36,y1-196)],fill=(245,240,225))
    else:  # floresta: troncos e copas
        platform(x0+w*0.18,y1-92,w*0.64); platform(x0+w*0.05,y1-200,w*0.28); platform(x0+w*0.67,y1-200,w*0.28)
        for px in (x0+w*0.10,x0+w*0.84):
            d.rectangle([px,y1-200,px+22,y1-60],fill=(95,65,40))
            d.ellipse([px-46,y1-300,px+68,y1-196],fill=(35,110,65))
    # lutadores de referência (silhuetas)
    for fx,col in [(0.38,(200,170,255)),(0.60,(120,230,255))]:
        cx,cy=x0+w*fx,y1-140
        d.ellipse([cx-13,cy-42,cx+13,cy-16],fill=col); d.rectangle([cx-11,cy-16,cx+11,cy+22],fill=col)

ARENAS=[
 ("ILHA DO ECLIPSE","Base larga + plataformas laterais e topo","Clássica e equilibrada p/ competitivo"),
 ("PORTO CELESTE","Plataformas desencontradas + mastro","Movimentação e perseguição aérea"),
 ("FLORESTA VIVA","Copas laterais + base central","Controle de espaço e recuperação"),
]
W2,H2=1600,760
img=Image.new("RGB",(W2,H2),BG); d=ImageDraw.Draw(img)
center(d,W2/2,28,"OPÇÕES DE CENÁRIO — JOGO DE LUTA 3DS",font(40))
center(d,W2/2,82,"Arenas originais nossas • plataformas genéricas, arte própria",font(24,False),SUB)
aw=500
for i,(name,layout,style) in enumerate(ARENAS):
    x=30+i*(aw+20); y=135
    arena(d,[x,y,x+aw,y+430],i)
    center(d,x+aw/2,y+452,name,font(30))
    center(d,x+aw/2,y+498,layout,font(20,False),SUB)
    center(d,x+aw/2,y+530,style,font(20,False),(200,170,255))
img.save(f"{BASE}/cenarios.png")
print("cenarios ok")
