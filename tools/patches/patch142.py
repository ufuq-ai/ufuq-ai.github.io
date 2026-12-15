# 2.8 «من يسمعنا؟» (15 ديسمبر 2026): بطلب خالد («4» ثم «سوها في افضل شكل»)، الفكرة الرابعة من اقتراحات Claude:
# لغز «إشارة مشفّرة» مخفي، يفكّه الزائر فتنفتح له صفحة سرية، ويصير السر الخامس في «أسرار أعمق».
# القصة حقيقية: إشارة «واو!» (تلسكوب بيغ إير، أوهايو، 15 أغسطس 1977، الرموز 6EQUJ5).
# 1) الباب: هوائي «إشارة أفق» في صفحة #signal ثلاث نقرات (ونقطته تومض بالأحمر أحيانًا تلميحًا)،
#    و6EQUJ5 أو 1420 أو «إشارة واو» في «اسأل أفق» يدل عليه.
# 2) الصفحة #wow لا تُفتح إلا بعد العثور على الباب (ufuq-wow.s = 1 وجد، 2 ضبط التردد، 3 فك الشفرة).
#    المرحلة الأولى: ضبط المستقبِل على خط الهيدروجين: 21.106 سم وسرعة الضوء (في صفحة «إشارة أفق») ← 1420.41 ميغاهرتز.
#    المرحلة الثانية: ورقة الطابعة، وأقوى خانة في 6EQUJ5 هي U = 30.
# 3) بعد الحل: دائرة حمراء و«Wow!» كما كتبها جيري إيمان، وملف الإشارة بمصادره، وزر مشاركة التحدي (بلا جواب).
# المصادر: bigear.org/6equj5.htm (معنى الرموز، 12 ثانية لكل خانة، U أعلى قيمة)، ناشونال جيوغرافيك، arXiv 2508.10657 (2025).
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

CSS_OLD='.egg-sec{font-size:.85rem;color:#ffd796;margin:0}\n'
CSS_NEW=CSS_OLD+r'''/* 2.8: إشارة «واو!» (السر الخامس) */
.sg-live .sg-wave{touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.sg-live .sg-wave b::after{content:"";position:absolute;inset:-3px;border-radius:50%;background:#ff4a3d;box-shadow:0 0 14px #ff4a3d;opacity:0;animation:sgrx 23s linear 7s infinite}
@keyframes sgrx{0%,95.4%{opacity:0}95.8%{opacity:.95}96.4%{opacity:0}97%{opacity:.95}97.6%,100%{opacity:0}}
.egg-fx-wow{background:repeating-linear-gradient(0deg,rgba(255,255,255,.05) 0 2px,transparent 2px 4px),rgba(5,8,14,.9);display:flex;align-items:center;justify-content:center;animation:wowfx 1.9s ease forwards}
.egg-fx-wow::before{content:"";position:absolute;inset:-50%;background:repeating-radial-gradient(circle at 37% 61%,rgba(255,255,255,.16) 0 1px,transparent 1px 3px);animation:wowsn .12s steps(3) infinite}
.egg-fx-wow b{position:relative;font-family:var(--f-display);font-size:1.5rem;color:#7dffb0;text-shadow:0 0 12px rgba(125,255,176,.7);letter-spacing:.02em;animation:wowfl .9s steps(2) infinite}
@keyframes wowfx{0%{opacity:0}12%{opacity:1}85%{opacity:1}100%{opacity:0}}
@keyframes wowsn{0%{transform:translate(0,0)}50%{transform:translate(-3%,2%)}100%{transform:translate(2%,-3%)}}
@keyframes wowfl{0%{opacity:1}50%{opacity:.55}}
.wow{padding-block:26px 44px;display:flex;flex-direction:column;gap:18px}
.wow-rx,.wow-paper-card,.wow-file{color:var(--sky-fg);border:1px solid var(--sky-line);border-radius:18px;padding:18px;background:radial-gradient(80% 120% at 0% 0%,rgba(125,255,176,.10),transparent 60%),radial-gradient(80% 120% at 100% 100%,rgba(140,80,255,.32),transparent 62%),var(--sky-2)}
.wow h2{font-family:var(--f-display);font-size:1.25rem;margin:0 0 6px;color:var(--sky-fg)}
.wow .muted,.wow small{color:var(--sky-muted)}
.wow-top{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.wow-st{display:flex;align-items:center;gap:8px;font-size:.92rem;margin:0}
.wow-lamp{width:12px;height:12px;border-radius:50%;background:#4a3f6b;box-shadow:inset 0 0 0 1px rgba(255,255,255,.15);flex:none}
.wow-rx.near .wow-lamp{background:#ffd796;box-shadow:0 0 10px #ffd796}
.wow-rx.lock .wow-lamp{background:#7dffb0;box-shadow:0 0 12px #7dffb0}
.wow-snd{font:inherit;font-size:.85rem;color:var(--sky-fg);background:transparent;border:1px solid var(--sky-line);border-radius:999px;padding:4px 12px;cursor:pointer}
.wow-snd[aria-pressed="true"]{border-color:#7dffb0;color:#7dffb0}
.wow-read{display:flex;align-items:baseline;justify-content:center;gap:8px;margin:14px 0 6px}
.wow-read b{font-family:ui-monospace,"SFMono-Regular",Menlo,Consolas,monospace;font-size:2.4rem;font-weight:700;letter-spacing:.04em;color:#ffd796;text-shadow:0 0 14px rgba(255,215,150,.35);font-variant-numeric:tabular-nums}
.wow-rx.lock .wow-read b{color:#7dffb0;text-shadow:0 0 16px rgba(125,255,176,.5)}
.wow-read small{font-size:.9rem}
.wow-scope{display:block;width:100%;height:7.5rem;border-radius:12px;background:#07060f;border:1px solid var(--sky-line)}
.wow-meter{display:flex;gap:4px;margin:10px 0 2px;direction:ltr}
.wow-meter i{flex:1;height:8px;border-radius:3px;background:rgba(190,170,255,.16)}
.wow-meter i.on{background:#ffd796}
.wow-rx.lock .wow-meter i.on{background:#7dffb0}
.wow-dial{direction:ltr;margin-top:12px}
.wow-dial input[type=range]{width:100%;accent-color:#ffd796;margin:4px 0 8px}
.wow-scale{display:flex;justify-content:space-between;font-size:.72rem;color:var(--sky-muted);font-family:ui-monospace,Menlo,Consolas,monospace}
.wow-btns{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:8px}
.wow-btns button{font:inherit;font-size:.95rem;font-family:ui-monospace,Menlo,Consolas,monospace;color:var(--sky-fg);background:rgba(255,255,255,.05);border:1px solid var(--sky-line);border-radius:12px;padding:10px 4px;cursor:pointer;touch-action:manipulation;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
.wow-btns button:active{background:rgba(255,215,150,.16)}
.wow-note{position:relative;margin:16px 4px 2px;padding:14px 16px 12px;background:#f6e9b8;color:#3a2f12;border-radius:4px;transform:rotate(-.8deg);box-shadow:0 6px 16px rgba(0,0,0,.35);font-size:.95rem;line-height:1.85}
.wow-note::before{content:"";position:absolute;top:-9px;left:50%;width:70px;height:18px;margin-left:-35px;background:rgba(255,255,255,.45);transform:rotate(2deg)}
.wow-note p{margin:0 0 6px}
.wow-note a{color:#5a37c9;font-weight:700}
.wow-note .wow-eq{direction:ltr;text-align:center;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.9rem;margin:6px 0}
.wow-paper{position:relative;margin:12px auto 4px;max-width:22rem;background:repeating-linear-gradient(180deg,#f7f5ee 0 2.9rem,#e6efe4 2.9rem 5.8rem);color:#2b2b2b;border-radius:6px;padding:14px 14px 16px;box-shadow:0 8px 22px rgba(0,0,0,.35)}
.wow-paper::before,.wow-paper::after{content:"";position:absolute;top:0;bottom:0;width:10px;background:radial-gradient(circle,rgba(0,0,0,.22) 3px,transparent 3.5px) 0 0/10px 1.45rem repeat-y}
.wow-paper::before{left:2px}.wow-paper::after{right:2px}
.wow-head{direction:ltr;text-align:center;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.72rem;color:#666;margin:0 0 8px}
.wow-grid{--cw:1.6rem;--chh:1.45rem;position:relative;direction:ltr;display:grid;grid-template-columns:repeat(10,var(--cw));grid-auto-rows:var(--chh);justify-content:center;font-family:ui-monospace,"SFMono-Regular",Menlo,Consolas,monospace;font-size:1.05rem;font-weight:700;margin:0 auto;width:calc(var(--cw)*10)}
.wow-grid span{text-align:center;line-height:var(--chh);opacity:0}
.wow-grid span.p{opacity:1;transition:opacity .15s}
.wow-ring{position:absolute;left:calc(var(--cw)*2 - .4rem);top:calc(var(--chh)*5 - .35rem);width:calc(var(--cw) + .8rem);height:calc(var(--chh)*6 + .7rem);overflow:visible;pointer-events:none}
.wow-ring ellipse{fill:none;stroke:#d8262b;stroke-width:2.6;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;vector-effect:non-scaling-stroke}
.wow-say{position:absolute;left:calc(var(--cw)*3 + .5rem);top:calc(var(--chh)*6.6);font-family:"Segoe Print","Bradley Hand","Comic Sans MS","Chalkboard SE",cursive;font-size:1.7rem;font-weight:700;color:#d8262b;transform:rotate(-12deg);clip-path:inset(0 100% 0 0);pointer-events:none;direction:ltr}
.wow-paper.solved .wow-ring ellipse{animation:wowring 1.1s ease-out forwards}
.wow-paper.solved .wow-say{animation:wowsay .8s ease-out 1s forwards}
.wow-paper.solved.still .wow-ring ellipse{animation:none;stroke-dashoffset:0}
.wow-paper.solved.still .wow-say{animation:none;clip-path:none}
@keyframes wowring{to{stroke-dashoffset:0}}
@keyframes wowsay{to{clip-path:inset(0 0 0 0)}}
.wow-legend{font-size:.92rem;margin:12px 0 0}
.wow-q{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}
.wow-q label{flex-basis:100%;font-weight:700}
.wow-q input{flex:1;min-width:0;font:inherit;font-size:1.1rem;padding:9px 12px;border-radius:12px;border:1px solid var(--sky-line);background:rgba(0,0,0,.25);color:var(--sky-fg);text-align:center}
.wow-q .btn{flex:none}
.wow-fb{min-height:1.6em;margin:8px 0 0;font-size:.95rem;color:#ffd796}
.wow-fb.ok{color:#7dffb0}
.wow-file .kick{color:#ffd796;font-size:.85rem}
.wow-file h2{font-size:1.45rem}
.wow-file p{margin:0 0 10px}
.wow-facts{list-style:none;padding:0;margin:6px 0 12px;display:grid;gap:8px}
.wow-facts li{display:flex;gap:12px;align-items:flex-start;background:rgba(255,255,255,.04);border:1px solid var(--sky-line);border-radius:12px;padding:10px 12px}
.wow-facts b{flex:none;min-width:4.6rem;font-family:var(--f-display);color:#ffd796;font-size:1.05rem;line-height:1.6}
.wow-facts span{flex:1;min-width:0;font-size:.95rem}
.wow-src{font-size:.82rem;color:var(--sky-muted)}
.wow-src a{color:var(--sky-accent)}
.wow-acts{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 10px}
.wow-again{font:inherit;font-size:.85rem;color:var(--sky-muted);background:none;border:0;text-decoration:underline;cursor:pointer;padding:0;align-self:flex-start}
@media (max-width:480px){.wow-rx,.wow-paper-card,.wow-file{padding:16px 14px}.wow-read b{font-size:2rem}.wow-paper{padding:12px 10px 14px}.wow-facts b{min-width:3.9rem}}
@media (prefers-reduced-motion:reduce){.sg-live .sg-wave b::after,.egg-fx-wow,.egg-fx-wow::before,.egg-fx-wow b{animation:none}.wow-paper.solved .wow-ring ellipse{animation:none;stroke-dashoffset:0}.wow-paper.solved .wow-say{animation:none;clip-path:none}.wow-grid span{opacity:1}}
'''

SEC_OLD='["bin","إشارة النجوم","في سماء الصفحة الأولى نجوم تومض برسالة: المضيء 1 والخافت 0. حوّلها رقمًا، واكتبه في «اسأل أفق»."]];'
SEC_NEW=('["bin","إشارة النجوم","في سماء الصفحة الأولى نجوم تومض برسالة: المضيء 1 والخافت 0. حوّلها رقمًا، واكتبه في «اسأل أفق»."],\n'
         ' ["wow","إشارة «واو!»","هوائي «إشارة أفق» لا يرسل فقط. انقر عليه ثلاث مرات وأنصت، ثم احسب التردد واقرأ ما تطبعه الآلة."]];')

LINE_OLD='n>=N?"✦ وجدت الأسرار الأربعة الأعمق كلها!":'
LINE_NEW='n>=N?"✦ وجدت كل أسرار أفق الأعمق!":'

VAULT_OLD=('   SEC_ALL.forEach(([k,n,h])=>{const li=el("li",f.has(k)?"":"no"),sp=el("span");sp.append(el("b",null,f.has(k)?n:"سر لم تجده بعد"),el("small",null,h));li.append(el("b",null,f.has(k)?"✦":"؟"),sp);ul.append(li);});\n'
           '   c.append(el("p","muted","القبو ليس آخر الأسرار. هذه أربعة أخرى لا تُحسب في المفاجآت السبع، ولكل واحد منها تلميح."),ul);}')
VAULT_NEW=('   SEC_ALL.forEach(([k,n,h])=>{const li=el("li",f.has(k)?"":"no"),sp=el("span");sp.append(el("b",null,f.has(k)?n:"سر لم تجده بعد"),el("small",null,h));\n'
           '     if(k==="wow"&&wowStage()>=1){const a=el("a",null,wowStage()>=3?"افتح ملف الإشارة ←":"ارجع إلى المستقبِل ←");a.href="#wow";sp.append(a);} /* 2.8 */\n'
           '     li.append(el("b",null,f.has(k)?"✦":"؟"),sp);ul.append(li);});\n'
           '   c.append(el("p","muted","القبو ليس آخر الأسرار. هذه خمسة أخرى لا تُحسب في المفاجآت السبع، ولكل واحد منها تلميح."),ul);}')

EV_OLD='bin:"سر: إشارة النجوم"}'
EV_NEW='bin:"سر: إشارة النجوم",wow:"سر: إشارة واو"}'

ROUTE_OLD='  else if(h==="vault") renderVault();\n'
ROUTE_NEW=ROUTE_OLD+'  else if(h==="wow") renderWow(); /* 2.8: الصفحة السرية، لا تُفتح إلا بعد العثور على بابها */\n'

SIG_OLD='  sgMode="";sgI=-1;sgSec=NaN;\n'
SIG_NEW=SIG_OLD+'  wowAntenna();\n'

ASK_OLD='  if(/^(?:11110110110|1974|'
ASK_NEW=('  if(/^(?:6equj5|اشاره واو|اشارات واو|اشاره الواو|wow signal|the wow signal|1420|1420 ميغاهرتز|1420 ميجاهرتز|1420 mhz)$/.test(n)){askCount("secret");wowAsk();return true;} /* 2.8 */\n'
         +ASK_OLD)

JS_OLD='/* 1) سلكسونغ: في بحث «القاموس» */\n'
JS_NEW=r'''/* ---------- 2.8: إشارة «واو!»، السر الخامس من «أسرار أعمق» ----------
   الباب: هوائي «إشارة أفق» (#signal) ثلاث نقرات، و6EQUJ5 أو 1420 في «اسأل أفق» يدل عليه (wowAsk).
   الصفحة #wow لا تُفتح إلا بعد العثور على الباب. ufuq-wow = {s, f}: s 1 وجد المستقبِل، 2 ضبط التردد، 3 فك الشفرة، وf آخر تردد.
   المرحلة الأولى: خط الهيدروجين 21.106 سم، وسرعة الضوء في صفحة «إشارة أفق»، فالتردد 1420.41 ميغاهرتز (يُقبل 1420.40 إلى 1420.42).
   المرحلة الثانية: ورقة طابعة بيغ إير، والجواب قوة أقوى خانة في 6EQUJ5: الحرف U = 30 (الأرقام حتى 9، ثم A = 10).
   الأرقام بأجزاء المئة (142041) حتى لا تخدع الكسور العشرية المقارنة. */
const WOW_F=142041,WOW_MIN=140000,WOW_MAX=144000,WOW_COL=2,WOW_SIG="6EQUJ5";
function wowGet(){const v=store.get("ufuq-wow",{});return v&&typeof v==="object"?v:{};}
function wowSet(o){store.set("ufuq-wow",Object.assign(wowGet(),o));}
function wowStage(){return +wowGet().s||0;}
EGG_FX.wow=fx=>{fx.append(el("b",null,"📡 الهوائي يلتقط شيئًا…"));};
function wowFind(){if(wowStage()<1)wowSet({s:1});eggFx("wow",1900,()=>{location.hash="wow";});}
function wowAntenna(){const lv=$("#sg-live");if(!lv)return;
  lv.addEventListener("click",e=>{if(!e.target.closest||!e.target.closest(".sg-wave"))return;if(eggTap("wow",3,1800))wowFind();});}
function wowAsk(){const s=wowStage(),b=addMsg("bot",s>=3?"تعرف هذه الإشارة جيدًا ✦ ملفها محفوظ عندك."
    :s>=1?"ما زالت الإشارة تنتظرك في المستقبِل 📡"
    :"هذا يعرفه كل من يُنصت إلى السماء… 📡\nهوائي «إشارة أفق» لا يرسل فقط. انقر عليه ثلاث مرات، وأنصت.");
  b.prepend(el("span","sec-kick","✦ جواب سري"));
  const go=el("button","btn btn-ghost",s>=3?"افتح ملف الإشارة ←":s>=1?"ارجع إلى المستقبِل ←":"إلى الهوائي ←");go.type="button";
  go.onclick=()=>{closeDrawer();location.hash=s>=1?"wow":"signal";};b.append(go);}
/* قوة الإشارة حول التردد الصحيح: تبدأ تظهر قبله بنحو 1 ميغاهرتز، فمن يمسح القرص يلمحها */
const wowStr=fi=>Math.exp(-Math.pow((fi-WOW_F)/55,2));
const wowLock=fi=>Math.abs(fi-WOW_F)<=1;
const wowTxt=fi=>(fi/100).toFixed(2);
/* ورقة الطابعة: 10 قنوات × 16 سطرًا من ضجيج ثابت (نفس الشكل لكل زائر)، والعمود الثالث فيه 6EQUJ5 */
function wowGrid(){let x=1977815;const rnd=()=>(x=(x*1103515245+12345)%2147483648)/2147483648,g=[];
  for(let r=0;r<16;r++){const row=[];for(let c=0;c<10;c++){const v=rnd();row.push(v<.44?" ":v<.87?"1":v<.97?"2":"3");}g.push(row);}
  [...WOW_SIG].forEach((ch,i)=>{g[5+i][WOW_COL]=ch;});g[4][WOW_COL]="1";g[11][WOW_COL]="1";return g;}
let wowAu=null;
function wowAudio(on){
  if(!on){if(wowAu){try{wowAu.ctx.close();}catch(_){}wowAu=null;}return true;}
  const C=window.AudioContext||window.webkitAudioContext;if(!C)return false;
  try{const ctx=new C(),n=ctx.sampleRate*2,buf=ctx.createBuffer(1,n,ctx.sampleRate),d=buf.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1;
    const src=ctx.createBufferSource();src.buffer=buf;src.loop=true;const bp=ctx.createBiquadFilter();bp.type="bandpass";bp.frequency.value=1900;bp.Q.value=.7;
    const ng=ctx.createGain(),osc=ctx.createOscillator(),tg=ctx.createGain();ng.gain.value=0;tg.gain.value=0;osc.type="sine";osc.frequency.value=740;
    src.connect(bp);bp.connect(ng);ng.connect(ctx.destination);osc.connect(tg);tg.connect(ctx.destination);src.start();osc.start();if(ctx.resume)ctx.resume();
    wowAu={ctx,ng,tg};return true;}catch(_){wowAu=null;return false;}}
function wowLevel(str,lock,t){if(!wowAu)return;const now=wowAu.ctx.currentTime,pulse=lock?.55+.45*Math.sin(t/140):1;
  wowAu.ng.gain.setTargetAtTime(.10*(1-str*.92),now,.04);wowAu.tg.gain.setTargetAtTime(.07*str*str*pulse,now,.04);}
function wowDraw(cv,fi,t){const c=cv.getContext&&cv.getContext("2d");if(!c)return;
  const dpr=Math.min(2,window.devicePixelRatio||1),W=Math.round(cv.clientWidth*dpr)||600,H=Math.round(cv.clientHeight*dpr)||120;
  if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;}
  const str=wowStr(fi),lock=wowLock(fi),m=H/2;c.clearRect(0,0,W,H);
  c.strokeStyle="rgba(190,170,255,.13)";c.lineWidth=1;for(let i=1;i<4;i++){c.beginPath();c.moveTo(0,H*i/4);c.lineTo(W,H*i/4);c.stroke();}
  const noise=(1-str*.88)*H*.36,amp=str*H*.38;
  c.strokeStyle=lock?"#7dffb0":str>.2?"#ffd796":"#a99cdb";c.lineWidth=Math.max(1.4,W/420);c.shadowColor=c.strokeStyle;c.shadowBlur=lock?8*dpr:0;c.beginPath();
  for(let x=0;x<=W;x+=2){const u=x/W,env=Math.exp(-Math.pow((u-.5)/.24,2)),y=m+(Math.random()*2-1)*noise+Math.sin(u*Math.PI*14-t*.006)*amp*env*(lock?.75+.25*Math.sin(t/140):1);if(x)c.lineTo(x,y);else c.moveTo(x,y);}
  c.stroke();c.shadowBlur=0;}
function renderWow(){
  if(wowStage()<1){history.replaceState(null,"","#home");renderHome();return;}
  setNav("");const still=eggStill();
  view.innerHTML=`<section class="page-head" style="--h:150"><div class="wrap"><span class="kick">سرّي · غرفة الاستقبال</span><h1>المستقبِل 📡</h1><p class="muted" id="wow-lead"></p></div></section><section class="wrap narrow wow" id="wow-body"></section>`;
  const body=$("#wow-body"),st=wowGet();let fi=Math.max(WOW_MIN,Math.min(WOW_MAX,Math.round(+st.f||(wowStage()>=2?WOW_F:WOW_MIN))));
  $("#wow-lead").textContent=wowStage()>=3?"التقطتَ الإشارة وفككتَ شفرتها. هنا ملفها كاملًا."
    :"التقط هوائي «إشارة أفق» شيئًا لم يكن في الحسبان: ضجيج، وفي داخله شيء آخر. اضبط المستقبِل على التردد الصحيح، ثم اقرأ ما تطبعه الآلة.";
  /* المستقبِل */
  const rx=el("div","wow-rx"),top=el("div","wow-top"),stt=el("p","wow-st"),lamp=el("span","wow-lamp"),say=el("span"),snd=el("button","wow-snd","🔈 شغّل الصوت");
  stt.setAttribute("role","status");stt.append(lamp,say);snd.type="button";snd.setAttribute("aria-pressed","false");top.append(stt,snd);
  const rd=el("div","wow-read"),num=el("b");rd.append(num,el("small",null,"ميغاهرتز (MHz)"));
  const cv=el("canvas","wow-scope");cv.setAttribute("aria-hidden","true");
  const mt=el("div","wow-meter");mt.setAttribute("aria-hidden","true");for(let i=0;i<10;i++)mt.append(el("i"));
  const dial=el("div","wow-dial"),rg=el("input"),sc=el("div","wow-scale");
  rg.type="range";rg.min=WOW_MIN/100;rg.max=WOW_MAX/100;rg.step="0.01";rg.setAttribute("aria-label","التردد بالميغاهرتز");
  sc.innerHTML="<span>1400</span><span>1410</span><span>1420</span><span>1430</span><span>1440</span>";
  const bt=el("div","wow-btns");[[-100,"−1"],[-1,"−0.01"],[1,"+0.01"],[100,"+1"]].forEach(([d,t])=>{const b=el("button",null,t);b.type="button";b.dataset.d=d;
    b.setAttribute("aria-label",(d>0?"ارفع":"اخفض")+" التردد "+(Math.abs(d)===1?"جزءًا من المئة":"ميغاهرتز واحدًا"));bt.append(b);});
  dial.append(rg,sc,bt);
  const note=el("div","wow-note");
  note.innerHTML='<p><b>ورقة ملصقة على المستقبِل:</b></p><p>«لو أرادت حضارة في مكان آخر أن نسمعها، فأين ستنادينا؟ أرجّح: على موجة الهيدروجين، أكثر العناصر في الكون. وطول هذه الموجة <b>21.106 سم</b>.</p><p class="wow-eq">التردد = سرعة الضوء ÷ طول الموجة</p><p>وسرعة الضوء تجدها في صفحة <a href="#signal">«إشارة أفق»</a>. احسبها، واضبط المستقبِل عليها.»</p>';
  rx.append(el("h2",null,"اضبط التردد"),top,rd,cv,mt,dial,note);body.append(rx);
  /* ورقة الطابعة */
  const pc=el("div","wow-paper-card");pc.hidden=wowStage()<2;
  const paper=el("div","wow-paper"),head=el("p","wow-head","BIG EAR · 1420.41 MHz · 12 s / line"),grid=el("div","wow-grid"),G=wowGrid();
  G.forEach(row=>row.forEach(ch=>grid.append(el("span",null,ch))));
  grid.insertAdjacentHTML("beforeend",'<svg class="wow-ring" viewBox="0 0 40 120" preserveAspectRatio="none" aria-hidden="true"><ellipse cx="20" cy="60" rx="18" ry="57" pathLength="1"/></svg><span class="wow-say" aria-hidden="true">Wow!</span>');
  grid.setAttribute("role","img");grid.setAttribute("aria-label","ورقة طابعة فيها 10 أعمدة من الرموز، أغلبها 1 و2 وفراغات، وفي العمود الثالث من الأعلى إلى الأسفل: 6 E Q U J 5");
  paper.append(head,grid);
  const lg=el("p","wow-legend","كل خانة قوة الإشارة في 12 ثانية. الفراغ صفر، والأرقام من 1 إلى 9 كما هي… ثم انتهت الأرقام، فأكملت الطابعة العدّ بالحروف.");
  const q=el("form","wow-q"),ql=el("label",null,"أقوى خانة في هذه الإشارة: كم قوتها؟"),qi=el("input"),qb=el("button","btn btn-accent","تحقق"),fb=el("p","wow-fb");
  qi.id="wow-ans";ql.htmlFor="wow-ans";qi.type="text";qi.inputMode="numeric";qi.autocomplete="off";qi.maxLength=12;qi.placeholder="اكتب رقمًا";qb.type="submit";fb.setAttribute("role","status");
  q.append(ql,qi,qb);pc.append(el("h2",null,"الآلة تطبع"),el("p","muted","التقط المستقبِل شيئًا، وبدأت الطابعة تكتب ما سمعه. ابحث عن الشيء الغريب."),paper,lg,q,fb);body.append(pc);
  /* ملف الإشارة */
  const file=el("div","wow-file");file.hidden=true;body.append(file);
  const cells=[...grid.querySelectorAll("span:not(.wow-say)")];
  let printed=false,printT=0;
  const print=(fast)=>{if(printed)return;printed=true;if(fast||still){cells.forEach(s=>s.classList.add("p"));return;}
    let r=0;const step=()=>{for(let c=0;c<10;c++){const s=cells[r*10+c];if(s)s.classList.add("p");}r++;if(r<16)printT=setTimeout(step,170);};step();};
  const showFile=(anim)=>{wowFile(file);file.hidden=false;if(anim)setTimeout(()=>file.scrollIntoView({behavior:still?"auto":"smooth",block:"start"}),still?0:1900);};
  const solve=(anim)=>{q.hidden=true;lg.hidden=false;paper.classList.add("solved");if(!anim)paper.classList.add("still");
    fb.className="wow-fb ok";fb.textContent="فككت الشفرة! U = 30.";showFile(anim);};
  if(wowStage()>=2)print(true);
  if(wowStage()>=3)solve(false);
  /* الضبط */
  let cat=-1,raf=0,t0=performance.now();
  const paint=()=>{const str=wowStr(fi),lock=wowLock(fi),c=lock?3:str>.45?2:str>.06?1:0;
    num.textContent=wowTxt(fi);rg.value=wowTxt(fi);rx.classList.toggle("lock",lock);rx.classList.toggle("near",!lock&&str>.06);
    const on=Math.round(str*10);mt.querySelectorAll("i").forEach((x,i)=>x.classList.toggle("on",i<on));
    if(c!==cat){cat=c;say.textContent=["لا شيء غير الضجيج.","شيء ما… تحت الضجيج.","الإشارة تقوى! اقترب أكثر.","التقطتها! إشارة ضيقة على تردد الهيدروجين."][c];}
    if(still)wowDraw(cv,fi,0);};
  const set=(v,save)=>{fi=Math.max(WOW_MIN,Math.min(WOW_MAX,Math.round(v)));paint();
    if(wowLock(fi)&&wowStage()<2){wowSet({s:2,f:fi});pc.hidden=false;print(false);setTimeout(()=>pc.scrollIntoView({behavior:still?"auto":"smooth",block:"start"}),still?0:900);}
    else if(save)wowSet({f:fi});};
  rg.oninput=()=>set(Math.round(parseFloat(rg.value)*100));rg.onchange=()=>set(fi,true);
  bt.querySelectorAll("button").forEach(b=>{let tm=0,iv=0;const d=+b.dataset.d,stop=()=>{clearTimeout(tm);clearInterval(iv);tm=iv=0;wowSet({f:fi});};
    b.addEventListener("pointerdown",e=>{if(e.button)return;e.preventDefault();set(fi+d);tm=setTimeout(()=>{iv=setInterval(()=>set(fi+d),Math.abs(d)>1?220:55);},380);});
    ["pointerup","pointerleave","pointercancel"].forEach(k=>b.addEventListener(k,()=>{if(tm||iv)stop();}));
    b.addEventListener("click",e=>{if(e.detail===0){set(fi+d,true);}});});
  snd.onclick=()=>{const on=snd.getAttribute("aria-pressed")!=="true";if(on&&!wowAudio(true)){toast("الصوت غير متاح في هذا المتصفح.");return;}if(!on)wowAudio(false);
    snd.setAttribute("aria-pressed",String(on));snd.textContent=on?"🔊 أطفئ الصوت":"🔈 شغّل الصوت";if(on)wowLevel(wowStr(fi),wowLock(fi),0);};
  paint();
  if(!still){const loop=t=>{if(!cv.isConnected)return;wowDraw(cv,fi,t-t0);wowLevel(wowStr(fi),wowLock(fi),t-t0);raf=requestAnimationFrame(loop);};raf=requestAnimationFrame(loop);}
  else wowDraw(cv,fi,0);
  stopStars=()=>{cancelAnimationFrame(raf);clearTimeout(printT);wowAudio(false);};
  /* الجواب */
  let miss=0;
  q.onsubmit=e=>{e.preventDefault();const v=knorm(qi.value).replace(/[٠-٩]/g,d=>"٠١٢٣٤٥٦٧٨٩".indexOf(d)).replace(/[\s.,،]/g,"");if(!v){qi.focus();return;}
    if(/^(?:30|ثلاثون|ثلاثين|30\.0)$/.test(v)){wowSet({s:3});secMark("wow");eggCount("wow");solve(true);return;}
    fb.className="wow-fb";miss++;
    if(v==="6equj5")fb.textContent="هذه هي الإشارة نفسها! والسؤال عن قوة أقواها: كم يساوي أكبر رمز فيها؟";
    else if(v==="u")fb.textContent="صحيح، U هو الأقوى. لكن كم يساوي U بالأرقام؟";
    else if(v==="21")fb.textContent="قريب جدًا! U هو الحرف الحادي والعشرون، لكن الحروف لم تبدأ العدّ من 1.";
    else if(["6","5","14","19","26"].includes(v))fb.textContent="هذه قوة خانة من خانات الإشارة فعلًا، لكنها ليست الأقوى.";
    else fb.textContent=miss<2?"ليست هذه. ابحث أولًا عن العمود الذي لا يشبه بقية الأعمدة."
      :miss<3?"تلميح: الطابعة كتبت الأرقام حتى 9، فصار الحرف A يعني 10."
      :"تلميح أكبر: A = 10، وB = 11، وC = 12… أكمل العدّ حتى تصل إلى أقوى حرف في العمود.";
    qi.select();};
}
function wowFile(box){if(box.dataset.done)return;box.dataset.done=1;
  const lk=(u,t)=>`<a href="${u}" target="_blank" rel="noopener noreferrer">${t}</a>`;
  box.innerHTML=`<span class="kick">✦ ملف الإشارة</span><h2>«واو!»: الإشارة التي لم تتكرر</h2>
  <p>هذه ليست إشارة من خيالنا. في ليلة 15 أغسطس 1977 كان تلسكوب «بيغ إير» الراديوي (أي «الأذن الكبيرة») التابع لجامعة ولاية أوهايو الأمريكية يُنصت إلى السماء بحثًا عن إشارات من حضارات أخرى، وطابعته تكتب ما يسمعه بهذه الشفرة نفسها. وبعد أيام كان الفلكي جيري إيمان يراجع الأوراق، فرأى ستة رموز: <bdi dir="ltr">6EQUJ5</bdi>. أحاطها بقلم أحمر، وكتب بجانبها: «Wow!»، أي «واو!».</p>
  <ul class="wow-facts">
   <li><b>30</b><span>وصلت قوتها إلى U، أي أعلى من تذبذب ضجيج السماء المعتاد بنحو 30 مرة. وهي أعلى قيمة رآها التلسكوب في تاريخه.</span></li>
   <li><b>72 ثانية</b><span>كل رمز قوة الإشارة في 12 ثانية، فالرموز الستة 72 ثانية: المدة التي يمر فيها أي جرم أمام هذا التلسكوب الثابت وهو يدور مع الأرض. فارتفعت الإشارة ثم انخفضت، كما يُنتظر من شيء في الفضاء.</span></li>
   <li><b>1420</b><span>جاءت قريبة جدًا من تردد الهيدروجين بالميغاهرتز، الذي حسبته قبل قليل، والذي توقّع العلماء أن تنادي عليه أي حضارة تريد أن تُسمع.</span></li>
   <li><b>ثم صمت</b><span>جاءت من جهة كوكبة القوس، وبحث عنها الفلكيون بعدها مرات كثيرة وبتلسكوبات أكبر، ولم تتكرر أبدًا.</span></li>
  </ul>
  <p><b>والجديد:</b> في 2025 أعاد فريق «أريسيبو واو!» فحص بيانات أوهايو القديمة، فوجدوا الإشارة أقوى مما ظُنّ، وحددوا ترددها بدقة أكبر: <bdi dir="ltr">1420.726</bdi> ميغاهرتز، ورجّحوا أنها جاءت من الفضاء لا من تشويش على الأرض. ويرون أن سحابة هيدروجين باردة قد تصنع إشارة تشبهها.</p>
  <p><b>فهل كانت من كائنات فضائية؟</b> لا دليل على ذلك. والجواب الأمين حتى اليوم: لا أحد يعرف.</p>
  <p class="wow-src">المصادر: ${lk("https://bigear.org/6equj5.htm","مرصد بيغ إير: معنى الرموز")} · ${lk("https://www.nationalgeographic.com/science/article/wow-radio-signal-aliens-mystery","ناشيونال جيوغرافيك")} · ${lk("https://arxiv.org/abs/2508.10657","دراسة 2025 (arXiv)")}</p>`;
  const acts=el("div","wow-acts"),sh=el("button","btn btn-accent","تحدَّ أصحابك");sh.type="button";
  sh.onclick=async()=>{const text="التقطتُ إشارة مخفية في «أفق الذكاء» وفككتُ شفرتها 📡 هل تستطيع أنت؟",url=SITE;
    if(navigator.share){try{await navigator.share({title:"إشارة مخفية في أفق الذكاء",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
    try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا التحدي، الصقه لأصحابك. ولا تخبرهم بالجواب 😉");}catch(_){toast("تعذّر النسخ.");}};
  acts.append(sh);
  const sg=el("a","btn btn-ghost","ورسالتنا نحن؟ ← إشارة أفق");sg.href="#signal";acts.append(sg);
  const e=KB_BY_ID.K141;if(e){const b=el("button","btn btn-ghost","هل وُجدت حياة خارج الأرض؟ ←");b.type="button";b.onclick=()=>goTo(e);acts.append(b);}
  const again=el("button","wow-again","أعد الالتقاط من البداية");again.type="button";again.onclick=()=>{wowSet({s:1,f:WOW_MIN});route();};
  box.append(acts,secLine(),again);}
'''+JS_OLD

VER_OLD='الإصدار 2.7.2 · آخر تحديث 15 ديسمبر 2026'
VER_NEW='الإصدار 2.8 · آخر تحديث 15 ديسمبر 2026'

CL_OLD=' {v:"2.7",date:"2026-12-13",title:"أسرار أعمق",items:['
CL_NEW=(' {v:"2.8",date:"2026-12-15",title:"من يسمعنا؟",items:[\n'
        '   "أفق لا يرسل فقط… في مكان ما من الموقع هوائي التقط إشارة غريبة، مكتوبة بشفرة قديمة. لن تجدها في القائمة، ولن يخبرك أحد بمكانها. ومن يفك شفرتها تنفتح له صفحة لا يراها غيره."]},\n'
        +CL_OLD)

edit('src/ai-horizon.html',[(CSS_OLD,CSS_NEW),(SEC_OLD,SEC_NEW),(LINE_OLD,LINE_NEW),(VAULT_OLD,VAULT_NEW),(EV_OLD,EV_NEW),
     (ROUTE_OLD,ROUTE_NEW),(SIG_OLD,SIG_NEW),(ASK_OLD,ASK_NEW),(JS_OLD,JS_NEW),(VER_OLD,VER_NEW),(CL_OLD,CL_NEW)])

EN_OLD='function secBin(){}\n'
EN_NEW=EN_OLD+'/* 2.8: the Wow! signal secret is Arabic too: the antenna does nothing, and #wow is not an English page */\nfunction wowAntenna(){}\nfunction wowFind(){}\nfunction wowAsk(){}\n'
edit('src/en/overrides.js',[(EN_OLD,EN_NEW)])
print('patch142 ok')
