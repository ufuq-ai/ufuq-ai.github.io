# الإصدار 1.6: سطر سجل التحديثات ورقم الإصدار في أسفل الموقع. ما فيه: patch75–patch76 («قبو أفق الذكاء» والنص الأول).
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('''const CHANGELOG=[
 {v:"1.5",''','''const CHANGELOG=[
 {v:"1.6",date:"2026-11-29",title:"قبو أفق الذكاء",items:[
  "قبو سري لا يُفتح إلا لمن يجد المفاجآت السبع المخفية في الموقع. وفيه ماضي أفق الذكاء: نصه الأول، وشكله القديم، وقصة كل مفاجأة، وشهادة لمن يفتحه.",
  "كل مفاجأة مخفية تخبرك الآن كم وجدت منها."]},
 {v:"1.5",''')
rep('''<small class="ver">الإصدار 1.5.2 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.6 · آخر تحديث 29 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s);print('patch77 ok')
