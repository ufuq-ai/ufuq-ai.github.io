# 1.12 (خالد: «تم١ تم٢ تم٣ تم٤»):
#  1) رابط «نشرة أفق» (سبستاك @ufuqai): بطاقة في آخر الرئيسية ورابط في أسفل كل صفحة، وعدّ الضغطات بحدث بلا بيانات شخصية.
#  2) رسومات الدفعة الثانية: K86 المسافة إلى القمر بمقياس حقيقي، K20 أوليمبوس بجانب إيفرست، K233 كتل ثقوب سوداء (لوغاريتمي).
#     الأرقام وأدلتها في tools/research/notes/charts_1_12.json.
#  3) مفاجأة رقم الإصدار (5 ضغطات) صارت لمحبي استوديو «قليتش» الأسترالي: اسمه يعني «خلل»، فالمفاجأة أشهر خلل في الفضاء
#     (فوييجر 1)، بمؤثر خلل أقوى. بلا شعار ولا شخصيات ولا موسيقى (حقوقهم).
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
CSS=r'''/* 1.12: رسومات الدفعة الثانية (أرض شبحية، ومرشح باهت بحد متقطع) */
.ch-ghost{fill:none;stroke:var(--ch-3);stroke-opacity:.55;stroke-width:1}
.ch-cand{fill-opacity:.4;stroke:var(--ch-2);stroke-width:1.2;stroke-dasharray:3 2}
/* نشرة أفق (1.12): بطاقة في آخر الرئيسية بألوان سماء أفق، ورابط في أسفل كل صفحة */
.nl{display:flex;flex-wrap:wrap;align-items:center;gap:16px 22px;border-radius:18px;padding:22px 24px;color:var(--sky-fg);border:1px solid var(--sky-line);background:radial-gradient(80% 120% at 0% 100%,rgba(140,80,255,.42),transparent 62%),radial-gradient(60% 90% at 100% 0%,rgba(247,198,106,.16),transparent 60%),var(--sky-2)}
.nl-art{flex:none;width:56px;height:56px;align-self:flex-start}
.nl-txt{flex:1 1 190px;min-width:0}
.nl .kick{color:#ffd796;font-size:.85rem}
.nl h3{font-family:var(--f-display);font-weight:700;font-size:1.3rem;line-height:1.6;color:var(--sky-fg);margin-top:2px}
.nl p{color:var(--sky-muted);font-size:.95rem;line-height:1.8;margin-top:4px}
.nl-btn{flex:none}
/* مفاجأة استوديو «قليتش» (1.12): تمزّق ألوان وخطوط مسح وكلمة «خلل»، بلا شعار ولا شخصيات ولا موسيقى */
.egg-fx-glitch{background:rgba(6,4,18,.55);animation:fxfade 1.4s both}
.egg-fx-glitch i{position:absolute;left:-5%;width:110%;background:linear-gradient(90deg,rgba(255,45,85,.38),rgba(0,229,255,.38));mix-blend-mode:screen;animation:fx-tear .14s steps(2) var(--d) 8 alternate}
@keyframes fx-tear{from{transform:translateX(0)}to{transform:translateX(var(--x))}}
.fx-lines{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.07) 0 1px,transparent 1px 3px)}
.fx-gl{position:absolute;inset:0;display:grid;place-items:center;font-family:var(--f-display);font-weight:800;font-size:clamp(4.5rem,24vw,9rem);color:#f4efff;text-shadow:4px 0 #ff2d55,-4px 0 #00e5ff;animation:fx-gl .11s steps(2) 12}
@keyframes fx-gl{0%{transform:translate(0);clip-path:inset(0 0 0 0)}50%{transform:translate(-5px,2px);clip-path:inset(18% 0 38% 0)}100%{transform:translate(4px,-2px);clip-path:inset(52% 0 6% 0)}}
'''
CHARTS2=r''' K86:{t:"المسافة إلى القمر بمقياس حقيقي",note:"الأرض والقمر والمسافة بينهما بمقياس واحد: المسافة بين مركزيهما نحو 30 ضعف قطر الأرض، فلو صففت 30 أرضًا لوصلت إلى القمر تقريبًا.",
  src:["أرقام الرسم من هذه المعلومة، والأقطار من ",["ناسا: جدول بيانات الكواكب",CH_FS],"."],
  cols:["القياس","بالكيلومتر"],rows:[["قطر الأرض","12,756"],["قطر القمر","3,475"],["المسافة بين مركزيهما (في المتوسط)","384,400"]],
  draw(){const D=384400,dE=12756,dM=3475,k=(CH_W-12)/(D+dE/2+dM/2),rE=dE*k/2,rM=Math.max(dM*k/2,1.6),xE=CH_W-6-rE,xM=xE-D*k,cy=42,
    s=chSvg(78,"الأرض والقمر بمقياس حقيقي: المسافة بينهما 384,400 كيلومتر، أي نحو 30 ضعف قطر الأرض");
    s.append(chN("line",{x1:chR(xM),x2:chR(xE),y1:20,y2:20,class:"ch-zero"}),chN("line",{x1:chR(xM),x2:chR(xM),y1:15,y2:25,class:"ch-zero"}),chN("line",{x1:chR(xE),x2:chR(xE),y1:15,y2:25,class:"ch-zero"}),
      chT((xE+xM)/2,14,"384,400 كم","ch-val","m"));
    for(let i=1;i<30;i++)s.append(chN("circle",{cx:chR(xE-i*dE*k),cy,r:chR(rE-.5),class:"ch-ghost"}));
    s.append(chTip(chN("circle",{cx:chR(xE),cy,r:chR(rE),class:"ch-m ch-c3"}),"الأرض: قطرها 12,756 كم"),
      chTip(chN("circle",{cx:chR(xM),cy,r:chR(rM),class:"ch-m ch-ref"}),"القمر: قطره 3,475 كم"),
      chT(CH_W-6,cy+26,"الأرض","ch-name ch-strong","r"),chT(6,cy+26,"القمر","ch-name ch-strong","l"),chT((xE+xM)/2,cy+26,"نحو 30 أرضًا","ch-tick","m"));
    return s;}},
 K20:{t:"جبل أوليمبوس على المريخ بجانب إيفرست",note:"الارتفاع وحده بالمقياس الحقيقي، أما عرض الجبلين فليس بالمقياس. ويختلف ارتفاع أوليمبوس بين المصادر لأنه يُقاس من نقاط مختلفة، فليس في المريخ بحر نقيس الارتفاع منه، والرسم بالرقم الذي في المعلومة: نحو 22 كم فوق السهول المحيطة به.",
  src:["ارتفاع أوليمبوس من ",["وكالة الفضاء الأوروبية","https://www.esa.int/Science_Exploration/Space_Science/Mars_Express/At_the_foot_of_the_Red_Planet_s_giant_volcano"],"، وارتفاع إيفرست من ",["ناسا","https://science.nasa.gov/mars/facts/"],"."],
  cols:["الجبل","الارتفاع"],rows:[["أوليمبوس (المريخ)","نحو 22 كم"],["إيفرست (الأرض)","8,848 م"]],
  draw(){const top=26,base=196,km=(base-top)/22,s=chSvg(222,"جبل أوليمبوس على المريخ بارتفاع نحو 22 كيلومترًا، وإيفرست على الأرض بارتفاع 8,848 مترًا، أي أن أوليمبوس أعلى منه بنحو مرتين ونصف");
    const peak=(cx,w,h,cls,tip)=>chTip(chN("path",{d:`M${chR(cx-w/2)},${base}L${chR(cx)},${chR(base-h*km)}L${chR(cx+w/2)},${base}Z`,"stroke-linejoin":"round",class:"ch-m "+cls}),tip);
    [5,10,15,20].forEach(v=>{const y=chR(base-v*km);s.append(chN("line",{x1:6,x2:CH_W-6,y1:y,y2:y,class:"ch-grid"}),chT(6,y-4,v+" كم","ch-tick","l"));});
    s.append(peak(250,170,22,"ch-c2","أوليمبوس: نحو 22 كم"),peak(96,110,8.848,"ch-c3","إيفرست: 8,848 م"),
      chN("line",{x1:6,x2:CH_W-6,y1:base,y2:base,class:"ch-zero"}),
      chT(250,base-22*km-8,"نحو 22 كم","ch-val","m"),chT(96,base-8.848*km-8,"8,848 م","ch-val","m"),
      chT(250,base+19,"أوليمبوس (المريخ)","ch-name","m"),chT(96,base+19,"إيفرست (الأرض)","ch-name","m"));
    return s;}},
 K233:{t:"كتل ثقوب سوداء معروفة",note:"بأضعاف كتلة الشمس، وكل خط في الرسم ألف ضعف الذي قبله. والحدود بين الأنواع تقريبية، وثقب أوميغا قنطورس مرشح لم يُؤكَّد بعد، فرسمناه باهتًا.",
  src:["أرقام الرسم من معلومات أفق عن ",["Gaia BH1","#k-K238"]," و",["Gaia BH3","#k-K239"]," و",["أوميغا قنطورس","#k-K240"]," و",["القوس أ*","#k-K236"]," و",["M87*\u200E","#k-K36"],"، والأنواع من هذه المعلومة."],
  key:[["نجمي","ch-c1"],["متوسط الكتلة","ch-c2"],["فائق الكتلة","ch-c3"]],
  cols:["الثقب الأسود","النوع","الكتلة (بأضعاف كتلة الشمس)"],rows:[["Gaia BH1","نجمي","نحو 10"],["Gaia BH3","نجمي","نحو 33"],["في أوميغا قنطورس (مرشح)","متوسط الكتلة","8,200 على الأقل"],["القوس أ* (مركز مجرتنا)","فائق الكتلة","نحو 4 ملايين"],["M87*\u200E","فائق الكتلة","نحو 6.5 مليار"]],
  draw(){return chRows([{name:"Gaia BH1",v:10,lab:"10",cls:"ch-c1"},{name:"Gaia BH3",v:33,lab:"33",cls:"ch-c1"},{name:"أوميغا قنطورس",v:8200,lab:"8,200 على الأقل",cls:"ch-c2 ch-cand"},{name:"القوس أ*",v:4e6,lab:"4 ملايين",cls:"ch-c3"},{name:"M87*\u200E",v:6.5e9,lab:"6.5 مليار",cls:"ch-c3"}],
    {label:"كتل ثقوب سوداء بأضعاف كتلة الشمس: من نحو 10 لأقربها إلينا، إلى 6.5 مليار للثقب في مجرة M87",map:Math.log10,min:0,max:10,R:262,len:200,rh:28,ticks:[[1e3,"ألف"],[1e6,"مليون"],[1e9,"مليار"]]});}}'''
rep('''@media (forced-colors:active){.ch-m{stroke:CanvasText;stroke-width:1}.ch-sw{border:1px solid CanvasText}}
</style>''','''@media (forced-colors:active){.ch-m{stroke:CanvasText;stroke-width:1}.ch-sw{border:1px solid CanvasText}}
'''+CSS+'''</style>''')
# 2) الرسومات الثلاث تُضاف في آخر CHARTS
rep('''    return s;}}
};
function chartFor(e){''','''    return s;}},
'''+CHARTS2+'''
};
function chartFor(e){''')
# 1) نشرة أفق: البطاقة في آخر الرئيسية
rep('''  <section class="sec" style="padding-top:0"><div class="wrap"><div class="hist" id="hist"></div></div></section>`;''','''  <section class="sec" style="padding-top:0"><div class="wrap"><div class="hist" id="hist"></div></div></section>
  <section class="sec" style="padding-top:0"><div class="wrap">${NL_CARD}</div></section>`;''')
# ورابطها في أسفل كل صفحة
rep('''    <p class="copy">بُني باستخدام Claude من Anthropic، والفكرة والتخطيط من الفريق. <a href="#about" id="built-link">كيف بُني الموقع؟</a></p>''','''    <p class="copy">بُني باستخدام Claude من Anthropic، والفكرة والتخطيط من الفريق. <a href="#about" id="built-link">كيف بُني الموقع؟</a></p>
    <p class="copy">تابع جديدنا في <a href="https://ufuqai.substack.com/" target="_blank" rel="noopener" data-nl="foot">نشرة أفق على سبستاك</a>.</p>''')
rep('''function eggCount(k){''','''/* نشرة أفق (1.12): سبستاك @ufuqai. البطاقة في الرئيسية، والرابط في أسفل كل صفحة، وكل ضغطة حدث «newsletter-home» أو «newsletter-foot» بلا بيانات شخصية */
const NL_URL="https://ufuqai.substack.com/";
const NL_CARD=`<div class="nl"><svg class="nl-art" viewBox="0 0 60 60" aria-hidden="true"><defs><radialGradient id="nl-sun"><stop offset="0" stop-color="#f7c66a"/><stop offset=".45" stop-color="#f7c66a" stop-opacity=".55"/><stop offset="1" stop-color="#f7c66a" stop-opacity="0"/></radialGradient></defs><circle cx="30" cy="30" r="29" fill="#0b0822" stroke="rgba(200,175,255,.3)"/><circle cx="38" cy="22" r="10" fill="url(#nl-sun)"/><circle cx="38" cy="22" r="3.6" fill="#f7c66a"/><circle cx="18" cy="18" r=".9" fill="#fff" opacity=".8"/><circle cx="24" cy="12" r=".7" fill="#fff" opacity=".6"/><path d="M4 40 Q30 31 56 40 L56 52 Q30 64 4 52Z" fill="#5a37c9"/><path d="M4 40 Q30 31 56 40" fill="none" stroke="#c9b3ff" stroke-width="1.6"/></svg><div class="nl-txt"><span class="kick">نشرة أفق</span><h3>قبل الشروق بقليل...</h3><p>نشرة «أفق الذكاء» على سبستاك، فيها جديد الموقع ومقالات من الفريق.</p></div><a class="btn btn-accent nl-btn" href="${NL_URL}" target="_blank" rel="noopener" data-nl="home">اقرأ النشرة ←</a></div>`;
function nlCount(w){try{const g=window.goatcounter;if(g&&typeof g.count==="function")g.count({path:"newsletter-"+w,title:"نشرة أفق: "+(w==="home"?"من الرئيسية":"من أسفل الصفحة"),event:true});}catch(_){}}
document.addEventListener("click",e=>{const a=e.target&&e.target.closest&&e.target.closest("a[data-nl]");if(a)nlCount(a.dataset.nl);});
function eggCount(k){''')
# 3) مفاجأة استوديو «قليتش»
rep('''["قليتش","الخلل يصيب المركبات الفضائية أيضًا: فوييجر 1 أصلحه المهندسون وهو على بعد 24 مليار كيلومتر."]];''','''["قليتش","اسم استوديو «قليتش» الأسترالي يعني «خلل»، فخبأنا خلف رقم الإصدار أشهر خلل في الفضاء: فوييجر 1 الذي أصلحه المهندسون وهو على بعد 24 مليار كيلومتر."]];''')
rep('''    eggShow("glitch",{kick:"مفاجأة مخفية · Glitch",title:"خلل؟ ليس أول مرة!",wink:"حتى المركبات الفضائية يصيبها خلل أحيانًا…",''','''    eggShow("glitch",{kick:"مفاجأة مخفية · استوديو قليتش",title:"«قليتش» يعني «خلل»!",wink:"استوديو «قليتش» الأسترالي، صانع «السرك الرقمي» و«آليات القتل»، اسمه يعني «خلل» بالإنجليزية… وهذا أشهر خلل في الفضاء 🛠️",''')
rep('''  if(eggStill()){go();return;}document.body.classList.add("egg-glitching");setTimeout(()=>{document.body.classList.remove("egg-glitching");go();},1250);}''','''  if(eggStill()){go();return;}document.body.classList.add("egg-glitching");eggFx("glitch",1400,()=>{document.body.classList.remove("egg-glitching");go();});}''')
rep(''' dash(fx){''',''' glitch(fx){let s="";for(let i=0;i<7;i++)s+=`<i style="top:${(Math.random()*92).toFixed(1)}%;height:${(2+Math.random()*7).toFixed(1)}%;--x:${Math.round(Math.random()*60-30)}px;--d:${(Math.random()*.4).toFixed(2)}s"></i>`;
   fx.innerHTML=s+'<b class="fx-gl">خلل</b><span class="fx-lines"></span>';},
 dash(fx){''')
# اهتزاز الصفحة صار بلا وميض ألوان على الشاشة كلها (كان يتبدل بين البنفسجي والأحمر 8 مرات في الثانية)؛ ألوان الخلل صارت في الطبقة فوقها
rep('@keyframes egg-jit{0%{transform:translate(0);filter:none}50%{transform:translate(-3px,1px) skewX(-2deg);filter:hue-rotate(90deg) saturate(2);text-shadow:2px 0 #ff2d55,-2px 0 #00e5ff}100%{transform:translate(2px,-1px);filter:none}}',
    '@keyframes egg-jit{0%{transform:translate(0)}50%{transform:translate(-3px,1px) skewX(-2deg);text-shadow:2px 0 #ff2d55,-2px 0 #00e5ff}100%{transform:translate(2px,-1px)}}')
# الإصدار
rep('''const CHANGELOG=[
''','''const CHANGELOG=[
 {v:"1.12",date:"2026-12-05",title:"نشرة أفق",fixes:[],items:[
  "رابط «نشرة أفق» في الرئيسية وفي أسفل كل صفحة: نشرتنا الجديدة على سبستاك، فيها جديد الموقع ومقالات من الفريق.",
  "ثلاثة رسومات بيانية جديدة داخل المعلومات: المسافة إلى القمر بمقياس حقيقي، وجبل أوليمبوس على المريخ بجانب إيفرست، وكتل ثقوب سوداء معروفة من أصغرها إلى أضخمها.",
  "ومفاجأة مخفية صار لها شكل جديد لمحبي استوديو «قليتش»."]},
''')
rep('''<small class="ver">الإصدار 1.11 · آخر تحديث 4 ديسمبر 2026</small>''','''<small class="ver">الإصدار 1.12 · آخر تحديث 5 ديسمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
print('patch97 ok')
