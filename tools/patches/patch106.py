# 1.15.2 (خالد: «اي كلهم»، 8 ديسمبر 2026): نشرة أفق في سبستاك توقفت، فصار رابطها يفتح صفحة مقفلة.
#  - شيل بطاقة «نشرة أفق» من آخر الرئيسية (NL_CARD) مع تنسيقها (.nl) وكودها (NL_URL وnlCount ومستمع الضغطات).
#  - سطر «تابع جديدنا في نشرة أفق على سبستاك» في أسفل كل صفحة صار «كل جديد أفق تجده هنا في الموقع، في سجل التحديثات»
#    (والنسخة الإنجليزية في tools/src/en/ui.py: جملة بلا رابط، لأن لا سجل تحديثات فيها).
#  - سطر الخصوصية في «عن المشروع» لم يعد يذكر عدّ ضغطات رابط النشرة (من 1.12.1)، وكذلك الإنجليزي في overrides.js.
#  - سجل التحديثات القديم (1.12 و1.13.2) يبقى كما هو، فهو تاريخ.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
def cut(a,b):
    """احذف من بداية a إلى نهاية b (مرة واحدة)."""
    global s
    assert s.count(a)==1,(s.count(a),a[:70])
    i=s.index(a);j=s.index(b,i)+len(b)
    assert s.count(b,i)>=1 and j-i<6000,(j-i,b[:70])
    s=s[:i]+s[j:]
# التنسيق
cut('/* نشرة أفق (1.12): بطاقة في آخر الرئيسية بألوان سماء أفق، ورابط في أسفل كل صفحة */\n','.nl-btn{flex:none}\n')
# البطاقة في الرئيسية
rep('\n  <section class="sec" style="padding-top:0"><div class="wrap">${NL_CARD}</div></section>`;','`;')
# الكود
cut('/* نشرة أفق (1.12): سبستاك @ufuqai.','document.addEventListener("click",e=>{const a=e.target&&e.target.closest&&e.target.closest("a[data-nl]");if(a)nlCount(a.dataset.nl);});\n')
# أسفل كل صفحة
rep('<p class="copy">تابع جديدنا في <a href="https://ufuqai.substack.com/" target="_blank" rel="noopener" data-nl="foot">نشرة أفق على سبستاك</a>.</p>',
    '<p class="copy">كل جديد أفق تجده هنا في الموقع، في <a href="#changelog" id="news-link">سجل التحديثات</a>.</p>')
assert 'substack' not in s and 'NL_URL' not in s and 'NL_CARD' not in s and 'data-nl' not in s and 'nlCount' not in s
# سطر الخصوصية
rep('على تعليقاته، وكم مرة فُتح رابط «نشرة أفق»، دون أن نحفظ نص أي سؤال.','على تعليقاته، دون أن نحفظ نص أي سؤال.')
# سجل التحديثات والإصدار
rep(' {v:"1.15",date:"2026-12-07",title:"أفق يتذكرك",fixes:[{v:"1.15.1",',
    ' {v:"1.15",date:"2026-12-07",title:"أفق يتذكرك",fixes:[{v:"1.15.2",date:"2026-12-08",text:"شلنا بطاقة «نشرة أفق» ورابطها، لأن النشرة في سبستاك توقفت. وكل جديد أفق تجده هنا في الموقع، في «سجل التحديثات»."},{v:"1.15.1",')
rep('<small class="ver">الإصدار 1.15.1 · آخر تحديث 7 ديسمبر 2026</small>','<small class="ver">الإصدار 1.15.2 · آخر تحديث 8 ديسمبر 2026</small>')
open(P,'w',encoding='utf-8').write(s)

# النسخة الإنجليزية
U=os.path.join(D,'..','src','en','ui.py')
u=open(U,encoding='utf-8').read()
o=("    ('<p class=\"copy\">تابع جديدنا في <a href=\"https://ufuqai.substack.com/\" target=\"_blank\" rel=\"noopener\" data-nl=\"foot\">نشرة أفق على سبستاك</a>.</p>',\n"
   "     '<p class=\"copy\">Follow our news in the <a href=\"https://ufuqai.substack.com/\" target=\"_blank\" rel=\"noopener\" data-nl=\"foot\">AI Horizon newsletter on Substack</a> (in Arabic).</p>'),")
n=("    ('<p class=\"copy\">كل جديد أفق تجده هنا في الموقع، في <a href=\"#changelog\" id=\"news-link\">سجل التحديثات</a>.</p>',\n"
   "     '<p class=\"copy\">Everything new on AI Horizon is right here on this site.</p>'),")
assert u.count(o)==1,u.count(o)
u=u.replace(o,n);open(U,'w',encoding='utf-8').write(u)
O=os.path.join(D,'..','src','en','overrides.js')
v=open(O,encoding='utf-8').read()
o2="were found, how many times “joke mode” was switched on and its 😂 button pressed, and how many times the newsletter link was opened, without saving the text of any question."
n2="were found, and how many times “joke mode” was switched on and its 😂 button pressed, without saving the text of any question."
assert v.count(o2)==1,v.count(o2)
v=v.replace(o2,n2);open(O,'w',encoding='utf-8').write(v)
print('patch106 ok')
