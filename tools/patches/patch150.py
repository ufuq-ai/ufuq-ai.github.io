# 2.16 «مهمة الإطلاق» (16 ديسمبر 2026): الترقية التاسعة، لصفحة «تشريح الصاروخ» (#rocket) و«ورشة الصواريخ» (#build).
# مهمة من ثلاث مراحل تحت عنوان الصفحة:
# 1) «أقصى ضغط»: متى يبلغ ضغط الهواء على الصاروخ أقصاه؟ نموذج صعود مبسط مضبوط على أكسيوم 2 (T+01:02).
# 2) «أعد المرحلة الأولى»: أشعل محرك الهبوط في اللحظة المناسبة (هوفرسلام)، والحاسوب يضبط القوة بين 60% و85%.
# 3) «مدفع نيوتن»: اختر سرعة القذيفة من قمة جبل خيالي ارتفاعه 300 كم حتى تدور حول الأرض.
# وفي الورشة: «شهادة مهندس صواريخ» بعد إنجاز المهمات الست، بعدد النجوم من 18.
# المصادر: ناسا (الضغط الديناميكي، Max-Q، أساسيات رحلات الفضاء، جدول بيانات الكواكب)، Spaceflight Now (أكسيوم 2)، إيفري داي أسترونوت (هبوط فالكون 9)، سميثسونيان (مدفع نيوتن).
# يُحفظ تقدم المهمة في ufuq-rk2. يُطبَّق بعد patch149 (2.15).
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
JS_NEW=r'''/* 2.16: «مهمة الإطلاق» في صفحة «تشريح الصاروخ»: متى يبلغ ضغط الهواء أقصاه؟ ثم أعد المرحلة الأولى إلى المنصة (هوفرسلام)، ثم مدفع نيوتن حتى المدار */
function rkmGet(){const v=store.get("ufuq-rk2",{});return v&&typeof v==="object"?v:{};}
function rkmSet(o){store.set("ufuq-rk2",Object.assign(rkmGet(),o));}
function rkmStage(){return Math.max(0,Math.min(3,+rkmGet().s||0));}
/* نموذج الصعود المبسط: السرعة c·t^1.5 م/ث، والارتفاع تكاملها، والهواء يرقّ أُسّيًا بارتفاع مقياس 8.5 كم. ضُبط ليبلغ الضغط أقصاه عند T+01:02 كما في أكسيوم 2 */
const RKM_H=8500,RKM_P=1.5,RKM_TQ=62,RKM_C=2*RKM_P*RKM_H/Math.pow(RKM_TQ,RKM_P+1),RKM_T=150;
const rkmV=t=>RKM_C*Math.pow(t,RKM_P);
const rkmAlt=t=>RKM_C*Math.pow(t,RKM_P+1)/(RKM_P+1);
const rkmRho=t=>1.225*Math.exp(-rkmAlt(t)/RKM_H);
const rkmQ=t=>.5*rkmRho(t)*rkmV(t)*rkmV(t);
const rkmClock=s=>{s=Math.max(0,Math.round(s));return "T+"+String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");};
const rkmN=(n,d)=>n.toLocaleString("en-US",{maximumFractionDigits:d||0,minimumFractionDigits:d||0});
/* الهبوط: مرحلة فارغة تسقط بسرعتها الحدية، ومحرك واحد نسبة دفعه إلى وزنها 2.87 بكامل قوته. يضبط الحاسوب القوة بين 60% و85% */
const RKM_L={h0:6000,vt:220,tw:2.87,lo:.6,hi:.85,g:9.81,fast:4};
const rkmAcc=f=>(RKM_L.tw*f-1)*RKM_L.g;
/* مدفع نيوتن: جبل خيالي ارتفاعه 300 كم */
const RKM_MU=398600,RKM_RE=6371,RKM_R0=RKM_RE+300;
function rkmShot(v){
  const r0=RKM_R0,eps=v*v/2-RKM_MU/r0,hh=r0*v;
  let kind="fall",a=0,e=0,rp=0,T=0;
  if(eps>=0)kind="esc";
  else{a=-RKM_MU/(2*eps);e=Math.sqrt(Math.max(0,1+2*eps*hh*hh/(RKM_MU*RKM_MU)));rp=a*(1-e);T=2*Math.PI*Math.sqrt(a*a*a/RKM_MU);if(rp>=RKM_RE+100)kind="orbit";}
  /* المسار: نقاط (x,y) بالكيلومتر، القذيفة تنطلق أفقيًا من قمة الجبل */
  let x=0,y=r0,vx=v,vy=0,t=0,sw=0,pa=Math.atan2(y,x);const pts=[[x,y]],dt=kind==="esc"?20:Math.max(4,Math.min(20,(T||3000)/700));
  const acc=(x,y)=>{const r=Math.hypot(x,y),k=-RKM_MU/(r*r*r);return [k*x,k*y];};
  for(let i=0;i<20000;i++){
    let [ax,ay]=acc(x,y);vx+=ax*dt/2;vy+=ay*dt/2;x+=vx*dt;y+=vy*dt;[ax,ay]=acc(x,y);vx+=ax*dt/2;vy+=ay*dt/2;t+=dt;
    const r=Math.hypot(x,y),an=Math.atan2(y,x);let d=pa-an;if(d>Math.PI)d-=2*Math.PI;if(d<-Math.PI)d+=2*Math.PI;sw+=d;pa=an;
    if(r<=RKM_RE){const k=RKM_RE/r;pts.push([x*k,y*k]);break;}
    pts.push([x,y]);
    if(kind==="orbit"&&sw>=2*Math.PI)break;
    if(r>RKM_RE*3)break;
  }
  return {v,kind,a,e,rp,T,pts,dist:Math.round(sw*RKM_RE)};
}
function rkMission(host){
  const still=eggStill();let timers=[],stops=[];
  const clearAll=()=>{timers.forEach(clearTimeout);timers=[];stops.forEach(f=>f());stops=[];};
  const later=(f,ms)=>timers.push(setTimeout(f,ms));
  const loop=f=>{let id=0,on=true;const step=ts=>{if(!on)return;if(f(ts)!==false)id=requestAnimationFrame(step);};id=requestAnimationFrame(step);stops.push(()=>{on=false;cancelAnimationFrame(id);});};
  const row=(...b)=>{const r=el("div","k90-row");r.append(...b);return r;};
  const btn=(t,cls,f)=>{const b=el("button","btn "+(cls||"btn-ghost"),t);b.type="button";b.onclick=f;return b;};
  function fitWatch(cv,hf,paint){let F=null;const get=()=>F||(F=k90Fit(cv,hf(k90W(cv))));const ro=new ResizeObserver(()=>{if(F&&Math.abs(F.w-k90W(cv))>2){F=null;paint();}});ro.observe(cv.parentElement);stops.push(()=>ro.disconnect());return get;}
  const show=box=>later(()=>{if(box.scrollIntoView)box.scrollIntoView({behavior:still?"auto":"smooth",block:"nearest"});},60);
  const label=(g,t,x,y,c,al)=>{g.font="12px system-ui,sans-serif";g.textAlign=al||"center";g.lineWidth=3;g.strokeStyle="#07060f";g.strokeText(t,x,y);g.fillStyle=c||"#cfd6ff";g.fillText(t,x,y);};
  host.append(el("span","kick","مهمة الإطلاق"),el("h2","skm-h","من المنصة إلى المدار"));
  const steps=el("ol","k90-steps");["أقصى ضغط","أعد المرحلة الأولى","مدفع نيوتن"].forEach(x=>steps.append(el("li",null,x)));
  const stageBox=el("div");host.append(steps,stageBox);
  const S=()=>rkmStage();
  function paintSteps(){const s=S();steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});}
  function go(s){rkmSet({s});paintSteps();draw();
    later(()=>{const h=stageBox.firstElementChild;if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60);}
  function draw(){clearAll();stageBox.innerHTML="";[stageQ,stageLand,stageCannon,stageWin][S()]();}

  /* المرحلة 1: متى يبلغ ضغط الهواء على الصاروخ أقصاه؟ */
  function stageQ(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 1: أقصى ضغط"),el("p",null,"صاروخك يصعد ويزيد سرعته، والهواء حوله يرقّ كلما ارتفع. الخط الأزرق سرعته، والبنفسجي كثافة الهواء حوله. المس الرسم لتتنقل في الزمن، ثم اختر اللحظة التي تظن أن ضغط الهواء على الصاروخ يكون فيها أكبر ما يكون."));
    const cv=el("canvas","k90-cv tap");cv.setAttribute("role","img");cv.setAttribute("aria-label","سرعة الصاروخ وكثافة الهواء حوله في أول دقيقتين ونصف من الرحلة");
    const info=el("p","skm-info"),say=el("p","k90-say");say.setAttribute("role","status");
    let t=null,ok=false,tries=0;
    const pick=btn("أقصى ضغط هنا","btn-accent",()=>check());pick.disabled=true;
    c.append(cv,info,row(pick),say);stageBox.append(c);
    const F=fitWatch(cv,()=>230,paint);
    const geo=(w,h)=>{const L=14,R=w-14,T=16,B=h-36;return {L,R,T,B,x:s=>R-(s/RKM_T)*(R-L),y:f=>B-f*(B-T)};};
    const vMax=rkmV(RKM_T),qMax=rkmQ(RKM_TQ);
    function curve(g,G,f,col,w){g.strokeStyle=col;g.lineWidth=w||2.2;g.beginPath();for(let i=0;i<=150;i++){const s=i*RKM_T/150,X=G.x(s),Y=G.y(f(s));i?g.lineTo(X,Y):g.moveTo(X,Y);}g.stroke();}
    function paint(){const {g,w,h}=F(),G=geo(w,h);
      g.fillStyle="#07060f";g.fillRect(0,0,w,h);
      for(let s=0;s<=RKM_T;s+=30){const X=G.x(s);g.strokeStyle="rgba(200,190,255,.13)";g.lineWidth=1;g.beginPath();g.moveTo(X,G.T);g.lineTo(X,G.B);g.stroke();label(g,s?Math.floor(s/60)+":"+String(s%60).padStart(2,"0"):"T+0",X,G.B+16,"#8f88b8",s===0?"right":s===RKM_T?"left":"center");}
      g.strokeStyle="rgba(200,190,255,.35)";g.beginPath();g.moveTo(G.L,G.B);g.lineTo(G.R,G.B);g.stroke();
      curve(g,G,s=>rkmRho(s)/1.225,"#c3a6ff");curve(g,G,s=>rkmV(s)/vMax,"#4fd8ff");
      label(g,"السرعة",G.x(RKM_T)+4,G.y(1)+14,"#4fd8ff","start");label(g,"كثافة الهواء",G.x(0)-4,G.y(1)-4,"#c3a6ff","end");
      if(ok){curve(g,G,s=>rkmQ(s)/qMax*.92,"#ffc857",3);const X=G.x(RKM_TQ),Y=G.y(.92);g.fillStyle="#ffc857";g.beginPath();g.arc(X,Y,5,0,7);g.fill();label(g,"أقصى ضغط",X,Y-10,"#ffd796");}
      if(t!=null){const X=G.x(t);g.strokeStyle=ok?"#4fe3a1":"#ffffff";g.globalAlpha=.85;g.lineWidth=1.6;g.setLineDash([4,4]);g.beginPath();g.moveTo(X,G.T);g.lineTo(X,G.B);g.stroke();g.setLineDash([]);g.globalAlpha=1;
        g.fillStyle="#4fd8ff";g.beginPath();g.arc(X,G.y(rkmV(t)/vMax),4,0,7);g.fill();g.fillStyle="#c3a6ff";g.beginPath();g.arc(X,G.y(rkmRho(t)/1.225),4,0,7);g.fill();}
    }
    paint();
    function readout(){info.textContent=`${rkmClock(t)}: السرعة ${rkmN(Math.round(rkmV(t)))} م/ث، والارتفاع ${rkmN(rkmAlt(t)/1000,1)} كم، والهواء ${Math.round(rkmRho(t)/1.225*100)}% من كثافته عند الأرض.`;}
    cv.addEventListener("click",ev=>{if(ok)return;const r=cv.getBoundingClientRect(),G=geo(r.width,r.height),s=(G.R-(ev.clientX-r.left))/(G.R-G.L)*RKM_T;
      if(s<-5||s>RKM_T+5)return;t=Math.max(0,Math.min(RKM_T,Math.round(s)));pick.disabled=false;readout();paint();});
    function check(){if(t==null||ok)return;tries++;
      if(Math.abs(t-RKM_TQ)<=8){ok=true;rkmSet({q:t});pick.disabled=true;paint();win();return;}
      say.className="k90-say miss";
      say.textContent=(t<RKM_TQ?"مبكر: الهواء ما زال كثيفًا، لكن الصاروخ بطيء، فالضغط سيزيد بعد هذه اللحظة.":"متأخر: الصاروخ سريع، لكن الهواء صار رقيقًا، فالضغط بدأ يقل قبل هذه اللحظة.")+(tries>=3?" تلميح: قرب نهاية الدقيقة الأولى.":"");}
    function win(){
      const qk=qMax/1000;
      say.className="k90-say hit";say.textContent=`صحيح! في نموذجنا يبلغ الضغط أقصاه عند ${rkmClock(RKM_TQ)}، على ارتفاع نحو ${Math.round(rkmAlt(RKM_TQ)/1000)} كم وسرعة نحو ${rkmN(Math.round(rkmV(RKM_TQ)/10)*10)} م/ث.`;
      const box=el("div","mt-q");box.append(el("h3",null,"لماذا تأتي لحظة قصوى؟"),
        el("p",null,"ضغط الهواء على جسم مندفع يسميه المهندسون «الضغط الديناميكي»، وتحسبه ناسا هكذا: نصف كثافة الهواء × مربع السرعة. في أول الرحلة تزيد السرعة والهواء ما زال كثيفًا، فيكبر الضغط. ثم يرقّ الهواء مع الارتفاع أسرع مما يكبر مربع السرعة، فيبدأ الضغط يقل. وبين الحالين لحظة واحدة يكون فيها أكبر ما يكون: «أقصى ضغط»، ويختصرونها Max-Q."),
        el("p",null,`في نموذجنا بلغ نحو ${Math.round(qk)} كيلوباسكال، كأن ثقل ${rkmN(qMax/9810,1)} طن يضغط على كل متر مربع من الصاروخ، وهو يشق الهواء بأسرع من الصوت.`),
        el("p",null,`وفي رحلة أكسيوم 2 الحقيقية جاءت هذه اللحظة عند ${rkmClock(RKM_TQ)}، وتصفها ناسا بأنها لحظة أقصى إجهاد على جسم الصاروخ. ونموذجنا مبسط، ضبطناه ليوافق هذه الرحلة.`),
        row(btn("التالي: أعد المرحلة الأولى ←","btn-accent",()=>go(1))));
      c.append(box);show(box);}
  }

  /* المرحلة 2: أشعل محرك الهبوط في اللحظة المناسبة */
  function stageLand(){
    const L=RKM_L,aLo=rkmAcc(L.lo),aHi=rkmAcc(L.hi),hHi=L.vt*L.vt/(2*aLo),hLo=L.vt*L.vt/(2*aHi);
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 2: أعد المرحلة الأولى"),el("p",null,"انفصلت المرحلة الأولى بعد أن أنفقت معظم وقودها، وهي الآن تسقط نحو منصة الهبوط بسرعة 220 م/ث. أمامك زر واحد: أشعل محرك الهبوط في اللحظة المناسبة. الحاسوب يساعدك قليلًا، فيرفع قوة المحرك أو يخفضها ليصحح توقيتك، لكن هامشه صغير."));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label","المرحلة الأولى تسقط نحو منصة الهبوط");
    const cnt=el("p","skm-info"),say=el("p","k90-say");say.setAttribute("role","status");
    let st=null,fails=0,done=false;
    const drop=btn("أسقط المرحلة ▶","btn-accent",()=>start());
    const fire=btn("أشعل محرك الهبوط!","btn-accent",()=>ignite());fire.disabled=true;
    c.append(cv,cnt,row(drop,fire),say);stageBox.append(c);
    const F=fitWatch(cv,()=>300,paint);
    const geo=(w,h)=>{const T=18,B=h-30;return {T,B,y:a=>B-a/L.h0*(B-T),x:w*.56};};
    function booster(g,G,s){
      const X=G.x,Y=G.y(Math.max(0,s.h)),bw=11,bh=50;
      if(s.boom){g.fillStyle="rgba(255,150,60,.85)";for(let i=0;i<8;i++){g.beginPath();g.arc(X+(i-3.5)*5,G.B-4-((i*37)%19),5+((i*13)%7),0,7);g.fill();}g.fillStyle="rgba(255,240,200,.9)";g.beginPath();g.arc(X,G.B-8,6,0,7);g.fill();return;}
      if(s.burn){const fl=14+Math.random()*12;const gr=g.createLinearGradient(0,Y,0,Y+fl);gr.addColorStop(0,"#fff4c2");gr.addColorStop(.5,"#ffb347");gr.addColorStop(1,"rgba(255,120,40,0)");g.fillStyle=gr;g.beginPath();g.moveTo(X-4.5,Y);g.lineTo(X+4.5,Y);g.lineTo(X,Y+fl);g.fill();}
      g.fillStyle="#e9e5ff";g.fillRect(X-bw/2,Y-bh,bw,bh);g.fillStyle="#2b2745";g.fillRect(X-bw/2,Y-bh,bw,5);g.fillRect(X-bw/2,Y-4,bw,4);
      g.strokeStyle="#8b84ad";g.lineWidth=1.4;g.beginPath();g.moveTo(X-bw/2,Y-bh+4);g.lineTo(X-bw/2-5,Y-bh+1);g.moveTo(X+bw/2,Y-bh+4);g.lineTo(X+bw/2+5,Y-bh+1);g.stroke();
      if(s.legs){g.strokeStyle="#cfc8f0";g.lineWidth=1.8;g.beginPath();g.moveTo(X-bw/2,Y-14);g.lineTo(X-bw/2-8,Y);g.moveTo(X+bw/2,Y-14);g.lineTo(X+bw/2+8,Y);g.stroke();}
    }
    function paint(){const {g,w,h}=F(),G=geo(w,h);
      const sky=g.createLinearGradient(0,0,0,h);sky.addColorStop(0,"#07060f");sky.addColorStop(1,"#14213d");g.fillStyle=sky;g.fillRect(0,0,w,h);
      if(fails>=2&&!done){const y1=G.y(hHi),y2=G.y(hLo);g.fillStyle="rgba(79,227,161,.2)";g.fillRect(16,y1,12,y2-y1);g.strokeStyle="rgba(79,227,161,.8)";g.lineWidth=1;g.strokeRect(16,y1,12,y2-y1);label(g,"أشعل هنا",34,(y1+y2)/2+4,"#4fe3a1","start");}
      g.strokeStyle="rgba(200,190,255,.3)";g.lineWidth=1;g.beginPath();g.moveTo(12,G.T);g.lineTo(12,G.B);g.stroke();
      for(let k=1;k<=6;k++){const Y=G.y(k*1000);g.beginPath();g.moveTo(8,Y);g.lineTo(16,Y);g.stroke();label(g,k+" كم",w-8,Y+4,"#8f88b8","end");}
      g.fillStyle="#1c2b4a";g.fillRect(0,G.B,w,h-G.B);g.fillStyle="#4a4363";g.fillRect(G.x-30,G.B-3,60,5);
      g.strokeStyle="rgba(79,227,161,.8)";g.lineWidth=2;g.beginPath();g.arc(G.x,G.B+12,8,0,7);g.stroke();
      booster(g,G,st||{h:L.h0});
    }
    paint();
    const kmh=v=>rkmN(Math.round(v*3.6));
    function start(){if(st&&st.run)return;say.className="k90-say";say.textContent="";drop.disabled=true;fire.disabled=false;
      st={h:L.h0,v:L.vt,ph:"fall",run:true};let last=0;
      loop(ts=>{const dt=(last?Math.min(.05,(ts-last)/1000)*L.fast:0)*(st.ph==="drop"?3:1);last=ts;
        if(st.ph==="burn"||st.ph==="rise"){st.v-=st.a*dt;}
        if(st.ph==="drop")st.v+=L.g*dt;
        st.h-=st.v*dt;
        if(st.ph==="burn"&&st.v<=0){if(st.res==="ok"||st.h<2){st.h=0;st.v=0;land();return false;}st.ph="rise";st.tr=0;st.hs=st.h;}
        if(st.ph==="rise"){st.tr+=dt;if(st.tr>1.6){st.ph="drop";st.burn=false;}}
        if(st.burn&&st.h<450)st.legs=true;
        if(st.h<=0){st.h=0;if(st.ph==="burn"&&st.res==="ok"&&st.v<3){st.v=0;land();return false;}crash();return false;}
        cnt.textContent=`الارتفاع ${rkmN(Math.round(st.h))} م · السرعة ${rkmN(Math.round(Math.abs(st.v)))} م/ث${st.v<0?" صعودًا":""}${st.burn?` · المحرك ${Math.round(st.f*100)}%`:""}`;
        paint();return true;});
    }
    function ignite(){if(!st||!st.run||st.ph!=="fall")return;fire.disabled=true;
      const hi=st.h,vi=st.v,need=vi*vi/(2*hi);st.hi=hi;st.burn=true;st.ph="burn";
      if(need<aLo){st.res="early";st.a=aLo;st.f=L.lo;}
      else if(need>aHi){st.res="late";st.a=aHi;st.f=L.hi;}
      else{st.res="ok";st.a=need;st.f=(need/L.g+1)/L.tw;}
    }
    function land(){st.run=false;st.burn=false;st.legs=true;done=true;paint();
      cnt.textContent=`الارتفاع 0 م · السرعة 0 م/ث · هبطت`;
      rkmSet({l:{h:Math.round(st.hi),f:Math.round(st.f*100)}});win();}
    function crash(){const vImp=Math.abs(st.v);st.run=false;st.burn=false;st.boom=true;paint();
      cnt.textContent=`اصطدمت بالمنصة بسرعة ${rkmN(Math.round(vImp))} م/ث`;
      fails++;drop.disabled=false;drop.textContent="جرّب من جديد ▶";fire.disabled=true;say.className="k90-say miss";
      say.textContent=(st.res==="early"?`أشعلت مبكرًا، على ارتفاع ${rkmN(Math.round(st.hi))} م. حتى بأدنى قوة للمحرك توقفت المرحلة على ارتفاع ${rkmN(Math.round(st.hs))} م، ثم بدأت ترتفع لأنها لا تستطيع أن تحوم، فأطفأ الحاسوب المحرك وسقطت بسرعة ${kmh(vImp)} كم/س. انتظر أكثر قبل أن تشعل.`
        :st.res==="late"?`تأخرت: أشعلت المحرك على ارتفاع ${rkmN(Math.round(st.hi))} م، وحتى بأقصى قوة اصطدمت المرحلة بالمنصة بسرعة ${kmh(vImp)} كم/س. أشعل أبكر.`
        :`لم تشعل المحرك، فاصطدمت المرحلة بالمنصة بسرعة ${kmh(vImp)} كم/س.`)+(fails===2?" أضفنا على المقياس شريطًا أخضر: أشعل والمرحلة فيه.":"");
      if(fails===2)paint();
    }
    function win(){
      say.className="k90-say hit";say.textContent=`هبطت! أشعلت المحرك على ارتفاع ${rkmN(Math.round(st.hi))} م، فضبط الحاسوب قوته على ${Math.round(st.f*100)}%، فبلغت سرعة المرحلة الصفر عند المنصة تمامًا.`;
      drop.disabled=true;fire.disabled=true;
      const box=el("div","mt-q");box.append(el("h3",null,"لماذا لا تحوم؟"),
        el("p",null,"بعد أن ينفد معظم وقودها تصير المرحلة الأولى خفيفة، ومحرك واحد من محركاتها، حتى في أدنى قوته، يدفع أكثر من وزنها. فلا تستطيع أن تقف في الهواء وتنزل ببطء: إن توقفت فوق الأرض عادت ترتفع."),
        el("p",null,"لهذا تهبط هبوطًا يسميه المهندسون «هوفرسلام»: تشعل محركها في آخر لحظة مناسبة، لتبلغ سرعتها الصفر عند ملامسة الأرض تمامًا. وتبدأ الحرق بنحو 70% من قوة المحرك، فإن كانت أسرع من المتوقع رفعتها، وإن كانت أبطأ خفضتها. وهذا ما فعله الحاسوب معك."),
        el("p",null,"وفي رحلة أكسيوم 2 عادت المرحلة الأولى وهبطت واقفة في منطقة الهبوط 1 بكيب كانافيرال عند T+07:58. وأرقام لعبتنا تقريبية."),
        row(btn("التالي: مدفع نيوتن ←","btn-accent",()=>go(2))));
      c.append(box);show(box);}
  }

  /* المرحلة 3: مدفع نيوتن. ما السرعة التي تجعل القذيفة تدور حول الأرض؟ */
  function stageCannon(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 3: مدفع نيوتن"),el("p",null,"وصلت المرحلة الثانية فوق الهواء. بقي أن تجعلها تدور حول الأرض. تخيّل مدفعًا على قمة جبل ارتفاعه 300 كم، يطلق قذيفته أفقيًا. اختر سرعتها، ثم أطلق: هل تسقط؟ أم تدور حول الأرض؟ أم تفلت منها؟"));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label","الأرض ومدفع على قمة جبل ومسارات القذائف");
    const box2=el("div","bsm-sl"),sl=el("input"),lab=el("p","skm-info"),say=el("p","k90-say");sl.type="range";sl.dir="ltr";sl.min="1";sl.max="12";sl.step="0.1";sl.value="4";sl.setAttribute("aria-label","سرعة القذيفة بالكيلومتر في الثانية");say.setAttribute("role","status");
    box2.append(el("small",null,"12 كم/ث"),sl,el("small",null,"1 كم/ث"));
    let shots=[],cur=null,prog=1,ok=false;
    const fireB=btn("أطلق القذيفة ▶","btn-accent",()=>shoot());
    c.append(cv,box2,lab,row(fireB),say);stageBox.append(c);
    const F=fitWatch(cv,w=>Math.min(w,380),paint);
    const setLab=()=>{const v=+sl.value;lab.textContent=`سرعة القذيفة الأفقية: ${v.toFixed(1)} كم/ث (${rkmN(Math.round(v*3600/100)*100)} كم/س)`;};
    sl.addEventListener("input",setLab);setLab();
    function paint(){const {g,w,h}=F(),cx=w/2,cy=h/2,k=Math.min(w,h)/2/(RKM_RE*2.8),P=([x,y])=>[cx+x*k,cy-y*k];
      g.fillStyle="#07060f";g.fillRect(0,0,w,h);
      let a=7;const r=()=>(a=(a*16807)%2147483647)/2147483647;g.fillStyle="#fff";for(let i=0;i<40;i++){g.globalAlpha=r()*.5+.15;g.fillRect(r()*w,r()*h,1,1);}g.globalAlpha=1;
      const R=RKM_RE*k,eg=g.createRadialGradient(cx-R*.3,cy-R*.3,R*.1,cx,cy,R);eg.addColorStop(0,"#5fb0ff");eg.addColorStop(1,"#1d4f91");g.fillStyle=eg;g.beginPath();g.arc(cx,cy,R,0,7);g.fill();
      g.strokeStyle="rgba(127,211,255,.35)";g.lineWidth=3;g.beginPath();g.arc(cx,cy,R+2,0,7);g.stroke();
      g.fillStyle="#7a6a58";g.beginPath();g.moveTo(cx-10,cy-R+3);g.lineTo(cx,cy-R-14);g.lineTo(cx+10,cy-R+3);g.fill();
      g.fillStyle="#2b2745";g.fillRect(cx-1,cy-R-17,9,4);
      const path=(s,frac,col,wid)=>{const n=Math.max(2,Math.floor(s.pts.length*frac));g.strokeStyle=col;g.lineWidth=wid;g.beginPath();for(let i=0;i<n;i++){const [X,Y]=P(s.pts[i]);i?g.lineTo(X,Y):g.moveTo(X,Y);}g.stroke();return P(s.pts[n-1]);};
      const col=s=>s.kind==="orbit"?"#4fe3a1":s.kind==="esc"?"#ffc857":"#ff8a94";
      shots.forEach(s=>{g.globalAlpha=.3;path(s,1,col(s),1.5);g.globalAlpha=1;});
      if(cur){const [X,Y]=path(cur,prog,col(cur),cur.kind==="orbit"?3:2.4);g.fillStyle="#fff";g.beginPath();g.arc(X,Y,3.2,0,7);g.fill();}
      label(g,"الجبل مكبّر في الرسم",8,h-10,"#8f88b8","start");
    }
    paint();
    function shoot(){if(cur&&prog<1)return;if(cur){shots.push(cur);if(shots.length>4)shots.shift();}
      cur=rkmShot(+sl.value);prog=0;fireB.disabled=true;sl.disabled=true;say.className="k90-say";say.textContent="";
      if(still){prog=1;paint();res();return;}
      let t0=0;const dur=cur.kind==="fall"?1400:2600;
      loop(ts=>{if(!t0)t0=ts;prog=Math.min(1,(ts-t0)/dur);paint();if(prog>=1){res();return false;}return true;});}
    function res(){fireB.disabled=false;sl.disabled=ok;const s=cur;
      if(s.kind==="fall"){say.className="k90-say miss";say.textContent=s.dist<3000?`سقطت القذيفة على بُعد ${rkmN(s.dist)} كم من الجبل. زد السرعة.`:`قطعت القذيفة ${rkmN(s.dist)} كم حول الأرض قبل أن تسقط! أنت قريب، زد السرعة قليلًا.`;return;}
      if(s.kind==="esc"){say.className="k90-say miss";say.textContent="أفلتت القذيفة من جاذبية الأرض وانطلقت بعيدًا! هذه سرعة الإفلات. أبطئ قليلًا لتبقى في المدار.";return;}
      const min=Math.round(s.T/60);
      if(!ok){ok=true;rkmSet({o:{v:+s.v.toFixed(1),m:min}});}
      say.className="k90-say hit";say.textContent=`دارت القذيفة حول الأرض ولم تسقط! كل دورة تستغرق ${arN(min,RKM_MIN)}${s.e<.03?"، ومدارها شبه دائري":""}.`;
      if(!c.querySelector(".mt-q"))win();}
    function win(){
      const vc=Math.sqrt(RKM_MU/RKM_R0);
      const box=el("div","mt-q");box.append(el("h3",null,"المدار: سقوط لا ينتهي"),
        el("p",null,"هذه تجربة تخيلها نيوتن: مدفع على قمة جبل عالٍ جدًا. كلما زادت سرعة القذيفة سقطت أبعد، حتى تصير سرعتها كبيرة بحيث ينحني مسارها بقدر انحناء الأرض، فتظل تسقط ولا تبلغ الأرض أبدًا. هذا هو المدار."),
        el("p",null,`على ارتفاع 300 كم يحتاج المدار الدائري نحو ${vc.toFixed(1)} كم/ث، أي نحو ${rkmN(Math.round(vc*3.6)*1000)} كم في الساعة، وتقول ناسا إن الصاروخ يجب أن يبلغ بمركبته نحو 30 ألف كم في الساعة. ولو زادت السرعة إلى 11.2 كم/ث من سطح الأرض لأفلتت المركبة من جاذبيتها، وفوق الجبل تكفي أقل من ذلك قليلًا.`),
        el("p",null,"لهذا لا يصعد الصاروخ إلى الأعلى فقط: معظم عمله أن يميل ويسرع أفقيًا. وفي رحلة أكسيوم 2 انطفأ محرك المرحلة الثانية عند T+08:47 بعد أن بلغت الكبسولة سرعة مدارها. وجبلنا خيالي وضعناه فوق الهواء كي لا يبطئ القذيفة."),
        row(btn("افتح بطاقة الإطلاق ←","btn-accent",()=>go(3))));
      c.append(box);show(box);}
  }

  function stageWin(){
    const d=rkmGet(),c=el("div","k90-card k90-win");
    c.append(el("p","kick","أنجزت المهمة"),rkmBig("إلى المدار"),el("p",null,"قدت صاروخك من المنصة إلى المدار: عبر لحظة أقصى ضغط، وعادت مرحلته الأولى سالمة إلى المنصة، ودارت مرحلته الثانية حول الأرض."));
    const file=el("div","k90-card k90-file"),ul=el("ul");file.append(el("h2",null,"بطاقة الإطلاق"),ul);
    const li=(k,v)=>{const x=el("li");x.append(el("b",null,k+": "),v);ul.append(x);};
    li("أقصى ضغط",`بعد ${RKM_TQ} ثانية من الإطلاق، كما في أكسيوم 2${d.q!=null?`، واخترت أنت الثانية ${d.q}`:""}.`);
    if(d.l)li("الهبوط",`أشعلت المحرك على ارتفاع ${rkmN(d.l.h)} م، بقوة ${d.l.f}%.`);
    if(d.o)li("المدار",`${d.o.v} كم/ث، ودورة كل ${arN(d.o.m,RKM_MIN)}.`);
    file.append(el("p","muted k90-src","نماذج اللعبة مبسطة وأرقامها تقريبية، ومواعيد الرحلة من تغطية رحلة أكسيوم 2."));
    const src=el("p","k90-src");src.innerHTML=`المصادر: <a href="https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/dynamic-pressure" target="_blank" rel="noopener">ناسا: الضغط الديناميكي</a> · <a href="https://www.nasa.gov/blogs/commercialcrew/2023/08/26/rocket-reaches-max-q/" target="_blank" rel="noopener">ناسا: الصاروخ يبلغ أقصى ضغط</a> · <a href="https://spaceflightnow.com/2023/05/21/falcon-9-ax-2-launch-coverage/" target="_blank" rel="noopener">Spaceflight Now: رحلة أكسيوم 2</a> · <a href="https://everydayastronaut.com/starships-belly-flop-maneuver/" target="_blank" rel="noopener">إيفري داي أسترونوت: كيف تهبط فالكون 9</a> · <a href="https://science.nasa.gov/learn/basics-of-space-flight/chapter3-4" target="_blank" rel="noopener">ناسا: أساسيات رحلات الفضاء، مدفع نيوتن</a> · <a href="https://howthingsfly.si.edu/media/newtons-cannon" target="_blank" rel="noopener">متحف سميثسونيان: مدفع نيوتن</a> · <a href="https://nssdc.gsfc.nasa.gov/planetary/factsheet/" target="_blank" rel="noopener">ناسا: جدول بيانات الكواكب</a>`;
    file.append(src);
    const acts=el("div","k90-row"),sh=el("button","btn btn-accent","شارك بطاقتك");sh.type="button";
    sh.onclick=async()=>{const text="أوصلت صاروخي إلى المدار وأعدت مرحلته الأولى إلى المنصة في «مهمة الإطلاق» على أفق 🚀 جرّبها:",url="https://ufuq-ai.github.io/#rocket";
      if(navigator.share){try{await navigator.share({title:"تشريح الصاروخ",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا النص، الصقه حيث تشاء.");}catch(_){toast("تعذّر النسخ.");}};
    const ws=el("a","btn btn-ghost","ابنِ صاروخك في الورشة ←");ws.href="#build";
    acts.append(sh,ws);
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>{go(0);};
    file.append(acts,again);stageBox.append(c,file);}
  paintSteps();draw();
  return {stop:clearAll};
}
const rkmBig=t=>{const b=el("p","k90-big",t);b.style.direction="rtl";return b;};
const RKM_MIN=["دقيقة واحدة","دقيقتين","دقائق","دقيقة"];
/* شهادة ورشة الصواريخ: تظهر بعد إنجاز المهمات الست */
const RW_STARW=["نجمة واحدة","نجمتان","نجوم","نجمة"];
function rwCert(box,S){
  box.replaceChildren();if(!RW_MISSIONS.every(m=>(S.stars[m.id]||0)>0))return;
  const tot=RW_MISSIONS.reduce((a,m)=>a+(S.stars[m.id]||0),0),max=RW_MISSIONS.length*3;
  const c=el("div","k90-card k90-win");
  c.append(el("p","kick","شهادة مهندس صواريخ"),rkmBig(`${tot} من ${max} ★`),
    el("p",null,tot===max?"أنجزت المهمات الست بالنجوم كلها: صواريخك تصل، وخفيفة أيضًا. هذا عمل مهندس حقيقي!":`أنجزت المهمات الست! وتنقصك ${arN(max-tot,RW_STARW)} لتجمعها كلها، فابنِ صواريخ أخف.`));
  const sh=el("button","btn btn-accent","شارك شهادتك");sh.type="button";
  sh.onclick=async()=>{const text=`أنجزت مهمات ورشة الصواريخ الست في أفق بـ ${tot} من ${max} نجمة 🚀 جرّبها:`,url="https://ufuq-ai.github.io/#build";
    if(navigator.share){try{await navigator.share({title:"ورشة الصواريخ",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
    try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا النص، الصقه حيث تشاء.");}catch(_){toast("تعذّر النسخ.");}};
  const r=el("div","k90-row");r.append(sh);c.append(r);box.append(c);
}
'''+JS_OLD
P=[(JS_OLD,JS_NEW)]
P.append(('.lab-cta{display:grid;','.rw .rw-cert{padding:0;gap:0}.rw-cert:empty{display:none}\n.lab-cta{display:grid;'))
P.append(('الصاروخ الذي حمل ريانة برناوي وعلي القرني إلى محطة الفضاء الدولية.</p>\n  </div></section>\n  <section class="wrap rk">','الصاروخ الذي حمل ريانة برناوي وعلي القرني إلى محطة الفضاء الدولية. ثم قُد صاروخك في «مهمة الإطلاق» من المنصة إلى المدار.</p>\n    <button class="btn btn-ghost skm-go" id="rk-go" type="button">ابدأ مهمة الإطلاق ↓</button>\n  </div></section>\n  <section class="wrap k90 skm" id="rk-m"></section>\n  <section class="wrap rk">'))
P.append(('  labOff=()=>{clearInterval(timer);};','  const rkm=rkMission($("#rk-m")); /* 2.16 */\n  $("#rk-go").onclick=()=>{const h=$("#rk-m");if(h)h.scrollIntoView({behavior:eggStill()?"auto":"smooth",block:"start"});};\n  labOff=()=>{clearInterval(timer);rkm.stop();};'))
P.append(('<div class="rw-missions" id="rw-missions" role="group" aria-label="المهمات"></div>','<div class="rw-missions" id="rw-missions" role="group" aria-label="المهمات"></div>\n    <div class="k90 rw-cert" id="rw-cert"></div>'))
P.append(('    f.onclick=()=>{S.mission="free";sel=null;save();all();};box.append(f);\n','    f.onclick=()=>{S.mission="free";sel=null;save();all();};box.append(f);\n    rwCert($("#rw-cert"),S); /* 2.16 */\n'))
P.append(('$("#rw-missions").hidden=true;','$("#rw-missions").hidden=true;$("#rw-cert").hidden=true;'))
P.append(('$("#rw-missions").hidden=false;','$("#rw-missions").hidden=false;$("#rw-cert").hidden=false;'))
P.append(('    box.append(row);\n    box.scrollIntoView(','    if(M.id!=="free"&&sc.ok&&RW_MISSIONS.every(m=>(S.stars[m.id]||0)>0)){const cb=el("button","btn btn-ghost","شهادة مهندس صواريخ ↑");cb.type="button";cb.onclick=()=>{back.onclick();const c=$("#rw-cert");if(c)c.scrollIntoView({block:"start"});};row.append(cb);} /* 2.16 */\n    box.append(row);\n    box.scrollIntoView('))
P.append(('rocketCta("جرّبها بنفسك","تشريح الصاروخ","اضغط أي جزء من صاروخ فالكون 9 لتعرف وظيفته، وتابع رحلة ريانة برناوي وعلي القرني دقيقة بدقيقة.")','rocketCta("جرّبها بنفسك","تشريح الصاروخ","اضغط أي جزء من صاروخ فالكون 9 لتعرف وظيفته، ثم قُد صاروخك في «مهمة الإطلاق»: عبر أقصى ضغط، وأعد مرحلته الأولى إلى المنصة، وأوصله إلى المدار.")'))
P.append(('rocketCta("جديد","تشريح الصاروخ","أجزاء صاروخ فالكون 9 ووظيفة كل جزء، ورحلة أكسيوم 2 دقيقة بدقيقة، ولماذا للصواريخ مراحل.")','rocketCta("مهمة جديدة","تشريح الصاروخ","أجزاء صاروخ فالكون 9 ووظيفة كل جزء، ثم «مهمة الإطلاق»: متى يبلغ ضغط الهواء أقصاه؟ وكيف تعود المرحلة الأولى إلى المنصة؟ وما السرعة التي تجعلك تدور حول الأرض؟")'))
P.append(('الإصدار 2.15 · آخر تحديث 16 ديسمبر 2026','الإصدار 2.16 · آخر تحديث 16 ديسمبر 2026'))
P.append((' {v:"2.15",date:"2026-12-16",title:"مهمة المسبار",items:[',' {v:"2.16",date:"2026-12-16",title:"مهمة الإطلاق",items:["«تشريح الصاروخ» صارت فيها «مهمة الإطلاق» من ثلاث مراحل: «أقصى ضغط» تختار فيها اللحظة التي يبلغ فيها ضغط الهواء على الصاروخ أقصاه، و«أعد المرحلة الأولى» تشعل فيها محرك الهبوط في اللحظة المناسبة، و«مدفع نيوتن» تختار فيها سرعة القذيفة حتى تدور حول الأرض.","بعد كل مرحلة شرح قصير بمصادره: ناسا، وتغطية رحلة أكسيوم 2، وسميثسونيان. وفي الختام «بطاقة الإطلاق» تشاركها.","«ورشة الصواريخ» صارت تمنحك «شهادة مهندس صواريخ» حين تنجز مهماتها الست، بعدد نجومك من 18."]},\n {v:"2.15",date:"2026-12-16",title:"مهمة المسبار",items:['))
edit('src/ai-horizon.html',P)
# النسخة الإنجليزية تحذف بطاقة الصاروخ من صفحة الموضوع، فنحدّث النص الذي تبحث عنه
edit('src/en/ui.py',[('اضغط أي جزء من صاروخ فالكون 9 لتعرف وظيفته، وتابع رحلة ريانة برناوي وعلي القرني دقيقة بدقيقة.")','اضغط أي جزء من صاروخ فالكون 9 لتعرف وظيفته، ثم قُد صاروخك في «مهمة الإطلاق»: عبر أقصى ضغط، وأعد مرحلته الأولى إلى المنصة، وأوصله إلى المدار.")')])
