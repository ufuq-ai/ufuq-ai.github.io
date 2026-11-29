# الإصدار 1.7: سطر سجل التحديثات ورقم الإصدار في أسفل الموقع. ما فيه: patch79 (الوضع الفاتح والداكن).
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('''const CHANGELOG=[
 {v:"1.6",''','''const CHANGELOG=[
 {v:"1.7",date:"2026-11-29",title:"الوضع الفاتح والداكن",items:[
  "زر جديد أعلى الصفحة يبدّل بين الوضع الفاتح والداكن بضغطة، وفي الإعدادات «المظهر»: تلقائي يتبع جهازك، أو فاتح، أو داكن."]},
 {v:"1.6",''')
rep('''<small class="ver">الإصدار 1.6 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.7 · آخر تحديث 29 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s);print('patch80 ok')
