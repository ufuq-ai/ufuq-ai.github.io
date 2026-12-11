# 2.4 «سؤال اليوم» وترتيب الرئيسية للجوال، وقياس بقاء الزوار. خالد، 11 ديسمبر 2026: رأى في GoatCounter أن أغلب الزوار
# «ما تكمل فيه تطلع علطول»، وطلب أن نتعلم من الأبحاث كيف تشد المواقع زوارها، ثم وافق على الخطوة الأولى («يلا سو ١»).
# - الرئيسية: بعد أعلاها «سؤال اليوم» (كان «حقيقة اليوم» في أسفلها: السؤال أولًا، والجواب ومصدره بضغطة)، ثم «ابدأ من هنا»،
#   ثم البطاقات الجديدة والمؤقتة (الإشارة والاستطلاع والكسوف وأسبوع البحر). كانت «ابدأ من هنا» في الشاشة الرابعة على الجوال.
#   وبقي ما تحتها كما هو، وصارت «سماء اليوم» و«اختبر نفسك» بطاقتين بدل ثلاث.
# - العدّاد: خمسة أحداث بلا بيانات شخصية، كل واحد مرة في كل فتح للموقع، في النسخة العربية فقط: دخل الموقع، وبقي 30 ثانية
#   والصفحة ظاهرة، وفتح صفحة ثانية، ونزل إلى نصف الرئيسية، وكشف جواب «سؤال اليوم». ومعها سطر الخصوصية.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
DATE='2026-12-11'
DATE_AR='11 ديسمبر 2026'

# ---- التنسيق
rep('.start-sec{padding-bottom:0}',
    '.start-sec{padding-bottom:0}\n'
    '/* 2.4 «سؤال اليوم» بعد أعلى الرئيسية، وأسبوع البحر صار آخر البطاقات المؤقتة */\n'
    '.qd-sec,.sea-sec{padding-bottom:0}\n'
    '.qd h3{font-size:1.3rem}\n'
    '.qd h3,.qd p{max-width:65ch}\n'
    '.qd-hint{font-size:.92rem}\n'
    '.qd-ans{display:flex;flex-direction:column;gap:10px}\n'
    '.qd-ans:focus{outline:none}\n'
    '@media (prefers-reduced-motion:no-preference){.qd-ans:not([hidden]){animation:qd-in .35s ease-out}}\n'
    '@keyframes qd-in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}')

# ---- ترتيب الرئيسية
rep('''  <div id="sea-home"></div>
  <div id="sg-home"></div>
  <div id="poll-home"></div>
  <div id="ecl-home"></div>
  <div id="start-sec"></div>
''','''  <section class="sec qd-sec"><div class="wrap"><div class="card qd" id="fact"></div></div></section>
  <div id="start-sec"></div>
  <div id="sg-home"></div>
  <div id="poll-home"></div>
  <div id="ecl-home"></div>
  <div id="sea-home"></div>
''')
rep('''  <section class="sec" style="padding-top:0"><div class="wrap trio">
    <div class="card" id="fact"></div>
    <a class="card sky-card" id="sky" href="#tools"></a>''','''  <section class="sec" style="padding-top:0"><div class="wrap duo">
    <a class="card sky-card" id="sky" href="#tools"></a>''')

# ---- «سؤال اليوم»
rep('''  function fact(){
    const e=KQ[fi],f=$("#fact");f.replaceChildren();
    f.append(el("span","kick","حقيقة اليوم · "+CAT_NAMES[e.c]),el("h3",null,e.t),el("p",null,e.a),metaFor(e));
    const row=el("div","row");
    const more=el("button","btn btn-soft","حقيقة أخرى");more.type="button";more.onclick=()=>{let n;do{n=Math.floor(Math.random()*KN);}while(n===fi);fi=n;fact();};
    const go=el("a","btn btn-line","اقرأ في قسمها");go.href="#topic-"+e.c;go.onclick=ev=>{ev.preventDefault();markRead(rk(e));goTo(e);};
    row.append(more,go);f.append(row);
  }''','''  /* 2.4 «سؤال اليوم» (كان «حقيقة اليوم» في أسفل الرئيسية): السؤال أولًا، فيفكّر الزائر في جوابه، ثم يكشفه بضغطة مع مصدره.
     كشف الجواب يُحسب قراءة للمعلومة، وحدث في العدّاد (visit-qd) */
  function fact(){
    const e=KQ[fi],f=$("#fact");f.replaceChildren();
    const hint=el("p","muted qd-hint","فكّر في جوابك قبل أن تكشفه."),ans=el("div","qd-ans");ans.hidden=true;ans.tabIndex=-1;
    ans.append(el("p",null,e.a),metaFor(e));
    f.append(el("span","kick","سؤال اليوم · "+CAT_NAMES[e.c]),el("h3",null,e.t),hint,ans);
    const row=el("div","row");
    const show=el("button","btn btn-accent","اكشف الجواب");show.type="button";
    const go=el("a","btn btn-line","اقرأ في قسمها ←");go.href="#topic-"+e.c;go.hidden=true;go.onclick=ev=>{ev.preventDefault();markRead(rk(e));goTo(e);};
    show.onclick=()=>{hint.remove();ans.hidden=false;show.remove();go.hidden=false;markRead(rk(e));visitCount("qd");ans.focus({preventScroll:true});};
    const more=el("button","btn btn-soft","سؤال آخر");more.type="button";
    more.onclick=()=>{let n;do{n=Math.floor(Math.random()*KN);}while(n===fi);fi=n;fact();$("#fact .btn-soft").focus({preventScroll:true});};
    row.append(show,go,more);f.append(row);
  }''')

# ---- العدّاد: هل يكمل الزوار؟
rep('function route(){\n','''/* 2.4 هل يكمل الزوار؟ خمسة أحداث في العدّاد، كل واحد مرة واحدة في كل فتح للموقع، في النسخة العربية فقط، بلا أي بيانات شخصية:
   دخل الموقع (أساس النسب)، وبقي 30 ثانية والصفحة ظاهرة أمامه (لا يُحسب الوقت والموقع في الخلفية)، وفتح صفحة ثانية غير التي دخل منها،
   ونزل إلى نصف الرئيسية، وكشف جواب «سؤال اليوم». في لوحة العدّاد: اكتب visit في البحث، واقسم كل رقم على «دخل الموقع».
   ينتظر ملف العدّاد إن تأخر تحميله (حتى 30 ثانية)، و«لا تحسب زياراتي» يوقفها كلها مثل بقية العدّاد */
const VISIT_EV={enter:"زيارة: دخل الموقع","30s":"زيارة: بقي 30 ثانية",page2:"زيارة: فتح صفحة ثانية",half:"زيارة: نزل إلى نصف الرئيسية",qd:"زيارة: كشف جواب «سؤال اليوم»"};
const visitSent={};let visitFirst=null;
function visitCount(k,n){if(document.documentElement.lang==="en"||(visitSent[k]&&!n))return;visitSent[k]=1;
  try{const g=window.goatcounter;if(g&&typeof g.count==="function")g.count({path:"visit-"+k,title:VISIT_EV[k],event:true});
    else if(g&&(n||0)<15)setTimeout(()=>visitCount(k,(n||0)+1),2000);}catch(_){}}
function visitRoute(h){const pg=h||"home";
  if(visitFirst!==null){if(pg!==visitFirst)visitCount("page2");return;}
  visitFirst=pg;visitCount("enter");
  let sec=0;const iv=setInterval(()=>{if(document.visibilityState==="visible"&&++sec>=30){clearInterval(iv);visitCount("30s");}},1000);
  const sc=()=>{if(!$("#view .hero")||scrollY+innerHeight<document.documentElement.scrollHeight/2)return;
    removeEventListener("scroll",sc);visitCount("half");};
  addEventListener("scroll",sc,{passive:true});}
function route(){
''')
rep('''  const h=location.hash.slice(1);
  let kept=false;''','''  const h=location.hash.slice(1);
  visitRoute(h);
  let kept=false;''')

# ---- سطر الخصوصية
rep('وكم صوتًا نال كل خيار في استطلاع «تحديث أفق الجاي»، دون أن نحفظ نص أي سؤال.',
    'وكم صوتًا نال كل خيار في استطلاع «تحديث أفق الجاي»، دون أن نحفظ نص أي سؤال. ولنعرف هل يفيدك الموقع، نعدّ كم زيارة بقيت فيه 30 ثانية، '
    'وكم زيارة فُتحت فيها صفحة ثانية، أو نزلت إلى نصف الرئيسية، أو كُشف فيها جواب «سؤال اليوم»، دون أن نعرف من صاحبها.')

# ---- سجل التحديثات ورقم الإصدار
rep('const CHANGELOG=[\n','''const CHANGELOG=[
 {v:"2.4",date:"'''+DATE+'''",title:"سؤال اليوم",items:[
   "«سؤال اليوم» مكان «حقيقة اليوم»، وصار في أول الرئيسية: سؤال من الموسوعة، فكّر في جوابه ثم اكشفه بضغطة، ومعه مصدره ورابط لقسمه. وزر «سؤال آخر» إن أردت غيره.",
   "رتّبنا الرئيسية لتعرف من أول نظرة من أين تبدأ: بعد «سؤال اليوم» تأتي «ابدأ من هنا»، ثم الجديد في أفق: «إشارة أفق» والاستطلاع والكسوف وأسبوع البحر.",
   "ولنعرف هل يفيدك أفق فنحسّنه، صرنا نعدّ كم زيارة بقيت في الموقع 30 ثانية، وكم زيارة فتحت فيه صفحة ثانية، دون أي بيانات شخصية. التفاصيل في «الحقوق وشروط الاستخدام» في صفحة «عن المشروع»."]},
''')
rep('الإصدار 2.3.2 · آخر تحديث 11 ديسمبر 2026','الإصدار 2.4 · آخر تحديث '+DATE_AR)
open(P,'w',encoding='utf-8').write(s)
print('patch123 ok')
