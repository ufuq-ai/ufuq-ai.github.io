# الإصدار 1.4: سطر سجل التحديثات ورقم الإصدار في أسفل الموقع، وعدد المعلومات في وصف الرابط.
#  ما فيه: patch63–patch65 (بيضة «November 2011» في «اسأل أفق»، ومعلومة جونو K314).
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
 {v:"1.3",''','''const CHANGELOG=[
 {v:"1.4",date:"2026-11-29",title:"إشارة من المشتري",items:[
  "في «اسأل أفق» شيء مخفي لمن سمع بترند «November 2011»… جرّب أن تكتبه.",
  "معلومة جديدة: ما مهمة «جونو» إلى المشتري؟"]},
 {v:"1.3",''')
rep('''<small class="ver">الإصدار 1.3 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.4 · آخر تحديث 29 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read()
assert b.count('313 معلومة موثقة بمصادرها')==1
open(B,'w',encoding='utf-8').write(b.replace('313 معلومة موثقة بمصادرها','314 معلومة موثقة بمصادرها'))
print('patch66 ok')
