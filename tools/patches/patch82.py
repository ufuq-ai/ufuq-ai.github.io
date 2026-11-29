# الإصدار 1.7.1: سطر التصليح في سجل التحديثات، ورقم الإصدار في أسفل الموقع، وعدد المعلومات في وصف الرابط.
#  ما فيه: patch81 وpatch83 (جولة فحص كاملة: أجوبة «اسأل أفق»، معلومة K320، لون الذهبي في الوضع الفاتح، أخوات «موت»).
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
B=os.path.join(D,'..','build_public.py')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep(''' {v:"1.7",date:"2026-11-29",title:"الوضع الفاتح والداكن",items:[''',
''' {v:"1.7",date:"2026-11-29",title:"الوضع الفاتح والداكن",fixes:[{v:"1.7.1",date:"2026-11-29",text:"مراجعة شاملة للموقع: «اسأل أفق» صار يجيب بدقة عن أكبر كوكب، وهل ستنفجر الشمس، وبُعد المريخ عن الشمس، وعدد الكواكب. ومعلومة جديدة: أول إنسان صعد إلى الفضاء. ولون ذهبي أوضح للقراءة في الوضع الفاتح."}],items:[''')
rep('''<small class="ver">الإصدار 1.7 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.7.1 · آخر تحديث 29 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read()
assert b.count('319 معلومة موثقة بمصادرها')==1
open(B,'w',encoding='utf-8').write(b.replace('319 معلومة موثقة بمصادرها','320 معلومة موثقة بمصادرها'))
print('patch82 ok')
