# 3.21.1: بطاقات الاحتفال تحجز مكانها من أول لحظة (في tools/fest/fest.js)، وشكلها يصل قبلها (kfGo)
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r('الإصدار 3.21 · آخر تحديث 24 ديسمبر 2026','الإصدار 3.21.1 · آخر تحديث 24 ديسمبر 2026')
r('{v:"3.21",date:"2026-12-24",title:"ليلة الألف",','{v:"3.21",date:"2026-12-24",title:"ليلة الألف",fixes:[{v:"3.21.1",date:"2026-12-24",text:"بطاقات الاحتفال تأخذ مكانها من أول لحظة، فلا تقفز الصفحة وأنت تفتحها."}],')
r('function kfGo(h){if(!kfOn())return;if(typeof kfRoute==="function")return kfRoute(h);if(KF_P)return;KF_P=1;let n=0;const ok=()=>{if(++n===2&&typeof kfRoute==="function")kfRoute(location.hash.slice(1));},l=document.createElement("link"),j=document.createElement("script");l.rel="stylesheet";l.media="print";l.href=KF_CSS;l.onload=()=>{l.onload=null;l.media="all";let k=0;const w=()=>getComputedStyle(document.documentElement).getPropertyValue("--kf")||++k>90?ok():requestAnimationFrame(w);w();};j.src=KF_JS;j.onload=ok;j.onerror=l.onerror=()=>{KF_P=0;};document.head.append(l,j);}',
'''function kfGo(h){if(!kfOn())return;if(KF_P===2)return kfRoute(h);if(KF_P)return;KF_P=1; /* 3.21.1: الشكل نصًا في style، فلا يوقف سفاري رسم الصفحة ولا تظهر بطاقة قبل شكلها */
  const js=typeof kfRoute==="function"?0:new Promise((y,n)=>{const j=document.createElement("script");j.src=KF_JS;j.onload=y;j.onerror=n;document.head.append(j);});
  Promise.allSettled([fetch(KF_CSS).then(r=>r.ok?r.text():Promise.reject()),js]).then(([c,j])=>{if(c.status!=="fulfilled"||j.status!=="fulfilled"){KF_P=0;return;}const e=document.createElement("style");e.textContent=c.value;document.head.append(e);KF_P=2;kfRoute(location.hash.slice(1));});}''')
open(P,'w',encoding='utf-8').write(s);print('patch200 ok')
