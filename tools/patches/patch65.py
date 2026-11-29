# بيضة «November 2011»: سطر غمزة لنكتة الترند الأصلية (أصوات «الطاقم» فيه صراخ ستريمرز على ألعاب)،
#  مكتوبًا لا مسموعًا، وبلا أسماء: لا نستعمل أصوات أشخاص حقيقيين ولا أسماءهم (اختيار خالد بعد النقاش).
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('''[null,"…نسمع غناءً في فتحات التهوية…"],[null,"…المفاتيح تقترب"],["egg-cut","[انقطع البث]"]]
    .forEach(([c,t],i)=>{const p=el("p",c,t);if(i===3)p.insertAdjacentHTML("beforeend",key);tx.append(p);});''','''[null,"…نسمع غناءً في فتحات التهوية…"],["egg-yell","[صراخ غير مفهوم… يبدو أن أحد الطاقم يصرخ على لعبة؟]"],[null,"…المفاتيح تقترب"],["egg-cut","[انقطع البث]"]]
    .forEach(([c,t],i)=>{const p=el("p",c,t);if(i===4)p.insertAdjacentHTML("beforeend",key);tx.append(p);});''')
rep('''.egg-tx p:nth-child(2){animation-delay:.6s}.egg-tx p:nth-child(3){animation-delay:1.3s}.egg-tx p:nth-child(4){animation-delay:2s}.egg-tx p:nth-child(5){animation-delay:2.7s}''','''.egg-tx p:nth-child(2){animation-delay:.6s}.egg-tx p:nth-child(3){animation-delay:1.2s}.egg-tx p:nth-child(4){animation-delay:1.8s}.egg-tx p:nth-child(5){animation-delay:2.4s}.egg-tx p:nth-child(6){animation-delay:3s}
.egg-tx .egg-yell{color:#b9b2d8;font-size:.84rem}''')
rep('''.egg-tx .egg-cut{color:#ff9d94;animation:egg-in .5s both 2.7s,egg-flick 1.2s steps(2) 3.2s 2}''','''.egg-tx .egg-cut{color:#ff9d94;animation:egg-in .5s both 3s,egg-flick 1.2s steps(2) 3.5s 2}''')
rep('''.egg-real{animation:egg-in .6s both 3.4s}''','''.egg-real{animation:egg-in .6s both 3.7s}''')
rep('''animation:egg-crawl 2.6s linear .4s both}''','''animation:egg-crawl 2.9s linear .4s both}''')
open(P,'w',encoding='utf-8').write(s);print('patch65 ok')
