# 3.3 «اسأل أفق يجاوب كل معلومة» (17 ديسمبر 2026): بطلب خالد («يجاوب على كل معلومات الموسوعة كامله و في افضل شكل»).
# - بنك صيغ: لكل معلومة ومصطلح صيغ أسئلة يكتبها الناس (فصحى، عامية سعودية، اختصار، وصف بدل الاسم، أخطاء إملاء)،
#   تغطي كل معلومة جزئية في نص الجواب. مصدره tools/ai/ask_bank.json، ويكتبه tools/ai/askq.py بين ASKQ:BEGIN وASKQ:END.
# - مطابقة الصيغ (pqMatch): يقارن السؤال بكل صيغة من الجهتين بوزن الندرة: كم من وزن كلمات السؤال وجد في الصيغة (cq)،
#   وكم من وزن كلمات الصيغة وجد في السؤال (cp). الكلمة التي لا تعرفها الموسوعة ولا البنك أثقل شيء، فالسؤال البعيد لا يغطى.
#   يقبل أعلى معلومة إذا كان تشابهها وتغطيتها فوق الحد وتتقدم على التي تليها (PQR)، ثم حارس الموضوع (chatOff) كما هو.
# - searchKB يضع المعلومة التي اختارتها الصيغ أولًا (hits.pq)، وkbPick يقبلها قبل قاعدته القديمة.
import os
D=os.path.dirname(os.path.abspath(__file__))
T=os.path.join(D,'..')
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80]);s=s.replace(o,n)
    open(p,'w',encoding='utf-8').write(s)

ENGINE=r'''
/* ===== 3.3 «اسأل أفق يجاوب كل معلومة»: بنك صيغ الأسئلة ومطابقتها =====
   ASKQ_RAW: سطر لكل معلومة: رقمها ثم صيغ أسئلة يكتبها الناس عنها، بينها |. مصدره tools/ai/ask_bank.json (ومعه جرد معلومات كل جواب)،
   ويكتبه tools/ai/askq.py في ملف مستقل ai/askq.txt (نحو 150 كيلوبايت مضغوطًا)، فلا يثقل الصفحة على من لا يفتح «اسأل أفق»:
   يُجلب عند فتح «اسأل أفق» (وأول سؤال ينتظره ثلاث ثوانٍ على الأكثر)، ثم تُقطّع الصيغ بـ ktoks في وقت فراغ الجهاز (pqWarm).
   ASKQ_URL يملؤه build_public.py في الموقع العام فقط مع بصمة الملف؛ وفي غيره (نسخة Claude والإنجليزية) يبقى فارغًا فيجيب البحث القديم وحده.
   وإن تعذر الجلب يجيب البحث القديم كما كان قبل 3.3. */
let ASKQ_RAW=null,ASKQ_P=null;const ASKQ_URL="";
/* الحدود: sim تشابه الصيغة (متوسط توافقي يميل للسؤال)، cq نصيب وزن كلمات السؤال الذي وجد في الصيغة،
   gap فرق الأولى عن أعلى معلومة غيرها، وhi تشابه يكفي وحده مهما كان الفرق */
/* a وزن تغطية نص الجواب نفسه في الترتيب، b مكافأة اتفاق البحث القديم مع الصيغ، k عمق قائمة الصيغ التي يُقبل منها اختيار البحث القديم */
const PQR={sim:.6,cq:.45,gap:.1,hi:.75,a:.3,b:.15,k:8};
/* كلمات صياغة السؤال لا موضوعه (المقصود، عنّا، احنا، تاخذ وتستغرق، اعرف…): وزنها صفر في الجهتين */
const PQ_LOW=new Set("صدق سمعت يقولون يقولو صحيح طيب يعني مقصود معني تعريف احنا نحن حنا اعرف نعرف يعرف عرفوا عرف وكم وما وهل وليش وكيف ووين كيف وين اين متي ليس ام مجرد كانوا اكون تقدر يقول جا لين خلال اثنا برا كله اخذ تاخذ ياخذ تستغرق يستغرق لازم زي يسمون كاين هذا بها مما ان اصير".split(" "));
const pqLow=w=>KFILL.has(w)||PQ_LOW.has(w);
/* نوع السؤال: متى، كم، وين، مين، ليش، كيف. كلمات السؤال نفسها مستبعدة من الفهرس، فيصير نوعه كلمة وهمية
   في الصيغة وفي السؤال بوزن ثابت: «متى نشوف الشهب» أقرب لصيغة «متى» عن الشهب منها لتعريف الشهاب */
const PQ_INT=[["@when",/(?:^| )(?:متي|امتي|ايمتي|متى)(?= |$)/],["@many",/(?:^| )(?:كم|بكم|وكم)(?= |$)/],["@where",/(?:^| )(?:وين|اين|فين|ووين)(?= |$)/],
  ["@who",/(?:^| )(?:مين|منو|من هو|من هي|من الذي|من اللي)(?= |$)|^من /],["@why",/(?:^| )(?:ليش|ليه|لماذا|وليش|لمَ)(?= |$)/],["@how",/(?:^| )(?:كيف|شلون|وشلون|وكيف)(?= |$)/]];
const pqInt=q=>{const n=" "+knorm(q).replace(/[^\p{L}\p{N}]+/gu," ").trim()+" ";const r=PQ_INT.find(([,x])=>x.test(n.trim()));return r?r[0]:null;};
const PQ_IW=1.2;
let PQ=null;
function pqBuild(){
  if(PQ)return PQ;if(!ASKQ_RAW)return null;kReady();
  const by=new Map();ASKQ_RAW.split("\n").forEach(l=>{const p=l.split("|");if(p.length>1)by.set(p[0],p.slice(1));});
  const df=new Map(),ents=[];
  for(const e of KB){
    const seen=new Set(),ph=[];
    for(const q of [e.t,...(by.get(e.id)||[])]){const t=[...new Set(ktoks(q))].filter(w=>!pqLow(w));if(t.length){t.forEach(w=>seen.add(w));const it=pqInt(q);if(it)t.push(it);ph.push(t);}}
    const ts=new Set(ktoks(e.k+" "+e.t+" "+e.a));ts.forEach(w=>seen.add(w));
    seen.forEach(w=>df.set(w,(df.get(w)||0)+1));
    ents.push({e,ph,ts});
  }
  const N=KB.length,idf=new Map();df.forEach((d,w)=>idf.set(w,Math.log((N+1)/(d+.5))));PQ_INT.forEach(([k])=>idf.set(k,PQ_IW));
  PQ={ents,idf,unk:Math.log((N+1)/.5),V:[...df.keys()]};
  return PQ;
}
function pqWarm(){if(PQ)return;const go=()=>{try{pqBuild();}catch(_){}};
  if(window.requestIdleCallback)requestIdleCallback(go,{timeout:4000});else setTimeout(go,60);}
function pqLoad(){
  if(ASKQ_RAW||!ASKQ_URL)return Promise.resolve();
  return ASKQ_P||(ASKQ_P=fetch(ASKQ_URL).then(r=>{if(!r.ok)throw new Error("askq "+r.status);return r.text();})
    .then(t=>{ASKQ_RAW=t;PQ=null;pqWarm();}).catch(()=>{ASKQ_P=null;}));}
const pqReady=ms=>Promise.race([pqLoad(),new Promise(r=>setTimeout(r,ms))]);
/* 3.3: الجملة التي فيها جواب السؤال. يُقطّع نص المعلومة إلى جمل (نقطة أو علامة استفهام أو تعجب بعدها مسافة، فلا تنقسم 149.6)،
   وتُعطى كل جملة مجموع ندرة كلمات السؤال التي فيها. تُبرز الأولى إن تقدمت على الثانية بوضوح، وإلا يبقى النص بلا إبراز. النص نفسه لا يتغير حرفًا */
function ansHit(a,q){
  const parts=[],re=/[.!؟?]+\s+/g;let st=0,m;while((m=re.exec(a))){parts.push(a.slice(st,m.index+m[0].length));st=m.index+m[0].length;}
  if(st<a.length)parts.push(a.slice(st));if(parts.length<2)return null;
  const qt=[...new Set(ktoks(pqRew(q)))].filter(w=>!pqLow(w));if(!qt.length)return null;
  const wt=w=>(PQ&&PQ.idf.get(w))||1;
  const has=(t,w)=>t.has(w)||kalts(w).some(x=>t.has(x))||(w.length>=3&&[...t].some(x=>x.length>=3&&(x.startsWith(w)||w.startsWith(x))));
  /* نوع السؤال يرجّح: «كم» جملة فيها رقم، و«متى» جملة فيها شهر أو سنة، و«ليش» جملة فيها سبب، ولو لم تتكرر فيها كلمات السؤال */
  const it=pqInt(q),B=1.5*Math.max(...qt.map(wt)),bon=s=>B*(it==="@many"&&/\d/.test(s)||it==="@when"&&/\d{4}|يناير|فبراير|مارس|أبريل|ابريل|مايو|يونيو|يوليو|أغسطس|اغسطس|سبتمبر|أكتوبر|اكتوبر|نوفمبر|ديسمبر|صيف|شتاء|ربيع|خريف|فجر|غروب|ليل|نهار|عام|سنه|سنة/.test(s)?1:it==="@why"&&/لأن|لان|بسبب|سببه|يعود|ولهذا|لذلك/.test(s)?1:0);
  const sc=parts.map(s=>{const t=new Set(ktoks(s));let v=0;for(const w of qt)if(has(t,w))v+=wt(w);return v+bon(s);});
  let bi=0;sc.forEach((v,i)=>{if(v>sc[bi])bi=i;});
  const s2=sc.filter((_,i)=>i!==bi).reduce((x,y)=>Math.max(x,y),0);
  return sc[bi]>0&&s2<sc[bi]*.75?{parts,bi}:null;}
function ansPara(a,q){
  const p=el("p");let r=null;try{r=ansHit(a,q);}catch(_){}
  if(!r){p.textContent=a;return p;}
  r.parts.forEach((s,i)=>{if(i!==r.bi){p.append(s);return;}const t=s.replace(/\s+$/,""),mk=document.createElement("mark");mk.className="ans-hit";mk.textContent=t;p.append(mk,s.slice(t.length));});
  return p;}
/* للاختبارات: tools/tests تقرأ ai/askq.txt وتمرره هنا لأن الصفحة المحلية لا تجلب الملف */
window.pqSetRaw=t=>{ASKQ_RAW=t;PQ=null;};
/* كل كلمة في السؤال: كلمات البنك التي تطابقها وقوة كل تطابق: هي نفسها 1، أختها في المعنى 0.85، خطأ إملائي بحرف واحد 0.85،
   وبداية كلمة (فرق حرفين على الأكثر) 0.6. ووزنها ندرتها في الموسوعة والبنك، والكلمة المجهولة كلها أثقل شيء */
/* أوصاف بدل الأسماء وكلمات إنجليزية: «الكوكب الرابع» و«بلاك هول» و«mars» تُضاف لها الكلمة التي تكتبها الموسوعة */
const PQ_REW=[[/(?:ال)?كوكب (?:ال)?اول|اقرب (?:ال)?كواكب|اقرب كوكب|\bmercury\b/,"عطارد"],[/(?:ال)?كوكب (?:ال)?ثاني|\bvenus\b/,"الزهره"],
  [/(?:ال)?كوكب (?:ال)?ثالث|كوكبنا|\bearth\b/,"الارض"],[/(?:ال)?كوكب (?:ال)?رابع|(?:ال)?كوكب (?:ال)?احمر|\bmars\b/,"المريخ"],
  [/(?:ال)?كوكب (?:ال)?خامس|اكبر (?:ال)?كواكب|اكبر كوكب|\bjupiter\b/,"المشتري"],[/(?:ال)?كوكب (?:ال)?سادس|ابو (?:ال)?حلقات|\bsaturn\b/,"زحل"],
  [/(?:ال)?كوكب (?:ال)?سابع|\buranus\b/,"اورانوس"],[/(?:ال)?كوكب (?:ال)?ثامن|ابعد (?:ال)?كواكب|ابعد كوكب|اخر كوكب|\bneptune\b/,"نبتون"],
  [/نجمنا|(?:ال)?نجم (?:اللي|الذي) (?:ندور|تدور) حوله|\bsun\b/,"الشمس"],[/تابع (?:ال)?ارض|تابعها (?:ال)?طبيعي|تابعنا|\bmoon\b/,"القمر"],
  [/مجرتنا|\bmilky way\b/,"درب التبانه"],[/بلاك ?هول|\bblack ?holes?\b/,"ثقب اسود"],[/سبيس ?ستيشن|\bspace station\b|\biss\b/,"محطه الفضاء الدوليه"],
  [/فاير ?بول|\bfireballs?\b/,"كره ناريه"],[/جي ?بي ?اس|\bgps\b/,"gps تحديد المواقع"],[/\bgalax(?:y|ies)\b/,"مجره"],[/\bplanets?\b/,"كوكب"],
  [/\bstars?\b/,"نجم"],[/\bmoons\b/,"اقمار"],[/\bcomets?\b/,"مذنب"],[/\basteroids?\b/,"كويكب"],[/\btelescopes?\b/,"تلسكوب"],[/\brockets?\b/,"صاروخ"]];
let PQ_RX=new Set();
const pqRew=q=>{const n=knorm(q);let a="";for(const [rx,w] of PQ_REW)if(rx.test(n))a+=" "+w;PQ_RX=new Set(a?ktoks(a).filter(w=>!ktoks(q).includes(w)):[]);return a?q+a:q;};
function pqTerms(q){
  q=pqRew(q);
  const P=pqBuild(),qt=[...new Set(ktoks(q).map(w=>{
    /* «لايسقط» و«مايطيح»: النفي ملتصق بالفعل */
    if(w.length>=5&&/^(?:لا|ما)/.test(w)){const r=ktoks(w.slice(2))[0];if(r&&P.idf.has(r)&&!(P.idf.get(w)<=P.idf.get(r)))return r;}
    return w;}))];
  return qt.map(w=>{
    const m=new Map(),alts=kalts(w);m.set(w,1);alts.forEach(a=>{if(a!==w&&!m.has(a))m.set(a,.85);});
    const known=alts.filter(a=>P.idf.has(a));
    if(!known.length&&w.length>=4&&!/^[a-z0-9.]+$/.test(w))for(const x of P.V)if(x.length>=4&&kd1(w,x))m.set(x,Math.max(m.get(x)||0,.85));
    for(const a of alts)if(a.length>=3&&!/^\d+$/.test(a))for(const x of P.V)
      if(x!==a&&x.length>=3&&Math.abs(x.length-a.length)<=2&&(x.startsWith(a)||a.startsWith(x)))m.set(x,Math.max(m.get(x)||0,.6));
    let wt;
    if(pqLow(w))wt=0;
    else if(known.length)wt=Math.min(...known.map(a=>P.idf.get(a)));
    else{let best=0,bi=P.unk;m.forEach((s,x)=>{if(P.idf.has(x)&&s>best){best=s;bi=P.idf.get(x);}});wt=best>=.85?bi:P.unk;}
    if(PQ_RX.has(w))wt*=.5; /* كلمة أضافها الوصف: نصف وزن حتى لا تغرق كلمات السؤال نفسه */
    return {w,m,wt};
  }).concat((()=>{const it=pqInt(q);return it?[{w:it,m:new Map([[it,1]]),wt:PQ_IW}]:[];})());
}
function pqMatch(q){
  const P=pqBuild();if(!P)return null;
  const T=pqTerms(q),tot=T.reduce((a,t)=>a+t.wt,0);
  if(!T.length||!tot)return null;
  const res=[];
  for(const {e,ph,ts} of P.ents){
    let best=null;
    for(const p of ph){
      let mq=0,iq=0;for(const t of T){let s=0;for(const x of p){const v=t.m.get(x);if(v>s)s=v;}mq+=t.wt*s;if(t.w[0]=="@")iq=t.wt*s;}
      if(!(mq-iq))continue;
      let mp=0,tp=0,ip=0,it=0;for(const x of p){const w=P.idf.get(x)||P.unk;tp+=w;if(x[0]=="@")it=w;let s=0;for(const t of T){const v=t.m.get(x);if(v>s)s=v;}mp+=w*s;if(x[0]=="@")ip=w*s;}
      const f=(a,b)=>a&&b?(1.25*a*b)/(.25*b+a):0;
      const cq=mq/tot,cp=tp?mp/tp:0,sim=f(cq,cp);
      /* sim0 بلا نوع السؤال: نوع السؤال يرتّب فقط ولا يكفي وحده لقبول جواب */
      const ti=T.some(t=>t.w[0]=="@")?PQ_IW:0,cq0=(mq-iq)/(tot-ti||1),cp0=(tp-it)?(mp-ip)/(tp-it):0,sim0=f(cq0,cp0);
      if(!best||sim>best.sim)best={sim,cq:cq0,cp:cp0,sim0};
    }
    if(best){let mt=0;for(const t of T){let s=0;for(const [x,v] of t.m)if(v>s&&ts.has(x))s=v;mt+=t.wt*s;}
      res.push({e,...best,tc:mt/tot});}
  }
  res.sort((a,b)=>b.sim-a.sim);
  return res.length?{top:res.slice(0,8)}:null;
}
/* القرار: يرتّب أعلى الصيغ (بعد حارس الموضوع) بالتشابه مع تغطية نص الجواب ومكافأة اتفاق البحث القديم،
   ويقبل الأولى إن تجاوزت الحدود. وإن لم يقبل، لا يُقبل اختيار البحث القديم إلا إن كان بين أعلى k في الصيغ */
/* حارس السؤال: كلمة من موضوع غير الفلك (طب، طبخ، حيوانات، طقس، دراسة…) ليست في نص الجواب،
   أو صفة يسأل عنها السؤال (القطر، الحرارة، الوفاة، المساحة) لا يذكرها نص الجواب: الجواب لا يجيب السؤال */
const PQ_OFFD=new Set("انسان بشر طب طبي طبيب دكتور مستشفى علاج دواء مرض مرضى سكري اعراض صداع اكل اكله طبخ كبسه دجاج رز وصفه مطعم اسد حيوان حيوانات قطه سلحفاه سمك بحر بركان زلزال سحاب سحابه مطر قزح جبل سكان اذاكر مذاكره اختبار امتحان واجب كوره مباراه نادي".split(" "));
const PQ_ATTR=[[/^(?:قطر|قطره|قطرها)$/,["قطر"]],[/^(?:حراره|حرارته|حرارتها|حر)$/,["حرار","°","درجه"]],
  [/^(?:مات|توفي|وفاه|وفاته)$/,["توفي","مات","وفا","رحل"]],[/^(?:مساحه|مساحته|مساحتها)$/,["مساح"]],[/^(?:حجم|حجمه|حجمها)$/,["حجم","قطر","ضعف","مره","مرات","كيلومتر","كم "]]];
function pqBlocked(q,e){
  const t=knorm(e.k+" "+e.t+" "+e.a),tw=new Set(t.split(/[^\p{L}\p{N}°]+/u).map(w=>w.replace(/^(?:وال|بال|فال|كال|لل|ال|و|ب|ل)(?=..)/,"")));
  for(const r of knorm(q).split(/[^\p{L}\p{N}°]+/u)){const w=r.replace(/^(?:وال|بال|فال|كال|لل|ال|و|ب|ل)(?=..)/,"");if(!w)continue;
    if(PQ_OFFD.has(w)&&!tw.has(w)&&!t.includes(w))return true;
    for(const [rx,st] of PQ_ATTR)if(rx.test(w)&&!st.some(x=>t.includes(x)))return true;}
  return false;}
function pqDecide(pq,hits,old,ents,q){
  if(!pq)return old&&pqBlocked(q,old.e)?{veto:true}:{};
  const oh=hits.slice(0,3).map(h=>h.e);
  const c=pq.top.filter(x=>!chatOff(x.e,ents)).map(x=>({...x,z:x.sim+PQR.a*x.tc+(old&&old.e===x.e?PQR.b:(oh.includes(x.e)?PQR.b/2:0))}));
  c.sort((a,b)=>b.z-a.z);
  const t=c[0];
  if(t&&t.sim0>=PQR.sim&&t.cq>=PQR.cq&&(t.z-(c[1]?c[1].z:0)>=PQR.gap||t.sim0>=PQR.hi))return pqBlocked(q,t.e)?{veto:true}:{pick:t};
  if(old&&(!pq.top.slice(0,PQR.k).some(x=>x.e===old.e)||pqBlocked(q,old.e)))return {veto:true};
  return {};
}
'''

import json
SYN=json.load(open(os.path.join(T,'ai','ask_syn.json'),encoding='utf-8'))
edit('src/ai-horizon.html',[
 ('const stripCites = t => String(t).replace(',
  ENGINE.strip('\n')+'\nconst stripCites = t => String(t).replace('),
 # searchKB: الصيغ تضع معلومتها أولًا
 ('  const res=out.sort((a,b)=>b.rank-a.rank||b.score-a.score);\n  res.ents=chatEnts(q);\n  return res;\n}',
  '  const res=out.sort((a,b)=>b.rank-a.rank||b.score-a.score);\n  res.ents=chatEnts(q);\n'
  '  /* 3.3: مطابقة بنك الصيغ. إن اختارت معلومة بثقة تصير أولى النتائج */\n'
  '  if(window.PQ_OFF)return res;\n'
  '  try{const pq=pqMatch(q),d=pqDecide(pq,res,kbPick0(res),res.ents,q);res.pq=pq;\n'
  '    if(d.pick){let i=res.findIndex(h=>h.e===d.pick.e),h;\n'
  '      if(i<0)h={e:d.pick.e,score:2,rank:0,cov:d.pick.cq,str:1,wk:0};else h=res.splice(i,1)[0];\n'
  '      h.pq=d.pick;res.unshift(h);}\n'
  '    else if(d.veto)res.pqVeto=1;}catch(_){}\n'
  '  return res;\n}'),
 # توحيد حروف أكثر: ٱ وک وی الفارسيتان، والأرقام العربية الهندية والفارسية
 ('.replace(/ؤ/g,"و").replace(/ئ/g,"ي");}\nconst KSTOP',
  '.replace(/ؤ/g,"و").replace(/ئ/g,"ي").replace(/ٱ/g,"ا").replace(/ک/g,"ك").replace(/ی/g,"ي").replace(/[٠-٩]/g,d=>d.charCodeAt(0)-1632).replace(/[۰-۹]/g,d=>d.charCodeAt(0)-1776);}\nconst KSTOP'),
 ('function kbPick(hits){const h=hits[0];return h&&',
  'function kbPick(hits){const h=hits[0];if(h&&h.pq)return h;if(hits.pqVeto)return null;return kbPick0(hits);}\n'
  '/* قاعدة البحث القديمة كما هي */\nfunction kbPick0(hits){const h=hits[0];return h&&'),
 # واجهة الجواب: لا تحفّظ إن اختارت الصيغ بثقة، وتُبرز الجملة التي فيها جواب السؤال
 ('    else if(kbNear(hits))bubble.append(el("p","lead near",',
  '    else if(pick.pq?pick.pq.sim0<.7:kbNear(hits))bubble.append(el("p","lead near",'),
 ('    bubble.append(h,el("p",null,e.a),metaFor(e));',
  '    bubble.append(h,ansPara(e.a,q),metaFor(e));'),
 ('.msg .lead.near{color:#ffd796}',
  '.msg .lead.near{color:#ffd796}\n/* 3.3: الجملة التي فيها جواب السؤال داخل نص المعلومة */\n'
  '.msg mark.ans-hit{background:rgba(255,215,150,.15);color:inherit;border-radius:4px;padding:1px 3px;box-shadow:inset 0 -1.5px 0 rgba(255,215,150,.55);-webkit-box-decoration-break:clone;box-decoration-break:clone}'),
 # بنك الصيغ يُجلب عند فتح «اسأل أفق»، وكل سؤال ينتظره ثلاث ثوانٍ على الأكثر
 ('function openDrawer(q){askCount("open");','function openDrawer(q){askCount("open");pqLoad();'),
 ('  const bubble=addMsg("bot thinking");bubble.textContent="يبحث في الموسوعة";\n  setBusy(true);\n',
  '  const bubble=addMsg("bot thinking");bubble.textContent="يبحث في الموسوعة";\n  setBusy(true);\n  await pqReady(3000);\n'),
 # مرادفات عامية وأخطاء إملاء جديدة من البنك (tools/ai/ask_syn.json)
 ('const KSYN_G=[\n','const KSYN_G=[\n // 3.3: من بنك الصيغ\n'+''.join(' "%s",\n'%g for g in SYN)),
])
print('patch168 ok')
