# 3.18 (3): سرعة الفتح على الجوال (بطلب خالد «سوها كلها»، 21 ديسمبر 2026؛ 78% من الزوار على الجوال).
# صالة الألعاب (3.10–3.12) وقاعة التجارب (3.13، 3.16) صارتا نحو ثلث كود الصفحة، ولا تحتاجهما الشاشة الأولى.
# صار كودهما وتنسيقهما بين علامتي /*@hall*/ و/*@/hall*/ في المصدر، ويخرجهما build_public.py إلى ملفين في lazy/ (ببصمة في الاسم)
# يُحمَّلان: حين تُفتح الصالة أو القاعة، أو حين تقترب بطاقتاهما في الرئيسية من الشاشة، أو بعد أن تهدأ الصفحة أربع ثوانٍ
# (إلا مع «توفير البيانات»). ونسخة Claude (المصدر) والإنجليزية كما كانتا: الأولى كل شيء فيها، والثانية بلا الصالة والقاعة أصلًا.
# XP_FOR (أي معلومة لها تجربة) انتقل خارج العلامتين، فرابط «جرّبها بيدك» تحت 19 معلومة يحمّل القاعة وحده حين يُرسم.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)
assert '/*@hall*/' not in s,'already applied'
# التنسيق: قطعتان (بينهما تنسيق 3.15 «أضف أفق إلى شاشتك» يبقى في الصفحة)
rep('/* ===== 3.10 «صالة ألعاب أفق» (#games): الأعلى','/*@hall*/\n/* ===== 3.10 «صالة ألعاب أفق» (#games): الأعلى')
rep('/* 3.15 «أضف أفق إلى شاشتك الرئيسية»','/*@/hall*/\n/* 3.15 «أضف أفق إلى شاشتك الرئيسية»')
rep('/* ===== 3.16 «قاعة التجارب الأسطورية»: المختبر يملأ','/*@hall*/\n/* ===== 3.16 «قاعة التجارب الأسطورية»: المختبر يملأ')
rep('/* 3.17: صفحتا الفريق السريتان (#khalid','/*@/hall*/\n/* 3.17: صفحتا الفريق السريتان (#khalid')
# الكود: قطعة واحدة
rep('/* ===== 3.10 «صالة ألعاب أفق» (#games): ثلاث','/*@hall*/\n/* ===== 3.10 «صالة ألعاب أفق» (#games): ثلاث')
rep('/* ---------- 3.17: صفحتا الفريق','/*@/hall*/\n/* ---------- 3.17: صفحتا الفريق')
XPF=s[s.index('const XP_FOR={'):];XPF=XPF[:XPF.index('\n')+1]
rep(XPF,'')
LOADER=r'''/* ===== 3.18: الصالة والقاعة تُحمَّلان وقت الحاجة =====
   في الموقع العام يكتب build_public.py كودهما وتنسيقهما (ما بين علامتي @hall) في lazy/ ويملأ HALL_JS وHALL_CSS.
   وفي نسخة Claude يبقى HALL_JS فارغًا والكود في الصفحة نفسها، فـhallOK() صحيحة من البداية. */
const HALL_JS="",HALL_CSS="";let HALL_P=null;
const hallOK=()=>typeof renderGames==="function";
function hallNeed(){if(hallOK()||!HALL_JS)return Promise.resolve(hallOK());
  return HALL_P||(HALL_P=new Promise(res=>{let n=0;const ok=()=>{if(++n===2)res(hallOK());},bad=()=>{HALL_P=null;res(false);};
    const l=document.createElement("link");l.rel="stylesheet";l.href=HALL_CSS;l.onload=ok;l.onerror=bad;
    const sc=document.createElement("script");sc.src=HALL_JS;sc.onload=ok;sc.onerror=bad;document.head.append(l,sc);}));}
/* الصالة أو القاعة فُتحت قبل وصول ملفها: سطر انتظار، ثم ترسم نفسها إن بقي الزائر عليها */
function hallWait(h){view.innerHTML=`<section class="sec"><div class="wrap hall-wait" role="status"><span class="hall-dots" aria-hidden="true"><i></i><i></i><i></i></span><p class="muted">نجهّز ${/^games/.test(h)?"الصالة":"القاعة"}…</p></div></section>`;
  hallNeed().then(ok=>{if(location.hash.slice(1)!==h)return;
    if(!ok){view.querySelector(".hall-wait").innerHTML=`<p>تعذّر تحميلها الآن. تأكد من اتصالك بالإنترنت.</p>`;const b=el("button","btn btn-accent","أعد المحاولة");b.type="button";b.onclick=()=>route();view.querySelector(".hall-wait").append(b);return;}
    requestAnimationFrame(()=>{if(location.hash.slice(1)!==h)return;if(/^games/.test(h))renderGames(h.slice(6));else renderExp(h.slice(4));
    const h1=view.querySelector("h1"),nm=h1?h1.textContent.trim():"";if(nm)document.title=nm+" · أفق الذكاء";});});}
/* بطاقتا الصالة والقاعة في الرئيسية: تُرسمان حين يصل الملف، وهو يُطلب حين تقتربان من الشاشة، أو بعد أن تهدأ الصفحة أربع ثوانٍ (إلا مع «توفير البيانات») */
function hallHome(){const draw=()=>{if($("#gm-home"))gmHome();if($("#xp-home"))xpHome();};if(hallOK())return draw();if(!HALL_JS)return;
  let asked=false;const go=()=>{if(asked)return;asked=true;hallNeed().then(ok=>{if(ok)draw();});};
  if("IntersectionObserver" in window){const io=new IntersectionObserver(es=>{if(es.some(x=>x.isIntersecting)){io.disconnect();go();}},{rootMargin:"900px 0px"});
    ["#gm-home","#xp-home"].forEach(q=>{const x=$(q);if(x)io.observe(x);});}
  const c=navigator.connection;if(!(c&&c.saveData))setTimeout(()=>(window.requestIdleCallback||setTimeout)(go,{timeout:3000}),4000);}
/* رابط «جرّبها بيدك» تحت المعلومات التي لها تجربة: مكانه محجوز، ويُملأ حين يصل الملف */
function xpSlot(box,e){if(!e||!XP_FOR[e.id])return;if(hallOK()){const x=xpFor(e);if(x)box.append(x);return;}
  const ph=document.createElement("span");ph.hidden=true;box.append(ph);
  hallNeed().then(ok=>{if(!ph.isConnected)return;const x=ok&&xpFor(e);if(x)ph.replaceWith(x);else ph.remove();});}
'''
rep('/* ---------- بطاقة القاعة في الرئيسية وفي «جرّب بنفسك» ---------- */','/* أي معلومة لها تجربة في «قاعة التجارب» (3.13؛ خارج @hall منذ 3.18 لأن xpSlot يقرؤه قبل تحميلها) */\n'+XPF+LOADER+'/* ---------- بطاقة القاعة في الرئيسية وفي «جرّب بنفسك» ---------- */')
rep('  xpHome(); /* 3.13 */\n  gmHome(); /* 3.10 */','  hallHome(); /* 3.13 و3.10: بطاقتا القاعة والصالة (3.18: بعد وصول ملفهما) */')
rep('{const xx=xpFor(e);if(xx)ans.append(xx);}','xpSlot(ans,e);',2)
rep('{const xx=xpFor(e);if(xx)bubble.append(xx);}','xpSlot(bubble,e);')
rep('$("section.tools").prepend(xpTease()); /* 3.13 */','hallNeed().then(ok=>{const t=$("section.tools");if(ok&&t&&t.isConnected&&!t.querySelector(".xp-tease"))t.prepend(xpTease());}); /* 3.13 (3.18: بعد وصول ملف القاعة) */')
rep('  else if(/^games(-|$)/.test(h)) renderGames(h.slice(6));','  else if(/^(games|exp)(-|$)/.test(h)&&!hallOK()) hallWait(h); /* 3.18 */\n  else if(/^games(-|$)/.test(h)) renderGames(h.slice(6));')
# سطر الانتظار: نقاط تنبض بلون الموقع، وتسكن مع «تقليل الحركة»
rep('/*@/hall*/\n/* 3.15 «أضف أفق إلى شاشتك الرئيسية»','/*@/hall*/\n/* 3.18: انتظار ملف الصالة أو القاعة */\n.hall-wait{min-height:60vh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center}\n.hall-dots{display:flex;gap:8px}.hall-dots i{width:10px;height:10px;border-radius:50%;background:var(--accent,#8b5cff);animation:hall-b 1s ease-in-out infinite}\n.hall-dots i:nth-child(2){animation-delay:.15s}.hall-dots i:nth-child(3){animation-delay:.3s}\n@keyframes hall-b{0%,80%,100%{transform:scale(.6);opacity:.4}40%{transform:scale(1);opacity:1}}\n@media (prefers-reduced-motion:reduce){.hall-dots i{animation:none;opacity:.7}}\n/* 3.15 «أضف أفق إلى شاشتك الرئيسية»')
rep('function xpTease(){const a=el("a","xp-tease");a.href="#exp";const n=xpCount();','function xpTease(){if(!XP)XP=xpLoad(); /* 3.18: من فتح «جرّب بنفسك» برابطها مباشرة كان XP فارغًا فتتوقف الصفحة */\n  const a=el("a","xp-tease");a.href="#exp";const n=xpCount();')
open(P,'w',encoding='utf-8').write(s)
print('patch195 ok')
