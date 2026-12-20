# 3.15 «أفق على شاشتك الرئيسية» (20 ديسمبر 2026): بطلب خالد («سوه تطبيق ويب»، بدل متجر أبل بـ99 دولارًا في السنة).
# أفق كان يُثبَّت ويعمل دون إنترنت منذ ديسمبر (manifest.webmanifest و sw.js وسطر «ثبّت أفق على جوالك» في الإعدادات)، وهذا الإصدار يكمّله:
#  1) apple-touch-icon.png صار مربعًا كاملًا (من icon-maskable.svg). القديم بزوايا شفافة وإطار، فكان الآيفون يعبي الزوايا أسود.
#  2) شاشات فتح للآيفون والآيباد (splash/، يرسمها tools/brand/splash.js، وروابطها يضيفها build_public.py من splash.json)،
#     بدل الوميض الأبيض لحظة فتح أفق المثبّت.
#  3) لون شريط الجوال (theme-color) يتبع مظهر أفق: أبيض في الفاتح، وليلي في الغامق والوضع الأحمر (appBar). وفي رأس الصفحة العامة
#     سطر صغير يضبطه قبل الرسم، ويضبط معه شريط ساعة الآيفون في أفق المثبّت (apple-mobile-web-app-status-bar-style).
#  4) دعوة «أضف أفق إلى شاشتك الرئيسية» (.a2hs) تظهر مرة واحدة فقط، في الزيارة الثانية بعد 20 ثانية: على الآيفون خطوات سفاري،
#     وعلى أندرويد زر «أضف» (beforeinstallprompt). لا تظهر في المثبّت، ولا داخل تطبيقات مثل سناب، ولا على الكمبيوتر، ولا في الوضع
#     الأحمر، ولا فوق نافذة أو محادثة مفتوحة، ولا في النسخة الإنجليزية ولا نسخة Claude (لا manifest فيهما). ufuq-a2hs في المتصفح.
#     ولا في متصفح آلي (navigator.webdriver) حتى لا تغطي أزرار الاختبارات، إلا إن وضع الاختبار window.__a2test (tests/flows.js).
#  5) أحداث GoatCounter: a2hs-shown و a2hs-add و a2hs-no، و app-open مرة في كل زيارة لأفق المثبّت.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)
assert 'function a2Show' not in s,'already applied'

# ===== التنسيق =====
CSS=r'''
/* 3.15 «أضف أفق إلى شاشتك الرئيسية»: بطاقة صغيرة فوق أسفل الشاشة، مرة واحدة فقط */
.a2hs{position:fixed;z-index:41;left:calc(12px + env(safe-area-inset-left,0px));right:calc(12px + env(safe-area-inset-right,0px));bottom:calc(84px + env(safe-area-inset-bottom,0px));
  max-width:440px;margin-inline:auto;display:grid;grid-template-columns:auto 1fr auto;gap:4px 12px;align-items:start;padding:14px 14px 14px 10px;
  background:var(--surface);color:var(--fg);border:1px solid var(--line);border-radius:22px;
  box-shadow:0 22px 50px -18px rgba(20,10,60,.55),0 0 0 1px rgba(139,92,255,.08);animation:a2-in .45s cubic-bezier(.2,.9,.3,1.2) both}
.a2hs.out{animation:a2-out .3s ease forwards}
.a2hs>img{width:50px;height:50px;border-radius:12px;box-shadow:0 6px 16px -6px rgba(40,20,120,.6);grid-row:span 2}
.a2-t b{display:block;font:700 1rem/1.4 var(--f-display);margin-top:1px}
.a2-t span{display:block;font-size:.86rem;line-height:1.6;color:var(--muted);margin-top:2px}
.a2-t .a2-sh{display:inline-block;width:1.15em;height:1.15em;vertical-align:-.2em;color:var(--accent)}
.a2-t small{display:block;font-size:.78rem;color:var(--muted);opacity:.85;margin-top:3px}
.a2-x{width:32px;height:32px;margin:-4px -2px 0 0;display:grid;place-items:center;border:0;border-radius:50%;background:var(--surface-2);color:var(--muted);cursor:pointer}
.a2-x svg{width:14px;height:14px}
.a2-x:focus-visible,.a2-go:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.a2-go{grid-column:2/4;justify-self:start;margin-top:8px;padding:8px 22px;border:0;border-radius:999px;background:var(--accent);color:var(--accent-ink);font:700 .92rem var(--f-display);cursor:pointer}
@keyframes a2-in{from{opacity:0;transform:translateY(18px) scale(.97)}to{opacity:1;transform:none}}
@keyframes a2-out{to{opacity:0;transform:translateY(14px)}}
@media (prefers-reduced-motion:reduce){.a2hs,.a2hs.out{animation:none}}
html.xp-pr .a2hs{display:none!important}'''
rep('\n</style>',CSS+'\n</style>')
# فوق شريط الأقسام في الشكل الجديد على الجوال، مثل الرسائل الصغيرة
rep('  html[lang=ar]:not(.classic) .toast{bottom:calc(104px + env(safe-area-inset-bottom,0px))}\n',
    '  html[lang=ar]:not(.classic) .toast{bottom:calc(104px + env(safe-area-inset-bottom,0px))}\n'
    '  html[lang=ar]:not(.classic) .a2hs{bottom:calc(108px + env(safe-area-inset-bottom,0px))}\n')

# ===== لون شريط الجوال يتبع المظهر =====
rep('  H.classList.toggle("red-mode",!!setGet().red);H.classList.toggle("fun-on",!!setGet().fun);H.classList.toggle("classic",setGet().look==="classic");H.classList.toggle("sea-on",seaWeek()&&setGet().sea!==false);}',
    '  H.classList.toggle("red-mode",!!setGet().red);H.classList.toggle("fun-on",!!setGet().fun);H.classList.toggle("classic",setGet().look==="classic");H.classList.toggle("sea-on",seaWeek()&&setGet().sea!==false);appBar();}')

JS=r'''/* ===== 3.15 «أفق على شاشتك الرئيسية» (20 ديسمبر 2026، بطلب خالد: «سوه تطبيق ويب») =====
   appBar: لون شريط الجوال (theme-color) يتبع مظهر أفق، أبيض في الفاتح وليلي في الغامق والوضع الأحمر.
   a2Show: دعوة صغيرة لتثبيت أفق، مرة واحدة أبدًا (ufuq-a2hs.done)، في الزيارة الثانية فما بعد بعد 20 ثانية. على الآيفون خطوات سفاري،
   وعلى أندرويد زر «أضف» إن أعطى المتصفح beforeinstallprompt. لا تظهر في أفق المثبّت، ولا داخل تطبيقات مثل سناب، ولا على الكمبيوتر،
   ولا في الوضع الأحمر، ولا فوق نافذة أو محادثة مفتوحة، ولا حيث لا manifest (نسخة Claude والإنجليزية). وسطر الإعدادات باقٍ كما هو. */
function appBar(){const H=document.documentElement,t=themeNow(),m=document.querySelector('meta[name="theme-color"]');if(!m)return;
  let dk=t==="dark";try{if(t==="auto")dk=matchMedia("(prefers-color-scheme: dark)").matches;}catch(_){}
  m.setAttribute("content",dk||H.classList.contains("red-mode")?"#0b0822":"#ffffff");}
try{matchMedia("(prefers-color-scheme: dark)").addEventListener("change",appBar);}catch(_){}
const A2_K="ufuq-a2hs",A2_APP=/Snapchat|Instagram|FBAN|FBAV|FB_IAB|TikTok|musical_ly|BytedanceWebview|Twitter|LinkedInApp|Line\/|GSA\//i;
function a2Count(k){if(document.documentElement.lang==="en")return;try{const g=window.goatcounter;if(g&&typeof g.count==="function")g.count({path:k,title:{"a2hs-shown":"دعوة التثبيت ظهرت","a2hs-add":"دعوة التثبيت: أضف","a2hs-no":"دعوة التثبيت: إغلاق","app-open":"فُتح أفق المثبّت"}[k],event:true});}catch(_){}}
function a2Inst(){return matchMedia("(display-mode: standalone)").matches||navigator.standalone===true;}
function a2Plat(){const ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1);
  if(!document.querySelector('link[rel="manifest"]')||document.documentElement.lang==="en"||a2Inst()||A2_APP.test(ua)||navigator.webdriver&&!window.__a2test)return "";
  return ios?"ios":installEvt&&matchMedia("(pointer: coarse)").matches?"and":"";}
let a2Want=0,a2Tries=0;
function a2Show(){
  const st=store.get(A2_K,{})||{};if(st.done||$(".a2hs"))return;
  const pl=a2Plat();if(!pl){a2Want=1;return;}a2Want=0;
  const H=document.documentElement;
  if(document.hidden||H.classList.contains("red-mode")||H.classList.contains("chat-on")||document.querySelector("dialog[open]")){if(++a2Tries<8)setTimeout(a2Show,15000);return;}
  store.set(A2_K,Object.assign(st,{done:1,at:Date.now()}));
  const X='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    SH='<svg class="a2-sh" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-label="زر المشاركة" role="img"><path d="M12 3v12M8 7l4-4 4 4"/><path d="M8 11H6.5A1.5 1.5 0 0 0 5 12.5v7A1.5 1.5 0 0 0 6.5 21h11a1.5 1.5 0 0 0 1.5-1.5v-7a1.5 1.5 0 0 0-1.5-1.5H16"/></svg>';
  const d=el("div","a2hs");d.setAttribute("role","dialog");d.setAttribute("aria-label","أضف أفق إلى شاشتك الرئيسية");
  d.innerHTML='<img src="apple-touch-icon.png" alt="" width="50" height="50"><div class="a2-t"><b>أضف «أفق» إلى شاشتك الرئيسية</b>'+
    (pl==="ios"?'<span>اضغط زر المشاركة '+SH+' ثم «إضافة إلى الشاشة الرئيسية».</span><small>وقد يكون زر المشاركة داخل زر «…». بعدها يفتح أفق مثل تطبيق، ويعمل دون إنترنت.</small>'
      :'<span>يفتح مثل تطبيق بأيقونته، ويعمل دون إنترنت.</span>')+
    '</div><button class="a2-x" type="button" aria-label="إغلاق">'+X+'</button>'+(pl==="and"?'<button class="a2-go" type="button">أضف</button>':'');
  let gone=0;const bye=k=>{if(gone)return;gone=1;if(k)a2Count(k);d.classList.add("out");setTimeout(()=>d.remove(),320);};
  d.querySelector(".a2-x").onclick=()=>bye("a2hs-no");
  const go=d.querySelector(".a2-go");if(go)go.onclick=async()=>{a2Count("a2hs-add");const e=installEvt;installEvt=null;bye();if(e){e.prompt();try{await e.userChoice;}catch(_){}}appSync();};
  document.body.append(d);a2Count("a2hs-shown");setTimeout(()=>bye(),45000);
}
addEventListener("beforeinstallprompt",()=>{if(a2Want)setTimeout(a2Show,1500);});
(function(){
  if(a2Inst()){try{if(sessionStorage.getItem("ufuq-app-open")!=="1"){sessionStorage.setItem("ufuq-app-open","1");setTimeout(()=>a2Count("app-open"),4000);}}catch(_){}return;}
  if(!document.querySelector('link[rel="manifest"]'))return;
  const st=store.get(A2_K,{})||{};if(st.done)return;
  let again=false;try{again=sessionStorage.getItem(A2_K)==="1";sessionStorage.setItem(A2_K,"1");}catch(_){}
  if(!again){st.n=(+st.n||0)+1;store.set(A2_K,st);}
  if(st.n>=2)setTimeout(a2Show,20000);
})();
'''
rep('/* ===== «أفق يكلمك» (1.14 «كسر الجدار الرابع»',JS+'/* ===== «أفق يكلمك» (1.14 «كسر الجدار الرابع»')

# ===== الإصدار =====
rep('<small class="ver">الإصدار 3.13 · آخر تحديث 20 ديسمبر 2026</small>','<small class="ver">الإصدار 3.15 · آخر تحديث 20 ديسمبر 2026</small>')
rep('const CHANGELOG=[\n','const CHANGELOG=[\n {v:"3.15",date:"2026-12-20",title:"أفق على شاشتك الرئيسية",items:['
    '"تقدر تضيف «أفق» إلى الشاشة الرئيسية في جوالك، فيفتح مثل تطبيق بأيقونته وبلا شريط المتصفح، ويعمل دون إنترنت. على الآيفون: من سفاري اضغط زر المشاركة ثم «إضافة إلى الشاشة الرئيسية». وعلى أندرويد: من قائمة المتصفح اختر «تثبيت».",'
    '"أيقونة أفق على شاشة الآيفون صارت مربعة كاملة، بلا الإطار الأسود الذي كان يظهر حول زواياها.",'
    '"وحين تفتح أفق من الشاشة الرئيسية في الآيفون أو الآيباد، تظهر شاشة بداية فيها سماء أفق بدل الوميض الأبيض.",'
    '"ولون الشريط العلوي للجوال صار يتبع مظهر أفق: فاتح في المظهر الفاتح، وليلي في الغامق.",'
    '"وفي زيارتك الثانية تظهر مرة واحدة فقط بطاقة صغيرة تذكّرك بإضافة أفق إلى شاشتك الرئيسية، وتغلقها بلمسة."]},\n')
open(P,'w',encoding='utf-8').write(s)
print('patch189 ok')
