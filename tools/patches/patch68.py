# الإصدار 1.4.1: سطر في fixes لأحدث إصدار، ورقم الإصدار في أسفل الموقع.
#  ما فيه: patch67 («لوحة حالة الطاقم» في بيضة «November 2011»).
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep(''' {v:"1.4",date:"2026-11-29",title:"إشارة من المشتري",items:[''',''' {v:"1.4",date:"2026-11-29",title:"إشارة من المشتري",fixes:[{v:"1.4.1",date:"2026-11-29",text:"الشيء المخفي في «اسأل أفق» صار فيه لوحة لطاقم المشتري الحقيقي: المركبات التي زارته فعلًا، مع حالة كل منها ومصدرها."}],items:[''')
rep('''<small class="ver">الإصدار 1.4 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.4.1 · آخر تحديث 29 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s);print('patch68 ok')
