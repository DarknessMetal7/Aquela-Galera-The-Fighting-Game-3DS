#!/usr/bin/env python3
"""Personagem Guigo (Smash Fighter) — desenho original por código, a partir da
descrição/fotos de referência do próprio Guigo: cabelão cacheado roxo solto,
magrinho, bigode+cavanhaque, olhos com lápis, estilo metal.
As fotos são privadas e NÃO são copiadas para o projeto; só o desenho entra.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os, random

BASE = os.path.expanduser("~/workspace/jogo-luta-3ds")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
GOTHIC = os.path.expanduser("~/workspace/fonts/UnifrakturCook-Bold.ttf")
def font(sz, bold=True): return ImageFont.truetype(FB if bold else FR, sz)

BG=(14,8,28); PANEL=(34,20,64); LINE=(123,63,228); TXT=(240,235,255); SUB=(190,175,225)
SKIN=(205,158,120); SKIN_SH=(175,128,92)
HAIR=(88,38,140); HAIR_L=(140,74,205); HAIR_D=(52,20,92)
BLACK=(18,16,24); BLACK_L=(42,38,54)

SS=3  # supersampling

def curls(d, cx, top, bottom, half_w, rng, rmin=14, rmax=30):
    """Massa de cachos: círculos sobrepostos nas laterais e atrás."""
    y=top
    while y<bottom:
        t=(y-top)/max(1,(bottom-top))
        w=half_w*(0.82+0.30*math.sin(t*math.pi))
        for side in (-1,1):
            for k in range(3):
                x=cx+side*(w-k*half_w*0.30)+rng.uniform(-8,8)
                r=rng.uniform(rmin,rmax)
                col=[HAIR,HAIR_L,HAIR_D,HAIR][rng.randrange(4)]
                d.ellipse([x-r,y-r,x+r,y+r],fill=col)
        y+=26

def limb(d, pts, w, col):
    d.line(pts, fill=col, width=w, joint="curve")
    for (x,y) in (pts[0],pts[-1]):
        d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=col)

def hand_fist(d,x,y,r=17):
    d.ellipse([x-r,y-r*0.9,x+r,y+r*0.9],fill=SKIN)
    for i in range(3):
        d.arc([x-r+4+i*10,y-r*0.9,x-r+16+i*10,y+r*0.2],180,360,fill=SKIN_SH,width=3)

def hand_horns(d,x,y):
    # mão fazendo chifres do metal \m/
    d.ellipse([x-16,y-6,x+16,y+24],fill=SKIN)
    limb(d,[(x-11,y-2),(x-16,y-34)],11,SKIN)   # indicador
    limb(d,[(x+11,y-2),(x+17,y-34)],11,SKIN)   # mindinho
    d.ellipse([x-12,y-16,x+12,y+4],fill=SKIN)  # dedos dobrados

def face(d,cx,cy):
    # rosto magro, alongado
    d.ellipse([cx-46,cy-62,cx+46,cy+58],fill=SKIN)
    d.polygon([(cx-40,cy+18),(cx+40,cy+18),(cx+18,cy+66),(cx-18,cy+66)],fill=SKIN)
    # sobrancelhas marcadas
    d.line([(cx-36,cy-26),(cx-10,cy-31)],fill=(25,18,22),width=7)
    d.line([(cx+10,cy-31),(cx+36,cy-26)],fill=(25,18,22),width=7)
    # olhos com lápis (delineado grosso + sombra)
    for s in (-1,1):
        ex=cx+s*22
        d.ellipse([ex-15,cy-20,ex+15,cy-2],fill=(70,40,110))       # sombra roxa
        d.ellipse([ex-13,cy-17,ex+13,cy-3],fill=(248,244,240))
        d.ellipse([ex-6,cy-16,ex+6,cy-4],fill=(28,18,20))
        d.ellipse([ex-2,cy-15,ex+2,cy-11],fill=(255,255,255))
        d.arc([ex-15,cy-21,ex+15,cy-1],180,360,fill=(12,10,14),width=6)  # lápis
        d.line([(ex+s*13,cy-14),(ex+s*20,cy-19)],fill=(12,10,14),width=5) # gatinho
    # nariz
    d.line([(cx+2,cy-4),(cx-3,cy+16),(cx+6,cy+19)],fill=SKIN_SH,width=4)
    # bigode
    d.pieslice([cx-24,cy+20,cx+1,cy+38],180,360,fill=(30,22,26))
    d.pieslice([cx-1,cy+20,cx+24,cy+38],180,360,fill=(30,22,26))
    # boca
    d.line([(cx-13,cy+36),(cx+13,cy+36)],fill=(140,84,80),width=5)
    # cavanhaque
    d.polygon([(cx-15,cy+42),(cx+15,cy+42),(cx+9,cy+68),(cx,cy+74),(cx-9,cy+68)],fill=(30,22,26))

def guigo(d, cx, ground, variant):
    """Corpo inteiro, magrinho, pose de luta. ground = y dos pés."""
    rng=random.Random(42+variant)
    hip_y=ground-215; shoulder_y=ground-395; head_cy=ground-465
    # aura roxa atrás
    for r,a in [(215,(60,28,110)),(175,(80,38,145))]:
        d.ellipse([cx-r,ground-560,cx+r,ground+18],fill=a)
    # cabelo atrás (massa longa até a cintura)
    curls(d,cx,head_cy-58,hip_y+40,86,rng)
    # pernas magras (pose de luta, uma à frente)
    pants=BLACK if variant!=1 else (30,28,44)
    limb(d,[(cx-14,hip_y),(cx-52,ground-105),(cx-58,ground-14)],30,pants)
    limb(d,[(cx+14,hip_y),(cx+56,ground-118),(cx+78,ground-14)],30,pants)
    if variant==1:  # rasgos no jeans
        for (x,y) in [(cx-50,ground-130),(cx+58,ground-150)]:
            d.line([(x-9,y),(x+9,y+5)],fill=SKIN,width=6)
    # botas
    for (x,flip) in [(cx-58,-1),(cx+78,1)]:
        d.rounded_rectangle([x-20,ground-26,x+26,ground-2],radius=8,fill=(12,11,16))
        d.rectangle([x-20,ground-10,x+26,ground-2],fill=(90,45,150))
    # tronco magro
    if variant==2:  # sobretudo das trevas aberto
        d.polygon([(cx-52,shoulder_y),(cx+52,shoulder_y),(cx+72,hip_y+120),(cx+34,hip_y+120),(cx+26,hip_y),(cx-26,hip_y),(cx-34,hip_y+120),(cx-72,hip_y+120)],fill=(38,20,72))
        d.polygon([(cx-34,shoulder_y),(cx+34,shoulder_y),(cx+26,hip_y+16),(cx-26,hip_y+16)],fill=BLACK)
    else:
        d.polygon([(cx-46,shoulder_y),(cx+46,shoulder_y),(cx+34,hip_y+16),(cx-34,hip_y+16)],fill=BLACK)
    if variant==0:
        # estampa metal genérica: letras serrilhadas vermelhas/brancas (sem nome de banda)
        for i,ch in enumerate("METAL"):
            x=cx-38+i*16
            d.polygon([(x,shoulder_y+52),(x+7,shoulder_y+30),(x+14,shoulder_y+52),(x+10,shoulder_y+52),(x+10,shoulder_y+66),(x+4,shoulder_y+66),(x+4,shoulder_y+52)],fill=(205,35,45),outline=(245,240,240))
        d.polygon([(cx-30,shoulder_y+86),(cx+30,shoulder_y+86),(cx,shoulder_y+128)],fill=(70,60,90))
    if variant==1:
        # colete aberto sobre camiseta roxa
        d.polygon([(cx-46,shoulder_y),(cx-8,shoulder_y),(cx-14,hip_y+16),(cx-38,hip_y+16)],fill=(24,22,34))
        d.polygon([(cx+46,shoulder_y),(cx+8,shoulder_y),(cx+14,hip_y+16),(cx+38,hip_y+16)],fill=(24,22,34))
        d.polygon([(cx-14,shoulder_y+6),(cx+14,shoulder_y+6),(cx+16,hip_y+16),(cx-16,hip_y+16)],fill=(96,44,165))
        for yy in range(shoulder_y+26,hip_y,34):  # tachinhas
            d.ellipse([cx-40,yy,cx-32,yy+8],fill=(200,200,215)); d.ellipse([cx+32,yy,cx+40,yy+8],fill=(200,200,215))
    if variant==2:
        d.ellipse([cx-15,shoulder_y+44,cx+15,shoulder_y+74],fill=(150,80,235),outline=(220,190,255),width=3)  # amuleto
    # cinto + fivela
    d.rectangle([cx-36,hip_y+2,cx+36,hip_y+20],fill=(24,20,30))
    d.rectangle([cx-11,hip_y+3,cx+11,hip_y+19],fill=(200,200,215))
    # braços por pose
    sleeve=BLACK if variant!=1 else SKIN
    if variant==0:      # guarda de luta, punhos erguidos
        limb(d,[(cx-42,shoulder_y+16),(cx-84,shoulder_y+86),(cx-64,shoulder_y+34)],24,sleeve)
        limb(d,[(cx+42,shoulder_y+16),(cx+88,shoulder_y+96),(cx+72,shoulder_y+44)],24,sleeve)
        for (hx,hy) in [(cx-62,shoulder_y+26),(cx+74,shoulder_y+36)]:
            for r,col in [(30,(110,50,190)),(20,(155,85,240)),(11,(225,200,255))]:
                d.ellipse([hx-r,hy-r,hx+r,hy+r],fill=col)
        hand_fist(d,cx-62,shoulder_y+26,14); hand_fist(d,cx+74,shoulder_y+36,14)
    elif variant==1:    # chifres do metal + punho baixo
        limb(d,[(cx+42,shoulder_y+16),(cx+92,shoulder_y-6),(cx+104,shoulder_y-78)],24,SKIN)
        for (sx,sy) in [(cx+78,shoulder_y-118),(cx+132,shoulder_y-104),(cx+118,shoulder_y-140)]:
            d.polygon([(sx,sy-14),(sx+4,sy-4),(sx+14,sy),(sx+4,sy+4),(sx,sy+14),(sx-4,sy+4),(sx-14,sy),(sx-4,sy-4)],fill=(200,150,255))
        hand_horns(d,cx+106,shoulder_y-92)
        limb(d,[(cx-42,shoulder_y+16),(cx-86,shoulder_y+92),(cx-70,shoulder_y+150)],24,SKIN)
        hand_fist(d,cx-68,shoulder_y+158)
        # pulseira de couro com tachinhas
        d.line([(cx-80,shoulder_y+128),(cx-60,shoulder_y+140)],fill=(20,18,26),width=12)
    else:               # punho carregando energia roxa
        limb(d,[(cx+42,shoulder_y+16),(cx+96,shoulder_y+70),(cx+118,shoulder_y+18)],24,(38,20,72))
        for r,col in [(34,(120,55,200)),(24,(165,95,245)),(14,(225,200,255))]:
            d.ellipse([cx+122-r,shoulder_y+8-r,cx+122+r,shoulder_y+8+r],fill=col)
        hand_fist(d,cx+120,shoulder_y+10,15)
        limb(d,[(cx-42,shoulder_y+16),(cx-88,shoulder_y+100),(cx-66,shoulder_y+150)],24,(38,20,72))
        hand_fist(d,cx-64,shoulder_y+158)
    # pescoço + rosto
    d.rectangle([cx-15,head_cy+44,cx+15,shoulder_y+14],fill=SKIN)
    face(d,cx,head_cy)
    # cabelo da frente: cachos caindo dos lados do rosto + topo
    rng2=random.Random(7+variant)
    for side in (-1,1):
        y=head_cy-52
        while y<hip_y-30:
            x=cx+side*(60+rng2.uniform(-5,9)); r=rng2.uniform(13,21)
            col=[HAIR,HAIR_L,HAIR_D][rng2.randrange(3)]
            d.ellipse([x-r,y-r,x+r,y+r],fill=col)
            y+=30
    for i in range(9):  # topo da cabeça
        x=cx-56+i*14; r=rng2.uniform(16,24)
        d.ellipse([x-r,head_cy-66-r//2,x+r,head_cy-66+r],fill=[HAIR,HAIR_L][i%2])
    # brinco argola
    d.ellipse([cx-52,head_cy+6,cx-40,head_cy+22],outline=(210,210,225),width=4)

def center(d,cx,y,s,f,fill=TXT):
    w=d.textlength(s,font=f); d.text((cx-w/2,y),s,font=f,fill=fill)

VARIANTS=[
 ("OPÇÃO 1 — CAMISETA METAL","Camiseta preta de metal, calça preta","Punhos com orbes de trevas"),
 ("OPÇÃO 2 — COLETE METAL","Colete com tachinhas, camiseta roxa","Chifres do metal \\m/"),
 ("OPÇÃO 3 — TREVAS ROXAS","Sobretudo roxo, amuleto, energia na mão","Punho carregando poder das trevas"),
]

W,H=1600,1080
img=Image.new("RGB",(W*SS,H*SS),BG); d=ImageDraw.Draw(img)
# desenha em escala SS usando fonte ampliada
def F(sz,bold=True): return font(sz*SS,bold)
center(d,W*SS/2,26*SS,"SMASH FIGHTER — LUTADOR Nº 1: GUIGO",F(42))
center(d,W*SS/2,82*SS,"Magia das trevas roxa • cabelão cacheado roxo • cavanhaque • olhos com lápis",F(23,False),SUB)
cw=500
for i,(title,desc,pose) in enumerate(VARIANTS):
    x=(30+i*(cw+20))*SS; y=135*SS
    d.rounded_rectangle([x,y,x+cw*SS,y+880*SS],radius=16*SS,fill=PANEL,outline=LINE,width=3*SS)
    # palco
    d.ellipse([x+40*SS,y+640*SS,x+(cw-40)*SS,y+700*SS],fill=(52,32,96))
    # personagem desenhado em camada própria (coords 1x) e ampliado
    big=Image.new("RGBA",(cw,700),(0,0,0,0)); bd=ImageDraw.Draw(big)
    guigo(bd, cw//2, 688, i)
    big=big.resize((cw*SS,700*SS),Image.LANCZOS)
    img.paste(big,(x,y+6*SS),big)
    d=ImageDraw.Draw(img)
    center(d,x+cw*SS/2,y+712*SS,"GUIGO",F(40))
    center(d,x+cw*SS/2,y+764*SS,title,F(24),(200,170,255))
    center(d,x+cw*SS/2,y+800*SS,desc,F(20,False),SUB)
    center(d,x+cw*SS/2,y+832*SS,pose,F(20,False),SUB)
img=img.resize((W,H),Image.LANCZOS)
os.makedirs(f"{BASE}/opcoes",exist_ok=True)
img.save(f"{BASE}/opcoes/guigo-personagem.png")
print("guigo-personagem ok")

# ---------- banner 256x128 + ícone 48x48 provisórios ----------
bw,bh=256,128
b=Image.new("RGB",(bw*4,bh*4),(20,10,40)); bd=ImageDraw.Draw(b)
for i in range(40):
    x=(i*67)%(bw*4); y=(i*41)%(bh*4)
    bd.ellipse([x,y,x+5,y+5],fill=(200,180,255))
bd.ellipse([bw*4-300,-160,bw*4+80,220],fill=(70,35,130))
# silhueta do Guigo à direita
layer=Image.new("RGBA",(420,700),(0,0,0,0)); ld=ImageDraw.Draw(layer)
guigo(ld,210,688,2)
layer=layer.resize((330,550),Image.LANCZOS)
b.paste(layer,(bw*4-340,-60),layer)
bd=ImageDraw.Draw(b)
try:
    tf=ImageFont.truetype(GOTHIC,64); af=ImageFont.truetype(GOTHIC,40)
except Exception:
    tf=font(56); af=font(34)
bd.text((36,96),"Smash Fighter",font=tf,fill=(245,240,255),stroke_width=3,stroke_fill=(123,63,228))
bd.text((40,300),"By DarknessMetal7",font=af,fill=(10,8,16),stroke_width=3,stroke_fill=(150,80,235))
b=b.resize((bw,bh),Image.LANCZOS)
os.makedirs(f"{BASE}/assets",exist_ok=True)
b.save(f"{BASE}/assets/banner.png")
print("banner ok")

ic=Image.new("RGB",(48*8,48*8),(20,10,40)); idr=ImageDraw.Draw(ic)
layer=Image.new("RGBA",(420,700),(0,0,0,0)); ld=ImageDraw.Draw(layer)
guigo(ld,210,688,0)
layer=layer.resize((330,550),Image.LANCZOS)
ic.paste(layer,(48*8//2-165,-40),layer)
ic=ic.resize((48,48),Image.LANCZOS)
ic.save(f"{BASE}/assets/icon.png")
print("icon ok")
