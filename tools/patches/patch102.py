# 1.14 «كسر الجدار الرابع» (فكرة خالد: «نكلم الزوار من ورا الشاشة»، ووافق: «يلا ونضيف كم وحدة بعد»، 6 ديسمبر 2026):
#  أفق يكلم الزائر بجملة قصيرة في فقاعة ذهبية في الزاوية، في مواقف معيّنة: السهر بعد منتصف الليل، وترك الصفحة (اسم التبويب)،
#  ومعالم الزيارات، ومعالم القراءة، وآخر الصفحة، والنزول السريع، وأدوات المطورين، ومعها خمسة مواقف إضافية: نسخ فقرة،
#  وقلب الجوال، والسكون ثلاث دقائق، ونصف ساعة في الموقع، وعيد ميلاد أفق (27 نوفمبر بتوقيت السعودية، من 2027).
#  الفقاعة لا تلتقط الضغط فلا تغطي زرًا، وتختفي وحدها، وثلاث فقاعات بالكثير في الزيارة. وزر «أفق يكلمك» في الإعدادات يطفئها.
#  وكل شيء في جهاز الزائر فقط، وجملة بذلك في فقرة «الخصوصية».
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# ---------- الشكل: فقاعة ذهبية في الزاوية، تحت النوافذ المنبثقة وفوق زر «اسأل أفق» ----------
assert s.count('@keyframes pop{')==1
i=s.index('@keyframes pop{');j=s.index('\n',i)+1
CSS=('/* «أفق يكلمك» (1.14) */\n'
     '.fw{position:fixed;z-index:41;right:calc(16px + env(safe-area-inset-right,0px));bottom:calc(18px + env(safe-area-inset-bottom,0px));max-width:min(340px,calc(100vw - 110px));pointer-events:none}\n'
     '.fw-bub{display:flex;gap:10px;align-items:flex-start;background:linear-gradient(180deg,#ffe0a3,#ffc061);color:#24124f;border-radius:18px 18px 6px 18px;padding:10px 14px;'
     'box-shadow:0 12px 30px rgba(0,0,0,.35),inset 0 0 0 1px rgba(255,255,255,.4);font-weight:600;line-height:1.6;animation:fw-in .35s cubic-bezier(.2,.9,.3,1.25) both}\n'
     '.fw-bub.out{animation:fw-out .3s ease forwards}\n'
     '.fw-bub p{margin:0;font-size:.95rem}\n'
     '.fw-ic{flex:none;width:26px;height:26px;margin-top:1px;border-radius:7px;box-shadow:0 0 0 1px rgba(36,18,79,.25)}\n'
     '@keyframes fw-in{from{opacity:0;transform:translateY(12px) scale(.92)}to{opacity:1;transform:none}}\n'
     '@keyframes fw-out{to{opacity:0;transform:translateY(8px)}}\n'
     '@media (prefers-reduced-motion:reduce){.fw-bub,.fw-bub.out{animation:none}}\n'
     '@media print{.fw{display:none!important}}\n')
s=s[:j]+CSS+s[j:]

# ---------- الإعدادات: زر «أفق يكلمك» بعد «وضع المزح»، شغّال من البداية ----------
FUN_ROW=('<div class="set-row"><div><b id="set-fun-l">وضع المزح 😄</b><small>تعليقات خفيفة على المعلومات، ولا تمس دقتها.</small></div>'
         '<button class="sw" id="set-fun" type="button" role="switch" aria-checked="false" aria-labelledby="set-fun-l"></button></div>')
TALK_ROW=('\n      <div class="set-row"><div><b id="set-talk-l">أفق يكلمك 💬</b><small>جمل قصيرة يقولها لك أفق في مواقف معيّنة، ولا تمس المعلومات.</small></div>'
          '<button class="sw" id="set-talk" type="button" role="switch" aria-checked="true" aria-labelledby="set-talk-l"></button></div>')
rep(FUN_ROW,FUN_ROW+TALK_ROW)
rep('$("#set-fun").setAttribute("aria-checked",String(!!setGet().fun));',
    '$("#set-fun").setAttribute("aria-checked",String(!!setGet().fun));$("#set-talk").setAttribute("aria-checked",String(fwOn()));')

# ---------- معالم القراءة: كل معلومة جديدة تُقرأ تُبلغ «أفق يكلمك» بالعدد ----------
rep('function markRead(id){ if(readSet.has(id)) return; readSet.add(id); store.set("ufuq-read",[...readSet]); }',
    'function markRead(id){ if(readSet.has(id)) return; readSet.add(id); store.set("ufuq-read",[...readSet]); try{fwRead(readSet.size);}catch(_){} }')

# ---------- الكود ----------
# FW_T كله يُبدَّل في النسخة الإنجليزية (tools/src/en/ui.py)، فأي تعديل فيه يُعدَّل هناك أيضًا
FW_T=('const FW_T={\n'
 ' night:"الساعة {t} بعد منتصف الليل؟ النجوم ساهرة، ويبدو أنك معها.",\n'
 ' away:"🌙 أفق ينتظرك…",back:"🚀 رجعت!",\n'
 ' v5:"زيارتك الخامسة! يبدو أن الفضاء أعجبك.",\n'
 ' v10:"زيارتك العاشرة! بدأنا نشك أنك تحب الفضاء أكثر منا.",\n'
 ' v25:"25 زيارة! لو كانت كل زيارة نجمًا، لصار عندك كوكبة كاملة.",\n'
 ' v50:"50 زيارة! رسميًا صرت من سكان أفق.",\n'
 ' v100:"زيارتك رقم 100! فكّرنا أن نسمّي نجمًا باسمك… لكن الاتحاد الفلكي الدولي لن يوافق.",\n'
 ' vN:"زيارتك رقم {n}! أنت أوفى من القمر، فهو يبتعد عنا 3.8 سم كل عام.",\n'
 ' r25:"قرأت 25 معلومة! الكون يتمدد، وعقلك كذلك.",\n'
 ' r50:"قرأت 50 معلومة. غالبًا صرت أكثر من يعرف عن الفضاء في بيتكم.",\n'
 ' r100:"قرأت 100 معلومة! لو كان للمعرفة جاذبية، لصار لك قمر يدور حولك.",\n'
 ' r200:"قرأت 200 معلومة! قريبًا نعلن أنك موسوعة تمشي على قدمين.",\n'
 ' rAll:"قرأت كل معلومات أفق! لم يبقَ إلا أن تؤلّف موسوعتك الخاصة.",\n'
 ' end:"وصلت إلى آخر الصفحة. لا شيء هنا… سوى هذه الجملة التي تقرؤها الآن.",\n'
 ' fast:"على مهلك! المعلومات لن تهرب، فهي ليست مذنّبات.",\n'
 ' idle:"ما زلت هنا؟ إن كنت تحدّق في السماء من النافذة، فنحن نتفهّم.",\n'
 ' half:"لك نصف ساعة معنا، دارت فيها محطة الفضاء الدولية حول الأرض ثلث دورة تقريبًا.",\n'
 ' copy:"نسخت فقرة؟ أضفنا تحتها المصدر تلقائيًا، فالمعلومة بلا مصدر مجرد كلام.",\n'
 ' turn:"قلبت جوالك؟ لا بأس، فالأرض أيضًا تدور طوال الوقت.",\n'
 ' bday:"اليوم عيد ميلاد أفق 🎂 منذ إطلاقه في 27 نوفمبر 2026 دار مع الأرض حول الشمس {n}.",\n'
 ' orbits:["دورة كاملة","دورتين","{n} دورات","{n} دورة"],\n'
 ' con:["تفتّش في الكود؟ أنت من النوع الذي نحبه 🔭","تفرّج وتعلّم، لكن لا تنسخ 😉"],\n'
 ' who:"أفق"\n'
 '};\n')
JS=('/* ===== «أفق يكلمك» (1.14 «كسر الجدار الرابع»، فكرة خالد، 6 ديسمبر 2026) =====\n'
 '   أفق يكلم الزائر من وراء الشاشة: جملة قصيرة في فقاعة ذهبية في الزاوية (.fw)، في مواقف معيّنة (FW_T). الفقاعة لا تلتقط\n'
 '   الضغط فلا تغطي زرًا، وتختفي وحدها، ولا تظهر فوق نافذة مفتوحة أو رسالة («toast»)، فتنتظر حتى 20 ثانية ثم تُترك.\n'
 '   ثلاث فقاعات بالكثير في الزيارة (sessionStorage ufuq-fw-s)، وكل موقف مرة في الزيارة، ومعالم الزيارات والقراءة وعيد الميلاد\n'
 '   مرة واحدة أبدًا (ufuq-fw). كل شيء من ساعة الجهاز وما في متصفحه فقط، ولا يُرسل منه شيء.\n'
 '   زر «أفق يكلمك» (ufuq-set.talk=false) يطفئ كل شيء، حتى عدّ الزيارات (ufuq-visits)، و«لا تحسب زياراتي» يوقف عدّها هنا أيضًا */\n'
 + FW_T +
 'const FW_IC=\'<svg class="fw-ic" viewBox="0 0 64 64" aria-hidden="true"><defs><radialGradient id="fw-bg" cx="30%" cy="18%" r="100%"><stop offset="0" stop-color="#3d1f96"/>'
 '<stop offset=".55" stop-color="#1a1245"/><stop offset="1" stop-color="#0b0822"/></radialGradient><linearGradient id="fw-pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b5cff"/>'
 '<stop offset=".6" stop-color="#3b2296"/><stop offset="1" stop-color="#1b1150"/></linearGradient><clipPath id="fw-cl"><rect width="64" height="64" rx="15"/></clipPath></defs>'
 '<rect width="64" height="64" rx="15" fill="url(#fw-bg)"/><g clip-path="url(#fw-cl)"><circle cx="41" cy="22" r="6" fill="#ffcd7a"/><path d="M-2 47Q32 31 66 47V66H-2z" fill="url(#fw-pl)"/>'
 '<path d="M-2 47Q32 31 66 47" fill="none" stroke="#e6dbff" stroke-width="3"/></g></svg>\';\n'
 'const fwBox=el("div","fw");fwBox.setAttribute("role","status");fwBox.setAttribute("aria-live","polite");document.body.append(fwBox);\n'
 'function fwOn(){return setGet().talk!==false;}\n'
 'function fwSess(){try{const v=JSON.parse(sessionStorage.getItem("ufuq-fw-s"));if(v&&typeof v==="object"&&v.k)return v;}catch(_){}return {n:0,k:{}};}\n'
 'let fwS=fwSess(),fwBusy=0,fwNext=null,fwVisit=0;\n'
 'function fwSessPut(){try{sessionStorage.setItem("ufuq-fw-s",JSON.stringify(fwS));}catch(_){}}\n'
 'function fwSeen(k){const v=store.get("ufuq-fw",{});return !!(v&&v.seen&&v.seen[k]);}\n'
 'function fwSay(key,text,ever,t0){\n'
 '  if(!fwOn()||fwS.k[key]||fwS.n>=3||(ever&&fwSeen(key)))return;\n'
 '  if(fwBusy||document.visibilityState==="hidden"||document.querySelector(".toast,dialog[open],.egg-pop")){fwNext={key,text,ever,t:t0||Date.now()};return;}\n'
 '  fwS.n++;fwS.k[key]=1;fwSessPut();\n'
 '  if(ever){const v=store.get("ufuq-fw",{})||{};v.seen=Object.assign({},v.seen,{[key]:1});store.set("ufuq-fw",v);}\n'
 '  const b=el("div","fw-bub");b.innerHTML=FW_IC;b.append(el("span","sr-only",FW_T.who+": "),el("p",null,text));\n'
 '  fwBox.replaceChildren(b);fwBusy=1;\n'
 '  setTimeout(()=>{b.classList.add("out");setTimeout(()=>{b.remove();fwBusy=0;},eggStill()?0:300);},Math.min(11000,4500+text.length*60));}\n'
 'setInterval(()=>{const q=fwNext;if(!q||fwBusy)return;fwNext=null;if(Date.now()-q.t<20000)fwSay(q.key,q.text,q.ever,q.t);},2000);\n'
 '/* زيارة جديدة: أول صفحة في هذا التبويب */\n'
 'if(!fwS.v){fwS.v=1;fwS.t0=Date.now();fwSessPut();if(fwOn()&&!setGet().nocount){fwVisit=(+store.get("ufuq-visits",0)||0)+1;store.set("ufuq-visits",fwVisit);}}\n'
 'const fwNum=n=>n.toLocaleString("en-US");\n'
 'function fwNight(){const d=new Date(),h=d.getHours();if(h<4)fwSay("night",FW_T.night.replace("{t}",(h||12)+":"+String(d.getMinutes()).padStart(2,"0")));}\n'
 'function fwYmd(){try{const p=new Intl.DateTimeFormat("en-US",{timeZone:"Asia/Riyadh",year:"numeric",month:"numeric",day:"numeric"}).formatToParts(new Date()),g=t=>+p.find(x=>x.type===t).value;return [g("year"),g("month"),g("day")];}\n'
 '  catch(_){const d=new Date();return [d.getFullYear(),d.getMonth()+1,d.getDate()];}}\n'
 '/* بعد فتح الموقع بثانيتين ونصف: جملة واحدة بالكثير، عيد ميلاد أفق أولًا، ثم معلم الزيارات، ثم السهر */\n'
 'setTimeout(()=>{const [y,m,d]=fwYmd(),n=y-2026;\n'
 '  if(m===11&&d===27&&n>0&&!fwSeen("bday"+y)){fwSay("bday"+y,FW_T.bday.replace("{n}",FW_T.orbits[n===1?0:n===2?1:n<=10?2:3].replace("{n}",fwNum(n))),1);return;}\n'
 '  const v=fwVisit,k=[5,10,25,50,100].includes(v)?"v"+v:v>100&&v%100===0?"vN":"";\n'
 '  if(k){fwSay("v"+v,FW_T[k].replace("{n}",fwNum(v)),1);return;}\n'
 '  fwNight();},2500);\n'
 'addEventListener("hashchange",()=>setTimeout(fwNight,1200));\n'
 '/* معالم القراءة (من markRead، والقاموس لا يُحسب فيها): إن قُرئت معلومات كثيرة دفعة واحدة تظهر أعلاها فقط */\n'
 'let fwRk="",fwRt=0;\n'
 'let fwAll=0;\n'
 'function fwRead(n){fwAll=fwAll||KB.filter(e=>e.c!=="glossary").length;const k=n>=fwAll?"rAll":[25,50,100,200].includes(n)?"r"+n:"";if(!k)return;\n'
 '  const r=x=>x==="rAll"?1e9:+x.slice(1);if(!fwRk||r(k)>r(fwRk))fwRk=k;\n'
 '  clearTimeout(fwRt);fwRt=setTimeout(()=>{const x=fwRk;fwRk="";fwSay(x,FW_T[x],1);},700);}\n'
 '/* السكون ثلاث دقائق، وآخر صفحة طويلة، والنزول السريع (خمس شاشات في ثانية). كلها من الزائر نفسه: بعد لمس أو عجلة أو زر\n'
 '   بثانية ونصف بالكثير، فلا يحسب انتقال الموقع إلى أعلى الصفحة عند فتح صفحة جديدة، ولا تُحسب القفزة الواحدة الطويلة نزولًا سريعًا */\n'
 'let fwIt=0,fwIn=0,fwY=scrollY,fwRun=[];\n'
 'function fwIdle(){clearTimeout(fwIt);fwIt=setTimeout(()=>{if(document.visibilityState==="visible")fwSay("idle",FW_T.idle);},180000);}\n'
 '["pointerdown","keydown","wheel","touchstart","touchmove"].forEach(e=>addEventListener(e,()=>{fwIn=performance.now();fwIdle();},{passive:true}));fwIdle();\n'
 'addEventListener("scroll",()=>{const y=scrollY,t=performance.now(),H=innerHeight,dy=Math.abs(y-fwY);fwY=y;\n'
 '  if(t-fwIn>1500)return;\n'
 '  const D=document.documentElement.scrollHeight;if(D>H*3&&y+H>=D-40)fwSay("end",FW_T.end);\n'
 '  if(dy>H*1.5)return;\n'
 '  fwRun.push([t,dy]);fwRun=fwRun.filter(r=>t-r[0]<1000);\n'
 '  if(fwRun.length>=8&&fwRun.reduce((a,r)=>a+r[1],0)>H*5)fwSay("fast",FW_T.fast);},{passive:true});\n'
 '/* نصف ساعة في الموقع */\n'
 'setInterval(()=>{if(fwS.t0&&Date.now()-fwS.t0>=1800000&&document.visibilityState==="visible")fwSay("half",FW_T.half);},60000);\n'
 '/* نسخ فقرة يضاف تحتها المصدر (ختم المصدر في build_public.py: 40 حرفًا فأكثر، لا في خانات الكتابة) */\n'
 'document.addEventListener("copy",e=>{try{const t=e.target,x=t&&(t.nodeType===1?t:t.parentElement);if(x&&x.closest&&x.closest("input,textarea,[contenteditable]"))return;\n'
 '  const sel=getSelection();if(!sel||sel.isCollapsed||sel.toString().replace(/[\\s\\u200b\\u2060-\\u2064]/g,"").length<40)return;setTimeout(()=>fwSay("copy",FW_T.copy),400);}catch(_){}});\n'
 '/* قلب الجوال */\n'
 '{const f=()=>{if(matchMedia("(pointer: coarse)").matches)fwSay("turn",FW_T.turn);},so=screen.orientation;if(so&&so.addEventListener)so.addEventListener("change",f);else addEventListener("orientationchange",f);}\n'
 '/* اسم التبويب حين يتركه الزائر، ثم «رجعت!» لثانيتين ونصف */\n'
 'let fwTi="",fwTr="";\n'
 'document.addEventListener("visibilitychange",()=>{if(!fwOn())return;\n'
 '  if(document.visibilityState==="hidden"){if(document.title!==FW_T.away){fwTi=document.title===FW_T.back?fwTr:document.title;document.title=FW_T.away;}}\n'
 '  else if(fwTi){const t=fwTi;fwTi="";if(document.title!==FW_T.away)return;fwTr=t;document.title=FW_T.back;setTimeout(()=>{if(document.title===FW_T.back)document.title=t;},2500);}});\n'
 '/* لمن يفتح أدوات المطورين */\n'
 'if(fwOn())try{console.log("%c"+FW_T.con[0]+"%c\\n"+FW_T.con[1],"font:700 15px sans-serif;color:#8b5cff","font:13px sans-serif;color:#b08a3c");}catch(_){}\n'
 '$("#set-talk").onclick=()=>{const on=!fwOn();setPut({talk:on});if(!on){fwNext=null;fwBox.replaceChildren();fwBusy=0;}};\n')
rep('/* إذا انقطع الإنترنت والموقع محفوظ في الجهاز */\n',JS+'/* إذا انقطع الإنترنت والموقع محفوظ في الجهاز */\n')

# ---------- الخصوصية ----------
rep('وكم مرة فُتح رابط «نشرة أفق»، دون أن نحفظ نص أي سؤال.</li>',
    'وكم مرة فُتح رابط «نشرة أفق»، دون أن نحفظ نص أي سؤال. أما «أفق يكلمك» فيعتمد على ساعة جهازك وعدد زياراتك وما قرأته، وكل ذلك يبقى في متصفحك ولا يُرسل إلى أحد.</li>')

# ---------- سجل التحديثات والإصدار ----------
rep('const CHANGELOG=[\n',
    'const CHANGELOG=[\n'
    ' {v:"1.14",date:"2026-12-06",title:"كسر الجدار الرابع",items:[\n'
    '  "أفق صار يكلمك أحيانًا من وراء الشاشة: جملة قصيرة في فقاعة ذهبية في زاوية الشاشة، في مواقف معيّنة لن نخبرك بها، فاكتشفها بنفسك.",\n'
    '  "الفقاعة لا تغطي شيئًا وتختفي وحدها، وتطفئها من الإعدادات ← «أفق يكلمك». وتعتمد على ساعة جهازك وما في متصفحك فقط، ولا يُرسل منها شيء."]},\n')
rep('<small class="ver">الإصدار 1.13.2 · آخر تحديث 5 ديسمبر 2026</small>','<small class="ver">الإصدار 1.14 · آخر تحديث 6 ديسمبر 2026</small>')
open(P,'w',encoding='utf-8').write(s)
print('patch102 ok')
