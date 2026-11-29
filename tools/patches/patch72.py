# الإصدار 1.5: سطر سجل التحديثات ورقم الإصدار في أسفل الموقع، وعدد المعلومات في وصف الرابط.
#  ما فيه: patch69–patch71 (ست مفاجآت مخفية، وخمس معلومات K315–K319). السطر لا يكشف أماكن المفاجآت.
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
 {v:"1.4",''','''const CHANGELOG=[
 {v:"1.5",date:"2026-11-29",title:"مفاجآت مخفية",items:[
  "في الموقع ست مفاجآت مخفية جديدة، في صفحات مختلفة، لمحبي بعض الألعاب والمسلسلات… ابحث عنها. وكل مفاجأة تكشف لك معلومة فضاء حقيقية.",
  "خمس معلومات جديدة: العناكب في محطة الفضاء، وأول الحيوانات في الفضاء، ومهمة دراغونفلاي إلى تيتان، وهل للكون حافة، وكيف أُصلح عطل فوييجر 1 من بعيد."]},
 {v:"1.4",''')
rep('''<small class="ver">الإصدار 1.4.1 · آخر تحديث 29 نوفمبر 2026</small>''','''<small class="ver">الإصدار 1.5 · آخر تحديث 29 نوفمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read()
assert b.count('314 معلومة موثقة بمصادرها')==1
open(B,'w',encoding='utf-8').write(b.replace('314 معلومة موثقة بمصادرها','319 معلومة موثقة بمصادرها'))
print('patch72 ok')
