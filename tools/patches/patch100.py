# 1.13.1 (خالد: «اللي تشوف افضل خيار»، 5 ديسمبر 2026، عن ظهور النسخة الإنجليزية في محركات البحث): لا noindex في
#  en/index.html، والصفحتان في sitemap.xml، وكل صفحة تشير إلى أختها بـ hreflang (كل هذا في build_en.py وbuild_public.py).
#  وهنا سطر «سجل التحديثات» ورقم الإصدار فقط.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('{v:"1.13",date:"2026-12-05",title:"النسخة الإنجليزية",fixes:[],items:[',
    '{v:"1.13",date:"2026-12-05",title:"النسخة الإنجليزية",fixes:[{v:"1.13.1",date:"2026-12-05",text:"النسخة الإنجليزية AI Horizon صارت تظهر في محركات البحث، ليجدها من يبحث بالإنجليزية."}],items:[')
rep('<small class="ver">الإصدار 1.13 · آخر تحديث 5 ديسمبر 2026</small>','<small class="ver">الإصدار 1.13.1 · آخر تحديث 5 ديسمبر 2026</small>')
open(P,'w',encoding='utf-8').write(s)
print('patch100 ok')
