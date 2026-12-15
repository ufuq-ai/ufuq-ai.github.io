# 2.12 «سائق على المريخ» (16 ديسمبر 2026): الترقية الرابعة بطلب خالد («روح للأشياء القديمة... وخلها نفس جمال وقوة» إشارة واو، «حبه حبه»).
# بطاقة «رسالة بسرعة الضوء» في «جرّب» صارت مهمة كاملة في #marsdrive مبنية على قصة حقيقية: أول قيادة خططها ذكاء اصطناعي على المريخ (ديسمبر 2025).
# 1) الرسالة: «مرحبًا» تسير بسرعة الضوء على مقياس لوغاريتمي، وبعد المريخ والمشتري محسوب الآن من solState.
# 2) قُدها مباشرة: قيادة بأزرار، وكل أمر يصل متأخرًا (الزمن مختصر: ثانية = دقيقتان، ويقال ذلك صراحة).
# 3) خطّط المسار: نقاط مسار لا تبعد أكثر من 100 م ولا تمر بخطر، فحص في «التوأم الرقمي»، إرسال عبر شبكة الفضاء العميق، ثم تسير المركبة وحدها.
# المصادر: JPL (30 يناير 2026، أول قيادة خططها ذكاء اصطناعي) وناسا («Speaking Percy's Language»: من 3 إلى 22 دقيقة).
# يُطبَّق بعد patch145 (2.11). الحالة في ufuq-md.
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)
CSS_OLD='.lab-cta{display:grid;'
CSS_NEW=r'''/* 2.12: مهمة «سائق على المريخ» (#marsdrive) */
.tools .md-cta{grid-column:1/-1}
.md .k90-steps{grid-template-columns:repeat(3,minmax(0,1fr))}
.md .k90-card{scroll-margin-top:72px}
.md-scale{display:block;margin-top:6px;font-size:.78rem}
.md-list{margin-top:10px}
.md-list .lrow{border-bottom-color:var(--sky-line);color:var(--sky-fg)}
.md-list .lrow b{color:#ffd796}
.md-in{animation:mdin .4s ease both}
@keyframes mdin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.md-cv{background:#8e4a2a}
.md-q{display:flex;flex-direction:column;gap:6px;margin-top:10px;min-height:2.2em}
.md-qi{position:relative;display:flex;justify-content:space-between;gap:10px;align-items:center;padding:6px 10px;border-radius:10px;border:1px solid rgba(255,215,150,.35);background:rgba(255,215,150,.06);overflow:hidden;font-size:.86rem}
.md-qi small{font-size:.74rem}
.md-qi i{position:absolute;inset-inline-start:0;bottom:0;height:3px;background:#ffd796;transition:width .1s linear}
.md-pad{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:12px}
.md-pad .btn{min-height:48px;padding-inline:6px;font-size:.86rem;touch-action:manipulation}
.md-pad .md-stop{border-color:rgba(255,138,148,.7);color:#ffb3ba}
.md-info{font-size:.86rem;color:var(--sky-muted);margin-top:8px}
.md-key{flex-wrap:wrap}
.md-final{margin:0 0 10px!important}
@media (max-width:480px){.md-pad{grid-template-columns:repeat(2,minmax(0,1fr))}}
'''+CSS_OLD
JS_OLD='function renderLab(){\n'
JS_NEW=r'''/* 2.12: مهمة «سائق على المريخ» (#marsdrive): رسالة بسرعة الضوء، ثم قيادة بتأخير حقيقي، ثم تخطيط مسار كما يفعل سائقو ناسا */
function mdGet(){const v=store.get("ufuq-md",{});return v&&typeof v==="object"?v:{};}
function mdSet(o){store.set("ufuq-md",Object.assign(mdGet(),o));}
function mdStage(){return Math.max(0,Math.min(3,+mdGet().s||0));}
/* بعد المريخ والمشتري الآن، من حسابات صفحة «المجموعة الشمسية الآن» */
function mdNow(){const s=solState(Date.now()),km=p=>s[p].earth*SOL_AU,sec=p=>s[p].earth*SOL_LT;return {mars:{km:km("mars"),s:sec("mars")},jup:{km:km("jupiter"),s:sec("jupiter")}};}
const mdN=(n,one,two,few,many)=>n===1?one:n===2?two:n>=3&&n<=10?n+" "+few:n+" "+many;
const mdSec=n=>mdN(n,"ثانية واحدة","ثانيتان","ثوانٍ","ثانية"),mdMin=n=>mdN(n,"دقيقة واحدة","دقيقتان","دقائق","دقيقة");
function mdDur(s){if(s<10)return s.toFixed(1).replace(/\.0$/,"")+" ثانية";if(s<60)return mdSec(Math.round(s));let m=Math.floor(s/60),r=Math.round(s%60);if(r===60){m++;r=0;}return mdMin(m)+(r?" و"+mdSec(r):"");}
const mdPt=n=>mdN(n,"نقطة واحدة","نقطتان","نقاط","نقطة"),mdSeg=n=>mdN(n,"قطعة واحدة","قطعتان","قطع","قطعة"),mdM=n=>{const r=n%100;return n+(r>=3&&r<=10?" أمتار":r>=11?" مترًا":" متر");};
const mdMkm=km=>Math.round(km/1e6).toLocaleString("en-US");
/* ريشة المريخ: أرض حمراء وحصى، ثابتة لكل خريطة */
function mdGround(g,w,h,seed){
  const bg=g.createLinearGradient(0,0,w,h);bg.addColorStop(0,"#b8673c");bg.addColorStop(1,"#8e4a2a");g.fillStyle=bg;g.fillRect(0,0,w,h);
  const R=mulberry32(seed);for(let i=0;i<w*h/90;i++){g.fillStyle=R()<.5?"rgba(60,25,12,.18)":"rgba(255,210,170,.10)";const r=.6+R()*1.6;g.fillRect(R()*w,R()*h,r,r);}
  for(let i=0;i<6;i++){const x=R()*w,y=R()*h,r=20+R()*50,gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,"rgba(70,30,15,.18)");gr.addColorStop(1,"rgba(0,0,0,0)");g.fillStyle=gr;g.beginPath();g.arc(x,y,r,0,7);g.fill();}
}
function mdRock(g,x,y,r){const gr=g.createRadialGradient(x-r*.35,y-r*.35,r*.1,x,y,r);gr.addColorStop(0,"#7a4a32");gr.addColorStop(1,"#3b2016");g.fillStyle=gr;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle="rgba(0,0,0,.25)";g.beginPath();g.ellipse(x+r*.3,y+r*.55,r*.9,r*.35,0,0,7);g.fill();}
function mdSand(g,x,y,r){g.save();g.beginPath();g.arc(x,y,r,0,7);g.clip();g.fillStyle="rgba(238,190,120,.35)";g.fillRect(x-r,y-r,2*r,2*r);g.strokeStyle="rgba(120,62,30,.55)";g.lineWidth=1.3;
  for(let k=-r;k<r;k+=5){g.beginPath();for(let t=-r;t<=r;t+=4){const yy=y+k+Math.sin((t+k)/5)*1.6;t===-r?g.moveTo(x+t,yy):g.lineTo(x+t,yy);}g.stroke();}g.restore();}
function mdRover(g,x,y,a,s){s=s||1;g.save();g.translate(x,y);g.rotate(a);g.fillStyle="rgba(0,0,0,.3)";g.fillRect(-7*s,-5*s,16*s,12*s);
  g.fillStyle="#e9eef5";g.fillRect(-6*s,-4.5*s,12*s,9*s);g.fillStyle="#2a2f3a";[-5,0,5].forEach(dx=>{g.fillRect((dx-1.5)*s,-6.5*s,3*s,2*s);g.fillRect((dx-1.5)*s,4.5*s,3*s,2*s);});
  g.fillStyle="#4fd8ff";g.fillRect(4*s,-1.5*s,3*s,3*s);g.restore();}
function mdFlag(g,x,y){g.strokeStyle="#fff";g.lineWidth=1.5;g.beginPath();g.moveTo(x,y+8);g.lineTo(x,y-10);g.stroke();g.fillStyle="#7dffb0";g.beginPath();g.moveTo(x,y-10);g.lineTo(x+11,y-6);g.lineTo(x,y-2);g.fill();
  g.strokeStyle="rgba(125,255,176,.6)";g.setLineDash([3,3]);g.beginPath();g.arc(x,y,12,0,7);g.stroke();g.setLineDash([]);}
function renderMD(){
  setNav("tools");const still=eggStill();
  const N=mdNow(),M=N.mars.s/60;
  view.innerHTML=`<section class="page-head" style="--h:18"><div class="wrap"><div class="crumb"><a href="#tools">جرّب</a> / سائق على المريخ</div><span class="kick">مهمة حقيقية · من مختبر الدفع النفاث (JPL)</span><h1>سائق على المريخ</h1><p class="muted">لو أرسلت الآن «مرحبًا» إلى المريخ، لوصلت بعد ${mdDur(N.mars.s)}. فكيف تقود مركبة على كوكب تصله أوامرك متأخرة؟ جرّب بنفسك، ثم خطّط كما يخطط سائقو ناسا.</p></div></section><section class="wrap narrow k90 md" id="md"></section>`;
  const box=$("#md"),S=()=>mdStage();let timers=[],stops=[];
  const clearAll=()=>{timers.forEach(clearTimeout);timers=[];stops.forEach(f=>f());stops=[];};
  stopStars=clearAll;
  const steps=el("ol","k90-steps");["الرسالة","قُدها مباشرة","خطّط المسار"].forEach(x=>steps.append(el("li",null,x)));
  const stageBox=el("div");box.append(steps,stageBox);
  const later=(f,ms)=>timers.push(setTimeout(f,ms));
  function paintSteps(){const s=S();steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});}
  function go(s){mdSet({s});paintSteps();clearAll();draw();
    if(s>0)later(()=>{const h=stageBox.firstElementChild;if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60);}
  function draw(){stageBox.innerHTML="";[stageMsg,stageLive,stagePlan,stageWin][S()]();}
  const row=(...b)=>{const r=el("div","k90-row");r.append(...b);return r;};
  const btn=(t,cls,f)=>{const b=el("button","btn "+(cls||"btn-ghost"),t);b.type="button";b.onclick=f;return b;};
  function fitWatch(cv,hf,paint){let F=null;const get=()=>F||(F=k90Fit(cv,hf(k90W(cv))));const ro=new ResizeObserver(()=>{if(F&&Math.abs(F.w-k90W(cv))>2){F=null;paint();}});ro.observe(cv.parentElement);stops.push(()=>ro.disconnect());return get;}
  /* المرحلة 1: رسالة بسرعة الضوء */
  function stageMsg(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 1: الرسالة"),el("p",null,"الضوء وموجات الراديو أسرع شيء في الكون: نحو 300,000 كيلومتر في الثانية. أرسل «مرحبًا» من الأرض، وتابعها وهي تمر بالأجرام واحدًا بعد الآخر."));
    const stops2=[["القمر",1.3],["الشمس",500],["المريخ الآن",N.mars.s],["المشتري الآن",N.jup.s],["فوييجر 1",86400],["أقرب نجم",4.24*365.25*86400]].sort((a,b)=>a[1]-b[1]);
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label","رحلة الرسالة من الأرض إلى الأجرام، على مقياس يكبر عشر مرات كل خطوة");
    const list=el("div","md-list"),say=el("p","k90-say");say.setAttribute("role","status");
    const send=btn("أرسل «مرحبًا»","btn-accent",()=>{send.disabled=true;run();});
    c.append(cv,el("small","muted md-scale","المسافات هنا على مقياس يتضاعف عشر مرات كل خطوة، وإلا ما اتسعت الشاشة."),row(send),list,say);stageBox.append(c);
    const lg=s=>Math.log10(s+.1),L0=lg(.5),L1=lg(stops2[stops2.length-1][1]*1.6);
    let p=-1;
    const F=fitWatch(cv,()=>170,paint);paint();
    function paint(){const {g,w,h}=F();g.fillStyle="#07060f";g.fillRect(0,0,w,h);
      const X=s=>18+(w-36)*(lg(s)-L0)/(L1-L0),y=h*.5;
      g.strokeStyle="rgba(200,190,255,.25)";g.lineWidth=1;g.beginPath();g.moveTo(18,y);g.lineTo(w-18,y);g.stroke();
      const eg=g.createRadialGradient(18,y,0,18,y,10);eg.addColorStop(0,"#9fe8ff");eg.addColorStop(1,"#1d5bd8");g.fillStyle=eg;g.beginPath();g.arc(18,y,8,0,7);g.fill();
      g.textAlign="center";
      stops2.forEach(([n,s],i)=>{const x=X(s),hit=p>=lg(s);g.fillStyle=hit?"#ffd796":"rgba(220,210,255,.55)";g.beginPath();g.arc(x,y,hit?4.5:3,0,7);g.fill();
        g.font="11px system-ui,sans-serif";g.fillText(n,x,y+[-16,26,-34,44][i%4]);if(i%4>1){g.strokeStyle="rgba(200,190,255,.2)";g.beginPath();g.moveTo(x,y+(i%4===2?-28:32));g.lineTo(x,y+(i%4===2?-6:6));g.stroke();}});
      if(p>L0){const x=Math.min(w-18,X(Math.pow(10,p)));const gr=g.createLinearGradient(x-40,0,x,0);gr.addColorStop(0,"rgba(255,215,150,0)");gr.addColorStop(1,"rgba(255,235,190,.9)");g.strokeStyle=gr;g.lineWidth=3;g.beginPath();g.moveTo(Math.max(18,x-40),y);g.lineTo(x,y);g.stroke();g.fillStyle="#fff";g.beginPath();g.arc(x,y,3.5,0,7);g.fill();}}
    function run(){const T=still?1:6500,t0=performance.now();let shown=0,raf=0;
      const fr=now=>{const k=Math.min(1,(now-t0)/T);p=L0+(L1-L0)*k;paint();
        while(shown<stops2.length&&p>=lg(stops2[shown][1])){const [n,s]=stops2[shown];const r=el("div","lrow md-in");r.append(el("span",null,n),el("b",null,s>=365*86400?"4.24 سنة":s>=86000?"نحو يوم كامل":mdDur(s)));list.append(r);shown++;}
        if(k<1){raf=requestAnimationFrame(fr);return;}done();};
      raf=requestAnimationFrame(fr);stops.push(()=>cancelAnimationFrame(raf));}
    function done(){say.className="k90-say hit";say.textContent=`المريخ الآن على بعد نحو ${mdMkm(N.mars.km)} مليون كيلومتر. فأي أمر ترسله يصل بعد ${mdDur(N.mars.s)}، وصورة الرد لا تعود قبل ${mdDur(2*N.mars.s)}.`;
      c.append(el("p",null,"والآن تخيّل أنك تقود مركبة هناك، وفي طريقها صخرة. هل تستطيع أن تضغط «قف» في الوقت المناسب؟"),row(btn("التالي: قُدها مباشرة ←","btn-accent",()=>go(1))));}
  }
  /* المرحلة 2: قيادة مباشرة بتأخير */
  function stageLive(){
    const c=el("div","k90-card"),dly=Math.max(2,Math.min(11,Math.round(M/2)));
    c.append(el("h2",null,"المرحلة 2: قُدها مباشرة"),el("p",null,`أوصل المركبة إلى الصخرة التي يريد العلماء فحصها (العلم الأخضر). لكن كل أمر تضغطه يصل بعد ${mdDur(N.mars.s)}، فاختصرنا الزمن: كل ثانية هنا تمثل دقيقتين، فأمرك يصل بعد ${mdSec(dly)}.`));
    const cv=el("canvas","k90-cv md-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label","خريطة من أعلى: المركبة في الأسفل، وصخور في الطريق، والعلم الأخضر في الأعلى");
    const pad=el("div","md-pad"),q=el("div","md-q"),say=el("p","k90-say");say.setAttribute("role","status");
    const B=[["left","↰ انعطف يسارًا"],["fwd","▲ تقدّم"],["right","انعطف يمينًا ↱"],["stop","■ قف"]];
    B.forEach(([k,t])=>pad.append(btn(t,"btn-ghost md-"+k,()=>cmd(k))));
    c.append(cv,q,pad,say);stageBox.append(c);
    const W=100,H=125,rocks=[[50,74,8],[31,54,7],[69,50,7.5],[45,33,5.5],[63,22,6],[22,26,6.5],[80,82,6],[18,88,6.5]],goal=[50,10];
    let rv={x:50,y:116,a:-Math.PI/2,v:0},pend=[],t=0,end=0,sent=0,raf=0,last=0;
    const F=fitWatch(cv,w=>Math.round(Math.min(440,w*1.25)),paint);
    function paint(){const {g,w,h}=F(),sx=w/W,sy=h/H;mdGround(g,w,h,77);
      rocks.forEach(([x,y,r])=>mdRock(g,x*sx,y*sy,r*sx));mdFlag(g,goal[0]*sx,goal[1]*sy);mdRover(g,rv.x*sx,rv.y*sy,rv.a,Math.max(1,sx*.9));}
    function paintQ(){q.innerHTML="";if(!pend.length){q.append(el("small","muted",sent?"لا أوامر في الطريق الآن.":"لم ترسل أي أمر بعد."));return;}
      pend.forEach(p=>{const d=el("div","md-qi"),bar=el("i");bar.style.width=Math.min(100,100*(t-p.t0)/dly)+"%";d.append(el("span",null,B.find(b=>b[0]===p.k)[1]),el("small",null,"في الطريق إلى المريخ"),bar);q.append(d);});}
    function cmd(k){if(end)return;sent++;pend.push({k,t0:t,at:t+dly});paintQ();if(!raf){last=performance.now();raf=requestAnimationFrame(loop);}}
    function loop(now){const dt=Math.min(.1,(now-last)/1000);last=now;t+=dt;
      pend=pend.filter(p=>{if(t<p.at)return true;if(p.k==="fwd")rv.v=7;else if(p.k==="stop")rv.v=0;else rv.a+=(p.k==="left"?-1:1)*Math.PI/6;return false;});
      rv.x+=Math.cos(rv.a)*rv.v*dt;rv.y+=Math.sin(rv.a)*rv.v*dt;
      const hit=rocks.find(([x,y,r])=>Math.hypot(rv.x-x,rv.y-y)<r+2.5);
      if(hit)finish("crash");else if(rv.x<2||rv.x>W-2||rv.y<2||rv.y>H-2)finish("out");else if(Math.hypot(rv.x-goal[0],rv.y-goal[1])<6)finish("goal");else if(t>45)finish("time");
      paint();paintQ();if(!end)raf=requestAnimationFrame(loop);}
    stops.push(()=>cancelAnimationFrame(raf));
    function finish(why){end=1;rv.v=0;pad.querySelectorAll("button").forEach(b=>b.disabled=true);
      const m={crash:pend.length?"💥 اصطدمت المركبة بصخرة! وما زال في الطريق "+(pend.length>1?"أمران أو أكثر":"أمر")+" لم يصل بعد.":"💥 اصطدمت المركبة بصخرة! ولم يكن في الطريق أمر يغيّر مسارها.",out:"خرجت المركبة من الخريطة قبل أن يصلها أمرك.",goal:"وصلت! لكن انظر كم ثانية قضيت تنتظر كل أمر، ونحن اختصرنا الدقائق إلى ثوانٍ.",time:"مرت 45 ثانية، أي قرابة ساعة ونصف على المريخ، والمركبة لم تصل بعد."}[why];
      say.className="k90-say "+(why==="goal"?"hit":"miss");say.textContent=m;
      c.append(el("p",null,"في الحقيقة الأمر أصعب: الصورة التي تراها هنا متأخرة هي أيضًا. ولهذا لا يقود أحد مركبات المريخ بالمقود لحظة بلحظة. يخطط السائقون المسار كاملًا مسبقًا، ويرسلونه دفعة واحدة."),
        row(btn("حاول مرة أخرى","btn-ghost",()=>{clearAll();draw();}),btn("التالي: خطّط المسار ←","btn-accent",()=>go(2))));}
    paint();paintQ();}
  /* المرحلة 3: خطّط المسار مثل سائقي ناسا */
  function stagePlan(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 3: خطّط المسار"),el("p",null,"هذه صورة من مدار المريخ لمنطقة عرضها 400 متر. المس الخريطة لتضع نقاط المسار من المركبة إلى العلم، كما يفعل سائقو ناسا: لا تزيد المسافة بين نقطتين عن 100 متر، ولا يمر خط بصخور خطرة أو كثبان رملية تغرز فيها العجلات."));
    const cv=el("canvas","k90-cv md-cv tap");cv.setAttribute("role","img");cv.setAttribute("aria-label","خريطة المسار: المس لتضيف نقطة");
    const info=el("div","md-info"),say=el("p","k90-say");say.setAttribute("role","status");
    const undo=btn("تراجع","btn-ghost",()=>{pts.pop();state();}),clr=btn("امسح","btn-ghost",()=>{pts=[];state();}),chk=btn("افحصه في التوأم الرقمي","btn-soft",check),snd=btn("أرسل عبر شبكة الفضاء العميق","btn-accent",send);snd.hidden=true;
    const key=el("div","vw-key md-key");key.innerHTML='<span><i style="background:#3b2016"></i>صخور خطرة</span><span><i style="background:#eebe78"></i>كثبان رملية</span><span><i style="background:#7dffb0"></i>الهدف</span>';
    c.append(cv,key,info,row(undo,clr,chk,snd),say);stageBox.append(c);
    const W=400,H=480,start=[200,455],goal=[205,32];
    const hz=[[200,380,26,"r"],[120,330,30,"s"],[290,320,34,"s"],[205,265,30,"r"],[75,220,28,"r"],[330,215,28,"r"],[160,175,26,"s"],[255,165,24,"r"],[110,110,26,"s"],[300,100,30,"s"],[200,95,22,"r"],[45,355,22,"r"],[360,400,24,"r"]];
    let pts=[],anim=null,okPath=false;
    const segBad=(a,b)=>{const len=Math.hypot(b[0]-a[0],b[1]-a[1]);if(len>100)return "far";for(const [x,y,r] of hz){const dx=b[0]-a[0],dy=b[1]-a[1],L=dx*dx+dy*dy||1,k=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/L)),d=Math.hypot(a[0]+k*dx-x,a[1]+k*dy-y);if(d<r+6)return "hz";}return "";};
    const F=fitWatch(cv,w=>Math.round(Math.min(520,w*1.2)),paint);
    function paint(){const {g,w,h}=F(),sx=w/W,sy=h/H;mdGround(g,w,h,4242);
      hz.forEach(([x,y,r,k])=>{if(k==="s")mdSand(g,x*sx,y*sy,r*sx);else{const R=mulberry32(x*7+y);for(let i=0;i<6;i++){const a=R()*7,d=R()*r*.7;mdRock(g,(x+Math.cos(a)*d)*sx,(y+Math.sin(a)*d)*sy,(4+R()*6)*sx);}g.strokeStyle="rgba(255,138,148,.35)";g.setLineDash([3,4]);g.beginPath();g.arc(x*sx,y*sy,r*sx,0,7);g.stroke();g.setLineDash([]);}});
      g.strokeStyle="rgba(255,255,255,.5)";g.lineWidth=1;g.beginPath();g.moveTo(w-12-100*sx,h-10);g.lineTo(w-12,h-10);g.stroke();g.fillStyle="#fff";g.textAlign="center";g.font="10px system-ui,sans-serif";g.fillText("100 متر",w-12-50*sx,h-14);
      mdFlag(g,goal[0]*sx,goal[1]*sy);
      const path=[start,...pts];
      for(let i=1;i<path.length;i++){const bad=segBad(path[i-1],path[i]);g.strokeStyle=bad?"#ff8a94":"#4fd8ff";g.lineWidth=2.5;g.setLineDash(bad?[5,4]:[]);g.beginPath();g.moveTo(path[i-1][0]*sx,path[i-1][1]*sy);g.lineTo(path[i][0]*sx,path[i][1]*sy);g.stroke();g.setLineDash([]);}
      pts.forEach((p,i)=>{g.fillStyle="#fff";g.beginPath();g.arc(p[0]*sx,p[1]*sy,4,0,7);g.fill();g.fillStyle="#07060f";g.font="bold 9px system-ui,sans-serif";g.fillText(String(i+1),p[0]*sx,p[1]*sy+3);});
      if(anim){g.strokeStyle="rgba(125,255,176,.9)";g.lineWidth=3;g.beginPath();anim.trail.forEach((p,i)=>i?g.lineTo(p[0]*sx,p[1]*sy):g.moveTo(p[0]*sx,p[1]*sy));g.stroke();mdRover(g,anim.x*sx,anim.y*sy,anim.a,1.2);}
      else mdRover(g,start[0]*sx,start[1]*sy,-Math.PI/2,1.2);}
    const plen=()=>{let L=0,a=start;pts.forEach(p=>{L+=Math.hypot(p[0]-a[0],p[1]-a[1]);a=p;});return L;};
    function state(){okPath=false;snd.hidden=true;chk.hidden=false;say.className="k90-say";say.textContent="";
      info.textContent=pts.length?`${mdPt(pts.length)} · طول المسار ${mdM(Math.round(plen()))}`:"المس الخريطة لتضع أول نقطة.";paint();}
    cv.addEventListener("click",e=>{if(anim)return;const r=cv.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*W,y=(e.clientY-r.top)/r.height*H;if(pts.length>=24)return;const sn=Math.hypot(x-goal[0],y-goal[1])<24;pts.push(sn?goal.slice():[Math.round(x),Math.round(y)]);state();});
    function check(){const path=[start,...pts];let far=0,hzN=0;for(let i=1;i<path.length;i++){const b=segBad(path[i-1],path[i]);if(b==="far")far++;if(b==="hz")hzN++;}
      const last=pts[pts.length-1],near=last&&Math.hypot(last[0]-goal[0],last[1]-goal[1])<=14;
      if(!pts.length){say.className="k90-say miss";say.textContent="لم تضع أي نقطة بعد.";return;}
      if(far||hzN||!near){say.className="k90-say miss";say.textContent="التوأم الرقمي وجد مشكلات: "+[far?`${mdSeg(far)} أطول من 100 متر`:"",hzN?`${mdSeg(hzN)} تمر بخطر`:"",!near?"آخر نقطة لا تصل إلى العلم":""].filter(Boolean).join("، ")+". الخطوط الحمراء تريك أين.";if(!still){cv.classList.remove("k90-shake");void cv.offsetWidth;cv.classList.add("k90-shake");}return;}
      okPath=true;chk.hidden=true;snd.hidden=false;say.className="k90-say hit";say.textContent=`التوأم الرقمي جرّب المسار كاملًا: ${mdPt(pts.length)} و${mdM(Math.round(plen()))} بلا خطر. جاهز للإرسال.`;}
    function send(){if(!okPath)return;snd.disabled=true;undo.disabled=clr.disabled=true;
      say.className="k90-say";const T=still?300:4000,t0=performance.now();let raf=0;
      const up=now=>{const k=Math.min(1,(now-t0)/T);say.textContent=`الأوامر في الطريق إلى المريخ… ${Math.round(k*M)} من ${Math.round(M)} دقيقة`;if(k<1){raf=requestAnimationFrame(up);return;}drive();};
      raf=requestAnimationFrame(up);stops.push(()=>cancelAnimationFrame(raf));}
    function drive(){const path=[start,...pts],L=plen(),T=still?300:Math.max(3500,L*14),t0=performance.now();anim={x:start[0],y:start[1],a:-Math.PI/2,trail:[start.slice()]};let raf=0;
      const at=d=>{let a=path[0];for(let i=1;i<path.length;i++){const b=path[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(d<=l){const k=l?d/l:0;return [a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,Math.atan2(b[1]-a[1],b[0]-a[0])];}d-=l;a=b;}const n=path.length;return [a[0],a[1],Math.atan2(a[1]-path[n-2][1],a[0]-path[n-2][0])];};
      const fr=now=>{const k=Math.min(1,(now-t0)/T),[x,y,a]=at(k*L);Object.assign(anim,{x,y,a});anim.trail.push([x,y]);paint();say.textContent=`المركبة تسير وحدها على مسارك… ${mdM(Math.round(k*L))}`;
        if(k<1){raf=requestAnimationFrame(fr);return;}mdSet({m:Math.round(L),n:pts.length});
        say.className="k90-say hit";say.textContent=`وصلت المركبة إلى الصخرة! قطعت ${mdM(Math.round(L))} على ${mdPt(pts.length)}، من غير أن تلمس المقود.`;
        c.append(el("p",null,"هكذا يعمل سائقو مركبات المريخ منذ 28 عامًا. لكن في ديسمبر 2025 جرّبت ناسا شيئًا جديدًا: من رسم المسار هذه المرة لم يكن إنسانًا."),row(btn("افتح ملف المهمة ←","btn-accent",()=>go(3))));};
      raf=requestAnimationFrame(fr);stops.push(()=>cancelAnimationFrame(raf));}
    state();}
  /* النهاية */
  function stageWin(){
    const g=mdGet(),c=el("div","k90-card k90-win");
    c.append(el("p","kick","المرحلة الأخيرة · أنجزت المهمة"),(b=>(b.style.direction="rtl",b))(el("p","k90-big","456 مترًا")),
      el("p",null,"في 8 و10 ديسمبر 2025 قطعت المركبة بيرسيفيرانس 210 أمتار ثم 246 مترًا على مسارين خططهما ذكاء اصطناعي توليدي، في تجربة لمختبر الدفع النفاث استعملت نماذج «كلود» من شركة أنثروبيك. فعل الذكاء الاصطناعي تقريبًا ما فعلته أنت: نظر إلى صور من المدار، وحدد الصخور والكثبان، ورسم نقاط المسار. ثم اختبر المهندسون الأوامر على «توأم رقمي» للمركبة قبل إرسالها."));
    if(g.m)c.append(el("p","sh-final md-final",`مسارك: ${mdM(g.m)} على ${mdPt(g.n)}`));
    const file=el("div","k90-card k90-file");file.innerHTML=`<h2>ملف «سائق على المريخ»</h2><ul>
<li>يبعد المريخ عنا في المتوسط نحو <b>225</b> مليون كيلومتر، وتحتاج الأوامر من <b>3</b> إلى <b>22</b> دقيقة لتصل إلى المركبة، حسب موقع الكوكبين في مداريهما.</li>
<li>لهذا لا يمكن قيادة المركبة لحظة بلحظة، فيخطط السائقون المسار مسبقًا بنقاط لا تزيد المسافة بينها عادةً عن نحو <b>100</b> متر.</li>
<li>تُرسل الأوامر عبر شبكة الفضاء العميق التابعة لناسا، في وقت محجوز على هوائي موجّه إلى المريخ.</li>
<li>خطط البشر مسارات مركبات المريخ <b>28</b> عامًا قبل تجربة ديسمبر 2025.</li>
<li>حلل الذكاء الاصطناعي صور كاميرا HiRISE المدارية وبيانات ميل الأرض، وتحقق المهندسون من أكثر من <b>500,000</b> متغير على التوأم الرقمي.</li></ul>
<p class="muted k90-src">الخرائط هنا مرسومة بالحاسوب، والزمن مختصر. أما بعد المريخ في أول الصفحة فمحسوب الآن من مداري الأرض والمريخ.</p>
<p class="k90-src">المصادر: <a href="https://www.jpl.nasa.gov/news/nasas-perseverance-rover-completes-first-ai-planned-drive-on-mars" target="_blank" rel="noopener">مختبر الدفع النفاث: أول قيادة خططها ذكاء اصطناعي على المريخ (2026)</a> · <a href="https://science.nasa.gov/missions/mars-2020-perseverance/speaking-percys-language-how-to-talk-so-perseverance-will-listen/" target="_blank" rel="noopener">ناسا: كيف نكلّم بيرسيفيرانس</a></p>`;
    const acts=el("div","k90-row"),sh=el("button","btn btn-accent","تحدَّ أصحابك");sh.type="button";
    sh.onclick=async()=>{const text=g.m?`خطّطت مسارًا لمركبة على المريخ: ${mdM(g.m)} بين الصخور والكثبان، وأوامري احتاجت دقائق لتصل 🚙🔴 جرّب تقودها أنت`:"جرّبت أقود مركبة على المريخ وأوامري تتأخر دقائق 🚙🔴 جرّبها",url=SITE+"#marsdrive";
      if(navigator.share){try{await navigator.share({title:"سائق على المريخ · أفق الذكاء",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا التحدي، الصقه لأصحابك.");}catch(_){toast("تعذّر النسخ.");}};
    acts.append(sh);const e=KB_BY_ID.K183;if(e){const b=el("button","btn btn-ghost","القصة في الموسوعة ←");b.type="button";b.onclick=()=>goTo(e);acts.append(b);}
    const sol=el("a","btn btn-ghost","المجموعة الشمسية الآن");sol.href="#solar";acts.append(sol);
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>{go(0);window.scrollTo(0,0);};
    file.append(acts,again);stageBox.append(c,file);}
  paintSteps();draw();}
function mdCta(){const s=mdStage(),a=el("a","lab-cta k90-cta md-cta");a.href="#marsdrive";
  a.innerHTML=`<div><span class="kick">${s>=3?"✦ أنجزت المهمة":"مهمة حقيقية · جديد"}</span><h3>سائق على المريخ</h3><p>أوامرك تصل إلى المريخ بعد دقائق. جرّب تقود مركبة هناك، ثم خطّط مسارها بين الصخور كما يفعل سائقو ناسا.</p><span class="link-btn">${s>=3?"العبها مرة ثانية ←":s>0?"أكمل المهمة ←":"ابدأ المهمة ←"}</span></div><svg class="mini-lc" viewBox="0 0 240 60" aria-hidden="true"><circle cx="30" cy="30" r="12" fill="#4f8fff"/><path d="M48 30 H170" stroke="#ffd796" stroke-width="1.6" stroke-dasharray="2 5"/><circle cx="205" cy="30" r="18" fill="#c1653a"/><circle cx="198" cy="24" r="3" fill="#8e4a2a"/><circle cx="212" cy="36" r="2.4" fill="#8e4a2a"/></svg>`;
  return a;}
'''+JS_OLD

CTA_OLD='  const lo=$("#l-out");LIGHT.forEach(([n,t])=>{const r=el("div","lrow");r.append(el("span",null,n),el("b",null,t));lo.append(r);});\n'
CTA_NEW=CTA_OLD+'  $("#t-light").replaceWith(mdCta()); /* 2.12: بطاقة «رسالة بسرعة الضوء» صارت مهمة «سائق على المريخ» */\n'

ROUTE_OLD='  else if(h==="shannon") renderSH();'
ROUTE_NEW='  else if(h==="marsdrive") renderMD(); /* 2.12: مهمة «سائق على المريخ» */\n'+ROUTE_OLD

VER_OLD='الإصدار 2.11 · آخر تحديث 16 ديسمبر 2026'
VER_NEW='الإصدار 2.12 · آخر تحديث 16 ديسمبر 2026'

CL_OLD=' {v:"2.11",date:"2026-12-16",title:"لعبة شانون",items:['
CL_NEW=' {v:"2.12",date:"2026-12-16",title:"سائق على المريخ",items:["في «جرّب» مهمة حقيقية جديدة مكان بطاقة «رسالة بسرعة الضوء»: أرسل «مرحبًا» إلى المريخ وشاهد كم تتأخر، ثم قُد مركبة تصلها أوامرك بعد دقائق، ثم خطّط مسارها بين الصخور والكثبان كما يفعل سائقو ناسا.","بعد المريخ في المهمة محسوب لحظة فتحها من مداري الأرض والمريخ.","في النهاية قصة أول قيادة خططها ذكاء اصطناعي على المريخ في ديسمبر 2025، مع المصادر."]},\n'+CL_OLD

edit('src/ai-horizon.html',[(CSS_OLD,CSS_NEW),(JS_OLD,JS_NEW),(CTA_OLD,CTA_NEW),(ROUTE_OLD,ROUTE_NEW),(VER_OLD,VER_NEW),(CL_OLD,CL_NEW)])
