# 1.5.1: تصليح بيضة «قليتش». أول ضغطة على رقم الإصدار كانت تنقل إلى «سجل التحديثات» وتصعد إلى أعلى الصفحة،
#  فيختفي الرقم من تحت إصبع الزائر قبل أن يكمل الضغطات الخمس (لاحظها خالد على جواله، وأكدها اختبار بجوال آيفون).
#  الآن: الضغطات المتتالية تبقى في مكانها، والضغطة الواحدة تنقل إلى «سجل التحديثات» بعد لحظة كما كانت.
#  وكُبّرت مساحة الضغط حول رقم الإصدار إلى 44 بكسل.
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep(''' const vl=document.querySelector(".ver-link");if(vl)vl.addEventListener("click",()=>{if(eggTap("glitch",5,3000))eggGlitch();});}''',''' const vl=document.querySelector(".ver-link");let vlT=0;
 if(vl)vl.addEventListener("click",e=>{e.preventDefault();clearTimeout(vlT);if(eggTap("glitch",5,3000)){eggGlitch();return;}
   vlT=setTimeout(()=>{eggTaps.glitch=[];if(location.hash!=="#changelog")location.hash="changelog";},600);});}''')
rep('''.ver-link{display:block;width:fit-content;margin:6px auto 0;color:inherit;text-decoration:none;border-radius:8px}''','''.ver-link{display:flex;align-items:center;min-height:44px;padding-inline:12px;width:fit-content;margin:2px auto 0;color:inherit;text-decoration:none;border-radius:8px;-webkit-tap-highlight-color:transparent;touch-action:manipulation}''')
rep(''' {v:"1.5",date:"2026-11-29",title:"مفاجآت مخفية",items:[''',''' {v:"1.5",date:"2026-11-29",title:"مفاجآت مخفية",fixes:[{v:"1.5.1",date:"2026-11-29",text:"تصليح: إحدى المفاجآت المخفية كانت تختفي من تحت إصبعك قبل أن تصل إليها على الجوال."}],items:[''')
rep('''<small class="ver">الإصدار 1.5 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.5.1 · آخر تحديث 29 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s);print('patch73 ok')
