import numpy as np
from PIL import Image, ImageFilter, ImageDraw
W,H=2560,1440
rng=np.random.default_rng(11)
y,x=np.mgrid[0:H,0:W].astype(np.float32); X=x/W; Y=y/H
# Launcher-Look: dunkel, Blau/Violett-Akzent, unten (Kachelleiste) und links (Uhr) ruhig und dunkel
VIG=(1-0.55*np.clip((Y-0.55)/0.45,0,1)**1.2)*(1-0.25*np.clip((0.35-X)/0.35,0,1))
def save(a,name,blur=0,vig=True):
    a=np.asarray(a,np.float32)
    if vig: a=a*VIG[...,None]
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
    a=np.asarray(im).astype(np.float32)+rng.normal(0,1.8,(H,W,1))
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(name,quality=88,optimize=True,progressive=True)
def pal(t,cols):
    t=np.clip(t,0,1)*(len(cols)-1); i=np.minimum(np.floor(t).astype(int),len(cols)-2); f=(t-i)[...,None]
    c=np.array(cols,np.float32); return c[i]*(1-f)+c[i+1]*f
def glow(cx,cy,r,col,s=1.0,ax=1.0):
    d=((X-cx)*ax*16/9)**2+(Y-cy)**2
    return np.exp(-d/(r*r))[...,None]*np.array(col,np.float32)[None,None,:]*s
BASE=pal(Y,[(10,14,30),(7,10,22),(3,5,12)])

# 1 Glaswellen – weiche, durchscheinende Wellen oben rechts
a=BASE.copy()
for k,(col,off,amp,fr) in enumerate([((59,130,246),.30,.10,3.2),((124,92,255),.40,.08,2.6),((34,211,238),.22,.06,4.0)]):
    c=off+amp*np.sin(X*fr+k*1.3)+0.25*(0.5-X)
    band=np.clip(1-np.abs(Y-c)/0.09,0,1)**1.6
    edge=np.exp(-((Y-c+0.085)/0.006)**2)*0.6
    a+=np.array(col)[None,None,:]*((band*0.35+edge*0.5)*np.clip(X*1.6-0.2,0,1))[...,None]
save(a,'b1_glaswellen.jpg',2)

# 2 Mitternachtsglühen – große, weiche Lichtflecken
a=BASE+glow(.78,.22,.30,(59,130,246),.75)+glow(.95,.55,.25,(139,92,246),.55)+glow(.55,.0,.22,(34,211,238),.35)
save(a,'b2_mitternacht.jpg',4)

# 3 Feine Linien – dezente Leuchtlinien als Welle
im=Image.fromarray(BASE.astype(np.uint8)); d=ImageDraw.Draw(im)
for i in range(46):
    t=i/45; col=tuple(int(v*0.8) for v in pal(np.array(t),[(34,211,238),(59,130,246),(139,92,246)]))
    pts=[(px,H*(.30+t*.18)+np.sin(px/W*5.0+t*1.8)*H*.07*(1+t)+np.sin(px/W*1.6+t*3)*40) for px in range(-20,W+40,16)]
    d.line(pts,fill=col,width=2)
g=im.filter(ImageFilter.GaussianBlur(12))
a=np.asarray(im).astype(np.float32)*0.7+np.asarray(g).astype(np.float32)*1.3
a=a*np.clip(X*1.4-0.05,0.15,1)[...,None]+BASE*0.3
save(a,'b3_feinlinien.jpg',1)

# 4 Glasscheiben – schräge, mattierte Flächen wie die Kacheln
a=BASE+glow(.8,.3,.35,(59,130,246),.45)+glow(.6,.1,.2,(139,92,246),.3)
im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
for (x0,y0,w,h,al) in [(1300,120,700,420,38),(1650,330,620,380,30),(1050,420,520,300,24),(1900,60,480,260,26),(1450,640,560,250,18)]:
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(lay)
    sk=int(h*0.35)
    poly=[(x0+sk,y0),(x0+w+sk,y0),(x0+w,y0+h),(x0,y0+h)]
    dd.polygon(poly,fill=(170,200,255,al)); dd.line(poly+[poly[0]],fill=(200,220,255,al*3),width=2)
    im=Image.alpha_composite(im,lay.filter(ImageFilter.GaussianBlur(1.5)))
save(np.asarray(im.convert('RGB')),'b4_glasscheiben.jpg',0)

# 5 Nebelverlauf – Mesh-Gradient Blau/Türkis/Violett
f=np.sin(X*3.1+np.sin(Y*2.4)*1.3)+np.cos(Y*3.3-X*1.7)
t=(f-f.min())/(f.max()-f.min())
a=pal(t,[(6,10,28),(18,40,110),(40,90,200),(90,60,200),(20,120,170)])*0.75
save(a,'b5_nebel.jpg',8)

# 6 Horizontlicht – Lichtband hinter der App-Leiste
a=BASE*0.7+(np.exp(-((Y-.66)/.05)**2)*np.exp(-((X-.6)/.55)**2))[...,None]*np.array([60,130,255])*0.8
a+=(np.exp(-((Y-.66)/.18)**2)*np.exp(-((X-.6)/.7)**2))[...,None]*np.array([90,70,220])*0.35
save(a,'b6_horizont.jpg',3,vig=False)

# 7 Punktraster – leuchtende Punkte, nach rechts oben heller
a=BASE.copy(); im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im)
for gy in range(30,H,48):
    for gx in range(30,W,48):
        wv=np.exp(-(((gx/W-.78)*1.6)**2+((gy/H-.3))**2)/0.09)
        r=1.2+3.2*wv; c=tuple(int(v) for v in (40+120*wv,80+120*wv,170+85*wv))
        d.ellipse((gx-r,gy-r,gx+r,gy+r),fill=c)
g=im.filter(ImageFilter.GaussianBlur(6))
a=np.asarray(im).astype(np.float32)+np.asarray(g).astype(np.float32)*0.9+glow(.78,.3,.3,(59,130,246),.3)
save(a,'b7_punktraster.jpg',0)

# 8 Dunkle Dünen – geschichtete weiche Kurven
a=pal(Y,[(14,22,52),(8,12,30)])
for k in range(6):
    c=.18+k*.11+0.06*np.sin(X*(2.2+k*.4)+k*1.1)
    col=pal(np.array(k/5),[(70,110,230),(90,70,210),(12,16,36)])
    m=(Y>c)
    a=np.where(m[...,None],col*(0.55-k*0.06)+a*0.25,a)
    a+=(np.exp(-((Y-c)/0.004)**2)*np.clip(X*1.3,0,1))[...,None]*np.array([120,170,255])*(0.5-k*0.06)
save(a,'b8_duenen.jpg',2)

# Übersicht mit Mini-Leiste zur Probe
ims=[Image.open(n) for n in ['b1_glaswellen.jpg','b2_mitternacht.jpg','b3_feinlinien.jpg','b4_glasscheiben.jpg','b5_nebel.jpg','b6_horizont.jpg','b7_punktraster.jpg','b8_duenen.jpg']]
names=['1 Glaswellen','2 Mitternacht','3 Feine Linien','4 Glasscheiben','5 Nebel','6 Horizontlicht','7 Punktraster','8 Dünen']
tw,th=640,360; sheet=Image.new('RGB',(tw*2+30,(th+50)*4+10),(20,20,24)); ds=ImageDraw.Draw(sheet)
from PIL import ImageFont
try: fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
except: fnt=fs=ImageFont.load_default()
for i,im in enumerate(ims):
    t=im.resize((tw,th),Image.LANCZOS).convert('RGBA'); o=Image.new('RGBA',(tw,th)); od=ImageDraw.Draw(o)
    od.text((30,40),'21:45',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',54),fill=(255,255,255,235))
    cols=[(229,9,20),(255,0,0),(0,168,225),(29,185,84),(59,130,246)]
    for j in range(6):
        x0=30+j*100; od.rounded_rectangle((x0,250,x0+88,300),10,fill=(255,255,255,40),outline=(255,255,255,90))
        od.rounded_rectangle((x0+30,260,x0+58,290),6,fill=cols[j%5]+(255,))
    t=Image.alpha_composite(t,o).convert('RGB')
    cx=10+(i%2)*(tw+10); cy=10+(i//2)*(th+50); sheet.paste(t,(cx,cy)); ds.text((cx+4,cy+th+10),names[i],font=fs,fill=(230,230,230))
sheet.save('uebersicht2.jpg',quality=86)
