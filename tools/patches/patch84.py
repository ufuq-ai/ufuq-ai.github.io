# الإصدار 1.8 «ختم المصدر» (طلب خالد بعد جولة أنظمة الحماية):
#  1) ختم المصدر عند النسخ: من ينسخ من الموقع فقرة (40 حرفًا فأكثر) يُضاف تحتها «المصدر: «أفق الذكاء» ورابط الصفحة».
#     لا يمس النسخ من خانات الكتابة، ولا يحذف البصمة المخفية. في النسخة العامة فقط (build_public.py)، مثل البصمة والشريط.
#  2) <link rel="canonical"> في النسخة العامة: يخبر محركات البحث أن ufuq-ai.github.io هو الأصل.
#  3) سطر سجل التحديثات 1.8 ورقم الإصدار في أسفل الموقع.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
B=os.path.join(D,'..','build_public.py')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('''const CHANGELOG=[
 {v:"1.7",''','''const CHANGELOG=[
 {v:"1.8",date:"2026-11-29",title:"ختم المصدر",items:[
  "إذا نسخت فقرة من الموسوعة لتقتبسها، يُضاف تحتها تلقائيًا اسم «أفق الذكاء» ورابط الصفحة، ليسهل عليك ذكر المصدر.",
  "وأضفنا علامة تخبر محركات البحث أن هذا هو الموقع الأصلي، فيظهر قبل أي نسخة منقولة منه."]},
 {v:"1.7",''')
rep('''<small class="ver">الإصدار 1.7.1 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.8 · آخر تحديث 29 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)

b=open(B,encoding='utf-8').read()
def brep(o,n):
    global b
    assert b.count(o)==1,(b.count(o),o[:70])
    b=b.replace(o,n)
brep('''# works offline (sw.js in the repo root)''','''# ختم المصدر عند النسخ (1.8): نسخ فقرة من الموقع (40 حرفًا فأكثر بلا مسافات) يضيف تحتها المصدر ورابط الصفحة الأصلية.
# لا يعمل داخل خانات الكتابة، ويبقي البصمة المخفية في النص، ويضع الرابط على ufuq-ai.github.io حتى في نسخة منقولة.
COPYSRC=('<script>document.addEventListener("copy",function(e){try{'
 'var t=e.target,el=t&&(t.nodeType===1?t:t.parentElement);if(el&&el.closest&&el.closest("input,textarea,[contenteditable]"))return;'
 'var s=window.getSelection();if(!s||s.isCollapsed||!s.rangeCount||!e.clipboardData)return;'
 'var x=s.toString();if(x.replace(/[\\\\s\\\\u200b\\\\u2060-\\\\u2064]/g,"").length<40)return;'
 'var h=location.hash,u="https://ufuq-ai.github.io/"+(/^#[\\\\w-]+$/.test(h)?h:""),l="المصدر: «أفق الذكاء» "+u,d=document.createElement("div");'
 'for(var i=0;i<s.rangeCount;i++)d.appendChild(s.getRangeAt(i).cloneContents());'
 'e.clipboardData.setData("text/plain",x+"\\\\n\\\\n"+l);'
 'e.clipboardData.setData("text/html",d.innerHTML+"<p>المصدر: «أفق الذكاء» <a href=\\\\""+u+"\\\\">"+u+"</a></p>");'
 'e.preventDefault();}catch(_){}});</script>')
# works offline (sw.js in the repo root)''')
brep('''+head+'</head><body>'+body+GUARD+SW+GC+'</body></html>')''','''+head+'</head><body>'+body+GUARD+COPYSRC+SW+GC+'</body></html>')''')
brep('''<link rel="manifest"''','''<link rel="canonical" href="https://ufuq-ai.github.io/"><link rel="manifest"''')
open(B,'w',encoding='utf-8').write(b)
print('patch84 ok')
