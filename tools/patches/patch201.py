# 3.21.2: سماء أفق 1,024 نجمة على كوكبات دولها (الأرقام في tools/sky/visits.json)، وعرض الألف يبقى 1,001 ضوء
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r('الإصدار 3.21.1 · آخر تحديث','الإصدار 3.21.2 · آخر تحديث')
r('fixes:[{v:"3.21.1",','fixes:[{v:"3.21.2",date:"2026-12-24",text:"صارت «سماء أفق» 1,024 نجمة، ولكل دولة في كوكبتها عدد زياراتها كما سجّله العدّاد."},{v:"3.21.1",')
r('ينفتح عرض من "+N+" ضوء، واحد لكل زيارة سجّلها العدّاد: تكتب العدد','ينفتح عرض من 1,001 ضوء، واحد لكل زيارة سجّلها العدّاد حين بدأ الاحتفال: تكتب العدد')
open(P,'w',encoding='utf-8').write(s);print('patch201 ok')
