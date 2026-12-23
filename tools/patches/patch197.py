# 3.19 «وجهك في أفق» (24 ديسمبر 2026): لكل زائر شخصية يصنعها، وتكبر مما يفعله في أفق. صفحتها me/ يبنيها tools/me/build.py.
# هنا ما في الموقع نفسه: صورته في أعلى كل صفحة، وما وصله من نور جديد، وبطاقة في الرئيسية، وباب في «المزيد»، وجواب «اسأل أفق» عنها.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)
rep('.set-btn svg{width:20px;height:20px;transition:transform .5s}\n','''.set-btn svg{width:20px;height:20px;transition:transform .5s}
/* 3.19 «وجهك في أفق»: صورة الزائر في أعلى كل صفحة */
.me-btn{--p:0;position:relative;flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;text-decoration:none;color:#fff;background:conic-gradient(#ffb84d calc(var(--p)*1turn),rgba(150,120,255,.38) 0)}
.me-btn .me-in{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 50% 30%,#3a1d86,#150d3a);font:800 1.2rem/1 var(--f-display)}
.me-btn img{display:block;width:100%;height:100%;object-fit:cover}
.me-btn .me-new{position:absolute;top:-5px;inset-inline-end:-6px;min-width:22px;height:22px;padding:0 5px;border-radius:11px;display:grid;place-items:center;background:#ffc861;color:#2a1600;font:800 .78rem/1 var(--f-display);box-shadow:0 0 0 2px #0b0822,0 0 14px rgba(255,200,97,.7)}
.me-btn.hop .me-in{animation:me-hop .7s cubic-bezier(.3,1.7,.5,1)}
@keyframes me-hop{35%{transform:translateY(-9px) scale(1.1,.94)}75%{transform:translateY(0) scale(1.1,.9)}}
.me-btn:focus-visible{outline:2px solid var(--sky-accent);outline-offset:3px}
a.feat.me-card{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 16px;align-items:center;margin:0}
a.feat.me-card img{grid-row:1/5;width:clamp(104px,27vw,150px);height:auto;aspect-ratio:1;object-fit:contain;filter:drop-shadow(0 0 18px rgba(139,92,255,.55))}
a.feat.me-card h3,a.feat.me-card p{margin:0}
@media (prefers-reduced-motion:reduce){.me-btn.hop .me-in{animation:none}}
@media (max-width:560px){html[lang=ar]:not(.classic) .me-btn{margin-inline-start:auto}html[lang=ar]:not(.classic) .me-btn~.set-btn{margin-inline-start:0}}
/* الشكل الكلاسيكي على الجوال: الوجه بمقاس جاريه (38)، واسم الموقع في سطرين بجانب الشعار، فتبقى للأقسام المساحة التي كانت لها وأكثر */
@media (max-width:560px){html[lang=ar].classic .top .wrap{gap:8px}
  html[lang=ar].classic .brand{gap:8px;width:min-content;white-space:normal;font-size:1rem;line-height:1.2}
  html.classic .me-btn{width:38px;height:38px}html.classic .me-btn .me-in{width:33px;height:33px;font-size:1.05rem}
  html.classic .me-btn::after{content:"";position:absolute;inset:-4px;border-radius:50%}
  html.classic .me-btn .me-new{top:auto;bottom:-6px;min-width:19px;height:19px;padding:0 4px;font-size:.7rem} /* تحت الوجه لا فوقه */
  html[lang=ar].classic .links{padding-inline:1px}}
''')
# الرئيسية تبقى الموسوعة: بطاقة واحدة قبل القاعة والصالة
rep('  <div id="xp-home"></div>\n  <div id="gm-home"></div>\n','  <div id="me-home"></div>\n  <div id="xp-home"></div>\n  <div id="gm-home"></div>\n')
rep('  hallHome(); /* 3.13 و3.10','  meHome(); /* 3.19 */\n  hallHome(); /* 3.13 و3.10')
rep('''
route();
</script>''','''
/* ===== 3.19: وجهك في أفق =====
   شخصية الزائر في صفحتها me/ (المفتاح ufuq-me، وصورتها ufuq-me-av). ME_URL فارغ في نسخة Claude وفي الإنجليزية، فلا يظهر شيء منها هناك.
   meCount: نور الزائر من المفاتيح التي يحفظها الموقع أصلًا (القراءة، ونجوم الصالة، واكتشافات القاعة، والأسرار)، بالحساب نفسه في count داخل tools/me/app.js، فغيّرهما معًا.
   ما زاد على ما وصل الشخصية (ufuq-me.got) يظهر رقمًا على صورتها، ويصلها حين يزور الزائر كوكبه. */
const ME_NEED=[0,3,12,35,80];
function meCount(){const ar=k=>{const v=store.get(k,[]);return Array.isArray(v)?v:[];},ob=k=>{const v=store.get(k,{});return v&&typeof v==="object"?v:{};},sum=a=>Array.isArray(a)?a.reduce((x,y)=>x+(+y||0),0):0,at=(v,...n)=>n.filter(x=>(+v||0)>=x).length,
   gm=ob("ufuq-gm"),me=ob("ufuq-me"),b=me.base||{},len=k=>new Set(ar(k)).size,best=k=>(gm[k]||{}).best,L=a=>Array.isArray(a)?a:[];
  return new Set([...ar("ufuq-read"),...L(me.read)]).size+Math.floor(len("ufuq-gloss-known")/3)+(b.read||0)
   +["catch","sling","throw","sky","seasons"].reduce((a,k)=>a+sum((gm[k]||{}).stars),0)+at(best("scale"),8,15,25)+at(best("guard"),3,5,8)+(me.play||0)+(b.play||0)
   +2*(Object.values(ob("ufuq-xp").d||{}).reduce((a,x)=>a+sum(x),0)+L(me.lab).length+(b.lab||0))
   +2*(len("ufuq-eggs")+len("ufuq-secrets")+len("ufuq-eggx")+((ob("ufuq-wow").s||0)>=3?1:0)+L(me.dark).length+(b.dark||0))+(me.obs?1:0);}
const meGet=()=>{const m=store.get("ufuq-me",null);return m&&m.born?m:null;},meAv=()=>{const a=store.get("ufuq-me-av","");return typeof a==="string"&&a.startsWith("data:image/")?a:"";};
let meB=null,meLast=null;
const meLight=n=>arN(n,["نور واحد","نوران","أنوار","نورًا"]);
function meDraw(){if(!meB)return;const m=meGet(),n=meCount(),got=m?Math.min(m.got||0,n):0,wait=n-got,i=ME_NEED.filter(x=>got>=x).length-1,av=m?meAv():"",box=meB.firstChild;
  if(av){let im=box.querySelector("img");if(!im){im=el("img");im.alt="";box.replaceChildren(im);}if(im.getAttribute("src")!==av)im.src=av;}else box.textContent="؟";
  meB.style.setProperty("--p",m?(ME_NEED[i+1]?(got-ME_NEED[i])/(ME_NEED[i+1]-ME_NEED[i]):1):0);
  let t=meB.querySelector(".me-new");if(wait>0){if(!t){t=el("span","me-new");t.setAttribute("aria-hidden","true");meB.append(t);}t.textContent=wait>99?"+99":"+"+wait;}else if(t)t.remove();
  meB.setAttribute("aria-label",m?"شخصيتك في أفق"+(wait>0?"، ينتظرها "+meLight(wait):""):"اصنع وجهك في أفق");meB.title=m?"شخصيتك":"اصنع وجهك في أفق";
  if(meLast!=null&&n>meLast){meB.classList.remove("hop");void meB.offsetWidth;meB.classList.add("hop");}meLast=n;}
function meHome(){const h=$("#me-home");if(!h||!ME_URL)return;const m=meGet(),w=m?meCount()-(m.got||0):0,a=el("a","feat me-card"),im=el("img"),sec=el("section","sec"),wr=el("div","wrap");a.href=ME_URL;im.alt="";im.loading="lazy";im.width=im.height=150;im.src=m&&meAv()||ME_URL+"stills/3-0.webp";
  a.append(im,el("h3",null,m?m.call||"شخصيتك في أفق":"أفق لم يرَ وجهك بعد"),el("p",null,m?(m.ttl?m.ttl+". ":"")+(w>0?"ينتظرها على كوكبها "+meLight(w)+" مما فعلته هنا.":"تكبر مع كل معلومة تقرؤها، ونجمة تجمعها، وسر تكتشفه."):"اصنع شخصيتك وكوكبك الصغير. تكبر مع كل معلومة تقرؤها، ونجمة تجمعها، وسر تكتشفه. بلا حساب ولا اسم."),el("span","link-btn",m?"إلى كوكبك ←":"اصنع وجهك ←"));
  sec.style.paddingTop="18px";wr.append(a);sec.append(wr);h.replaceChildren(sec);}
if(ME_URL){meB=el("a","me-btn");meB.id="me-open";meB.href=ME_URL;meB.append(el("span","me-in","؟"));$("#nav-more").before(meB);navFit();
  const g=$(".sheet-grid"),a=el("a");a.href=ME_URL;a.id="more-me";a.innerHTML='<i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="10.5" r="6"/><path d="M9.8 10v.6M14.2 10v.6M10.4 13c1 .7 2.2.7 3.2 0"/><path d="M3.3 14.5c3.4 2.7 12.6 1.2 17.4-6.5"/></svg></i><b>وجهك في أفق</b><small>شخصيتك وكوكبك الصغير</small>';g.querySelector("h3").after(a);
  let t=0;const set0=store.set;store.set=(k,v)=>{set0(k,v);if(/^ufuq-(?:read|gm|xp|eggs|secrets|eggx|wow|gloss-known)$/.test(k)){clearTimeout(t);t=setTimeout(meDraw,250);}};
  /* الرجوع من صفحة الشخصية بزر المتصفح: ما قرأه هناك يُضاف هنا، ولا يضيع إن قرأ شيئًا بعده */
  addEventListener("pageshow",e=>{if(e.persisted){store.get("ufuq-read",[]).forEach(x=>readSet.add(x));meDraw();meHome();}});
  addEventListener("storage",e=>{if(e.key==="ufuq-me"||e.key==="ufuq-me-av"||!e.key)meDraw();});meDraw();}

route();
</script>''')
rep('let readSet = new Set(store.get("ufuq-read",[]));','const ME_URL=""; /* 3.19: يملؤه build_public.py بـ"me/" */\nlet readSet = new Set(store.get("ufuq-read",[]));')
# «اسأل أفق» يعرف عن الشخصية
rep('  /* «من أنت؟» و«كيف تشتغل؟» */\n','''  /* 3.19: «وين شخصيتي؟» و«كيف أكبر؟» و«كيف أنقل شخصيتي؟» */
  if(ME_URL&&/(?:^| )(?:شخصيتي|وجهي|كوكبي|نوري)(?: |$)/.test(n)&&/(?:^| )(?:وين|اين|كيف|وش|ايش|ما|ابي|ابغي|ابغى|اغير|انقل|ارجع|اصنع|اسوي|يكبر|تكبر|راحت|ضاعت|اختفت|ليش|ماذا)(?: |$)/.test(n)&&n.split(" ").length<=8){
    const mv=/(?:انقل|جهاز|راحت|ضاعت|اختفت|ارجع|رمز)/.test(n);
    return {reply:mv?"شخصيتك محفوظة في متصفحك هذا فقط. لتنقلها أو تحفظها: المس صورتك في أعلى الصفحة، ثم صورتك على كوكبك، ثم «انقلها لجهاز آخر»، فيعطيك رمزًا قصيرًا يرجعها في أي جهاز.":"المس الدائرة في أعلى الصفحة: هناك تصنع وجهك وتغيّر ملامحك وتمشي على كوكبك. ويزيد نورك مع كل معلومة تقرؤها، ونجمة تجمعها في صالة الألعاب، واكتشاف في قاعة التجارب، وسر تجده.",chips:chatPicks(2)};}
  /* «من أنت؟» و«كيف تشتغل؟» */
''')
rep('الإصدار 3.18 · آخر تحديث 21 ديسمبر 2026','الإصدار 3.19 · آخر تحديث 24 ديسمبر 2026')
rep('const CHANGELOG=[\n','const CHANGELOG=[\n {v:"3.19",date:"2026-12-24",title:"وجهك في أفق",items:['
 '"صار لك وجه في أفق: اصنع شخصيتك من السماء (نجم، أو قمر، أو كوكب بحلقات، أو ثقب أسود، أو مذنّب، أو مجرّة)، واختر لون نورها ونظرتها وما تلبسه. بلا حساب ولا اسم.",'
 '"لكل شخصية كوكب صغير تمشي عليه، فيه مكتبة وصالة وقاعة ومرصد وقبو، وفوقه قمر الليلة بطوره.",'
 '"تكبر شخصيتك من كل ما تفعله في أفق: معلومة تقرؤها، ونجمة تجمعها، واكتشاف، وسر. وما فعلته من قبل محسوب لك.",'
 '"صورتك في أعلى كل صفحة، ولك بطاقة تحفظها، ورمز قصير ينقل شخصيتك إلى جهاز آخر."]},\n')
# خطأ قديم (3.13) كشفه اختبار exp_ui: لمس عنصر في «من أين جاءت ذرّاتك؟» قد يسبق وقت الإطار بأجزاء من الثانية،
# فيصير الزمن سالبًا ويقف رسم المشهد حتى تُغلق التجربة وتُفتح من جديد.
rep('((t-(focus?fT:0))%4200)/4200','(Math.max(0,t-(focus?fT:0))%4200)/4200')
open(P,'w',encoding='utf-8').write(s)
print('patch197 ok')
