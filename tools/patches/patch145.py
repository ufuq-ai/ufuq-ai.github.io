# 2.11 «لعبة شانون» (16 ديسمبر 2026): الترقية الثالثة بطلب خالد («روح للأشياء القديمة... وخلها نفس جمال وقوة» إشارة واو، «سوها حبه حبه»).
# «نموذج لغوي صغير» في المختبر صار لها مهمة كاملة في #shannon مبنية على قصة حقيقية: كلود شانون (1948 و1951).
# 1) كتاب شانون: اصنع جملة كلمة كلمة بفتح «صفحات» عشوائية من الموسوعة فيها آخر كلمة، كما وصف شانون طريقته، ثم شاهد جملته الحقيقية من 1948،
# 2) آلة العدّ: ما يأتي بعد كل كلمة ونسبه، ثم آلة بذاكرة كلمة وأخرى بذاكرتين، مع تلوين القطع المنسوخة (lmTrace)،
# 3) من يخمّن أفضل؟ لعبة 1951 بالكلمات: جملتان حقيقيتان، وأنت والآلة تختاران من 4 خيارات، والآلة لا ترى المدخلين اللذين جاءت منهما الجملتان، 4) ملف شانون بمصادره.
# المصادر: Shannon 1948 (BSTJ 27، القسم 3) وShannon 1951 (BSTJ، يناير 1951، المثال 79 من 102 والتقدير 75%).
# يُطبَّق بعد patch144 (2.10). بطاقة في تبويب «نموذج لغوي» تفتح المهمة، والتجربة القديمة تبقى كما هي تحتها. الحالة في ufuq-sh (s من 0 إلى 3). صفحة عربية فقط. تعيد استعمال lmTrain وأنماط k90.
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
CSS_NEW=r'''/* 2.11: مهمة «لعبة شانون» (#shannon) */
.sh .k90-steps{grid-template-columns:repeat(3,minmax(0,1fr))}
.sh .quick.sh-starts{justify-content:flex-start;margin:6px 0 10px}
.sh .quick .chip.on{border-color:#ffd796;color:#ffd796}
.sh-sent{margin:8px 0 4px}
.sh-sent:empty{display:none}
.sh-pages{display:flex;flex-direction:column;gap:8px;margin-top:10px}
.sh-page{display:flex;flex-direction:column;gap:4px;text-align:start;padding:10px 14px;border-radius:12px;border:1px solid var(--sky-line);background:rgba(255,247,225,.05);color:var(--sky-fg);font:inherit;cursor:pointer;transition:border-color .3s,background .3s}
.sh-page:hover:not(:disabled){border-color:#ffd796}
.sh-page:disabled{cursor:default;opacity:.55}
.sh-page.on{opacity:1;border-color:#4fe3a1;background:rgba(79,227,161,.08)}
.sh-page small{font-size:.74rem;color:var(--sky-muted)}
.sh-line{font-family:var(--f-display);font-size:1.05rem;line-height:1.9}
.sh-line mark{background:rgba(255,215,150,.22);color:#ffd796;border-radius:5px;padding:0 4px}
.sh-hid{display:inline-block;min-width:2.2em;text-align:center;border-bottom:2px dashed #4fd8ff;color:#9fe8ff}
.sh-page.on .sh-hid{border-bottom-style:solid;color:#7dffb0;border-color:#7dffb0}
.sh-orig{margin-top:12px;background:rgba(5,3,22,.45)}
.sh-en{direction:ltr;text-align:left;font:500 .82rem/1.8 ui-monospace,Menlo,Consolas,monospace;letter-spacing:.02em;color:#ffe6bd;margin:4px 0 10px!important;overflow-wrap:anywhere}
.sh-bars{margin:4px 0 6px}
.sh-opt{cursor:default}
.sh-gens{display:flex;flex-direction:column;gap:12px;margin-top:12px}
.sh-gen{padding:12px;border-radius:14px;border:1px solid var(--sky-line);background:rgba(5,3,22,.4)}
.sh-gh{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.sh-gh b{font-size:.92rem}
.sh-tr{margin:8px 0 4px!important;font-size:1.1rem!important}
.sh-after{margin-top:12px!important;padding:10px 14px;border-radius:12px;background:rgba(255,215,150,.08);border:1px solid rgba(255,215,150,.3)}
.sh-score{display:flex;align-items:center;gap:10px;margin:8px 0}
.sh-sc{display:flex;align-items:baseline;gap:8px;padding:6px 14px;border-radius:999px;border:1px solid var(--sky-line)}
.sh-sc b{font:700 1.2rem ui-monospace,Menlo,Consolas,monospace}
.sh-sc.me{border-color:rgba(255,215,150,.6)}.sh-sc.me b{color:#ffd796}
.sh-sc.mc{border-color:rgba(79,216,255,.6)}.sh-sc.mc b{color:#9fe8ff}
.sh-score small{margin-inline-start:auto;font-size:.8rem}
.sh-ch{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:10px}
.sh-o{justify-content:center;font-family:var(--f-display);font-size:1.05rem;min-height:46px}
.sh-o.sh-y{border-color:#7dffb0!important;color:#7dffb0!important;opacity:1}
.sh-o.sh-n{border-color:#ff8a94!important;color:#ff8a94!important;opacity:1}
.sh-bot{font-size:.72rem;color:#9fe8ff!important;margin-inline-start:4px}
.sh-final{font-weight:600;color:#ffd796}
.sh .k90-big{font-size:1.7rem!important}
@media (max-width:560px){.sh-ch{gap:6px}.sh-o{font-size:.98rem;padding-inline:8px}.sh .k90-big{font-size:1.35rem!important}}
'''+CSS_OLD

JS_OLD='function renderLab(){\n'
JS_NEW=r'''/* 2.11: مهمة «لعبة شانون» (#shannon): اصنع جملًا بطريقة شانون 1948، ثم بالعدّ، ثم نافس الآلة في تخمين الكلمة التالية كما في تجربته 1951 */
const SH_LEN=8,SH_GEN=14,SH_ROUNDS=2;
function shGet(){const v=store.get("ufuq-sh",{});return v&&typeof v==="object"?v:{};}
function shSet(o){store.set("ufuq-sh",Object.assign(shGet(),o));}
function shStage(){return Math.max(0,Math.min(3,+shGet().s||0));}
let shMem=null;
function shModel(){if(!shMem)shMem=lmTrain();return shMem;}
const SH_AR=/^[ء-ي]{2,}$/;
/* نموذج لا يرى مداخل الاختبار، حتى لا يكون قد حفظ الجمل التي سنخمّنها */
function shHeld(M,skip){
  const bi=new Map(),tri=new Map(),freq=new Map();
  const add=(m,k,w)=>{let x=m.get(k);if(!x){x=new Map();m.set(k,x);}x.set(w,(x.get(w)||0)+1);};
  M.docs.forEach((d,di)=>{if(skip.has(di))return;const t=d.toks;
    for(let i=0;i<t.length;i++){const w=t[i];freq.set(w,(freq.get(w)||0)+1);if(i>0)add(bi,t[i-1],w);if(i>1)add(tri,t[i-2]+"|"+t[i-1],w);}});
  const top=[...freq].filter(([w])=>SH_AR.test(w)).sort((a,b)=>b[1]-a[1]).slice(40,1500).map(([w])=>w);
  return {bi,tri,freq,top};
}
/* جمل حقيقية من الموسوعة: كلمات عربية فقط، طولها 8 إلى 12 كلمة */
function shSentences(M,n){
  const out=[],seen=new Set(),idx=M.docs.map((d,i)=>i).filter(i=>M.docs[i].entry);
  for(let i=idx.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[idx[i],idx[j]]=[idx[j],idx[i]];}
  for(const di of idx){if(out.length>=n)break;const t=M.docs[di].toks;let s=[];
    for(const w of t){if(LM_PUNCT.has(w)){if(LM_END.has(w)&&s.length>=8&&s.length<=12&&s.every(x=>SH_AR.test(x))){out.push({doc:di,words:s});break;}s=[];continue;}s.push(w);}
    seen.add(di);}
  return out;
}
function shChoices(H,prev2,prev1,truth){
  const norm=lmNorm,used=new Set([norm(truth)]),opts=[truth];
  const f=H.bi.get(prev1);
  if(f){const c=[...f].filter(([w])=>SH_AR.test(w)&&!used.has(norm(w))).sort((a,b)=>b[1]-a[1]);if(c.length){opts.push(c[0][0]);used.add(norm(c[0][0]));}}
  let guard=0;while(opts.length<4&&guard++<400){const w=H.top[Math.random()*H.top.length|0];if(!used.has(norm(w))){opts.push(w);used.add(norm(w));}}
  for(let i=opts.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[opts[i],opts[j]]=[opts[j],opts[i]];}
  /* الآلة تختار من الخيارات نفسها، بما رأته بعد آخر كلمتين، ثم آخر كلمة، ثم بشيوع الكلمة */
  const tr=H.tri.get(prev2+"|"+prev1),bi=H.bi.get(prev1);
  const score=w=>((tr&&tr.get(w))||0)*1e6+((bi&&bi.get(w))||0)*1e3+Math.min(999,H.freq.get(w)||0);
  const mach=opts.reduce((a,b)=>score(b)>score(a)?b:a);
  return {opts,mach};
}
function renderSH(){
  setNav("lab");const still=eggStill();
  view.innerHTML=`<section class="page-head" style="--h:${HUE.ai}"><div class="wrap"><div class="crumb"><a href="#lab">المختبر</a> / لعبة شانون</div><span class="kick">مهمة حقيقية · من مختبرات بِل 1948</span><h1>لعبة شانون</h1><p class="muted">قبل ChatGPT بأكثر من سبعين سنة، صنع المهندس كلود شانون جملًا بلا حاسوب، بكتاب وجداول أرقام عشوائية فقط. هنا تصنع جملتك بطريقته، ثم تبني آلة تعدّ الكلمات، ثم تنافسها في لعبة اخترعها هو: خمّن الكلمة التالية.</p></div></section><section class="wrap narrow k90 sh" id="sh"></section>`;
  const box=$("#sh"),S=()=>shStage();let timers=[];
  stopStars=()=>{timers.forEach(clearTimeout);};
  const steps=el("ol","k90-steps");["كتاب شانون","آلة العدّ","من يخمّن أفضل؟"].forEach(x=>steps.append(el("li",null,x)));
  const stageBox=el("div");box.append(steps,stageBox);
  const M=shModel(),later=(f,ms)=>timers.push(setTimeout(f,still?Math.min(ms,150):ms));
  const starts=LM_STARTS.filter(w=>M.pos.has(w));
  function paintSteps(){const s=S();steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});}
  function go(s){shSet({s});paintSteps();timers.forEach(clearTimeout);timers=[];draw();
    if(s>0)later(()=>{const h=stageBox.querySelector("h2");if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60);}
  function draw(){stageBox.innerHTML="";[stageBook,stageCount,stageGuess,stageWin][S()]();}
  const nextBtn=(c,t,s)=>{const r=el("div","k90-row"),b=el("button","btn btn-accent",t);b.type="button";b.onclick=()=>go(s);r.append(b);c.append(r);return r;};
  const chips=(on)=>{const q=el("div","quick sh-starts");starts.forEach(w=>{const b=el("button","chip",w);b.type="button";b.onclick=()=>on(w,b);q.append(b);});return q;};
  /* المرحلة 1: بالكتاب، كما فعل شانون */
  function stageBook(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 1: كتاب شانون"),el("p",null,"في 1948 أراد شانون أن يبيّن أن الصدفة وحدها، إذا اتبعت ما يأتي عادةً بعد كل كلمة، تصنع كلامًا يشبه كلام البشر. لم يكن عنده حاسوب، فكان يفتح كتابًا على صفحة عشوائية، ويبحث فيها عن آخر كلمة كتبها، ثم ينقل الكلمة التي بعدها. ثم يفتح صفحة أخرى، وهكذا."),el("p",null,"كتابك هنا هو موسوعة أفق. اختر كلمة تبدأ بها:"));
    const q=chips(w=>{q.remove();run(w);}),sent=el("p","m-sent sh-sent"),pages=el("div","sh-pages"),say=el("p","k90-say");say.setAttribute("role","status");
    c.append(q,sent,pages,say);stageBox.append(c);
    let seq=[];
    const paint=()=>{sent.innerHTML="";seq.forEach((w,i)=>sent.append(el("span","m-w"+(i===seq.length-1?" last":""),w+" ")));};
    function run(w){seq=[w];paint();turn();}
    function turn(){
      pages.innerHTML="";if(seq.length>=SH_LEN){end();return;}
      const w=seq[seq.length-1],occ=(M.pos.get(w)||[]).filter(([di,p])=>{const t=M.docs[di].toks;return p+1<t.length&&!LM_PUNCT.has(t[p+1]);});
      if(!occ.length){end(w);return;}
      for(let i=occ.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[occ[i],occ[j]]=[occ[j],occ[i]];}
      const pick=[],docs=new Set();for(const o of occ){if(pick.length>=3)break;if(!docs.has(o[0])||occ.length<6){pick.push(o);docs.add(o[0]);}}
      say.className="k90-say";say.textContent=`فتحنا الموسوعة على ${pick.length===1?"صفحة فيها":pick.length+" صفحات فيها"} «${w}». اختر صفحة لتكشف الكلمة التالية (${seq.length} من ${SH_LEN}).`;
      pick.forEach(([di,p])=>{const d=M.docs[di],t=d.toks,b=el("button","sh-page");b.type="button";
        const pre=lmJoin(t.slice(Math.max(0,p-5),p).filter(x=>!LM_PUNCT.has(x)));
        b.append(el("small",null,"صفحة من «"+d.title+"»"));const line=el("span","sh-line");line.append(pre?pre+" ":"",el("mark",null,t[p])," ");const hid=el("b","sh-hid","؟");line.append(hid);b.append(line);
        b.onclick=()=>{pages.querySelectorAll("button").forEach(x=>x.disabled=true);hid.textContent=t[p+1];b.classList.add("on");seq.push(t[p+1]);paint();later(turn,700);};
        pages.append(b);});}
    function end(stuck){pages.innerHTML="";
      say.className="k90-say hit";say.textContent=(stuck?`لم تأتِ بعد «${stuck}» أي كلمة في الموسوعة، فتوقفت الجملة هنا. `:"")+"هذه جملتك. كل كلمتين متجاورتين فيها جاءتا من نص حقيقي، لكن الجملة كلها؟ اقرأها مرة ثانية 😄";
      const box2=el("div","k90-card sh-orig");box2.append(el("div","k90-lbl","وهذه جملة شانون نفسه، صنعها بالطريقة ذاتها ونشرها سنة 1948:"),el("p","sh-en","THE HEAD AND IN FRONTAL ATTACK ON AN ENGLISH WRITER THAT THE CHARACTER OF THIS POINT IS THEREFORE ANOTHER METHOD FOR THE LETTERS THAT THE TIME OF WHO EVER TOLD THE PROBLEM FOR AN UNEXPECTED"),el("p","muted","ترجمتها الحرفية تقريبًا: «الرأس وفي هجوم أمامي على كاتب إنجليزي أن طابع هذه النقطة هو إذن طريقة أخرى…». ومع ذلك كتب شانون أن عشر كلمات منها متتالية «ليست غير معقولة أبدًا»: attack on an English writer that the character of this."));
      c.append(box2);const r=el("div","k90-row"),a=el("button","btn btn-ghost","جملة أخرى");a.type="button";a.onclick=()=>draw();r.append(a);c.append(r);
      r.append(Object.assign(el("button","btn btn-accent","التالي: آلة العدّ ←"),{type:"button",onclick:()=>go(1)}));}}
  /* المرحلة 2: العدّ بدل فتح الكتاب */
  function stageCount(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 2: آلة العدّ"),el("p",null,`فتح الكتاب مع كل كلمة متعب. الأسرع أن تقرأ الكتاب كله مرة واحدة، وتعدّ: بعد كل كلمة، ما الكلمات التي جاءت بعدها، وكم مرة؟ آلتنا فعلت هذا مع ${M.words.toLocaleString("en-US")} كلمة من الموسوعة في لحظة.`),el("p",null,"اختر كلمة لترى ما تعرفه الآلة عنها:"));
    let w0=null,done={1:null,2:null};
    const bars=el("div","m-pred sh-bars"),q=chips((w,b)=>{q.querySelectorAll(".chip").forEach(x=>x.classList.toggle("on",x===b));w0=w;show();}),out=el("div","sh-gens");out.hidden=true;
    const say=el("p","k90-say");say.setAttribute("role","status");
    c.append(q,bars,out,say);stageBox.append(c);
    function show(){bars.innerHTML="";const r=lmNext(M,[w0],1),top=r.list.filter(x=>!LM_PUNCT.has(x.w)).slice(0,5),mx=top.length?top[0].p:1;
      bars.append(el("div","k90-lbl",`بعد «${w0}» جاءت ${r.list.filter(x=>!LM_PUNCT.has(x.w)).length} كلمة مختلفة، أكثرها:`));
      top.forEach(x=>{const d=el("div","m-opt sh-opt"),bar=el("span","m-bar"),i=el("i");i.style.width=Math.max(3,100*x.p/mx)+"%";bar.append(i);d.append(el("span",null,x.w),bar,el("b",null,Math.round(100*x.p)+"%"));bars.append(d);});
      out.hidden=false;paintGens();}
    function gen(mem){let seq=[w0];for(let k=0;k<SH_GEN;k++){const r=lmNext(M,seq,mem);if(!r.list.length)break;let L=r.list;if(seq.length<6){const nw=L.filter(x=>!LM_PUNCT.has(x.w));if(nw.length)L=nw;}const w=lmSample(L,1);seq.push(w);if(LM_END.has(w))break;}
      done[mem]={seq,segs:lmTrace(M,seq)};paintGens();}
    function paintGens(){out.innerHTML="";
      [[1,"آلة تتذكر كلمة واحدة"],[2,"آلة تتذكر كلمتين"]].forEach(([m,l])=>{const row=el("div","sh-gen"),h=el("div","sh-gh"),b=el("button","btn "+(done[m]?"btn-ghost":"btn-soft"),done[m]?"اكتب من جديد":"دعها تكتب");b.type="button";b.onclick=()=>gen(m);
        h.append(el("b",null,l),b);row.append(h);const p=el("p","m-traced sh-tr");
        if(done[m]){const {seq,segs}=done[m],cols=new Map();segs.forEach(s=>{if(!cols.has(s.doc))cols.set(s.doc,LM_COLS[cols.size%LM_COLS.length]);const sp=el("span","m-seg",lmJoin(seq.slice(s.from,s.from+s.len)));sp.style.setProperty("--c",cols.get(s.doc));p.append(sp," ");});
          row.append(p,el("small","muted",`مقطّعة إلى ${segs.length} قطع، كل قطعة منسوخة كما هي من مكان واحد في الموسوعة.`));}
        out.append(row);});
      if(done[1]&&done[2]&&!c.querySelector(".sh-after")){
        const avg=x=>x.seq.length/x.segs.length,more=avg(done[2])>avg(done[1]);
        const p=el("p","sh-after",more?"لاحظ: بذاكرة كلمتين صارت القطع أطول والجملة أوضح، لكن لأن الآلة صارت تنسخ عبارات كاملة من الموسوعة. كلما طالت ذاكرتها اقتربت من النسخ، ولم تقترب من الفهم.":"جرّب الكتابة أكثر من مرة: بذاكرة كلمتين تميل القطع إلى أن تطول والجملة إلى أن تتضح، لأن الآلة تنسخ عبارات كاملة من الموسوعة. الذاكرة الأطول تقرّبها من النسخ، لا من الفهم.");
        c.append(p);nextBtn(c,"التالي: نافس الآلة ←",2);}}
  }
  /* المرحلة 3: لعبة التخمين (1951) */
  function stageGuess(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 3: من يخمّن أفضل؟"),el("p",null,"في 1951 قلب شانون السؤال: بدل أن يصنع جملة، طلب من شخص أن يخمّن الحرف التالي في نص لا يعرفه. نحن نلعبها بالكلمات: جملتان حقيقيتان من الموسوعة، وأنت والآلة تختاران الكلمة التالية من أربعة خيارات. ولكي لا تغش الآلة، أخفينا عنها المداخل التي جاءت منها الجملتان."));
    const sentences=shSentences(M,SH_ROUNDS);
    if(sentences.length<SH_ROUNDS){c.append(el("p","k90-say","تعذّر تجهيز الجمل الآن. جرّب مرة أخرى."));stageBox.append(c);return;}
    const H=shHeld(M,new Set(sentences.map(s=>s.doc)));
    const score=el("div","sh-score"),line=el("p","m-sent sh-sent"),ch=el("div","sh-ch"),say=el("p","k90-say");say.setAttribute("role","status");
    c.append(score,line,ch,say);stageBox.append(c);
    let r=0,i=2,me=0,mc=0,n=0;const total=sentences.reduce((a,s)=>a+s.words.length-2,0);
    const paintScore=()=>{score.innerHTML="";[["أنت",me,"me"],["الآلة",mc,"mc"]].forEach(([l,v,k])=>{const d=el("div","sh-sc "+k);d.append(el("span",null,l),el("b",null,v));score.append(d);});score.append(el("small","muted",`${n} من ${total}`));};
    function turn(){
      if(r>=sentences.length){end();return;}const s=sentences[r].words;
      if(i>=s.length){r++;i=2;later(turn,300);return;}
      line.innerHTML="";s.slice(0,i).forEach(w=>line.append(el("span","m-w",w+" ")));line.append(el("span","m-cur","▍"));
      const {opts,mach}=shChoices(H,s[i-2],s[i-1],s[i]);ch.innerHTML="";
      say.className="k90-say";say.textContent=`الجملة ${r+1} من ${SH_ROUNDS}: ما الكلمة التالية؟`;
      opts.forEach(w=>{const b=el("button","btn btn-ghost sh-o",w);b.type="button";b.onclick=()=>pick(w);ch.append(b);});
      function pick(w){n++;const ok=w===s[i],mok=mach===s[i];if(ok)me++;if(mok)mc++;paintScore();
        ch.querySelectorAll("button").forEach(b=>{b.disabled=true;const t=b.textContent;if(t===s[i])b.classList.add("sh-y");else if(t===w)b.classList.add("sh-n");if(t===mach)b.append(el("small","sh-bot"," · الآلة"));});
        say.className="k90-say "+(ok?"hit":"miss");say.textContent=(ok?"أصبت.":"الكلمة كانت «"+s[i]+"».")+" "+(mok?"والآلة أصابت أيضًا.":"والآلة اختارت «"+mach+"».");
        i++;later(turn,1300);}}
    function end(){line.remove();ch.remove();shSet({me,mc,n});
      say.className="k90-say hit";say.textContent=me>mc?`فزت ${me} مقابل ${mc}! أنت تقرأ الجملة كلها وتفهم معناها، والآلة لا ترى إلا آخر كلمتين.`:me===mc?`تعادل ${me} مقابل ${mc}. الآلة لا ترى إلا آخر كلمتين، وأنت تفهم الجملة كلها، ومع ذلك تعادلتما. جرّب مرة ثانية.`:`الآلة فازت ${mc} مقابل ${me}! الكلمات الشائعة لعبتها. لكنها لا ترى إلا آخر كلمتين، وأنت تفهم المعنى.`;
      c.append(el("p",null,"ووجد شانون الشيء نفسه: في أحد أمثلته خمّن الشخص الحرف الصحيح من أول محاولة في 79 حرفًا من 102. فالنص الذي نكتبه مليء بما يمكن توقعه. وهذه بالضبط اللعبة التي تتدرب عليها النماذج اللغوية الكبيرة اليوم: خمّن الكلمة التالية. الفرق أنها ترى آلاف الكلمات السابقة لا كلمتين، وتتعلم من نصوص هائلة بشبكات عصبية ضخمة."));
      const r2=el("div","k90-row"),a=el("button","btn btn-ghost","العب جولة أخرى");a.type="button";a.onclick=()=>draw();
      const b=el("button","btn btn-accent","افتح ملف شانون ←");b.type="button";b.onclick=()=>go(3);r2.append(a,b);c.append(r2);}
    paintScore();turn();}
  /* النهاية */
  function stageWin(){
    const g=shGet(),c=el("div","k90-card k90-win");
    c.append(el("p","kick","المرحلة الأخيرة · أنجزت المهمة"),el("p","k90-big","Claude Shannon · 1948"),
      el("p",null,"صنعت جملًا بكتاب كما فعل شانون، ثم بآلة تعدّ، ثم نافستها في لعبته. كل نموذج لغوي، من آلتنا الصغيرة إلى أكبر نموذج اليوم، يجيب عن سؤال شانون نفسه: ما الكلمة التالية على الأرجح؟"));
    if(g.n)c.append(el("p","sh-final",`نتيجتك في لعبة التخمين: أنت ${g.me} · الآلة ${g.mc}، من ${g.n}`));
    const file=el("div","k90-card k90-file");file.innerHTML=`<h2>ملف «لعبة شانون»</h2><ul>
<li>كلود شانون مهندس ورياضي في مختبرات بِل، نشر سنة <b>1948</b> بحث «نظرية رياضية للاتصال» في مجلة Bell System Technical Journal.</li>
<li>صنع فيه جملًا بالصدفة على مراحل: كلمات عشوائية، ثم كل كلمة تتبع التي قبلها. ولم يحتج حاسوبًا: كان يفتح كتابًا عشوائيًا ويبحث عن الكلمة.</li>
<li>في <b>1951</b> نشر «التنبؤ والإنتروبيا في الإنجليزية المطبوعة»، وفيه يخمّن شخص الحرف التالي من نص لا يعرفه.</li>
<li>في أحد أمثلته أصاب التخمين من أول محاولة في <b>79</b> حرفًا من <b>102</b>.</li>
<li>وقدّر أن الإنجليزية المكتوبة «زائدة» بنحو <b>75%</b>: كثير من حروفها يمكن توقعه مما قبله.</li></ul>
<p class="muted k90-src">آلتنا هنا تعدّ أزواج الكلمات في موسوعة أفق فقط. أما النماذج الكبيرة فتتعلم التوقع بشبكات عصبية ومن نصوص أكثر بكثير، لكن مهمتها في التدريب هي نفسها: توقّع ما يأتي بعد.</p>
<p class="k90-src">المصادر: <a href="https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf" target="_blank" rel="noopener">شانون: نظرية رياضية للاتصال (1948)</a> · <a href="https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf" target="_blank" rel="noopener">شانون: التنبؤ والإنتروبيا في الإنجليزية المطبوعة (1951)</a></p>`;
    const acts=el("div","k90-row"),sh=el("button","btn btn-accent","تحدَّ أصحابك");sh.type="button";
    sh.onclick=async()=>{const text=g.n?`لعبت لعبة شانون: خمّنت الكلمة التالية ضد آلة لا تعرف إلا الاحتمالات، والنتيجة ${g.me} مقابل ${g.mc} 🤖 تقدر تغلبها؟`:"لعبت لعبة شانون: صنعت جملًا بكتاب كما فعل شانون سنة 1948، ثم نافست آلة في تخمين الكلمة التالية 🤖 جرّبها",url=SITE+"#shannon";
      if(navigator.share){try{await navigator.share({title:"لعبة شانون · أفق الذكاء",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا التحدي، الصقه لأصحابك.");}catch(_){toast("تعذّر النسخ.");}};
    acts.append(sh);const my=el("a","btn btn-ghost","اصنع ذكاءك ←");my.href="#myai";acts.append(my);
    const lab=el("a","btn btn-ghost","ارجع للمختبر");lab.href="#lab";acts.append(lab);
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>{go(0);window.scrollTo(0,0);};
    file.append(acts,again);stageBox.append(c,file);}
  paintSteps();draw();}
function shCta(){const s=shStage(),a=el("a","lab-cta k90-cta sh-cta");a.href="#shannon";
  a.innerHTML=`<div><span class="kick">${s>=3?"✦ أنجزت المهمة":"مهمة حقيقية · جديد"}</span><h3>لعبة شانون</h3><p>اصنع جملًا بكتاب كما فعل كلود شانون سنة 1948، ثم نافس آلة في تخمين الكلمة التالية.</p><span class="link-btn">${s>=3?"العبها مرة ثانية ←":s>0?"أكمل المهمة ←":"ابدأ المهمة ←"}</span></div><svg class="mini-lc" viewBox="0 0 240 60" aria-hidden="true"><rect x="40" y="12" width="56" height="38" rx="4" fill="none" stroke="#ffd796" stroke-width="1.6" opacity=".8"/><path d="M68 12 V50" stroke="#ffd796" stroke-width="1.2" opacity=".6"/><path d="M48 22h14M48 30h12M48 38h14M76 22h12M76 30h14M76 38h10" stroke="#ffd796" stroke-width="1.2" opacity=".5"/><path d="M110 31 H140" stroke="#c3a6ff" stroke-width="1.6" stroke-dasharray="3 4"/><rect x="146" y="18" width="70" height="26" rx="13" fill="rgba(79,216,255,.15)" stroke="#4fd8ff" stroke-width="1.4"/><text x="181" y="36" text-anchor="middle" font-size="15" fill="#9fe8ff">؟</text></svg>`;
  return a;}
'''+JS_OLD

CTA_OLD='  $("#x-train").prepend(vwCta()); /* 2.10: باب مهمة «شيء هاني» */\n'
CTA_NEW=CTA_OLD+'  $("#x-lm").prepend(shCta()); /* 2.11: باب مهمة «لعبة شانون» */\n'

ROUTE_OLD='  else if(h==="voorwerp") renderVW();'
ROUTE_NEW='  else if(h==="shannon") renderSH(); /* 2.11: مهمة «لعبة شانون» */\n'+ROUTE_OLD

VER_OLD='الإصدار 2.10 · آخر تحديث 16 ديسمبر 2026'
VER_NEW='الإصدار 2.11 · آخر تحديث 16 ديسمبر 2026'

CL_OLD=' {v:"2.10",date:"2026-12-16",title:"شيء هاني",items:['
CL_NEW=' {v:"2.11",date:"2026-12-16",title:"لعبة شانون",items:["في المختبر مهمة حقيقية جديدة: اصنع جملًا بكتاب كما فعل كلود شانون سنة 1948، ثم ابنِ آلة تعدّ ما يأتي بعد كل كلمة، ثم نافسها في لعبة اخترعها شانون سنة 1951: خمّن الكلمة التالية."]},\n'+CL_OLD

edit('src/ai-horizon.html',[(CSS_OLD,CSS_NEW),(JS_OLD,JS_NEW),(CTA_OLD,CTA_NEW),(ROUTE_OLD,ROUTE_NEW),(VER_OLD,VER_NEW),(CL_OLD,CL_NEW)])
