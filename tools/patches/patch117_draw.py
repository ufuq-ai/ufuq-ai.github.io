# سهيل متحرك (2.2.3): نفس رسم 2.2، مقسوم طبقات لكل منها صنف sa-* تحركه CSS الموقع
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
".DPPPPDPPPDPPPDO..",
".DDPPDDPPDDPPDDO..",
"...DD.......DD.O..",
"......BB..BB...O..",
]
C={'P':'#5b3fa8','L':'#8466d8','D':'#2f1f5e','F':'#15102a','Y':'#ffd796','A':'#9a8458','O':'#7a5532','h':'#2f1f5e','B':'#1c1530'}
layers=OrderedDict()   # اسم الطبقة -> {(لون،شفافية): [(x,y)]}
def put(L,x,y,c,o=1):layers.setdefault(L,OrderedDict()).setdefault((c,o),[]).append((x,y))
# نجوم في ثلاث مجموعات تلمع بالتناوب
for k,(x,y) in enumerate([(3,3),(9,9),(15,2),(27,4),(24,12),(44,16),(6,17),(20,7),(35,20),(2,24),(11,14)]):put('sa-st sa-s%d'%(k%3),x,y,'#e9e4ff')
# شهاب يهبط يسارًا: الرأس أسفل اليسار والذيل خلفه
for x,y,o in [(8,6,1),(9,6,.7),(10,5,.5),(11,5,.35),(12,4,.2)]:put('sa-met',x,y,'#fff6d6',o)
for y in range(0,13):
  for x in range(30,46):
    if math.hypot(x-38+.5,y-6+.5)<5.2:put('sa-moon',x,y,'#efe2b8' if (x-38)+(y-6)<3 else '#d6c491')
# البحر: نمط دوري كل 11 بكسل، يُرسم أعرض بـ11 ليتحرك بلا فاصل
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
for y in range(32,43,2):put('sa-ref sa-r%d'%((y//2)%2),37,y,'#d9cc9e');put('sa-ref sa-r%d'%((y//2)%2),38,y,'#d9cc9e')
for y in range(29,35):
  w=8+(y-29)*2
  for x in range(24-w//2,24+w//2):put('sa-rock',x,y,'#241d2f' if (x+y)%5 else '#322840')
ox,oy=15,11
lx,ly=ox+15,oy+3
for y in range(ly-4,ly+5):
  for x in range(lx-4,lx+5):
    d=math.hypot(x-lx,y-ly)
    if d<4.8:put('sa-glow',x,y,'#ffe3a0',round(.42*(1-d/4.8),2))
for j,row in enumerate(SP):
  for i,ch in enumerate(row):
    if ch=='.':continue
    x,y=ox+i,oy+j
    if ch=='Y' and i<12:L='sa-eye'
    elif ch=='Y':L='sa-fl'
    elif ch in 'AO':L='sa-lamp'
    elif ch=='B':L='sa-feet'
    else:L='sa-body'
    put(L,x,y,C[ch])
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
def g(L):
  return ''.join('<path fill="%s"%s d="%s"/>'%(c,(' fill-opacity="%s"'%o if o<1 else ''),path(cs)) for (c,o),cs in layers[L].items())
def grp(*Ls,cls=None):
  inner=''.join(('<g class="%s">%s</g>'%(L,g(L))) for L in Ls)
  return inner
body='<g class="sa-breathe">'+'<g class="sa-body">'+g('sa-body')+'</g><g class="sa-eye">'+g('sa-eye')+'</g></g>'
stars=''.join('<g class="%s">%s</g>'%(L,g(L)) for L in layers if L.startswith('sa-st'))
refl=''.join('<g class="%s">%s</g>'%(L,g(L)) for L in layers if L.startswith('sa-ref'))
svg=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 44" shape-rendering="crispEdges" class="sa-art" role="img" aria-label="سهيل، رحّال يحمل فانوسًا على صخرة في البحر ليلًا">'
 '<defs><linearGradient id="sea-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120f26"/><stop offset="1" stop-color="#23315a"/></linearGradient></defs>'
 '<rect width="48" height="44" fill="url(#sea-sky)"/>'+stars+'<g class="sa-met">'+g('sa-met')+'</g>'+g('sa-moon')
 +'<g class="sa-w sa-w1">'+g('sa-w sa-w1')+'</g><g class="sa-w sa-w2">'+g('sa-w sa-w2')+'</g>'+g('sa-deep')+refl+g('sa-rock')
 +'<g class="sa-glow">'+g('sa-glow')+'</g>'+g('sa-lamp')+'<g class="sa-fl">'+g('sa-fl')+'</g>'+g('sa-feet')+body+'</svg>')
assert "'" not in svg and '\n' not in svg
open(sys.argv[1],'w',encoding='utf-8').write(svg)
print(len(svg))
