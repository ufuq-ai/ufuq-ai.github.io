# الإصدار 1.9 «وضع المزح» (طلب خالد: «سو التسعه كلهم»):
#  1) أنواع التعليقات بعلامات، 2) «أغرب من النكتة»، 3) «قارن بحياتك»، 4) أفق نفسه يمزح (اعتذار «اسأل أفق» وردود الاختبار)،
#  5) زر الطبل 🥁 (صوت مصنوع بالكود)، 6) نكتة اليوم في الرئيسية، 7) مشاركة النكتة صورةً، 8) زر 😂 يُعدّ بلا بيانات شخصية،
#  9) نكت جديدة كل أسبوع (في مهمة الجمعة، لا هنا).
#  الوضع مطفي من البداية ويشغّله الزائر (ufuq-set.fun). التعليقات من tools/research/notes/fun_1_9.json (النص والمصدر والدليل).
#  لا يمس نص أي معلومة أو مصدرها، ولا يدخل بحث «اسأل أفق».
import os, json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes','fun_1_9.json')
s=open(P,encoding='utf-8').read()
notes=json.load(open(N,encoding='utf-8'))
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
J=lambda v:json.dumps(v,ensure_ascii=False)

# ---------- البيانات ----------
fun={}
for c in notes['comments']:
    f={"t":c['type'],"x":c['text']}
    if 'source' in c:f["s"]=[c['source']['url'],c['source']['name']]
    fun.setdefault(c['id'],[]).append(f)
FUN_JS='const FUN={\n'+',\n'.join(' '+J(k)+':'+J(v) for k,v in fun.items())+'};\n'
U=notes['ufuq']

# ---------- التنسيق ----------
CSS='''
/* ===== وضع المزح (1.9): تعليقات خفيفة في فقاعة بحدود ذهبية منقطة، لا تظهر إلا إذا شغّلها الزائر ===== */
/* لون الشارة: الوردي الفاتح يضعف على البنفسجي الفاتح (4.2)، فله درجة أغمق في الوضع الفاتح (5.2 فأكثر) */
:root{--fun-ink:#b0177f}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--fun-ink:#ff74c8}}
:root[data-theme="dark"],:root.red-mode{--fun-ink:#ff74c8}
.fun-x{display:none!important}
html.fun-on .fun-x{display:block!important}
html.fun-on .card.fun-x{display:flex!important}
html.fun-on .fun-list.fun-x{display:flex!important}
html.fun-on .fun-offx{display:none!important}
.fun-list{display:flex;flex-direction:column;gap:10px}
.fun{background:var(--surface-2);color:var(--fg);border:1.5px dashed var(--gold);border-radius:16px;border-end-start-radius:4px;padding:10px 14px 8px}
.fun-tag{display:inline-block;font-family:var(--f-display);font-weight:700;font-size:.82rem;line-height:1.8;color:var(--fun-ink)}
.fun-text{margin-top:2px;line-height:1.85}
.fun[data-t="glitch"] .fun-text,.fun-day[data-t="glitch"] .fun-day-text{text-shadow:1px 0 rgba(255,40,140,.38),-1px 0 rgba(0,190,255,.38)}
.fun-src{margin-top:4px;font-size:.8rem;color:var(--muted)}
.fun-acts{display:flex;align-items:center;gap:8px;margin-top:6px}
.fun-b{display:inline-grid;place-items:center;min-width:44px;min-height:44px;padding:0 10px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--fg);font-size:1.15rem;line-height:1;cursor:pointer;transition:border-color .2s}
.fun-b:hover{border-color:var(--gold)}
.fun-b[aria-pressed="true"]{border-color:var(--hot);box-shadow:0 0 0 2px var(--hot) inset}
.fun-b.hit{animation:fun-hit .45s ease}
@keyframes fun-hit{30%{transform:scale(1.25) rotate(-8deg)}60%{transform:scale(.95)}}
.fun-acts .share-btn{min-height:44px;color:var(--muted)}
.fun .fun-wink>summary{cursor:pointer;list-style:none;min-height:44px;display:flex;flex-direction:row;align-items:center;flex-wrap:wrap;gap:2px 8px;padding:0;font-weight:400}
.fun-wink>summary::-webkit-details-marker{display:none}
.fun-wink>summary small{color:var(--muted);font-size:.8rem}
.fun-wink[open]>summary small{display:none}
.fun-say{color:var(--fun-ink);font-weight:600;margin-top:4px}
.explain .fun-say{font-size:.92rem}
.card.fun-day{border:1.5px dashed var(--gold)}
.fun-day-text{font-family:var(--f-display);font-weight:600;font-size:1.22rem;line-height:1.75}
.fun-about{align-self:flex-start;text-align:start}
.fun-teaser{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 16px;border:1.5px dashed var(--gold);border-radius:16px;padding:12px 16px;background:var(--surface)}
.fun-teaser p{flex:1 1 240px;color:var(--muted);font-size:.95rem;line-height:1.8}
.fun-teaser b{color:var(--fg)}
/* داخل «اسأل أفق» (خلفية سماء داكنة دائمًا) */
.msg .fun{background:rgba(255,215,150,.07);border-color:rgba(255,215,150,.55);color:var(--sky-fg)}
.msg .fun-tag,.msg .fun-say{color:#ffb3df}
.msg .fun-src,.msg .fun-wink>summary small{color:var(--sky-muted)}
.msg .fun-b{background:transparent;border-color:var(--sky-line);color:var(--sky-fg)}
.msg .fun-acts .share-btn{color:var(--sky-muted)}
@media (prefers-reduced-motion:reduce){.fun-b.hit{animation:none}}
'''
rep('''@media (prefers-reduced-motion:reduce){.rw-new,.rw-log li{animation:none}}
</style>''','''@media (prefers-reduced-motion:reduce){.rw-new,.rw-log li{animation:none}}'''+CSS+'''</style>''')

# يُطبَّق قبل رسم الصفحة، مثل المظهر
rep('''if(u.red)r.classList.add("red-mode");''','''if(u.red)r.classList.add("red-mode");if(u.fun)r.classList.add("fun-on");''')

# ---------- الإعدادات: «وضع المزح» ----------
rep('''<button type="button" data-v="deep">متعمق</button></div></div>
    </section>''','''<button type="button" data-v="deep">متعمق</button></div></div>
      <div class="set-row"><div><b id="set-fun-l">وضع المزح 😄</b><small>تعليقات خفيفة على المعلومات، ولا تمس دقتها.</small></div><button class="sw" id="set-fun" type="button" role="switch" aria-checked="false" aria-labelledby="set-fun-l"></button></div>
    </section>''')
rep('''  H.classList.toggle("red-mode",!!setGet().red);}''','''  H.classList.toggle("red-mode",!!setGet().red);H.classList.toggle("fun-on",!!setGet().fun);}''')
rep('''  setRed.setAttribute("aria-checked",String(!!setGet().red));''','''  setRed.setAttribute("aria-checked",String(!!setGet().red));$("#set-fun").setAttribute("aria-checked",String(!!setGet().fun));''')
rep('''setRed.onclick=()=>setPut({red:!setGet().red});''','''setRed.onclick=()=>setPut({red:!setGet().red});
$("#set-fun").onclick=()=>{const on=!setGet().fun;setPut({fun:on});if(on)funModeCount();};''')

# ---------- الرئيسية: نكتة اليوم، أو دعوة لتشغيل الوضع ----------
rep('''<section class="sec" style="padding-top:0"><div class="wrap"><div class="hist" id="hist"></div></div></section>''','''<section class="sec" style="padding-top:0"><div class="wrap"><div class="card fun-day fun-x" id="fun-day"></div><div class="fun-teaser fun-offx" id="fun-teaser"></div></div></section>
  <section class="sec" style="padding-top:0"><div class="wrap"><div class="hist" id="hist"></div></div></section>''')
rep('''  weekEvent();
  spaceDay();''','''  weekEvent();
  spaceDay();
  funHome();''')

# ---------- التعليقات تحت المعلومة: نتائج البحث، وصفحات المواضيع، وجواب «اسأل أفق» ----------
rep('''    const ans=el("div","ans");ans.append(el("p",null,e.a),metaFor(e));
    if(e.c!=="glossary"){const l=el("button","link-btn","افتح القسم ←");''','''    const ans=el("div","ans");ans.append(el("p",null,e.a),metaFor(e));
    {const fx=funFor(e);if(fx)ans.append(fx);}
    if(e.c!=="glossary"){const l=el("button","link-btn","افتح القسم ←");''')
rep('''    const ans=el("div","ans");ans.append(el("p",null,e.a),metaFor(e));
    const acts=el("div","acts");''','''    const ans=el("div","ans");ans.append(el("p",null,e.a),metaFor(e));
    {const fx=funFor(e);if(fx)ans.append(fx);}
    const acts=el("div","acts");''')
rep('''    bubble.append(h,el("p",null,e.a),metaFor(e));''','''    bubble.append(h,el("p",null,e.a),metaFor(e));
    {const fx=funFor(e);if(fx)bubble.append(fx);}''')
# أفق يمزح حين يعتذر، ثم يقول اعتذاره المعتاد كما هو
rep('''    if(!sg.length)bubble.append(el("p",null,"لم أجد هذا في الموسوعة بعد. جرّب كلمات أخرى، أو تصفّح المواضيع والقاموس."));''','''    bubble.append(el("p","fun-x fun-say",funPick(FUN_NO)));
    if(!sg.length)bubble.append(el("p",null,"لم أجد هذا في الموسوعة بعد. جرّب كلمات أخرى، أو تصفّح المواضيع والقاموس."));''')
# وفي الاختبار: تعليق بعد كل إجابة
rep('''const ex=el("div","explain");ex.append(el("b",ok?"ok":"bad",ok?"إجابة صحيحة!":"ليست هذه. الإجابة: "+q[1][q[2]]),el("span",null,q[3]));box.append(ex);''','''const ex=el("div","explain");ex.append(el("b",ok?"ok":"bad",ok?"إجابة صحيحة!":"ليست هذه. الإجابة: "+q[1][q[2]]),el("span",null,q[3]),el("small","fun-x fun-say",funPick(ok?FUN_QOK:FUN_QBAD)));box.append(ex);''')

# ---------- الكود ----------
JS='''/* ===== وضع المزح (1.9) =====
   تعليقات خفيفة على المعلومات، يشغّلها الزائر من الإعدادات أو من الرئيسية (ufuq-set.fun، مطفي من البداية)، ويُظهرها صنف fun-on على <html>.
   كل تعليق مبني على نص معلومته، أو له مصدر خاص (s) في «من التاريخ» و«أغرب من النكتة»، أو حسبة؛ والأدلة في tools/research/notes/fun_1_9.json.
   لا يدخل بحث «اسأل أفق»، ولا يغيّر نص أي معلومة. وزر 😂 وتشغيل الوضع يُعدّان بحدث في GoatCounter بلا أي بيانات شخصية. */
const FUN_T={sar:["😏","ساخر"],hist:["📜","من التاريخ"],weird:["🤯","أغرب من النكتة"],cmp:["📏","قارن بحياتك"],glitch:["👾","قليتش"],wink:["🎮","غمزة لمحبي «آليات القتل»"]};
'''+FUN_JS+'''const FUN_NO='''+J(U['decline'])+''',FUN_QOK='''+J(U['quiz_ok'])+''',FUN_QBAD='''+J(U['quiz_bad'])+''';
const FUN_ALL=Object.entries(FUN).flatMap(([id,a])=>a.map((f,i)=>({id,i,f})));
const funPick=a=>a[Math.floor(Math.random()*a.length)];
function funGC(path,title){try{const g=window.goatcounter;if(g&&typeof g.count==="function")g.count({path,title,event:true});}catch(_){}}
function funModeCount(){funGC("fun-on","وضع المزح: شُغّل");}
/* 🥁 «بدم تسس»: ضربتا طبل ثم صنج، كله مصنوع بالكود، ولا يعمل إلا بضغطة */
let funAC=null;
function funDrum(){
  try{const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return false;funAC=funAC||new AC();const c=funAC;if(c.state==="suspended")c.resume();
    const t0=c.currentTime+.03,out=c.createGain();out.gain.value=.8;out.connect(c.destination);
    const tom=(t,f)=>{const o=c.createOscillator(),g=c.createGain();o.type="sine";o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f*.55,t+.18);
      g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.6,t+.008);g.gain.exponentialRampToValueAtTime(.0001,t+.22);o.connect(g);g.connect(out);o.start(t);o.stop(t+.26);};
    const hiss=(t,d,hp,v)=>{const n=Math.max(1,Math.floor(c.sampleRate*d)),b=c.createBuffer(1,n,c.sampleRate),x=b.getChannelData(0);for(let k=0;k<n;k++)x[k]=Math.random()*2-1;
      const src=c.createBufferSource(),f=c.createBiquadFilter(),g=c.createGain();src.buffer=b;f.type="highpass";f.frequency.value=hp;
      g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);src.connect(f);f.connect(g);g.connect(out);src.start(t);};
    tom(t0,210);hiss(t0,.09,1800,.22);tom(t0+.17,150);hiss(t0+.17,.09,1800,.22);hiss(t0+.4,1,6500,.3);
    return true;}catch(_){return false;}}
function funLiked(){const v=store.get("ufuq-fun-likes",[]);return Array.isArray(v)?v:[];}
function funActs(id,i){
  const r=el("div","fun-acts"),k=id+"-"+i,e=KB_BY_ID[id];
  const d=el("button","fun-b","🥁");d.type="button";d.title="بدم تسس!";d.setAttribute("aria-label","طبل النكتة");
  d.onclick=()=>{funDrum();d.classList.remove("hit");void d.offsetWidth;d.classList.add("hit");};
  const l=el("button","fun-b","😂");l.type="button";l.title="أضحكتني";l.setAttribute("aria-label","أضحكتني");
  const sync=()=>l.setAttribute("aria-pressed",String(funLiked().includes(k)));sync();
  /* ضحكة واحدة لكل تعليق في كل جهاز: لا تُلغى ولا تُعدّ مرتين */
  l.onclick=()=>{const a=funLiked();if(a.includes(k)){toast("سجّلنا ضحكتك على هذه من قبل 😄");return;}
    a.push(k);store.set("ufuq-fun-likes",a);funGC("fun-"+k,"وضع المزح: ضحكة · "+cleanTxt(e?e.t:id));toast("وصلت ضحكتك 😂");sync();};
  const sh=el("button","share-btn");sh.type="button";sh.innerHTML=SHARE_SVG+"<span>شارك</span>";sh.setAttribute("aria-label","شارك النكتة صورةً");sh.onclick=()=>shareFun(id,i,sh);
  r.append(d,l,sh);return r;}
function funBubble(id,i,f){
  const [ic,lab]=FUN_T[f.t]||FUN_T.sar,b=el("aside","fun");b.dataset.t=f.t;b.setAttribute("aria-label","تعليق أفق: "+lab);
  const tag=el("span","fun-tag",ic+" "+lab),body=[el("p","fun-text",f.x)];
  if(f.s){const p=el("p","fun-src"),a=el("a","src-link",f.s[1]);a.href=f.s[0];a.target="_blank";a.rel="noopener";p.append("مصدر الحكاية: ",a);body.push(p);}
  body.push(funActs(id,i));
  if(f.t==="wink"){const w=el("details","fun-wink"),sm=el("summary");sm.append(tag,el("small",null,"اضغط لتراها"));w.append(sm,...body);b.append(w);}
  else b.append(tag,...body);
  return b;}
function funFor(e){const a=e&&FUN[e.id];if(!a)return null;const w=el("div","fun-list fun-x");a.forEach((f,i)=>w.append(funBubble(e.id,i,f)));return w;}
/* نكتة اليوم في الرئيسية (للوضع المشغّل)، ودعوة قصيرة لتشغيله (للوضع المطفي) */
function funHome(){
  const box=$("#fun-day"),tz=$("#fun-teaser");if(!box||!tz||!FUN_ALL.length)return;
  let k=Math.floor(Date.now()/864e5)%FUN_ALL.length;
  const paint=()=>{const {id,i,f}=FUN_ALL[k],e=KB_BY_ID[id],[ic,lab]=FUN_T[f.t]||FUN_T.sar;box.replaceChildren();box.dataset.t=f.t;
    const about=el("button","link-btn fun-about","عن: "+cleanTxt(e.t)+" ←");about.type="button";about.onclick=()=>{markRead(rk(e));goTo(e);};
    const nx=el("button","btn btn-soft","نكتة أخرى");nx.type="button";
    nx.onclick=()=>{let n=k;while(FUN_ALL.length>1&&n===k)n=Math.floor(Math.random()*FUN_ALL.length);k=n;paint();};
    const row=el("div","row");row.append(nx);
    box.append(el("span","kick","نكتة اليوم · "+ic+" "+lab),el("p","fun-day-text",f.x),about,funActs(id,i),row);};
  paint();
  tz.replaceChildren();
  const t=el("p");t.append(el("b",null,"😄 جديد: «وضع المزح». "),"تعليقات ساخرة وحكايات حقيقية من التاريخ على معلومات الموسوعة، دون أن تمس دقتها.");
  const go=el("button","btn btn-soft","شغّله");go.type="button";
  go.onclick=()=>{setPut({fun:true});funModeCount();toast("شُغّل «وضع المزح» 😄 تجد التعليقات تحت المعلومات، وتطفئه من الإعدادات.");};
  tz.append(t,go);}
/* مشاركة النكتة صورةً: على نمط بطاقة المعلومة، والنكتة في فقاعة ذهبية، والرابط إلى الموقع */
async function funCard(id,i){
  const e=KB_BY_ID[id],f=FUN[id][i],lab=(FUN_T[f.t]||FUN_T.sar)[1];
  const W=1080,H=1350,c=document.createElement("canvas");c.width=W;c.height=H;const x=c.getContext("2d");
  try{await Promise.race([Promise.all([document.fonts.load('700 64px Cairo'),document.fonts.load('400 42px "IBM Plex Sans Arabic"')]),new Promise(r=>setTimeout(r,800))]);}catch(_){}
  const D='Cairo,"IBM Plex Sans Arabic",Tahoma,sans-serif',B='"IBM Plex Sans Arabic",Tahoma,sans-serif',M=84,R=W-M,TW=W-2*M;
  const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,"#0b0822");g.addColorStop(.55,"#26103f");g.addColorStop(1,"#44134d");x.fillStyle=g;x.fillRect(0,0,W,H);
  const glow=x.createRadialGradient(W*.12,0,0,W*.12,0,760);glow.addColorStop(0,"rgba(255,116,200,.32)");glow.addColorStop(1,"rgba(255,116,200,0)");x.fillStyle=glow;x.fillRect(0,0,W,H);
  let a=(parseInt(String(id).replace(/\\D/g,""),10)||7)*131+i*17+5;const rnd=()=>(a=(a*16807)%2147483647)/2147483647;
  for(let n=0;n<140;n++){x.globalAlpha=rnd()*.55+.15;x.fillStyle="#fff";x.beginPath();x.arc(rnd()*W,rnd()*H,rnd()*1.7+.4,0,7);x.fill();}x.globalAlpha=1;
  x.direction="rtl";x.textAlign="right";x.textBaseline="alphabetic";
  const lg=await cardLogoImg();if(lg)x.drawImage(lg,R-92,74,92,92);
  x.fillStyle="#fff";x.font=`700 46px ${D}`;x.fillText("أفق الذكاء",R-(lg?114:0),134);
  const chip="وضع المزح · "+lab;x.font=`600 30px ${B}`;const cw=x.measureText(chip).width+48;
  x.fillStyle="rgba(255,116,200,.18)";x.beginPath();if(x.roundRect)x.roundRect(M,94,cw,56,28);else x.rect(M,94,cw,56);x.fill();
  x.fillStyle="#ffb3df";x.textAlign="center";x.fillText(chip,M+cw/2,132);x.textAlign="right";
  const txt=cleanTxt(f.x).replace(/[\\p{Extended_Pictographic}\\uFE0F\\u200D]/gu,"").replace(/\\s+/g," ").trim();
  x.font=`700 52px ${D}`;const jl=wrapLines(x,txt,TW-80,8).lines,LH=80,by=236,bh=jl.length*LH+76;
  x.setLineDash([14,10]);x.strokeStyle="#ffd796";x.lineWidth=4;x.beginPath();if(x.roundRect)x.roundRect(M,by,TW,bh,[36,36,8,36]);else x.rect(M,by,TW,bh);x.stroke();x.setLineDash([]);
  x.fillStyle="#fff3d6";let y=by+86;jl.forEach(l=>{x.fillText(l,R-40,y);y+=LH;});
  y=by+bh+84;x.fillStyle="#c4abff";x.font=`600 32px ${B}`;x.fillText("عن معلومة:",R,y);y+=62;
  x.fillStyle="#ece8ff";x.font=`700 42px ${D}`;wrapLines(x,e.t,TW,Math.max(1,Math.min(3,Math.floor((H-230-y)/62)+1))).lines.forEach(l=>{x.fillText(l,R,y);y+=62;});
  x.strokeStyle="rgba(196,171,255,.28)";x.lineWidth=2;x.beginPath();x.moveTo(M,H-176);x.lineTo(R,H-176);x.stroke();
  const src=f.s?f.s[1]:e.src;
  x.fillStyle="#d8d0ff";x.font=`500 32px ${B}`;x.fillText(src?"المصدر: "+cleanTxt(src):"من موسوعة «أفق الذكاء»",R,H-112);
  x.fillStyle="#a99fd6";x.font=`400 28px ${B}`;x.fillText("تعليق خفيف لا يغيّر المعلومة",R,H-64);
  x.direction="ltr";x.textAlign="left";x.fillStyle="#c4abff";x.font=`600 32px ${B}`;x.fillText("ufuq-ai.github.io",M,H-64);
  return c;}
async function shareFun(id,i,btn){
  if(btn.getAttribute("aria-busy")==="true")return;
  const e=KB_BY_ID[id],f=FUN[id][i],name="ufuq-fun-"+id+"-"+i+".jpg",title="وضع المزح · "+cleanTxt(e.t),text=cleanTxt(f.x)+"\\nمن «وضع المزح» في «أفق الذكاء»: "+factLink(e);
  const send=async file=>{
    if(!(navigator.canShare&&navigator.canShare({files:[file]})))return false;
    try{await navigator.share({files:[file],title,text});return true;}
    catch(err){const n=err&&err.name;if(n==="AbortError")return true;if(n==="NotAllowedError"){btn._file=file;toast("الصورة جاهزة، اضغط «شارك» مرة أخرى.");return true;}return false;}
  };
  if(btn._file){const fl=btn._file;btn._file=null;if(await send(fl))return;}
  btn.setAttribute("aria-busy","true");
  try{
    const cv=await funCard(id,i);
    const blob=await new Promise((ok,no)=>cv.toBlob(b=>b?ok(b):no(new Error("jpg")),"image/jpeg",.9));
    if(await send(new File([blob],name,{type:"image/jpeg"})))return;
    toast(await qSaveImage(cv.toDataURL("image/png"),name.replace(/jpg$/,"png"))?"حفظنا صورة النكتة في جهازك.":"تعذّر حفظ الصورة.");
  }catch(_){toast("تعذّر تجهيز الصورة. جرّب مرة أخرى.");}
  finally{btn.removeAttribute("aria-busy");}}

'''
rep('''/* ===== الإعدادات =====''',JS+'''/* ===== الإعدادات =====''')

# ---------- سطر الخصوصية ----------
rep('''وكم مرة وُجدت المفاجآت المخفية في الموقع، دون أن نحفظ نص أي سؤال.''','''وكم مرة وُجدت المفاجآت المخفية في الموقع، وكم مرة شُغّل «وضع المزح» وضُغط زر 😂 على تعليقاته، دون أن نحفظ نص أي سؤال.''')

# ---------- سجل التحديثات ورقم الإصدار ----------
rep('''const CHANGELOG=[
 {v:"1.8",''','''const CHANGELOG=[
 {v:"1.9",date:"2026-12-02",title:"وضع المزح",items:[
  "«وضع المزح» الجديد: شغّله من الإعدادات أو من الرئيسية لترى تعليقات خفيفة على المعلومات: ساخرة، وحكايات حقيقية من التاريخ، ومقارنات بحياتك، وحقائق أغرب من النكت. لكل تعليق مصدره أو حسبته، ولا يغيّر أي معلومة.",
  "ومعه نكتة اليوم في الرئيسية، وزر طبل بعد كل نكتة، ومشاركة النكتة صورةً، و«أفق» نفسه يمزح حين لا يجد جوابًا وفي الاختبار.",
  "وزر 😂 نعرف به أي التعليقات أضحكت الزوار، دون أي بيانات شخصية."]},
 {v:"1.8",''')
rep('''<small class="ver">الإصدار 1.8.2 · آخر تحديث 1 ديسمبر 2026</small>''','''<small class="ver">الإصدار 1.9 · آخر تحديث 2 ديسمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
print('patch86 ok:',sum(len(v) for v in fun.values()),'comments on',len(fun),'facts')
