# 2.2.3 سهيل يتحرك (خالد، 9 ديسمبر 2026: «سو انميشن ل سهيل يكون حلو و سلس»):
#  - نفس رسم 2.2 مقسوم طبقات (sa-*): موجتان بسرعتين، ونجوم تلمع، وشهاب كل 11 ثانية، وانعكاس القمر يلمع،
#    وتوهج الفانوس ولهبه، وسهيل يتنفس ويرمش. كله CSS، ويتوقف مع «تقليل الحركة» في الجهاز.
#  - SVG يُولَّد من tools/patches/patch117_suhail.svg (مولّده مذكور في README).
import os,re
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
ART=open(os.path.join(D,'patch117_suhail.svg'),encoding='utf-8').read().strip()
assert "'" not in ART and '\n' not in ART
m=re.findall(r"const SEA_ART='[^']*';",s);assert len(m)==1
rep(m[0],"const SEA_ART='"+ART+"';")
rep('.sea-art svg{width:100%;height:auto;display:block}',
'''.sea-art svg{width:100%;height:auto;display:block}
/* حركة سهيل (2.2.3): كلها تحويلات وشفافية، وتتوقف مع prefers-reduced-motion (القاعدة العامة) */
.sa-art g{transform-box:fill-box}
.sa-w1{animation:sa-wave 9s linear infinite}
.sa-w2{animation:sa-wave 5.5s linear infinite}
@keyframes sa-wave{to{transform:translateX(-11px)}}
.sa-st{animation:sa-tw 3.6s ease-in-out infinite alternate}
.sa-s1{animation-duration:4.8s;animation-delay:-1.2s}
.sa-s2{animation-duration:2.9s;animation-delay:-2s}
@keyframes sa-tw{from{opacity:1}to{opacity:.2}}
.sa-met{animation:sa-met 11s ease-in-out 2s infinite both}
@keyframes sa-met{0%{opacity:0;transform:translate(7px,-3.5px)}3%{opacity:1}11%{opacity:0;transform:translate(-7px,3.5px)}100%{opacity:0;transform:translate(-7px,3.5px)}}
.sa-ref{animation:sa-sh 1.8s ease-in-out infinite alternate}
.sa-r1{animation-delay:-.9s}
@keyframes sa-sh{from{opacity:1}to{opacity:.4}}
.sa-glow{transform-origin:center;animation:sa-glow 3.2s ease-in-out infinite}
@keyframes sa-glow{0%,100%{opacity:1;transform:scale(1)}30%{opacity:.7;transform:scale(.94)}55%{opacity:.95;transform:scale(1.07)}75%{opacity:.8;transform:scale(.98)}}
.sa-fl{animation:sa-fl 1.6s ease-in-out infinite}
@keyframes sa-fl{0%,100%{opacity:1}40%{opacity:.7}70%{opacity:.92}}
.sa-breathe{transform-origin:50% 100%;animation:sa-br 4.2s ease-in-out infinite}
@keyframes sa-br{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.035)}}
.sa-eye{transform-origin:center;animation:sa-blink 5.5s ease-in-out infinite}
@keyframes sa-blink{0%,90%,96%,100%{transform:scaleY(1)}93%{transform:scaleY(.12)}}''')
rep('fixes:[{v:"2.2.2",date:"2026-12-09",',
    'fixes:[{v:"2.2.3",date:"2026-12-09",text:"«سهيل» صار يتحرك: البحر يموج، والفانوس يتوهج، والنجوم تلمع، وشهاب يعبر بين حين وآخر. وتتوقف الحركة إن اخترت «تقليل الحركة» في جهازك."},{v:"2.2.2",date:"2026-12-09",')
rep('الإصدار 2.2.2 · آخر تحديث 9 ديسمبر 2026','الإصدار 2.2.3 · آخر تحديث 9 ديسمبر 2026')
open(P,'w',encoding='utf-8').write(s)
print('ok')
