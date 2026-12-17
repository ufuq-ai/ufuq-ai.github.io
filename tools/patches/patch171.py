# 3.4: رقم الإصدار وسجل التحديثات لـ«اسأل أفق يفهم الأسئلة الطويلة» (المحرك في patch170).
import os
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(rel,a[:70],s.count(a));s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
edit('src/ai-horizon.html',[
 ('<small class="ver">الإصدار 3.3 · آخر تحديث 17 ديسمبر 2026</small>','<small class="ver">الإصدار 3.4 · آخر تحديث 17 ديسمبر 2026</small>'),
 ('const CHANGELOG=[\n','const CHANGELOG=[\n {v:"3.4",date:"2026-12-17",title:"«اسأل أفق» يفهم الأسئلة الطويلة",items:['
  '"«اسأل أفق» صار يفهم السؤال الطويل الذي تحكي فيه قصة قبل أن تسأل، أو تسأل فيه أكثر من شيء، فيجد المعلومة التي تجيبه بدل أن يعتذر.",'
  '"تعلّم متى يجيب ومتى يعتذر من آلاف الأسئلة، فزادت أجوبته الصحيحة دون أن تزيد أجوبته الخاطئة، وما زال يعتذر عن الأسئلة التي ليست في الموسوعة.",'
  '"الجواب نفسه نص الموسوعة كما هو مع مصدره، وإن كان أقرب ما عنده لا جوابًا كاملًا يقول ذلك.",'
  '"كل هذا في ملف صغير لا يُحمَّل إلا حين تفتح «اسأل أفق»."]},\n'),
])
print('patch171 ok')
