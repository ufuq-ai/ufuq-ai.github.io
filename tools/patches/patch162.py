# 3.0 «أفق الجديد» (17 ديسمبر 2026): جواب «اسأل أفق» يفكّر ثم يُكتب أمامك كلمة كلمة مثل النماذج المشهورة،
# وشكل جديد للمحادثة، وشريط تنقل سفلي في الجوال مع «المزيد». يُطبَّق بعد patch161 (2.27).
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

SVG=lambda d:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+d+'</svg>'
IC={
 'home':'<path d="M3.5 10.5 12 4l8.5 6.5V19a1.5 1.5 0 0 1-1.5 1.5h-4.5v-6h-5v6H5A1.5 1.5 0 0 1 3.5 19z"/>',
 'tools':'<path d="M12 3.5l1.9 5.1 5.1 1.9-5.1 1.9L12 17.5l-1.9-5.1L5 10.5l5.1-1.9z"/><path d="M18.5 16v4M16.5 18h4"/>',
 'lab':'<path d="M9 3.5h6M10 3.5v5.8l-5.2 8.9A1.6 1.6 0 0 0 6.2 20.5h11.6a1.6 1.6 0 0 0 1.4-2.3L14 9.3V3.5"/><path d="M7.4 14.5h9.2"/>',
 'more':'<rect x="4" y="4" width="6.5" height="6.5" rx="1.8"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.8"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.8"/><circle cx="16.75" cy="16.75" r="3.25"/>',
 'saudi':'<path d="M12 2.5c3 2.4 4.6 5.9 4.4 10.2L14 17h-4l-2.4-4.3C7.4 8.4 9 4.9 12 2.5z"/><circle cx="12" cy="9.3" r="1.7"/><path d="M10 17l-1.6 4M14 17l1.6 4"/>',
 'glossary':'<path d="M5 18.5V6a2.5 2.5 0 0 1 2.5-2.5H19v13.5H7.5A2.5 2.5 0 0 0 5 19.5 1.5 1.5 0 0 0 6.5 21H19"/><path d="M9 8h6M9 11.5h4"/>',
 'quiz':'<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.6a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .8-1 1.5v.4"/><path d="M12 16.8h.01"/>',
 'students':'<path d="M2.5 9 12 4.5 21.5 9 12 13.5z"/><path d="M6.5 11v5c3.2 2.3 7.8 2.3 11 0v-5"/><path d="M21.5 9v5"/>',
 'teachers':'<rect x="3.5" y="4" width="17" height="11.5" rx="2"/><path d="M12 15.5V20M8.5 20.5h7M7.5 8.5h5M7.5 11.5h8"/>',
 'about':'<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5M12 7.8h.01"/>',
 'panel':'<path d="M12 3.2 19.5 6v5.6c0 4.6-3.2 7.9-7.5 9.2-4.3-1.3-7.5-4.6-7.5-9.2V6z"/><path d="M9 12l2 2 4-4"/>',
 'set':'<path d="M4 7.5h9M17 7.5h3M4 16.5h3M11 16.5h9"/><circle cx="15" cy="7.5" r="2.2"/><circle cx="9" cy="16.5" r="2.2"/>',
}
def dk(r,lab):return f'  <a href="#{r}" data-d="{r}"><i class="di">{SVG(IC[r])}</i><span>{lab}</span></a>\n'
def tile(r,lab,sub,extra=''):return f'    <a href="#{r}" data-d="{r}"{extra}><i>{SVG(IC[r])}</i><b>{lab}</b><small>{sub}</small></a>\n'
RED='<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><filter id="red-only-s" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0.702 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0"/></filter></svg>'
DOCK=('<nav class="dock" id="dock" aria-label="التنقل السريع">\n'+dk('home','الرئيسية')+dk('tools','جرّب')+
 '  <span class="dock-gap" aria-hidden="true">اسأل أفق</span>\n'+dk('lab','المختبر')+
 f'  <button type="button" id="dock-more" aria-haspopup="dialog" aria-controls="more-sheet"><i class="di">{SVG(IC["more"])}</i><span>المزيد</span></button>\n</nav>\n'
 '<dialog class="sheet" id="more-sheet" aria-labelledby="more-title">\n  '+RED+'\n  <div class="sheet-card">\n    <div class="sheet-grip" aria-hidden="true"></div>\n'
 '    <div class="sheet-head"><h2 id="more-title">كل أقسام أفق</h2><button class="sheet-x" id="more-x" type="button" aria-label="إغلاق"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13"/></svg></button></div>\n'
 '    <nav class="sheet-grid" aria-label="كل الأقسام">\n'+
 tile('saudi','السعودية والفضاء','رحلات المملكة وإنجازاتها')+tile('glossary','القاموس','مصطلحات الفلك بالعربي')+
 tile('quiz','اختبر نفسك','أسئلة تعرف بها مستواك')+tile('students','للطلاب','مسار يبدأ من الصفر')+
 tile('teachers','للمعلمين','دروس وأنشطة للفصل')+tile('about','عن المشروع','من بنى أفق وكيف')+
 tile('panel','لوحة الفريق','للفريق فقط',' id="more-panel" hidden')+
 '    </nav>\n'
 f'    <button class="sheet-set" id="more-set" type="button"><i>{SVG(IC["set"])}</i><span><b>الإعدادات</b><small>حجم الخط، والوضع الفاتح والداكن، واللغة</small></span></button>\n'
 '  </div>\n</dialog>\n')

CSS_NEW=r"""/* ===== 3.0 «أفق الجديد» ===== */
/* محادثة «اسأل أفق»: كل رسالة تدخل بهدوء، وجواب أفق يفكّر ثم يُكتب كلمة كلمة */
.msg{animation:msg-in .38s cubic-bezier(.2,.75,.2,1) both}
.msg.user{transform-origin:0 100%}
@keyframes msg-in{from{opacity:0;transform:translateY(10px) scale(.97)}to{opacity:1;transform:none}}
.msg.bot{border-radius:6px 18px 18px 18px}
.msg.user{border-radius:18px 6px 18px 18px;box-shadow:0 10px 24px -14px rgba(193,63,192,.8)}
.msg.ai-wait{padding:11px 16px}
.ai-think{display:flex;align-items:center;gap:12px;min-height:26px}
.ai-orb{position:relative;flex:none;width:26px;height:26px}
.ai-orb::before{content:"";position:absolute;inset:6px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff 0,#e3d6ff 22%,#9b6bff 58%,#5b25d6 100%);box-shadow:0 0 14px rgba(168,136,255,.9),0 0 3px #fff;animation:orb-pulse 1.5s ease-in-out infinite}
.ai-orb::after{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid transparent;border-top-color:#ffd796;border-inline-start-color:rgba(255,215,150,.35);animation:orb-spin .95s linear infinite}
@keyframes orb-pulse{50%{transform:scale(.78);box-shadow:0 0 22px rgba(168,136,255,1),0 0 3px #fff}}
@keyframes orb-spin{to{transform:rotate(360deg)}}
.ai-lbl{font-size:.92rem;font-weight:600;color:var(--sky-muted);background:linear-gradient(100deg,var(--sky-muted) 30%,#fff 50%,var(--sky-muted) 70%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:ai-shine 1.7s linear infinite}
.ai-lbl.swap{animation:ai-shine 1.7s linear infinite,ai-swap .3s ease}
@keyframes ai-shine{from{background-position:100% 0}to{background-position:-150% 0}}
@keyframes ai-swap{from{opacity:0;transform:translateY(5px)}to{opacity:1;transform:none}}
.ai-pend{display:none!important}
.aw{display:none}
.aw.on{display:inline;animation:aw-in .42s ease-out both}
@keyframes aw-in{from{opacity:0;filter:blur(4px)}to{opacity:1;filter:none}}
.ai-caret{display:inline-block;width:.62em;height:.62em;margin-inline-start:4px;border-radius:50%;vertical-align:.05em;background:#ffd796;box-shadow:0 0 10px #ffd796;animation:orb-pulse 1s ease-in-out infinite}
.ai-up{animation:ai-up .45s cubic-bezier(.2,.75,.2,1) both}
@keyframes ai-up{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.ai-stream{cursor:default}
/* مربع الكتابة: كبسولة واحدة، وزر الإرسال يضيء لما تكتب */
.d-form{gap:6px;padding:5px;border-radius:26px;background:rgba(255,255,255,.07);border:1px solid var(--sky-line);transition:border-color .2s,box-shadow .2s}
.d-form:focus-within{border-color:var(--sky-accent);box-shadow:0 0 0 3px rgba(168,136,255,.2)}
.d-form textarea,.d-form textarea:focus{background:transparent;border:0;border-radius:20px;padding:10px 12px}
.d-form .ibtn{width:44px;height:44px;border-radius:50%;transition:transform .18s ease,opacity .2s ease,filter .2s ease}
.d-form:not(.has) #send-btn{opacity:.5;filter:saturate(.4)}
.d-form .ibtn:active{transform:scale(.9)}
.d-form .ibtn:focus-visible{outline:2px solid #fff;outline-offset:2px}
#starter .schip{transition:border-color .2s,background .2s}
#starter .schip:hover{background:rgba(255,255,255,.06)}
.d-head h2{font-size:1.25rem}
/* «أفق يكلمك» لا يغطي مربع الكتابة وقت المحادثة */
html.chat-on .fw{top:calc(74px + env(safe-area-inset-top,0px));bottom:auto}
/* شريط التنقل السفلي في الجوال، و«المزيد» */
.dock{display:none}
@media (max-width:560px){
  html[lang=ar] header.top .links{display:none}
  html[lang=ar] .dock{position:fixed;z-index:24;left:calc(10px + env(safe-area-inset-left,0px));right:calc(10px + env(safe-area-inset-right,0px));bottom:calc(8px + env(safe-area-inset-bottom,0px));display:grid;grid-template-columns:repeat(5,minmax(0,1fr));align-items:stretch;height:66px;padding:5px;border-radius:24px;background:var(--surface);background:color-mix(in srgb,var(--surface) 84%,transparent);-webkit-backdrop-filter:blur(18px) saturate(1.5);backdrop-filter:blur(18px) saturate(1.5);border:1px solid var(--line);box-shadow:0 16px 36px -16px rgba(27,18,66,.55),0 2px 8px -4px rgba(27,18,66,.25);transition:transform .32s cubic-bezier(.2,.75,.2,1),opacity .32s}
  html[lang=ar] .dock.away{transform:translateY(calc(100% + 24px));opacity:0;pointer-events:none}
  html.chat-on .dock{display:none}
  .dock a,.dock button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:44px;padding:0;border:0;border-radius:18px;background:none;color:var(--muted);font:inherit;font-size:.72rem;font-weight:600;line-height:1.3;text-decoration:none;cursor:pointer;-webkit-tap-highlight-color:transparent}
  .dock .di{display:grid;place-items:center;width:50px;height:30px;border-radius:999px;transition:background .25s,color .25s,transform .2s}
  .dock .di svg{width:22px;height:22px}
  .dock a:active .di,.dock button:active .di{transform:scale(.9)}
  .dock [aria-current=page],.dock .on{color:var(--accent)}
  .dock [aria-current=page] .di,.dock .on .di{background:var(--accent-soft)}
  .dock a:focus-visible,.dock button:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}
  .dock-gap{display:flex;align-items:flex-end;justify-content:center;padding-bottom:5px;font-size:.72rem;font-weight:700;color:var(--fg);white-space:nowrap}
  html[lang=ar] .fab{left:calc(50% - 31px);right:auto;bottom:calc(37px + env(safe-area-inset-bottom,0px));width:62px;height:62px;padding:0;justify-content:center;border-radius:50%;box-shadow:0 12px 26px -8px rgba(139,92,255,.75),0 0 0 4px var(--bg),0 0 0 5px rgba(139,92,255,.35)}
  html[lang=ar] .fab svg{width:26px;height:26px}
  html[lang=ar] .fab .dot{position:absolute;top:11px;inset-inline-end:12px;width:10px;height:10px;box-shadow:0 0 0 2px #7b45ff,0 0 10px #6ee7a8}
  html[lang=ar] footer.foot{padding-bottom:calc(110px + env(safe-area-inset-bottom,0px))}
  html[lang=ar] .toast{bottom:calc(104px + env(safe-area-inset-bottom,0px))}
  html[lang=ar]:not(.chat-on) .fw{bottom:calc(106px + env(safe-area-inset-bottom,0px))}
}
.sheet{border:0;padding:0;margin:auto auto 0;width:100%;max-width:560px;max-height:88dvh;background:transparent;color:var(--fg);overflow:visible}
.sheet::backdrop{background:rgba(10,6,30,.5);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}
.sheet-card{max-height:88dvh;overflow-y:auto;overscroll-behavior:contain;background:var(--surface);border:1px solid var(--line);border-bottom:0;border-radius:28px 28px 0 0;padding:8px 16px calc(18px + env(safe-area-inset-bottom,0px));box-shadow:0 -24px 60px -24px rgba(0,0,0,.45)}
.sheet[open] .sheet-card{animation:sheet-up .38s cubic-bezier(.2,.8,.2,1)}
@keyframes sheet-up{from{transform:translateY(45%);opacity:.3}to{transform:none;opacity:1}}
html.red-mode .sheet-card{filter:url(#red-only-s)}
.sheet-grip{width:42px;height:5px;border-radius:9px;background:var(--line);margin:4px auto 12px}
.sheet-head{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px}
.sheet-head h2{font-size:1.2rem}
.sheet-x{flex:none;width:44px;height:44px;border-radius:14px;border:1px solid var(--line);background:transparent;color:var(--fg);display:grid;place-items:center;cursor:pointer}
.sheet-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.sheet-grid a,.sheet-set{display:flex;flex-direction:column;align-items:flex-start;gap:2px;padding:12px 14px;border-radius:18px;background:var(--surface-2);border:1px solid var(--line);color:var(--fg);text-decoration:none;text-align:start;font:inherit;transition:transform .15s,border-color .2s}
.sheet-grid a:active,.sheet-set:active{transform:scale(.97)}
.sheet-grid a[hidden]{display:none}
.sheet-grid i,.sheet-set i{display:grid;place-items:center;width:38px;height:38px;border-radius:12px;background:var(--surface);color:var(--accent);margin-bottom:6px;box-shadow:inset 0 0 0 1px var(--line)}
.sheet-grid i svg,.sheet-set i svg{width:22px;height:22px}
.sheet-grid b,.sheet-set b{font-weight:700;font-size:.97rem;line-height:1.5}
.sheet-grid small,.sheet-set small{color:var(--muted);font-size:.78rem;line-height:1.55}
.sheet-grid a[aria-current=page]{border-color:var(--accent);box-shadow:inset 0 0 0 1px var(--accent)}
.sheet-set{width:100%;margin-top:10px;flex-direction:row;align-items:center;gap:12px;cursor:pointer}
.sheet-set i{margin:0}
.sheet-set span{display:flex;flex-direction:column}
.sheet-grid a:focus-visible,.sheet-set:focus-visible,.sheet-x:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media (prefers-reduced-motion:reduce){.aw.on,.msg,.ai-up,.sheet[open] .sheet-card{animation:none}}
@media print{.dock,.sheet{display:none!important}}
"""

JS_NEW=r"""/* ===== 3.0: جواب «اسأل أفق» يفكّر ثم يُكتب أمامك، كما في النماذج المشهورة =====
   أولًا كرة صغيرة تدور مع ما يفعله أفق (يقرأ سؤالك، يبحث، يرتّب)، ثم يظهر الجواب كلمة كلمة ومؤشر ذهبي في آخره،
   وبعده الروابط والاقتراحات. الجواب نفسه هو جواب أفق المعتاد، والحركة عرض فقط.
   زر الإيقاف أو لمسة على الجواب تُظهره كاملًا فورًا. من يفضّل تقليل الحركة، والاختبارات الآلية، يرون الجواب مباشرة. */
const ASK_ANIM=()=>(!navigator.webdriver||window.__askAnim)&&!matchMedia("(prefers-reduced-motion: reduce)").matches;
const askSleep=(ms,sig)=>new Promise(r=>{if(sig.aborted)return r();const t=setTimeout(r,ms);sig.addEventListener("abort",()=>{clearTimeout(t);r();},{once:true});});
function askFollow(bubble,st){
  if(!st.follow)return;
  const u=bubble.previousElementSibling,a=u&&u.classList.contains("user")?u:bubble;
  const cap=log.scrollTop+a.getBoundingClientRect().top-log.getBoundingClientRect().top-10,t=Math.min(cap,log.scrollHeight-log.clientHeight);
  if(t>log.scrollTop+1)log.scrollTop=t;
}
function askWords(p){
  const out=[],tw=document.createTreeWalker(p,NodeFilter.SHOW_TEXT),ns=[];
  while(tw.nextNode())ns.push(tw.currentNode);
  ns.forEach(t=>{const parts=t.data.match(/\s*\S+\s*/g);if(!parts)return;const f=document.createDocumentFragment();
    parts.forEach(w=>{const s=el("span","aw",w);f.append(s);out.push(s);});t.replaceWith(f);});
  return out;
}
async function askReveal(bubble,fill,q){
  if(!ASK_ANIM()){fill();log.scrollTop=log.scrollHeight;return;}
  const ac=new AbortController(),sig=ac.signal,st={follow:true};ctl=ac;
  const stop=()=>ac.abort(),unf=()=>{st.follow=false;};
  log.addEventListener("wheel",unf,{passive:true});log.addEventListener("touchmove",unf,{passive:true});
  bubble.addEventListener("click",stop);log.setAttribute("aria-busy","true");
  try{
    bubble.classList.remove("thinking");bubble.classList.add("ai-wait");bubble.replaceChildren();
    const th=el("div","ai-think"),orb=el("span","ai-orb"),lbl=el("span","ai-lbl");orb.setAttribute("aria-hidden","true");th.append(orb,lbl);bubble.append(th);
    askFollow(bubble,st);
    const steps=["يقرأ سؤالك","يبحث في "+arN(KB.length,W_INFO),"يرتّب أقرب ما وجد"],per=(650+Math.min(650,q.length*9))/steps.length;
    for(const s of steps){if(sig.aborted)break;lbl.textContent=s;lbl.classList.remove("swap");void lbl.offsetWidth;lbl.classList.add("swap");await askSleep(per,sig);}
    bubble.classList.remove("ai-wait");fill();bubble.classList.remove("thinking");
    const kids=[...bubble.children],flat=k=>k.tagName==="P"&&!k.querySelector("button,details,input,select,textarea,svg,img,canvas,progress")&&!(k.children.length===1&&k.firstElementChild.tagName==="A"&&k.textContent.trim()===k.firstElementChild.textContent.trim());
    let total=0;kids.forEach(k=>{k.classList.add("ai-pend");if(flat(k)){k._aw=askWords(k);total+=k._aw.length;}});
    bubble.classList.add("ai-stream");
    const dur=Math.max(650,Math.min(2400,total*38)),tick=32,n=Math.max(1,Math.ceil(total*tick/dur)),caret=el("span","ai-caret");caret.setAttribute("aria-hidden","true");
    for(const k of kids){
      k.classList.remove("ai-pend");
      if(k._aw){for(let i=0;i<k._aw.length&&!sig.aborted;){const j=Math.min(k._aw.length,i+n);for(;i<j;i++)k._aw[i].classList.add("on");k._aw[i-1].after(caret);askFollow(bubble,st);await askSleep(tick,sig);}}
      else if(!sig.aborted){k.classList.add("ai-up");askFollow(bubble,st);await askSleep(90,sig);}
    }
    caret.remove();
    kids.forEach(k=>{k.classList.remove("ai-pend");if(k._aw){k._aw.forEach(s=>s.replaceWith(s.textContent));delete k._aw;}});
    bubble.normalize();
  }finally{
    bubble.classList.remove("ai-stream","ai-wait");bubble.removeEventListener("click",stop);
    log.removeEventListener("wheel",unf);log.removeEventListener("touchmove",unf);log.removeAttribute("aria-busy");
    if(ctl===ac)ctl=null;askFollow(bubble,st);
  }
}
{const f=$("#ask-form"),has=()=>f.classList.toggle("has",!!input.value.trim());input.addEventListener("input",has);f.addEventListener("submit",()=>setTimeout(has));}

/* ===== 3.0: شريط التنقل السفلي في الجوال =====
   أهم ثلاث صفحات بلمسة، و«اسأل أفق» في الوسط، و«المزيد» يفتح بقية الأقسام والإعدادات من الأسفل.
   الشريط يتبع قائمة الأعلى (aria-current)، ويختفي مع النزول ويرجع مع الصعود مثل زر «اسأل أفق». */
{const dock=$("#dock"),sheet=$("#more-sheet"),moreB=$("#dock-more"),MAIN=new Set(["home","tools","lab"]);
 const mark=(a,on)=>on?a.setAttribute("aria-current","page"):a.removeAttribute("aria-current");
 const sync=()=>{const c=document.querySelector('.links a[aria-current="page"]'),r=c?c.dataset.r:"";
   dock.querySelectorAll("a[data-d]").forEach(a=>mark(a,a.dataset.d===r));sheet.querySelectorAll("a[data-d]").forEach(a=>mark(a,a.dataset.d===r));
   moreB.classList.toggle("on",!!r&&!MAIN.has(r));$("#more-panel").hidden=$("#nav-panel").hidden;};
 new MutationObserver(sync).observe($(".links"),{subtree:true,attributes:true,attributeFilter:["aria-current","hidden"]});sync();
 new MutationObserver(()=>dock.classList.toggle("away",fab.classList.contains("away"))).observe(fab,{attributes:true,attributeFilter:["class"]});
 moreB.onclick=()=>{sync();sheet.showModal();};
 $("#more-x").onclick=()=>sheet.close();
 sheet.addEventListener("click",e=>{if(e.target===sheet||e.target.closest("a"))sheet.close();});
 $("#more-set").onclick=()=>{sheet.close();$("#set-open").click();};}

"""

CL_NEW=r""" {v:"3.0",date:"2026-12-17",title:"أفق الجديد",items:["«اسأل أفق» صار يفكّر قدامك ثم يكتب جوابه كلمة كلمة، مثل النماذج المشهورة: كرة صغيرة تدور وتقول لك ماذا يفعل (يقرأ سؤالك، ثم يبحث في الموسوعة، ثم يرتّب ما وجد)، وبعدها ينساب الجواب ومؤشر ذهبي في آخره. تستعجل؟ المس الجواب أو زر الإيقاف ويظهر كاملًا.","شكل جديد للمحادثة: الرسائل تدخل بهدوء، ومربع الكتابة صار كبسولة واحدة، وزر الإرسال يضيء لما تكتب. ومن يفضّل تقليل الحركة يرى الجواب مباشرة كما كان.","في الجوال صار للتنقل شريط في أسفل الشاشة: الرئيسية وجرّب والمختبر بلمسة، و«اسأل أفق» في الوسط، و«المزيد» يفتح بقية الأقسام والإعدادات. كانت القائمة في الأعلى تنقطع على الشاشات الصغيرة.","رسالة «أفق يكلمك» لم تعد تغطي مربع الكتابة وقت المحادثة."]},
"""

edit('src/ai-horizon.html',[
 ('</style>\n',CSS_NEW+'</style>\n'),
 ('skyStart();\n\nroute();\n</script>','skyStart();\n\n'+JS_NEW+'route();\n</script>'),
 ('\n<button class="fab" id="fab" type="button" aria-label="اسأل أفق">','\n'+DOCK+'<button class="fab" id="fab" type="button" aria-label="اسأل أفق">'),
 ('if(!sample){setAIOff();localTurn(bubble,q);setBusy(false);refocus();log.scrollTop=log.scrollHeight;return;}',
  'if(!sample){setAIOff();await askReveal(bubble,()=>localTurn(bubble,q),q);setBusy(false);refocus();return;}'),
 (' {v:"2.27",date:"2026-12-16",title:"مهمات بطابعها 4",items:[',CL_NEW+' {v:"2.27",date:"2026-12-16",title:"مهمات بطابعها 4",items:['),
 ('الإصدار 2.27 · آخر تحديث 16 ديسمبر 2026','الإصدار 3.0 · آخر تحديث 17 ديسمبر 2026'),
])
edit('src/en/en.css',[
 ('#fab,#drawer,.ai-only{display:none!important}','#fab,#drawer,.ai-only,.dock,#more-sheet{display:none!important}'),
])
