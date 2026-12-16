# 2.15 «مهمة المسبار» (16 ديسمبر 2026): الترقية الثامنة، لصفحة «المجموعة الشمسية الآن» (#solar).
# مهمة من ثلاث مراحل تحت الرسم، بمواقع الكواكب الحقيقية من اليوم:
# 1) «ضع المشتري»: خط من الشمس إلى نبتون بالمسافات الحقيقية؛ المس مكان المشتري (في 17% من الطريق).
# 2) «سباق المدارات»: أين يكون المريخ (أو المشتري) بعد سنة؟ ثم قانون كبلر الثالث.
# 3) «نافذة الإطلاق»: حرّك يوم الإطلاق حتى يلتقي مسبار في مدار هوهمان بالمريخ.
# المصادر: JPL (المواقع التقريبية، وحساب نوافذ الإطلاق: 44 درجة و259 يومًا)، ناسا (كبلر، أساسيات رحلات الفضاء: نحو كل 25 شهرًا)، المكتب الإعلامي لحكومة دبي (مسبار الأمل).
# لا يُحفظ إلا رقم المرحلة (ufuq-sol2). يُطبَّق بعد patch148 (2.14).
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)
JS_OLD='function renderLab(){\n'
JS_NEW=r'''/* 2.15: «مهمة المسبار» في صفحة «المجموعة الشمسية الآن»: أين المشتري على الطريق إلى نبتون؟ ثم سباق المدارات (قانون كبلر الثالث)، ثم نافذة الإطلاق إلى المريخ (مدار هوهمان) */
function somGet(){const v=store.get("ufuq-sol2",{});return v&&typeof v==="object"?v:{};}
function somSet(o){store.set("ufuq-sol2",Object.assign(somGet(),o));}
function somStage(){return Math.max(0,Math.min(3,+somGet().s||0));}
const SOM_DAY=["يوم واحد","يومين","أيام","يومًا"],SOM_DEG=["درجة واحدة","درجتين","درجات","درجة"],SOM_M=["متر واحد","مترين","أمتار","مترًا"];
const somA=p=>SOL_EL[p][0];
const somDeg=r=>r/SK_D;
const somW360=d=>((d%360)+360)%360;
/* خطة مدار هوهمان من الأرض إلى المريخ لإطلاق في اللحظة tL: الرحلة نصف قطع ناقص، والوصول في الجهة المقابلة للأرض */
function somPlan(tL){
  const E=solHelio("earth",solT(tL)),r1=Math.hypot(E[0],E[1]),thE=Math.atan2(E[1],E[0]),thA=thE+Math.PI;
  let r2=somA("mars"),tof=0,tA=tL,M=null;
  for(let i=0;i<3;i++){tof=.5*Math.pow((r1+r2)/2,1.5)*365.25;tA=tL+tof*864e5;M=solHelio("mars",solT(tA));r2=Math.hypot(M[0],M[1]);}
  const P=[r2*Math.cos(thA),r2*Math.sin(thA)],M0=solHelio("mars",solT(tL));
  return {tL,tA,tof,r1,r2,thE,thA,E,M,M0,P,miss:solWrap(somDeg(Math.atan2(M[1],M[0])-thA)),gapKm:Math.hypot(M[0]-P[0],M[1]-P[1])*SOL_AU/1e6,lead:solWrap(somDeg(Math.atan2(M0[1],M0[0])-thE))};
}
/* أيام النوافذ القادمة: حين يمر خطأ الوصول بالصفر نزولًا */
function somWindows(t0,days,max){const out=[];let prev=somPlan(t0).miss;
  for(let d=1;d<=days&&out.length<max;d++){const m=somPlan(t0+d*864e5).miss;if(prev>0&&m<=0&&prev-m<20)out.push(Math.abs(prev)<Math.abs(m)?d-1:d);prev=m;}
  return out;}
function solMission(host){
  const still=eggStill();let timers=[],stops=[];const t0=Math.min(SOL_MAX-1500*864e5,Date.now());
  const clearAll=()=>{timers.forEach(clearTimeout);timers=[];stops.forEach(f=>f());stops=[];};
  const later=(f,ms)=>timers.push(setTimeout(f,ms));
  const row=(...b)=>{const r=el("div","k90-row");r.append(...b);return r;};
  const btn=(t,cls,f)=>{const b=el("button","btn "+(cls||"btn-ghost"),t);b.type="button";b.onclick=f;return b;};
  function fitWatch(cv,hf,paint){let F=null;const get=()=>F||(F=k90Fit(cv,hf(k90W(cv))));const ro=new ResizeObserver(()=>{if(F&&Math.abs(F.w-k90W(cv))>2){F=null;paint();}});ro.observe(cv.parentElement);stops.push(()=>ro.disconnect());return get;}
  const show=box=>later(()=>{if(box.scrollIntoView)box.scrollIntoView({behavior:still?"auto":"smooth",block:"nearest"});},60);
  host.append(el("span","kick","مهمة المسبار"),el("h2","skm-h","رحلة إلى المريخ"));
  const steps=el("ol","k90-steps");["ضع المشتري","سباق المدارات","نافذة الإطلاق"].forEach(x=>steps.append(el("li",null,x)));
  const stageBox=el("div");host.append(steps,stageBox);
  const S=()=>somStage();
  function paintSteps(){const s=S();steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});}
  function go(s){somSet({s});paintSteps();draw();
    later(()=>{const h=stageBox.firstElementChild;if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60);}
  function draw(){clearAll();stageBox.innerHTML="";[stageScale,stageKepler,stageLaunch,stageWin][S()]();}
  const sun=(g,x,y,r)=>{const sg=g.createRadialGradient(x,y,0,x,y,r*2);sg.addColorStop(0,"#fff6d0");sg.addColorStop(.45,"#ffc24a");sg.addColorStop(1,"rgba(255,160,40,0)");g.fillStyle=sg;g.beginPath();g.arc(x,y,r*2,0,7);g.fill();};
  const dot=(g,x,y,r,c,glow)=>{g.fillStyle=c;if(glow){g.shadowColor=c;g.shadowBlur=8;}g.beginPath();g.arc(x,y,r,0,7);g.fill();g.shadowBlur=0;};
  const label=(g,t,x,y,c,al)=>{g.font="12px system-ui,sans-serif";g.textAlign=al||"center";g.lineWidth=3;g.strokeStyle="#07060f";g.strokeText(t,x,y);g.fillStyle=c||"#cfd6ff";g.fillText(t,x,y);};
  /* المرحلة 1: أين المشتري على الطريق من الشمس إلى نبتون؟ */
  function stageScale(){
    const c=el("div","k90-card"),fJ=somA("jupiter")/somA("neptune");
    c.append(el("h2",null,"المرحلة 1: ضع المشتري"),el("p",null,"هذا خط مستقيم من الشمس إلى نبتون، آخر الكواكب الثمانية، بالمسافات الحقيقية. المشتري هو الكوكب الخامس من الشمس. المس الخط حيث تظن أنه يقع."));
    const cv=el("canvas","k90-cv tap");cv.setAttribute("role","img");cv.setAttribute("aria-label","خط من الشمس إلى نبتون بالمسافات الحقيقية");
    const say=el("p","k90-say");say.setAttribute("role","status");
    let guess=null,ok=false,tries=0;
    c.append(cv,say);stageBox.append(c);
    const F=fitWatch(cv,()=>150,paint);
    const geo=w=>{const xS=w-26,xN=24;return {xS,xN,x:f=>xS-f*(xS-xN)};};
    function paint(){const {g,w,h}=F(),{xS,xN,x}=geo(w),y=78;
      g.fillStyle="#07060f";g.fillRect(0,0,w,h);
      g.strokeStyle="rgba(200,190,255,.35)";g.lineWidth=1.5;g.beginPath();g.moveTo(xN,y);g.lineTo(xS,y);g.stroke();
      for(let i=1;i<10;i++){const xx=x(i/10);g.strokeStyle="rgba(200,190,255,.18)";g.beginPath();g.moveTo(xx,y-4);g.lineTo(xx,y+4);g.stroke();}
      sun(g,xS,y,9);if(!ok)label(g,"الشمس",xS,y+30,"#ffd796","end");
      dot(g,xN,y,5,SOL_P.neptune.c,1);label(g,"نبتون",xN,y+26,"#cfd6ff","start");
      if(ok){const pl=["mercury","venus","earth","mars","jupiter","saturn","uranus"];
        pl.forEach(p=>dot(g,x(somA(p)/somA("neptune")),y,p==="jupiter"?5:p==="saturn"?4.5:p==="uranus"?4:2.2,SOL_P[p].c,p==="jupiter"));
        const xe=x(somA("mars")/somA("neptune"));g.strokeStyle="rgba(255,215,150,.6)";g.beginPath();g.moveTo(xS-4,y-14);g.lineTo(xS-4,y-18);g.lineTo(xe,y-18);g.lineTo(xe,y-14);g.stroke();
        label(g,"الأربعة الصخرية",(xS+xe)/2-28,y-26,"#ffd796","center");
        label(g,"المشتري",x(fJ),y+26,"#ffd796");label(g,"زحل",x(somA("saturn")/somA("neptune")),y-14);label(g,"أورانوس",x(somA("uranus")/somA("neptune")),y+26);}
      if(guess!=null){const gx=x(guess);g.strokeStyle=ok?"#4fe3a1":"#ff9a8a";g.lineWidth=2;g.beginPath();g.moveTo(gx,y-16);g.lineTo(gx,y+16);g.stroke();
        label(g,"تخمينك",gx,ok?y+44:y-22,ok?"#4fe3a1":"#ff9a8a");}
    }
    paint();
    cv.addEventListener("click",ev=>{if(ok)return;const r=cv.getBoundingClientRect(),{xS,xN}=geo(r.width),f=(xS-(ev.clientX-r.left))/(xS-xN);
      if(f<-.03||f>1.03)return;guess=Math.max(0,Math.min(1,f));tries++;
      if(Math.abs(guess-fJ)<=.05){ok=true;paint();win();return;}
      say.className="k90-say miss";
      say.textContent=(guess>fJ?"المشتري أقرب إلى الشمس من هذا.":"المشتري أبعد قليلًا من هذا.")+(tries>=3?" تلميح: هو في السدس الأول من الطريق تقريبًا.":"");paint();});
    function win(){
      say.className="k90-say hit";say.textContent=`صحيح! المشتري على بُعد ${somA("jupiter").toFixed(1)} وحدة فلكية من الشمس، أي ${Math.round(fJ*100)}% فقط من الطريق إلى نبتون.`;
      const k=.22/1391400,au=SOL_AU*k,mm=d=>d*k*1000,m=a=>Math.round(a*au);
      const box=el("div","mt-q");box.append(el("h3",null,"المسافات تخدعنا"),
        el("p",null,`المشتري خامس الكواكب، لكنه لم يقطع إلا سدس الطريق إلى نبتون، لأن الكواكب الأربعة الصخرية متزاحمة قرب الشمس، ثم تتسع الفجوات: من الأرض إلى المشتري نحو ${Math.round(somA("jupiter")-1)} وحدات فلكية، ومن زحل إلى أورانوس نحو ${Math.round(somA("uranus")-somA("saturn"))}، ومن أورانوس إلى نبتون نحو ${Math.round(somA("neptune")-somA("uranus"))}. والوحدة الفلكية هي بُعد الأرض عن الشمس، نحو 150 مليون كيلومتر.`),
        el("p",null,`ولو صغّرنا الشمس إلى كرة قطرها 22 سنتيمترًا، كرة القدم تقريبًا، لصارت الأرض حبة قطرها ${mm(12742).toFixed(0)} ملم على بُعد ${arN(m(1),SOM_M)} منها، والمشتري بحجم حبة عنب كبيرة (${(mm(142984)/10).toFixed(1)} سم) على بُعد ${arN(m(somA("jupiter")),SOM_M)}، ونبتون على بُعد ${arN(m(somA("neptune")),SOM_M)}.`),
        row(btn("التالي: سباق المدارات ←","btn-accent",()=>go(1))));
      c.append(box);show(box);}
  }
  /* المرحلة 2: في سنة واحدة، كم يقطع الكوكب الأبعد من مداره؟ */
  function stageKepler(){
    let q="mars";const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 2: سباق المدارات"));
    const intro=el("p"),cv=el("canvas","k90-cv tap"),say=el("p","k90-say"),acts=el("div","k90-row");say.setAttribute("role","status");
    cv.setAttribute("role","img");cv.setAttribute("aria-label","مدار الأرض ومدار كوكب أبعد حول الشمس");
    c.append(intro,cv,acts,say);stageBox.append(c);
    let guess=null,phase=0,day=0,raf=0,ok=false;/* phase: 0 تخمين، 1 حركة، 2 نتيجة */
    const F=fitWatch(cv,w=>Math.round(Math.min(340,w)),paint);
    const pos=(v,cx,cy,R,A)=>{const r=Math.hypot(v[0],v[1]),th=Math.atan2(v[1],v[0]),rr=R*Math.sqrt(r/A);return [cx+rr*Math.cos(th),cy-rr*Math.sin(th)];};
    function setQ(p){q=p;guess=null;phase=0;day=0;const P=SOL_P[q].n;
      intro.textContent=`الأرض تكمل دورتها حول الشمس في سنة. فبعد سنة من اليوم، أين سيكون «${P}»؟ المس مداره حيث تتوقع، ثم شغّل السنة.`;
      acts.replaceChildren(btn("شغّل سنة كاملة ▶","btn-accent",run));acts.firstChild.disabled=true;say.className="k90-say";say.textContent="";paint();}
    function paint(){const {g,w,h}=F(),cx=w/2,cy=h/2,R=Math.min(w,h)/2-16,A=somA(q)*1.12,t=t0+day*864e5,T=solT(t);
      g.fillStyle="#07060f";g.fillRect(0,0,w,h);
      for(const p of ["earth",q]){let d="";g.strokeStyle=p==="earth"?"rgba(120,190,255,.45)":"rgba(255,215,150,.45)";g.lineWidth=1.2;g.beginPath();
        for(let i=0;i<=120;i++){const [x,y]=pos(solHelio(p,T,i*3-180),cx,cy,R,A);i?g.lineTo(x,y):g.moveTo(x,y);}g.closePath();g.stroke();}
      sun(g,cx,cy,8);
      const trail=(p,col)=>{if(day<=0)return;g.strokeStyle=col;g.lineWidth=3;g.globalAlpha=.55;g.beginPath();for(let k=0;k<=60;k++){const [x,y]=pos(solHelio(p,solT(t0+day*k/60*864e5)),cx,cy,R,A);k?g.lineTo(x,y):g.moveTo(x,y);}g.stroke();g.globalAlpha=1;};
      trail("earth","#5fb8ff");trail(q,SOL_P[q].c);
      if(guess!=null){const [x,y]=pos([somA(q)*Math.cos(guess),somA(q)*Math.sin(guess)],cx,cy,R,A);
        g.strokeStyle=phase===2?(ok?"#4fe3a1":"#ff9a8a"):"#ffd796";g.setLineDash([3,3]);g.lineWidth=1.5;g.beginPath();g.arc(x,y,9,0,7);g.stroke();g.setLineDash([]);label(g,"تخمينك",x,y+(y>cy?24:-14),phase===2?(ok?"#4fe3a1":"#ff9a8a"):"#ffd796");}
      const [ex,ey]=pos(solHelio("earth",T),cx,cy,R,A),[qx,qy]=pos(solHelio(q,T),cx,cy,R,A);
      dot(g,ex,ey,5.5,"#5fb8ff",1);dot(g,qx,qy,q==="jupiter"?7:5,SOL_P[q].c,1);
      label(g,"الأرض",ex,ey+(ey>cy?20:-11));label(g,SOL_P[q].n,qx,qy+(qy>cy?22:-13),"#ffd796");
      g.font="11px system-ui,sans-serif";g.textAlign="start";g.fillStyle="rgba(200,195,230,.6)";g.fillText(phase===1||phase===2?`بعد ${arN(Math.round(day),SOM_DAY)}`:"↺ اتجاه الدوران",8,h-8);}
    cv.addEventListener("click",ev=>{if(phase!==0)return;const r=cv.getBoundingClientRect(),x=ev.clientX-r.left-r.width/2,y=-(ev.clientY-r.top-r.height/2);
      if(Math.hypot(x,y)<14)return;guess=Math.atan2(y,x);acts.firstChild.disabled=false;say.className="k90-say";say.textContent="اخترت مكانًا. شغّل السنة لترى.";paint();});
    function run(){if(phase!==0||guess==null)return;phase=1;acts.firstChild.disabled=true;
      if(still){day=365.25;end();return;}
      const st=performance.now();const loop=n=>{day=Math.min(365.25,(n-st)/2600*365.25);paint();if(day<365.25)raf=requestAnimationFrame(loop);else end();};raf=requestAnimationFrame(loop);stops.push(()=>cancelAnimationFrame(raf));}
    function end(){phase=2;const v1=solHelio(q,solT(t0+365.25*864e5)),v0=solHelio(q,solT(t0)),th1=Math.atan2(v1[1],v1[0]),moved=Math.round(somW360(somDeg(th1-Math.atan2(v0[1],v0[0])))),err=Math.abs(solWrap(somDeg(guess-th1))),P=SOL_P[q].n;
      ok=err<=(q==="mars"?25:12);paint();
      const yrs=Math.pow(somA(q),1.5),avg=Math.round(360/yrs);
      if(!ok){say.className="k90-say miss";say.textContent=`ابتعد تخمينك عن موقعه بـ ${arN(Math.round(err),SOM_DEG)}. «${P}» قطع في سنتنا ${arN(moved,SOM_DEG)} فقط من دورته${q==="mars"?"، أي نحو نصفها":""}.`;
        acts.replaceChildren(btn(q==="mars"?"جرّب مع المشتري":"جرّب مع المريخ","btn-accent",()=>setQ(q==="mars"?"jupiter":"mars")));return;}
      say.className="k90-say hit";say.textContent=`أصبت! «${P}» قطع في سنتنا ${arN(moved,SOM_DEG)} من دورته، والأرض دورة كاملة.`;acts.replaceChildren();
      const a=somA(q),v=x=>(29.78/Math.sqrt(x)).toFixed(1);
      const box=el("div","mt-q");box.append(el("h3",null,"لماذا يتأخر الأبعد؟"),
        el("p",null,`لسببين: طريقه حول الشمس أطول، وجاذبية الشمس عليه أضعف فيسير أبطأ. الأرض تسير في مدارها بنحو ${v(1)} كيلومتر في الثانية، و«${P}» بنحو ${v(a)} فقط.`),
        el("p",null,`ويجمع السببين قانون كبلر الثالث: مربع زمن الدورة بالسنوات يساوي مكعب البُعد عن الشمس بالوحدات الفلكية. «${P}» على بُعد ${a.toFixed(2)}، ومكعبها ${Math.pow(a,3).toFixed(a<2?2:0)}، وجذر ذلك ${yrs.toFixed(2)}: فسنته ${yrs.toFixed(2)} سنة أرضية، ويقطع في سنتنا ${arN(avg,SOM_DEG)} في المتوسط. والرقم الذي رأيته يختلف قليلًا لأن المدار ليس دائرة تامة، فيسرع الكوكب حين يقترب من الشمس.`),
        row(btn("التالي: نافذة الإطلاق ←","btn-accent",()=>go(2))));
      c.append(box);show(box);}
    setQ("mars");
  }
  /* المرحلة 3: متى نطلق المسبار حتى يلقى المريخ؟ */
  function stageLaunch(){
    const c=el("div","k90-card"),win1=somWindows(t0,1000,1)[0];const best=win1==null?0:win1,max=Math.min(1000,Math.max(400,best+150));
    c.append(el("h2",null,"المرحلة 3: نافذة الإطلاق"),el("p",null,"مسبارك ينطلق من الأرض في أوفر طريق إلى المريخ: نصف قطع ناقص حول الشمس، يصل في الجهة المقابلة لمكان الإطلاق. لكن المريخ يتحرك أثناء الرحلة. حرّك يوم الإطلاق حتى يصل المسبار والمريخ إلى نقطة اللقاء معًا."));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label","مدار الأرض ومدار المريخ ومسار المسبار بينهما");
    const sl=el("div","bsm-sl"),rg=el("input"),info=el("p","skm-info"),say=el("p","k90-say");rg.type="range";rg.dir="rtl";rg.min=0;rg.max=max;rg.step=1;rg.value=0;rg.setAttribute("aria-label","يوم الإطلاق، بالأيام من اليوم");say.setAttribute("role","status");
    sl.append(el("small",null,"اليوم"),rg,el("small",null,"بعد "+arN(max,SOM_DAY)));
    let done=false,prog=-1,raf=0;
    c.append(cv,sl,info,say);stageBox.append(c);
    const F=fitWatch(cv,w=>Math.round(Math.min(340,w)),paint);
    rg.addEventListener("input",()=>{if(done)return;const d=+rg.value;if(Math.abs(d-best)<=5){rg.value=best;done=true;rg.disabled=true;paint();win();}else paint();});
    function paint(){const {g,w,h}=F(),cx=w/2,cy=h/2,R=Math.min(w,h)/2-16,A=1.72,k=R/A,X=v=>[cx+v[0]*k,cy-v[1]*k];
      const d=+rg.value,pl=somPlan(t0+d*864e5),T=solT(pl.tL);
      g.fillStyle="#07060f";g.fillRect(0,0,w,h);
      for(const p of ["earth","mars"]){g.strokeStyle=p==="earth"?"rgba(120,190,255,.45)":"rgba(255,138,92,.45)";g.lineWidth=1.2;g.beginPath();for(let i=0;i<=120;i++){const [x,y]=X(solHelio(p,T,i*3-180));i?g.lineTo(x,y):g.moveTo(x,y);}g.closePath();g.stroke();}
      sun(g,cx,cy,8);
      const a=(pl.r1+pl.r2)/2,e=(pl.r2-pl.r1)/(pl.r2+pl.r1),ell=nu=>{const r=a*(1-e*e)/(1+e*Math.cos(nu));return X([r*Math.cos(pl.thE+nu),r*Math.sin(pl.thE+nu)]);};
      g.strokeStyle=done?"#4fe3a1":"rgba(255,215,150,.8)";g.lineWidth=1.6;g.setLineDash([5,4]);g.beginPath();for(let i=0;i<=60;i++){const [x,y]=ell(Math.PI*i/60);i?g.lineTo(x,y):g.moveTo(x,y);}g.stroke();g.setLineDash([]);
      const [px,py]=X(pl.P);g.strokeStyle=done?"#4fe3a1":"#ffd796";g.lineWidth=1.6;g.beginPath();g.moveTo(px-5,py-5);g.lineTo(px+5,py+5);g.moveTo(px+5,py-5);g.lineTo(px-5,py+5);g.stroke();
      const [ex,ey]=X(pl.E),[m0x,m0y]=X(pl.M0),[m1x,m1y]=X(pl.M);
      g.strokeStyle=SOL_P.mars.c;g.lineWidth=1.4;g.setLineDash([2,3]);g.beginPath();g.arc(m1x,m1y,6,0,7);g.stroke();g.setLineDash([]);
      dot(g,ex,ey,5.5,"#5fb8ff",1);dot(g,m0x,m0y,5,SOL_P.mars.c,1);
      label(g,"الأرض",ex,ey+(ey>cy?20:-11));label(g,"المريخ الآن",m0x,m0y+(m0y>cy?20:-11),"#ffb59a");
      label(g,"المريخ عند الوصول",m1x,m1y+(m1y>cy?22:-13),"#ffb59a");
      if(prog>=0){const f=prog,[sx,sy]=ell(Math.PI*f),mv=solHelio("mars",solT(pl.tL+(pl.tA-pl.tL)*f)),[mx,my]=X(mv);dot(g,mx,my,5,SOL_P.mars.c,1);dot(g,sx,sy,3.5,"#ffffff",1);}
      g.font="11px system-ui,sans-serif";g.textAlign="start";g.fillStyle="rgba(200,195,230,.6)";g.fillText("✕ نقطة وصول المسبار",8,16);
      const when=d===0?"إطلاق اليوم":"إطلاق بعد "+arN(d,SOM_DAY),gap=Math.round(pl.gapKm),dd=Math.round(Math.abs(pl.miss));
      info.textContent=`${when} (${solDate(pl.tL)}): الرحلة ${arN(Math.round(pl.tof),SOM_DAY)}، والوصول ${solDate(pl.tA)}.`+(done?"":pl.miss>0?` لكن المريخ سيكون قد تجاوز نقطة اللقاء بـ ${arN(dd,SOM_DEG)}، فأخّر الإطلاق. المسافة بينك وبينه عند الوصول: ${gap} مليون كيلومتر.`:` لكن المريخ لن يكون قد بلغ نقطة اللقاء بعد، ينقصه ${arN(dd,SOM_DEG)}، فقدّم الإطلاق. المسافة بينك وبينه عند الوصول: ${gap} مليون كيلومتر.`);}
    paint();
    function win(){const pl=somPlan(t0+best*864e5);
      say.className="k90-say hit";say.textContent=`وجدت النافذة! أطلق يوم ${solDate(pl.tL)}، فيلتقي مسبارك بالمريخ يوم ${solDate(pl.tA)}.`;
      if(!still){const st=performance.now();const loop=n=>{prog=Math.min(1,(n-st)/3000);paint();if(prog<1)raf=requestAnimationFrame(loop);};raf=requestAnimationFrame(loop);stops.push(()=>cancelAnimationFrame(raf));}else{prog=1;paint();}
      const box=el("div","mt-q");box.append(el("h3",null,"لماذا لا نطلق متى شئنا؟"),
        el("p",null,`أوفر طريق إلى المريخ نصف قطع ناقص يلمس مدار الأرض عند الإطلاق ومدار المريخ عند الوصول، ويسمى «مدار هوهمان». ويستغرق نحو ثمانية أشهر ونصف، فلا بد أن يكون المريخ يوم الإطلاق متقدمًا على الأرض بنحو 44 درجة، حتى يبلغ نقطة اللقاء مع المسبار في اللحظة نفسها. في نافذتك كان متقدمًا بـ ${arN(Math.round(pl.lead),SOM_DEG)}${Math.abs(pl.lead-44)>5?"، لأن مدار المريخ ليس دائرة تامة، فتتغير سرعته وبُعده من نافذة إلى أخرى":""}.`),
        el("p",null,"وهذا الترتيب لا يتكرر إلا كل 25 أو 26 شهرًا تقريبًا، فإذا فاتت النافذة انتظرت وكالات الفضاء النافذة التالية."),
        el("p",null,"مسبار الأمل الإماراتي انطلق في 20 يوليو 2020 بتوقيت الإمارات، في إحدى هذه النوافذ، وبلغ مدار المريخ في 9 فبراير 2021 بعد نحو سبعة أشهر قطع فيها 493 مليون كيلومتر. والمسبارات الحقيقية تختصر الرحلة عن مدار هوهمان بسرعة أكبر عند الإطلاق."),
        el("small","muted md-scale","حسابات أفق تقريبية: تفترض أن المدارين في مستوى واحد، والنوافذ الحقيقية أوسع منها بأسابيع."),
        row(btn("افتح بطاقة رحلتك ←","btn-accent",()=>go(3))));
      c.append(box);show(box);}
  }
  /* النهاية: بطاقة الرحلة */
  function stageWin(){
    const ws=somWindows(t0,2500,4),pl=ws.length?somPlan(t0+ws[0]*864e5):null,c=el("div","k90-card k90-win");
    c.append(el("p","kick","أنجزت المهمة"),el("p","k90-big","إلى المريخ"),el("p",null,pl?`نافذتك القادمة: إطلاق يوم ${solDate(pl.tL)}، ورحلة ${arN(Math.round(pl.tof),SOM_DAY)}، ووصول يوم ${solDate(pl.tA)}.`:"وجدت نافذة الإطلاق إلى المريخ."));
    const file=el("div","k90-card k90-file"),ul=el("ul");file.append(el("h2",null,"بطاقة الرحلة"),ul);
    const li=(k,v)=>{const x=el("li");x.append(el("b",null,k+": "),v);ul.append(x);};
    li("نوافذ الإطلاق القادمة",ws.map(d=>solDate(t0+d*864e5)).join("، ")+".");
    li("سنة المريخ",`${Math.pow(somA("mars"),1.5).toFixed(2)} سنة أرضية، فيقطع في سنتنا نحو نصف دورة.`);
    li("أين المشتري؟",`في ${Math.round(somA("jupiter")/somA("neptune")*100)}% من الطريق إلى نبتون، مع أنه الكوكب الخامس.`);
    file.append(el("p","muted k90-src","المواقع محسوبة في متصفحك من العناصر المدارية التقريبية التي ينشرها مختبر الدفع النفاث التابع لناسا، ومواعيد النوافذ تقريبية."));
    const src=el("p","k90-src");src.innerHTML=`المصادر: <a href="https://ssd.jpl.nasa.gov/planets/approx_pos.html" target="_blank" rel="noopener">مختبر الدفع النفاث (JPL): المواقع التقريبية للكواكب</a> · <a href="https://www.jpl.nasa.gov/edu/resources/project/make-a-scale-solar-system" target="_blank" rel="noopener">ناسا: اصنع مجموعة شمسية بمقياس رسم</a> · <a href="https://science.nasa.gov/resource/orbits-and-keplers-laws/" target="_blank" rel="noopener">ناسا: المدارات وقوانين كبلر</a> · <a href="https://www.jpl.nasa.gov/edu/resources/lesson-plan/lets-go-to-mars-calculating-launch-windows/" target="_blank" rel="noopener">ناسا: حساب نوافذ الإطلاق إلى المريخ</a> · <a href="https://science.nasa.gov/learn/basics-of-space-flight/chapter4-1/" target="_blank" rel="noopener">ناسا: أساسيات رحلات الفضاء، المسارات بين الكواكب</a> · <a href="https://mediaoffice.ae/en/news/2021/Feb/01-02/final-journey-stages-ahead-of-arrival" target="_blank" rel="noopener">المكتب الإعلامي لحكومة دبي: رحلة مسبار الأمل</a>`;
    file.append(src);
    const acts=el("div","k90-row"),sh=el("button","btn btn-accent","شارك بطاقتك");sh.type="button";
    sh.onclick=async()=>{const text=(pl?`نافذتي القادمة إلى المريخ: إطلاق ${solDate(pl.tL)} ووصول ${solDate(pl.tA)}. `:"")+"أكملت «مهمة المسبار» في أفق 🚀 جرّبها:",url="https://ufuq-ai.github.io/#solar";
      if(navigator.share){try{await navigator.share({title:"المجموعة الشمسية الآن",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا النص، الصقه حيث تشاء.");}catch(_){toast("تعذّر النسخ.");}};
    acts.append(sh);
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>{go(0);};
    file.append(acts,again);stageBox.append(c,file);}
  paintSteps();draw();
  return {stop:clearAll};
}
'''+JS_OLD
P=[(JS_OLD,JS_NEW)]
P.append(('حرّك الزمن وشاهدها تدور.</p>\n  </div></section>\n  <section class="wrap sk sol">','حرّك الزمن وشاهدها تدور، ثم جرّب «مهمة المسبار» تحت الرسم.</p>\n    <button class="btn btn-ghost skm-go" id="sol-go" type="button">ابدأ مهمة المسبار ↓</button>\n  </div></section>\n  <section class="wrap sk sol sk-top">'))
P.append(('    <div class="card sol-ev">','  </section>\n  <section class="wrap k90 skm" id="sol-m"></section>\n  <section class="wrap sk sol">\n    <div class="card sol-ev">'))
P.append(('  labOff=()=>{cancelAnimationFrame(raf);clearInterval(iv);raf=0;iv=0;};','  const som=solMission($("#sol-m")); /* 2.15 */\n  $("#sol-go").onclick=()=>{const h=$("#sol-m");if(h)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});};\n  labOff=()=>{cancelAnimationFrame(raf);clearInterval(iv);raf=0;iv=0;som.stop();};'))
P.append(('solCta("جديد","المجموعة الشمسية الآن","أين الكواكب الثمانية في مداراتها الآن؟ وكم تبعد عنا؟ ومتى يكون كل كوكب في أفضل وضع لرؤيته؟ حرّك الزمن وشاهدها تدور حول الشمس.")','solCta("مهمة جديدة","المجموعة الشمسية الآن","أين الكواكب الثمانية في مداراتها الآن؟ ثم «مهمة المسبار»: ضع المشتري على الطريق إلى نبتون، وسابق المدارات، وابحث عن نافذة الإطلاق إلى المريخ.")'))
P.append(('الإصدار 2.14 · آخر تحديث 16 ديسمبر 2026','الإصدار 2.15 · آخر تحديث 16 ديسمبر 2026'))
P.append((' {v:"2.14",date:"2026-12-16",title:"مهمة الراصد",items:[',' {v:"2.15",date:"2026-12-16",title:"مهمة المسبار",items:["«المجموعة الشمسية الآن» صارت فيها «مهمة المسبار» من ثلاث مراحل، بمواقع الكواكب الحقيقية: ضع المشتري على الطريق من الشمس إلى نبتون، ثم خمّن أين يكون المريخ بعد سنة (قانون كبلر الثالث)، ثم ابحث عن يوم الإطلاق الذي يلتقي فيه مسبارك بالمريخ.","في آخر المهمة بطاقة رحلتك: نوافذ الإطلاق القادمة إلى المريخ، وقصة مسبار الأمل."]},\n {v:"2.14",date:"2026-12-16",title:"مهمة الراصد",items:['))
edit('src/ai-horizon.html',P)
