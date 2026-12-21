# 3.18 «أفق أسرع وأدق» (21 ديسمبر 2026): رقم الإصدار وسطر «سجل التحديثات». التعديلات نفسها في patch193.py (تصحيح معلومتين)
# وpatch194.py («اسأل أفق» للأسئلة الطويلة) وpatch195.py (الصالة والقاعة وقت الحاجة) وtools/seo.py (صفحات المواضيع لمحركات البحث).
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)
rep('الإصدار 3.17.1 · آخر تحديث 21 ديسمبر 2026','الإصدار 3.18 · آخر تحديث 21 ديسمبر 2026')
rep('const CHANGELOG=[\n','const CHANGELOG=[\n {v:"3.18",date:"2026-12-21",title:"أفق أسرع وأدق",items:['
 '"يفتح أفق على الجوال أسرع من قبل: صالة الألعاب وقاعة التجارب صارتا تُحمَّلان حين تحتاجهما، فصارت الصفحة الأولى أخف بنحو السدس.",'
 '"صار «اسأل أفق» يفهم أكثر الأسئلةَ الطويلة التي تبدأ بحكاية، مثل «أمس خرجنا إلى البر ولاحظت أن النجوم ترمش…».",'
 '"لكل موضوع من مواضيع الموسوعة الثمانية صفحة خاصة تظهر في محركات البحث، فيها أسئلته وأجوبته بمصادرها، وللقاموس صفحة أيضًا.",'
 '"تصحيح: تجربة DART قصّرت مدة دوران ديمورفوس 33 دقيقة كما تقول ناسا الآن، لا 32. وصار نص التحية العربية في أسطوانة فوياجر الذهبية كما تنقله المصادر، لا إعادة صياغة لترجمتها."]},\n')
rep('if(d){expandAll();d.hidden=false;d.open=true;requestAnimationFrame(()=>d.scrollIntoView({block:"center"}));return true;}','if(d){expandAll();d.hidden=false;d.open=true;requestAnimationFrame(()=>{d.scrollIntoView({block:"center"});const t=d.getBoundingClientRect().top;if(t<0)scrollTo(0,Math.max(0,scrollY+t-12));});return true;} /* 3.18: المعلومة الطويلة تبدأ من أعلاها (K13 في الإنجليزية كان أعلاه فوق الشاشة) */')
open(P,'w',encoding='utf-8').write(s)
print('patch196 ok')
