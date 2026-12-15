# 2.14 «مهمة الراصد» (16 ديسمبر 2026): الترقية السابعة، لصفحة «سماء الليلة» (#sky).
# مهمة من ثلاث مراحل تحت الخريطة، تأخذ مدينة الزائر وتاريخ الليلة من الصفحة:
# 1) «من يتلألأ؟»: سماء المدينة في جهة ألمع كوكب يُرى الليلة، والنجوم ترتجف والكوكب ثابت؛ المس الكوكب. زر «من الفضاء» يوقف التلألؤ.
# 2) «قِس بقبضتك»: ضع قبضات فوق بعضها من الأفق حتى الكوكب (القبضة نحو 10 درجات).
# 3) «يوم التقابل»: المدارات من فوق بعناصر JPL، وحرّك الزمن حتى تقف الأرض بين الشمس وكوكب خارجي.
# المصادر: JPL (المواقع التقريبية)، مرصد هونغ كونغ (التلألؤ)، timeanddate وشبكة السماء الليلية في ناسا (قياس السماء باليد)، المرصد الملكي في غرينتش (التقابل).
# لا يُحفظ إلا رقم المرحلة (ufuq-sk2). يُطبَّق بعد patch147 (2.13).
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
CSS_NEW=r'''/* 2.14: «مهمة الراصد» في #sky */
.sk-top{padding-bottom:0}
.skm{padding-block:14px 0;scroll-margin-top:72px;gap:12px}
.skm+.sk{padding-top:14px}
.skm>.kick{margin:0}
.skm .skm-h{font-family:var(--f-display);font-size:clamp(1.2rem,3.6vw,1.45rem);margin:0;color:var(--fg)}
.skm .k90-steps{grid-template-columns:repeat(3,minmax(0,1fr))}
.skm .k90-card,.skm .mt-q{scroll-margin-top:72px}
.skm-cnt{margin:10px 0 0!important;font-variant-numeric:tabular-nums;color:#ffd796}
.skm-info{margin:10px 0 0!important;font-size:.92rem;line-height:1.8}
.skm-hand{margin:6px 0 10px;padding-inline-start:20px;display:flex;flex-direction:column;gap:4px;line-height:1.8}
.page-head .skm-go{margin-top:12px}
'''+CSS_OLD
JS_OLD='function renderLab(){\n'
JS_NEW=r'''/* 2.14: «مهمة الراصد» في صفحة «سماء الليلة»: تمييز الكوكب بضوئه الثابت، ثم قياس ارتفاعه بقبضة اليد، ثم البحث عن يوم «التقابل» في مدارات حقيقية */
function skmGet(){const v=store.get("ufuq-sk2",{});return v&&typeof v==="object"?v:{};}
function skmSet(o){store.set("ufuq-sk2",Object.assign(skmGet(),o));}
function skmStage(){return Math.max(0,Math.min(3,+skmGet().s||0));}
const SKM_ORDER=["venus","jupiter","mars","saturn","mercury"];
const SKM_KM={mercury:4879,venus:12104,mars:6792,jupiter:142984,saturn:120536};
const SKM_SYN={mars:780,jupiter:399,saturn:378};
const skmDays=n=>{const r=n%100;return n===1?"يوم واحد":n===2?"يومين":r>=3&&r<=10?n+" أيام":r>=11?n+" يومًا":n+" يوم";};
const skmDeg=n=>{const r=n%100;return n+(r>=3&&r<=10?" درجات":" درجة");};
const skmDate=t=>new Date(t).toLocaleDateString("ar-u-nu-latn",{day:"numeric",month:"long",year:"numeric",timeZone:"UTC"});
/* زاوية الكوكب عن الشمس على دائرة البروج كما نراها من الأرض: موجبة إذا كان شرق الشمس (يُرى مساءً) */
function skmElong(p,ms){const T=(skJD(ms)-2451545)/36525,g=skHelio("earth",T),h=skHelio(p,T),lp=Math.atan2(h[1]-g[1],h[0]-g[0]),ls=Math.atan2(-g[1],-g[0]);let d=(lp-ls)/SK_D;d=((d%360)+540)%360-180;return d;}
function skmWhen(d){const a=Math.abs(d);return a<18?"قريب جدًا من الشمس، فيضيع في وهجها":a>150?"يُرى طوال الليل تقريبًا":d>0?(a>90?"يُرى من المساء حتى ما بعد منتصف الليل":"يُرى في المساء بعد الغروب"):(a>90?"يُرى من بعد منتصف الليل حتى الفجر":"يُرى قبل الفجر");}
/* ctx: {A,lat,lon,cn,date,next} من حسابات الصفحة. لا يُحفظ إلا رقم المرحلة */
function skMission(host){
  const still=eggStill();let ctx=null,timers=[],stops=[];
  const clearAll=()=>{timers.forEach(clearTimeout);timers=[];stops.forEach(f=>f());stops=[];};
  const later=(f,ms)=>timers.push(setTimeout(f,ms));
  const row=(...b)=>{const r=el("div","k90-row");r.append(...b);return r;};
  const btn=(t,cls,f)=>{const b=el("button","btn "+(cls||"btn-ghost"),t);b.type="button";b.onclick=f;return b;};
  function fitWatch(cv,hf,paint){let F=null;const get=()=>F||(F=k90Fit(cv,hf(k90W(cv))));const ro=new ResizeObserver(()=>{if(F&&Math.abs(F.w-k90W(cv))>2){F=null;paint();}});ro.observe(cv.parentElement);stops.push(()=>ro.disconnect());return get;}
  host.append(el("span","kick","مهمة الراصد"),el("h2","skm-h",""));
  const steps=el("ol","k90-steps");["من يتلألأ؟","قِس بقبضتك","يوم التقابل"].forEach(x=>steps.append(el("li",null,x)));
  const stageBox=el("div");host.append(steps,stageBox);
  const S=()=>skmStage();
  function paintSteps(){const s=S();steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});}
  function go(s){skmSet({s});paintSteps();clearAll();draw();
    later(()=>{const h=stageBox.firstElementChild;if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60);}
  const vis=()=>ctx?ctx.A.planets.filter(x=>x.best):[];
  const tgt=()=>{const v=vis();return SKM_ORDER.map(p=>v.find(x=>x.p===p)).find(Boolean)||null;};
  const outer=()=>{const t=tgt();if(t&&SKM_SYN[t.p])return t.p;const o=vis().find(x=>SKM_SYN[x.p]);return o?o.p:"jupiter";};
  function draw(){clearAll();stageBox.innerHTML="";host.querySelector(".skm-h").textContent=ctx?`ليلة رصد في ${ctx.cn}`:"ليلة رصد";
    if(!ctx)return;
    if(S()<2&&!tgt()){const c=el("div","k90-card");c.append(el("h2",null,"لا كوكب يُرى في هذه الليلة"),el("p",null,`لا يرتفع أي كوكب في ظلام هذه الليلة فوق أفق ${ctx.cn} بما يكفي لرؤيته. جرّب الليلة التالية، أو تاريخًا آخر في الأعلى.`),row(btn("جرّب الليلة التالية","btn-accent",()=>ctx.next())));stageBox.append(c);return;}
    [stageTwinkle,stageFist,stageOpp,stageWin][S()]();}
  /* مشهد الأفق في جهة الكوكب ساعة أفضل رؤية له */
  function scene(x){
    const t=x.best.t,{lat,lon}=ctx,az0=x.best.az,alt0=x.best.alt,vMax=Math.max(40,Math.min(90,Math.ceil((alt0+14)/10)*10));
    const R=mulberry32(Math.round(t/6e4)%100000+7),deco=[...Array(70)].map(()=>[R(),R(),.5+R()*.8,.3+R()*.45,R()*7,3+R()*5,5+R()*6]);
    const map=(alt,az,w,h)=>{const k=(h-34)/vMax;let d=((az-az0+540)%360)-180;return [w/2+d*k,h-26-alt*k];};
    const bodies=[];
    for(const [n,ra,dec,s] of SK_STARS){const q=skHoriz({ra:ra*15*SK_D,dec:dec*SK_D},t,lat,lon);if(q.alt>1)bodies.push({k:"s",n,alt:q.alt,az:q.az,r:s*.62,c:"#fff",ph:R()*7,f1:4+R()*5,f2:6+R()*7});}
    for(const p of Object.keys(SK_P)){const q=skAltAz(p,t,lat,lon);if(q.alt>1)bodies.push({k:"p",p,n:SK_P[p].n,alt:q.alt,az:q.az,r:1.9,c:SK_P[p].c});}
    const m=skAltAz("moon",t,lat,lon);if(m.alt>1)bodies.push({k:"m",n:"القمر",alt:m.alt,az:m.az,r:7,c:"#f1ead2"});
    return {t,az0,alt0,vMax,deco,map,bodies};
  }
  function paintScene(g,w,h,sc,o){
    const sky=g.createLinearGradient(0,0,0,h);sky.addColorStop(0,"#05050f");sky.addColorStop(.75,"#0d0b24");sky.addColorStop(1,"#1c1638");g.fillStyle=sky;g.fillRect(0,0,w,h);
    const tw=o.tw||0,now=o.time||0;
    sc.deco.forEach(([x,y,r,a,ph,f1,f2])=>{const yy=y*(h-40),low=yy/(h-40),v=tw?Math.sin(now*f1+ph)*Math.sin(now*f2*1.3+ph*2):0;g.globalAlpha=Math.max(.05,Math.min(1,a*(1+tw*(.5+.5*low)*v)));g.fillStyle="#dfe4ff";g.beginPath();g.arc(x*w,yy,r,0,7);g.fill();});
    g.globalAlpha=1;
    for(const b of sc.bodies){const [x,y]=sc.map(b.alt,b.az,w,h);if(x<-10||x>w+10||y<-10)continue;b.x=x;b.y=y;
      if(b.k==="m"){const gr=g.createRadialGradient(x,y,0,x,y,b.r*2.4);gr.addColorStop(0,"rgba(241,234,210,.95)");gr.addColorStop(.4,"rgba(241,234,210,.5)");gr.addColorStop(1,"rgba(241,234,210,0)");g.fillStyle=gr;g.beginPath();g.arc(x,y,b.r*2.4,0,7);g.fill();g.fillStyle="#f1ead2";g.beginPath();g.arc(x,y,b.r,0,7);g.fill();continue;}
      let a=1,col=b.c;
      if(b.k==="s"&&tw){const amp=tw*(.35+.65*(1-Math.min(b.alt,90)/90)),v=Math.sin(now*b.f1+b.ph)*Math.sin(now*b.f2+b.ph*1.7);a=Math.max(.08,Math.min(1,.8+amp*v*1.1));if(b.alt<25){const c=Math.sin(now*b.f2*.9+b.ph);col=c>.45?"#ffd2c4":c<-.45?"#c8dcff":"#fff";}}
      g.globalAlpha=a;g.fillStyle=col;g.shadowColor=col;g.shadowBlur=6;g.beginPath();g.arc(x,y,b.r,0,7);g.fill();g.shadowBlur=0;g.globalAlpha=1;
      if(o.label&&(b.k==="p"&&(o.label==="all"||o.label===b.p))){g.fillStyle="#ffd796";g.font="12px system-ui,sans-serif";g.textAlign="center";g.fillText(b.n,Math.min(w-30,Math.max(30,x)),y-11);}}
    g.fillStyle="#08070f";g.beginPath();g.moveTo(0,h);const R2=mulberry32(5);let yy=h-24;for(let x=0;x<=w;x+=8){yy=h-24-(R2()<.3?R2()*9:R2()*3);g.lineTo(x,yy);}g.lineTo(w,h);g.closePath();g.fill();
    g.strokeStyle="rgba(200,190,255,.25)";g.beginPath();g.moveTo(0,h-26);g.lineTo(w,h-26);g.stroke();
    g.fillStyle="rgba(200,195,230,.75)";g.font="11px system-ui,sans-serif";g.textAlign="center";g.fillText(skDir(sc.az0),w/2,h-8);}
  /* المرحلة 1: الكوكب لا يتلألأ */
  function stageTwinkle(){
    const x=tgt(),sc=scene(x),c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 1: من يتلألأ؟"),el("p",null,`هذه سماء ${ctx.cn} في جهة ${skDir(sc.az0)} الساعة ${skTime(sc.t)}، وفيها نجوم وكوكب واحد على الأقل. راقبها لحظات: كل ما يرتجف ضوؤه نجم، والكوكب ضوؤه ثابت. المس الكوكب.`));
    const cv=el("canvas","k90-cv tap");cv.setAttribute("role","img");cv.setAttribute("aria-label",`سماء ${ctx.cn} الليلة: نجوم تتلألأ وكوكب ثابت الضوء`);
    const tg=el("div","mt-tog"),say=el("p","k90-say");say.setAttribute("role","status");
    let air=1,found=null,tries=0,raf=0,iv=0;
    const paintTg=()=>{tg.replaceChildren();[[1,"من الأرض"],[0,"من الفضاء (بلا هواء)"]].forEach(([v,t])=>{const b=btn(t,"mt-tb",()=>{air=v;paintTg();if(!v){say.className="k90-say";say.textContent="بلا هواء لا يتلألأ شيء: النجوم والكواكب كلها ثابتة. الذي يجعل النجوم ترتجف هو هواء الأرض المتحرك.";}else say.textContent="";});b.setAttribute("aria-pressed",String(air===v));tg.append(b);});};
    const next=row(btn("التالي: قِس ارتفاعه بقبضتك ←","btn-accent",()=>go(1)));next.hidden=true;
    c.append(cv,tg,el("small","muted md-scale","مواقع النجوم اللامعة والكواكب والقمر محسوبة لليلة ومدينتك، أما النجوم الخافتة فللتوضيح."),say,next);stageBox.append(c);paintTg();
    const F=fitWatch(cv,()=>270,()=>frame(performance.now()));
    function frame(n){const {g,w,h}=F();paintScene(g,w,h,sc,{tw:air?.75:0,time:n/1000,label:found?found.p:null});}
    if(still){iv=setInterval(()=>frame(performance.now()),260);stops.push(()=>clearInterval(iv));}
    else{const loop=n=>{frame(n);raf=requestAnimationFrame(loop);};raf=requestAnimationFrame(loop);stops.push(()=>cancelAnimationFrame(raf));}
    frame(performance.now());
    cv.addEventListener("click",ev=>{if(found)return;const r=cv.getBoundingClientRect(),px=ev.clientX-r.left,py=ev.clientY-r.top;
      const near=sc.bodies.filter(b=>b.x!=null).map(b=>[b,Math.hypot(px-b.x,py-b.y)]).sort((a,b)=>a[1]-b[1])[0];
      if(near&&near[1]<24&&near[0].k==="p"){found=near[0];win();return;}
      tries++;say.className="k90-say miss";
      if(near&&near[1]<24&&near[0].k==="m")say.textContent="هذا القمر. هو أيضًا لا يتلألأ لأنه قرص كبير، لكننا نبحث عن الكوكب.";
      else if(near&&near[1]<20)say.textContent=`هذا نجم «${near[0].n}». راقبه: ضوؤه يرتجف${air?"":" من الأرض"}. ابحث عن نقطة ضوؤها ثابت لا يتغير.`;
      else say.textContent=tries>=3?`تلميح: الكوكب قرب وسط الصورة، على ارتفاع ${skmDeg(Math.round(sc.alt0))} تقريبًا فوق الأفق.`:"لا شيء هنا. ابحث عن نقطة ضوؤها ثابت بين النقاط المرتجفة.";});
    function win(){const p=found.p,P=SK_P[p],dist=skPlanet(p,sc.t).dist,ang=206265*SKM_KM[p]/(dist*1.495979e8);
      say.className="k90-say hit";say.textContent=`${p==="venus"?"وجدتها! هذه":"وجدته! هذا"} «${P.n}»، في جهة ${skDir(found.az)} على ارتفاع ${skmDeg(Math.round(found.alt))}.`;
      const box=el("div","mt-q");box.append(el("h3",null,"لماذا لا يتلألأ؟"),
        el("p",null,"النجم بعيد جدًا، فيصلنا نوره من نقطة واحدة. وحين تحرف طبقات الهواء المتحركة هذا الشعاع الواحد بعيدًا عن عينك يختفي النجم لحظة، ثم يعود حين ينحرف الشعاع نحوك، فتراه يرتجف. وكلما اقترب النجم من الأفق مرّ نوره في هواء أكثر، فزاد ارتجافه."),
        el("p",null,`أما الكوكب فقريب، فيبدو قرصًا صغيرًا يصلك منه ضوء من نقاط كثيرة، فإذا انحرف بعضه بقي غيره، فيبقى ضوؤه ثابتًا. قرص «${P.n}» الليلة يبدو بعرض ${ang<10?ang.toFixed(1)+" ثانية":Math.round(ang)+(Math.round(ang)%100>=3&&Math.round(ang)%100<=10?" ثوانٍ":" ثانية")} قوسية تقريبًا، وتراه قرصًا بمنظار صغير، أما النجم فيبقى نقطة.`),
        row(btn("التالي: قِس ارتفاعه بقبضتك ←","btn-accent",()=>go(1))));
      next.remove();c.append(box);later(()=>{if(box.scrollIntoView)box.scrollIntoView({behavior:still?"auto":"smooth",block:"nearest"});},60);}
  }
  /* المرحلة 2: قِس الارتفاع بقبضة اليد */
  function stageFist(){
    const x=tgt(),sc=scene(x),P=SK_P[x.p],a=x.best.alt,c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 2: قِس بقبضتك"),el("p",null,`الراصدون يقيسون ارتفاع الأجرام بأيديهم: مدّ ذراعك واضمم قبضتك، فعرضها يغطي نحو 10 درجات من السماء. ضع قبضات فوق بعضها من الأفق حتى تصل إلى «${P.n}».`));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label",`قبضات يد فوق بعضها من الأفق نحو ${P.n}`);
    const say=el("p","k90-say"),cnt=el("p","skm-cnt");say.setAttribute("role","status");
    let n=0,ok=false;
    const fz=["لا قبضات بعد","قبضة واحدة = 10 درجات","قبضتان = 20 درجة"];
    const upd=()=>{cnt.textContent=n<3?fz[n]:`${n} قبضات = ${n*10} درجة`;paint();};
    const minus=btn("− قبضة","mt-tb",()=>{if(ok||n<=0)return;n--;upd();}),plus=btn("+ قبضة","mt-tb",()=>{if(ok||n*10>=sc.vMax)return;n++;upd();});
    const chk=btn("وصلت إلى الكوكب","btn-accent",()=>{if(ok)return;
      if(n<1){say.className="k90-say miss";say.textContent="ضع أول قبضة على الأفق.";return;}
      if(Math.abs(n*10-a)<10){ok=true;win();return;}
      say.className="k90-say miss";say.textContent=n*10<a?`«${P.n}» أعلى من قبضاتك. زد قبضة.`:`تجاوزت «${P.n}». أنقص قبضة.`;});
    const tg=el("div","mt-tog");tg.append(minus,plus);
    c.append(cv,tg,cnt,row(chk),say);stageBox.append(c);
    const F=fitWatch(cv,()=>300,paint);
    function fist(g,x,y,s){g.save();g.translate(x,y);g.fillStyle="rgba(255,215,150,.13)";g.strokeStyle="rgba(255,215,150,.85)";g.lineWidth=1.3;
      const W=s*.95,H=s*.92;g.beginPath();g.roundRect?g.roundRect(-W/2,-H,W,H,s*.2):g.rect(-W/2,-H,W,H);g.fill();g.stroke();
      g.strokeStyle="rgba(255,215,150,.5)";for(let i=1;i<4;i++){g.beginPath();g.moveTo(-W/2+W*.12,-H+H*i/4);g.lineTo(W/2-W*.18,-H+H*i/4);g.stroke();}
      g.beginPath();g.moveTo(W/2-W*.18,-H*.95);g.lineTo(W/2-W*.18,-H*.08);g.stroke();g.restore();}
    function paint(){const {g,w,h}=F();paintScene(g,w,h,sc,{label:x.p});
      const k=(h-34)/sc.vMax,[px]=sc.map(a,x.best.az,w,h),fx=Math.max(30,Math.min(w-30,px));
      for(let i=0;i<n;i++)fist(g,fx,h-26-i*10*k,10*k);
      if(ok){const [qx,qy]=sc.map(a,x.best.az,w,h);g.strokeStyle="#4fe3a1";g.lineWidth=1.5;g.beginPath();g.arc(qx,qy,9,0,7);g.stroke();}}
    upd();
    function win(){const fs=`نحو ${skmDeg(Math.round(a))} فوق الأفق، أي ${(a/10).toFixed(1).replace(/\.0$/,"")} قبضة تقريبًا`;
      say.className="k90-say hit";say.textContent=`صحيح! «${P.n}» الساعة ${skTime(x.best.t)} ${x.p==="venus"?"ترتفع":"يرتفع"} ${fs}، في جهة ${skDir(x.best.az)}.`;paint();
      const box=el("div","mt-q");box.append(el("h3",null,"يدك مسطرة للسماء"),
        el("ul","skm-hand"),el("p",null,"جرّبها الليلة: قف في مكان مفتوح، وواجه الجهة، ثم ضع قبضاتك فوق بعضها من الأفق. الكوكب الذي تجده هناك بضوء ثابت لا يتلألأ هو ضيفك."),
        row(btn("التالي: يوم التقابل ←","btn-accent",()=>go(2))));
      const ul=box.querySelector(".skm-hand");[["الخنصر","نحو درجة واحدة، وعرض البدر نصف خنصرك"],["ثلاث أصابع","نحو 5 درجات"],["القبضة","نحو 10 درجات"],["الشبر (من الإبهام إلى الخنصر)","نحو 25 درجة"]].forEach(([k,v])=>{const li=el("li");li.append(el("b",null,k+": "),v);ul.append(li);});
      c.append(box);later(()=>{if(box.scrollIntoView)box.scrollIntoView({behavior:still?"auto":"smooth",block:"nearest"});},60);}
  }
  /* المرحلة 3: ابحث عن يوم التقابل في المدارات */
  function stageOpp(){
    const p=outer(),P=SK_P[p],syn=SKM_SYN[p],t0=ctx.A.night.set+(ctx.A.night.rise-ctx.A.night.set)/2,c=el("div","k90-card");
    const el0=[];for(let d=0;d<=syn+20;d++)el0.push(Math.abs(skmElong(p,t0+d*864e5)));
    let opp=0;for(let d=1;d<el0.length-1;d++){if(el0[d]>170&&el0[d]>=el0[d-1]&&el0[d]>=el0[d+1]){opp=d;break;}}if(!opp&&el0[0]>170&&el0[0]>=el0[1])opp=0;
    c.append(el("h2",null,"المرحلة 3: يوم التقابل"),el("p",null,`هذه المجموعة الشمسية من فوق: الشمس في الوسط، والأرض، و«${P.n}» في مكانيهما الحقيقيين الليلة. حرّك الزمن، وابحث عن اليوم الذي تقف فيه الأرض بين الشمس و«${P.n}» على خط واحد.`));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label",`مدارا الأرض و${P.n} حول الشمس، وخط النظر من الأرض`);
    const sl=el("div","bsm-sl"),rg=el("input"),info=el("p","skm-info"),say=el("p","k90-say");rg.type="range";rg.dir="rtl";rg.min=0;rg.max=syn+20;rg.step=1;rg.value=0;rg.setAttribute("aria-label","الأيام من الليلة");say.setAttribute("role","status");
    sl.append(el("small",null,"الليلة"),rg,el("small",null,"بعد "+skmDays(syn+20)));
    let done=false;
    c.append(cv,sl,info,say);stageBox.append(c);
    const F=fitWatch(cv,w=>Math.round(Math.min(340,w)),paint);
    rg.addEventListener("input",()=>{if(done)return;const d=+rg.value;if(Math.abs(d-opp)<=2){rg.value=opp;done=true;paint();win();}else paint();});
    const A=SK_EL[p][0]*1.12;
    function paint(){const {g,w,h}=F(),cx=w/2,cy=h/2,R=Math.min(w,h)/2-14,d=+rg.value,t=t0+d*864e5,T=(skJD(t)-2451545)/36525;
      const pos=v=>{const r=Math.hypot(v[0],v[1]),th=Math.atan2(v[1],v[0]),rr=R*Math.sqrt(r/A);return [cx+rr*Math.cos(th),cy-rr*Math.sin(th)];};
      g.fillStyle="#07060f";g.fillRect(0,0,w,h);
      ["mercury","venus","earth","mars","jupiter","saturn"].forEach(q=>{if(SK_EL[q][0]>A)return;const rr=R*Math.sqrt(SK_EL[q][0]/A);g.strokeStyle=q==="earth"?"rgba(120,190,255,.45)":q===p?"rgba(255,215,150,.45)":"rgba(200,190,255,.12)";g.lineWidth=1;g.setLineDash(q==="earth"||q===p?[]:[3,4]);g.beginPath();g.arc(cx,cy,rr,0,7);g.stroke();});g.setLineDash([]);
      const sg=g.createRadialGradient(cx,cy,0,cx,cy,16);sg.addColorStop(0,"#fff6d0");sg.addColorStop(.4,"#ffc24a");sg.addColorStop(1,"rgba(255,160,40,0)");g.fillStyle=sg;g.beginPath();g.arc(cx,cy,16,0,7);g.fill();
      const E=pos(skHelio("earth",T)),Q=pos(skHelio(p,T));
      const far=(a,b,L)=>{const dx=b[0]-a[0],dy=b[1]-a[1],m=Math.hypot(dx,dy)||1;return [a[0]+dx/m*L,a[1]+dy/m*L];};
      g.strokeStyle="rgba(255,194,74,.55)";g.setLineDash([4,4]);g.beginPath();g.moveTo(E[0],E[1]);g.lineTo(cx,cy);g.stroke();g.setLineDash([]);
      const L=far(E,Q,Math.hypot(Q[0]-E[0],Q[1]-E[1])+18);g.strokeStyle=done?"#4fe3a1":P.c;g.globalAlpha=.8;g.beginPath();g.moveTo(E[0],E[1]);g.lineTo(L[0],L[1]);g.stroke();g.globalAlpha=1;
      const ang=Math.atan2(cy-E[1],cx-E[0]);g.fillStyle="#1d5bd8";g.beginPath();g.arc(E[0],E[1],6,0,7);g.fill();g.fillStyle="#9fe8ff";g.beginPath();g.arc(E[0],E[1],6,ang-Math.PI/2,ang+Math.PI/2);g.fill();
      g.fillStyle=P.c;g.shadowColor=P.c;g.shadowBlur=8;g.beginPath();g.arc(Q[0],Q[1],5,0,7);g.fill();g.shadowBlur=0;
      g.font="11px system-ui,sans-serif";g.textAlign="center";g.fillStyle="#cfd6ff";g.fillText("الأرض",E[0],E[1]+(E[1]>cy?18:-11));g.fillStyle="#ffd796";g.fillText(P.n,Q[0],Q[1]+(Q[1]>cy?18:-11));g.fillStyle="rgba(255,215,150,.75)";g.fillText("الشمس",cx,cy+28);
      g.fillStyle="rgba(200,195,230,.6)";g.textAlign="start";g.fillText("↺ اتجاه دوران الكواكب",8,h-8);
      const e=skmElong(p,t),dist=skPlanet(p,t).dist*149.6;
      info.textContent=`${d===0?"الليلة":"بعد "+skmDays(d)} (${skmDate(t)}): «${P.n}» يبعد عن الشمس في سمائنا ${skmDeg(Math.round(Math.abs(e)))} ${e>0?"إلى الشرق":"إلى الغرب"}، فهو ${skmWhen(e)}. وبُعده عن الأرض: ${Math.round(dist)} مليون كيلومتر.`;}
    paint();
    function win(){const t=t0+opp*864e5,d0=skPlanet(p,t0).dist*149.6,d1=skPlanet(p,t).dist*149.6;
      say.className="k90-say hit";say.textContent=`وجدته! «${P.n}» في التقابل يوم ${skmDate(t)}.`;
      const box=el("div","mt-q");box.append(el("h3",null,"ما «التقابل»؟"),
        el("p",null,`في التقابل تقف الأرض بين الشمس والكوكب، فيقابل الكوكب الشمس في سمائنا: يشرق حين تغرب الشمس، ويغرب حين تشرق، فيبقى في السماء طوال الليل. وتكون الأرض قريبة منه، فيبدو أكبر وألمع. بُعده عنا يوم التقابل: ${Math.round(d1)} مليون كيلومتر، وبُعده الليلة: ${Math.round(d0)} مليون كيلومتر.`),
        el("p",null,"والقاعدة التي رأيتها في المدارات: الكوكب الذي في سمائنا شرق الشمس يُرى في المساء، والذي غربها يُرى قبل الفجر. أما الزهرة وعطارد فلا يبلغان التقابل أبدًا، لأن مداريهما داخل مدار الأرض، فنراهما دائمًا قرب الشمس: في المساء أو قبل الفجر."),
        el("small","muted md-scale","التاريخ من حسابات أفق التقريبية، وقد يختلف عن التاريخ الدقيق بيوم أو يومين."),
        row(btn("افتح بطاقة رصد الليلة ←","btn-accent",()=>go(3))));
      c.append(box);later(()=>{if(box.scrollIntoView)box.scrollIntoView({behavior:still?"auto":"smooth",block:"nearest"});},60);}
  }
  /* النهاية: بطاقة رصد الليلة */
  function stageWin(){
    const v=vis(),N=ctx.A.night,M=ctx.A.moon,c=el("div","k90-card k90-win");
    c.append(el("p","kick","أنجزت المهمة"),el("p","k90-big",ctx.cn),el("p",null,`ميّزت الكوكب من ضوئه الثابت، وقست ارتفاعه بقبضتك، ووجدت يوم التقابل في المدارات. هذه بطاقتك لرصد ${ctx.isToday?"الليلة":"ليلة "+ctx.date}: تغرب الشمس ${skTime(N.set)}، وتشرق ${skTime(N.rise)}.`));
    const file=el("div","k90-card k90-file"),ul=el("ul");file.append(el("h2",null,"بطاقة الرصد"),ul);
    if(!v.length)ul.append(el("li",null,"لا يُرى أي كوكب بالعين في ظلام هذه الليلة."));
    v.forEach(x=>{const li=el("li");li.append(el("b",null,SK_P[x.p].n+": "),`أفضل وقت ${skTime(x.best.t)}، في جهة ${skDir(x.best.az)}، ${skFists(x.best.alt)}.`);ul.append(li);});
    {const li=el("li");li.append(el("b",null,"القمر: "),`${M.ph.name}، مضاء بنسبة ${Math.round(M.ph.illum*100)}%.`);ul.append(li);}
    file.append(el("p","muted k90-src","مواقع الكواكب محسوبة في متصفحك من العناصر المدارية التقريبية التي ينشرها مختبر الدفع النفاث التابع لناسا، ودقتها أقل من درجة، وهي أكثر من كافية للرصد بالعين."));
    const src=el("p","k90-src");src.innerHTML=`المصادر: <a href="https://ssd.jpl.nasa.gov/planets/approx_pos.html" target="_blank" rel="noopener">مختبر الدفع النفاث (JPL): المواقع التقريبية للكواكب</a> · <a href="https://www.hko.gov.hk/en/education/earth-science/optical-phenomena/00356-why-do-stars-twinkle.html" target="_blank" rel="noopener">مرصد هونغ كونغ: لماذا تتلألأ النجوم؟</a> · <a href="https://www.timeanddate.com/astronomy/measuring-the-sky-by-hand.html" target="_blank" rel="noopener">قياس السماء باليد</a> · <a href="https://nightsky.jpl.nasa.gov/news/236" target="_blank" rel="noopener">شبكة السماء الليلية في ناسا: قِس السماء</a> · <a href="https://www.rmg.co.uk/stories/space-astronomy/what-planet-opposition" target="_blank" rel="noopener">المرصد الملكي في غرينتش: ما التقابل؟</a>`;
    file.append(src);
    const acts=el("div","k90-row"),sh=el("button","btn btn-accent","شارك بطاقتك");sh.type="button";
    sh.onclick=async()=>{const text=`${ctx.isToday?"الليلة":"ليلة "+ctx.date} في ${ctx.cn}: `+(v.length?v.map(x=>`${SK_P[x.p].n} ${skTime(x.best.t)} جهة ${skDir(x.best.az)}`).join("، "):"لا كواكب تُرى بالعين")+`. أكملت «مهمة الراصد» في أفق 🔭 اعرف سماء مدينتك:`,url="https://ufuq-ai.github.io/#sky";
      if(navigator.share){try{await navigator.share({title:"سماء الليلة",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا النص، الصقه حيث تشاء.");}catch(_){toast("تعذّر النسخ.");}};
    acts.append(sh);
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>{go(0);};
    file.append(acts,again);stageBox.append(c,file);}
  paintSteps();draw();
  return {set(v){const k=v?v.cn+"|"+v.date:"";if(k===(ctx?ctx.cn+"|"+ctx.date:""))return;ctx=v;draw();},stop:clearAll};
}
'''+JS_OLD
P=[(CSS_OLD,CSS_NEW),(JS_OLD,JS_NEW)]
P.append(('    <p class="muted">أي الكواكب تستطيع رؤيتها الليلة من مدينتك؟ ومتى؟ وفي أي اتجاه؟ اختر مدينتك وابحث عنها بعينك.</p>','    <p class="muted">أي الكواكب تستطيع رؤيتها الليلة من مدينتك؟ ومتى؟ وفي أي اتجاه؟ اختر مدينتك وابحث عنها بعينك، ثم جرّب «مهمة الراصد» تحت الخريطة.</p>\n    <button class="btn btn-ghost skm-go" id="sk-go" type="button">ابدأ مهمة الراصد ↓</button>'))
P.append(('  <section class="wrap sk">\n    <div class="lab-card">','  <section class="wrap sk sk-top">\n    <div class="lab-card">'))
P.append(('    <div class="card">\n      <span class="kick">كيف تبحث عنها؟</span>','  </section>\n  <section class="wrap k90 skm" id="sk-m"></section>\n  <section class="wrap sk">\n    <div class="card">\n      <span class="kick">كيف تبحث عنها؟</span>'))
P.append(('    L.append(mc);\n    draw();\n','    L.append(mc);\n    draw();\n    skm.set({A,lat,lon,cn,date:dt.value||today,isToday,next:()=>{dt.value=new Date(Date.parse((dt.value||today)+"T12:00:00Z")+864e5).toISOString().slice(0,10);dt.onchange();}}); /* 2.14 */\n'))
P.append(('  labOff=()=>{clearInterval(timer);};\n  compute();\n}\nfunction skyCta','  const skm=skMission($("#sk-m"));\n  $("#sk-go").onclick=()=>{const h=$("#sk-m");if(h)h.scrollIntoView({behavior:eggStill()?"auto":"smooth",block:"start"});};\n  labOff=()=>{clearInterval(timer);skm.stop();};\n  compute();\n}\nfunction skyCta'))
P.append(('skyCta("جديد","سماء الليلة","أي الكواكب تستطيع رؤيتها الليلة من مدينتك؟ ومتى؟ وفي أي اتجاه؟ بحسابات فلكية حقيقية تجري في متصفحك.")','skyCta("مهمة جديدة","سماء الليلة","أي الكواكب تراها الليلة من مدينتك؟ ثم «مهمة الراصد»: ميّز الكوكب من ضوئه الثابت، وقِس ارتفاعه بقبضتك، وابحث عن يوم التقابل في المدارات.")'))
P.append(('الإصدار 2.13 · آخر تحديث 16 ديسمبر 2026','الإصدار 2.14 · آخر تحديث 16 ديسمبر 2026'))
P.append((' {v:"2.13",date:"2026-12-16",title:"محكمة القمر ومهمة نجمك",items:[',' {v:"2.14",date:"2026-12-16",title:"مهمة الراصد",items:["«سماء الليلة» صارت فيها «مهمة الراصد» من ثلاث مراحل، بمدينتك وتاريخ ليلتك: ميّز الكوكب بين النجوم من ضوئه الثابت الذي لا يتلألأ، ثم قِس ارتفاعه بقبضة يدك، ثم حرّك المدارات وابحث عن يوم «التقابل».","في آخر المهمة بطاقة رصد لليلتك: كل كوكب يُرى، وأفضل وقت له، وجهته، وارتفاعه بالقبضات."]},\n {v:"2.13",date:"2026-12-16",title:"محكمة القمر ومهمة نجمك",items:['))
edit('src/ai-horizon.html',P)
