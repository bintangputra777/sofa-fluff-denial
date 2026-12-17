#!/usr/bin/env python3
"""Close-up retriever with fluff beard, paw raised: 'I was napping.'"""
import os, random
from PIL import Image, ImageDraw, ImageFont
S=2; W=1024*S
img=Image.new('RGB',(W,W),(44,62,92)); d=ImageDraw.Draw(img,'RGBA')
def sc(v): return int(v*S)
def box(x,y,x2,y2): return [sc(x),sc(y),sc(x2),sc(y2)]
def ell(x,y,x2,y2,**k): d.ellipse(box(x,y,x2,y2),**k)
def rrect(x,y,x2,y2,r,**k): d.rounded_rectangle(box(x,y,x2,y2),radius=sc(r),**k)
def line(pts,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.line([(sc(x),sc(y)) for x,y in pts],**k)
def poly(pts,**k): d.polygon([(sc(x),sc(y)) for x,y in pts],**k)
def arc(x,y,x2,y2,a,b,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.arc(box(x,y,x2,y2),a,b,**k)
def font(sz): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',sc(sz))
def text(x,y,s,sz,fill,anchor='mm'): d.text((sc(x),sc(y)),s,font=font(sz),fill=fill,anchor=anchor)
random.seed(41)

# moody blue evening wall + skirting + floor strip
for y in range(1024):
    t=y/1024
    d.line([(0,sc(y)),(W,sc(y))],fill=(int(52+30*t),int(74+28*t),int(112+18*t)) if y<880 else (96,64,48))
# stars / wallpaper dots
for _ in range(90):
    x,y=random.uniform(0,1024),random.uniform(0,430); r=random.uniform(2,5)
    ell(x-r,y-r,x+r,y+r,fill=(255,240,200,120))
# moon window left
rrect(55,60,320,390,90,fill=(24,36,66),outline=(200,170,130),width=sc(11))
ell(190,105,285,200,fill=(255,232,170)); ell(222,92,300,185,fill=(24,36,66))
for x,y in [(110,150),(140,260),(250,300),(105,330)]:
    poly([(x,y-14),(x+4,y-4),(x+14,y),(x+4,y+4),(x,y+14),(x-4,y+4),(x-14,y),(x-4,y-4)],fill=(255,240,200))
line([(187,64),(187,386)],fill=(200,170,130),width=8)
# knocked-over lamp right (evidence)
line([(905,760),(965,520)],fill=(70,50,40),width=13)
poly([(900,520),(1010,470),(985,580),(875,600)],fill=(255,190,90),outline=(190,130,55))
ell(880,745,985,790,fill=(70,50,40))
for a in range(0,360,45):
    import math
    x=945+math.cos(math.radians(a))*62; y=525+math.sin(math.radians(a))*62
    line([(945+math.cos(math.radians(a))*42,525+math.sin(math.radians(a))*42),(x,y)],fill=(255,220,140,170),width=6)

# CORAL sofa close-up filling frame
rrect(35,400,990,900,80,fill=(214,84,74),outline=(160,52,48),width=sc(10))
rrect(80,440,470,760,55,fill=(228,102,88),outline=(160,52,48),width=sc(6))
poly([(565,450),(945,435),(955,755),(585,770)],fill=(228,102,88),outline=(160,52,48))
for x in [170,280,390,680,800,900]:
    for y in [540,650]: ell(x-9,y-9,x+9,y+9,fill=(160,52,48))
rrect(20,610,200,930,70,fill=(214,84,74),outline=(160,52,48),width=sc(10))
rrect(825,610,1005,930,70,fill=(214,84,74),outline=(160,52,48),width=sc(10))
ell(35,590,190,675,fill=(240,125,108)); ell(840,590,995,675,fill=(240,125,108))
rrect(175,740,855,925,42,fill=(222,94,82),outline=(160,52,48),width=sc(8))
# shredded cushion carcass center: two torn halves gaping
poly([(230,730),(455,705),(480,880),(280,905),(220,820)],fill=(245,150,130),outline=(160,52,48))
poly([(585,705),(805,730),(820,905),(565,880)],fill=(245,150,130),outline=(160,52,48))
for pts in [[(455,705),(500,765),(462,810),(495,860),(480,880)],[(585,705),(545,765),(580,815),(550,860),(565,880)]]:
    line(pts,fill=(120,40,40),width=11)
for cx,cy in [(320,770),(720,765),(405,845),(650,850)]:
    line([(cx-36+i*12,cy+((i%2)*24-12)) for i in range(7)],fill=(105,112,125),width=7)
# stuffing spilling from seam in strings
for x in [300,420,620,740]:
    arc(x-45,700,x+45,790,0,180,fill=(255,255,255),width=16)

def fluff(cx,cy,r,alpha=255):
    for dx,dy,rr in [(-.7,.15,.55),(-.35,-.3,.65),(0,-.45,.75),(.4,-.3,.65),(.72,.12,.55),(0,.18,.8),(-.45,.35,.55),(.45,.35,.55)]:
        ell(cx+dx*r-rr*r,cy+dy*r-rr*r*.78,cx+dx*r+rr*r,cy+dy*r+rr*r*.78,fill=(255,255,255,alpha))
    arc(cx-r*.55,cy-r*.5,cx+r*.1,cy+r*.15,180,320,fill=(222,230,240,alpha),width=max(3,int(r*.07)))
fluff(235,720,105); fluff(800,715,112); fluff(170,860,92); fluff(865,865,96)
for _ in range(55):
    x=random.gauss(512,320); y=random.gauss(560,230); r=random.uniform(7,25)
    if 35<x<990 and 220<y<900: fluff(x,y,r,232)

# DOG bigger, off-center left, sitting in wreckage
gold=(238,176,92); gold2=(250,206,132); cream=(255,242,220); dark=(100,62,34)
ell(300,610,690,930,fill=gold,outline=dark,width=sc(8))
ell(375,690,620,925,fill=cream)
# one front leg planted
rrect(390,760,458,915,28,fill=gold,outline=dark,width=sc(6))
ell(372,898,478,950,fill=gold2,outline=dark,width=sc(6))
for dx in [22,48]: line([(390+dx,912),(390+dx,936)],fill=dark,width=5)
ell(285,875,420,942,fill=gold2,outline=dark,width=sc(6))
# RAISED paw swearing innocence (right side, big)
line([(620,700),(790,560)],fill=gold,width=78)
line([(620,700),(790,560)],fill=gold2,width=48)
ell(745,455,905,625,fill=gold2,outline=dark,width=sc(8))
# paw pads
ell(785,530,865,600,fill=(240,150,145))
for x,y in [(775,495),(820,478),(862,498)]:
    ell(x-20,y-26,x+20,y+26,fill=(240,150,145))
for x in [785,825,862]: line([(x,462),(x,492)],fill=dark,width=6)
fluff(825,620,38)
# collar teal + bone tag
arc(360,575,635,720,15,165,fill=(44,150,160),width=32)
ell(468,672,532,722,fill=(255,240,210),outline=(200,175,140),width=sc(5))
for x,y in [(468,682),(468,712),(532,682),(532,712)]: ell(x-15,y-15,x+15,y+15,fill=(255,240,210),outline=(200,175,140),width=sc(4))
# head huge
ell(275,150,725,610,fill=gold,outline=dark,width=sc(9))
ell(205,230,360,575,fill=(204,134,62),outline=dark,width=sc(7))
ell(640,230,795,575,fill=(204,134,62),outline=dark,width=sc(7))
for x in [270,300,700,730]:
    arc(x-28,320,x+38,520,90,250,fill=(165,102,46),width=7)
# muzzle
ell(385,400,620,585,fill=cream)
ell(448,388,558,468,fill=(56,40,40)); ell(468,398,505,428,fill=(255,255,255,205))
# FLUFF BEARD + mustache (the giveaway)
fluff(430,545,58); fluff(575,545,58); fluff(502,590,66); fluff(502,505,42)
# mouth peeking through beard: tiny innocent 'o'
ell(485,512,522,548,fill=(120,60,55),outline=dark,width=sc(4))
# eyes WIDE innocent, looking up-left, brows high
for cx in [420,585]:
    ell(cx-52,285,cx+52,385,fill=(255,255,255),outline=dark,width=sc(6))
    ell(cx-30,300,cx+18,360,fill=(52,36,28))
    ell(cx-20,306,cx+2,332,fill=(255,255,255)); ell(cx+2,338,cx+14,352,fill=(255,255,255))
    arc(cx-52,285,cx+52,385,180,360,fill=dark,width=8)
    for dx in [-38,0,38]: line([(cx+dx,292),(cx+dx-6,268)],fill=dark,width=7)
arc(362,240,478,300,200,340,fill=dark,width=12)
arc(527,240,643,300,200,340,fill=dark,width=12)
# halo of innocence (ironic) tilted
arc(405,105,605,185,0,360,fill=(255,215,90),width=16)
arc(405,105,605,185,0,360,fill=(255,238,170),width=7)
# fluff on head + cheeks
fluff(380,185,55); fluff(625,195,48)
ell(320,430,400,490,fill=(255,170,150,150)); ell(605,430,685,490,fill=(255,170,150,150))
# sign hanging on sofa arm: the alibi
line([(105,700),(70,770)],fill=(120,85,55),width=6); line([(105,700),(150,770)],fill=(120,85,55),width=6)
rrect(14,765,248,905,16,fill=(255,248,232),outline=(120,85,55),width=sc(7))
text(131,812,'I WAS',40,(90,60,40)); text(131,862,'NAPPING.',36,(214,64,58))
# foreground drifts
fluff(330,960,105); fluff(700,965,110)
for _ in range(24):
    x=random.uniform(50,975); y=random.uniform(890,990); fluff(x,y,random.uniform(8,26),240)
# motion puffs near raised paw
for cx,cy,s in [(925,420,20),(700,430,16)]:
    poly([(cx,cy-s),(cx+s*.28,cy-s*.28),(cx+s,cy),(cx+s*.28,cy+s*.28),(cx,cy+s),(cx-s*.28,cy+s*.28),(cx-s,cy),(cx-s*.28,cy-s*.28)],fill=(255,220,130))

img=img.resize((1024,1024),Image.LANCZOS)
os.makedirs(os.path.join(os.path.dirname(__file__),'..','assets'),exist_ok=True)
out=os.path.join(os.path.dirname(__file__),'..','assets','entry.png')
img.save(out,optimize=True); print(out,img.size,os.path.getsize(out))
