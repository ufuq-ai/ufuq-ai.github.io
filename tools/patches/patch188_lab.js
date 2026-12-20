/* ================= 3.14: شاشة المختبر (تملأ الشاشة مثل ألعاب الصالة) ================= */
let xpCur=null,xpT0=0;
function xpClose(){xpTimeAdd();if(xpCur){xpCur.stop();xpCur=null;}const o=$("#xp-ov");if(o){o.remove();document.documentElement.classList.remove("gm-on");}}
function xpHit(k){if(document.documentElement.lang==="en")return;try{const g=window.goatcounter;if(g&&typeof g.count==="function")g.count({path:"exp-"+k,title:"قاعة التجارب: "+k,event:true});}catch(_){}}
/* لا نفتح لوحة والإصبع ما زال يسحب في المنصة، بل بعد أن يرفعه */
let xpPtr=0;addEventListener("pointerdown",()=>{xpPtr=1;},true);["pointerup","pointercancel"].forEach(n=>addEventListener(n,()=>{xpPtr=0;},true));
function xpOpen(k){xpClose();const X=XP_BY[k];if(!X){history.replaceState(null,"","#exp");return;}
  XP.seen[k]=1;XP.plays=(XP.plays||0)+1;xpSave();xpT0=Date.now();xpHit(k);
  const o=el("div","xp-ov xp-ov-"+k);o.id="xp-ov";o.setAttribute("role","dialog");o.setAttribute("aria-modal","true");o.setAttribute("aria-label",X.t);o.style.setProperty("--xa",XP_ACC[k]);
  o.innerHTML=`<canvas class="xp-world" aria-hidden="true"></canvas>
    <div class="gm-bar xp-bar"><button class="gm-x" type="button" aria-label="رجوع إلى قاعة التجارب"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
      <strong class="gm-ttl">${X.t}</strong><div class="gm-hud xp-hud"></div>
      <button class="gm-mute" type="button" aria-label="${GM.snd?"أطفئ الصوت":"شغّل الصوت"}">${gmSndIcon(GM.snd)}</button></div>
    <div class="xp-body">
      <div class="xp-scr">
        <div class="xp-intro"><span class="xp-kick">${X.tag} · مختبر تفاعلي</span><p>${X.lede}</p></div>
        <div class="xp-bench" id="xp-bench"></div>
        <section class="xp-log" aria-labelledby="xp-lgh"><div class="xp-dh"><h2 class="xp-h2" id="xp-lgh">سجل التجربة</h2><a class="xp-bk-s" href="#exp-book">دفترك ←</a></div><ol class="xp-disc" id="xp-disc"></ol></section>
        <section class="xp-more"><h2 class="xp-h2">اسأل أفق عن هذه التجربة</h2><div class="schips xo-ask"></div><nav class="xp-nx xo-nx" aria-label="تجارب أخرى"></nav><h3 class="sl-srch">المصادر</h3><ul class="sl-src xo-src"></ul></section>
      </div>
      <div class="xp-dock" id="xp-dock"></div>
    </div>`;
  view.append(o);document.documentElement.classList.add("gm-on");
  o.querySelector(".gm-x").onclick=()=>{location.hash="exp";};
  const mu=o.querySelector(".gm-mute");mu.onclick=()=>{GM.snd=!GM.snd;gmSave();mu.innerHTML=gmSndIcon(GM.snd);mu.setAttribute("aria-label",GM.snd?"أطفئ الصوت":"شغّل الصوت");const s=$("#xp-snd");if(s){s.setAttribute("aria-pressed",GM.snd);s.innerHTML=`${gmSndIcon(GM.snd)} الصوت ${GM.snd?"شغّال":"مطفأ"}`;}};
  o.addEventListener("keydown",ev=>{if(ev.key==="Escape"&&drawer.hidden){ev.preventDefault();const pn=o.querySelector(".gm-pn");if(pn&&!pn.classList.contains("xp-pn-start")){pn.remove();return;}location.hash="exp";}});
  o.addEventListener("pointerdown",()=>gmAudio(),{once:true});
  const world=xpHeadSky(o.querySelector(".xp-world"),k),S={},bench=o.querySelector("#xp-bench");
  const flow=xpFlow(X,S,o);
  const stop=({elements:xpElements,moon:xpMoon,stars:xpStars,bh:xpBH,scope:xpScope})[k](bench,S,()=>flow.check())||(()=>{});
  xpAskChips(o.querySelector(".xo-ask"),X.ask);xpSrcList(o.querySelector(".xo-src"),XP_SRCK[k]);
  const nx=o.querySelector(".xo-nx");XP_LIST.filter(q=>q.k!==k).forEach(q=>{const a=el("a","xp-nx-a");a.href="#exp-"+q.k;a.innerHTML=`<i aria-hidden="true">${xpIcon(q.k)}</i><span>${q.t}</span>`;nx.append(a);});
  xpCur={stop(){stop();world();flow.stop();}};
  flow.start();
  setTimeout(()=>{const b=o.querySelector(".xp-begin")||o.querySelector(".gm-x");if(b)b.focus({preventScroll:true});},80);}

/* ---------- المهمة: لوحة البداية، ثم لكل اكتشاف توقّع، ثم تجربة، ثم ختم ---------- */
function xpFlow(X,S,o){const body=o.querySelector(".xp-body"),scr=o.querySelector(".xp-scr"),ol=o.querySelector("#xp-disc"),dock=o.querySelector("#xp-dock"),hud=o.querySelector(".xp-hud");
  let live=-1,alive=true,pend=0;const key=i=>X.k+"."+i,cur=()=>X.disc.findIndex((_,i)=>!xpDone(X.k,i)),RM=XP_RM();
  const ro=new ResizeObserver(()=>o.style.setProperty("--dk",dock.offsetHeight+"px"));ro.observe(dock);
  function sync(){const c=cur();live=c>=0&&XP.p[key(c)]!=null?c:-1;drawHud();drawLog();drawDock();}
  function drawHud(){const n=xpCount(X.k),c=cur();hud.innerHTML=`<span class="xp-hfl" aria-hidden="true">${X.disc.map((_,i)=>`<i class="${xpDone(X.k,i)?"on":i===c?"cur":""}">${xpFlask()}</i>`).join("")}</span><span class="xp-hn"><b>${n}</b>/3</span>`;hud.setAttribute("aria-label","اكتشفت "+n+" من 3");}
  function verdict(i){const D=X.disc[i],p=XP.p[key(i)],ok=p===D.ok;return `<p class="xp-verd ${ok?"ok":"no"}">${p==null?"اكتشفته":ok?"توقعك كان صحيحًا":"توقعت «"+D.ch[p]+"»، والجواب «"+D.ch[D.ok]+"»"}</p>`;}
  function drawLog(){ol.replaceChildren();const c=cur();
    X.disc.forEach((D,i)=>{const done=xpDone(X.k,i),li=el("li","xp-d"+(done?" done":"")+(i===c?" cur":""));
      li.innerHTML=`<div class="xp-dhd"><i class="xp-dn" aria-hidden="true">${done?'<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>':i+1}</i><b></b></div>`;li.querySelector("b").textContent=D.q;
      if(done){const r=el("div","xp-res");r.innerHTML=verdict(i);const m=el("p","xp-meas");m.innerHTML=`<span>في دفترك</span>`;m.append(document.createTextNode(XP.m[key(i)]||""));r.append(m);
        const d=el("details","xp-old");d.append(el("summary",null,"اقرأ التفسير"),el("p",null,D.res));r.append(d);li.append(r);}
      else if(i===c){if(XP.p[key(i)]==null){const b=el("button","btn btn-accent xp-lg-go","توقّع وابدأ ←");b.type="button";b.onclick=()=>ask(i);li.append(b);}
        else{const p=el("p","xp-mine");p.innerHTML=`توقعك: <b></b>`;p.querySelector("b").textContent=D.ch[XP.p[key(i)]];li.append(p,el("p","xp-lock","الآن جرّب في المختبر: "+D.try));}}
      else li.append(el("p","xp-lock","يُفتح بعد الاكتشاف الذي قبله."));
      ol.append(li);});}
  function drawDock(){const c=cur();dock.replaceChildren();
    if(c<0){const nx=XP_LIST.find(q=>q.k!==X.k&&xpCount(q.k)<3);dock.className="xp-dock fin";
      dock.innerHTML=`<div class="xp-dk-tx"><span class="xp-dk-k">أكملت الاكتشافات الثلاثة</span><p>المختبر لك، جرّب فيه ما تشاء.</p></div>${nx?`<a class="btn btn-accent xp-dk-b" href="#exp-${nx.k}" aria-label="التجربة التالية: ${nx.t}">التجربة التالية ←</a>`:`<a class="btn btn-accent xp-dk-b" href="#exp-book">دفترك</a>`}`;return;}
    const D=X.disc[c],p=XP.p[key(c)];
    if(p==null){dock.className="xp-dock ask";dock.innerHTML=`<div class="xp-dk-tx"><span class="xp-dk-k">الاكتشاف ${c+1} من 3</span><p></p></div><button class="btn btn-accent xp-dk-b xp-dk-go" type="button">توقّع ←</button>`;
      dock.querySelector("p").textContent=D.q;dock.querySelector(".xp-dk-go").onclick=()=>ask(c);}
    else{dock.className="xp-dock try";dock.innerHTML=`<div class="xp-dk-tx"><span class="xp-dk-k"><i class="xp-dk-dot" aria-hidden="true"></i>الآن جرّب · الاكتشاف ${c+1} من 3</span><p class="xp-try"></p><small>توقعك: <b></b> · <button class="xp-chg" type="button">غيّر توقعك</button></small></div>`;
      dock.querySelector(".xp-try").textContent=D.try;dock.querySelector("b").textContent=D.ch[p];dock.querySelector(".xp-chg").onclick=()=>{delete XP.p[key(c)];xpSave();sync();ask(c);};}}
  /* لوحة البداية */
  function start(){const c=cur(),n=xpCount(X.k);
    const p=gmPanel(body,`<div class="xp-pn-art" aria-hidden="true">${xpCardArt(X.k)}</div><span class="gm-chip">${X.tag} · ${X.lvl} · ${X.min}</span><h2>${n===3?"<em>أهلًا بعودتك</em>":X.t}</h2><p>${n===3?"أكملت اكتشافات هذه التجربة الثلاثة. المختبر لك، جرّب فيه ما تشاء.":X.lede}</p>
      <ol class="xp-ms">${X.disc.map((D,i)=>`<li class="${xpDone(X.k,i)?"done":i===c?"cur":""}"><i aria-hidden="true">${xpDone(X.k,i)?"✓":i+1}</i><span></span></li>`).join("")}</ol>
      <div class="gm-btns"><button class="btn btn-accent xp-begin" type="button">${n===3?"ادخل المختبر":n?"كمّل الاكتشاف "+(c+1)+" من 3":"ابدأ الاكتشاف الأول"}</button></div>`,"xp-pn xp-pn-start");
    p.querySelectorAll(".xp-ms span").forEach((s,i)=>s.textContent=X.disc[i].q);
    p.querySelector(".xp-begin").onclick=()=>{gmSfx("ok",1);if(c>=0&&XP.p[key(c)]==null)ask(c);else close(p);};}
  function close(p){if(!p||!p.isConnected)return;p.classList.add("out");setTimeout(()=>p.remove(),RM?0:220);}
  /* لوحة التوقّع */
  function ask(i){const D=X.disc[i];
    const p=gmPanel(body,`<div class="xp-qart" aria-hidden="true">${xpIcon(X.k)}</div><span class="gm-chip">الاكتشاف ${i+1} من 3</span><h2></h2><p class="gm-small">توقّع أولًا. لا يهم إن أخطأت، فالتجربة ستخبرك.</p><div class="xp-chs"></div>
      <div class="gm-btns"><button class="btn xp-later" type="button">أتفرّج على المختبر أولًا</button></div>`,"xp-pn xp-pn-ask");
    p.querySelector("h2").textContent=D.q;const g=p.querySelector(".xp-chs");
    D.ch.forEach((t,j)=>{const b=el("button","xp-ch");b.type="button";b.innerHTML=`<i aria-hidden="true">${"أبج"[j]}</i><span></span>`;b.querySelector("span").textContent=t;
      b.onclick=()=>{XP.p[key(i)]=j;xpSave();gmSfx("tick");gmVib(8);b.classList.add("pick");close(p);sync();scr.scrollTo({top:0,behavior:RM?"auto":"smooth"});check();};g.append(b);});
    p.querySelector(".xp-later").onclick=()=>close(p);
    setTimeout(()=>{const b=g.querySelector(".xp-ch");if(b)b.focus({preventScroll:true});},60);}
  /* الاكتشاف: يُختم في الدفتر */
  function check(){if(live<0||!alive)return;const i=live,D=X.disc[i];if(!D.test(S))return;
    XP.d[X.k]=XP.d[X.k]||[0,0,0];XP.d[X.k][i]=1;XP.m[key(i)]=D.m(S);XP.t[key(i)]=Date.now();const ok=XP.p[key(i)]===D.ok;XP.rs=ok?(XP.rs||0)+1:0;xpSave();live=-1;sync();
    const show=()=>{if(alive)found(i,ok);};if(xpPtr){pend=1;addEventListener("pointerup",()=>setTimeout(()=>{pend=0;show();},260),{once:true});}else show();}
  function found(i,ok){const D=X.disc[i],last=cur()<0,p=gmPanel(body,`<div class="xp-stamp${ok?" ok":""}" aria-hidden="true">${xpSealSvg(ok,i)}</div><span class="gm-chip">اكتشاف ${i+1} من 3 · ${X.t}</span>
      <h2><em>اكتشاف!</em></h2>${verdict(i)}<p class="xp-res-t"></p><p class="xp-meas"><span>خُتم في دفترك</span></p><div class="gm-asks"></div>
      <div class="gm-btns"><button class="btn btn-accent xp-next" type="button">${last?"أنهِ التجربة":"الاكتشاف التالي ←"}</button><button class="btn xp-stay" type="button">أبقى في المختبر</button></div>`,"xp-pn xp-pn-found");
    p.querySelector(".xp-res-t").textContent=D.res;p.querySelector(".xp-meas").append(document.createTextNode(XP.m[key(i)]||""));
    const ab=gmAskBtn((XP_DK[X.k]||[])[i]);if(ab)p.querySelector(".gm-asks").append(ab);
    xpBurst(p.querySelector(".gm-pc"),ok);gmSfx(ok?"gold":"gate");gmVib(ok?[20,40,30]:25);
    p.querySelector(".xp-next").onclick=()=>{if(last)done();else{const c=cur();if(c>=0&&XP.p[key(c)]==null)ask(c);else close(p);}};
    p.querySelector(".xp-stay").onclick=()=>close(p);
    setTimeout(()=>{xpBadgeCheck();const b=p.querySelector(".xp-next");if(b)b.focus({preventScroll:true});},RM?0:500);}
  function done(){const nOk=X.disc.filter((D,i)=>XP.p[key(i)]===D.ok).length,rk=xpRank(),nx=XP_LIST.find(q=>q.k!==X.k&&xpCount(q.k)<3);
    const p=gmPanel(body,`<div class="xp-seals" aria-hidden="true">${X.disc.map((D,i)=>`<i style="--d:${i*.22+.15}s">${xpSealSvg(XP.p[key(i)]===D.ok,i)}</i>`).join("")}</div><span class="gm-chip">${X.t}</span><h2><em>أكملت التجربة!</em></h2>
      <p>اكتشفت الثلاثة، وأصبت في ${nOk} من 3 توقعات. وكلها مختومة في دفترك.</p><p class="gm-small">لقبك في المختبر: <b>${rk.name}</b>${rk.next?" · باقي "+(rk.next[0]-rk.s)+" على «"+rk.next[1]+"»":""}</p>
      <div class="gm-btns">${nx?`<a class="btn btn-accent" href="#exp-${nx.k}">التالية: ${nx.t}</a>`:`<a class="btn btn-accent" href="#exp-book">افتح دفترك</a>`}<button class="btn xp-shr" type="button">شارك إنجازك</button><button class="btn xp-free" type="button">استكشف بحرية</button></div>
      <a class="gm-back" href="#exp">رجوع إلى القاعة</a>`,"xp-pn xp-pn-done");
    xpBurst(p.querySelector(".gm-pc"),true,90);gmSfx("win");
    p.querySelector(".xp-shr").onclick=ev=>xpShare({title:X.t,n:xpCount(X.k),of:3,label:"اكتشافات في قاعة التجارب",k:X.k},ev.currentTarget);
    p.querySelector(".xp-free").onclick=()=>close(p);}
  return {start(){sync();start();},check,stop(){alive=false;ro.disconnect();if(pend)pend=0;}};}

/* قارورة صغيرة لعدّاد الاكتشافات */
function xpFlask(){return '<svg viewBox="0 0 24 24" width="18" height="18"><path d="M9.5 3v6.2L4.6 17.8A2.2 2.2 0 0 0 6.5 21h11a2.2 2.2 0 0 0 1.9-3.2L14.5 9.2V3" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/><path class="xp-fl-liq" d="M6.2 16h11.6l1.1 2.2a1 1 0 0 1-.9 1.4H6a1 1 0 0 1-.9-1.4z" fill="currentColor"/><path d="M8 3h8" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg>';}

/* شرر الاحتفال: جسيمات بألوان القاعة تنطلق من الختم */
function xpBurst(host,big,n){if(!host||XP_RM())return;const cv=el("canvas","xp-burst");cv.setAttribute("aria-hidden","true");host.append(cv);
  const d=Math.min(2,devicePixelRatio||1),b=host.getBoundingClientRect(),W=b.width,H=Math.min(b.height,420),x=cv.getContext("2d");cv.width=W*d;cv.height=H*d;x.scale(d,d);
  const R=gmRnd(Date.now()%1e5),C=big?["#ffd796","#ff9ad6","#7ee0ff","#c4abff","#fff"]:["#7ee0ff","#c4abff","#fff"],P=[...Array(n||(big?70:40))].map(()=>{const a=-Math.PI/2+(R()-.5)*2.6,v=3+R()*6;return {x:W/2,y:74,vx:Math.cos(a)*v,vy:Math.sin(a)*v,s:2+R()*3.5,c:C[Math.floor(R()*C.length)],r:R()*7,vr:(R()-.5)*.3,k:R()<.4};});
  const t0=performance.now();const f=t=>{const u=(t-t0)/1600;x.clearRect(0,0,W,H);if(u>1||!cv.isConnected){cv.remove();return;}
    for(const p of P){p.x+=p.vx;p.y+=p.vy;p.vy+=.16;p.vx*=.985;p.r+=p.vr;x.save();x.globalAlpha=1-u;x.translate(p.x,p.y);x.rotate(p.r);x.fillStyle=p.c;
      if(p.k){x.beginPath();for(let j=0;j<10;j++){const a=j*Math.PI/5,rr=j%2?p.s*.45:p.s*1.2;x[j?"lineTo":"moveTo"](Math.cos(a)*rr,Math.sin(a)*rr);}x.closePath();x.fill();}else x.fillRect(-p.s/2,-p.s/4,p.s,p.s/2);x.restore();}
    requestAnimationFrame(f);};requestAnimationFrame(f);}
