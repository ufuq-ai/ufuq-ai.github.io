# 2.13 «محكمة القمر» و«مهمة نجمك» (16 ديسمبر 2026): الترقية الخامسة والسادسة معًا بطلب خالد («سوي ١ و ٢ مع بعض»).
# 1) «حقيقة أم خرافة؟» والاختبار: تحقيق جديد في #moontrial يفحص فيه الزائر ثلاثة «أدلة» على أن الهبوط على القمر تمثيل:
#    النجوم الغائبة (زمن التعريض)، والعلم المتموّج (القضيب الأفقي، شهادة ألدرين)، وعاكس الليزر الذي ترده أبولو 11 حتى اليوم.
#    المصادر: ناسا 2020 (أشعة الليزر)، JPL 1999، ناسا SVS 2011 (صور LRO)، ناسا SP-350 (ألدرين)، ناسا Earth Matters 2011، المتاحف الملكية في غرينتش.
# 2) «نجم يوم ميلادك»: مهمة من ثلاث مراحل تحت النتيجة: رحلة نور النجم، وفقاعة نور يوم الميلاد، وقياس البعد باختلاف المنظر (بيسل 1838، غايا).
#    المصادر: وكالة الفضاء الأوروبية (صورة الأسبوع لغايا، 15 يناير 2025)، معهد ماكس بلانك لعلم الفلك الراديوي (2020).
#    التاريخ لا يُحفظ، والمحفوظ رقم المرحلة فقط (ufuq-bs2). حالة المحكمة في ufuq-mt.
# يُطبَّق بعد patch146 (2.12).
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
CSS_NEW=r'''/* 2.13: «محكمة القمر» (#moontrial) */
.mt .k90-steps,.bsm .k90-steps{grid-template-columns:repeat(3,minmax(0,1fr))}
.mt .k90-card,.mt-q,.bsm .k90-card{scroll-margin-top:72px}
.mt-exp{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:10px;align-items:center;margin-top:12px;font-size:.88rem}
.mt-exp input,.bsm-sl input{width:100%;accent-color:#ffd796}
.mt-exp b{color:#ffd796;min-width:6.5em;text-align:end;font-variant-numeric:tabular-nums}
.mt-tog{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.mt-tb{flex:1 1 0;min-width:0;min-height:44px;padding:6px 10px;border-radius:12px;border:1px solid var(--sky-line);background:rgba(255,255,255,.03);color:var(--sky-fg);font:inherit;font-size:.86rem;cursor:pointer;touch-action:manipulation}
.mt-tb[aria-pressed="true"]{border-color:#ffd796;color:#ffd796;background:rgba(255,215,150,.08)}
.mt-tb:disabled{opacity:.55;cursor:default}
.mt-q{margin-top:14px;padding-top:14px;border-top:1px solid var(--sky-line)}
.mt-q h3{margin-bottom:8px!important}
.mt-opts{display:flex;flex-direction:column;gap:8px}
.mt-opt{text-align:start;justify-content:flex-start;white-space:normal;line-height:1.7;min-height:48px;border:1px solid var(--sky-line);background:rgba(255,255,255,.03);color:var(--sky-fg)}
.mt-opt.ok{border-color:#4fe3a1;color:#4fe3a1;opacity:1!important}
.mt-opt.no{border-color:rgba(255,138,148,.6);color:#ffb3ba}
.mt-cnt{font-size:.88rem;color:#ffd796;margin:10px 0 0!important;font-variant-numeric:tabular-nums}
.myths .mt-cta{margin:14px 0 4px}
.quiz .mt-cta{margin-top:16px}
/* 2.13: «مهمة نجمك» في #birthstar */
.bs-top{padding-bottom:0}
.bsm{padding-block:14px 0;scroll-margin-top:72px;gap:12px}
.bsm+.bs{padding-top:14px}
.bsm>.kick{margin:0}
.bsm .bsm-h{font-family:var(--f-display);font-size:clamp(1.2rem,3.6vw,1.45rem);margin:0;color:var(--fg)}
.bsm-sl{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:10px;align-items:center;margin-top:12px;font-size:.8rem}
.bsm-calc{padding:10px 12px;border-radius:12px;background:rgba(255,215,150,.07);border:1px solid rgba(255,215,150,.3);font-variant-numeric:tabular-nums}
.bs-act .bsm-go{border-color:#ffd796}
'''+CSS_OLD
JS_OLD='function renderLab(){\n'
JS_NEW=r'''/* 2.13: «محكمة القمر» (#moontrial): ثلاثة «أدلة» يرددها من يقول إن الهبوط على القمر تمثيل، يفحصها الزائر بنفسه */
function mtGet(){const v=store.get("ufuq-mt",{});return v&&typeof v==="object"?v:{};}
function mtSet(o){store.set("ufuq-mt",Object.assign(mtGet(),o));}
function mtStage(){return Math.max(0,Math.min(3,+mtGet().s||0));}
/* بعد القمر الآن (من مركز الأرض) بالكيلومتر: أكبر حدود حساب «ميوس»، وخطؤه بضع مئات من الكيلومترات */
function mtMoonKm(ms){const T=(ms-Date.UTC(2000,0,1,12))/864e5/36525,r=Math.PI/180,M=(134.9633964+477198.8675055*T)*r,D=(297.8501921+445267.1114034*T)*r;
  return 385000.56-20905.355*Math.cos(M)-3699.111*Math.cos(2*D-M)-2955.968*Math.cos(2*D)-569.925*Math.cos(2*M);}
const MT_C=299792.458;
function renderMT(){
  setNav("quiz");const still=eggStill();
  view.innerHTML=`<section class="page-head" style="--h:220"><div class="wrap"><div class="crumb"><a href="#quiz">اختبر نفسك</a> / <a href="#myths">حقيقة أم خرافة؟</a> / محكمة القمر</div><span class="kick">تحقيق علمي · رحلات أبولو من 1969 إلى 1972</span><h1>محكمة القمر</h1><p class="muted">يقول بعض الناس إن هبوط الإنسان على القمر كان تمثيلًا في استوديو، ويستدلون بثلاثة «أدلة». أنت المحقق: افحص كل دليل بنفسك، ثم أصدر الحكم.</p></div></section><section class="wrap narrow k90 mt" id="mt"></section>`;
  const box=$("#mt"),S=()=>mtStage();let timers=[],stops=[];
  const clearAll=()=>{timers.forEach(clearTimeout);timers=[];stops.forEach(f=>f());stops=[];};
  stopStars=clearAll;
  const steps=el("ol","k90-steps");["لا نجوم","العلم يرفرف","الدليل الباقي"].forEach(x=>steps.append(el("li",null,x)));
  const stageBox=el("div");box.append(steps,stageBox);
  const later=(f,ms)=>timers.push(setTimeout(f,ms));
  function paintSteps(){const s=S();steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});}
  function go(s){mtSet({s});paintSteps();clearAll();draw();
    if(s>0)later(()=>{const h=stageBox.firstElementChild;if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60);}
  function draw(){stageBox.innerHTML="";[stageStars,stageFlag,stageLaser,stageWin][S()]();}
  const row=(...b)=>{const r=el("div","k90-row");r.append(...b);return r;};
  const btn=(t,cls,f)=>{const b=el("button","btn "+(cls||"btn-ghost"),t);b.type="button";b.onclick=f;return b;};
  function fitWatch(cv,hf,paint){let F=null;const get=()=>F||(F=k90Fit(cv,hf(k90W(cv))));const ro=new ResizeObserver(()=>{if(F&&Math.abs(F.w-k90W(cv))>2){F=null;paint();}});ro.observe(cv.parentElement);stops.push(()=>ro.disconnect());return get;}
  /* سؤال الحكم في آخر كل مرحلة: الخيارات [النص، الرد]، والصحيح رقمه ok */
  function verdict(c,q,opts,ok,next){
    const wrap=el("div","mt-q"),list=el("div","mt-opts"),say=el("p","k90-say");say.setAttribute("role","status");
    opts.forEach(([t,r],i)=>{const b=btn(t,"mt-opt",()=>{
      if(i===ok){b.classList.add("ok");[...list.children].forEach(x=>x.disabled=true);say.className="k90-say hit";say.textContent=r;wrap.append(next);}
      else{b.classList.add("no");b.disabled=true;say.className="k90-say miss";say.textContent=r;}});list.append(b);});
    wrap.append(el("h3",null,q),list,say);c.append(wrap);
    later(()=>{if(wrap.scrollIntoView)wrap.scrollIntoView({behavior:still?"auto":"smooth",block:"nearest"});},60);}
  function moonGround(g,w,h,y0,k){
    /* k: كم مرة تضاعف الضوء الداخل إلى الكاميرا. عند 1 تظهر التفاصيل، وفوق ذلك يبيضّ كل شيء */
    const L=v=>{const x=Math.min(255,Math.round(255*v*k));return `rgb(${x},${x},${x})`;};
    const gr=g.createLinearGradient(0,y0,0,h);gr.addColorStop(0,L(.42));gr.addColorStop(1,L(.62));g.fillStyle=gr;g.beginPath();g.moveTo(0,y0+6);
    for(let x=0;x<=w;x+=w/12)g.lineTo(x,y0+Math.sin(x/37)*5);g.lineTo(w,h);g.lineTo(0,h);g.fill();
    const R=mulberry32(91);for(let i=0;i<9;i++){const x=R()*w,y=y0+16+R()*(h-y0-24),rx=8+R()*26;g.fillStyle=L(.30);g.beginPath();g.ellipse(x,y,rx,rx*.28,0,0,7);g.fill();g.fillStyle=L(.70);g.beginPath();g.ellipse(x,y-rx*.1,rx*.8,rx*.2,0,Math.PI,0);g.fill();}
    return L;}
  /* المرحلة 1: لا نجوم في الصور */
  function stageStars(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"الدليل الأول: لا نجوم في الصور"),el("p",null,"يقولون: السماء في صور أبولو سوداء بلا نجمة واحدة، فلا بد أنها صُوّرت في استوديو. هذه كاميرا على سطح القمر في النهار. اسحب زمن التعريض، أي المدة التي يبقى فيها غالق الكاميرا مفتوحًا، حتى تظهر النجوم."));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label","صورة محاكاة: سطح القمر ومركبة الهبوط ورائد تحت سماء سوداء");
    const ctl=el("div","mt-exp"),rg=el("input"),lab=el("b");rg.type="range";rg.min=0;rg.max=100;rg.step=1;rg.value=9;rg.dir="ltr";rg.setAttribute("aria-label","زمن التعريض");
    ctl.append(el("span",null,"زمن التعريض"),rg,lab);
    const say=el("p","k90-say");say.setAttribute("role","status");
    c.append(cv,ctl,el("small","muted md-scale","الصورة هنا محاكاة مرسومة بالحاسوب."),say);stageBox.append(c);
    const R=mulberry32(7),stars=[...Array(80)].map(()=>[R(),R()*.55,.25+R()*.75,R()<.15?1.6:1]);
    let asked=false;
    const E=()=>Math.pow(10,-2.699+3.301*rg.value/100);
    const F=fitWatch(cv,w=>Math.round(Math.min(320,w*.72)),paint);
    function paint(){const {g,w,h}=F(),e=E(),k=e*250,y0=h*.6;g.fillStyle="#000";g.fillRect(0,0,w,h);
      let top=0;stars.forEach(([x,y,b,z])=>{const a=Math.min(1,b*e*1.1);top=Math.max(top,a);if(a<.02)return;g.fillStyle=`rgba(235,240,255,${a})`;g.beginPath();g.arc(x*w,y*h,z*(.8+a),0,7);g.fill();});
      const L=moonGround(g,w,h,y0,k);
      /* مركبة الهبوط: رقائق ذهبية تعكس الشمس */
      const lx=w*.66,ly=y0+h*.08,s=Math.min(w,h)/260;
      g.strokeStyle=L(.55);g.lineWidth=2*s;[-1,1].forEach(d=>{g.beginPath();g.moveTo(lx+d*22*s,ly-6*s);g.lineTo(lx+d*38*s,ly+22*s);g.stroke();});
      g.fillStyle=k>1.6?L(1):"#c9a24a";g.fillRect(lx-24*s,ly-24*s,48*s,20*s);g.fillStyle=L(.75);g.beginPath();g.moveTo(lx-18*s,ly-24*s);g.lineTo(lx-12*s,ly-46*s);g.lineTo(lx+14*s,ly-46*s);g.lineTo(lx+20*s,ly-24*s);g.fill();
      g.fillStyle=L(.25);g.fillRect(lx-5*s,ly-40*s,10*s,8*s);
      /* الرائد ببدلته البيضاء */
      const ax=w*.3,ay=y0+h*.17;g.fillStyle=L(.82);g.beginPath();g.arc(ax,ay-30*s,7*s,0,7);g.fill();g.fillRect(ax-7*s,ay-24*s,14*s,20*s);g.fillRect(ax-6*s,ay-4*s,5*s,14*s);g.fillRect(ax+1*s,ay-4*s,5*s,14*s);
      g.fillStyle=k>1.6?L(.6):"#d9a440";g.beginPath();g.arc(ax+1.5*s,ay-30*s,4.6*s,-.9,1.4);g.fill();
      if(k>1){const bl=g.createLinearGradient(0,y0-h*.25,0,y0);bl.addColorStop(0,"rgba(255,255,255,0)");bl.addColorStop(1,`rgba(255,255,255,${Math.min(.6,Math.log10(k)*.25)})`);g.fillStyle=bl;g.fillRect(0,y0-h*.25,w,h*.25+2);}
      lab.textContent=e<.75?"1/"+[500,250,125,60,30,15,8,4,2].reduce((a,b)=>Math.abs(b-1/e)<Math.abs(a-1/e)?b:a)+" ثانية":e<1.5?"ثانية واحدة":e.toFixed(1)+" ثانية";
      if(top>=.35&&!asked){asked=true;ask();}
      else if(!asked)say.textContent=k<1.4?"سطح القمر والمركبة واضحان، والسماء سوداء تمامًا.":"زاد الضوء، والسطح بدأ يبيضّ، ولم تظهر النجوم بعد.";}
    rg.addEventListener("input",paint);paint();
    function ask(){say.className="k90-say hit";say.textContent="ظهرت النجوم! لكن انظر إلى السطح والمركبة والرائد: صار كل شيء أبيض ناصعًا بلا تفاصيل.";
      verdict(c,"لماذا لا تظهر النجوم في صور أبولو إذن؟",[
        ["لأن الصور صُوّرت في استوديو، ونسي من صوّرها أن يضيف النجوم.","جرّبت بنفسك: لو انتظرت الكاميرا نور النجوم لاحترقت الصورة كلها. فغياب النجوم هو المتوقع من كاميرا حقيقية."],
        ["لأن الكاميرا ضُبطت على سطح ساطع تضيئه الشمس، فالتقطت الصورة في جزء صغير من الثانية، وهذا لا يكفي لنور النجوم الخافت.","صحيح. ويحدث هذا في صور محطة الفضاء الدولية أيضًا: حين يصوّر الرواد الأرض المضاءة بالشمس، لا تظهر النجوم خلفها."],
        ["لأن سماء القمر لا نجوم فيها.","النجوم هناك، والسماء سوداء حتى في النهار لأن القمر بلا هواء. لكن نورها أخفت بكثير من سطح تضيئه الشمس."]],1,
        row(btn("الدليل الثاني: العلم يرفرف ←","btn-accent",()=>go(1))));}
  }
  /* المرحلة 2: العلم يرفرف */
  function stageFlag(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"الدليل الثاني: العلم يرفرف"),el("p",null,"يقولون: العلم في الصور متموّج كأن ريحًا تحركه، ولا ريح على القمر. جرّب بنفسك: أدِر العمود كما فعل الرواد حين غرسوه في التربة، وغيّر المكان، وجرّب العلم بلا القضيب الأفقي الذي يفرده من أعلى."));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label","علم على عمود مغروس في سطح القمر");
    const say=el("p","k90-say");say.setAttribute("role","status");
    let air=false,bar=true,t0=0,raf=0,shakes=0,asked=false;
    const tgPlace=el("div","mt-tog"),tgBar=el("div","mt-tog");
    const tog=(box,opts,get,set)=>{box.replaceChildren();opts.forEach(([v,t])=>{const b=btn(t,"mt-tb",()=>{set(v);tog(box,opts,get,set);paint();});b.setAttribute("aria-pressed",String(get()===v));box.append(b);});};
    tog(tgPlace,[[false,"على القمر (فراغ)"],[true,"على الأرض (هواء)"]],()=>air,v=>{air=v;});
    tog(tgBar,[[true,"بالقضيب الأفقي"],[false,"بلا قضيب"]],()=>bar,v=>{bar=v;});
    const shake=btn("أدِر العمود","btn-accent",()=>{t0=performance.now();shakes++;shake.disabled=true;if(!raf)raf=requestAnimationFrame(loop);});
    c.append(cv,tgPlace,tgBar,row(shake),say);stageBox.append(c);
    const F=fitWatch(cv,w=>Math.round(Math.min(300,w*.74)),paint);
    const tau=()=>air?.35:1.4;
    function amp(now){if(!t0)return 0;const t=(now-t0)/1000;return still?0:Math.exp(-t/tau())*Math.sin(t*7);}
    function loop(now){paint(now);const t=(now-t0)/1000;if(t<tau()*3){raf=requestAnimationFrame(loop);return;}raf=0;t0=0;shake.disabled=false;paint();done();}
    stops.push(()=>{cancelAnimationFrame(raf);raf=0;});
    function paint(now){const {g,w,h}=F(),y0=h*.8,A=amp(now||performance.now());
      g.fillStyle=air?"#9cc7ff":"#000";g.fillRect(0,0,w,h);
      if(air){g.fillStyle="#7fa86a";g.fillRect(0,y0,w,h-y0);}else{const L=moonGround(g,w,h,y0,1);void L;}
      const px=w*.28+A*6,py=h*.12,fw=Math.min(w*.5,190),fh=Math.min(h*.3,90);
      g.strokeStyle="#ddd";g.lineWidth=3;g.beginPath();g.moveTo(w*.28,y0+6);g.lineTo(px,py);g.stroke();
      const stripe=(u,v)=>{const band=Math.floor(v*7);return u<.4&&v<.5?"#3b5bb5":band%2?"#f4f4f4":"#c9353d";};
      const N=28,M=7;
      if(bar){const ext=.84;g.strokeStyle="#ddd";g.lineWidth=2;g.beginPath();g.moveTo(px,py);g.lineTo(px+fw*ext,py+A*3);g.stroke();
        for(let i=0;i<N;i++){const u0=i/N,u1=(i+1)/N,xx=u=>px+u*fw*ext,dz=u=>Math.sin(u*Math.PI*5.5)*fw*.05*(.3+u)+A*14*u*Math.sin(u*6-((now||0)/90)),sh=Math.cos(u0*Math.PI*5.5)*.5+.5;
          for(let j=0;j<M;j++){const v0=j/M,v1=(j+1)/M;g.fillStyle=stripe(u0,v0);g.beginPath();g.moveTo(xx(u0),py+v0*fh+dz(u0)*.4*v0);g.lineTo(xx(u1)+.7,py+v0*fh+dz(u1)*.4*v0);g.lineTo(xx(u1)+.7,py+v1*fh+dz(u1)*.4*v1+.7);g.lineTo(xx(u0),py+v1*fh+dz(u0)*.4*v1+.7);g.fill();}
          g.fillStyle=sh>.6?`rgba(255,255,255,${.6*(sh-.6)})`:`rgba(0,0,0,${.85*(.6-sh)})`;g.fillRect(xx(u0),py,xx(u1)-xx(u0)+.5,fh+Math.abs(dz(u0))*.4);}}
      else{for(let i=0;i<M*2;i++){const v0=i/(M*2),v1=(i+1)/(M*2),sw=A*10*v0;g.fillStyle=i%2?"#f4f4f4":"#c9353d";g.fillRect(px+2+sw,py+v0*fh*1.6,fw*.16,(v1-v0)*fh*1.6+.5);}
        g.fillStyle="#3b5bb5";g.fillRect(px+2,py,fw*.16,fh*.35);}
      g.fillStyle=air?"#20303f":"#9aa";g.font="11px system-ui,sans-serif";g.textAlign="center";g.fillText(air?"على الأرض":"على القمر",w-44,18);}
    function done(){const m=!bar?"بلا قضيب يتدلى العلم على العمود مثل منشفة، فلا يظهر منه شيء تقريبًا. ولهذا صُمّم القضيب الأفقي.":air?"في الهواء تهدأ الحركة بسرعة. والريح على الأرض تحرك العلم طوال الوقت، أما القمر فلا ريح فيه.":"في الفراغ لا هواء يبطئ الحركة، فظل العلم يتأرجح مدة أطول ثم سكن. لكن انظر: التجاعيد بقيت والعلم ساكن.";
      say.className="k90-say";say.textContent=m;if(!asked&&shakes>=1&&!air&&bar){asked=true;ask();}}
    paint();
    function ask(){verdict(c,"لماذا يبدو العلم في الصور كأنه يرفرف؟",[
        ["لأن مروحة في الاستوديو كانت تحركه.","جرّبت بنفسك: التجاعيد تبقى والعلم ساكن، فلا حاجة إلى ريح لتفسيرها. ولو كان في المكان هواء لهدأ العلم أسرع."],
        ["لأن قضيبًا أفقيًا يفرده من أعلى لم يمتد كاملًا، فبقيت في القماش تجاعيد ثابتة.","صحيح. كتب باز ألدرين: «مهما حاولنا، لم يمتد القضيب كاملًا. ولهذا صار للعلم الذي كان يُفترض أن يكون مسطحًا تموّجٌ دائم خاص به»."],
        ["لأن على القمر رياحًا خفيفة.","القمر بلا غلاف جوي يُذكر، فلا رياح فيه."]],1,
        row(btn("الدليل الثالث: لا شيء باقٍ هناك ←","btn-accent",()=>go(2))));}
  }
  /* المرحلة 3: عاكس أبولو 11 ما زال يرد الليزر */
  function stageLaser(){
    const km=mtMoonKm(Date.now()),gap=km-6371-1737,rt=2*gap/MT_C;
    const c=el("div","k90-card");
    c.append(el("h2",null,"الدليل الثالث: لا شيء باقٍ هناك"),el("p",null,"يقولون: لو ذهبوا فعلًا لتركوا شيئًا نراه اليوم. في الحقيقة ترك رواد أبولو 11 على القمر لوحة فيها 100 مرآة صغيرة اسمها «العاكس الزاوي»، ترد الضوء إلى المكان الذي جاء منه بالضبط. أطلق نبضات ليزر من مرصد على الأرض، وعُدّ الفوتونات العائدة."));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label","نبضة ليزر تسافر من الأرض إلى القمر وتعود");
    const tg=el("div","mt-tog"),say=el("p","k90-say"),cnt=el("p","mt-cnt");say.setAttribute("role","status");
    let aim=true,back=0,shots=0,pulse=null,raf=0,asked=false;
    const aims=[[true,"صوّب إلى عاكس أبولو 11"],[false,"صوّب إلى بقعة بلا عاكس"]];
    const paintTg=()=>{tg.replaceChildren();aims.forEach(([v,t])=>{const b=btn(t,"mt-tb",()=>{aim=v;paintTg();});b.setAttribute("aria-pressed",String(aim===v));b.disabled=!!pulse;tg.append(b);});};
    const fire=btn("أطلق نبضة ليزر","btn-accent",shoot);
    c.append(cv,tg,row(fire),cnt,say);stageBox.append(c);paintTg();
    const F=fitWatch(cv,()=>190,paint);
    function paint(){const {g,w,h}=F(),y=h*.5,ex=34,mx=w-40;g.fillStyle="#04030b";g.fillRect(0,0,w,h);
      const R=mulberry32(5);for(let i=0;i<40;i++){g.fillStyle="rgba(220,225,255,.5)";g.fillRect(R()*w,R()*h,1,1);}
      const eg=g.createRadialGradient(ex-6,y-6,2,ex,y,20);eg.addColorStop(0,"#9fe8ff");eg.addColorStop(1,"#1d5bd8");g.fillStyle=eg;g.beginPath();g.arc(ex,y,20,0,7);g.fill();
      const mg=g.createRadialGradient(mx-6,y-6,2,mx,y,22);mg.addColorStop(0,"#f2f2ee");mg.addColorStop(1,"#8d8d88");g.fillStyle=mg;g.beginPath();g.arc(mx,y,22,0,7);g.fill();
      g.fillStyle="rgba(0,0,0,.18)";[[-7,-6,5],[6,5,4],[-2,10,3]].forEach(([a,b,r])=>{g.beginPath();g.arc(mx+a,y+b,r,0,7);g.fill();});
      const ry=aim?y-8:y+12;g.fillStyle=aim?"#7dffb0":"#ff8a94";g.beginPath();g.arc(mx-21,ry,2.6,0,7);g.fill();
      g.fillStyle="#cfd6ff";g.font="11px system-ui,sans-serif";g.textAlign="center";g.fillText("الأرض",ex,y+36);g.fillText("القمر",mx,y+38);
      if(pulse){const k=pulse.k,x0=ex+20,x1=mx-21;
        if(k<=1){const x=x0+(x1-x0)*k,spread=2+k*14;g.fillStyle="rgba(255,60,60,.3)";g.beginPath();g.moveTo(x0,y-1.5);g.lineTo(x,ry-spread);g.lineTo(x,ry+spread);g.lineTo(x0,y+1.5);g.fill();g.fillStyle="#ff6b6b";g.shadowColor="#ff6b6b";g.shadowBlur=10;g.beginPath();g.arc(x,y+(ry-y)*k,3.4,0,7);g.fill();g.shadowBlur=0;g.beginPath();g.fill();}
        else if(pulse.ret){const x=x1-(x1-x0)*(k-1);g.fillStyle="#7dffb0";g.shadowColor="#7dffb0";g.shadowBlur=10;g.beginPath();g.arc(x,ry+(y-ry)*(k-1),2.6,0,7);g.fill();g.shadowBlur=0;}
        g.fillStyle="#ffd796";g.textAlign="start";g.fillText((pulse.t).toFixed(2)+" ثانية",8,16);}}
    function shoot(){if(pulse)return;shots++;
      const ret=aim&&(back<1||Math.random()<.55);pulse={k:0,t:0,ret};fire.disabled=true;paintTg();
      const T0=performance.now(),dur=still?.01:rt;
      const fr=now=>{const t=Math.min(dur,(now-T0)/1000);pulse.t=still?rt*t/dur:t;pulse.k=2*t/dur;paint();if(t<dur){raf=requestAnimationFrame(fr);return;}land();};
      raf=requestAnimationFrame(fr);}
    stops.push(()=>cancelAnimationFrame(raf));
    function land(){const r=pulse.ret;pulse=null;fire.disabled=false;paintTg();paint();
      if(r){back++;say.className="k90-say hit";say.textContent=`عاد فوتون! استغرقت الرحلة ذهابًا وإيابًا ${rt.toFixed(2)} ثانية.`;}
      else{say.className="k90-say miss";say.textContent=aim?"لم يعد فوتون هذه المرة. أغلب الفوتونات تضيع في الطريق، فأعد المحاولة.":"تبعثر الضوء على التربة في كل اتجاه، ولم يعد إلى المرصد شيء يمكن قياسه.";}
      cnt.textContent=`نبضات أطلقتها: ${shots.toLocaleString("en-US")} · فوتونات عادت: ${back.toLocaleString("en-US")}`;
      if(back>=3&&!asked){asked=true;result();}}
    function result(){const box=el("div","mt-q");
      box.append(el("h3",null,"ماذا قست؟"),el("p",null,`الضوء يقطع نحو 300,000 كيلومتر في الثانية، والنبضة احتاجت ${rt.toFixed(2)} ثانية ذهابًا وإيابًا. فالمسافة من المرصد إلى العاكس الليلة نحو ${(Math.round(gap/100)*100).toLocaleString("en-US")} كيلومتر (حسبناها تقريبيًا من مدار القمر).`),
        el("p",null,"هكذا يقيس العلماء بعد القمر منذ أن وضعته أبولو 11 سنة 1969، من مراصد مثل ماكدونالد في تكساس وكوت دازور في فرنسا، بدقة تصل إلى بضعة مليمترات. ومن هذه القياسات عرفنا أن القمر يبتعد عنا نحو 3.8 سنتيمتر كل سنة."),
        el("p",null,"وحملت مركبتان آليتان سوفييتيتان اسمهما «لونوخود» عاكسين آخرين. لكن عاكسات أبولو 11 و14 و15 موجودة حيث هبط الرواد، وفي سنة 2011 صوّر المسبار LRO من مداره مواقع الهبوط، فظهرت فيها مركبة الهبوط في موقع أبولو 12، وآثار أقدام الرواد في موقع أبولو 14، والعربة القمرية في موقع أبولو 17."));
      const a=el("a","link-btn","صور المسبار LRO لمواقع الهبوط (ناسا) ↗");a.href="https://svs.gsfc.nasa.gov/10818/";a.target="_blank";a.rel="noopener";box.append(a,row(btn("أصدر الحكم ←","btn-accent",()=>go(3))));
      c.append(box);later(()=>{if(box.scrollIntoView)box.scrollIntoView({behavior:still?"auto":"smooth",block:"nearest"});},60);}
    paint();}
  /* الحكم */
  function stageWin(){
    const c=el("div","k90-card k90-win");
    c.append(el("p","kick","حكم المحكمة"),(b=>(b.style.direction="rtl",b))(el("p","k90-big","خرافة")),
      el("p",null,"سقطت الأدلة الثلاثة: غياب النجوم هو المتوقع من كاميرا حقيقية، وتجاعيد العلم سببها قضيب لم يمتد كاملًا، وعلى القمر عاكسات ما زالت ترد الليزر إلى الأرض منذ أكثر من 50 سنة. وبين عامي 1969 و1972 مشى على القمر 12 رائدًا في ست رحلات."));
    const file=el("div","k90-card k90-file");file.innerHTML=`<h2>ملف القضية</h2><ul>
<li>تضيء الشمس سطح القمر بقوة، فتلتقط الكاميرا الصورة في زمن قصير وبفتحة صغيرة، ولا يكفي ذلك لتظهر النجوم الخافتة.</li>
<li>ركّب الرواد قضيبًا أفقيًا يفرد العلم من أعلى، فلم يمتد كاملًا، وبقي في العلم تموّج دائم كما كتب باز ألدرين.</li>
<li>على القمر خمس لوحات عاكسة: لوحتا أبولو 11 و14 في كل منهما <b>100</b> عاكس، ولوحة أبولو 15 فيها <b>300</b>، وعاكسا «لونوخود» في كل منهما <b>14</b> مرآة.</li>
<li>تحتاج نبضة الليزر نحو <b>2.5</b> ثانية ذهابًا وإيابًا، ولا يعود من فوتوناتها إلا أقل القليل، ومع ذلك تبلغ دقة القياس بضعة مليمترات.</li>
<li>صوّر المسبار LRO مواقع الهبوط من مداره: مركبة الهبوط (أبولو 12)، وآثار الأقدام (أبولو 14)، والعربة القمرية (أبولو 17).</li></ul>
<p class="muted k90-src">الصور والحركة في المراحل محاكاة مرسومة بالحاسوب. أما زمن رحلة الليزر فمحسوب الليلة من مدار القمر.</p>
<p class="k90-src">المصادر: <a href="https://www.nasa.gov/solar-system/laser-beams-reflected-between-earth-and-moon-boost-science/" target="_blank" rel="noopener">ناسا: أشعة الليزر بين الأرض والقمر (2020)</a> · <a href="https://www.jpl.nasa.gov/news/apollo-11-experiment-continues-to-return-valuable-data/" target="_blank" rel="noopener">مختبر الدفع النفاث: تجربة أبولو 11 ما زالت تعمل (1999)</a> · <a href="https://svs.gsfc.nasa.gov/10818/" target="_blank" rel="noopener">ناسا: صور LRO لمواقع أبولو (2011)</a> · <a href="https://www.nasa.gov/wp-content/uploads/static/history/SP-350/ch-11-6.html" target="_blank" rel="noopener">ناسا: ألدرين يروي قصة العلم</a> · <a href="https://science.nasa.gov/blogs/earth-matters/2011/09/28/where-are-the-stars/" target="_blank" rel="noopener">ناسا: أين النجوم؟ (2011)</a> · <a href="https://www.rmg.co.uk/stories/space-astronomy/moon-landing-conspiracy-theories-debunked" target="_blank" rel="noopener">المتاحف الملكية في غرينتش</a></p>`;
    const acts=el("div","k90-row"),sh=el("button","btn btn-accent","تحدَّ أصحابك");sh.type="button";
    sh.onclick=async()=>{const text="حكمت في «محكمة القمر»: الأدلة الثلاثة على أن الهبوط تمثيل سقطت، وعاكس أبولو 11 ما زال يرد الليزر 🌕⚖️ افحصها بنفسك",url=SITE+"#moontrial";
      if(navigator.share){try{await navigator.share({title:"محكمة القمر · أفق الذكاء",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا التحدي، الصقه لأصحابك.");}catch(_){toast("تعذّر النسخ.");}};
    acts.append(sh);const my=el("a","btn btn-ghost","حقيقة أم خرافة؟");my.href="#myths";acts.append(my);
    const e=KB_BY_ID.K50;if(e){const b=el("button","btn btn-ghost","القصة في الموسوعة ←");b.type="button";b.onclick=()=>goTo(e);acts.append(b);}
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>{go(0);window.scrollTo(0,0);};
    file.append(acts,again);stageBox.append(c,file);}
  paintSteps();draw();}
function mtCta(){const s=mtStage(),a=el("a","lab-cta k90-cta mt-cta");a.href="#moontrial";
  a.innerHTML=`<div><span class="kick">${s>=3?"✦ أصدرت الحكم":"تحقيق جديد"}</span><h3>محكمة القمر</h3><p>هل كان هبوط الإنسان على القمر تمثيلًا؟ افحص بنفسك ثلاثة «أدلة» يرددها أصحاب هذا الادعاء، ثم أصدر حكمك.</p><span class="link-btn">${s>=3?"افتح القضية مرة ثانية ←":s>0?"أكمل التحقيق ←":"ابدأ التحقيق ←"}</span></div><svg class="mini-lc" viewBox="0 0 240 60" aria-hidden="true"><circle cx="26" cy="30" r="11" fill="#4f8fff"/><path d="M40 30 H186" stroke="#ff6b6b" stroke-width="1.6" stroke-dasharray="3 4"/><circle cx="208" cy="30" r="20" fill="#d9d9d4"/><circle cx="200" cy="24" r="4" fill="#b5b5b0"/><circle cx="214" cy="38" r="3" fill="#b5b5b0"/><circle cx="189" cy="30" r="2.6" fill="#7dffb0"/></svg>`;
  return a;}
/* 2.13: «مهمة نجمك» في صفحة «نجم يوم ميلادك»: رحلة نور النجم إليك، ثم فقاعة نور يوم ميلادك، ثم قياس بُعد النجم بنفسك باختلاف المنظر */
function bsmGet(){const v=store.get("ufuq-bs2",{});return v&&typeof v==="object"?v:{};}
function bsmSet(o){store.set("ufuq-bs2",Object.assign(bsmGet(),o));}
function bsmStage(){return Math.max(0,Math.min(3,+bsmGet().s||0));}
const BSM_ST=["نجم واحد","نجمين","نجوم","نجمًا"];
const bsmAge=n=>n===1?"سنة واحدة":n===2?"سنتان":bsN(n,BS_Y);
function bsmAng(s){let h=7;for(const ch of s[1])h=(h*31+ch.charCodeAt(0))>>>0;return (h%3600)/3600*Math.PI*2;}
/* ctx: {age,pick,bt} من اختيار التاريخ في أعلى الصفحة. التاريخ لا يُحفظ، وتُحفظ المرحلة فقط */
function bsMission(host){
  const still=eggStill(),near=BS_STARS.filter(s=>s[3]<=100);
  let ctx=null,timers=[],stops=[];
  const clearAll=()=>{timers.forEach(clearTimeout);timers=[];stops.forEach(f=>f());stops=[];};
  const later=(f,ms)=>timers.push(setTimeout(f,ms));
  const row=(...b)=>{const r=el("div","k90-row");r.append(...b);return r;};
  const btn=(t,cls,f)=>{const b=el("button","btn "+(cls||"btn-ghost"),t);b.type="button";b.onclick=f;return b;};
  function fitWatch(cv,hf,paint){let F=null;const get=()=>F||(F=k90Fit(cv,hf(k90W(cv))));const ro=new ResizeObserver(()=>{if(F&&Math.abs(F.w-k90W(cv))>2){F=null;paint();}});ro.observe(cv.parentElement);stops.push(()=>ro.disconnect());return get;}
  host.append(el("span","kick","مهمة نجمك"),el("h2","bsm-h",""));
  const steps=el("ol","k90-steps");["نوره في الطريق","فقاعة نورك","قِس المسافة"].forEach(x=>steps.append(el("li",null,x)));
  const stageBox=el("div");host.append(steps,stageBox);
  const S=()=>bsmStage();
  function paintSteps(){const s=S();steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});}
  function go(s){bsmSet({s});paintSteps();clearAll();draw();
    later(()=>{const h=stageBox.firstElementChild;if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60);}
  function draw(){clearAll();stageBox.innerHTML="";host.querySelector(".bsm-h").textContent=ctx?`رحلة نور «${ctx.pick[0]}»`:"رحلة نور نجمك";
    if(!ctx){const c=el("div","k90-card");c.append(el("p",null,"اختر تاريخ ميلادك في أعلى الصفحة، فتبدأ مهمة من ثلاث مراحل: تتابع نور نجمك وهو يقطع الطريق إليك، وترى إلى أين وصل نور يوم ميلادك، ثم تقيس بُعد نجمك بنفسك كما يقيسه الفلكيون."),
      row(btn("اختر تاريخ ميلادك ↑","btn-soft",()=>{const i=$("#bs-date");if(i){i.scrollIntoView({behavior:still?"auto":"smooth",block:"center"});i.focus({preventScroll:true});}})));stageBox.append(c);return;}
    [stageTrip,stageBubble,stageMeasure,stageWin][S()]();}
  const reached=age=>near.filter(s=>s[3]<=age);
  /* المرحلة 1: نور نجمك في الطريق إليك */
  function stageTrip(){
    const {age,pick,bt}=ctx,d=pick[3],now=Date.now(),c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 1: نوره في الطريق"),el("p",null,`النور الذي يصلك الليلة من «${pick[0]}» قطع ${d.toFixed(1)} سنة ضوئية. اسحب الزمن من يوم ميلادك حتى الليلة، وتابع أين كان هذا النور في كل سنة من عمرك.`));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label",`خط من الأرض إلى ${pick[0]} ونقطة نور تقترب`);
    const sl=el("div","bsm-sl"),rg=el("input"),say=el("p","k90-say");rg.type="range";rg.min=0;rg.max=1000;rg.step=1;rg.value=0;rg.dir="rtl";rg.setAttribute("aria-label","الزمن من يوم ميلادك حتى الليلة");say.setAttribute("role","status");
    sl.append(el("small",null,"يوم ميلادك"),rg,el("small",null,"الليلة"));
    let raf=0,done=false;
    const play=btn("شغّل رحلة النور","btn-accent",()=>{play.disabled=true;const v0=+rg.value>=995?0:+rg.value,T=still?1:7000*(1-v0/1000)+400,t0=performance.now();
      const fr=n=>{const k=Math.min(1,(n-t0)/T);rg.value=String(Math.round(v0+(1000-v0)*k));paint();if(k<1){raf=requestAnimationFrame(fr);return;}raf=0;play.disabled=false;};raf=requestAnimationFrame(fr);});
    stops.push(()=>cancelAnimationFrame(raf));
    const next=row(btn("التالي: فقاعة نورك ←","btn-accent",()=>go(1)));next.hidden=true;
    c.append(cv,sl,row(play),say,next);stageBox.append(c);
    const col=BS_COL[pick[6]]||"#fff";
    const F=fitWatch(cv,()=>150,paint);
    rg.addEventListener("input",paint);
    function paint(){const {g,w,h}=F(),y=h*.55,x0=30,x1=w-30,sc=(x1-x0)/d,tau=bt+(now-bt)*(+rg.value/1000),r=(now-tau)/BS_YR;
      g.fillStyle="#07060f";g.fillRect(0,0,w,h);
      g.strokeStyle="rgba(200,190,255,.25)";g.lineWidth=1;g.beginPath();g.moveTo(x0,y);g.lineTo(x1,y);g.stroke();
      const tick=d>50?10:d>20?5:1;g.strokeStyle="rgba(200,190,255,.35)";for(let l=tick;l<d;l+=tick){const x=x0+l*sc;g.beginPath();g.moveTo(x,y-4);g.lineTo(x,y+4);g.stroke();}
      const eg=g.createRadialGradient(x0,y,0,x0,y,11);eg.addColorStop(0,"#9fe8ff");eg.addColorStop(1,"#1d5bd8");g.fillStyle=eg;g.beginPath();g.arc(x0,y,10,0,7);g.fill();
      const sg=g.createRadialGradient(x1,y,0,x1,y,16);sg.addColorStop(0,"#fff");sg.addColorStop(.35,col);sg.addColorStop(1,"rgba(0,0,0,0)");g.fillStyle=sg;g.beginPath();g.arc(x1,y,16,0,7);g.fill();
      g.fillStyle="#cfd6ff";g.font="11px system-ui,sans-serif";g.textAlign="center";g.fillText("الأرض",x0+4,y+28);g.fillText(pick[0],Math.max(40,x1-10),y+30);
      if(age<=d){const bx=x0+age*sc;g.strokeStyle="rgba(255,215,150,.6)";g.setLineDash([2,3]);g.beginPath();g.moveTo(bx,y-22);g.lineTo(bx,y+10);g.stroke();g.setLineDash([]);g.fillStyle="#ffd796";g.fillText("يوم ميلادك كان هنا",Math.min(w-50,Math.max(50,bx)),y-28);}
      if(r<=d){const x=x0+r*sc,gr=g.createLinearGradient(x,0,x+50,0);gr.addColorStop(0,"rgba(255,235,190,.9)");gr.addColorStop(1,"rgba(255,215,150,0)");g.strokeStyle=gr;g.lineWidth=3;g.beginPath();g.moveTo(x,y);g.lineTo(Math.min(x1,x+50),y);g.stroke();g.fillStyle="#fff";g.shadowColor="#ffd796";g.shadowBlur=12;g.beginPath();g.arc(x,y,4,0,7);g.fill();g.shadowBlur=0;}
      const v=+rg.value,Y=bsYear(tau),n=Math.floor((tau-bt)/BS_YR);
      if(v>=995){say.className="k90-say hit";say.textContent=`وصل الليلة! خرج هذا النور من «${pick[0]}» في ${bsMonth(now-d*BS_YR)}، وقطع ${d.toFixed(1)} سنة ضوئية حتى وصل إلى عينك.`;if(!done){done=true;next.hidden=false;}}
      else{say.className="k90-say";say.textContent=r>d?`سنة ${Y}: لم يخرج هذا النور من «${pick[0]}» بعد. سيخرج منه في ${bsMonth(now-d*BS_YR)}.`:`سنة ${Y}${n>0?`، وعمرك ${bsmAge(n)}`:"، سنة ولادتك"}: هذا النور في الطريق، ويصل بعد ${bsDur(r)||"أقل من شهر"}.`;}}
    paint();}
  /* المرحلة 2: فقاعة نور يوم ميلادك */
  function stageBubble(){
    const {age,pick,bt}=ctx,c=el("div","k90-card"),got=reached(age),nx=near.find(s=>s[3]>age);
    c.append(el("h2",null,"المرحلة 2: فقاعة نورك"),el("p",null,"يوم وُلدت خرج من الأرض نور، منه ضوء الشمس الذي انعكس عنها، وهو يتمدد في كل اتجاه بسرعة الضوء مثل فقاعة. شغّل الزمن، وانظر إلى أي النجوم وصل حتى الليلة."));
    const cv=el("canvas","k90-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label","خريطة من أعلى: الأرض في الوسط، والنجوم القريبة حولها، ودائرة نور تتسع");
    const list=el("div","md-list"),say=el("p","k90-say");say.setAttribute("role","status");
    let cur=0,raf=0,shown=0;
    const play=btn("شغّل الفقاعة","btn-accent",run);
    const next=row(btn("التالي: قِس المسافة بنفسك ←","btn-accent",()=>go(2)));next.hidden=true;
    c.append(cv,el("small","muted md-scale","الدوائر على 10 و25 و50 و100 سنة ضوئية. بُعد كل نجم عن الأرض هنا حقيقي، والمقياس يكبّر المسافات القريبة، أما الاتجاهات فللتوضيح فقط."),row(play),list,say,next);stageBox.append(c);
    const F=fitWatch(cv,w=>Math.round(Math.min(360,w)),paint);
    function paint(){const {g,w,h}=F(),cx=w/2,cy=h/2,R=Math.min(w,h)/2-16,rp=d=>R*Math.sqrt(Math.min(d,100)/100);
      g.fillStyle="#07060f";g.fillRect(0,0,w,h);
      g.strokeStyle="rgba(200,190,255,.16)";g.fillStyle="rgba(200,190,255,.5)";g.font="10px system-ui,sans-serif";g.textAlign="center";
      [10,25,50,100].forEach(l=>{g.beginPath();g.arc(cx,cy,rp(l),0,7);g.stroke();g.fillText(String(l),cx,cy-rp(l)+12);});
      if(cur>0){const r=rp(cur),gr=g.createRadialGradient(cx,cy,0,cx,cy,r);gr.addColorStop(0,"rgba(79,216,255,.05)");gr.addColorStop(.85,"rgba(79,216,255,.13)");gr.addColorStop(1,"rgba(160,235,255,.55)");g.fillStyle=gr;g.beginPath();g.arc(cx,cy,r,0,7);g.fill();g.strokeStyle="rgba(160,235,255,.9)";g.lineWidth=1.5;g.beginPath();g.arc(cx,cy,r,0,7);g.stroke();}
      near.forEach(s=>{const a=bsmAng(s),x=cx+Math.cos(a)*rp(s[3]),y=cy+Math.sin(a)*rp(s[3]),hit=s[3]<=cur;
        g.fillStyle=hit?(BS_COL[s[6]]||"#fff"):"rgba(200,195,230,.35)";if(hit){g.shadowColor=g.fillStyle;g.shadowBlur=8;}g.beginPath();g.arc(x,y,hit?3.4:2.2,0,7);g.fill();g.shadowBlur=0;
        if(s===pick){g.strokeStyle="#ffd796";g.lineWidth=1.3;g.beginPath();g.arc(x,y,7,0,7);g.stroke();g.fillStyle="#ffd796";g.fillText(s[0],Math.min(w-40,Math.max(40,x)),y>cy?y+18:y-11);}});
      const eg=g.createRadialGradient(cx,cy,0,cx,cy,6);eg.addColorStop(0,"#9fe8ff");eg.addColorStop(1,"#1d5bd8");g.fillStyle=eg;g.beginPath();g.arc(cx,cy,5,0,7);g.fill();}
    function add(s){const r=el("div","lrow md-in");r.append(el("span",null,s[0]),el("b",null,"سنة "+bsYear(bt+s[3]*BS_YR)));list.append(r);}
    function run(){play.disabled=true;list.replaceChildren();shown=0;const T=still?1:6500,t0=performance.now();
      const fr=n=>{const k=Math.min(1,(n-t0)/T);cur=age*k;paint();while(shown<got.length&&got[shown][3]<=cur){add(got[shown]);shown++;}
        if(k<1){raf=requestAnimationFrame(fr);return;}raf=0;fin();};raf=requestAnimationFrame(fr);}
    stops.push(()=>cancelAnimationFrame(raf));
    function fin(){play.disabled=false;play.textContent="أعد التشغيل";say.className="k90-say hit";
      say.textContent=(got.length?`حتى الليلة وصل نور يوم ميلادك إلى ${bsN(got.length,BSM_ST)} من نجوم هذه الخريطة.`:"نور يوم ميلادك لم يصل بعد إلى أي نجم من نجوم هذه الخريطة، فأقربها يبعد 4.4 سنة ضوئية.")+(nx?` والتالي «${nx[0]}» في سنة ${bsYear(bt+nx[3]*BS_YR)}.`:"");
      next.hidden=false;}
    paint();}
  /* المرحلة 3: قِس بُعد نجمك باختلاف المنظر */
  function stageMeasure(){
    const {pick}=ctx,d=pick[3],p=3.2616/d,c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 3: قِس المسافة بنفسك"),el("p",null,`هاتان صورتان لجزء صغير من السماء حول «${pick[0]}»، التقطناهما من الأرض في يناير وفي يوليو، حين تكون الأرض في جهتين متقابلتين من مدارها حول الشمس. النجوم البعيدة جدًا تبقى في مكانها، والنجم الأقرب يبدو كأنه تحرك قليلًا. بدّل بين الصورتين، ثم المس النجم الذي تحرك.`));
    const cv=el("canvas","k90-cv tap");cv.setAttribute("role","img");cv.setAttribute("aria-label","صورة تلسكوب لنجوم كثيرة: المس النجم الذي يتحرك بين الصورتين");
    const tg=el("div","mt-tog"),say=el("p","k90-say");say.setAttribute("role","status");
    let mon=0,blink=0,found=false,tries=0;
    const paintTg=()=>{tg.replaceChildren();[[0,"صورة يناير"],[1,"صورة يوليو"]].forEach(([v,t])=>{const b=btn(t,"mt-tb",()=>{stopBlink();mon=v;paintTg();paint();});b.setAttribute("aria-pressed",String(!blink&&mon===v));tg.append(b);});
      const b=btn(blink?"أوقف التبديل":"بدّل تلقائيًا","mt-tb",()=>{if(blink)stopBlink();else{blink=setInterval(()=>{mon=1-mon;paint();},still?1200:650);}paintTg();});b.setAttribute("aria-pressed",String(!!blink));tg.append(b);};
    const stopBlink=()=>{if(blink){clearInterval(blink);blink=0;}};stops.push(stopBlink);
    c.append(cv,tg,el("small","muted md-scale","كبّرنا الحركة آلاف المرات لتراها، أما مقدارها الحقيقي فتجده تحت الصورة بعد أن تجد النجم."),say);stageBox.append(c);paintTg();
    const R=mulberry32(31),bg=[...Array(34)].map(()=>[.06+R()*.88,.08+R()*.84,.7+R()*1.5]),me=[.38+R()*.2,.3+R()*.4],shift=3+22*Math.sqrt(p/.743);
    const F=fitWatch(cv,w=>Math.round(Math.min(300,w*.8)),paint);
    const myPos=(w,h,m)=>[me[0]*w+(m?shift:-shift)/2,me[1]*h+(m?-1:1)*shift*.12];
    function paint(){const {g,w,h}=F();g.fillStyle="#05050c";g.fillRect(0,0,w,h);
      bg.forEach(([x,y,z])=>{g.fillStyle="rgba(230,235,255,.85)";g.beginPath();g.arc(x*w,y*h,z,0,7);g.fill();});
      const [x,y]=myPos(w,h,mon);g.fillStyle="rgba(240,240,255,.95)";g.beginPath();g.arc(x,y,1.9,0,7);g.fill();
      if(found){const [a,b]=myPos(w,h,0),[e,f]=myPos(w,h,1);g.strokeStyle="#ffd796";g.lineWidth=1.3;[[a,b],[e,f]].forEach(([u,v])=>{g.beginPath();g.arc(u,v,8,0,7);g.stroke();});g.beginPath();g.moveTo(a,b);g.lineTo(e,f);g.stroke();g.fillStyle="#ffd796";g.font="11px system-ui,sans-serif";g.textAlign="center";g.fillText(pick[0],(a+e)/2,Math.min(b,f)-14);}
      g.fillStyle="rgba(200,195,230,.7)";g.font="11px system-ui,sans-serif";g.textAlign="start";g.fillText(mon?"يوليو":"يناير",8,16);}
    cv.addEventListener("click",ev=>{if(found)return;const r=cv.getBoundingClientRect(),x=ev.clientX-r.left,y=ev.clientY-r.top,{w,h}=F(),[a,b]=myPos(w,h,mon);
      if(Math.hypot(x-a,y-b)<24){found=true;stopBlink();paintTg();paint();win();}
      else{tries++;const onStar=bg.some(([u,v])=>Math.hypot(x-u*w,y-v*h)<16);say.className="k90-say miss";say.textContent=tries>=3?"تلميح: النجم الذي تبحث عنه قرب وسط الصورة، ويقفز قفزة صغيرة إلى الجانب عند التبديل.":onStar?"هذا النجم بقي في مكانه بين الصورتين، فهو أبعد بكثير. بدّل الصورتين وراقب جيدًا.":"لا نجم هنا. بدّل الصورتين، ثم المس النجم الذي يقفز.";}});
    paint();
    function win(){say.className="k90-say hit";say.textContent="وجدته! هذا هو «"+pick[0]+"».";
      const box=el("div","mt-q"),pc=p.toFixed(3),pcs=(d/3.2616).toFixed(2);
      box.append(el("h3",null,"احسب بُعده"),el("p",null,`تحرك «${pick[0]}» بين الصورتين في الحقيقة ${(2*p).toFixed(3)} ثانية قوسية، والثانية القوسية جزء من 3600 جزء من الدرجة. ونصف هذه الحركة اسمه «اختلاف المنظر»: ${pc} ثانية قوسية.`),
        el("p","bsm-calc",`البعد = 1 ÷ ${pc} = ${pcs} فرسخ فلكي، والفرسخ نحو 3.26 سنة ضوئية، فبُعد «${pick[0]}» نحو ${d.toFixed(1)} سنة ضوئية.`),
        el("p",null,"أول من نجح في هذا القياس الفلكي الألماني فريدريش بيسل سنة 1838، مع نجم اسمه «61 الدجاجة»: وجد أنه يبعد نحو 10.4 سنة ضوئية. واليوم قاسته مهمة «غايا» التابعة لوكالة الفضاء الأوروبية بدقة أعلى بكثير، وكان هدفها أن تقيس بُعد مليار نجم على الأقل."),
        row(btn("افتح ملف نجمك ←","btn-accent",()=>go(3))));
      c.append(box);later(()=>{if(box.scrollIntoView)box.scrollIntoView({behavior:still?"auto":"smooth",block:"nearest"});},60);}
  }
  /* النهاية */
  function stageWin(){
    const {age,pick}=ctx,got=reached(age),c=el("div","k90-card k90-win");
    c.append(el("p","kick","أنجزت المهمة"),(b=>(b.style.direction="rtl",b))(el("p","k90-big",pick[0])),
      el("p",null,`تابعت نور «${pick[0]}» وهو يقطع ${pick[3].toFixed(1)} سنة ضوئية إليك، وقست بُعده بنفسك كما قاسه الفلكيون. `+(got.length?`ونور يوم ميلادك وصل حتى الآن إلى ${bsN(got.length,BSM_ST)} من النجوم القريبة.`:"ونور يوم ميلادك ما زال في طريقه إلى أقرب النجوم.")));
    const file=el("div","k90-card k90-file");file.innerHTML=`<h2>ملف نجمك</h2><ul>
<li>السنة الضوئية هي المسافة التي يقطعها الضوء في سنة: نحو <b>9.46</b> تريليون كيلومتر.</li>
<li>الفرسخ الفلكي هو بُعد نجم يبلغ اختلاف منظره ثانية قوسية واحدة، ويساوي نحو <b>3.26</b> سنة ضوئية.</li>
<li>قاس فريدريش بيسل سنة <b>1838</b> أول بُعد لنجم باختلاف المنظر: نجم «61 الدجاجة»، فوجد اختلاف منظره نحو <b>0.31</b> ثانية قوسية. وتقيسه «غايا» اليوم <b>0.286</b> ثانية قوسية، أي نحو 11.4 سنة ضوئية.</li>
<li>قاس القمر الصناعي «هيباركوس» بين 1989 و1993 مواقع <b>118,218</b> نجمًا، ثم جاءت «غايا» فمسحت السماء أكثر من عشر سنوات، وأنهت أرصادها العلمية في 15 يناير 2025.</li></ul>
<p class="muted k90-src">صور التلسكوب في المهمة محاكاة، والحركة فيها مكبّرة. أما بُعد نجمك فمن قياسات «هيباركوس» و«غايا».</p>
<p class="k90-src">المصادر: <a href="https://www.cosmos.esa.int/web/gaia/iow_20250115" target="_blank" rel="noopener">وكالة الفضاء الأوروبية: «غايا» وأول قياس لبُعد نجم (2025)</a> · <a href="https://www.mpifr-bonn.mpg.de/pressreleases/2020/11" target="_blank" rel="noopener">معهد ماكس بلانك لعلم الفلك الراديوي: سباق أول قياس (2020)</a> · <a href="https://www.esa.int/Science_Exploration/Space_Science/Hipparcos_overview" target="_blank" rel="noopener">وكالة الفضاء الأوروبية: «هيباركوس»</a></p>`;
    const acts=el("div","k90-row"),sh=el("button","btn btn-accent","شارك مهمتك");sh.type="button";
    sh.onclick=async()=>{const text=`قست بنفسي بُعد نجم يوم ميلادي «${pick[0]}»: ${pick[3].toFixed(1)} سنة ضوئية ✨${got.length?` ونور يوم ميلادي وصل إلى ${bsN(got.length,BSM_ST)}.`:""} اعرف نجمك:`,url="https://ufuq-ai.github.io/#birthstar";
      if(navigator.share){try{await navigator.share({title:"نجم يوم ميلادك",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا النص، الصقه حيث تشاء.");}catch(_){toast("تعذّر النسخ.");}};
    acts.append(sh);const e=KB_BY_ID.K312;if(e){const b=el("button","btn btn-ghost","كيف نقيس بُعد النجوم؟ ←");b.type="button";b.onclick=()=>goTo(e);acts.append(b);}
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>{go(0);};
    file.append(acts,again);stageBox.append(c,file);}
  paintSteps();draw();
  return {set(v){const k=v?v.pick[1]+"|"+Math.round(v.age*12):"";if(k===(ctx?ctx.pick[1]+"|"+Math.round(ctx.age*12):""))return;ctx=v;draw();},stop:clearAll};
}
'''+JS_OLD
P=[(CSS_OLD,CSS_NEW),(JS_OLD,JS_NEW)]
P.append(('  else if(h==="myths") renderMyths();','  else if(h==="moontrial") renderMT(); /* 2.13 */\n  else if(h==="myths") renderMyths();'))
P.append(('w.append(bar,list,done);view.append(w);upd();','w.append(mtCta(),bar,list,done);view.append(w);upd();'))
P.append(('rd.onclick=()=>goTo(e);more.append(metaFor(e),rd);','rd.onclick=()=>goTo(e);more.append(metaFor(e),rd);\n      if(id==="K50"){const mt=el("a","link-btn","افحص الأدلة بنفسك في «محكمة القمر» ←");mt.href="#moontrial";more.append(mt);} /* 2.13 */'))
P.append(('box.append(el("h3","q-sub","أو جرّب"),modes);','box.append(el("h3","q-sub","أو جرّب"),modes,mtCta());'))
P.append(('<section class="wrap sk bs">','<section class="wrap sk bs bs-top">'))
P.append(('<div id="bs-out" aria-live="polite"><p class="bs-hint">اختر تاريخ ميلادك لترى نجمك.</p></div>\n    </div>','<div id="bs-out" aria-live="polite"><p class="bs-hint">اختر تاريخ ميلادك لترى نجمك.</p></div>\n    </div>\n  </section>\n  <section class="wrap k90 bsm" id="bs-m"></section>\n  <section class="wrap sk bs">'))
P.append(('  function show(){\n    out.replaceChildren();','  function show(){bsm.set(show2());} /* 2.13: المهمة تأخذ النجم والعمر، ولا يُحفظ التاريخ */\n  function show2(){\n    out.replaceChildren();'))
P.append(('out.append(card);ruler(age,pick,bt);','out.append(card);ruler(age,pick,bt);return {age,pick,bt};'))
P.append(('    act.append(sh);\n    const src=el("p","bs-src")','    act.append(sh);\n    {const m=el("button","btn btn-ghost bsm-go","ابدأ مهمة نجمك ↓");m.type="button";m.onclick=()=>{const h=$("#bs-m");if(h)h.scrollIntoView({behavior:eggStill()?"auto":"smooth",block:"start"});};act.append(m);}\n    const src=el("p","bs-src")'))
P.append(('inp.addEventListener("change",show);inp.addEventListener("input",show);','const bsm=bsMission($("#bs-m"));stopStars=bsm.stop;\n  inp.addEventListener("change",show);inp.addEventListener("input",show);'))
P.append(('bsCta("جديد","نجم يوم ميلادك","النور الذي يصلنا الليلة من النجوم خرج منها قبل سنين. اكتب تاريخ ميلادك، واعرف أي نجم خرج نوره قرب يوم ميلادك.")','bsCta("مهمة جديدة","نجم يوم ميلادك","اعرف أي نجم خرج نوره الذي يصلك الليلة قرب يوم ميلادك، ثم تابع رحلة نوره إليك، وقِس بُعده بنفسك كما يقيسه الفلكيون.")'))
P.append(('الإصدار 2.12 · آخر تحديث 16 ديسمبر 2026','الإصدار 2.13 · آخر تحديث 16 ديسمبر 2026'))
P.append((' {v:"2.12",date:"2026-12-16",title:"سائق على المريخ",items:[',' {v:"2.13",date:"2026-12-16",title:"محكمة القمر ومهمة نجمك",items:["تحقيق جديد في «حقيقة أم خرافة؟» والاختبار: «محكمة القمر». افحص بنفسك ثلاثة أدلة يرددها من يقول إن الهبوط على القمر تمثيل: النجوم الغائبة، والعلم المتموّج، وعاكس الليزر الذي تركه رواد أبولو 11.","«نجم يوم ميلادك» صار مهمة من ثلاث مراحل: تابع نور نجمك وهو يقطع الطريق إليك، وانظر إلى أي النجوم وصل نور يوم ميلادك، ثم قِس بُعد نجمك بنفسك باختلاف المنظر.","تاريخ ميلادك يبقى في جهازك كما كان: لا نرسله ولا نحفظه."]},\n {v:"2.12",date:"2026-12-16",title:"سائق على المريخ",items:['))
edit('src/ai-horizon.html',P)
