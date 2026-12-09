# 2.1 استطلاع «تحديث أفق الجاي» (خالد، 9 ديسمبر 2026: «نسوي استطلاع في الموقع! و الناس تختار التحديث الجاي»،
# ثم المدة «ثلاث ايام»، والخيارات «كلهم حطهم في الاستطلاع»):
#  - أربعة خيارات: التقويم الكوني، اصنع كوكبك، نجوم سمّاها العرب، خريطة القمر. ترتيبها عشوائي في كل عرض حتى لا يربح الأول بموقعه.
#  - يظهر في الرئيسية (بعد بطاقة «إشارة أفق») وفي أعلى «سجل التحديثات». صوت واحد لكل جهاز (ufuq-poll في المتصفح).
#  - الصوت حدث في عدّاد GoatCounter (poll-p1-<k>) بلا بيانات شخصية، ويتوقف مع «لا تحسب زياراتي». النتيجة يراها خالد في لوحته ويعلنها.
#  - التصويت حتى آخر السبت 12 ديسمبر بتوقيت السعودية، ثم «انتهى التصويت» أسبوعًا، ثم يختفي. النسخة الإنجليزية بلا استطلاع.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# ---------- CSS ----------
rep('/* home: this day in space history */\n',
r'''/* استطلاع «تحديث أفق الجاي» (2.1) */
.poll-sec{padding-bottom:0}
.poll .kick{color:var(--accent);font-size:.85rem;font-weight:700}
.poll h3{font-family:var(--f-display);font-weight:700;font-size:1.3rem;line-height:1.6}
.poll form{display:flex;flex-direction:column;gap:10px;margin-top:4px}
.poll-o{display:flex;align-items:flex-start;gap:12px;padding:12px 14px;border:1px solid var(--line);border-radius:14px;cursor:pointer;background:var(--surface)}
.poll-o:hover{border-color:var(--accent)}
.poll-o.on{border-color:var(--accent);box-shadow:0 0 0 2px var(--glow)}
.poll-o input{margin-top:6px;accent-color:var(--accent);flex:none;width:18px;height:18px}
.poll-e{font-size:1.4rem;line-height:1.5;flex:none}
.poll-o b{display:block}
.poll-o small{display:block;color:var(--muted);font-size:.9rem;line-height:1.7}
.poll-go{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;margin-top:4px}
.poll-go .btn[disabled]{opacity:.5;cursor:not-allowed}
.poll-done{font-weight:700}
/* home: this day in space history */
''')

# ---------- الرئيسية: مكان البطاقة ----------
rep('  <div id="sg-home"></div>\n','  <div id="sg-home"></div>\n  <div id="poll-home"></div>\n')
rep('  sgHome();\n','  sgHome();\n  pollPut("#poll-home");\n')

# ---------- سجل التحديثات: في أعلاه ----------
rep('    <div class="cl-sum">','    <div id="poll-cl"></div>\n    <div class="cl-sum">')
rep('  const ol=$("#cl-list");','  pollPut("#poll-cl",1);\n  const ol=$("#cl-list");')

# ---------- المنطق ----------
rep('function renderChangelog(){\n',
r'''/* استطلاع «تحديث أفق الجاي» (2.1): صوت واحد لكل جهاز، والصوت حدث في العدّاد بلا بيانات شخصية */
const POLL={id:"p1",end:Date.UTC(2026,11,12,21),endTxt:"آخر يوم السبت 12 ديسمبر بتوقيت السعودية",shut:7*864e5,opts:[
 {k:"cosmic",e:"🌌",t:"التقويم الكوني",d:"عمر الكون كله مضغوطًا في سنة واحدة: الانفجار العظيم ليلة 1 يناير، والبشر في آخر ثواني 31 ديسمبر."},
 {k:"planet",e:"🪐",t:"اصنع كوكبك",d:"اختر نجمه وبعده عنه وحجمه، وأفق يخبرك بطول سنته وحرارته، وهل تصلح فيه الحياة."},
 {k:"stars",e:"✨",t:"نجوم سمّاها العرب",d:"أسماء النجوم العربية: معنى كل اسم وقصته، وأين تراه في سماء الليلة."},
 {k:"moon",e:"🌕",t:"خريطة القمر",d:"أماكن هبوط المركبات على القمر من أبولو إلى أرتميس، وقصة كل مكان."}]};
const pollMine=()=>{const v=store.get("ufuq-poll",{});return v&&typeof v==="object"?v[POLL.id]:undefined;};
const pollOpt=k=>POLL.opts.find(o=>o.k===k);
function pollCount(k,n){try{const g=window.goatcounter,o=pollOpt(k);if(g&&typeof g.count==="function")g.count({path:"poll-"+POLL.id+"-"+k,title:"استطلاع التحديث الجاي: "+o.t,event:true});
  else if((n||0)<5)setTimeout(()=>pollCount(k,(n||0)+1),2000);}catch(_){}}
function pollPut(sel,inCl){const ph=$(sel);if(!ph)return;const now=Date.now();
  if(document.documentElement.lang==="en"||now>=POLL.end+POLL.shut){ph.remove();return;}
  const box=el("div","card poll");box.setAttribute("role","group");box.setAttribute("aria-labelledby","poll-h-"+(inCl?"cl":"home"));
  box.innerHTML=`<span class="kick">استطلاع 🗳️</span><h3 id="poll-h-${inCl?"cl":"home"}">اختر تحديث أفق الجاي</h3><div class="poll-body"></div>`;
  const body=box.querySelector(".poll-body"),mine=pollOpt(pollMine());
  const done=(t,first)=>{body.innerHTML="";const p=el("p","poll-done",t);p.setAttribute("role","status");body.append(p);
    if(first)p.setAttribute("aria-live","polite");};
  if(now>=POLL.end)done("انتهى التصويت، شكرًا لكل من صوّت! نعلن النتيجة قريبًا في «سجل التحديثات»."+(mine?" واخترتَ «"+mine.t+"».":""));
  else if(mine)done("✓ صوّتَّ لـ«"+mine.t+"». شكرًا! نعلن النتيجة في «سجل التحديثات» بعد انتهاء التصويت، "+POLL.endTxt+".");
  else{
    body.innerHTML=`<p class="muted">أي هذه الأفكار تريدها أولًا؟ صوت واحد لكل جهاز، والتصويت مفتوح حتى ${POLL.endTxt}.</p><form></form>`;
    const f=body.querySelector("form"),opts=[...POLL.opts];
    for(let i=opts.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[opts[i],opts[j]]=[opts[j],opts[i]];}
    opts.forEach(o=>{const l=el("label","poll-o");l.dataset.k=o.k;
      l.innerHTML=`<input type="radio" name="poll-${inCl?"cl":"home"}" value="${o.k}"><span class="poll-e" aria-hidden="true">${o.e}</span><span><b>${o.t}</b><small>${o.d}</small></span>`;f.append(l);});
    const go=el("div","poll-go"),btn=el("button","btn btn-accent","صوّت"),left=el("span","muted","ينتهي بعد "+sgSpan(Math.floor(now/6e4)*6e4,POLL.end));
    btn.type="submit";btn.disabled=true;go.append(btn,left);f.append(go);
    f.addEventListener("change",()=>{const c=f.querySelector("input:checked");btn.disabled=!c;f.querySelectorAll(".poll-o").forEach(l=>l.classList.toggle("on",!!c&&l.dataset.k===c.value));});
    f.addEventListener("submit",e=>{e.preventDefault();const c=f.querySelector("input:checked");if(!c||pollMine()||Date.now()>=POLL.end)return;
      const v=store.get("ufuq-poll",{});const all=v&&typeof v==="object"?v:{};all[POLL.id]=c.value;store.set("ufuq-poll",all);pollCount(c.value);
      done("✓ صوّتَّ لـ«"+pollOpt(c.value).t+"». شكرًا! نعلن النتيجة في «سجل التحديثات» بعد انتهاء التصويت، "+POLL.endTxt+".",1);});
  }
  if(inCl){ph.replaceWith(box);box.style.marginBottom="18px";}
  else{const sec=el("section","sec poll-sec"),w=el("div","wrap");w.append(box);sec.append(w);ph.replaceWith(sec);}
}
function renderChangelog(){
''')

# ---------- الخصوصية ----------
rep('وكم مرة شُغّل «وضع المزح» وضُغط زر 😂 على تعليقاته، دون أن نحفظ نص أي سؤال.',
    'وكم مرة شُغّل «وضع المزح» وضُغط زر 😂 على تعليقاته، وكم صوتًا نال كل خيار في استطلاع «تحديث أفق الجاي»، دون أن نحفظ نص أي سؤال. وما اخترته في الاستطلاع يُحفظ في متصفحك فقط، حتى لا تصوّت مرتين.')

# ---------- سجل التحديثات والإصدار ----------
rep(' {v:"2.0",date:"2026-12-08",title:"إشارة أفق",',
''' {v:"2.1",date:"2026-12-09",title:"استطلاع التحديث الجاي",items:[
   "استطلاع «تحديث أفق الجاي»: اختر من أربع أفكار ما تريد أن نضيفه أولًا: التقويم الكوني، أو اصنع كوكبك، أو نجوم سمّاها العرب، أو خريطة القمر. تجده في الرئيسية وفي أعلى هذه الصفحة.",
   "صوت واحد لكل جهاز، والتصويت مفتوح ثلاثة أيام، حتى آخر يوم السبت 12 ديسمبر بتوقيت السعودية. ثم نعلن النتيجة هنا، ونبدأ العمل على الفكرة الفائزة.",
   "لا نحفظ عنك شيئًا: نعدّ الأصوات فقط بأداة عدّ الزيارات نفسها، واختيارك يبقى في متصفحك."]},
 {v:"2.0",date:"2026-12-08",title:"إشارة أفق",''')
rep('الإصدار 2.0.2 · آخر تحديث 9 ديسمبر 2026','الإصدار 2.1 · آخر تحديث 9 ديسمبر 2026')

open(P,'w',encoding='utf-8').write(s)
print('ok')
