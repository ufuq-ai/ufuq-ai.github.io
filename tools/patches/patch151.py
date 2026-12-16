# 2.17 «مهمة المدرّب» (16 ديسمبر 2026): الترقية العاشرة، لصفحة «اصنع ذكاءك بنفسك» (#myai).
# مهمة من ثلاث مراحل بعد بطاقات الصفحة الأربع، تستعمل النموذج الذي يدرّبه الزائر نفسه:
# 1) «خمّن الحرف التالي»: 8 جولات من أسئلة الموسوعة، والزائر مكان النموذج، ثم نتيجة نموذجه في الجولات نفسها.
# 2) «من كتب هذا؟»: سؤال من الموسوعة وسؤال ألّفه النموذج المدرَّب؛ اختر الحقيقي (ورقة GPT-3: الناس ميّزوا المقالات المؤلَّفة في 52% فقط).
# 3) «ثمانية حروف فقط»: بدايتان مختلفتان، هل يتوقع النموذج الشيء نفسه؟ نافذة السياق (GPT-3: 2048 قطعة).
# المرحلتان 2 و3 تنتظران نموذجًا أكمل تدريبه، وفيهما زر للتدريب وشريط تقدّمه. يُحفظ التقدم في ufuq-my2. يُطبَّق بعد patch150 (2.16).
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
JS_NEW=r'''/* 2.17: «مهمة المدرّب» في «اصنع ذكاءك بنفسك»: خمّن الحرف التالي مثل نموذجك، ثم اكشف ما ألّفه، ثم اكتشف أنه لا يرى إلا ثمانية حروف */
function mymGet(){const v=store.get("ufuq-my2",{});return v&&typeof v==="object"?v:{};}
function mymSet(o){store.set("ufuq-my2",Object.assign(mymGet(),o));}
function mymStage(){return Math.max(0,Math.min(3,+mymGet().s||0));}
const MYM_ROUND=8,MYM_WHO=6,MYM_PAIRS=4,MYM_LET=["ا","ل","م","ن","ي","و","ة","ر","ت","ب","ه","س","ع","ك","ف","د","ق","ح","ج"," "];
function myMission(host,api){
  const D=api.D,still=eggStill();let timers=[],gate=null;
  const later=(f,ms)=>timers.push(setTimeout(f,ms));
  const clearAll=()=>{timers.forEach(clearTimeout);timers=[];gate=null;};
  const row=(...b)=>{const r=el("div","k90-row");r.append(...b);return r;};
  const btn=(t,cls,f)=>{const b=el("button","btn "+(cls||"btn-ghost"),t);b.type="button";b.onclick=f;return b;};
  const show=box=>later(()=>{if(box.scrollIntoView)box.scrollIntoView({behavior:still?"auto":"smooth",block:"nearest"});},60);
  const rnd=myRng((Date.now()%100000)+7),pick=a=>a[Math.floor(rnd()*a.length)],shuf=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
  const lab=c=>c===" "?"مسافة":c;
  host.append(el("span","kick","مهمة المدرّب"),el("h2","skm-h","هل تفهم الآلة ما تكتب؟"));
  const steps=el("ol","k90-steps");["خمّن الحرف التالي","من كتب هذا؟","ثمانية حروف فقط"].forEach(x=>steps.append(el("li",null,x)));
  const stageBox=el("div");host.append(steps,stageBox);
  function paintSteps(){const s=mymStage();steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});}
  function go(s){mymSet({s});paintSteps();draw();later(()=>{const h=stageBox.firstElementChild;if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60);}
  function draw(){clearAll();stageBox.innerHTML="";[stageGuess,stageWho,stageWin8,stageWin][mymStage()]();}
  /* السياق كما يراه النموذج: آخر 8 حروف، والباقي باهت */
  function ctxView(pre){const p=el("p","mym-ctx");const cut=Math.max(0,pre.length-MY.C);if(cut)p.append(el("span","mym-dim",pre.slice(0,cut)));p.append(el("mark",null,pre.slice(cut)));p.append(el("span","mym-gap","؟"));return p;}
  /* أرجح خيار عند النموذج من بين الخيارات */
  function modelPick(pre,opts){const ps=myProbs(api.net(),D,pre,1),m=new Map(ps.map(x=>[x.c,x.p]));let b=opts[0];opts.forEach(o=>{if((m.get(o)||0)>(m.get(b)||0))b=o;});return b;}
  /* بوابة: المرحلتان 2 و3 تحتاجان نموذجًا أكمل تدريبه */
  function needTrain(c,then){
    if(api.net().t>=MY.N)return false;
    const p=el("p",null,"هذه المرحلة تحتاج نموذجًا مدرَّبًا. درّب نموذجك (يستغرق ثوانيَ معدودة على جهازك)، وستفتح المرحلة وحدها حين ينتهي."),bar=el("div","mym-bar"),fill=el("i");bar.append(fill);
    const info=el("p","skm-info"),b=btn("▶ درّب نموذجي الآن","btn-accent",()=>{api.train();upd();});
    c.append(p,row(b),bar,info);
    const upd=()=>{const t=api.net().t,r=api.running();fill.style.width=(t/MY.N*100).toFixed(1)+"%";info.textContent=t?`التدريب: ${t.toLocaleString("en-US")} خطوة من ${MY.N.toLocaleString("en-US")}`+(r?"":"، متوقف مؤقتًا"):"";b.textContent=r?"⏸ أوقف مؤقتًا":t?"▶ أكمل التدريب":"▶ درّب نموذجي الآن";};
    gate={upd,then};upd();return true;}

  /* المرحلة 1: أنت مكان النموذج */
  function stageGuess(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 1: خمّن الحرف التالي"),el("p",null,`هذا كل ما يفعله نموذجك: يرى حروفًا ويخمّن الحرف التالي. جرّب أنت مكانه في ${MYM_ROUND} جولات من أسئلة هذه الموسوعة: اختر الحرف الذي يأتي بعد الحروف المضيئة.`));
    const cnt=el("p","skm-info"),q=el("div"),opts=el("div","mym-opts"),say=el("p","k90-say");say.setAttribute("role","status");
    c.append(cnt,q,opts,say);stageBox.append(c);
    let n=0,me=0,ai=0,busy=false;const pool=D.L.filter(t=>t.length>=14);
    function round(){
      busy=false;say.className="k90-say";say.textContent="";opts.replaceChildren();
      cnt.textContent=`الجولة ${n+1} من ${MYM_ROUND} · أصبت ${me}`;
      let t,i;do{t=pick(pool);i=6+Math.floor(rnd()*(t.length-6));}while(!/[ء-ي ]/.test(t[i]));
      const pre=t.slice(0,i),y=t[i],set=new Set([y]);while(set.size<4)set.add(pick(MYM_LET));const o=shuf([...set]);
      q.replaceChildren(ctxView(pre));
      const mp=modelPick(pre,o);
      o.forEach(x=>{const b=el("button","mym-opt",lab(x));b.type="button";b.onclick=()=>{if(busy)return;busy=true;n++;const ok=x===y;if(ok)me++;if(mp===y)ai++;
        opts.querySelectorAll("button").forEach(z=>{z.disabled=true;if(z.textContent===lab(y))z.classList.add("hit");else if(z===b)z.classList.add("miss");});
        say.className="k90-say "+(ok?"hit":"miss");say.textContent=(ok?"صحيح! ":`الحرف «${lab(y)}». `)+`السؤال: ${t}`;
        cnt.textContent=`الجولة ${n} من ${MYM_ROUND} · أصبت ${me}`;
        later(n<MYM_ROUND?round:end,ok?1400:2300);};opts.append(b);});
    }
    function end(){
      opts.replaceChildren();q.replaceChildren();cnt.textContent="";
      const tr=api.net().t>=MY.N,aiTxt=`${tr?"ونموذجك المدرَّب":api.net().t?"ونموذجك وهو في منتصف تدريبه":"ونموذجك قبل أن يتدرب"} أصاب في الجولات نفسها ${ai} من ${MYM_ROUND}.`;
      if(me<5){say.className="k90-say miss";say.textContent=`أصبت ${me} من ${MYM_ROUND}. ${aiTxt} تحتاج 5 لتنتقل، فالعب جولة أخرى.`;c.append(row(btn("جولة أخرى ▶","btn-accent",()=>{c.lastChild.remove();n=me=ai=0;round();})));return;}
      mymSet({a:{h:me,m:ai,t:tr}});
      say.className="k90-say hit";say.textContent=`أصبت ${me} من ${MYM_ROUND}! ${aiTxt}`;
      const box=el("div","mt-q");box.append(el("h3",null,"هذا كل ما يفعله"),
        el("p",null,"نموذجك لا يحفظ جوابًا ولا يفكر في المعنى: يحوّل الحروف إلى أرقام، ويحسب احتمال كل حرف أن يأتي بعدها، ويختار. هذه فكرة نشرها الباحث يوشوا بنجيو وزملاؤه عام 2003 للكلمات."),
        el("p",null,"والنماذج الكبيرة مثل GPT-3 تفعل الشيء نفسه، لكن بقطع من الكلمات بدل الحروف، وبمليارات الأرقام بدل الآلاف: تخمّن القطعة التالية، ثم التي بعدها."),
        el("p",null,"ولاحظ شيئًا: أنت رأيت السؤال كله، ونموذجك لا يرى إلا الحروف المضيئة. سنعود إلى هذا في المرحلة 3."),
        row(btn("التالي: من كتب هذا؟ ←","btn-accent",()=>go(1))));
      c.append(box);show(box);}
    round();
  }

  /* المرحلة 2: سؤال من الموسوعة أم من تأليف نموذجك؟ */
  function stageWho(){
    const c=el("div","k90-card");c.append(el("h2",null,"المرحلة 2: من كتب هذا؟"));stageBox.append(c);
    if(needTrain(c,()=>draw()))return;
    c.append(el("p",null,`نموذجك المدرَّب يكتب الآن أسئلة جديدة. في كل جولة سؤالان: واحد كتبه إنسان في هذه الموسوعة، والآخر ألّفه نموذجك حرفًا حرفًا. اختر السؤال الحقيقي.`));
    const cnt=el("p","skm-info"),opts=el("div","mym-who"),say=el("p","k90-say");say.setAttribute("role","status");c.append(cnt,opts,say);
    const net=api.net(),r=myRng(4242+Math.floor(rnd()*1e6));let n=0,me=0,busy=false;
    function fake(){for(let k=0;k<80;k++){const w=myWrite(net,D,MY.TEMP[1],r,"",70);if(w.end&&!D.by.has(w.s)&&w.s.length>=12&&w.s.length<=64&&/؟$/.test(w.s))return w.s;}
      for(let k=0;k<80;k++){const w=myWrite(net,D,MY.TEMP[1],r,"",70);if(w.end&&!D.by.has(w.s)&&w.s.length>=10)return w.s;}return null;}
    function round(){
      busy=false;say.className="k90-say";say.textContent="";opts.replaceChildren();cnt.textContent=`الجولة ${n+1} من ${MYM_WHO} · أصبت ${me}`;
      const f=fake(),real=pick(D.L.filter(t=>t.length>=12&&t.length<=64));if(!f){say.textContent="تعذّر على نموذجك أن يؤلّف سؤالًا كاملًا. جرّب نموذجًا جديدًا.";return;}
      shuf([[real,1],[f,0]]).forEach(([t,isR])=>{const b=el("button","mym-q",t);b.type="button";b.onclick=()=>{if(busy)return;busy=true;n++;if(isR)me++;
        opts.querySelectorAll("button").forEach(z=>{z.disabled=true;});
        [...opts.children].forEach(z=>{const r2=z.textContent===real;z.classList.add(r2?"real":"fake");z.append(el("small",null,r2?"من الموسوعة":"ألّفه نموذجك"));});
        say.className="k90-say "+(isR?"hit":"miss");say.textContent=isR?"صحيح! هذا كتبه إنسان.":"لا، هذا ألّفه نموذجك!";
        cnt.textContent=`الجولة ${n} من ${MYM_WHO} · أصبت ${me}`;
        later(n<MYM_WHO?round:end,1900);};opts.append(b);});
    }
    function end(){
      opts.replaceChildren();cnt.textContent="";
      if(me<4){say.className="k90-say miss";say.textContent=`أصبت ${me} من ${MYM_WHO}. نموذجك خدعك! تحتاج 4 لتنتقل. انتبه للكلمات التي لا معنى لها.`;c.append(row(btn("جولة أخرى ▶","btn-accent",()=>{c.lastChild.remove();n=me=0;round();})));return;}
      mymSet({b:me});say.className="k90-say hit";say.textContent=`كشفت ${me} من ${MYM_WHO}!`;
      const box=el("div","mt-q");box.append(el("h3",null,"يبدو صحيحًا، لكنه بلا معنى"),
        el("p",null,"تعلّم نموذجك شكل الأسئلة: كيف تبدأ، وأين تأتي «ال»، وأنها تنتهي بعلامة السؤال. لكنه لا يعرف معناها، ولا يعرف أهي صحيحة. ولأنه صغير، تكشفه كلماته الغريبة."),
        el("p",null,"أما النماذج الكبيرة فتكتب كلامًا يصعب كشفه: في ورقة GPT-3 عام 2020 عرض الباحثون على الناس مقالات إخبارية بعضها كتبه النموذج، فلم يصب الناس في تمييزها إلا في 52% من المرات، أي قريبًا من رمي عملة. ولهذا قد يكتب نموذج لغوي معلومة خاطئة بثقة تامة."),
        el("p",null,"ولهذا لا يجيبك «أفق» بنموذج يخمّن الكلام: يعطيك نص المعلومة الموثقة كما هي، ومعها مصدرها."),
        row(btn("التالي: ثمانية حروف فقط ←","btn-accent",()=>go(2))));
      c.append(box);show(box);}
    round();
  }

  /* المرحلة 3: نافذة السياق. هل يرى نموذجك بدايتين مختلفتين الشيء نفسه؟ */
  function pairs(){
    const same=[],diff=[],idx=new Map(),L=D.L.filter(t=>t.length>=12);
    for(const t of L)for(let i=MY.C+3;i<t.length;i++){const k=t.slice(i-MY.C,i);if(!/[ء-ي]/.test(t[i]))continue;if(!idx.has(k))idx.set(k,[]);idx.get(k).push([t,i]);}
    const keys=shuf([...idx.keys()]);
    for(const k of keys){const a=idx.get(k);if(a.length<2)continue;const [t1,i1]=a[0];const o=a.find(([t,i])=>t.slice(0,i)!==t1.slice(0,i1)&&t.slice(0,i-MY.C).length>0);if(!o)continue;same.push([t1.slice(0,i1),o[0].slice(0,o[1])]);if(same.length>=6)break;}
    /* بدايتان تتشابهان في آخرهما، لكن حروفهما الثمانية الأخيرة مختلفة */
    const by4=new Map();for(const k of keys){const e=k.slice(-4);if(!by4.has(e))by4.set(e,[]);by4.get(e).push(k);}
    for(const g of by4.values()){if(g.length<2)continue;const o=g.find(k2=>k2.slice(-5,-4)!==g[0].slice(-5,-4));if(!o)continue;const a=idx.get(g[0])[0],b=idx.get(o)[0];diff.push([a[0].slice(0,a[1]),b[0].slice(0,b[1])]);if(diff.length>=30)break;}
    /* نقدّم الأزواج التي يختلف فيها توقع النموذج الأول، ليظهر الفرق بوضوح */
    const top=t=>myProbs(api.net(),D,t,1)[0].c;diff.sort((x,y)=>(top(y[0])!==top(y[1]))-(top(x[0])!==top(x[1])));
    const out=[...same.slice(0,2).map(p=>[...p,1]),...diff.slice(0,2).map(p=>[...p,0])];return shuf(out);}
  function stageWin8(){
    const c=el("div","k90-card");c.append(el("h2",null,"المرحلة 3: ثمانية حروف فقط"));stageBox.append(c);
    if(needTrain(c,()=>draw()))return;
    c.append(el("p",null,"في كل جولة بدايتان مختلفتان لسؤالين. هل يتوقع نموذجك بعدهما الحروف نفسها، بالاحتمالات نفسها تمامًا؟ تذكّر: لا يرى إلا آخر 8 حروف."));
    const cnt=el("p","skm-info"),q=el("div","mym-pair"),opts=el("div","k90-row"),say=el("p","k90-say");say.setAttribute("role","status");c.append(cnt,q,opts,say);
    const P=pairs();let n=0,me=0,busy=false;const net=api.net();
    const top=pre=>myProbs(net,D,pre,1).slice(0,3).map(x=>`${lab(x.c==="\n"?"نهاية":x.c)} ${Math.round(x.p*100)}%`).join("، ");
    function round(){
      busy=false;say.className="k90-say";say.textContent="";opts.replaceChildren();cnt.textContent=`الجولة ${n+1} من ${P.length} · أصبت ${me}`;
      const [a,b,s]=P[n];q.replaceChildren(ctxView(a),ctxView(b));
      [["نعم، الشيء نفسه",1],["لا، تختلف",0]].forEach(([t,v])=>{const bt=btn(t,"btn-ghost",()=>{if(busy)return;busy=true;n++;const ok=v===s;if(ok)me++;
        opts.querySelectorAll("button").forEach(z=>z.disabled=true);
        say.className="k90-say "+(ok?"hit":"miss");
        say.textContent=(ok?"صحيح! ":"لا. ")+(s?`الحروف الثمانية الأخيرة واحدة في البدايتين، فنموذجك يرى الشيء نفسه ويتوقع: ${top(a)}.`:`الحروف الثمانية الأخيرة مختلفة، فتختلف توقعاته: بعد الأولى ${top(a)}، وبعد الثانية ${top(b)}.`);
        cnt.textContent=`الجولة ${n} من ${P.length} · أصبت ${me}`;
        c.append(row(btn(n<P.length?"الجولة التالية ←":"النتيجة ←","btn-accent",ev=>{ev.target.parentElement.remove();n<P.length?round():end();})));});opts.append(bt);});
    }
    function end(){
      opts.replaceChildren();q.replaceChildren();cnt.textContent="";
      if(me<3){say.className="k90-say miss";say.textContent=`أصبت ${me} من ${P.length}. تحتاج 3 لتنتقل. انظر إلى الحروف المضيئة وحدها.`;c.append(row(btn("جولة أخرى ▶","btn-accent",()=>{c.lastChild.remove();draw();})));return;}
      mymSet({c:me});say.className="k90-say hit";say.textContent=`أصبت ${me} من ${P.length}!`;
      const box=el("div","mt-q");box.append(el("h3",null,"نافذة السياق"),
        el("p",null,"ذاكرة نموذجك ثمانية حروف فقط: ما قبلها لا يصل إليه أبدًا. فإذا اتفقت بدايتان في حروفهما الثمانية الأخيرة رأى النموذج الشيء نفسه وتوقع الشيء نفسه، مهما اختلف أولهما. ولهذا يبدأ أحيانًا سؤالًا عن موضوع وينهيه عن موضوع آخر."),
        el("p",null,"يسمي الباحثون هذا «نافذة السياق». وكانت نافذة GPT-3 عام 2020 تتسع لـ2048 قطعة من الكلمات، أي صفحات من النص. وكلما اتسعت النافذة تذكّر النموذج أول الكلام وهو يكتب آخره."),
        row(btn("افتح شهادة المدرّب ←","btn-accent",()=>go(3))));
      c.append(box);show(box);}
    if(P.length<MYM_PAIRS){say.textContent="لم نجد أزواجًا كافية.";return;}
    round();
  }

  function stageWin(){
    const d=mymGet(),net=api.net(),c=el("div","k90-card k90-win");
    const big=el("p","k90-big","مدرّب ذكاء");big.style.direction="rtl";
    c.append(el("p","kick","أنجزت المهمة"),big,el("p",null,"درّبت شبكة عصبية من الصفر، وخمّنت الحرف التالي مثلها، وكشفت ما ألّفته، وعرفت حدود ذاكرتها."));
    const file=el("div","k90-card k90-file"),ul=el("ul");file.append(el("h2",null,"شهادة المدرّب"),ul);
    const li=(k,v)=>{const x=el("li");x.append(el("b",null,k+": "),v);ul.append(x);};
    if(d.a)li("خمّن الحرف التالي",`أصبت ${d.a.h} من ${MYM_ROUND}، ونموذجك ${d.a.m} من ${MYM_ROUND}.`);
    if(d.b!=null)li("من كتب هذا؟",`كشفت ${d.b} من ${MYM_WHO}.`);
    if(d.c!=null)li("ثمانية حروف فقط",`أصبت ${d.c} من ${MYM_PAIRS}.`);
    li("نموذجك",`${net.n.toLocaleString("en-US")} رقمًا تعلّمها داخل جهازك.`);
    const src=el("p","k90-src");src.innerHTML=`المصادر: <a href="${MYSRC.bg[0]}" target="_blank" rel="noopener">${MYSRC.bg[1]}</a> · <a href="${MYSRC.g3[0]}" target="_blank" rel="noopener">${MYSRC.g3[1]}</a>`;
    file.append(src);
    const sh=btn("شارك شهادتك","btn-accent",async()=>{const text="درّبت ذكاءً اصطناعيًا من الصفر في متصفحي، وكشفت ما ألّفه، في «مهمة المدرّب» على أفق 🤖 جرّبها:",url="https://ufuq-ai.github.io/#myai";
      if(navigator.share){try{await navigator.share({title:"اصنع ذكاءك بنفسك",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا النص، الصقه حيث تشاء.");}catch(_){toast("تعذّر النسخ.");}});
    const lab2=el("a","btn btn-ghost","جرّب مختبر الذكاء ←");lab2.href="#lab";
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>go(0);
    file.append(row(sh,lab2),again);stageBox.append(c,file);}
  paintSteps();draw();
  return {tick(){if(gate){gate.upd();if(api.net().t>=MY.N){const f=gate.then;gate=null;f();}}},redraw(){if(mymStage()>0&&mymStage()<3)draw();},stop:clearAll};
}
'''+JS_OLD
P=[(JS_OLD,JS_NEW)]
P.append(('.lab-cta{display:grid;',r'''.mym-ctx{font-size:1.25rem;line-height:2;margin:6px 0 12px;word-break:break-word}.mym-ctx mark{background:rgba(255,215,150,.22);color:inherit;border-radius:6px;padding:0 2px;white-space:pre-wrap}.mym-dim{opacity:.45}.mym-gap{display:inline-block;min-width:1.4em;margin-inline-start:4px;border-bottom:2px solid #ffd796;color:#ffd796;text-align:center}
.mym-opts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}.mym-opt,.mym-q{font:inherit;color:var(--sky-fg);border:1px solid var(--sky-line);background:rgba(255,255,255,.04);border-radius:12px;cursor:pointer}.mym-opt{font-size:1.3rem;padding:12px 0;min-height:48px}
.mym-opt.hit,.mym-q.real{border-color:#4fe3a1;background:rgba(79,227,161,.16)}.mym-opt.miss,.mym-q.fake{border-color:#ff8a94;background:rgba(255,138,148,.13)}.mym-opt:disabled,.mym-q:disabled{cursor:default;opacity:1}
.mym-who{display:grid;gap:10px}.mym-q{text-align:start;padding:14px;line-height:1.8;display:flex;flex-direction:column;gap:4px;font-size:1.05rem}.mym-q small{font-size:.8rem;opacity:.85}
.mym-pair{display:grid;gap:2px}.mym-bar{height:8px;border-radius:6px;background:var(--sky-line);overflow:hidden;margin-top:12px}.mym-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#4fd8ff,#7dffb0);transition:width .2s}
.lab-cta{display:grid;'''))
P.append(('ولا يُرسل شيء إلى أي مكان.</p>\n  </div></section>','ولا يُرسل شيء إلى أي مكان. ثم اختبر ما تعلّمه في «مهمة المدرّب».</p>\n    <button class="btn btn-ghost skm-go" id="my-go-m" type="button">ابدأ مهمة المدرّب ↓</button>\n  </div></section>'))
P.append(('    <div class="card" id="my-big">','  </section>\n  <section class="wrap k90 skm" id="my-m"></section>\n  <section class="wrap lab my">\n    <div class="card" id="my-big">'))
P.append(('    act+=performance.now()-t0;stats();draw();\n','    act+=performance.now()-t0;stats();draw();if(mym)mym.tick();\n'))
P.append(('    run=false;buttons();now();paint();myCount("done");','    run=false;buttons();now();paint();myCount("done");if(mym)mym.tick();'))
P.append(('goB.onclick=()=>{if(run){run=false;cancelAnimationFrame(raf);raf=0;buttons();return;}run=true;myCount("start");buttons();raf=requestAnimationFrame(tick);};','goB.onclick=()=>{if(run){run=false;cancelAnimationFrame(raf);raf=0;buttons();if(mym)mym.tick();return;}run=true;myCount("start");buttons();raf=requestAnimationFrame(tick);if(mym)mym.tick();};'))
P.append(('newB.onclick=()=>{cancelAnimationFrame(raf);raf=0;stopType();seed++;seq="";fin=false;fresh();goB.focus();};','newB.onclick=()=>{cancelAnimationFrame(raf);raf=0;stopType();seed++;seq="";fin=false;fresh();if(mym)mym.redraw();goB.focus();};'))
P.append(('  labOff=()=>{alive=false;run=false;cancelAnimationFrame(raf);stopType();removeEventListener("resize",onR);};\n  fresh();\n}','  labOff=()=>{alive=false;run=false;cancelAnimationFrame(raf);stopType();removeEventListener("resize",onR);if(mym)mym.stop();};\n  fresh();\n  /* 2.17 */\n  mym=myMission($("#my-m"),{D,net:()=>net,running:()=>run,train:()=>{if(net.t<MY.N)goB.click();}});\n  $("#my-go-m").onclick=()=>{const h=$("#my-m");if(h)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});};\n}'))
P.append(('  let seed=1,net=myNet(D.chars.length,seed),alive=true,raf=0,run=false,acc=null,pts=[],shot=new Map(),act=0,typer=0;','  let seed=1,net=myNet(D.chars.length,seed),alive=true,raf=0,run=false,acc=null,pts=[],shot=new Map(),act=0,typer=0,mym=null;'))
P.append(('الإصدار 2.16 · آخر تحديث 16 ديسمبر 2026','الإصدار 2.17 · آخر تحديث 16 ديسمبر 2026'))
P.append((' {v:"2.16",date:"2026-12-16",title:"مهمة الإطلاق",items:[',' {v:"2.17",date:"2026-12-16",title:"مهمة المدرّب",items:["«اصنع ذكاءك بنفسك» صارت فيها «مهمة المدرّب» من ثلاث مراحل تستعمل النموذج الذي تدرّبه بنفسك: «خمّن الحرف التالي» تلعب فيها مكان النموذج، و«من كتب هذا؟» تكشف فيها الأسئلة التي ألّفها نموذجك، و«ثمانية حروف فقط» تكتشف فيها حدود ذاكرته.","بعد كل مرحلة شرح قصير يربطها بالنماذج الكبيرة، من ورقة بنجيو وزملائه 2003 وورقة GPT-3 عام 2020، وفي الختام «شهادة المدرّب» تشاركها."]},\n {v:"2.16",date:"2026-12-16",title:"مهمة الإطلاق",items:['))
edit('src/ai-horizon.html',P)
