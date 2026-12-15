# 2.10 «شيء هاني» (16 ديسمبر 2026): الترقية الثانية بطلب خالد («روح للأشياء القديمة... وخلها نفس جمال وقوة» إشارة واو، «سوها حبه حبه»).
# «درّب نموذجًا» في المختبر صار لها مهمة كاملة في #voorwerp مبنية على قصة حقيقية: Hanny's Voorwerp (Galaxy Zoo، 2007).
# 1) تطوّع: صنّف 8 مجرات، 2) درّب الآلة (أقرب 7 جيران على رقمين: التكتّل والزرقة) وشاهدها تفرز 48 مجرة،
# 3) اعثر على الصورة الغريبة بين 12 صورة صنّفتها الآلة بثقة، وشاهد أين وقعت في خريطتها، 4) ما هو؟ ثلاثة أجوبة ورسم صدى الكوازار، 5) ملف الاكتشاف بمصادره.
# المصادر: ناسا (Hubble Zooms in on a Space Oddity، 2011)، Lintott et al. 2009 (arXiv 0906.5304)، صفحة نتائج Galaxy Zoo.
# يُطبَّق بعد patch143 (2.9) وpatch141 (2.9.1). بطاقة في تبويب «درّب نموذجًا» تفتح المهمة. الحالة في ufuq-vw (s من 0 إلى 4). صفحة عربية فقط. تعيد استعمال أنماط k90 (2.9).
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
CSS_NEW=r'''/* 2.10: مهمة «شيء هاني» (#voorwerp) */
.vw-teach{display:flex;gap:18px;align-items:center;flex-wrap:wrap;margin:6px 0}
.vw-frame{width:180px;height:180px;border-radius:16px;overflow:hidden;border:1px solid var(--sky-line);flex:none;background:#000}
.vw-frame img{width:100%;height:100%;display:block}
.vw-pop{animation:vwpop .35s ease}
@keyframes vwpop{from{transform:scale(.92);opacity:.4}to{transform:none;opacity:1}}
.vw-side{display:flex;flex-direction:column;gap:10px;flex:1;min-width:150px}
.vw-count{font-size:.88rem;color:var(--sky-muted)}
.vw-btns{display:flex;gap:8px;flex-wrap:wrap}
.vw-btns .btn{flex:1;min-width:110px}
.vw-s{border-color:rgba(79,216,255,.7)!important;color:#9fe8ff!important}
.vw-e{border-color:rgba(255,200,87,.7)!important;color:#ffd98a!important}
.vw-strip,.vw-belt{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.vw-th{width:40px;height:40px;border-radius:9px;border:2px solid;display:block;background:#000}
.vw-th.s{border-color:rgba(79,216,255,.8)}.vw-th.e{border-color:rgba(255,200,87,.8)}
.vw-th.bad{outline:2px solid #ff8a94;outline-offset:1px}
.vw-belt .vw-th{width:34px;height:34px;animation:vwpop .3s ease both}
.vw-key{display:flex;gap:14px;font-size:.82rem;color:var(--sky-muted);margin-top:6px}
.vw-key i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-inline-end:5px;vertical-align:-1px}
.vw-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:8px}
.vw-card{display:flex;flex-direction:column;gap:2px;align-items:center;padding:6px;border-radius:12px;border:1px solid var(--sky-line);background:rgba(255,255,255,.03);color:var(--sky-fg);font:inherit;cursor:pointer;min-width:0;transition:border-color .3s,box-shadow .3s,opacity .3s}
.vw-card img{width:100%;aspect-ratio:1;border-radius:9px;display:block;margin-bottom:4px;background:#000}
.vw-card b{font-size:.8rem;font-weight:600}
.vw-card small{font-size:.72rem;color:var(--sky-muted)}
.vw-card.s b{color:#9fe8ff}.vw-card.e b{color:#ffd98a}
.vw-card.no{opacity:.45;border-color:rgba(255,138,148,.45)}
.vw-card.yes{border-color:#7dffb0;box-shadow:0 0 18px rgba(125,255,176,.4)}
.vw-card:disabled{cursor:default}
.vw-look{display:grid;grid-template-columns:auto minmax(0,1fr);gap:14px;align-items:center;margin-top:12px;padding:12px;border-radius:14px;border:1px solid rgba(79,216,255,.35);background:rgba(79,216,255,.06)}
.vw-big{width:200px;height:200px;border-radius:14px;border:1px solid var(--sky-line);display:block;background:#000;image-rendering:auto}
.vw-mini{width:150px;height:150px;margin:4px auto 10px}
.vw-win{margin:4px auto 12px;box-shadow:0 0 30px rgba(125,255,176,.35)}
.vw-opts{display:flex;flex-direction:column;gap:8px;margin-top:6px}
.vw-opts .btn{justify-content:flex-start;text-align:start}
.vw-right{border-color:#7dffb0!important;color:#7dffb0!important}
.vw .k90-big{font-size:1.9rem!important}
@media (max-width:560px){.vw-grid{grid-template-columns:repeat(3,minmax(0,1fr))}.vw-look{grid-template-columns:minmax(0,1fr);justify-items:center;text-align:center}.vw-look .k90-row{justify-content:center}.vw-big{width:min(220px,70vw);height:auto;aspect-ratio:1}.vw-frame{width:150px;height:150px}}
@media (prefers-reduced-motion:reduce){.vw-pop,.vw-belt .vw-th{animation:none}}
'''+CSS_OLD

JS_OLD='function renderLab(){\n'
JS_NEW=r'''/* 2.10: مهمة «شيء هاني» (#voorwerp): درّب آلة تصنّف المجرات، ثم اعثر على ما لا تراه */
const VW_TRAIN=60,VW_SORT=48,VW_GRID=12,VW_K=7;
function vwGet(){const v=store.get("ufuq-vw",{});return v&&typeof v==="object"?v:{};}
function vwSet(o){store.set("ufuq-vw",Object.assign(vwGet(),o));}
function vwStage(){return Math.max(0,Math.min(4,+vwGet().s||0));}
let vwMem=null;
function vwGal(t,seed){const g=makeGalaxy(t,seed),cv=renderGalaxy(g);return {t,cv,url:cv.toDataURL(),f:galFeatures(cv)};}
/* الصورة الغريبة: مجرة حلزونية وتحتها كتلة غاز خضراء */
function vwOdd(){
  const g=makeGalaxy("s",7741);g.size=.62;g.blue=.75;g.armStr=Math.max(.6,g.armStr);
  const base=renderGalaxy(g),cv=document.createElement("canvas");cv.width=cv.height=GZ;const c=cv.getContext("2d");
  c.fillStyle="#000";c.fillRect(0,0,GZ,GZ);c.drawImage(base,-18,-20);
  c.globalCompositeOperation="lighter";const R=mulberry32(99);
  for(let i=0;i<9;i++){const x=72+R()*26,y=78+R()*22,r=9+R()*12,gr=c.createRadialGradient(x,y,0,x,y,r);
    gr.addColorStop(0,"rgba(70,235,170,.32)");gr.addColorStop(.6,"rgba(40,190,150,.12)");gr.addColorStop(1,"rgba(0,0,0,0)");c.fillStyle=gr;c.beginPath();c.arc(x,y,r,0,7);c.fill();}
  c.globalCompositeOperation="source-over";c.fillStyle="#000";c.beginPath();c.ellipse(86,90,4,3,.5,0,7);c.globalAlpha=.55;c.fill();c.globalAlpha=1;
  return {t:"x",cv,url:cv.toDataURL(),f:galFeatures(cv)};}
function vwData(){
  if(vwMem)return vwMem;const R=mulberry32(4242),seed=()=>R()*2147483647|0,mk=n=>{const ty=Array.from({length:n},(_,i)=>i%2?"s":"e");for(let i=n-1;i>0;i--){const j=R()*(i+1)|0;[ty[i],ty[j]]=[ty[j],ty[i]];}return ty.map(t=>vwGal(t,seed()));};
  vwMem={teach:mk(8),train:mk(VW_TRAIN),sort:mk(VW_SORT),grid:mk(VW_GRID-1),odd:vwOdd(),mine:null};
  /* ترتيب ثابت للشبكة، والغريبة في المكان السابع */
  vwMem.grid.splice(6,0,vwMem.odd);return vwMem;}
function vwModel(){const D=vwData(),mine=D.mine||D.teach.map(t=>t.t);return [...D.teach.map((t,i)=>({f:t.f,label:mine[i]})),...D.train.map(t=>({f:t.f,label:t.t}))];}
function vwPred(m,f){const r=knn(m,f,VW_K);return {l:r.label,p:Math.round(100*r.votes/r.k)};}
function vwMap(cv,m,o){
  const {g,w}=k90Fit(cv,o.h),h=o.h,pad=16,pw=w-2*pad,ph=h-2*pad,X=v=>pad+v*pw,Y=v=>h-pad-v*ph;
  const nx=44,ny=Math.max(10,Math.round(nx*ph/pw)),cw=pw/nx,chh=ph/ny;
  for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const r=knn(m,{x:(i+.5)/nx,y:1-(j+.5)/ny},VW_K),x0=Math.round(pad+i*cw),y0=Math.round(pad+j*chh);
    g.fillStyle=r.label==="s"?"rgba(79,216,255,.20)":"rgba(255,200,87,.18)";g.fillRect(x0,y0,Math.round(pad+(i+1)*cw)-x0,Math.round(pad+(j+1)*chh)-y0);}
  g.strokeStyle="rgba(200,190,255,.25)";g.lineWidth=1;g.strokeRect(pad,pad,pw,ph);
  for(const t of m){g.fillStyle=GZ_COL[t.label];g.globalAlpha=.85;g.beginPath();g.arc(X(t.f.x),Y(t.f.y),2.6,0,7);g.fill();}g.globalAlpha=1;
  if(o.odd){const R=w<500?12:15,x=Math.max(pad+R+2,Math.min(w-pad-R-2,X(o.odd.f.x))),y=Math.max(pad+R+2,Math.min(h-pad-R-2,Y(o.odd.f.y)));g.save();g.beginPath();g.arc(x,y,R,0,7);g.clip();g.drawImage(o.odd.cv,x-R*1.3,y-R*1.3,2.6*R,2.6*R);g.restore();
    g.strokeStyle="#7dffb0";g.lineWidth=2.5;g.beginPath();g.arc(x,y,R+2,0,7);g.stroke();g.fillStyle="#7dffb0";g.textAlign=x>w/2?"right":"left";g.fillText("الغريبة",x+(x>w/2?-R-6:R+6),y+4);}
}
/* صدى الكوازار: القلب يضيء ثم ينطفئ، والضوء يصل الغيمة متأخرًا */
function vwEcho(cv,still){
  let raf=0,t0=performance.now();const P=6000;
  const frame=now=>{const {g,w,h}=k90Fit(cv,150),t=still?.62:((now-t0)%P)/P,cx=w*.3,cy=h*.42,ox=w*.74,oy=h*.62,D=Math.hypot(ox-cx,oy-cy);
    g.fillStyle="#04030b";g.fillRect(0,0,w,h);
    for(let i=0;i<30;i++){const a=(i*137.5)%360*Math.PI/180,r=(i*13)%46+4;g.fillStyle="rgba(190,200,255,.5)";g.fillRect(cx+Math.cos(a)*r*1.6,cy+Math.sin(a)*r*.7,1.4,1.4);}
    const on=t<.35,front=t*D/.55,lit=front>=D-26;
    const cg=g.createRadialGradient(cx,cy,0,cx,cy,on?30:10);cg.addColorStop(0,on?"#fff":"#ffd9a0");cg.addColorStop(1,"rgba(0,0,0,0)");g.fillStyle=cg;g.beginPath();g.arc(cx,cy,on?30:10,0,7);g.fill();
    if(!still&&t<.55){g.strokeStyle=on?"rgba(255,245,210,.55)":"rgba(255,245,210,.25)";g.lineWidth=on?3:1.5;g.beginPath();g.arc(cx,cy,front,0,7);g.stroke();}
    const og=g.createRadialGradient(ox,oy,0,ox,oy,34);og.addColorStop(0,lit?"rgba(90,255,180,.85)":"rgba(90,255,180,.12)");og.addColorStop(1,"rgba(0,0,0,0)");g.fillStyle=og;g.beginPath();g.ellipse(ox,oy,40,26,.4,0,7);g.fill();
    g.font="11px system-ui,sans-serif";g.textAlign="center";g.fillStyle="rgba(230,225,255,.85)";
    g.fillText(on?"الكوازار يسطع":"الكوازار خفت",cx,cy+42);g.fillText(lit?"الغيمة تتوهج":"غيمة مظلمة",ox,oy+40);
    if(!still)raf=requestAnimationFrame(frame);};
  raf=requestAnimationFrame(frame);return ()=>cancelAnimationFrame(raf);}
function renderVW(){
  setNav("lab");const still=eggStill();
  view.innerHTML=`<section class="page-head" style="--h:${HUE.ai}"><div class="wrap"><div class="crumb"><a href="#lab">المختبر</a> / شيء هاني</div><span class="kick">مهمة حقيقية · من مشروع Galaxy Zoo</span><h1>شيء هاني</h1><p class="muted">في صيف 2007 دعا الفلكيون الناس إلى تصنيف صور المجرات عبر الإنترنت، لتتعلم منها الآلات لاحقًا. وهناك رأت معلمة هولندية شيئًا لم يره أحد. هنا تتطوع أنت، وتدرّب آلة، ثم تكتشف ما لا تستطيع رؤيته.</p></div></section><section class="wrap narrow k90 vw" id="vw"></section>`;
  const box=$("#vw"),S=()=>vwStage();let timers=[],stops=[];
  stopStars=()=>{timers.forEach(clearTimeout);stops.forEach(f=>f());};
  const steps=el("ol","k90-steps");["تطوّع","درّب الآلة","الغريب","ما هو؟"].forEach(x=>steps.append(el("li",null,x)));
  const stageBox=el("div");box.append(steps,stageBox);
  const D=vwData();
  function paintSteps(){const s=S();steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});}
  function go(s){vwSet({s});paintSteps();stops.forEach(f=>f());stops=[];draw();
    if(s>0)timers.push(setTimeout(()=>{const h=stageBox.querySelector("h2");if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60));}
  function draw(){stageBox.innerHTML="";const s=S();[stageTeach,stageSort,stageOdd,stageWhat,stageWin][s]();}
  function watch(c,fn){fn();const ro=new ResizeObserver(fn);ro.observe(c);stops.push(()=>ro.disconnect());}
  /* المرحلة 1: أنت متطوع */
  function stageTeach(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 1: تطوّع"),el("p",null,"الآن 12 يوليو 2007، يوم انطلاق Galaxy Zoo. صنّف 8 مجرات: «حلزونية» لها أذرع ملتفة، أو «إهليلجية» ناعمة بيضاوية. تصنيفك سيدخل مع تصنيفات آلاف المتطوعين في تدريب آلة."));
    const tw=el("div","vw-teach"),fr=el("div","vw-frame"),im=el("img"),side=el("div","vw-side"),cnt=el("span","vw-count"),bt=el("div","vw-btns");
    const bs=el("button","btn vw-s","حلزونية"),be=el("button","btn vw-e","إهليلجية");bs.type=be.type="button";bt.append(bs,be);
    fr.append(im);side.append(cnt,bt);tw.append(fr,side);
    const strip=el("div","vw-strip"),say=el("p","k90-say");say.setAttribute("role","status");
    c.append(tw,strip,say);stageBox.append(c);
    const mine=[];
    const show=()=>{const i=mine.length;if(i>=D.teach.length){done();return;}im.src=D.teach[i].url;im.alt="المجرة رقم "+(i+1);cnt.textContent=`المجرة ${i+1} من 8`;};
    const pick=l=>{const i=mine.length;if(i>=8)return;mine.push(l);const t=el("img","vw-th "+l);t.src=D.teach[i].url;t.alt=GZ_TN[l];strip.append(t);
      if(!still){fr.classList.remove("vw-pop");void fr.offsetWidth;fr.classList.add("vw-pop");}show();};
    bs.onclick=()=>pick("s");be.onclick=()=>pick("e");
    function done(){tw.hidden=true;D.mine=mine.slice();const agree=D.teach.filter((t,i)=>t.t===mine[i]).length;
      say.className="k90-say hit";say.textContent=agree===8?"صنّفت 8 مجرات، واتفقت مع أغلب المتطوعين فيها كلها 👏":`صنّفت 8 مجرات، واتفقت مع أغلب المتطوعين في ${agree} منها. لا بأس: الآلة ستتعلم من رأي الأغلبية، لا من شخص واحد.`;
      const r=el("div","k90-row"),nx=el("button","btn btn-accent","التالي: درّب الآلة ←");nx.type="button";nx.onclick=()=>go(1);r.append(nx);c.append(r);}
    show();}
  /* المرحلة 2: الآلة تتعلم وتفرز */
  function stageSort(){
    const m=vwModel(),c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 2: درّب الآلة"),el("p",null,"جمعنا تصنيفاتك مع تصنيفات 60 مجرة من متطوعين آخرين. الآلة لا ترى الصورة كما تراها، بل تحوّل كل مجرة إلى رقمين: كم فيها من تفاصيل كالأذرع، وكم يميل ضوؤها إلى الأزرق. ثم تعطي كل مجرة جديدة تصنيف أقرب 7 أمثلة تعلّمتها."));
    const mc=el("canvas","k90-cv");mc.setAttribute("role","img");mc.setAttribute("aria-label","خريطة ما تعلّمته الآلة: الأزرق منطقة الحلزونية والأصفر منطقة الإهليلجية");
    c.append(el("div","k90-lbl","ما تعلّمته الآلة (يمينًا: تفاصيل أكثر، أعلى: لون أزرق أكثر):"),mc);
    const key=el("div","vw-key");key.innerHTML='<span><i style="background:#4fd8ff"></i>حلزونية</span><span><i style="background:#ffc857"></i>إهليلجية</span>';c.append(key);
    const go2=el("button","btn btn-accent","شغّل الآلة على 48 مجرة جديدة");go2.type="button";const r=el("div","k90-row");r.append(go2);
    const belt=el("div","vw-belt"),say=el("p","k90-say");say.setAttribute("role","status");c.append(r,belt,say);stageBox.append(c);
    watch(c,()=>vwMap(mc,m,{h:Math.round(Math.min(300,Math.max(200,k90W(mc)*.5)))}));
    go2.onclick=()=>{go2.remove();let i=0,ok=0;const preds=D.sort.map(t=>vwPred(m,t.f));
      const step=()=>{const n=still?VW_SORT:Math.min(VW_SORT,i+2);for(;i<n;i++){const t=D.sort[i],p=preds[i],im=el("img","vw-th "+p.l+(p.l===t.t?"":" bad"));im.src=t.url;im.alt=GZ_TN[p.l];belt.append(im);if(p.l===t.t)ok++;
          say.className="k90-say";say.textContent=`فرزت ${i+1} من ${VW_SORT}…`;}
        if(i<VW_SORT){timers.push(setTimeout(step,70));return;}
        say.className="k90-say hit";say.textContent=`فرزت الآلة 48 مجرة في ثوانٍ، وأصابت في ${ok} منها. المتطوع يحتاج دقائق لهذا كله. تخيّل مليون صورة!`;
        const nx=el("button","btn btn-accent","التالي: آلة لا تُخطئ؟ ←");nx.type="button";nx.onclick=()=>go(2);const r2=el("div","k90-row");r2.append(nx);c.append(r2);};
      step();};}
  /* المرحلة 3: اعثر على الغريب */
  function stageOdd(){
    const m=vwModel(),c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 3: الغريب"),el("p",null,"هذه 12 صورة جديدة فرزتها الآلة، وتحت كل واحدة تصنيفها ومدى ثقتها. لكن في إحداها شيء لا يشبه أي شيء علّمناها إياه. افتح الصور، وجد الغريب قبل أن يضيع بين المليون."));
    const grid=el("div","vw-grid");const look=el("div","vw-look");look.hidden=true;const say=el("p","k90-say");say.setAttribute("role","status");
    c.append(grid,look,say);stageBox.append(c);let miss=0,cur=-1;
    D.grid.forEach((t,i)=>{const p=vwPred(m,t.f),b=el("button","vw-card "+p.l);b.type="button";const im=el("img");im.src=t.url;im.alt="الصورة "+(i+1);
      b.append(im,el("b",null,GZ_TN[p.l]),el("small",null,`ثقة ${p.p}%`));b.onclick=()=>open(i);grid.append(b);});
    function open(i){cur=i;const t=D.grid[i],p=vwPred(m,t.f);look.hidden=false;look.innerHTML="";
      const big=el("img","vw-big");big.src=t.url;big.alt="الصورة "+(i+1)+" مكبّرة";
      const side=el("div");side.append(el("h3",null,`الصورة ${i+1}`),el("p","muted",`الآلة: ${GZ_TN[p.l]}، بثقة ${p.p}%.`));
      const y=el("button","btn btn-accent","هذه هي الغريبة!"),n=el("button","btn btn-ghost","عادية، أكمل");y.type=n.type="button";const r=el("div","k90-row");r.append(y,n);side.append(r);
      look.append(big,side);y.onclick=()=>judge(i);n.onclick=()=>{look.hidden=true;};
      look.scrollIntoView({block:"nearest",behavior:still?"auto":"smooth"});}
    function judge(i){const t=D.grid[i];
      if(t.t!=="x"){miss++;say.className="k90-say miss";say.textContent=(miss>=2?"لا، هذه "+GZ_TN[t.t]+" عادية. تلميح: لا تنظر إلى المجرة نفسها، بل إلى ما حولها، وإلى ألوانه.":"لا، هذه "+GZ_TN[t.t]+" عادية تمامًا. ابحث أكثر.");
        const card=grid.children[i];card.classList.add("no");if(!still){card.classList.remove("k90-shake");void card.offsetWidth;card.classList.add("k90-shake");}look.hidden=true;return;}
      const p=vwPred(m,t.f);grid.children[i].classList.add("yes");look.hidden=true;
      say.className="k90-say hit";say.textContent=`وجدتها! تحت المجرة كتلة خضراء مزرقة لا تشبه أي مجرة. والآلة؟ قالت «${GZ_TN[p.l]}» بثقة ${p.p}% ومضت.`;
      const mc=el("canvas","k90-cv");mc.setAttribute("role","img");mc.setAttribute("aria-label","مكان الصورة الغريبة في خريطة الآلة");
      c.append(el("div","k90-lbl","أين وضعتها الآلة في خريطتها؟"),mc,el("p",null,"اللون الأخضر رفع رقم «الزرقة» قليلًا، فوقعت الصورة في منطقة الحلزونية. الآلة لا تملك خانة اسمها «لا أعرف»: كل صورة عندها إما هذا أو ذاك. لهذا لم تنتبه، ولهذا نحتاج عينًا بشرية تسأل: ما هذا؟"));
      watch(c,()=>vwMap(mc,m,{h:Math.round(Math.min(280,Math.max(190,k90W(mc)*.48))),odd:t}));
      const nx=el("button","btn btn-accent","التالي: ما هذا الشيء؟ ←");nx.type="button";nx.onclick=()=>go(3);const r=el("div","k90-row");r.append(nx);c.append(r);
      grid.querySelectorAll("button").forEach(b=>b.disabled=true);}}
  /* المرحلة 4: ما هو؟ */
  function stageWhat(){
    const c=el("div","k90-card"),od=el("img","vw-big vw-mini");od.src=D.odd.url;od.alt="الصورة الغريبة";
    c.append(el("h2",null,"المرحلة 4: ما هو؟"),od,el("p",null,"في 2007 رأت هاني فان أركل، معلمة هولندية متطوعة، شيئًا كهذا قرب المجرة IC 2497، فلفتت إليه انتباه الفلكيين، ولم يكن عندهم جواب جاهز. ما رأيك أنت؟"));
    const opts=[["نجم قريب أمام المجرة","لا: النجوم القريبة تبدو نقاطًا حادة بيضاء أو صفراء، وهذا ضباب واسع أخضر."],["خلل في الكاميرا","فكرة معقولة، لكن الفلكيين رصدوه بعدها بتلسكوبات أخرى فظهر في كل مرة. إنه حقيقي."],["غيمة غاز ضخمة تتوهج","x"]];
    const ch=el("div","vw-opts"),say=el("p","k90-say");say.setAttribute("role","status");
    opts.forEach(([t,why])=>{const b=el("button","btn btn-ghost",t);b.type="button";b.onclick=()=>{
      if(why!=="x"){say.className="k90-say miss";say.textContent=why;b.disabled=true;return;}
      ch.querySelectorAll("button").forEach(x=>x.disabled=true);b.classList.add("vw-right");say.className="k90-say hit";say.textContent="صحيح! غيمة غاز بحجم مجرتنا تقريبًا. لكن ما الذي يضيئها؟ لا نجوم كافية فيها.";
      const ec=el("canvas","k90-cv");ec.setAttribute("aria-hidden","true");
      c.append(el("div","k90-lbl","الجواب أغرب من السؤال:"),ec,el("p",null,"في قلب المجرة المجاورة ثقب أسود ضخم كان يبتلع الغاز بشراهة، فصار «كوازارًا» شديد السطوع، وضوؤه أضاء الغيمة البعيدة. ثم هدأ الكوازار وخفت. لكن ضوءه القديم ما زال يسافر إلى الغيمة، فهي تتوهج بضوء مصدر انطفأ قبل أقل من 200 ألف سنة. كأنك ترى وهج نار بعد أن انطفأت."));
      const stop=vwEcho(ec,still);stops.push(stop);
      const nx=el("button","btn btn-accent","افتح ملف الاكتشاف ←");nx.type="button";nx.onclick=()=>go(4);const r=el("div","k90-row");r.append(nx);c.append(r);};ch.append(b);});
    c.append(ch,say);stageBox.append(c);}
  /* النهاية */
  function stageWin(){
    const c=el("div","k90-card k90-win"),od=el("img","vw-big vw-win");od.src=D.odd.url;od.alt="";
    c.append(el("p","kick","المرحلة الأخيرة · أنجزت المهمة"),el("p","k90-big","Hanny's Voorwerp"),od,
      el("p",null,"«فورويرب» كلمة هولندية تعني «شيء». ومن يومها صار اسمه «شيء هاني». آلة تفرز ملايين الصور ممتازة في ما تعلّمته، لكن الاكتشاف يأتي غالبًا مما لم يتعلّمه أحد."));
    const file=el("div","k90-card k90-file");file.innerHTML=`<h2>ملف «شيء هاني»</h2><ul>
<li>اكتشفته المعلمة الهولندية <b>هاني فان أركل</b> سنة <b>2007</b> وهي تتطوع في Galaxy Zoo.</li>
<li>غيمة غاز بحجم مجرتنا تقريبًا، قرب المجرة <b>IC 2497</b> على بعد نحو <b>650</b> مليون سنة ضوئية.</li>
<li>لونها الأخضر من غاز الأكسجين المتوهج.</li>
<li>أضاءها كوازار في قلب المجرة المجاورة، خفت سطوعه مئة مرة أو أكثر قبل أقل من <b>200,000</b> سنة.</li>
<li>صوّرها تلسكوب هابل، فوجد في طرفها القريب من المجرة نجومًا تولد الآن.</li>
<li>في سنته الأولى تلقى Galaxy Zoo أكثر من <b>50</b> مليون تصنيف من نحو <b>150,000</b> متطوع.</li></ul>
<p class="muted k90-src">المجرات هنا مرسومة بالحاسوب، والآلة ترى رقمين فقط ليسهل عليك أن ترى كيف تفكر. أما الصورة الحقيقية لـ«شيء هاني» فمن مسح سلون (SDSS) ثم تلسكوب هابل.</p>
<p class="k90-src">المصادر: <a href="https://science.nasa.gov/missions/hubble/hubble-zooms-in-on-a-space-oddity" target="_blank" rel="noopener">ناسا: هابل يقترب من «شيء هاني»</a> · <a href="https://arxiv.org/abs/0906.5304" target="_blank" rel="noopener">بحث لينتوت وزملائه (2009)</a> · <a href="https://www.zooniverse.org/projects/zookeeper/galaxy-zoo/about/results" target="_blank" rel="noopener">نتائج Galaxy Zoo</a></p>`;
    const acts=el("div","k90-row"),sh=el("button","btn btn-accent","تحدَّ أصحابك");sh.type="button";
    sh.onclick=async()=>{const text="درّبت آلة تصنّف المجرات، ثم وجدت الشيء الذي فاتها، كما فعلت معلمة هولندية في 2007 🔭 هل تجده أنت؟",url=SITE+"#voorwerp";
      if(navigator.share){try{await navigator.share({title:"شيء هاني · أفق الذكاء",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا التحدي، الصقه لأصحابك.");}catch(_){toast("تعذّر النسخ.");}};
    acts.append(sh);const e=KB_BY_ID.K177;if(e){const b=el("button","btn btn-ghost","Galaxy Zoo في الموسوعة ←");b.type="button";b.onclick=()=>goTo(e);acts.append(b);}
    const lab=el("a","btn btn-ghost","ارجع للمختبر");lab.href="#lab";acts.append(lab);
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>{D.mine=null;go(0);window.scrollTo(0,0);};
    file.append(acts,again);stageBox.append(c,file);}
  paintSteps();draw();}
function vwCta(){const s=vwStage(),a=el("a","lab-cta k90-cta vw-cta");a.href="#voorwerp";
  a.innerHTML=`<div><span class="kick">${s>=4?"✦ أنجزت المهمة":"مهمة حقيقية · جديد"}</span><h3>شيء هاني</h3><p>درّب آلة تفرز المجرات بالآلاف، ثم اعثر على الشيء الذي فاتها، كما فعلت معلمة هولندية في 2007.</p><span class="link-btn">${s>=4?"العبها مرة ثانية ←":s>0?"أكمل المهمة ←":"ابدأ المهمة ←"}</span></div><svg class="mini-lc" viewBox="0 0 240 60" aria-hidden="true"><ellipse cx="70" cy="26" rx="34" ry="13" fill="none" stroke="#4fd8ff" stroke-width="2" opacity=".8" transform="rotate(-18 70 26)"/><circle cx="70" cy="26" r="6" fill="#fff4d8"/><ellipse cx="150" cy="40" rx="30" ry="14" fill="#5cf0b0" opacity=".55"/><ellipse cx="160" cy="36" rx="16" ry="9" fill="#7dffb0" opacity=".6"/></svg>`;
  return a;}
'''+JS_OLD

CTA_OLD='$("#g-zoo").onclick=()=>goTo(KB_BY_ID.K177);\n'
CTA_NEW=CTA_OLD+'  $("#x-train").prepend(vwCta()); /* 2.10: باب مهمة «شيء هاني» */\n'

ROUTE_OLD='  else if(h==="kepler90") renderK90();'
ROUTE_NEW='  else if(h==="voorwerp") renderVW(); /* 2.10: مهمة «شيء هاني» */\n'+ROUTE_OLD

VER_OLD='الإصدار 2.9.1 · آخر تحديث 16 ديسمبر 2026'
VER_NEW='الإصدار 2.10 · آخر تحديث 16 ديسمبر 2026'

CL_OLD=' {v:"2.9",date:"2026-12-16",title:"الكوكب الثامن",items:['
CL_NEW=' {v:"2.10",date:"2026-12-16",title:"شيء هاني",items:["في المختبر مهمة حقيقية جديدة: تطوّع كما تطوّع الناس في Galaxy Zoo سنة 2007، ودرّب آلة تفرز المجرات بالآلاف، ثم اعثر على الشيء الغريب الذي فاتها، كما فعلت المعلمة الهولندية هاني فان أركل."]},\n'+CL_OLD

edit('src/ai-horizon.html',[(CSS_OLD,CSS_NEW),(JS_OLD,JS_NEW),(CTA_OLD,CTA_NEW),(ROUTE_OLD,ROUTE_NEW),(VER_OLD,VER_NEW),(CL_OLD,CL_NEW)])
