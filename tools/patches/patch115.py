# 2.2.1 مفاتيح الإعدادات فيروزية في أسبوع «بحر الأحزان» (خالد، 9 ديسمبر 2026: «اي»):
#  - المفتاح المفعّل أحمر دائمًا (من أيام وضع الرصد الأحمر)، ومع ثيم البحر يصير فيروزيًا.
#  - في وضع الرصد الأحمر لا يتغير شيء (sea-on لا يطبَّق مع red-mode).
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

rep('.sea-card{display:flex;',
    ':root.sea-on:not(.red-mode) .sw[aria-checked="true"]{background:#0e6b78;border-color:#6fd0dc}\n.sea-card{display:flex;')
rep('''   "لا يعجبك؟ زر في البطاقة ومفتاح في الإعدادات يرجّعان شكل أفق المعتاد في أي وقت."]},''',
    '''   "لا يعجبك؟ زر في البطاقة ومفتاح في الإعدادات يرجّعان شكل أفق المعتاد في أي وقت."],fixes:[{v:"2.2.1",date:"2026-12-09",text:"مفاتيح الإعدادات المفعّلة تصير فيروزية مع ثيم البحر بدل الأحمر."}]},''')
rep('الإصدار 2.2 · آخر تحديث 9 ديسمبر 2026','الإصدار 2.2.1 · آخر تحديث 9 ديسمبر 2026')
open(P,'w',encoding='utf-8').write(s)
print('ok')
