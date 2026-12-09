# سهيل متحرك بأسلوب البكسل (2.2.3): إطارات تتبدّل وحركة ببكسل كامل، كل طبقة صنفها sa-* وتحركها CSS الموقع (steps)
# التشغيل: python3 tools/patches/patch117_draw.py tools/patches/patch117_suhail.svg
import sys,math
from collections import OrderedDict
W,H=48,44
SP=[
".....PPP..........",
"....PLPPP.........",
"...PLPPPPP....AAAA",
"...PLPPPPPD...AYA.",
"..PLPFFFFPD...AYA.",
"..PLFFYFYFPD..AAAA",
"..PPFFFFFFPD...O..",
"..PPPFFFFPPD...O..",
".DPPPPPPPPPPD..O..",
".DPLPPPPPPPPPDhO..",
"DPPLPPPPPPPPPPDO..",
"DPPLPPPPPPPPPPDO..",
"DPPPPPPPPPPPPPDO..",
"DPPPPPPPPPPPPPDO..",
]
HEM_A=[".DPPPPDPPPDPPPD",".DDPPDDPPDDPPDD","...DD.......DD."]
HEM_M=[".DPPPPDPPPDPPPD","DDPPDDPPDDPPDD.","..DD.......DD.."]   # إطار وسط: الطرف السفلي وحده مع الريح
HEM_B=["DPPPPDPPPDPPPD.","DDPPDDPPDDPPDD.","..DD.......DD.."]   # العباءة مع الريح: بكسل لليسار
FEET="......BB..BB..."
C={'P':'#5b3fa8','L':'#8466d8','D':'#2f1f5e','F':'#15102a','Y':'#ffd796','A':'#9a8458','O':'#7a5532','h':'#2f1f5e','B':'#1c1530'}
layers=OrderedDict()
def put(L,x,y,c,o=1):layers.setdefault(L,OrderedDict()).setdefault((c,o),[]).append((x,y))
STARS=[(3,3),(9,9),(15,2),(27,4),(24,12),(44,16),(6,17),(20,7),(35,20),(2,24),(11,14)]
for k,(x,y) in enumerate(STARS):put('sa-st sa-s%d'%(k%3),x,y,'#e9e4ff')
for n,(x,y) in enumerate([(27,4),(44,16)]):            # بريق صليبي لنجمتين
  for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]:put('sa-spk sa-p%d'%n,x+dx,y+dy,'#b9b2e6')
for x,y,c in [(8,6,'#fff6d6'),(9,6,'#d9d0b0'),(10,5,'#a49c86'),(11,5,'#6f6a66'),(12,4,'#4a4658')]:put('sa-met',x,y,c)   # شهاب بألوان ثابتة لا شفافية
for y in range(0,13):
  for x in range(30,46):
    if math.hypot(x-38+.5,y-6+.5)<5.2:put('sa-moon',x,y,'#efe2b8' if (x-38)+(y-6)<3 else '#d6c491')
def sea(L,y0,y1):
  for y in range(y0,y1):
    for x in range(W+11):
      c='#173a5c' if y<36 else '#10283f'
      if (x+2*y)%11==0:c='#a9d6ea'
      elif (x+2*y)%11 in(1,10) and y<38:c='#2b5f86'
      put(L,x,y,c)
sea('sa-w sa-w1',32,36)
sea('sa-w sa-w2',36,40)
for y in range(40,H):
  for x in range(W):put('sa-deep',x,y,'#0b1c2e')
for y in range(32,43,2):
  L='sa-ref sa-r%d'%((y//2)%2);put(L,37,y,'#d9cc9e');put(L,38,y,'#d9cc9e')
for y in range(29,35):
  w=8+(y-29)*2
  for x in range(24-w//2,24+w//2):put('sa-rock',x,y,'#241d2f' if (x+y)%5 else '#322840')
ox,oy=15,11
lx,ly=ox+15,oy+3
for n,R in enumerate([4.2,4.5,4.8,5.1,5.4]):             # خمسة إطارات لتوهج الفانوس، بدرجات قليلة
  for y in range(ly-6,ly+7):
    for x in range(lx-6,lx+7):
      d=math.hypot(x-lx,y-ly)
      if d<R:put('sa-glow sa-g%d'%(n+1),x,y,'#ffd27a',.1 if d>R*.66 else .2 if d>R*.33 else .34)
put('sa-fl sa-fa',30,14,'#ffd796');put('sa-fl sa-fa',30,15,'#ffd796')
put('sa-fl sa-fb',30,14,'#fff1c9');put('sa-fl sa-fb',30,15,'#ffb35c')
def draw(L,rows,j0):
  for j,row in enumerate(rows):
    for i,ch in enumerate(row):
      if ch=='.':continue
      x,y=ox+i,oy+j0+j
      if ch=='Y' and i<12:put('sa-eye',x,y,C['Y']);put(L,x,y,C['F'])   # وجه داكن تحت العين يظهر حين ترمش
      elif ch=='Y' or ch in 'AO':put('sa-lamp',x,y,C[ch])
      else:put(L,x,y,C[ch])
draw('sa-body',SP,0)
draw('sa-hem sa-ha',HEM_A,14)
draw('sa-hem sa-hm',HEM_M,14)
draw('sa-hem sa-hb',HEM_B,14)
draw('sa-feet',[FEET],17)
for y in range(oy+14,oy+18):put('sa-lamp',ox+15,y,C['O'])   # بقية العصا
def path(cells):
  rows={}
  for x,y in cells:rows.setdefault(y,[]).append(x)
  d=''
  for y in sorted(rows):
    xs=sorted(set(rows[y]));i=0
    while i<len(xs):
      j=i
      while j+1<len(xs) and xs[j+1]==xs[j]+1:j+=1
      d+='M%d %dh%dv1h-%dz'%(xs[i],y,j-i+1,j-i+1);i=j+1
  return d
def g(L):return ''.join('<path fill="%s"%s d="%s"/>'%(c,(' fill-opacity="%s"'%o if o<1 else ''),path(cs)) for (c,o),cs in layers[L].items())
def G(L):return '<g class="%s">%s</g>'%(L,g(L))
def many(p):return ''.join(G(L) for L in layers if L.startswith(p))
svg=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 44" shape-rendering="crispEdges" class="sa-art" role="img" aria-label="سهيل، رحّال يحمل فانوسًا على صخرة في البحر ليلًا">'
 '<defs><linearGradient id="sea-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120f26"/><stop offset="1" stop-color="#23315a"/></linearGradient></defs>'
 '<rect width="48" height="44" fill="url(#sea-sky)"/>'+many('sa-st ')+many('sa-spk ')+G('sa-met')+g('sa-moon')
 +G('sa-w sa-w1')+G('sa-w sa-w2')+g('sa-deep')+many('sa-ref ')+g('sa-rock')
 +many('sa-glow ')+g('sa-lamp')+many('sa-fl ')+g('sa-feet')
 +'<g class="sa-bob">'+G('sa-body')+G('sa-hem sa-ha')+G('sa-hem sa-hm')+G('sa-hem sa-hb')+G('sa-eye')+'</g></svg>')
assert "'" not in svg and '\n' not in svg
open(sys.argv[1],'w',encoding='utf-8').write(svg)
print(len(svg))
