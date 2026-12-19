# 3.7.6 (19 ديسمبر 2026): بطلب خالد («وش ذا؟؟ صلحوه» مع لقطة من جواله لصفحة «للطلاب»):
#  1) الروابط الإنجليزية داخل النص العربي كانت تنكسر في نص الكلمة («all-about-» ثم «mars/en/» في سطر لحاله)، وتتلخبط حولها
#     الفواصل وعلامات التنصيص. صار كل رابط معروض في سطر خاص داخل شريحة صغيرة بخط ثابت العرض، معزولة باتجاه LTR،
#     تنكسر عند / و. و- فقط (urlChip). في مثال «اكتب المصدر في بحثك» وفي ورقة إجابات «للمعلمين».
#  2) النص الذي ينسخه زر «انسخها مع المصدر» صار كل رابط فيه في سطر وحده، وبعده علامة اتجاه غير مرئية (LRM)، فلا تقفز
#     الشرطة الأخيرة «/» إلى أول السطر حين يُلصق في مستند عربي (وورد مثلًا).
#  3) شريط التبويبات في الأعلى (الشكل الكلاسيكي، والإنجليزي): حين لا يتسع لكل الأقسام كانت تظهر حروف مقصوصة على طرفيه.
#     صار يعرض ما يتسع كاملًا فقط، والقسم الحالي دائمًا (navFit)، والباقي في زر «كل أقسام أفق» بجانبه.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
T=os.path.join(D,'..','tests','flows.js')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# ===== التنسيق =====
rep('.st-cite{background:var(--surface-2);border-radius:14px;padding:14px 16px;line-height:1.9;margin:0 0 10px;overflow-wrap:anywhere}\n.st-cite b{display:block;font-family:var(--f-display);margin-bottom:2px}',
    '''.st-cite{background:var(--surface-2);border-radius:14px;padding:14px 16px 8px;line-height:1.85;margin:0 0 10px;display:flex;flex-direction:column;align-items:flex-start}
.st-cite b{display:block;font-family:var(--f-display);margin-bottom:6px}
.st-cite .st-l{display:block}
.st-cite .url-chip{margin:3px 0 10px}
/* 3.7.6: رابط إنجليزي داخل صفحة عربية: سطر خاص، اتجاه معزول، وكسر نظيف عند / و. و- بدل نص الكلمة */
.url-chip{display:block;width:fit-content;max-width:100%;box-sizing:border-box;direction:ltr;unicode-bidi:isolate;text-align:left;font:500 .78rem/1.65 var(--f-mono);letter-spacing:0;color:var(--fg);background:var(--surface);border:1px solid var(--line);border-radius:9px;padding:5px 10px;text-decoration:none;overflow-wrap:anywhere;word-break:normal}
a.url-chip:hover{border-color:var(--accent);color:var(--accent)}
a.url-chip:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.url-chip wbr{display:inline}
.paper .url-chip{margin-top:3px;font-size:.72rem;padding:2px 8px;background:#f4f1fb;border-color:#ddd6f0;color:#3d3758}
@media print{.url-chip{background:none;border:0;padding:0;color:#000}}''')
rep('.links a{color:var(--sky-muted);text-decoration:none;padding:6px 13px;border-radius:999px;white-space:nowrap;font-size:.95rem}',
    '.links a{color:var(--sky-muted);text-decoration:none;padding:6px 13px;border-radius:999px;white-space:nowrap;font-size:.95rem}\n.links a.off{display:none}
.links.tight a{padding-inline:9px;font-size:.88rem} /* 3.7.6: ما لا يتسع كاملًا يُخفى (navFit)، وهو في «كل أقسام أفق» */')

# ===== شريط التبويبات: ما يتسع كاملًا فقط =====
rep('function navFade(){',
'''/* 3.7.6: حين لا يتسع الشريط لكل الأقسام كانت تظهر حروف مقصوصة من الأقسام المجاورة على طرفيه (مع التلاشي).
   الآن يعرض الأقسام من أولها ما دامت تتسع كاملة، والقسم الحالي دائمًا، ويخفي الباقي (وكلها في زر «كل أقسام أفق» بجانبه). */
function navFit(){const L=document.querySelector(".links");if(!L)return;const A=[...L.querySelectorAll("a:not([hidden])")];
  A.forEach(a=>a.classList.remove("off"));L.classList.remove("tight");
  if(L.offsetParent&&L.scrollWidth>L.clientWidth+1){const W=L.clientWidth,g=parseFloat(getComputedStyle(L).columnGap)||0,
    w=A.map(a=>a.getBoundingClientRect().width),cur=A.findIndex(a=>a.getAttribute("aria-current")==="page");
    /* القسم الحالي وحده لا يتسع: نصغّره قليلًا، وإن لم يتسع بعدها يُخفى (والعنوان في الصفحة نفسها) */
    if(cur>-1&&w[cur]>W+.5){L.classList.add("tight");w[cur]=A[cur].getBoundingClientRect().width;if(w[cur]>W+.5){A[cur].classList.add("off");w[cur]=0;}}
    let used=cur>-1?w[cur]:0,full=cur>-1&&!w[cur];const keep=new Set(cur>-1?[cur]:[]);
    A.forEach((a,i)=>{if(i===cur||full)return;if(used+(keep.size?g:0)+w[i]<=W+.5){used+=(keep.size?g:0)+w[i];keep.add(i);}else full=true;});
    A.forEach((a,i)=>{if(!keep.has(i)||!w[i])a.classList.add("off");});L.scrollLeft=0;}
  navFade();}
function navFade(){''')
rep('else a.removeAttribute("aria-current");});navFade();}',
    'else a.removeAttribute("aria-current");});navFit();}')
rep('(function(){const L=document.querySelector(".links");if(!L)return;L.addEventListener("scroll",navFade,{passive:true});addEventListener("resize",navFade);navFade();})();',
    '''(function(){const L=document.querySelector(".links");if(!L)return;L.addEventListener("scroll",navFade,{passive:true});addEventListener("resize",navFit);navFit();
  /* حجم الخط وتحميل الخطوط يغيّران عرض الأقسام */
  if(window.ResizeObserver){const b=document.querySelector(".top .brand");let w0=0;const ro=new ResizeObserver(()=>{const w=b?b.offsetWidth:0;if(w!==w0){w0=w;navFit();}});if(b)ro.observe(b);}
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(navFit);})();''')

# ===== شريحة الرابط =====
rep('/* ===== صفحة «للطلاب» (1.10): كل ما فيها من معلومات الموسوعة الموثقة ===== */',
'''/* ===== 3.7.6: رابط إنجليزي يُعرض داخل صفحة عربية =====
   في سطر خاص، معزول باتجاه LTR، ويُسمح بكسره بعد / و. و- و# و? و& و= فقط، فلا تنكسر كلمة في نصها. */
function urlChip(u){const a=el("a","url-chip");a.href=u;a.target="_blank";a.rel="noopener";a.dir="ltr";a.lang="en";
  const m=u.match(/^https?:\\/\\/[^/]*/),head=m?m[0]:"",parts=(head?[head]:[]).concat(u.slice(head.length).replace(/([\\/.\\-#?&=_])/g,"$1\\n").split("\\n"));
  parts.forEach((p,i)=>{if(i)a.append(el("wbr"));if(p)a.append(p);});return a;}
const LRM="\\u200e";
/* ===== صفحة «للطلاب» (1.10): كل ما فيها من معلومات الموسوعة الموثقة ===== */''')

# ===== نص النسخ: كل رابط في سطر وحده =====
rep('''  return (e.url?"المصدر الأصلي: "+src+"، "+e.url+"\\n":"")+"من موسوعة «أفق الذكاء»: «"+cleanTxt(e.t)+"»، "+factLink(e)+"، اطّلعت عليه في "+stToday()+".";}''',
'''  /* 3.7.6: كل رابط في سطر وحده وبعده LRM، فلا تتلخبط الفواصل حوله ولا تقفز «/» الأخيرة حين يُلصق في مستند عربي */
  return (e.url?"المصدر الأصلي: "+src+"\\n"+e.url+LRM+"\\n":"")+"من موسوعة «أفق الذكاء»: «"+cleanTxt(e.t)+"»\\n"+factLink(e)+LRM+"\\nاطّلعت عليه في "+stToday()+".";}''')

# ===== المثال في الصفحة: نفس أسطر النسخ =====
rep('''  const ex=KB_BY_ID.K20,ce=el("p","st-cite");ce.append(el("b",null,"مثال من معلومة «"+cleanTxt(ex.t)+"»"));
  stCite(ex).split("\\n").forEach((l,i)=>{if(i)ce.append(el("br"));l.split(/(https:\\/\\/[^\\s،]+)/).forEach(x=>{if(/^https:/.test(x)){const u=el("span",null,x);u.dir="ltr";ce.append(u);}else if(x)ce.append(x);});});''',
'''  const ex=KB_BY_ID.K20,ce=el("div","st-cite");ce.append(el("b",null,"مثال من معلومة «"+cleanTxt(ex.t)+"»"));
  stCite(ex).split("\\n").forEach(l=>{l=l.replace(/\\u200e/g,"");ce.append(/^https:\\/\\//.test(l)?urlChip(l):el("span","st-l",l));});''')

# ===== ورقة إجابات «للمعلمين» =====
rep('if(e&&e.src){const sm=el("small",null,"المصدر: "+cleanTxt(e.src));if(e.url){const u=el("span",null,e.url);u.dir="ltr";sm.append(" · ",u);}k.append(el("br"),sm);}',
    'if(e&&e.src){const sm=el("small",null,"المصدر: "+cleanTxt(e.src));k.append(el("br"),sm);if(e.url)k.append(urlChip(e.url));}')

# ===== الإصدار وسجل التحديثات =====
rep('الإصدار 3.7.5 · آخر تحديث 18 ديسمبر 2026','الإصدار 3.7.6 · آخر تحديث 19 ديسمبر 2026')
rep('const CHANGELOG=[\n',
    'const CHANGELOG=[\n {v:"3.7.6",date:"2026-12-19",title:"روابط مرتبة على الجوال",items:["في صفحة «للطلاب» صار كل رابط إنجليزي في سطر خاص وبخط واضح، فلا ينكسر في نص الكلمة ولا تتلخبط حوله الفواصل، ومثله في ورقة إجابات «للمعلمين». وزر «انسخها مع المصدر» يضع كل رابط في سطر وحده، فيبقى مرتبًا حين تلصقه في بحثك.","وفي الشكل الكلاسيكي على الجوال صار شريط الأقسام في الأعلى يعرض ما يتسع منها كاملًا، بلا حروف مقصوصة على طرفيه، وبقية الأقسام في زر «كل أقسام أفق» بجانبه."]},\n')
open(P,'w',encoding='utf-8').write(s)

# ===== الاختبارات =====
t=open(T,encoding='utf-8').read()
o="return /المصدر الأصلي: .+https:\\/\\//.test(c)&&"
assert t.count(o)==1,t.count(o)
t=t.replace(o,"return /المصدر الأصلي: .+\\nhttps:\\/\\/\\S+\\u200e\\n/.test(c)&&")
o="await t('students research ideas'"
assert t.count(o)==1
t=t.replace(o,"""// 3.7.6: الروابط في مثال «اكتب المصدر» في أسطر خاصة معزولة الاتجاه، والنسخ يضع كل رابط في سطر وحده، ولا شيء يتجاوز عرض الجوال
await t('students cite (3.7.6): each link sits on its own line as an isolated LTR chip, and the copied text puts every link on its own line',async()=>{
  const r=await p.evaluate(()=>{const ce=document.querySelector('.st-cite'),ch=[...ce.querySelectorAll('.url-chip')];
    const cs=ch.map(a=>getComputedStyle(a)),c=stCite(KB_BY_ID.K20),lines=c.split('\\n');
    return {n:ch.length,ltr:cs.every(x=>x.direction==='ltr'&&x.unicodeBidi==='isolate'&&x.display==='block'),
      urls:ch.map(a=>a.textContent).every(u=>/^https:\\/\\/\\S+$/.test(u)),inside:ch.every(a=>a.getBoundingClientRect().right<=ce.getBoundingClientRect().right+1),
      own:lines.filter(l=>/https:/.test(l)).every(l=>/^https:\\/\\/\\S+\\u200e$/.test(l)),over:document.documentElement.scrollWidth<=innerWidth+1};});
  return r.n===2&&r.ltr&&r.urls&&r.inside&&r.own&&r.over||r;});
await t('students research ideas'""")
o="// 3.7.5: الزر يختفي مع نزول الزائر بنفسه"
assert t.count(o)==1
t=t.replace(o,"""// 3.7.6: الشكل الكلاسيكي على الجوال: شريط الأقسام لا يعرض قسمًا مقصوصًا، والقسم الحالي ظاهر كاملًا، وما خفي في «كل أقسام أفق»
await t('top tabs (3.7.6): in the classic look on a phone no tab is cut at the edges, the current one is fully shown, and the rest are in the menu',async()=>{
  const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{try{localStorage.setItem('ufuq-set',JSON.stringify({look:'classic',talk:false}));}catch(e){}});
  const q=await c.newPage();await c.route(/gc\\.zgo\\.at|fonts\\.(googleapis|gstatic)\\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (tabs): '+e.message));
  const look=async h=>{await q.goto(base+h);await q.waitForTimeout(400);return q.evaluate(()=>{const L=document.querySelector('.links'),lr=L.getBoundingClientRect();
    const vis=[...L.querySelectorAll('a')].filter(a=>a.getClientRects().length),cut=vis.filter(a=>{const r=a.getBoundingClientRect();return r.left<lr.left-1||r.right>lr.right+1;}).map(a=>a.dataset.r);
    const cur=L.querySelector('a[aria-current=page]');return {cut,cur:cur?cur.dataset.r:'',curShown:!cur||vis.includes(cur),masked:L.classList.contains('more-s')||L.classList.contains('more-e'),n:vis.length};});};
  const s=await look('#students'),h=await look('#home'),a=await look('#about');
  await q.click('#nav-more');await q.waitForTimeout(300);const menu=await q.locator('#more-sheet a[href="#teachers"]').count();await c.close();
  const ok=x=>x.cut.length===0&&x.curShown&&!x.masked&&x.n>=1;
  return ok(s)&&s.cur==='students'&&ok(h)&&ok(a)&&a.cur==='about'&&menu===1||{s,h,a,menu};});
// 3.7.5: الزر يختفي مع نزول الزائر بنفسه""")
open(T,'w',encoding='utf-8').write(t)
print('patch179 ok')
