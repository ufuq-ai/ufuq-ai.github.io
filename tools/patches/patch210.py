# 4.0.3 (28 ديسمبر 2026): أول شاشة تقول ما أفق وماذا تضغط.
# السبب: زائران كتبا لخالد أن أفق يبهرهما ولم يفهما ما هو. فأول الشاشة صار: ما هو، وخانة السؤال، وأسئلة جاهزة، و«ابدأ من هنا».
# لا ميزة جديدة هنا: كل ما في الترويسة كان في الموقع، وتغيّر مكانه وكلامه.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:90])
    s=s.replace(o,n)
assert 'v:"4.0.3"' not in s,'already applied'

# ---------- 1) الترويسة ----------
rep('''      <p class="lede">موسوعة عربية للفلك والفضاء تستخدم الذكاء الاصطناعي: اسأل «أفق» فيجيبك من معلومات موثقة بمصادرها، وجرّب في المختبر كيف يكتشف الذكاء الاصطناعي الكواكب.</p>
      <div id="wk-ev"></div>
      <div class="search">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
        <input id="q" type="search" autocomplete="off" placeholder="عن ماذا تتساءل؟ مثل: لماذا المريخ أحمر؟" aria-label="ابحث في الموسوعة">
      </div>
      <div class="quick" id="quick"></div>
      <div id="results"></div>
''','''      <p class="lede"><b>موسوعة الفضاء بالعربية</b>اسأل سؤالًا، واقرأ جوابًا قصيرًا بمصدره.</p>
      <div class="ask1" id="ask1"></div>
      <form class="search" id="q-form" role="search">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
        <input id="q" type="search" autocomplete="off" enterkeyhint="send" placeholder="أو اكتب سؤالك أنت" aria-label="اكتب سؤالك عن الفضاء">
        <button class="btn q-go" type="submit">اسأل</button>
      </form>
      <div id="results"></div>
      <div id="start-sec"></div>
      <div id="wk-ev"></div>
''')
# الأسئلة الجاهزة أسئلة كاملة من الموسوعة: ضغطة واحدة تفتح الجواب ومصدره
rep('''  ["الثقوب السوداء","الذكاء الاصطناعي","كسوف 2027","المريخ"].forEach(t=>{const b=el("button",null,t);b.type="button";b.onclick=t==="كسوف 2027"?()=>{location.hash="eclipse";}:()=>{$("#q").value=t;showResults(t);};quick.append(b);});
  const q=$("#q");q.addEventListener("input",()=>showResults(q.value));
  /* 2.7.2: النص الكامل ينقطع في خانة البحث على الجوال */
  if(matchMedia("(max-width:480px)").matches)q.placeholder="مثل: لماذا المريخ أحمر؟";
''','''  askOne();
  const q=$("#q");q.addEventListener("input",()=>showResults(q.value));
  /* 4.0.3: «اسأل» وزر الإرسال في لوحة المفاتيح يعطيان السؤال لـ«اسأل أفق» */
  $("#q-form").onsubmit=ev=>{ev.preventDefault();const v=q.value.trim();if(v.length<2){q.focus();return;}q.blur();openDrawer(v);};
''')
rep('''function showResults(raw){''','''/* 4.0.3: سؤال واحد كبير في أول الشاشة: الضغطة تفتح جوابه في مكانه ومعه مصدره، وبعده خطوة واحدة هي السؤال التالي.
   أسئلة سمع عنها الجميع، من الموسوعة نفسها وبأرقامها. ومن قرأ بعضها يبدأ من أول سؤال لم يقرأه */
const ASK1=["K33","K141","K65","K20","K1","K87","K34","K56"];
function askOne(){const box=$("#ask1");if(!box)return;const L=ASK1.map(k=>KB_BY_ID[k]).filter(Boolean);if(!L.length){box.remove();return;}
  const pic=e=>{const i=el("span","ic");i.style.setProperty("--h",HUE[e.c]);i.innerHTML=icon(e.c);return i;};
  const show=n=>{const e=L[n],nx=L[n+1],m=/^(.{12,}?[.؛]) +(.+)$/.exec(e.a),a=el("div","ask1-a");a.tabIndex=-1;
    const h=el("div","ask1-h");h.append(pic(e),el("h2",null,e.t));const p=el("p");if(m)p.append(el("b",null,m[1])," "+m[2]);else p.textContent=e.a;
    const b=el("button","ask1-n");b.type="button";
    if(nx){b.append(el("small",null,"السؤال التالي"),el("b",null,nx.t));b.onclick=()=>show(n+1);}
    else{b.append(el("small",null,"أعجبتك؟"),el("b",null,"اختر موضوعًا واقرأ أكثر"));b.onclick=()=>{const g=$("#topics");if(g)g.closest("section").scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});};}
    a.append(h,p,metaFor(e),b);box.replaceChildren(a);markRead(rk(e));a.focus({preventScroll:true});
    /* الجواب الطويل يرتفع بقدر ما يُظهر زر «السؤال التالي» فوق الشريط السفلي، ولا يختفي أوله تحت الشريط العلوي */
    const c=a.getBoundingClientRect(),d=c.top<70?c.top-84:Math.min(c.bottom-(innerHeight-(fullMQ.matches?112:24)),c.top-84);if(c.top<70||d>0)scrollBy({top:d,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"});};
  let i=L.findIndex(e=>!readSet.has(rk(e)));if(i<0)i=0;
  const b=el("button","ask1-q"),t=el("span","ask1-t");b.type="button";t.append(el("b",null,L[i].t),el("small",null,"اضغط واقرأ الجواب"));b.append(pic(L[i]),t);b.onclick=()=>show(i);box.replaceChildren(b);}
function showResults(raw){''')

# ---------- 2) «ابدأ من هنا» في الترويسة: أربعة أبواب بدل ثلاث بطاقات طويلة في أسفل الصفحة ----------
rep('''  <div id="start-sec"></div>
  <div id="poll-home"></div>''','''  <div id="poll-home"></div>''')
i=s.index('  const steps=[\n    {k:"lab",href:"#lab",h:HUE.ai,ic:');j=s.index('  ph.replaceWith(sec);\n  const enc=sec.querySelector',i)
old=s[i:j]
import re
LAB=re.search(r'\{k:"lab",href:"#lab",h:HUE\.ai,ic:(\'<svg.*?</svg>\')',old,re.S).group(1)
s=s[:i]+'''  /* 4.0.3: الأبواب بالفعل لا باسم القسم (اقرأ، العب…)، والمفاتيح القديمة lab وbuild وenc كما هي فلا يضيع ما جرّبه الزائر */
  const PAD='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="7" width="19" height="11" rx="5.5"/><path d="M7.5 10.5v4M5.5 12.5h4"/><circle cx="15.5" cy="11.3" r="1" fill="currentColor" stroke="none"/><circle cx="17.8" cy="13.7" r="1" fill="currentColor" stroke="none"/></svg>';
  const steps=[
    {k:"enc",href:"#topic-"+SECTIONS[0].id,h:HUE.astrophysics,ic:BOOK,t:"اقرأ",p:SECTIONS.length+" مواضيع عن الكون"},
    {k:"games",href:"#games",h:320,ic:PAD,t:"العب",p:"7 ألعاب فضائية"},
    {k:"build",href:"#build",h:HUE.exploration,ic:icon("exploration",22),t:"أطلق صاروخك",p:"بعد أن تركّبه بنفسك"},
    {k:"lab",href:"#lab",h:HUE.ai,ic:'''+LAB+''',t:"اصطد كوكبًا",p:"يختبئ في ضوء نجم"}
  ];
  const n=steps.filter(x=>t[x.k]).length,all=n===steps.length;
  const sec=el("div","start"+(all?" all":""));sec.id="start-sec";sec.setAttribute("role","region");sec.setAttribute("aria-labelledby","start-h");
  sec.innerHTML=`<div class="start-top"><h2 id="start-h">${all?"أحسنت! جرّبت الأبواب الأربعة.":n?`جرّبت ${n} من ${steps.length}. ماذا بعد؟`:"أول مرة هنا؟ ابدأ من هنا"}</h2>
    <button class="start-x" type="button" aria-label="إخفاء جولة البداية"><svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13"/></svg></button></div>
    <ul class="start-steps">${steps.map(x=>`<li><a class="start-step${t[x.k]?" done":""}" href="${x.href}" data-k="${x.k}" style="--h:${x.h}">
      <span class="ic">${x.ic}</span><span class="tx"><b>${x.t}</b><small>${x.p}</small></span>${t[x.k]?`<span class="n">${CHECK}<span class="sr-only">جرّبتها</span></span>`:""}</a></li>`).join("")}</ul>`;
'''+s[j:]
rep('''const nx=sec.nextElementSibling&&sec.nextElementSibling.querySelector("h2");sec.remove();''','''const nx=view.querySelector("#fact h3");sec.remove();''')
rep('''else if(h==="build")tourMark("build");''','''else if(h==="build")tourMark("build");else if(/^games(-|$)/.test(h))tourMark("games");''')

# ---------- 3) ترتيب الرئيسية: ما أفق أولًا (سؤال، ثم المواضيع)، ثم الاحتفال وما بعده ----------
topics='''  <section class="sec" style="padding-top:0"><div class="wrap">
    <h2>من أين تبدأ؟</h2>
    <p class="sec-sub">ثمانية مواضيع، في كل منها مقالة قصيرة وأسئلة يجيب عنها أفق.</p>
    <div class="progress-line"><span id="prog-txt"></span><div class="bar"><i id="prog-bar"></i></div></div>
    <div class="topics" id="topics"></div>
  </div></section>
'''
rep(topics,'')
rep('''  <div id="kf-home"></div>
  <div id="sg-home"></div>
  <section class="sec qd-sec"><div class="wrap"><div class="card qd" id="fact"></div></div></section>
''','''  <section class="sec qd-sec"><div class="wrap"><div class="card qd" id="fact"></div></div></section>
'''+topics.replace(' style="padding-top:0"',' style="padding-bottom:0"').replace('من أين تبدأ؟','مواضيع الموسوعة').replace('class="topics"','class="topics two"')+'''  <div id="kf-home"></div>
  <div id="sg-home"></div>
''')
# الصالة بعد «إشارة أفق» مباشرة كانت بعد ست بطاقات. مكانها يبقى، وبابها صار في أول الشاشة.

# ---------- 4) «جرّب»: الألعاب في أولها ----------
rep('''function gmHome(){const h=$("#gm-home");if(!h)return;const rk=gmRank();
  h.innerHTML=`<section class="sec" style="padding-top:0"><div class="wrap"><a class="gm-tease" href="#games">''','''function gmTease(){const rk=gmRank();return `<a class="gm-tease" href="#games">''')
rep('''<span class="gm-play">ادخل الصالة ←</span></div></a></div></section>`;}''','''<span class="gm-play">ادخل الصالة ←</span></div></a>`;}
function gmHome(){const h=$("#gm-home");if(h)h.innerHTML=`<section class="sec" style="padding-top:0"><div class="wrap">${gmTease()}</div></section>`;}''')
rep('''if(ok&&t&&t.isConnected&&!t.querySelector(".xp-tease"))t.prepend(xpTease());});''','''if(ok&&t&&t.isConnected&&!t.querySelector(".xp-tease")){t.prepend(xpTease());t.insertAdjacentHTML("afterbegin",gmTease());}}); /* 4.0.3: والألعاب قبلها */''')
rep('''.tools .xp-tease{grid-column:1/-1}''','''.tools :is(.xp-tease,.gm-tease){grid-column:1/-1}''')
rep('''<p class="muted">أدوات صغيرة تقرّب لك السماء والفضاء: سماء الليلة،''','''<p class="muted">ألعاب وتجارب وأدوات صغيرة تقرّب لك السماء والفضاء: سماء الليلة،''')

# ---------- 5) «كل أقسام أفق»: المواضيع الثمانية أولًا ----------
rep('''    <h3 class="sheet-h">أقسام أفق</h3>''','''    <h3 class="sheet-h" id="sheet-main">أقسام أفق</h3>''')
rep(''' const mark=(a,on)=>on?a.setAttribute("aria-current","page"):a.removeAttribute("aria-current");
 const sync=''',''' const mark=(a,on)=>on?a.setAttribute("aria-current","page"):a.removeAttribute("aria-current");
 /* 4.0.3: مواضيع الموسوعة أول القائمة (في العربية، ومثلها في الإنجليزية إن وُجد مكانها) */
 {const m=$("#sheet-main");if(m){m.before(el("h3","sheet-h",document.documentElement.lang==="en"?"Topics":"مواضيع الموسوعة"));SECTIONS.forEach(s=>{const a=el("a","sheet-t");a.href="#topic-"+s.id;a.dataset.d="topic-"+s.id;a.style.setProperty("--h",HUE[s.id]);const i=el("i","ic");i.innerHTML=icon(s.id,20);a.append(i,el("b",null,s.name));m.before(a);});}}
 const sync=''')
rep('''g.querySelector("h3").after(a);''','''$("#sheet-main").after(a);''')
rep('''.sheet-grid a[hidden]{display:none}''','''.sheet-grid a[hidden]{display:none}
.sheet-grid a.sheet-t{flex-direction:row;align-items:center;gap:10px;padding:8px 10px}
.sheet-grid a.sheet-t i{flex:none;width:34px;height:34px;margin:0;border-radius:11px;box-shadow:none}
:root:not(.up) .sheet-t i.ic{color:hsl(var(--h,262) var(--ic-cs) var(--ic-cl));background:hsl(var(--h,262) var(--ic-bs) var(--ic-bl))}
.sheet-grid a.sheet-t i svg:not(.up-ic){width:20px;height:20px}
.sheet-grid a.sheet-t b{font-size:.92rem;line-height:1.4}''')

# ---------- 6) دائرة الشخصية: وجه لا علامة استفهام (كانت تُقرأ زر مساعدة) ----------
FACE='<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="7.5"/><path d="M9.3 11v.9M14.7 11v.9M9.7 14.6c1.4 1.1 3.200 1.1 4.600 0"/></svg>'.replace('3.200','3.2').replace('4.600','4.6')
rep('''}else box.textContent="؟";''','''}else if(!box.querySelector("svg"))box.innerHTML=ME_FACE;''')
rep('''let meB=null,meLast=null;''','''let meB=null,meLast=null;
const ME_FACE=\''''+FACE+'''\'; /* 4.0.3 */''')
rep('''meB.append(el("span","me-in","؟"));''','''meB.append(el("span","me-in"));''')

# ---------- التنسيق ----------
i=s.index('.start{position:relative;border-radius:20px;padding:22px;');j=s.index('.sr-only{position:absolute;width:1px;height:1px;',i)
s=s[:i]+'''/* 4.0.3: أول شاشة. الترويسة داكنة في كل مظهر، فألوانها ثابتة لا تتبع الفاتح والداكن */
.hero .lede{font-size:1rem;line-height:1.75;text-wrap:balance}
.hero .lede b{display:block;color:#fff;font-family:var(--f-display);font-size:clamp(1.45rem,6.4vw,1.9rem);font-weight:700;line-height:1.5;margin-bottom:2px}
.hero .search{margin-top:20px}
.hero .search input{padding-inline-end:96px;-webkit-appearance:none;appearance:none}
.hero .search input::-webkit-search-cancel-button{display:none}
.hero .search input::placeholder{color:#cfc5ee}
.hero .q-go{position:absolute;top:7px;bottom:7px;inset-inline-end:7px;padding:0 20px;border-radius:12px;font-size:1rem;background:rgba(196,171,255,.22);color:#fff}
.hero .q-go:hover{background:rgba(196,171,255,.36)}
/* السؤال الكبير: أوضح ما يُضغط في الشاشة */
.ask1{max-width:640px;margin:18px auto 0}
.ask1-q{display:flex;align-items:center;gap:14px;width:100%;padding:16px;border:0;border-radius:22px;text-align:start;color:#fff;background:linear-gradient(120deg,#7b45ff,#c13fc0);box-shadow:0 0 0 1.5px rgba(255,255,255,.28) inset,0 14px 40px rgba(150,70,255,.5);transition:transform .15s,filter .15s}
.ask1-q:hover{filter:brightness(1.08)}.ask1-q:active{transform:scale(.985)}
.ask1 .ic{width:56px;height:56px;border-radius:16px;flex:none}
.ask1-t{display:block;min-width:0}
.ask1-t b{display:block;font-family:var(--f-display);font-size:1.22rem;line-height:1.45;text-wrap:balance}
.ask1-t small{display:block;font-size:.92rem;line-height:1.6;color:#ffe7bd;font-weight:600}
.ask1-a{padding:16px;border-radius:22px;border:1px solid rgba(205,180,255,.45);background:rgba(18,10,50,.82);color:#e9e2ff;text-align:start}
.ask1-a:focus{outline:none}
.ask1-h{display:flex;align-items:center;gap:12px}.ask1-h .ic{width:42px;height:42px;border-radius:13px}
.ask1-h h2{flex:1;min-width:0;font-size:1.15rem;line-height:1.5}
.ask1-a p{margin-top:10px;line-height:1.85}.ask1-a p b{color:#fff}
.ask1-a .meta{margin-top:8px}.ask1-a .meta,.ask1-a .meta span:not(.tag){color:#c9bfe8}.ask1-a .src-link{color:#d9c4ff}
.ask1-n{display:block;width:100%;margin-top:14px;padding:11px 16px;border:0;border-radius:16px;text-align:start;color:#fff;background:linear-gradient(120deg,#7b45ff,#c13fc0)}
.ask1-n small{display:block;font-size:.84rem;color:#ffe7bd;font-weight:600;line-height:1.5}.ask1-n b{display:block;font-family:var(--f-display);font-size:1.05rem;line-height:1.5}
.ask1-q:focus-visible,.ask1-n:focus-visible{outline:3px solid #ffd796;outline-offset:3px}
@media (prefers-reduced-motion:no-preference){.ask1-a{animation:qd-in .35s ease-out}}
/* «شوف وش صار» في آخر الترويسة: من لم يحضر اللحظة يفهم أفق أولًا */
html.up .hero:has(.was-b) .hero-stats{margin-bottom:42px}
html.up .hero .was-b{bottom:112px;left:50%;transform:translateX(-50%)}
.start{position:relative;max-width:640px;margin:22px auto 0;padding:12px;border-radius:20px;border:1px solid rgba(205,180,255,.34);background:rgba(255,255,255,.07);color:#fff}
.start-top{display:flex;align-items:center;gap:8px;padding-inline-start:4px}
.start-top h2{flex:1;min-width:0;font-size:1.05rem;line-height:1.5;color:#ffd796}
.start-x{flex:none;position:relative;width:32px;height:32px;border-radius:10px;border:0;background:transparent;color:#cfc5ee;display:grid;place-items:center}
.start-x::after{content:"";position:absolute;inset:-6px}
.start-x:hover{color:#fff;background:rgba(255,255,255,.12)}
.start-steps{list-style:none;margin:8px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.start-steps li{min-width:0}
.start-step{position:relative;display:flex;align-items:center;gap:10px;height:100%;padding:10px;border-radius:14px;border:1px solid rgba(255,255,255,.14);background:rgba(20,12,52,.55);color:#fff;text-decoration:none;transition:transform .15s,border-color .15s,background .15s}
.start-step:hover{border-color:#c4abff;background:rgba(60,36,130,.6)}
.start-step:active{transform:scale(.98)}
.start-step .ic{width:40px;height:40px;border-radius:12px;background:hsl(var(--h,262) 78% 26%);color:hsl(var(--h,262) 96% 82%)}
.start-step .tx{display:block;min-width:0}
.start-step b{display:block;font-family:var(--f-display);font-size:1.05rem;line-height:1.4}
.start-step small{display:block;color:#d5cdf5;font-size:.8rem;line-height:1.5}
.start-step .n{position:absolute;top:-6px;inset-inline-end:-4px;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;background:#4fe3a1;color:#06281a}
.start-step.done{border-color:rgba(79,227,161,.55)}
.start-step:focus-visible,.start-x:focus-visible{outline:2px solid #ffd796;outline-offset:2px}
@media (min-width:821px){.start{max-width:860px}.start-steps{grid-template-columns:repeat(4,minmax(0,1fr))}}
/* الجوال: «ابدأ من هنا» يبين من أول شاشة. */
@media (max-width:560px){.ask1{margin-top:14px}.ask1-q{padding:14px}.hero .search{margin-top:12px}.hero .search input{padding-block:11px;font-size:1rem}.hero .q-go{padding:0 18px}html.up .hero .was-b{bottom:92px}
.start{margin-top:12px;padding:8px 10px 10px}.start-steps{margin-top:4px}.start-step{gap:8px;padding:8px}.start-step .ic{width:36px;height:36px;border-radius:11px}.start-step b{font-size:.98rem}.start-step small{font-size:.78rem;line-height:1.45}}
/* المواضيع على الجوال: ثمانيتها في نظرة واحدة، عمودان بلا وصف */
.topics.two{margin-top:16px}
@media (max-width:560px){.topics.two{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.topics.two .topic{gap:10px;padding:12px;align-items:center}.topics.two .topic p{display:none}.topics.two .topic h3{font-size:1rem;line-height:1.45}.topics.two .topic .cnt{margin-top:2px;font-size:.78rem}.topics.two .ic{width:42px;height:42px;border-radius:12px}}
'''+s[j:]
rep('''.start-sec{padding-bottom:0}
''','')

# الإصدار وسجل التحديثات
rep('الإصدار 4.0.2 · آخر تحديث 27 ديسمبر 2026','الإصدار 4.0.3 · آخر تحديث 28 ديسمبر 2026')
rep('fixes:[{v:"4.0.2",date:"2026-12-27"','fixes:[{v:"4.0.3",date:"2026-12-28",text:"صار أفق أوضح من أول شاشة: ما هو، وسؤال كبير تفتح جوابه بضغطة، وخانة تكتب فيها سؤالك، وتحتهما «ابدأ من هنا» بأربعة أبواب. ومواضيع الموسوعة الثمانية قريبة من أول الصفحة وفي أول «كل أقسام أفق»، والألعاب في أول «جرّب»."},{v:"4.0.2",date:"2026-12-27"')
open(P,'w',encoding='utf-8').write(s)

# بناء النسخة العامة: أعلى الرئيسية المكتوب في الصفحة ينتهي الآن عند خانة السؤال
B=os.path.join(D,'..','build_public.py');b=open(B,encoding='utf-8').read()
o='''(<section class="hero">\\n.*?)\\n      <div id="wk-ev"></div>\''''
assert b.count(o)==1;b=b.replace(o,'''(<section class="hero">\\n.*?)\\n      <div class="ask1" id="ask1"\'''');
# كرت الرابط: الوصف يبدأ بما هو أفق، لا بعدد المعلومات
o='content="363 معلومة موثقة بمصادرها، ومساعد «أفق» يجيبك منها، ومختبر للذكاء الاصطناعي، وورشة تبني فيها صاروخك وتطلقه. مشروع طلابي."'
assert b.count(o)==1;b=b.replace(o,'content="موسوعة الفضاء بالعربية: اسأل سؤالًا، واقرأ جوابًا قصيرًا بمصدره. 363 معلومة موثقة بمصادرها، وألعاب، وورشة تطلق منها صاروخك. مشروع طلابي."')
open(B,'w',encoding='utf-8').write(b)

# «شوف وش صار» لم يعد بجانب الشارة، فلا حاجة إلى إبعاد أحدهما عن الآخر
W=os.path.join(D,'..','up','gw-was.js');w=open(W,encoding='utf-8').read()
i=w.index("\n   /* خط كبير على جوال: إن وصل الزر");j=w.index("}}\n W.fill=fill",i);w=w[:i]+w[j:]
open(W,'w',encoding='utf-8').write(w)

# الاحتفال: سطر يقول ما «الألف» لمن لا يعرفه
F=os.path.join(D,'..','fest','fest.js');f=open(F,encoding='utf-8').read()
o='c=kfCard("home",f);kfHunt(c);w.append(c);'
assert f.count(o)==1;f=f.replace(o,'c=kfCard("home",f);kfHunt(c);w.append(el("p","kf-why","وصل أفق إلى ألف زيارة، وهذا احتفاله حتى 31 ديسمبر."),c);');open(F,'w',encoding='utf-8').write(f)
# «جرّب»: أدوات الصفحة أولًا، وبطاقة الاحتفال في آخرها
f=open(F,encoding='utf-8').read();o='if(k==="quiz")view.append(c);';assert f.count(o)==1;f=f.replace(o,'if(k==="quiz"||k==="tools")view.append(c);');open(F,'w',encoding='utf-8').write(f)
C=os.path.join(D,'..','fest','fest.css');c=open(C,encoding='utf-8').read()
c=c.replace('.kf-home{display:grid;gap:16px}','.kf-home{display:grid;gap:16px}.kf-why{margin:36px 0 -4px;text-align:center;font-weight:600}',1);assert '.kf-why' in c;open(C,'w',encoding='utf-8').write(c)
print('patch210 ok')
