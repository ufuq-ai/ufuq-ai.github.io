# الإصدار 1.8.1 (طلب خالد: «سو ١ و٢»): البصمة المخفية في بقية نصوص الموسوعة (القاموس، و«حقيقة أم خرافة»، وشرح المواضيع)
#  عبر fingerprint.mark_more، وحارس ثانٍ للشريط الأصفر داخل كود الموقع (GUARD2 في build_public.py). هنا سطر السجل والإصدار فقط.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep(''' {v:"1.8",date:"2026-11-29",title:"ختم المصدر",items:[''',''' {v:"1.8",date:"2026-11-29",title:"ختم المصدر",fixes:[{v:"1.8.1",date:"2026-11-30",text:"حماية أقوى لمحتوى الموسوعة من النسخ دون إذن، دون أي تغيير في ما تراه أو تقرؤه."}],items:[''')
rep('''<small class="ver">الإصدار 1.8 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.8.1 · آخر تحديث 30 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
print('patch85 ok')
