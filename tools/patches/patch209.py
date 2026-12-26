# 4.0.2 (27 ديسمبر 2026): إصلاح 11 خطأ ظهرت من تجربة كل شيء تفاعلي في أفق كما يفعل الزائر.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:90])
    s=s.replace(o,n)
assert 'v:"4.0.2"' not in s,'already applied'

# 1) مقلاع الجاذبية: السحبة من المسبار تبلغ القوة كاملة في كل شاشة. طول السحبة الكاملة (drag.m) لا يزيد على ما بقي تحت الإصبع
rep('''  const MAXD=120;
  function vel(){if(!drag)return null;const vm=L.vmax||SL_VMAX;let dx=drag.sx-drag.x,dy=drag.sy-drag.y;const d=Math.hypot(dx,dy);if(d<6)return null;const k=Math.min(1,d/MAXD)*vm/d;return [dx*k,dy*k,Math.min(1,d/MAXD)];}''',
'''  /* pullMax: طول السحبة الكاملة. المسبار قريب من أسفل الشاشة، فتقصر السحبة منه بقدر ما تحته، وتبقى 120 لمن يبدأ من وسط الشاشة */
  const MAXD=120,pullMax=sy=>Math.max(32,Math.min(MAXD,(H-16-oy)/S-sy));
  function vel(){if(!drag)return null;const vm=L.vmax||SL_VMAX,md=drag.m||MAXD;let dx=drag.sx-drag.x,dy=drag.sy-drag.y;const d=Math.hypot(dx,dy);if(d<6)return null;const k=Math.min(1,d/md)*vm/d;return [dx*k,dy*k,Math.min(1,d/md)];}''')
rep('''>90){drag.sx=p[0];drag.sy=p[1];}
''','''>90){drag.sx=p[0];drag.sy=p[1];}
    drag.m=pullMax(drag.sy);
''')
rep('''const a=kAng*Math.PI/180;drag={sx:L.s[0],sy:L.s[1],x:L.s[0]-Math.cos(a)*kPow*MAXD,y:L.s[1]-Math.sin(a)*kPow*MAXD,id:-1,key:1};}''',
'''const a=kAng*Math.PI/180,md=pullMax(L.s[1]);drag={sx:L.s[0],sy:L.s[1],x:L.s[0]-Math.cos(a)*kPow*md,y:L.s[1]-Math.sin(a)*kPow*md,m:md,id:-1,key:1};}''')
rep('''const tx=L.s[0]-v[0]/(L.vmax||SL_VMAX)*MAXD,ty=L.s[1]-v[1]/(L.vmax||SL_VMAX)*MAXD;''',
'''const md=pullMax(L.s[1]),tx=L.s[0]-v[0]/(L.vmax||SL_VMAX)*md,ty=L.s[1]-v[1]/(L.vmax||SL_VMAX)*md;''')
rep('''كلما غاصت حول الجرم كان شدّه أقوى.</p>`}
''','''كلما غاصت حول الجرم كان شدّه أقوى.</p>`}
      ${lv>=2?'<p class="gm-small">للتصويب الأدق ابدأ السحب من وسط الشاشة، لا من المسبار.</p>':""}
''')

# 2) ارسم الكوكبة: السحب بين نجمتين يعمل لكل خط، لا للأول وحده
rep('''    if(sel>=0&&sel!==i){connect(sel,i);drag=null;return;}
    sel=i;drag={x:px,y:py,id:ev.pointerId,moved:false};''',
'''    /* نجم مختار من قبل (from): رفع الإصبع فوق النجم الثاني يصله به، والسحب منه يبدأ خطًا جديدًا */
    drag={x:px,y:py,x0:px,y0:py,id:ev.pointerId,moved:false,from:sel>=0&&sel!==i?sel:-1};sel=i;''')
rep('''const [px,py]=loc(ev),m=drag.moved;drag=null;if(!m||sel<0)return;const i=nearest(px,py,ev.pointerType==="touch"?30:22);if(i>=0&&i!==sel)connect(sel,i);else if(i===-2)connect(sel,N()+99);});
  cv.addEventListener("pointercancel",()=>{drag=null;});''',
'''const [px,py]=loc(ev),m=drag.moved,fr=drag.from;drag=null;if(state!=="draw"||sel<0)return;const i=nearest(px,py,ev.pointerType==="touch"?30:22);
    if(!m||i===sel){if(fr>=0)connect(fr,sel);return;}if(i>=0)connect(sel,i);else if(i===-2)connect(sel,N()+99);});
  cv.addEventListener("pointercancel",()=>{if(drag&&drag.from>=0)sel=drag.from;drag=null;});''')

# السحب البطيء يصل بخطوات أقصر من 10 نقاط، فتُقاس المسافة من بداية السحب لا من آخر خطوة
rep('''if(Math.hypot(px-drag.x,py-drag.y)>10)drag.moved=true;''','''if(Math.hypot(px-drag.x0,py-drag.y0)>10)drag.moved=true;''')

# 11) السر في الكوكبة الأولى: وقت يكفي لرؤيته ولمسه قبل لوحة النتيجة
rep('''    if(state==="done"){if(C.k==="uma"&&i===N()){gmBadge("north");flash("وجدت النجم القطبي، دليل الشمال!");}return;}''',
'''    if(state==="done"){if(!resGo)return;if(C.k==="uma"&&i===N()){gmBadge("north");flash("وجدت النجم القطبي، دليل الشمال!");clearTimeout(resT);resT=setTimeout(resGo,2400);}else if(performance.now()-doneAt>1200)resGo();return;}''')
rep('''glow=0,flashT=0,flashM="",hbtn=null,bg=[];
  function size(){const r=st.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";bg=gmStarfield(31+lv''',
'''glow=0,flashT=0,flashM="",hbtn=null,bg=[],resGo=null,resT=0,doneAt=0;
  function size(){const r=st.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";bg=gmStarfield(31+lv''')
rep('''    if(GM.sky.stars.every(v=>v>0))gmBadge("skyall");
    setTimeout(()=>{if(!alive)return;const lastL=lv===SK_CONS.length-1;''',
'''    if(GM.sky.stars.every(v=>v>0))gmBadge("skyall");
    doneAt=performance.now();const look=C.k==="uma";if(look){flash("تأمل كوكبتك، ثم المس السماء لترى نتيجتك.");flashT=6;}
    resGo=()=>{if(!alive||!resGo)return;resGo=null;clearTimeout(resT);const lastL=lv===SK_CONS.length-1;''')
rep('''p.querySelector(".gm-lines").after(box);},RM?300:1500);}''','''p.querySelector(".gm-lines").after(box);};resT=setTimeout(resGo,look?6500:RM?300:1500);}''')
rep('''fx=[];if(hbtn){hbtn.remove();hbtn=null;}size();setHud();
    const p=gmPanel(st,`<span class="gm-chip">الكوكبة''','''fx=[];resGo=null;clearTimeout(resT);if(hbtn){hbtn.remove();hbtn=null;}size();setHud();
    const p=gmPanel(st,`<span class="gm-chip">الكوكبة''')

# 3) ميزان الكون وتحدي اليوم: بعد الجواب ينزل المشهد إلى الشرح وزر «التالي»
rep('''why.append(go);setTimeout(()=>go.focus({preventScroll:true}),40);}''',
'''why.append(go);setTimeout(()=>go.focus({preventScroll:true}),40);
      setTimeout(()=>{if(api.alive&&go.isConnected)go.scrollIntoView({block:"nearest",behavior:RM?"auto":"smooth"});},RM?60:850);}''')
rep('''.gm-why .gm-next{align-self:stretch;justify-content:center;margin-top:8px;min-height:46px}''','''.gm-why .gm-next{align-self:stretch;justify-content:center;margin-top:8px;min-height:46px;scroll-margin-bottom:18px}''')

# 6) تحدي اليوم محاولة واحدة فعلًا: كل جواب يُحفظ فورًا، ومن خرج في المنتصف يكمل من حيث وقف
rep('''res.push(ok?1:0);if(daily){const d=''','''res.push(ok?1:0);if(daily){GM.daily[today]={score:score+(ok?1:0),res:res.slice()};gmSave();const d=''')
rep('''  next();
  const api={alive:true,stop(){api.alive=false;clearTimeout(tm);skyOff();''','''  if(daily){const o=GM.daily[today];if(o&&Array.isArray(o.res)&&o.res.length){res=o.res.slice(0,10).map(v=>v?1:0);score=res.reduce((a,v)=>a+v,0);n=res.length;
    res.forEach((v,i)=>{gmPick(rng,Math.floor(i*1.4),used);const d=box.querySelectorAll(".gm-dots li")[i];if(d)d.className=v?"ok":"no";});}}
  const api={alive:true,stop(){api.alive=false;clearTimeout(tm);skyOff();''')
rep('''skyOff();removeEventListener("resize",fitU);},pause(){}};return api;}''','''skyOff();removeEventListener("resize",fitU);},pause(){}};next();return api;}''')
rep('''el("a","btn btn-accent","ابدأ تحدي اليوم")''','''el("a","btn btn-accent",dd&&dd.res&&dd.res.length?"أكمل تحدي اليوم":"ابدأ تحدي اليوم")''')
rep('''if(/^\\d{4}-\\d\\d-\\d\\d$/.test(d)&&v&&!o.daily[d])o.daily[d]=v;''','''if(/^\\d{4}-\\d\\d-\\d\\d$/.test(d)&&v&&(!o.daily[d]||v.done&&!o.daily[d].done))o.daily[d]=v;''')

# 5) عجلة الفصول: يوم الاعتدال تلامس الشمس أفق القطب (بانكسار الضوء)، فلا تكون «تحت الأفق» وهي مشرقة 24 ساعة
rep('''+gmNum(noon,1)+'°</b>':"تحت الأفق طول اليوم"}</small>`;''','''+gmNum(noon,1)+'°</b>':h>0?"تلامس الأفق طول اليوم":"تحت الأفق طول اليوم"}</small>`;''')
rep('''(noon>0?"، وارتفاع الشمس ظهرًا "+gmNum(noon,1)+" درجة":""));pl.append(c);''','''(noon>0?"، وارتفاع الشمس ظهرًا "+gmNum(noon,1)+" درجة":h>0?"، والشمس تلامس الأفق":""));pl.append(c);''')

# 7) العدّ إلى النتيجة يبدأ من صفر: وقت أول إطار قد يسبق t0
rep('''const u=D?Math.min(1,(t-t0)/D):1;c.textContent''','''const u=D?Math.max(0,Math.min(1,(t-t0)/D)):1;c.textContent''')
rep('''const step=t=>{const u=Math.min(1,(t-t0)/D),e=1-Math.pow(1-u,3),w=v*e;sp.textContent''','''const step=t=>{const u=Math.max(0,Math.min(1,(t-t0)/D)),e=1-Math.pow(1-u,3),w=v*e;sp.textContent''')
rep('''const fr=now=>{const k=Math.min(1,(now-t0)/''','''const fr=now=>{const k=Math.max(0,Math.min(1,(now-t0)/''',3)
rep('''(now-t0)/D),e=k<.5''','''(now-t0)/D)),e=k<.5''');rep('''const fr=now=>{const k=Math.max(0,Math.min(1,(now-t0)/T);p=L0''','''const fr=now=>{const k=Math.max(0,Math.min(1,(now-t0)/T));p=L0''')
rep('''const fr=now=>{const k=Math.max(0,Math.min(1,(now-t0)/T),[x,y,a]''','''const fr=now=>{const k=Math.max(0,Math.min(1,(now-t0)/T)),[x,y,a]''')
rep('''const up=now=>{const k=Math.min(1,(now-t0)/T);''','''const up=now=>{const k=Math.max(0,Math.min(1,(now-t0)/T));''')
rep('''const fr=n=>{const k=Math.min(1,(n-t0)/T);''','''const fr=n=>{const k=Math.max(0,Math.min(1,(n-t0)/T));''',2)

# 10) العدد والمعدود، والأرقام التي لا تتفق
rep('''/* لوحة فوق اللعبة: بداية الجولة، والنتيجة، والتلميح */''','''/* العدد مع معدوده: «مرتين»، «4 ثوانٍ»، «4.3 ثانية» */
const GA={miss:["مرة واحدة","مرتين","مرات","مرة"],sec:["ثانية واحدة","ثانيتين","ثوانٍ","ثانية"],star:["نجمة","نجمتين","نجوم","نجمة"],pr:["مركبة واحدة","مركبتان","مركبات","مركبة"],
  ast:["كويكب واحد","كويكبان","كويكبات","كويكبًا"],dan:["كويكب خطر","كويكبين خطرين","كويكبات خطرة","كويكبًا خطرًا"],hour:["ساعة","ساعتين","ساعات","ساعة"],min:["دقيقة","دقيقتين","دقائق","دقيقة"]};
const gmAr=(n,w)=>n%1?n.toLocaleString("en-US")+" "+w[3]:arN(n,w);
/* لوحة فوق اللعبة: بداية الجولة، والنتيجة، والتلميح */''')
rep('''"أخطأت "+mist+" "+(mist===1?"مرة":"مرات")+"."''','''"أخطأت "+gmAr(mist,GA.miss)+"."''')
rep('''"أخطأت "+stats.wrong+" "+(stats.wrong===1?"مرة":"مرات")+". "''','''"أخطأت "+gmAr(stats.wrong,GA.miss)+". "''')
rep('''" وطارت "+gmNum(o.t,1)+" ثانية، وأعلى''','''" وطارت "+gmAr(Math.round(o.t*10)/10,GA.sec)+"، وأعلى''')
rep('''بـ"+s+" "+(s===1?"نجمة":"نجوم")+" في صالة''','''بـ"+gmAr(s,GA.star)+" في صالة''',2)
rep('''"معك "+Wv[4]+" مركبات و"+Wv[0]+" كويكبات."''','''"معك "+gmAr(Wv[4],GA.pr)+"، وفي الطريق "+gmAr(Wv[0]+Wv[5],GA.ast)+"."''')
rep('''<h2>حرفت ${stat.saved} من ${stat.threat} كويكبات خطرة</h2>''','''<h2>حرفت ${stat.saved} من ${gmAr(stat.threat,GA.dan)}</h2>''')
rep('''${stat.hit?"اصطدم بالأرض "+stat.hit+". ":""}${stat.wasted?"ضاعت "+stat.wasted+" مركبات على كويكبات آمنة. ":""}''','''${stat.hit?"اصطدم بالأرض "+gmAr(stat.hit,GA.ast)+". ":""}${stat.wasted?"ضاعت "+gmAr(stat.wasted,GA.pr)+" على كويكبات آمنة. ":""}''')
rep('''"التحدي القادم بعد "+h+" ساعة و"+m+" دقيقة"''','''"التحدي القادم بعد "+(h?gmAr(h,GA.hour)+(m?" و":""):"")+(m||!h?gmAr(Math.max(1,m),GA.min):"")''')
rep('''"سلسلة أيامك: "+GM.dstreak+" أيام متتالية"''','''"سلسلة أيامك: "+arN(GM.dstreak,["يوم واحد","يومان متتاليان","أيام متتالية","يومًا متتاليًا"])''')
rep('''الهدف على بعد ${gmNum(L.d,0)} مترًا.''','''الهدف على بعد ${gmNum(L.d,L.d%1?1:0)} مترًا.''')
rep('''score:Math.round(Math.abs(o.x)),label:"مترًا طارت الكرة"''','''score:L.d%1?Math.round(Math.abs(o.x)*10)/10:Math.round(Math.abs(o.x)),dec:L.d%1?1:0,label:"مترًا طارت الكرة"''')
rep('''c.textContent=gmNum(Math.round(o.score*(1-Math.pow(1-u,3))),0);''','''const dp=o.dec?10:1;c.textContent=gmNum(Math.round(o.score*dp*(1-Math.pow(1-u,3)))/dp,u<1?0:o.dec||0);''')

# 8) شريط الجوال: «اسأل أفق» كاملة بهمزاتها تحت الزر
rep('''.dock-gap{display:flex;align-items:flex-end;justify-content:center;padding-bottom:5px;font-size:.72rem;''','''.dock-gap{display:flex;align-items:flex-end;justify-content:center;padding-bottom:0;line-height:1.5;font-size:.72rem;''')
rep('''.fab{left:calc(50% - 31px);right:auto;bottom:calc(37px + env''','''.fab{left:calc(50% - 31px);right:auto;bottom:calc(41px + env''')

# 4) «اسأل أفق»: أسئلة الموعد تصل إلى المعلومة التي فيها الموعد، والسؤال البعيد عن الفلك يُعتذر عنه
rep('''function searchKB(q){const r=searchKB1(q);''','''/* 4.0.2: أسئلة قصيرة كانت تصل إلى تعريف الكلمة لا إلى جوابها: «متى الكسوف الجاي»، «اسرع شي في الكون» */
const KW_NX="(?: (?:الجاي|الجايه|جاي|القادم|القادمه|قادم|المقبل|التالي|الثاني|القريب))",KW_WH="(?:متي|امتي|موعد|تاريخ|وقت|باقي كم علي|كم باقي علي|كم بقي علي)",
 KROUTE=[[new RegExp("^"+KW_WH+"(?: (?:يكون|يصير|بيصير|راح يصير))?(?: (?:اول|اقرب|ثاني))? (?:ال)?كسوف(?: ال?شمس| ال?كلي)*"+KW_NX+"?(?: (?:سنه )?2027)?(?: (?:في|عندنا|عندنا في) (?:ال)?(?:سعوديه|رياض|جده|مكه)| عندنا)?$"),"K69"],
 [new RegExp("^"+KW_WH+"(?: (?:يكون|يصير|بيصير|راح يصير))?(?: (?:اول|اقرب|ثاني))? (?:ال)?خسوف(?: ال?قمر| ال?كلي)*"+KW_NX+"?(?: (?:في|عندنا في) (?:ال)?(?:سعوديه|رياض|جده|مكه)| عندنا)?$"),"K284"],
 [/^(?:(?:ما|وش|ايش|شنو|ماهو|ماهي)(?: هو| هي)? )?اسرع (?:شي|شيء|حاجه|جسم)(?: موجود| معروف)?(?: (?:في |ب|ف)?(?:ال)?(?:كون|فضاء|عالم|وجود))?$/,"K42"]];
function kRoute(q){const n=chatN(q);if(n.length>60)return q;const r=KROUTE.find(([x])=>x.test(n)),e=r&&KB_BY_ID[r[1]];return e?e.t:q;}
function searchKB(q){q=kRoute(q);const r=searchKB1(q);''')
rep('''  try{pmDecide(q,res);}catch(_){}
  return res;''','''  try{pmDecide(q,res);}catch(_){}
  /* 4.0.2: كلمات السؤال ليست من الموضوع (dom)، وطبقة القرار لا ترى هذا جوابه (pa): الاعتذار أصدق من جواب عن شيء آخر («من بنى الأهرامات») */
  if(res.pm&&res.pm.dom<.2&&res.pm.pa<.2){const k=kbPick(res);if(k&&!(k.pq&&k.pq.sim0>=.8)){delete k.pq;res.pqVeto=1;}}
  return res;''')
rep('''  /* 3.20: سماء أفق وفعالياتها */
''','''  /* 4.0.2: «متى البدر الجاي؟» يُحسب في الجهاز (tabFull) */
  if(n.length<60&&new RegExp("^"+KW_WH+"(?: (?:يصير|يجي|نشوف))?(?: (?:اول|اقرب))? (?:(?:ال)?بدر|(?:ال)?قمر (?:ال)?(?:كامل|بدر)|اكتمال (?:ال)?قمر|يكتمل القمر|القمر يكتمل|يصير القمر بدر)"+KW_NX+"?$").test(n)){
    const d=new Date(tabFull(Date.now())+108e5),h=d.getUTCHours(),W=["الأحد","الإثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت"],M=["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"];
    return {reply:"البدر القادم يكتمل "+W[d.getUTCDay()]+" "+d.getUTCDate()+" "+M[d.getUTCMonth()]+" "+d.getUTCFullYear()+"، نحو الساعة "+(h%12||12)+":"+String(d.getUTCMinutes()).padStart(2,"0")+" "+(h<12?"صباحًا":"مساءً")+" بتوقيت السعودية، ويبدو كاملًا ليلتها.\\nالمصدر: حساب يجري في جهازك بطريقة جان ميوس في كتابه «خوارزميات فلكية».",chips:["K212","K8"].map(id=>KB_BY_ID[id]&&KB_BY_ID[id].t).filter(Boolean)};}
  /* 3.20: سماء أفق وفعالياتها */
''')

# الإصدار وسجل التحديثات
rep('الإصدار 4.0.1 · آخر تحديث 27 ديسمبر 2026','الإصدار 4.0.2 · آخر تحديث 27 ديسمبر 2026')
rep('fixes:[{v:"4.0.1",date:"2026-12-27"','fixes:[{v:"4.0.2",date:"2026-12-27",text:"جرّبنا كل ما يُلمس في أفق كما يفعل الزائر، وأصلحنا ما وجدناه: السحبة في «مقلاع الجاذبية» تبلغ القوة كاملة، والسحب بين النجوم في «ارسم الكوكبة» يعمل لكل خط، وزر «التالي» في «ميزان الكون» يظهر وحده، و«تحدي اليوم» يكمل من حيث توقفت. وصار «اسأل أفق» يعطيك موعد الكسوف والبدر القادمين."},{v:"4.0.1",date:"2026-12-27"')
open(P,'w',encoding='utf-8').write(s)
print('patch209 ok')
