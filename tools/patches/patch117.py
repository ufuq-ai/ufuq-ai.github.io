# 2.2.3 سهيل يتحرك (خالد، 9 ديسمبر 2026: «سو انميشن ل سهيل يكون حلو و سلس»):
#  - ثم («لا قصدي انميشن بالبكسل»): حركة بكسل إطارًا بإطار: نفس رسم 2.2 مقسوم طبقات (sa-*)، البحر ينزلق بكسلًا بكسلًا،
#    والنجوم تومض بثلاث درجات وتبرق، وشهاب يقفز بكسلين كل إطار، وللفانوس خمسة إطارات توهج ولهبه إطاران،
#    وسهيل يرتفع بكسلًا وينزل، وعباءته ترفرف بثلاثة إطارات، ويرمش بنصف إغماضة. ثم «خلها شويي أسلس»: إطارات أكثر وأسرع. كله CSS، ويتوقف مع «تقليل الحركة» في الجهاز.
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
/* حركة سهيل (2.2.3) بأسلوب البكسل: إطارات تتبدّل (step-end) وتحريك ببكسل كامل (steps)، وتتوقف مع prefers-reduced-motion (القاعدة العامة).
   «أسلس» (خالد): إطارات أكثر وخطوات وسطى، لا حركة بين البكسلات. وما يظهر دون حركة: توهج الإطار الثالث واللهب الأول والعباءة الأولى */
.sa-g1,.sa-g2,.sa-g4,.sa-g5,.sa-fb,.sa-hm,.sa-hb,.sa-spk{opacity:0}
.sa-w1{animation:sa-wave 2.2s steps(11) infinite}
.sa-w2{animation:sa-wave 1.4s steps(11) infinite}
@keyframes sa-wave{to{transform:translateX(-11px)}}
.sa-st{animation:sa-tw 2.4s step-end infinite}
.sa-s1{animation-duration:3.2s;animation-delay:-.9s}
.sa-s2{animation-duration:4s;animation-delay:-2.3s}
@keyframes sa-tw{0%{opacity:1}25%{opacity:.6}50%{opacity:.3}75%,100%{opacity:.6}}
.sa-spk{animation:sa-spk 3s step-end infinite}
.sa-p1{animation-delay:-1.5s}
@keyframes sa-spk{0%{opacity:0}76%{opacity:.5}80%{opacity:1}88%{opacity:.5}92%,100%{opacity:0}}
.sa-met{animation:sa-met 11s infinite}
@keyframes sa-met{0%{opacity:0;transform:translate(8px,-4px);animation-timing-function:step-end}94%{opacity:1;transform:translate(8px,-4px);animation-timing-function:steps(8,end)}100%{opacity:1;transform:translate(-8px,4px)}}
.sa-ref{animation:sa-jit .8s step-end infinite}
.sa-r1{animation-delay:-.4s}
@keyframes sa-jit{0%{transform:translateX(0)}50%,100%{transform:translateX(1px)}}
.sa-g1{animation:sa-gk1 1.6s step-end infinite}
@keyframes sa-gk1{0%{opacity:1}12.5%,100%{opacity:0}}
.sa-g2{animation:sa-gk2 1.6s step-end infinite}
@keyframes sa-gk2{0%{opacity:0}12.5%{opacity:1}25%{opacity:0}87.5%,100%{opacity:1}}
.sa-g3{animation:sa-gk3 1.6s step-end infinite}
@keyframes sa-gk3{0%{opacity:0}25%{opacity:1}37.5%{opacity:0}75%{opacity:1}87.5%,100%{opacity:0}}
.sa-g4{animation:sa-gk4 1.6s step-end infinite}
@keyframes sa-gk4{0%{opacity:0}37.5%{opacity:1}50%{opacity:0}62.5%{opacity:1}75%,100%{opacity:0}}
.sa-g5{animation:sa-gk5 1.6s step-end infinite}
@keyframes sa-gk5{0%{opacity:0}50%{opacity:1}62.5%,100%{opacity:0}}
.sa-fa{animation:sa-fka 1.6s step-end infinite}
@keyframes sa-fka{0%{opacity:1}25%{opacity:0}50%{opacity:1}75%,100%{opacity:0}}
.sa-fb{animation:sa-fkb 1.6s step-end infinite}
@keyframes sa-fkb{0%{opacity:0}25%{opacity:1}50%{opacity:0}75%,100%{opacity:1}}
.sa-bob{animation:sa-bob 2s step-end infinite}
@keyframes sa-bob{0%{transform:translateY(0)}50%,100%{transform:translateY(-1px)}}
.sa-ha{animation:sa-hka 1s step-end infinite}
@keyframes sa-hka{0%{opacity:1}25%,100%{opacity:0}}
.sa-hm{animation:sa-hkm 1s step-end infinite}
@keyframes sa-hkm{0%{opacity:0}25%{opacity:1}50%{opacity:0}75%,100%{opacity:1}}
.sa-hb{animation:sa-hkb 1s step-end infinite}
@keyframes sa-hkb{0%{opacity:0}50%{opacity:1}75%,100%{opacity:0}}
.sa-eye{animation:sa-blink 4.5s step-end infinite}
@keyframes sa-blink{0%{opacity:1}90%{opacity:.45}91.5%{opacity:0}94%{opacity:.45}95.5%,100%{opacity:1}}''')
rep('fixes:[{v:"2.2.2",date:"2026-12-09",',
    'fixes:[{v:"2.2.3",date:"2026-12-09",text:"«سهيل» صار يتحرك بأسلوب البكسل: البحر يموج، والفانوس يومض، والنجوم تبرق، وعباءته ترفرف مع الريح، وشهاب يعبر بين حين وآخر. وتتوقف الحركة إن اخترت «تقليل الحركة» في جهازك."},{v:"2.2.2",date:"2026-12-09",')
rep('الإصدار 2.2.2 · آخر تحديث 9 ديسمبر 2026','الإصدار 2.2.3 · آخر تحديث 9 ديسمبر 2026')
open(P,'w',encoding='utf-8').write(s)
print('ok')
