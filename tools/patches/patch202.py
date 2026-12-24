# 3.21.3: «صاروخ الألف» وساعة العدّ رسمًا بأسلوب رسومات أفق بدل المجسمات (tools/fest/fest.js: calm)
import os,re
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r('الإصدار 3.21.2 · آخر تحديث 24 ديسمبر','الإصدار 3.21.3 · آخر تحديث 25 ديسمبر')
r('fixes:[{v:"3.21.2",','fixes:[{v:"3.21.3",date:"2026-12-25",text:"أعدنا رسم «صاروخ الألف» وساعة العدّ بأسلوب رسومات أفق البسيط، وبقي اللعب والعدّ كما كانا."},{v:"3.21.2",')
open(P,'w',encoding='utf-8').write(s);print('patch202 ok')
