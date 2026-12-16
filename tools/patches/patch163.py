# 3.1 «أقرب وأنعم» (17 ديسمبر 2026): «اسأل أفق» يجيب عن أسئلة كان يعتذر عنها حين تكون معلومة واحدة أقرب بوضوح،
# ويقول إنها أقرب ما عنده؛ وأقسام الصفحات تظهر بهدوء وأنت تنزل. يُطبَّق بعد patch162 (3.0).
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

CSS_NEW=r"""/* 3.1: أقسام الصفحة تظهر بهدوء وأنت تنزل، ومع كل انتقال بين الصفحات */
.rv{opacity:0;transform:translateY(16px)}
.rv.in{opacity:1;transform:none;transition:opacity .55s ease,transform .6s cubic-bezier(.2,.75,.2,1)}
@media print{.rv{opacity:1!important;transform:none!important}}
.msg .lead.near{color:#ffd796}
"""

JS_NEW=r"""/* ===== 3.1: أقسام الصفحة تظهر بهدوء =====
   كل قسم أو بطاقة تحت مستوى النظر يظهر بحركة خفيفة حين يقترب منها الزائر، وما في أعلى الصفحة يظهر متتابعًا عند فتحها.
   عرض فقط: لا يخفي شيئًا عن قارئ الشاشة، ويتوقف عند تقليل الحركة وفي الاختبارات الآلية. */
{const seen=new WeakSet(),SEL="#view>section.page-head .wrap>*,#view>.hero .wrap>*,#view>section.sec>.wrap>*,#view>section.sec>.wrap.duo>*,#view .tools>*,#view .lab>*,#view>article>*,#view>.qs>h2,#view .topics>*";
 const io="IntersectionObserver" in window?new IntersectionObserver(es=>{let k=0;es.forEach(en=>{if(!en.isIntersecting)return;const t=en.target;io.unobserve(t);
   t.style.transitionDelay=Math.min(k++,6)*70+"ms";t.classList.add("in");setTimeout(()=>{t.classList.remove("rv","in");t.style.transitionDelay="";},1100);});},{rootMargin:"0px 0px -6% 0px"}):null;
 const scan=()=>{if(!io||!ASK_ANIM())return;document.querySelectorAll(SEL).forEach(t=>{if(seen.has(t)||t.hidden)return;seen.add(t);t.classList.add("rv");io.observe(t);});};
 addEventListener("hashchange",()=>requestAnimationFrame(scan));requestAnimationFrame(scan);}

"""

CL_NEW=r""" {v:"3.1",date:"2026-12-17",title:"أقرب وأنعم",items:["«اسأل أفق» صار يجيب عن أسئلة كان يعتذر عنها، مثل «أبغى أصير رائد فضاء، وش لازم أدرس؟» و«هل صحيح أن بعض النجوم اللي نشوفها ماتت من زمان؟»: إذا كانت معلومة واحدة في الموسوعة أقرب لسؤالك بوضوح من غيرها، يعرضها ويقول لك إنها أقرب ما عنده. وصار ينجح في 334 من أسئلة الاختبار الـ394 بدل 327.","أقسام الصفحات وبطاقاتها صارت تظهر بحركة هادئة وأنت تنزل، وأعلى كل صفحة يظهر متتابعًا عند فتحها. ومن يفضّل تقليل الحركة يراها ثابتة كما كانت."]},
"""

edit('src/ai-horizon.html',[
 ('</style>\n',CSS_NEW+'</style>\n'),
 ('\nroute();\n</script>','\n'+JS_NEW+'route();\n</script>'),
 ('function kbPick(hits){const h=hits[0];return h&&h.score>=2&&h.cov>=KCOV&&!kbWeak(h)&&!kbOff(hits)?h:null;}',
  'function kbPick(hits){const h=hits[0];return h&&h.score>=2&&h.cov>=KCOV&&!kbWeak(h)&&!kbOff(hits)?h:kbNear(hits)?h:null;}\n'
  '/* 3.1: المعلومة الأعلى لا تغطي نصف وزن كلماتك، لكنها قوية (4 فأكثر) وتغطي أكثر من ثلثه، وتتقدم على التي تليها بفارق واضح (30%)،\n'
  '   وليست عن جرم غير الذي سألت عنه ولا ضعيفة بمعنى kbWeak؛ فيعرضها أفق على أنها أقرب ما عنده، ويقول ذلك */\n'
  'function kbNear(hits){const h=hits[0],n=hits[1];return !!h&&h.score>=4&&h.cov>=.35&&h.cov<KCOV&&!kbWeak(h)&&!(hits.ents&&chatOff(h.e,hits.ents))&&h.rank>=1.3*(n?n.rank:0);}'),
 ('    else l4.append(el("b",null,"اختار الجواب. "),kbPick(hits)?`تأكد',
  '    else if(kbNear(hits))l4.append(el("b",null,"اختار الجواب. "),`المعلومة الأعلى درجة غطّت ${pc} من وزن كلماتك، أقل من النصف، لكنها تتقدم بوضوح على التي تليها. فعرض نصها كما هو على أنه أقرب ما في الموسوعة لسؤالك، ونبّهك إلى ذلك.`);\n'
  '    else l4.append(el("b",null,"اختار الجواب. "),kbPick(hits)?`تأكد'),
 ('    if(deep)bubble.append(el("p","lead","🧠 بعد تفكير أعمق في معنى سؤالك، أظن أنك تسأل:"));',
  '    if(deep)bubble.append(el("p","lead","🧠 بعد تفكير أعمق في معنى سؤالك، أظن أنك تسأل:"));\n'
  '    else if(kbNear(hits))bubble.append(el("p","lead near","هذا أقرب ما وجدته في الموسوعة لسؤالك، وقد يجيب عن جزء منه:"));'),
 (' {v:"3.0",date:"2026-12-17",title:"أفق الجديد",items:[',CL_NEW+' {v:"3.0",date:"2026-12-17",title:"أفق الجديد",items:['),
 ('الإصدار 3.0 · آخر تحديث 17 ديسمبر 2026','الإصدار 3.1 · آخر تحديث 17 ديسمبر 2026'),
])
