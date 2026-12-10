# 2.2.5 أفق يفتح أسرع على الجوال (خالد، 10 ديسمبر 2026: «نقدر نصقل كود المشروع اكثر؟» ثم «تم يلا سو افضل خيار»).
# القياس قبله (Lighthouse للجوال): الصفحة تقفز وهي تفتح (CLS 0.77)، ويعلق الجوال قبل أن يستجيب، والخطوط تنتظر Google.
#  - <main id="view"> فارغ حتى يرسمه الكود، فكان التذييل يظهر أعلى الشاشة ثم يقفز إلى أسفل. صار للفارغ طول الشاشة.
#  - أعلى الرئيسية (الشارة والعنوان والسطر الأول) يكتبه build_public.py في الصفحة نفسها داخل .pre-home، فيظهر قبل أن
#    يعمل الكود. هنا ألوانه (طول الشاشة، ويُخفى في الصفحات الأخرى بـ pre-off)، وroute() يزيله قبل أن يرسم أي صفحة.
#  - فهرس البحث كان أثقل ما يعمل قبل ظهور الصفحة. صار يُبنى بعد ظهورها على دفعات صغيرة (kStep وkWarm)،
#    ويكتمل فورًا إن بحث الزائر قبل ذلك (kReady). الترتيب نفسه (كلمات الموسوعة كلها أولًا ثم الفهرس)، فالنتائج نفسها.
#  - نجوم الرئيسية تُرسم أول مرة من ResizeObserver بعد أن يحسب المتصفح الصفحة، لا قبله (كان يجبره على حسابها مبكرًا).
#  - الخطوط من المستودع (fonts/) بدل Google Fonts: في tools/fonts.py وbuild_public.py وbuild_en.py، لا في هذا الملف،
#    فنسخة Claude تبقى كما هي.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# 1) التذييل لا يقفز
W='.wrap{max-width:1080px;margin-inline:auto;padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px))}\n'
rep(W,W+'/* 2.2.5: قبل أن يرسم الكود الصفحة يبقى مكانها بطول الشاشة، فلا يظهر التذييل أعلاها ثم يقفز إلى أسفل. ويزول وحده حين تمتلئ.\n'
        '   وفي الموقع العام يكون فيها أعلى الرئيسية مكتوبًا (.pre-home من build_public.py)، ويُخفى إن فُتحت صفحة أخرى (pre-off) */\n'
        '#view:empty,.pre-home{min-height:100vh}html.pre-off .pre-home>*{visibility:hidden}\n')

# 2) فهرس البحث بعد ظهور الصفحة
rep('''const KB_VOCAB=new Set();
KB.forEach(e=>[e.k,e.t,e.a].forEach(x=>knorm(ktn(x)).split(/[^\\p{L}\\p{N}]+/u).forEach(w=>{if(!w)return;KB_VOCAB.add(w);
  for(const p of KPRE) if(w.startsWith(p)&&w.length-p.length>=2){KB_VOCAB.add(w.slice(p.length));break;}})));
function kstem(t){
''','''const KB_VOCAB=new Set();
/* 2.2.5: هذه الكلمات وفهرس البحث (KB_INDEX) وأخوات الكلمات (KSYN) وكلمات الصياغة (KFILL) لا تُبنى قبل ظهور الصفحة:
   kStep يبني n معلومة في كل مرة، وkWarm يشغّله في أوقات فراغ الجهاز بعد أن تظهر، وkReady يكمل الباقي فورًا إن سبقه بحث.
   الترتيب نفسه: كلمات الموسوعة كلها أولًا ثم الفهرس، فالنتائج نفسها */
const KB0=KB.length,kIdx=[];let kV=0,kI=0,kOK=false,kIn=false;
function kStep(n){kIn=true;try{
  for(;n>0&&kV<KB0;n--,kV++)[KB[kV].k,KB[kV].t,KB[kV].a].forEach(x=>knorm(ktn(x)).split(/[^\\p{L}\\p{N}]+/u).forEach(w=>{if(!w)return;KB_VOCAB.add(w);
    for(const p of KPRE) if(w.startsWith(p)&&w.length-p.length>=2){KB_VOCAB.add(w.slice(p.length));break;}}));
  for(;n>0&&kI<KB0;n--,kI++){const e=KB[kI];kIdx.push({e,f:[[new Set(ktoks(e.k)),3],[new Set(ktoks(e.t)),2],[new Set(ktoks(e.a)),1]]});}
  if(kI>=KB0&&!kOK){ktoks(KFILL_W).forEach(w=>KFILL.add(w));kSyn();KB_INDEX=kIdx;kOK=true;}
}finally{kIn=false;}}
function kReady(){if(!kOK&&!kIn)kStep(Infinity);}
function kWarm(){if(kOK)return;const go=d=>{do kStep(20);while(!kOK&&d&&d.timeRemaining&&d.timeRemaining()>8);kWarm();};
  if(window.requestIdleCallback)requestIdleCallback(go,{timeout:1500});else setTimeout(go,30);}
addEventListener("load",()=>setTimeout(kWarm,300));
function kstem(t){
  kReady();
''')
rep('const KFILL=new Set(ktoks("ماهو ماهي','const KFILL=new Set(),KFILL_W=("ماهو ماهي')
rep('كذا مو"));','كذا مو");')
rep('let KB_INDEX = KB.map(e=>({e,f:[[new Set(ktoks(e.k)),3],[new Set(ktoks(e.t)),2],[new Set(ktoks(e.a)),1]]}));\n','let KB_INDEX = [];\n')
rep('function searchKB(q){\n  const qt=[...new Set(ktoks(q))];','function searchKB(q){\n  kReady();const qt=[...new Set(ktoks(q))];')
rep('const KSYN=new Map();\nKSYN_G.forEach(g=>{','const KSYN=new Map();\nconst kSyn=()=>KSYN_G.forEach(g=>{')
rep('function kalts(w){return KSYN.get(w)||','function kalts(w){kReady();return KSYN.get(w)||')
rep('  if(KB_TOKS_OF!==KB_INDEX){KB_TOKS=new Map();','  kReady();if(KB_TOKS_OF!==KB_INDEX){KB_TOKS=new Map();')

# أعلى الرئيسية المكتوب في الصفحة يزول قبل رسم أي صفحة
rep('function route(){\n  if(/^#(no-count|count-me)$/.test(location.hash))',
    'function route(){\n  const pre=$("#view>.pre-home");if(pre)pre.remove(); /* 2.2.5: أعلى الرئيسية المكتوب في الصفحة (build_public.py) */\n  if(/^#(no-count|count-me)$/.test(location.hash))')

# 3) النجوم
rep('  build();const ro=new ResizeObserver(build);ro.observe(cv);\n',
    '  /* 2.2.5: أول رسم من ResizeObserver، بعد أن يحسب المتصفح الصفحة ومقاس اللوحة، فلا يُجبر على حسابها قبل وقتها */\n'
    '  const ro=new ResizeObserver(build);ro.observe(cv);\n')

# سجل التحديثات والرقم
rep('fixes:[{v:"2.2.4",','fixes:[{v:"2.2.5",date:"2026-12-10",text:"صار أفق يفتح أسرع على الجوال: يظهر أعلى الرئيسية فورًا، وخطوطه تأتي من الموقع نفسه بدل موقع آخر، ويتجهز البحث بعد ظهور الصفحة لا قبله، ولم تعد الصفحة تقفز وهي تفتح."},{v:"2.2.4",')
rep('الإصدار 2.2.4 · آخر تحديث 10 ديسمبر 2026','الإصدار 2.2.5 · آخر تحديث 10 ديسمبر 2026')
assert 'KB.map(e=>({e,f:' not in s.split('const buildIndex=')[0]
open(P,'w',encoding='utf-8').write(s)
print('ok')
