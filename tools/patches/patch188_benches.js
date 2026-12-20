/* ================= 3.14: المنصات الخمس، برسوم جديدة والحسابات نفسها ================= */
function xpCanvas(host,ratio,label){const w=el("div","xp-cvw");const cv=el("canvas","xp-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label",label);w.style.aspectRatio=ratio;w.append(cv);host.append(w);
  const x=cv.getContext("2d");const o={cv,x,W:0,H:0,fit(){const d=Math.min(2,devicePixelRatio||1),b=w.getBoundingClientRect();o.W=Math.max(1,b.width);o.H=Math.max(1,b.height);cv.width=Math.round(o.W*d);cv.height=Math.round(o.H*d);x.setTransform(d,0,0,d,0,0);}};o.fit();return o;}
function xpLoop(draw){let raf=0,on=true;const f=t=>{if(!on)return;draw(t);raf=requestAnimationFrame(f);};raf=requestAnimationFrame(f);return ()=>{on=false;cancelAnimationFrame(raf);};}
function xpRead(host,items){host.replaceChildren();items.forEach(([l,v,cls])=>{const d=el("div","xp-rd"+(cls?" "+cls:""));d.append(el("small",null,l),el("b",null,v));host.append(d);});}
function xpSeg(host,label,opts,cur,on){const g=el("div","xp-seg");g.setAttribute("role","group");g.setAttribute("aria-label",label);
  opts.forEach(([k,t])=>{const b=el("button",null,t);b.type="button";b.dataset.k=k;b.setAttribute("aria-pressed",k===cur);b.onclick=()=>{g.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b));gmSfx("tick");on(k);};g.append(b);});host.append(g);return g;}
function xpSlider(host,id,label,min,max,step,val,on,fmt){const w=el("div","xp-sl");const l=el("label",null,label);l.htmlFor=id;const o=el("output");o.htmlFor=id;
  const r=el("input");r.type="range";r.id=id;r.min=min;r.max=max;r.step=step;r.value=val;
  const paint=()=>r.style.setProperty("--p",((+r.value-min)/(max-min)*100).toFixed(1)+"%");
  r.oninput=()=>{on(+r.value);o.textContent=fmt(+r.value);r.setAttribute("aria-valuetext",fmt(+r.value));paint();};
  o.textContent=fmt(val);r.setAttribute("aria-valuetext",fmt(val));paint();const top=el("div","xp-slt");top.append(l,o);w.append(top,r);host.append(w);
  return {r,o,set(v){r.value=v;o.textContent=fmt(+r.value);r.setAttribute("aria-valuetext",fmt(+r.value));paint();}};}
/* لمعان دائري ناعم */
function xpGlow(x,cx,cy,r,c,a){const g=x.createRadialGradient(cx,cy,0,cx,cy,r);g.addColorStop(0,gmA2(c,a));g.addColorStop(1,gmA2(c,0));x.fillStyle=g;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();}
/* الأرض من الفضاء: محيطات، وقارات بسيطة ثابتة، وغلاف جوي، ونصف ليلي فيه أضواء المدن */
const XP_LAND=(()=>{const R=gmRnd(2026);return [...Array(14)].map(()=>[R()*2-1,R()*1.6-.8,.18+R()*.32,.1+R()*.22,R()*3]);})();
function xpEarth(x,cx,cy,r,sunA,t){x.save();xpGlow(x,cx,cy,r*1.35,"#7ec8ff",.28);
  x.beginPath();x.arc(cx,cy,r,0,7);x.clip();const g=x.createRadialGradient(cx-r*.3,cy-r*.3,r*.1,cx,cy,r);g.addColorStop(0,"#5fb4ff");g.addColorStop(.7,"#1f5fc4");g.addColorStop(1,"#0c2a6e");x.fillStyle=g;x.fillRect(cx-r,cy-r,2*r,2*r);
  const sp=(t||0)*.00002*(XP_RM()?0:1);for(const [a,b,w,h,rt] of XP_LAND){let px=((a+sp+1)%2)-1;x.fillStyle="rgba(90,170,110,.85)";x.beginPath();x.ellipse(cx+px*r,cy+b*r,w*r*.6,h*r,rt,0,7);x.fill();x.fillStyle="rgba(214,190,130,.5)";x.beginPath();x.ellipse(cx+px*r+w*r*.15,cy+b*r,w*r*.3,h*r*.5,rt,0,7);x.fill();}
  for(let i=0;i<4;i++){x.fillStyle="rgba(255,255,255,.35)";x.beginPath();x.ellipse(cx+Math.sin(i*2.1+sp*3)*r*.6,cy+(i-1.5)*r*.45,r*.5,r*.06,.2,0,7);x.fill();}
  /* الليل: الجهة البعيدة عن الشمس */
  const sa=sunA==null?0:sunA,nx=-Math.cos(sa),ny=Math.sin(sa),sh=x.createLinearGradient(cx-nx*r,cy-ny*r,cx+nx*r,cy+ny*r);sh.addColorStop(0,"rgba(3,2,18,0)");sh.addColorStop(.48,"rgba(3,2,18,.15)");sh.addColorStop(.56,"rgba(3,2,18,.82)");sh.addColorStop(1,"rgba(3,2,18,.92)");x.fillStyle=sh;x.fillRect(cx-r,cy-r,2*r,2*r);
  if(r>14){const R=gmRnd(9);for(let i=0;i<26;i++){const a=R()*7,d=Math.sqrt(R())*r*.9,px=cx+Math.cos(a)*d,py=cy+Math.sin(a)*d;if(((px-cx)*nx+(py-cy)*ny)/r>.15){x.fillStyle="rgba(255,214,120,.9)";x.fillRect(px,py,1.3,1.3);}}}
  x.restore();x.strokeStyle="rgba(150,210,255,.55)";x.lineWidth=1.2;x.beginPath();x.arc(cx,cy,r+.6,0,7);x.stroke();}

/* ================= التجربة 1: من أين جاءت ذرّاتك؟ ================= */
function xpElements(bench,S,tick){S.sel=null;let flt=null,focus=null,fT=0;XP.seen.orv=XP.seen.orv||{};
  bench.className="xp-bench xp-b-el";
  bench.innerHTML=`<div class="xp-stage xp-st-el">
      <div id="xp-eth"></div>
      <div class="xp-orf" role="group" aria-label="اعرض العناصر حسب مصدرها" id="xp-orf"></div>
      <div class="xp-ptab" id="xp-ptab" role="group" aria-label="الجدول الدوري لأصول العناصر"></div>
      <p class="xp-ptn">كل خانة ملونة بمصدر العنصر الأساسي على الأرض. الخانة ذات اللونين يتقاسمها مصدران بالتساوي تقريبًا.</p>
    </div>
    <div class="xp-elcard" id="xp-elcard" aria-live="polite"></div>`;
  const th=xpCanvas(bench.querySelector("#xp-eth"),"16/7","مسرح مصانع العناصر: كيف يصنع المصدر المختار عناصره");
  const tab=bench.querySelector("#xp-ptab"),card=bench.querySelector("#xp-elcard"),orf=bench.querySelector("#xp-orf");
  XP_EL.forEach(e=>{const [r,c]=e.p,b=el("button","xp-elc");b.type="button";b.dataset.s=e.s;b.dataset.o=e.o.join(" ");
    b.style.gridRow=r;b.style.gridColumn=c;b.style.setProperty("--a",XP_OR[e.o[0]][1]);b.style.setProperty("--b",XP_OR[e.o[1]||e.o[0]][1]);b.style.setProperty("--i",(r*18+c)%37);if(e.o[1])b.classList.add("two");
    b.innerHTML=`<span>${e.s}</span>`;b.setAttribute("aria-label",e.z+" "+e.n+" ("+e.s+"): "+e.o.map(o=>XP_OR[o][0]).join(" و"));
    b.onclick=()=>pick(e.s);tab.append(b);});
  [[6,"57–71"],[7,"89–103"]].forEach(([r,t])=>{const d=el("span","xp-elgap",t);d.style.gridRow=r;d.style.gridColumn=3;d.setAttribute("aria-hidden","true");tab.append(d);});
  const chips=[["all","الكل",null]].concat(XP_ORK.map(k=>[k,XP_OR[k][0],XP_OR[k][1]]),[["life","من حياتك","#fff"]]);
  chips.forEach(([k,t,c])=>{const b=el("button","xp-of");b.type="button";b.setAttribute("aria-pressed",k==="all");b.dataset.k=k;
    b.innerHTML=(c?`<i style="background:${c};color:${c}"></i>`:"")+`<span>${t}</span>`+(k!=="all"&&k!=="life"?`<small>${xpElCount(k)}</small>`:"");
    b.onclick=()=>{flt=k==="all"?null:k;orf.querySelectorAll(".xp-of").forEach(x=>x.setAttribute("aria-pressed",x===b));gmSfx("tick");
      tab.querySelectorAll(".xp-elc").forEach(x=>{const on=!flt||(flt==="life"?!!XP_LIFE[x.dataset.s]:x.dataset.o.split(" ").includes(flt));x.classList.toggle("dim",!on);});
      if(flt&&flt!=="life"){showOrigin(flt);see(flt);}else if(flt==="life")showLife();else{focus=null;card.innerHTML=hint;}};orf.append(b);});
  function see(k){focus=k;fT=performance.now();if(!XP.seen.orv[k]){XP.seen.orv[k]=1;xpSave();if(XP_ORK.every(q=>XP.seen.orv[q]))xpBadge("map");}}
  function showOrigin(k){const [n,c,d]=XP_OR[k],els=XP_EL.filter(e=>e.o.includes(k));
    card.innerHTML=`<div class="xp-ec-or" style="--c:${c}"><div class="xp-ec-art">${xpOrArt(k,84)}</div><div><small>مصدر</small><h3>${n}</h3><p>${d}</p>
      <p class="xp-ec-n">صنع ${els.length} ${els.length<=10?"عناصر":"عنصرًا"} في الجدول${els.some(e=>e.o.length>1)?"، بعضها مناصفة مع مصدر آخر":""}: ${els.slice(0,14).map(e=>e.n).join("، ")}${els.length>14?"، وغيرها":""}.</p></div></div>`;}
  function showLife(){card.innerHTML=`<div class="xp-ec-life"><h3>من حياتك</h3><ul>${Object.entries(XP_LIFE).map(([s,t])=>{const e=XP_EL.find(q=>q.s===s);return `<li><button type="button" data-s="${s}" style="--a:${XP_OR[e.o[0]][1]};--b:${XP_OR[e.o[1]||e.o[0]][1]}">${s}</button><span><b>${e.n}</b> ${t}</span></li>`;}).join("")}</ul></div>`;
    card.querySelectorAll("button[data-s]").forEach(b=>b.onclick=()=>pick(b.dataset.s));}
  function pick(s){const e=XP_EL.find(q=>q.s===s);S.sel=s;tab.querySelectorAll(".xp-elc").forEach(x=>x.classList.toggle("sel",x.dataset.s===s));gmSfx("ok",Math.min(7,e.o.length*2+1));see(e.o[0]);
    card.innerHTML=`<div class="xp-ec">
      <div class="xp-ec-tile ${e.o[1]?"two":""}" style="--a:${XP_OR[e.o[0]][1]};--b:${XP_OR[e.o[1]||e.o[0]][1]}"><small>${e.z}</small><b>${e.s}</b><span>${e.n}</span></div>
      <div class="xp-ec-tx"><small>${e.o.length>1?"يتقاسمه مصدران":"مصدره الأساسي"}</small><h3>${e.o.map(o=>XP_OR[o][0]).join(" + ")}</h3>${XP_LIFE[s]?`<p class="xp-ec-life1">تجده ${XP_LIFE[s]}.</p>`:""}</div></div>
      ${e.o.map(o=>`<div class="xp-ec-or" style="--c:${XP_OR[o][1]}"><div class="xp-ec-art">${xpOrArt(o,64)}</div><div><h4>${XP_OR[o][0]}</h4><p>${XP_OR[o][2]}</p></div></div>`).join("")}`;
    tick();}
  const hint=`<p class="xp-ec-hint">المس أي عنصر في الجدول، أو اختر مصدرًا من الأعلى، وشاهد المصنع الذي صنعه يعمل فوق الجدول.</p>`;card.innerHTML=hint;
  const bgs=gmStarfield(31,800,350,1500);
  function frame(t){const {x,W,H}=th;x.fillStyle="#06041a";x.fillRect(0,0,W,H);gmDrawStars(x,bgs.map(([a,b,c,d])=>[a*W/800,b*H/350,c,d]),t,XP_RM(),.7);
    const k=focus||XP_ORK[Math.floor(t/4200)%XP_ORK.length],u=XP_RM()?.62:((t-(focus?fT:0))%4200)/4200;xpOriginDraw(x,W,H,k,u,t);
    gmPill(x,(focus?"":"مصانع العناصر · ")+XP_OR[k][0],W/2,H-14,{fs:11,c:XP_OR[k][1]});}
  const stop=xpLoop(frame);const ro=new ResizeObserver(()=>th.fit());ro.observe(bench);return ()=>{stop();ro.disconnect();};}
/* مسرح المصادر الثمانية: رسوم متحركة بسيطة تشرح كيف يصنع كل مصدر عناصره (u من 0 إلى 1 دورة واحدة) */
function xpOriginDraw(x,W,H,k,u,t){const cx=W/2,cy=H*.44,M=Math.min(W,H),c=XP_OR[k][1],R=gmRnd(k.charCodeAt(0)*31+k.charCodeAt(1));x.save();x.globalCompositeOperation="lighter";
  if(k==="bb"){const r=M*(.06+.62*Math.pow(u,.7));const g=x.createRadialGradient(cx,cy,0,cx,cy,r);g.addColorStop(0,`rgba(255,255,255,${1-u*.6})`);g.addColorStop(.3,gmA2(u<.4?"#fff3c4":"#ffb36b",.6-u*.3));g.addColorStop(1,gmA2(c,0));x.fillStyle=g;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();
    x.globalCompositeOperation="source-over";x.font="800 11px Cairo,sans-serif";x.textAlign="center";for(let i=0;i<26;i++){const a=R()*7,v=.25+R()*.75,d=r*v*1.05;x.globalAlpha=Math.min(1,u*3)*(1-u*.5);x.fillStyle=i%4?"#e9e0ff":"#ffd796";x.fillText(i%4?"H":"He",cx+Math.cos(a)*d,cy+Math.sin(a)*d*.8);}x.globalAlpha=1;}
  else if(k==="lm"){const pr=M*.13*(1+.08*Math.sin(u*Math.PI*6));xpGlow(x,cx,cy,pr*1.8,"#ff7a3d",.5);
    for(let j=0;j<3;j++){const q=(u+j/3)%1,rr=pr+q*M*.55;x.strokeStyle=gmA2(j%2?"#4fe3c1":"#ff9ad6",.55*(1-q));x.lineWidth=3+6*(1-q);x.beginPath();x.ellipse(cx,cy,rr,rr*.8,.3,0,7);x.stroke();}
    x.fillStyle="#fff";x.beginPath();x.arc(cx,cy,2.6,0,7);x.fill();}
  else if(k==="hm"){if(u<.45){const r=M*(.1+.05*Math.sin(u*40)*u);xpGlow(x,cx,cy,r*2.2,"#7ec8ff",.5);xpGlow(x,cx,cy,r,"#e9f4ff",.95);}
    else{const q=(u-.45)/.55,rr=M*(.05+.75*Math.pow(q,.6));if(q<.15)xpGlow(x,cx,cy,M*.9,"#ffffff",(.15-q)*5);
      for(let i=0;i<70;i++){const a=R()*7,v=.6+R()*.45;x.strokeStyle=gmA2(i%3?"#7ec8ff":i%2?"#ff9a4d":"#ff6f91",(1-q)*.8);x.lineWidth=1.4;x.beginPath();x.moveTo(cx+Math.cos(a)*rr*v*.8,cy+Math.sin(a)*rr*v*.6);x.lineTo(cx+Math.cos(a)*rr*v,cy+Math.sin(a)*rr*v*.75);x.stroke();}
      x.strokeStyle=gmA2("#bfe4ff",(1-q)*.7);x.lineWidth=2.5;x.beginPath();x.ellipse(cx,cy,rr,rr*.75,0,0,7);x.stroke();x.fillStyle="#fff";x.beginPath();x.arc(cx,cy,2.2,0,7);x.fill();}}
  else if(k==="wd"){const ax=cx-M*.42,wx=cx+M*.32;xpGlow(x,ax,cy,M*.3,"#ff9a4d",.55);xpGlow(x,ax,cy,M*.17,"#ffd2a0",.9);
    x.strokeStyle=gmA2("#ffd2a0",.55);x.lineWidth=3;x.beginPath();x.moveTo(ax+M*.15,cy);x.quadraticCurveTo(cx,cy-M*.25,wx,cy-M*.02);x.stroke();
    x.strokeStyle=gmA2(c,.7);x.lineWidth=2.2;x.beginPath();x.ellipse(wx,cy,M*.12,M*.035,-.2,0,7);x.stroke();
    for(let i=0;i<7;i++){const q=((u*3+i/7)%1),bx=ax+M*.15+(wx-ax-M*.15)*q,by=cy-Math.sin(q*Math.PI)*M*.13;x.fillStyle=gmA2("#fff1d6",.9);x.beginPath();x.arc(bx,by,1.8,0,7);x.fill();}
    xpGlow(x,wx,cy,u>.82?M*(.1+(u-.82)*3):M*.05,u>.82?"#fff8d0":"#ffffff",u>.82?1-(u-.82)*3:.95);}
  else if(k==="ns"){const m=u<.7,q=Math.min(1,u/.7),rr=M*.3*Math.pow(1-q,.35)+1,a=q*q*40;
    for(let j=0;j<5;j++){const ph=(u*3+j/5)%1,wr=M*(.1+ph*.8);x.strokeStyle=gmA2(c,.35*(1-ph));x.lineWidth=2;x.beginPath();x.ellipse(cx,cy,wr,wr*.55,0,0,7);x.stroke();}
    if(m){[0,Math.PI].forEach(o=>{const px=cx+Math.cos(a+o)*rr,py=cy+Math.sin(a+o)*rr*.55;xpGlow(x,px,py,M*.09,"#bff6ff",.7);x.fillStyle="#fff";x.beginPath();x.arc(px,py,3.2,0,7);x.fill();});}
    else{const q2=(u-.7)/.3;xpGlow(x,cx,cy,M*(.15+q2*.6),"#ffb35a",.85*(1-q2*.6));xpGlow(x,cx,cy,M*(.06+q2*.3),"#ff4f6d",.6*(1-q2));x.globalCompositeOperation="source-over";gmPill(x,"ذهب، بلاتين، يورانيوم...",cx,cy-M*.33,{fs:10,c:"#ffd796"});}}
  else if(k==="cr"){const nx=cx-M*.1;for(let i=0;i<6;i++){const px=nx+Math.cos(i*1.05)*7,py=cy+Math.sin(i*1.05)*7;xpGlow(x,px,py,10,i%2?"#ff7ad9":"#9fd6ff",.7);}
    for(let j=0;j<4;j++){const q=(u*2+j/4)%1,sx=W*1.05-q*(W*1.05-nx),sy=cy-M*.5*(1-q)+j*6-9;x.strokeStyle=gmA2(c,.9);x.lineWidth=2;x.beginPath();x.moveTo(sx,sy);x.lineTo(sx+40,sy-18);x.stroke();
      if(q>.9){for(let f=0;f<5;f++){const fa=f*1.3+j,fd=(q-.9)*10*M*.4;x.fillStyle=gmA2("#fff",1-(q-.9)*10);x.beginPath();x.arc(nx-Math.cos(fa)*fd,cy+Math.sin(fa)*fd,2,0,7);x.fill();}}}}
  else if(k==="rd"){const jx=Math.sin(t*.05)*1.4;for(let i=0;i<9;i++){const a=i*.7,d=i?9+(i%3)*3:0;xpGlow(x,cx+Math.cos(a)*d+jx,cy+Math.sin(a)*d,11,i%2?"#ff6f91":c,.6);}
    const q=u;const ax=cx+q*M*.7,ay=cy-q*M*.25;for(let i=0;i<4;i++){xpGlow(x,ax+(i%2)*6,ay+(i>>1)*6,8,i%2?"#ff6f91":"#8cff7a",.8*(1-q));}
    x.strokeStyle=gmA2("#9fd6ff",.8*(1-q));x.lineWidth=2;x.beginPath();for(let s=0;s<=40;s++){const px=cx-s*q*M*.018,py=cy+s*q*M*.006+Math.sin(s*1.3)*4;s?x.lineTo(px,py):x.moveTo(px,py);}x.stroke();}
  else if(k==="hu"){x.strokeStyle=gmA2(c,.55);x.lineWidth=6;x.beginPath();x.ellipse(cx,cy,M*.48,M*.22,0,0,7);x.stroke();x.strokeStyle=gmA2("#cfd6ff",.25);x.lineWidth=14;x.stroke();
    for(let j=0;j<2;j++){const a=(j?-1:1)*u*Math.PI*8+j*Math.PI;for(let s=0;s<10;s++){const b=a-(j?-1:1)*s*.06;xpGlow(x,cx+Math.cos(b)*M*.48,cy+Math.sin(b)*M*.22,7-s*.5,j?"#7ee0ff":"#ff9ad6",.8-s*.07);}}
    if(u%.25<.05)xpGlow(x,cx+M*.48,cy,M*.12,"#fff",.9);}
  x.restore();}

/* ================= التجربة 2: أطوار القمر ================= */
function xpMoon(bench,S,tick){S.e=40;S.month=0;let mode="top",play=0,mStart=0,mDay=0,eShow=40;
  bench.className="xp-bench xp-b-moon";
  bench.innerHTML=`<div class="xp-stage xp-st-moon"><div id="xp-mtop"></div><div class="xp-mrow"><div id="xp-msky"></div><div class="xp-msky"><small>من الرياض تراه هكذا</small><b id="xp-mph"></b><p class="xp-say" id="xp-msay" aria-live="polite"></p></div></div></div>
    <div class="xp-ctl" id="xp-mctl"></div><div class="xp-reads" id="xp-mrd"></div>`;
  const top=xpCanvas(bench.querySelector("#xp-mtop"),"1/.9","الأرض والقمر من فوق، والشمس على اليمين"),sky=xpCanvas(bench.querySelector("#xp-msky"),"1/1","القمر كما يُرى من الأرض فوق الأفق"),ctl=bench.querySelector("#xp-mctl"),rd=bench.querySelector("#xp-mrd"),say=bench.querySelector("#xp-msay"),phB=bench.querySelector("#xp-mph");
  const R=gmRnd(42),maria=[...Array(9)].map(()=>[R()*1.2-.6,R()*1.2-.6,.12+R()*.22,R()]),bg=gmStarfield(9,600,600,2600),skyS=gmStarfield(19,300,300,900);
  const sl=xpSlider(ctl,"xp-mday","يوم الشهر القمري",0,29.5,.1,+(S.e/360*XP_SYN).toFixed(1),v=>{stopPlay();setE(v/XP_SYN*360);},v=>xpFmt(v,1));
  const bt=el("div","xp-btns");const pb=el("button","btn","شغّل شهرًا ▶");pb.type="button";const wb=el("button","btn btn-accent","لماذا 29.5 يومًا؟");wb.type="button";bt.append(pb,wb);ctl.append(bt);
  pb.onclick=()=>{if(mode!=="top")back();if(play){stopPlay();return;}play=performance.now();pb.textContent="أوقف ⏸";};
  wb.onclick=()=>{if(mode==="month"){back();return;}stopPlay();mode="month";mStart=performance.now();mDay=0;wb.textContent="ارجع للمنظر الأول";top.cv.setAttribute("aria-label","الأرض تدور حول الشمس والقمر حولها خلال شهر");gmSfx("launch");};
  function back(){mode="top";upd();wb.textContent="لماذا 29.5 يومًا؟";top.cv.setAttribute("aria-label","الأرض والقمر من فوق، والشمس على اليمين");}
  function stopPlay(){play=0;pb.textContent="شغّل شهرًا ▶";}
  let lastPh="";function setE(e){S.e=((e%360)+360)%360;sl.set(+(S.e/360*XP_SYN).toFixed(1));upd();tick();}
  function upd(){const ph=xpPhase(S.e),lit=Math.round(xpLit(S.e)*100);phB.textContent=ph[0];if(ph[0]!==lastPh){if(lastPh)gmSfx("tick");lastPh=ph[0];}
    xpRead(rd,[["الطور",ph[0]],["الجزء المضاء",lit+"%"],["يوم الشهر",xpFmt(S.e/360*XP_SYN,1)],["متى يطلع؟",ph[2].split("،")[0].replace(/^يطلع /,"")]]);
    if(mode==="top")say.textContent=ph[2];}
  let drag=false;const ang=ev=>{const b=top.cv.getBoundingClientRect(),dx=ev.clientX-b.left-top.W/2,dy=ev.clientY-b.top-top.H/2;return Math.atan2(-dy,dx)*180/Math.PI;};
  top.cv.addEventListener("pointerdown",ev=>{if(mode!=="top")return;drag=true;stopPlay();top.cv.setPointerCapture(ev.pointerId);setE(ang(ev));});
  top.cv.addEventListener("pointermove",ev=>{if(drag)setE(ang(ev));});
  const up=()=>{drag=false;};top.cv.addEventListener("pointerup",up);top.cv.addEventListener("pointercancel",up);
  top.cv.tabIndex=0;top.cv.addEventListener("keydown",ev=>{if(mode!=="top")return;const d={ArrowLeft:3,ArrowUp:3,ArrowRight:-3,ArrowDown:-3}[ev.key];if(d){ev.preventDefault();stopPlay();setE(S.e+d);}});
  function moonDisc(x,cx,cy,r,e,dim){x.save();x.beginPath();x.arc(cx,cy,r,0,7);x.fillStyle=dim?"#1d1a33":"#24203d";x.fill();x.clip();
    x.fillStyle="rgba(140,150,190,.14)";x.fillRect(cx-r,cy-r,2*r,2*r); /* ضوء الأرض الخافت على الجزء المظلم */
    e=((e%360)+360)%360;const k=Math.cos(e*Math.PI/180),right=e<180;if(Math.abs(e)<.6||Math.abs(e-360)<.6){x.restore();return;}
    x.beginPath();if(right)x.arc(cx,cy,r,-Math.PI/2,Math.PI/2,false);else x.arc(cx,cy,r,Math.PI/2,Math.PI*1.5,false);
    if(right)x.ellipse(cx,cy,r*Math.abs(k)+.01,r,0,Math.PI/2,-Math.PI/2,k>0);else x.ellipse(cx,cy,r*Math.abs(k)+.01,r,0,-Math.PI/2,Math.PI/2,k>0);x.closePath();
    const g=x.createRadialGradient(cx-r*.3,cy-r*.3,r*.1,cx,cy,r);g.addColorStop(0,"#fffbea");g.addColorStop(1,"#d8cfb2");x.fillStyle=g;x.fill();
    x.clip();for(const [mx,my,mr,s] of maria){x.fillStyle=`rgba(120,112,98,${.25+s*.2})`;x.beginPath();x.ellipse(cx+mx*r,cy+my*r,mr*r,mr*r*.8,s*3,0,7);x.fill();}
    for(let i=0;i<18;i++){const a=i*2.4,d=r*((i*37%10)/11),cr=r*(.03+(i%4)*.015);x.strokeStyle="rgba(255,255,255,.35)";x.lineWidth=.8;x.beginPath();x.arc(cx+Math.cos(a)*d,cy+Math.sin(a)*d,cr,Math.PI,Math.PI*1.9);x.stroke();}
    x.restore();}
  function drawTop(t){const {x,W,H}=top;x.fillStyle="#05031a";x.fillRect(0,0,W,H);gmDrawStars(x,bg.map(([a,b,c,d])=>[a*W/600,b*H/600,c,d]),t,XP_RM(),.8);
    const cx=W/2,cy=H/2,Ro=Math.min(W,H)*.31,er=H*.075;
    const sg=x.createLinearGradient(W,0,W*.5,0);sg.addColorStop(0,"rgba(255,214,120,.34)");sg.addColorStop(1,"rgba(255,214,120,0)");x.fillStyle=sg;x.fillRect(W*.5,0,W*.5,H);
    /* أشعة الشمس تتدفق نحو اليسار */
    x.strokeStyle="rgba(255,215,150,.2)";x.lineWidth=1.2;x.setLineDash([10,8]);x.lineDashOffset=XP_RM()?0:t*.03;for(let i=-4;i<=4;i++){const y=cy+i*H*.1;x.beginPath();x.moveTo(W,y);x.lineTo(W*.06,y);x.stroke();}x.setLineDash([]);x.lineDashOffset=0;
    gmPill(x,"ضوء الشمس ←",W-48,16,{fs:11,c:"#ffd796"});
    x.setLineDash([3,6]);x.strokeStyle="rgba(196,171,255,.4)";x.beginPath();x.arc(cx,cy,Ro,0,7);x.stroke();x.setLineDash([]);
    /* أطوار المدار الثمانية كما تُرى من الأرض (رسم توضيحي) */
    for(let i=0;i<8;i++){const d=i*45,b=d*Math.PI/180,lx=cx+(Ro+H*.095)*Math.cos(b),ly=cy-(Ro+H*.095)*Math.sin(b);x.globalAlpha=Math.abs(((S.e-d+540)%360)-180)<22.5?1:.42;moonDisc(x,lx,ly,H*.024,d,1);x.globalAlpha=1;}
    xpEarth(x,cx,cy,er,0,t);
    const a=S.e*Math.PI/180,mx=cx+Ro*Math.cos(a),my=cy-Ro*Math.sin(a),mr=H*.045;
    x.strokeStyle="rgba(126,224,255,.5)";x.lineWidth=1.4;x.setLineDash([4,4]);x.beginPath();x.moveTo(cx+er*Math.cos(a),cy-er*Math.sin(a));x.lineTo(mx-mr*Math.cos(a),my+mr*Math.sin(a));x.stroke();x.setLineDash([]);
    xpGlow(x,mx,my,mr*2.2,"#fff3d0",.12);x.beginPath();x.arc(mx,my,mr,0,7);x.fillStyle="#2a2640";x.fill();x.beginPath();x.arc(mx,my,mr,-Math.PI/2,Math.PI/2);x.fillStyle="#f1ead2";x.fill();
    x.strokeStyle=drag?"#ffd796":"rgba(255,215,150,.6)";x.lineWidth=2;x.beginPath();x.arc(mx,my,mr+5+(drag?2:Math.sin(t*.005)*1.2*(XP_RM()?0:1)),0,7);x.stroke();
    if(!XP.seen.moonDrag&&!drag){x.fillStyle="rgba(255,215,150,.95)";x.font="700 11px Cairo,sans-serif";x.textAlign="center";x.fillText("اسحبني",mx,my-mr-11);}
    [[0,"محاق"],[90,"تربيع أول"],[180,"بدر"],[270,"تربيع أخير"]].forEach(([d,n])=>{const b=d*Math.PI/180,lx=cx+(Ro-H*.085)*Math.cos(b),ly=cy-(Ro-H*.085)*Math.sin(b);x.fillStyle="rgba(244,241,255,.6)";x.font="600 10px Cairo,sans-serif";x.textAlign="center";x.fillText(n,lx,ly+3);});}
  function drawMonth(t){const {x,W,H}=top;x.fillStyle="#05031a";x.fillRect(0,0,W,H);gmDrawStars(x,bg.map(([a,b,c,d])=>[a*W/600,b*H/600,c,d]),t,XP_RM(),.55);
    const dur=XP_RM()?3500:13000;mDay=Math.min(XP_SYN,(t-mStart)/dur*XP_SYN);
    const Sx=-1.1*W,Sy=H*.5,RE=1.75*W,dth=2*Math.PI*XP_SYN/365.25,th0=dth/2,th=th0-mDay/XP_SYN*dth,P=a=>[Sx+RE*Math.cos(a),Sy+RE*Math.sin(a)];
    const sg=x.createRadialGradient(0,Sy,0,0,Sy,W*.55);sg.addColorStop(0,"rgba(255,214,120,.45)");sg.addColorStop(1,"rgba(255,214,120,0)");x.fillStyle=sg;x.fillRect(0,0,W*.6,H);
    gmPill(x,"← الشمس",40,16,{fs:11,c:"#ffd796"});
    x.setLineDash([3,6]);x.strokeStyle="rgba(196,171,255,.4)";x.lineWidth=1.2;x.beginPath();x.arc(Sx,Sy,RE,-dth/2-.04,dth/2+.04);x.stroke();x.setLineDash([]);
    for(let d=0;d<mDay;d+=1.5){const [a,b]=P(th0-d/XP_SYN*dth);x.fillStyle="rgba(159,214,255,.35)";x.beginPath();x.arc(a,b,1.6,0,7);x.fill();}
    const [ex0,ey0]=P(th0),[ex,ey]=P(th),rm=W*.17,sunDir0=Math.atan2(Sy-ey0,Sx-ex0),sunDir=Math.atan2(Sy-ey,Sx-ex),psi=sunDir0-mDay*2*Math.PI/XP_SID;
    const ray=(a,c,lb)=>{x.strokeStyle=c;x.lineWidth=1.6;x.setLineDash([4,4]);x.beginPath();x.moveTo(ex,ey);x.lineTo(ex+Math.cos(a)*rm*1.4,ey+Math.sin(a)*rm*1.4);x.stroke();x.setLineDash([]);
      x.save();x.fillStyle=c;x.font="700 10px Cairo,sans-serif";x.textAlign="center";x.fillText(lb,ex+Math.cos(a)*rm*1.4,ey+Math.sin(a)*rm*1.4+(a===sunDir0?-7:13));x.restore();};
    x.strokeStyle="rgba(196,171,255,.35)";x.lineWidth=1;x.beginPath();x.arc(ex,ey,rm,0,7);x.stroke();
    ray(sunDir0,"rgba(159,230,255,.9)","نجم بعيد");ray(sunDir,"rgba(255,214,120,.95)","الشمس");
    xpEarth(x,ex,ey,W*.045,-sunDir,t);
    const mx=ex+rm*Math.cos(psi),my=ey+rm*Math.sin(psi),mr=W*.03;x.beginPath();x.arc(mx,my,mr,0,7);x.fillStyle="#2a2640";x.fill();
    x.beginPath();x.arc(mx,my,mr,sunDir-Math.PI/2,sunDir+Math.PI/2);x.fillStyle="#f1ead2";x.fill();
    eShow=((sunDir-psi)*180/Math.PI%360+360)%360;
    const bx=W*.12,bw=W*.76,by=H-30;x.fillStyle="rgba(255,255,255,.12)";x.fillRect(bx,by,bw,5);
    const k27=bw*(1-XP_SID/XP_SYN);x.fillStyle="rgba(159,230,255,.9)";x.fillRect(bx+k27-1,by-4,2,13);
    x.fillStyle="#ffd796";x.fillRect(bx+bw*(1-mDay/XP_SYN),by,bw*mDay/XP_SYN,5);
    x.fillStyle="#fff";x.font="800 14px Cairo,sans-serif";x.textAlign="center";x.fillText("اليوم "+xpFmt(mDay,1),W/2,by-10);
    x.font="600 9.5px Cairo,sans-serif";x.fillStyle="rgba(159,230,255,.9)";x.textAlign="left";x.fillText("27.3",bx+k27+4,by+19);x.fillStyle="rgba(255,215,150,.9)";x.textAlign="right";x.fillText("29.5",bx-5,by+6);
    const msg=mDay<XP_SID-.15?"القمر يدور حول الأرض، والأرض تتحرك حول الشمس في الوقت نفسه. راقب الخطين: اتجاه نجم بعيد ثابت، واتجاه الشمس يتغير.":mDay<XP_SYN-.05?"اليوم 27.3: عاد القمر إلى اتجاه النجم البعيد نفسه، لكنه لم يصل بعد بين الأرض والشمس. يحتاج يومين تقريبًا.":"اليوم 29.5: صار القمر بين الأرض والشمس من جديد. هذا محاق جديد، وبداية شهر قمري جديد.";
    if(say.textContent!==msg)say.textContent=msg;
    if(mDay>=XP_SYN&&!S.month){S.month=1;tick();}}
  /* سماء الرياض: لون السماء من وقت ظهور القمر في طوره (الهلال قرب الشفق، والبدر في عمق الليل)، وكثبان ونخل على الأفق */
  function drawSky(t,e){const {x,W,H}=sky;e=((e%360)+360)%360;const nearSun=Math.min(e,360-e),tw=Math.max(0,1-nearSun/75);
    const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,tw>.05?`rgb(${Math.round(12+30*tw)},${Math.round(14+20*tw)},${Math.round(48+40*tw)})`:"#060a24");g.addColorStop(.62,tw>.05?`rgb(${Math.round(60+130*tw)},${Math.round(40+50*tw)},${Math.round(90-20*tw)})`:"#141a48");g.addColorStop(.8,tw>.05?`rgb(${Math.round(120+130*tw)},${Math.round(70+80*tw)},${Math.round(60)})`:"#1c2358");
    x.fillStyle=g;x.fillRect(0,0,W,H);x.globalAlpha=1-tw*.8;gmDrawStars(x,skyS.map(([a,b,c,d])=>[a*W/300,b*H*.75/300,c,d]),t,XP_RM(),.9);x.globalAlpha=1;
    const mr=W*.24,mx=e<180?W*.4:W*.6,my=H*(.32+.18*tw);xpGlow(x,mx,my,mr*2,"#fff6dc",.1+.15*xpLit(e));moonDisc(x,mx,my,mr,e);
    /* الأفق */
    x.fillStyle="#0a0718";x.beginPath();x.moveTo(0,H);x.lineTo(0,H*.8);for(let i=0;i<=20;i++){const px=W*i/20;x.lineTo(px,H*(.8-.04*Math.sin(i*.9)-.02*Math.sin(i*2.3)));}x.lineTo(W,H);x.closePath();x.fill();
    const palm=(px,s)=>{x.strokeStyle="#0a0718";x.lineWidth=2.2*s;x.beginPath();x.moveTo(px,H*.82);x.quadraticCurveTo(px+3*s,H*.72,px+1*s,H*.64);x.stroke();x.lineWidth=1.6*s;for(let j=0;j<6;j++){const a=-2.6+j*.42;x.beginPath();x.moveTo(px+s,H*.64);x.quadraticCurveTo(px+s+Math.cos(a)*9*s,H*.64+Math.sin(a)*6*s-4*s,px+s+Math.cos(a)*15*s,H*.64+Math.sin(a)*9*s+3*s);x.stroke();}};
    palm(W*.18,1);palm(W*.27,.75);palm(W*.84,.9);
    x.fillStyle="rgba(255,214,120,.8)";for(let i=0;i<9;i++)x.fillRect(W*(.42+i*.035),H*(.86+((i*7)%3)*.012),1.4,1.4);}
  function frame(t){if(play&&mode==="top"){S.e=(S.e+(XP_RM()?2.2:.9))%360;sl.set(+(S.e/360*XP_SYN).toFixed(1));upd();tick();}
    if(mode==="top")drawTop(t);else drawMonth(t);drawSky(t,mode==="top"?S.e:eShow);
    if(mode!=="top"){const p=xpPhase(eShow)[0];if(phB.textContent!==p)phB.textContent=p;}}
  const stop=xpLoop(frame);const ro=new ResizeObserver(()=>{top.fit();sky.fit();});ro.observe(bench);
  top.cv.addEventListener("pointerdown",()=>{if(!XP.seen.moonDrag){XP.seen.moonDrag=1;xpSave();}},{once:true});
  upd();return ()=>{stop();ro.disconnect();};}

/* ================= التجربة 3: مختبر النجوم ================= */
function xpStars(bench,S,tick){S.T=XP_SUN_T;S.R=1;
  bench.className="xp-bench xp-b-stars";
  bench.innerHTML=`<div class="xp-stage xp-st-stars"><div id="xp-sstar"></div><div id="xp-sspec"></div><div id="xp-shr"></div></div><div class="xp-ctl" id="xp-sctl"></div><div class="xp-reads" id="xp-srd"></div>`;
  const sc=xpCanvas(bench.querySelector("#xp-sstar"),"16/10","نجمك بجانب الشمس بالحجم النسبي"),sp=xpCanvas(bench.querySelector("#xp-sspec"),"16/7","طيف ضوء النجم وذروته"),hr=xpCanvas(bench.querySelector("#xp-shr"),"16/10","مخطط هرتزشبرونغ-رسل: موقع نجمك بين النجوم"),ctl=bench.querySelector("#xp-sctl"),rd=bench.querySelector("#xp-srd");
  const lT=v=>Math.round(Math.exp(Math.log(2500)+v/1000*(Math.log(40000)-Math.log(2500)))),iT=T=>1000*(Math.log(T)-Math.log(2500))/(Math.log(40000)-Math.log(2500));
  const lR=v=>+Math.exp(Math.log(.1)+v/1000*(Math.log(1000)-Math.log(.1))).toPrecision(3),iR=R=>1000*(Math.log(R)-Math.log(.1))/(Math.log(1000)-Math.log(.1));
  const sT=xpSlider(ctl,"xp-st","حرارة السطح",0,1000,1,iT(S.T),v=>{S.T=lT(v);upd();},v=>xpFmt(lT(v))+" كلفن");sT.r.classList.add("xp-rT");
  const sR=xpSlider(ctl,"xp-sr","نصف القطر (الشمس = 1)",0,1000,1,iR(S.R),v=>{S.R=lR(v);upd();},v=>xpFmt(lR(v),lR(v)<10?2:0));
  const pr=el("div","xp-btns xp-pre");[["الشمس",XP_SUN_T,1],["ضعف حرارة الشمس",XP_SUN_T*2,1],["قزم أحمر",3200,.3],["عملاق أحمر",3900,90]].forEach(([n,T,R])=>{const b=el("button","btn",n);b.type="button";b.onclick=()=>{S.T=T;S.R=R;sT.set(iT(T));sR.set(iR(R));gmSfx("tick");upd();};pr.append(b);});
  ctl.append(pr,el("p","xp-note","القزم الأحمر والعملاق الأحمر هنا نماذج تقريبية للتجربة، لا نجوم بعينها."));
  const bg=gmStarfield(5,800,500,2200);
  /* حبيبات سطح النجم: نسيج ثابت يُلوَّن بلون النجم */
  const gran=document.createElement("canvas");gran.width=gran.height=256;{const g=gran.getContext("2d"),R=gmRnd(77);g.fillStyle="#fff";g.fillRect(0,0,256,256);for(let i=0;i<900;i++){const px=R()*256,py=R()*256,r=3+R()*7;const gg=g.createRadialGradient(px,py,0,px,py,r);gg.addColorStop(0,"rgba(255,255,255,0)");gg.addColorStop(.75,"rgba(0,0,0,0)");gg.addColorStop(1,"rgba(0,0,0,.28)");g.fillStyle=gg;g.beginPath();g.arc(px,py,r,0,7);g.fill();}}
  function upd(){const L=xpLum(S.R,S.T),pk=xpWien(S.T);sT.r.style.setProperty("--sc","rgb("+xpBB(S.T)+")");
    xpRead(rd,[["اللون",xpColorName(S.T)],["ذروة الضوء ("+xpBand(pk)+")",xpFmt(pk)+" نانومتر"],["السطوع مقارنة بالشمس",(L<.01?L.toExponential(1):xpFmt(L,L<10?2:0))+" ضعف","big"]]);tick();}
  function drawStar(x,cx,cy,r,c,L,t){const halo=r*(1.6+Math.min(2.2,Math.log10(1+L)*.45));
    const g=x.createRadialGradient(cx,cy,r*.6,cx,cy,halo);g.addColorStop(0,`rgba(${c},.55)`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;x.beginPath();x.arc(cx,cy,halo,0,7);x.fill();
    /* شعاعات الضوء */
    if(!XP_RM()&&r>6){x.save();x.translate(cx,cy);x.rotate(t*.00005);x.globalCompositeOperation="lighter";for(let i=0;i<4;i++){x.rotate(Math.PI/4);const lg=x.createLinearGradient(-halo*1.3,0,halo*1.3,0);lg.addColorStop(0,`rgba(${c},0)`);lg.addColorStop(.5,`rgba(${c},.18)`);lg.addColorStop(1,`rgba(${c},0)`);x.fillStyle=lg;x.fillRect(-halo*1.3,-1,halo*2.6,2);}x.restore();}
    const b=x.createRadialGradient(cx-r*.2,cy-r*.2,r*.05,cx,cy,r);b.addColorStop(0,"#fff");b.addColorStop(.4,`rgb(${c})`);b.addColorStop(.92,`rgb(${c.map(v=>Math.round(v*.7))})`);b.addColorStop(1,`rgb(${c.map(v=>Math.round(v*.45))})`);x.fillStyle=b;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();
    if(r>10){x.save();x.beginPath();x.arc(cx,cy,r,0,7);x.clip();x.globalCompositeOperation="multiply";x.globalAlpha=.55;x.translate(cx,cy);x.rotate(t*.00003*(XP_RM()?0:1));x.drawImage(gran,-r*1.2,-r*1.2,r*2.4,r*2.4);x.restore();}}
  function frame(t){
    {const {x,W,H}=sc;x.fillStyle="#04030f";x.fillRect(0,0,W,H);gmDrawStars(x,bg.map(([a,b,c,d])=>[a*W/800,b*H/500,c,d]),t,XP_RM(),.6);
     const c=xpBB(S.T),base=Math.min(W,H)*.13,r=Math.max(2.5,Math.min(H*.43,base*Math.pow(S.R,.42))),cx=W*.6,cy=H*.5,L=xpLum(S.R,S.T);drawStar(x,cx,cy,r,c,L,t);
     const rs=Math.max(2.5,Math.min(H*.43,base)),sx=W*.18,sy=H*.5;x.setLineDash([3,4]);x.strokeStyle="rgba(255,215,150,.75)";x.lineWidth=1.4;x.beginPath();x.arc(sx,sy,rs,0,7);x.stroke();x.setLineDash([]);
     const sc2=xpBB(XP_SUN_T);x.fillStyle=`rgba(${sc2},.16)`;x.beginPath();x.arc(sx,sy,rs,0,7);x.fill();
     gmPill(x,"الشمس",sx,Math.min(H-12,sy+rs+16),{fs:11,c:"#ffd796"});gmPill(x,"نجمك",cx,Math.min(H-12,cy+Math.min(r,H*.4)+16),{fs:11,c:"#fff"});
     if(S.R>2.3){x.fillStyle="rgba(255,255,255,.6)";x.font="600 10px Cairo,sans-serif";x.textAlign="center";x.fillText("الحجم بمقياس مضغوط ليتسع",cx,14);}}
    {const {x,W,H}=sp;x.fillStyle="#07051a";x.fillRect(0,0,W,H);
     const pad=10,lo=100,hi=2500,X=nm=>W-pad-(nm-lo)/(hi-lo)*(W-2*pad),Y0=H-22,top=12;
     for(let nm=380;nm<=750;nm+=2){const [r,g,b]=xpWl(nm);x.fillStyle=`rgba(${r},${g},${b},.16)`;x.fillRect(X(nm+2),top,X(nm)-X(nm+2)+.6,Y0-top);}
     const sun=[],cur=[];let ms=0,mc=0;for(let nm=lo;nm<=hi;nm+=8){const a=xpPlanck(nm,XP_SUN_T),b=xpPlanck(nm,S.T);sun.push([nm,a]);cur.push([nm,b]);ms=Math.max(ms,a);mc=Math.max(mc,b);}
     const path=(arr,m)=>{x.beginPath();arr.forEach(([nm,v],i)=>{const px=X(nm),py=Y0-(v/m)*(Y0-top-6);i?x.lineTo(px,py):x.moveTo(px,py);});};
     const c=xpBB(S.T);path(cur,mc);x.lineTo(X(hi),Y0);x.lineTo(X(lo),Y0);x.closePath();x.save();x.clip();
     /* تحت المنحنى: ألوان الضوء المرئي الحقيقية، ولون النجم خارجها */
     x.fillStyle=`rgba(${c},.22)`;x.fillRect(0,0,W,H);for(let nm=380;nm<=750;nm+=2){const [r,g,b]=xpWl(nm);x.fillStyle=`rgba(${r},${g},${b},.85)`;x.fillRect(X(nm+2),top,X(nm)-X(nm+2)+.6,Y0-top);}x.restore();
     path(cur,mc);x.strokeStyle=`rgb(${c})`;x.lineWidth=2.4;x.stroke();path(sun,ms);x.setLineDash([4,4]);x.strokeStyle="rgba(255,215,150,.75)";x.lineWidth=1.3;x.stroke();x.setLineDash([]);
     const pk=xpWien(S.T);if(pk>=lo&&pk<=hi){x.strokeStyle="#fff";x.lineWidth=1;x.beginPath();x.moveTo(X(pk),top);x.lineTo(X(pk),Y0);x.stroke();gmPill(x,"الذروة",X(pk),top+10,{fs:10});}
     else gmPill(x,pk<lo?"الذروة أبعد يمينًا، في فوق البنفسجي ←":"→ الذروة أبعد يسارًا، في تحت الحمراء",W/2,top+10,{fs:10});
     x.fillStyle="rgba(244,241,255,.62)";x.font="600 10px Cairo,sans-serif";
     x.textAlign="right";x.fillText("فوق البنفسجي",W-pad,H-7);x.textAlign="center";x.save();x.fillStyle="rgba(255,255,255,.9)";x.fillText("المرئي",X(565),Y0-6);x.restore();x.textAlign="left";x.fillText("تحت الحمراء ← طول الموجة",pad,H-7);
     x.fillStyle="rgba(255,215,150,.85)";x.fillText("- - - منحنى الشمس",pad,top+30);}
    xpHR(hr,S.T,S.R,t);}
  const stop=xpLoop(frame);const ro=new ResizeObserver(()=>{sc.fit();sp.fit();hr.fit();});ro.observe(bench);upd();return ()=>{stop();ro.disconnect();};}
/* مخطط هرتزشبرونغ-رسل: الأسخن يسارًا كما يرسمه الفلكيون. خطوط نصف القطر الثابت محسوبة من L = R²T⁴، وشريط التسلسل الرئيسي تقريبي للتوضيح */
const XP_MS=[[2600,.0008],[3200,.008],[3900,.07],[4600,.25],[5772,1],[7200,5],[9500,30],[15000,600],[25000,1.5e4],[38000,2.5e5]];
function xpHR(cv,T,R,t){const {x,W,H}=cv;x.fillStyle="#070519";x.fillRect(0,0,W,H);
  const pl=30,pr=12,pt=14,pb=24,lT0=Math.log10(40000),lT1=Math.log10(2500),lL0=-4,lL1=6,X=T=>pl+(lT0-Math.log10(T))/(lT0-lT1)*(W-pl-pr),Y=L=>H-pb-(Math.log10(L)-lL0)/(lL1-lL0)*(H-pt-pb);
  for(let T2=40000;T2>=2500;T2/=1.03){const c=xpBB(T2);x.fillStyle=`rgba(${c},.07)`;x.fillRect(X(T2),pt,X(T2/1.03)-X(T2)+.5,H-pt-pb);}
  x.save();x.beginPath();x.rect(pl,pt,W-pl-pr,H-pt-pb);x.clip();
  [.01,.1,1,10,100,1000].forEach(r=>{x.strokeStyle="rgba(196,171,255,.22)";x.setLineDash([3,4]);x.lineWidth=1;x.beginPath();[40000,2500].forEach((T2,i)=>{const L=r*r*Math.pow(T2/XP_SUN_T,4);i?x.lineTo(X(T2),Y(L)):x.moveTo(X(T2),Y(L));});x.stroke();x.setLineDash([]);
    const Tl=r>=100?3000:r>=1?3600:9000,Ll=r*r*Math.pow(Tl/XP_SUN_T,4);if(Ll>1e-4&&Ll<1e6){x.fillStyle="rgba(196,171,255,.55)";x.font="600 8.5px Cairo,sans-serif";x.textAlign="center";x.fillText((r<1?r:xpFmt(r))+"×",X(Tl),Y(Ll)-3);}});
  x.lineCap="round";x.lineJoin="round";x.lineWidth=Math.max(10,H*.07);x.strokeStyle="rgba(255,255,255,.08)";x.beginPath();XP_MS.forEach(([T2,L],i)=>i?x.lineTo(X(T2),Y(L)):x.moveTo(X(T2),Y(L)));x.stroke();
  x.font="700 9.5px Cairo,sans-serif";x.textAlign="center";x.fillStyle="rgba(244,241,255,.55)";x.fillText("التسلسل الرئيسي",X(9000),Y(70)-14);x.fillText("العمالقة الحمراء",X(4200),Y(3000));x.fillText("الأقزام البيضاء",X(15000),Y(.001));
  x.restore();
  /* الشمس ونجمك */
  x.strokeStyle="#ffd796";x.lineWidth=1.4;x.beginPath();x.arc(X(XP_SUN_T),Y(1),4,0,7);x.stroke();x.fillStyle="#ffd796";x.beginPath();x.arc(X(XP_SUN_T),Y(1),1.3,0,7);x.fill();
  const L=xpLum(R,T),sx=X(T),sy=Math.max(pt,Math.min(H-pb,Y(L))),c=xpBB(T),pu=XP_RM()?0:Math.sin(t*.006)*1.5;xpGlow(x,sx,sy,14+pu,"#ffffff",.25);x.fillStyle=`rgb(${c})`;x.beginPath();x.arc(sx,sy,5,0,7);x.fill();x.strokeStyle="#fff";x.lineWidth=1.5;x.stroke();
  gmPill(x,"نجمك",sx,Math.max(pt+8,sy-15),{fs:10,c:"#fff"});
  x.fillStyle="rgba(244,241,255,.6)";x.font="600 9.5px Cairo,sans-serif";x.textAlign="right";x.fillText("أبرد",W-pr,H-8);x.textAlign="left";x.fillText("أسخن",pl,H-8);x.textAlign="center";x.fillText("حرارة السطح",(W+pl-pr)/2,H-8);
  x.save();x.translate(10,H/2);x.rotate(-Math.PI/2);x.textAlign="center";x.fillText("السطوع",0,3);x.restore();
  x.textAlign="left";x.fillStyle="rgba(196,171,255,.7)";x.font="600 8.5px Cairo,sans-serif";x.fillText("الخطوط المنقطة: نصف قطر ثابت (الشمس = 1×)",pl+4,pt+10);
  x.textAlign="center";x.fillStyle="rgba(255,215,150,.85)";x.fillText("الشمس",X(XP_SUN_T),Y(1)+15);}

/* ================= التجربة 4: اصنع ثقبًا أسود ================= */
function xpBH(bench,S,tick){S.obj="earth";S.sq=0;S.ring=0;let lx=.5,ly=.5,lastSq=0;
  bench.className="xp-bench xp-b-bh";
  bench.innerHTML=`<div class="xp-stage xp-st-bh"><div id="xp-bcv"></div><p class="xp-say" id="xp-bsay" aria-live="polite"></p></div><div class="xp-ctl" id="xp-bctl"></div><div class="xp-reads" id="xp-brd"></div>`;
  const cv=xpCanvas(bench.querySelector("#xp-bcv"),"4/3.4","جرم ينضغط حتى يصير ثقبًا أسود، ونجوم ومجرات خلفه ينحني ضوءها"),ctl=bench.querySelector("#xp-bctl"),rd=bench.querySelector("#xp-brd"),say=bench.querySelector("#xp-bsay");
  xpSeg(ctl,"اختر الجرم",XP_BH.map(o=>[o.k,o.k==="sgr"?"القوس أ*":o.k==="m87"?"ثقب M87":o.n]),S.obj,k=>{S.obj=k;S.sq=k==="sgr"||k==="m87"?1:0;S.ring=0;sl.set(S.sq*100);sl.r.disabled=S.sq===1&&!o().r;dirty=1;upd();});
  const sl=xpSlider(ctl,"xp-bsq","اضغط الجرم",0,100,1,0,v=>{S.sq=v/100;if(v-lastSq>=10||v===100){lastSq=v;gmSfx("tick");}if(v<lastSq)lastSq=v;if(v===100)gmSfx("boom");upd();},v=>v+"%");
  const o=()=>XP_BH.find(q=>q.k===S.obj);
  const Rn=gmRnd(7),bgs=[...Array(240)].map(()=>[Rn(),Rn(),.4+Rn()*1.1,Rn()*6,Rn()<.12]),hero=[.7,.34];
  /* خلفية مرسومة مرة (مجرات وسدم ونجوم)، ومنها تُحسب العدسة بكسلًا بكسلًا */
  let bgC=null,bgD=null,LW=0,LH=0,lens=null,lensC=null,dirty=1,pk="";
  function paint(){const W=cv.W,H=cv.H;LW=Math.max(60,Math.round(W/2));LH=Math.max(50,Math.round(H/2));
    const [c,b]=gmCanvas(LW,LH,1),R=gmRnd(404);gmSpacePaint(b,LW,LH,R,XP_PAL.bh);gmGalaxy(b,LW*.3,LH*.28,LW*.2,.5,"#ffb35a");gmGalaxy(b,LW*.76,LH*.66,LW*.14,-.9,"#8b5cff");gmGalaxy(b,LW*.55,LH*.16,LW*.08,.2,"#7ee0ff");gmGalaxy(b,LW*.18,LH*.8,LW*.1,1.2,"#ff5f8f");
    for(const [a,bb,cc] of bgs){b.fillStyle=`rgba(235,240,255,${.35+cc*.4})`;b.fillRect(a*LW,bb*LH,cc>1?1.4:1,cc>1?1.4:1);}
    bgC=c;bgD=b.getImageData(0,0,LW,LH).data;lensC=gmCanvas(LW,LH,1);lens=lensC[1].createImageData(LW,LH);dirty=1;}
  function computeLens(te){const out=lens.data,cx=lx*LW,cy=ly*LH;let i=0;
    for(let py=0;py<LH;py++)for(let px=0;px<LW;px++,i+=4){const dx=(px-cx)/te,dy=(py-cy)/te,r2=dx*dx+dy*dy;
      if(r2<.13){out[i]=out[i+1]=out[i+2]=0;out[i+3]=255;continue;} /* الظل */
      const f=1-1/r2;let sx=Math.round(cx+dx*f*te),sy=Math.round(cy+dy*f*te);sx=sx<0?0:sx>=LW?LW-1:sx;sy=sy<0?0:sy>=LH?LH-1:sy;const j=(sy*LW+sx)*4;
      const A=Math.min(2.2,1+.35/Math.max(.05,Math.abs(r2-1)));out[i]=Math.min(255,bgD[j]*A);out[i+1]=Math.min(255,bgD[j+1]*A);out[i+2]=Math.min(255,bgD[j+2]*A);out[i+3]=255;}
    lensC[1].putImageData(lens,0,0);}
  function upd(){const O=o(),rs=xpRs(O.m),bh=S.sq>=1;let rows;
    if(O.r){const r=Math.exp(Math.log(O.r)+(Math.log(rs)-Math.log(O.r))*S.sq);rows=[["نصف قطره الآن",xpLen(r).map(v=>typeof v==="number"?xpFmt(v,v<10?2:1):v).join(" ")],["كثافته مقارنة بالماء",bh?"هائلة":xpDens(O.m,r)],["نصف قطر أفق الحدث",xpLen(rs).map(v=>typeof v==="number"?xpFmt(v,v<10?2:1):v).join(" "),"big"]];
      say.textContent=bh?(O.k==="earth"?"صارت الأرض ثقبًا أسود بحجم بلية زجاجية. حرّكه أمام النجوم والمجرات وشاهد ضوءها ينحني.":"صارت الشمس ثقبًا أسود قطره نحو 6 كيلومترات فقط. حرّكه أمام النجوم."):S.sq>0?"استمر في الضغط حتى يصل إلى نصف قطر أفق الحدث.":"اضغط الجرم بالشريط حتى آخره.";}
    else{rows=[["الكتلة",O.note.replace("كتلته ","")],["مقارنة",O.k==="sgr"?"نحو "+Math.round(rs/6.957e8)+" ضعف نصف قطر الشمس":"نحو "+Math.round(rs/1.496e11)+" ضعف بعد الأرض عن الشمس"],["نصف قطر أفق الحدث",xpLen(rs).map(v=>typeof v==="number"?xpFmt(v,1):v).join(" "),"big"]];
      say.textContent="هذا ثقب أسود حقيقي. اسحبه أمام النجوم والمجرات الخلفية.";}
    xpRead(rd,rows);tick();}
  let drag=false;const mv=ev=>{const b=cv.cv.getBoundingClientRect();lx=Math.min(.95,Math.max(.05,(ev.clientX-b.left)/cv.W));ly=Math.min(.95,Math.max(.05,(ev.clientY-b.top)/cv.H));dirty=1;};
  cv.cv.addEventListener("pointerdown",ev=>{if(S.sq<1)return;drag=true;cv.cv.setPointerCapture(ev.pointerId);mv(ev);});cv.cv.addEventListener("pointermove",ev=>{if(drag&&ev.pointerType==="mouse"&&!ev.buttons)drag=false;if(drag)mv(ev);});
  const up=()=>{drag=false;};addEventListener("pointerup",up);cv.cv.addEventListener("pointercancel",up);
  cv.cv.tabIndex=0;cv.cv.addEventListener("keydown",ev=>{if(S.sq<1)return;const d=.01,m={ArrowLeft:[-d,0],ArrowRight:[d,0],ArrowUp:[0,-d],ArrowDown:[0,d]}[ev.key];if(m){ev.preventDefault();lx=Math.min(.95,Math.max(.05,lx+m[0]));ly=Math.min(.95,Math.max(.05,ly+m[1]));dirty=1;}});
  function frame(t){const {x,W,H}=cv,O=o(),bh=S.sq>=1;if(!bgC||Math.round(W/2)!==LW)paint();
    if(!bh){x.imageSmoothingEnabled=true;x.drawImage(bgC,0,0,W,H);gmDrawStars(x,bgs.map(([a,b,c,d])=>[a*W,b*H,c,d]),t,XP_RM(),.5);
      const cx=W/2,cy=H/2,r0=Math.min(W,H)*.34,r=Math.max(5,r0*(1-S.sq*.93)),hot=S.sq;
      if(O.k==="earth")xpEarth(x,cx,cy,r,.6,t);else{xpGlow(x,cx,cy,r*2.2,"#ffb35a",.4);const g=x.createRadialGradient(cx-r*.25,cy-r*.25,r*.1,cx,cy,r);g.addColorStop(0,"#fffbe8");g.addColorStop(.5,"#ffd866");g.addColorStop(1,"#ff8a2e");x.fillStyle=g;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();}
      if(hot>.2){x.fillStyle=`rgba(190,210,255,${(hot-.2)*.6})`;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();}
      xpGlow(x,cx,cy,r*2.3,"#b4c8ff",.12+hot*.32);
      x.strokeStyle=`rgba(255,215,150,${.35+hot*.4})`;x.lineWidth=2;for(let i=0;i<8;i++){const a=i*Math.PI/4+t*.0004*(XP_RM()?0:1),d1=r+18+8*Math.sin(t*.004+i),d2=d1+16;x.beginPath();x.moveTo(cx+Math.cos(a)*d2,cy+Math.sin(a)*d2);x.lineTo(cx+Math.cos(a)*d1,cy+Math.sin(a)*d1);x.stroke();
        x.beginPath();x.moveTo(cx+Math.cos(a)*d1,cy+Math.sin(a)*d1);x.lineTo(cx+Math.cos(a+.08)*(d1+6),cy+Math.sin(a+.08)*(d1+6));x.moveTo(cx+Math.cos(a)*d1,cy+Math.sin(a)*d1);x.lineTo(cx+Math.cos(a-.08)*(d1+6),cy+Math.sin(a-.08)*(d1+6));x.stroke();}
      return;}
    const cx=lx*W,cy=ly*H,tE=Math.min(W,H)*(O.k==="m87"?.2:O.k==="sgr"?.17:.14),key=lx.toFixed(3)+ly.toFixed(3)+O.k+W;
    if(dirty||key!==pk){computeLens(tE*LW/W);pk=key;dirty=0;}
    x.imageSmoothingEnabled=true;x.drawImage(lensC[0],0,0,W,H);
    /* النجم الساطع المعلَّم: صورتاه، وقرب الاصطفاف حلقة */
    let ring=0;const dx=hero[0]*W-cx,dy=hero[1]*H-cy,d=Math.hypot(dx,dy)||1e-3,u=d/tE,ang=Math.atan2(dy,dx);
    for(const [pos,amp] of xpLens(u)){const rr=pos*tE,A=Math.min(9,Math.abs(amp));if(Math.abs(rr)<tE*.36)continue;const mt=Math.min(40,Math.abs(pos)/Math.max(u,1e-3)),stretch=Math.min(2.6,2.2*mt/Math.max(1,Math.abs(rr))),ca=pos>0?ang:ang+Math.PI;
      x.strokeStyle=`rgba(255,226,160,${Math.min(1,.3+.7*Math.min(1,A))})`;x.lineWidth=2.2*Math.sqrt(Math.min(4,A));x.lineCap="round";
      if(stretch*Math.abs(rr)<2.5){x.fillStyle=x.strokeStyle;x.beginPath();x.arc(cx+Math.cos(ca)*Math.abs(rr),cy+Math.sin(ca)*Math.abs(rr),x.lineWidth*.6,0,7);x.fill();}else{x.beginPath();x.arc(cx,cy,Math.abs(rr),ca-stretch/2,ca+stretch/2);x.stroke();}}
    if(u<.2){ring=1;const g=x.createRadialGradient(cx,cy,tE*.82,cx,cy,tE*1.2);g.addColorStop(0,"rgba(255,226,160,0)");g.addColorStop(.5,"rgba(255,236,190,.95)");g.addColorStop(1,"rgba(255,226,160,0)");x.fillStyle=g;x.beginPath();x.arc(cx,cy,tE*1.2,0,7);x.fill();}
    /* حلقة الفوتونات حول الظل */
    x.strokeStyle="rgba(255,179,90,.6)";x.lineWidth=1.4;x.beginPath();x.arc(cx,cy,tE*.36,0,7);x.stroke();xpGlow(x,cx,cy,tE*.5,"#ff9a3d",.12);
    if(!ring){x.strokeStyle="rgba(255,215,150,.65)";x.setLineDash([3,4]);x.beginPath();x.arc(hero[0]*W,hero[1]*H,9,0,7);x.stroke();x.setLineDash([]);gmPill(x,"نجم ساطع خلف الثقب",hero[0]*W,hero[1]*H-20,{fs:10,c:"#ffe2a0"});}
    else gmPill(x,"حلقة أينشتاين!",cx,Math.max(14,cy-tE*1.35),{fs:12,c:"#ffe2a0",w:800});
    if(ring&&!S.ring){S.ring=1;gmSfx("gate");if(O.k==="m87")xpBadge("m87");tick();}}
  const stop=xpLoop(frame);const ro=new ResizeObserver(()=>{cv.fit();bgC=null;});ro.observe(bench);upd();return ()=>{stop();ro.disconnect();removeEventListener("pointerup",up);};}
function xpDens(m,r){const rho=m/(4/3*Math.PI*r*r*r)/1000;return rho<1e4?xpFmt(rho,1)+" ضعف":rho<1e9?xpFmt(rho/1e6,1)+" مليون ضعف":"أكثر من مليار ضعف";}

/* ================= التجربة 5: التلسكوب ================= */
function xpScope(bench,S,tick){S.d=7;S.mag=1;S.tg="moon";S.hst=0;
  bench.className="xp-bench xp-b-scope";
  bench.innerHTML=`<div class="xp-stage xp-st-scope"><div id="xp-tins"></div><div id="xp-tcv"></div><p class="xp-say" id="xp-tsay" aria-live="polite"></p></div><div class="xp-ctl" id="xp-tctl"></div><div class="xp-reads" id="xp-trd"></div>`;
  const ins=xpCanvas(bench.querySelector("#xp-tins"),"16/6","الأداة التي تنظر بها، والضوء الذي تجمعه فتحتها"),cv=xpCanvas(bench.querySelector("#xp-tcv"),"1/1","المنظر من عينية التلسكوب"),ctl=bench.querySelector("#xp-tctl"),rd=bench.querySelector("#xp-trd"),say=bench.querySelector("#xp-tsay");
  const defMag={moon:12,saturn:120,cluster:3},setMag=m=>{S.mag=m;msl.set(im(m));};
  xpSeg(ctl,"الهدف",[["moon","القمر"],["saturn","زحل"],["cluster","عنقود نجمي"]],S.tg,k=>{S.tg=k;if(S.d>7)setMag(defMag[k]);upd();});
  xpSeg(ctl,"الفتحة",XP_SC.map(s=>[String(s.d),s.d===7?"عينك":s.d<1000?s.d+" مم":s.n]),"7",k=>{const was=S.d;S.d=+k;if(S.d===2400)S.hst=1;if(S.d===7){S.mag=1;msl.set(0);}else if(was===7)setMag(defMag[S.tg]);msl.r.disabled=S.d===7;swap=performance.now();upd();});
  const lm=v=>Math.round(Math.exp(v/1000*Math.log(500))),im=m=>1000*Math.log(m)/Math.log(500);
  const msl=xpSlider(ctl,"xp-tmag","التكبير",0,1000,1,0,v=>{S.mag=lm(v);upd();},v=>lm(v)+"×");msl.r.disabled=true;let swap=0;
  const tex={};function mk(k){if(tex[k])return tex[k];const c=document.createElement("canvas"),N=k==="cluster"?900:700;c.width=c.height=N;const x=c.getContext("2d"),R=gmRnd(k==="moon"?3:k==="saturn"?5:11);
    if(k==="moon"){const g=x.createRadialGradient(N*.42,N*.4,N*.05,N/2,N/2,N/2);g.addColorStop(0,"#f4efe0");g.addColorStop(1,"#bdb5a0");x.fillStyle=g;x.beginPath();x.arc(N/2,N/2,N/2-2,0,7);x.fill();x.save();x.clip();
      for(let i=0;i<10;i++){x.fillStyle=`rgba(95,90,80,${.18+R()*.18})`;x.beginPath();x.ellipse(N*(.2+R()*.6),N*(.2+R()*.6),N*(.05+R()*.13),N*(.04+R()*.1),R()*3,0,7);x.fill();}
      for(let i=0;i<520;i++){const r=Math.pow(R(),3)*N*.045+1.2,px=R()*N,py=R()*N;x.strokeStyle=`rgba(255,255,255,${.25+R()*.3})`;x.lineWidth=Math.max(.6,r*.18);x.beginPath();x.arc(px,py,r,Math.PI*.9,Math.PI*1.9);x.stroke();x.strokeStyle=`rgba(60,55,45,${.3+R()*.3})`;x.beginPath();x.arc(px,py,r,-.1,Math.PI*.9);x.stroke();}x.restore();}
    else if(k==="saturn"){x.translate(N/2,N/2);x.rotate(-.42);x.scale(1,.38);const ring=(r1,r2,c)=>{x.beginPath();x.arc(0,0,r2,0,7);x.arc(0,0,r1,0,7,true);x.fillStyle=c;x.fill();};
      ring(N*.27,N*.44,"rgba(226,206,160,.85)");ring(N*.355,N*.37,"rgba(10,8,20,.9)");ring(N*.2,N*.26,"rgba(190,170,130,.4)");x.setTransform(1,0,0,1,0,0);
      x.save();x.translate(N/2,N/2);const g=x.createLinearGradient(0,-N*.2,0,N*.2);["#f1d9a0","#d9b778","#efd59b","#c39b5c","#e8cc8f","#b98c4a"].forEach((c,i,a)=>g.addColorStop(i/(a.length-1),c));x.fillStyle=g;x.beginPath();x.ellipse(0,0,N*.2,N*.18,-.08,0,7);x.fill();x.restore();
      x.save();x.translate(N/2,N/2);x.rotate(-.42);x.scale(1,.38);x.beginPath();x.rect(-N,-N*0.02,2*N,N);x.clip();ring(N*.27,N*.44,"rgba(226,206,160,.9)");ring(N*.355,N*.37,"rgba(10,8,20,.95)");x.restore();}
    else{for(let i=0;i<700;i++){const a=R()*7,rr=Math.pow(R(),1.6)*N*.47,px=N/2+Math.cos(a)*rr,py=N/2+Math.sin(a)*rr,m=Math.pow(R(),2.6);x.fillStyle=m>.4?"#dfe8ff":"#fff";x.globalAlpha=1;x.beginPath();x.arc(px,py,.6+m*3.2,0,7);x.fill();}}
    return tex[k]=c;}
  const Rs=gmRnd(11),cl=[...Array(700)].map(()=>{const a=Rs()*7,rr=Math.pow(Rs(),1.6)*.47;return [Math.cos(a)*rr,Math.sin(a)*rr,Math.pow(Rs(),2.6)];});
  const tgSize={moon:1860,saturn:50,cluster:7200};
  function vw(){const fov=21600/Math.max(1,S.mag),blur=xpSeen(S.d,S.mag),ep=xpExit(S.d,S.mag);return {fov,blur,ep};}
  function upd(){const G=xpGain(S.d),mx=xpMaxMag(S.d);
    xpRead(rd,[["أصغر تفصيلة يفصلها",xpFmt(xpRes(S.d),S.d<100?1:2)+" ثانية قوسية"],["أعلى تكبير مفيد تقريبًا",S.d===7?"بلا تلسكوب":mx+"×"],["يجمع ضوءًا أكثر من عينك",S.d===7?"هذه عينك نفسها":xpFmt(G)+" مرة","big"]]);
    say.textContent=S.d===7?"هذه عينك وحدها. اختر تلسكوبًا لتجمع ضوءًا أكثر.":S.mag>mx?"تجاوزت التكبير المفيد لهذه الفتحة: الصورة أكبر لكنها باهتة وضبابية، ولا تفاصيل جديدة.":S.mag<12&&S.tg!=="cluster"?"ارفع التكبير لترى الهدف أكبر.":"الصورة واضحة. جرّب فتحة أصغر أو تكبيرًا أكبر وقارن.";
    tick();}
  const tmp=document.createElement("canvas"),tx=tmp.getContext("2d"),bgI=gmStarfield(55,800,300,1200);
  /* الأداة: عين، أو منكسر على حامل، أو عاكس، أو هابل، أو جيمس ويب، والضوء يدخل فتحتها بقدر مساحتها (مقياس لوغاريتمي للعرض) */
  function drawIns(t){const {x,W,H}=ins;const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,"#050a1c");g.addColorStop(1,"#0b1530");x.fillStyle=g;x.fillRect(0,0,W,H);gmDrawStars(x,bgI.map(([a,b,c,d])=>[a*W/800,b*H/300,c,d]),t,XP_RM(),.7);
    const k=S.d,cx=W*.32,cy=H*.6,s=H/120,fade=Math.min(1,(t-swap)/350);x.save();x.globalAlpha=fade;
    const n=Math.round(4+Math.log10(xpGain(k))*7),ax=cx+(k===7?18:k<=70?40:k===200?30:k===2400?34:20)*s,ay=cy-(k===7?0:k<=200?34:8)*s,aw=(k===7?6:k===50?10:k===70?13:k===200?22:k===2400?26:34)*s;
    for(let i=0;i<n;i++){const q=((t*.0005*(XP_RM()?0:1))+i/n)%1,px=W*.96-(W*.96-ax)*q,py=ay+(i/n-.5)*aw*(.3+.7*q);x.fillStyle=`rgba(255,236,190,${.3+.7*q})`;x.beginPath();x.arc(px,py,1.3,0,7);x.fill();}
    x.strokeStyle="#c9d6ff";x.fillStyle="#26304f";x.lineWidth=1.6*s/1.6;
    if(k===7){x.fillStyle="#f4f1ff";x.beginPath();x.ellipse(cx+12*s,cy,16*s,9*s,0,0,7);x.fill();x.fillStyle="#3b6fd8";x.beginPath();x.arc(cx+14*s,cy,6*s,0,7);x.fill();x.fillStyle="#05031a";x.beginPath();x.arc(cx+14*s,cy,3*s,0,7);x.fill();}
    else if(k<=70){x.save();x.translate(cx,cy);x.rotate(-.5);x.fillStyle="#dfe6ff";x.fillRect(-10*s,-(k===50?4:5)*s,62*s,(k===50?8:10)*s);x.fillStyle="#7ee0ff";x.fillRect(50*s,-(k===50?5:6)*s,4*s,(k===50?10:12)*s);x.restore();x.strokeStyle="#9aa3c7";x.beginPath();x.moveTo(cx,cy+2*s);x.lineTo(cx-16*s,cy+40*s);x.moveTo(cx,cy+2*s);x.lineTo(cx+12*s,cy+40*s);x.moveTo(cx,cy+2*s);x.lineTo(cx-2*s,cy+40*s);x.stroke();}
    else if(k===200){x.save();x.translate(cx,cy+10*s);x.rotate(-.75);x.fillStyle="#efe7d6";x.fillRect(-6*s,-12*s,64*s,24*s);x.fillStyle="#2b2846";x.fillRect(54*s,-11*s,4*s,22*s);x.restore();x.fillStyle="#6b4a2e";x.fillRect(cx-22*s,cy+22*s,44*s,16*s);}
    else if(k===2400){x.save();x.translate(cx,cy);x.rotate(-.25);x.fillStyle="#d9dde8";x.fillRect(-20*s,-12*s,56*s,24*s);x.fillStyle="#bfc5d4";x.fillRect(36*s,-10*s,8*s,20*s);x.fillStyle="#2f4fa8";x.fillRect(-6*s,-34*s,10*s,20*s);x.fillRect(-6*s,14*s,10*s,20*s);x.strokeStyle="#7ea8ff";x.strokeRect(-6*s,-34*s,10*s,20*s);x.strokeRect(-6*s,14*s,10*s,20*s);x.restore();}
    else{x.fillStyle="rgba(200,170,255,.35)";x.beginPath();x.moveTo(cx-34*s,cy+26*s);x.lineTo(cx+30*s,cy+18*s);x.lineTo(cx+36*s,cy+30*s);x.lineTo(cx-28*s,cy+38*s);x.closePath();x.fill();
      for(let i=0;i<18;i++){const q=[[0,0],[1,0],[-1,0],[.5,.87],[-.5,.87],[.5,-.87],[-.5,-.87],[2,0],[-2,0],[1.5,.87],[-1.5,.87],[1.5,-.87],[-1.5,-.87],[1,1.73],[-1,1.73],[0,1.73],[1,-1.73],[-1,-1.73]][i];if(!q)continue;const hx=cx+12*s+q[0]*7*s*.9,hy=cy-14*s+q[1]*7*s*.9;x.beginPath();for(let j=0;j<6;j++){const a=j*Math.PI/3+Math.PI/6;x[j?"lineTo":"moveTo"](hx+Math.cos(a)*4*s,hy+Math.sin(a)*4*s);}x.closePath();x.fillStyle=`hsl(43,${70+i*1}%,${52+(i%3)*6}%)`;x.fill();}}
    x.restore();
    const nm=S.d===7?"عينك · حدقة 7 مم":S.d<1000?"تلسكوب فتحته "+S.d+" مم":S.d===2400?"هابل · مرآة 2.4 متر":"جيمس ويب · مرآة 6.5 متر";gmPill(x,nm,W*.72,H*.2,{fs:11,c:"#9fe6ff"});
    gmPill(x,S.d===7?"الضوء الذي تجمعه عينك":"ضوء أكثر من عينك "+xpFmt(xpGain(S.d))+" مرة",W*.72,H*.75,{fs:10,c:"#ffe2a0"});}
  function frame(t){drawIns(t);const {x,W,H}=cv;x.fillStyle="#000";x.fillRect(0,0,W,H);const cx=W/2,cy=H/2,Rf=Math.min(W,H)*.47,V=vw(),pxPerAs=2*Rf/V.fov;
    x.save();x.beginPath();x.arc(cx,cy,Rf,0,7);x.clip();x.fillStyle="#03020c";x.fillRect(0,0,W,H);
    const brightExt=Math.min(1,.18+.82*Math.sqrt(V.ep/XP_EYE)),bpx=Math.max(.5,V.blur*pxPerAs);
    if(S.tg==="cluster"){const th=.55-.12*Math.log10(xpGain(S.d)),sz=tgSize.cluster*pxPerAs;let shown=0;
      for(const [u,v,m] of cl){const vis=m-th;if(vis<=0)continue;const px=cx+u*sz,py=cy+v*sz;if(Math.hypot(px-cx,py-cy)>Rf)continue;shown++;
        const r=Math.max(.7,Math.min(3.4,.7+vis*3))+Math.min(4,bpx*.5);x.globalAlpha=Math.min(1,.35+vis*1.6);x.fillStyle=m>.5?"#dfe8ff":"#fff";x.beginPath();x.arc(px,py,r,0,7);x.fill();
        if(vis>.3){x.globalAlpha=Math.min(.5,vis*.6);x.fillRect(px-r*3,py-.4,r*6,.8);x.fillRect(px-.4,py-r*3,.8,r*6);}}x.globalAlpha=1;S.nstars=shown;}
    else{const img=mk(S.tg),sz=tgSize[S.tg]*pxPerAs;
      if(sz>1){const k=Math.max(1,bpx),sw=Math.max(2,Math.round(sz/k)),sh=sw;tmp.width=sw;tmp.height=sh;tx.imageSmoothingEnabled=true;tx.clearRect(0,0,sw,sh);tx.drawImage(img,0,0,sw,sh);
        x.globalAlpha=brightExt;x.imageSmoothingEnabled=true;x.drawImage(tmp,cx-sz/2,cy-sz/2,sz,sz);x.globalAlpha=1;
        if(S.mag>xpMaxMag(S.d)&&S.d>7){x.fillStyle=`rgba(3,2,12,${Math.min(.45,(S.mag/xpMaxMag(S.d)-1)*.3)})`;x.fillRect(0,0,W,H);}}
      else{x.fillStyle="#fff";x.beginPath();x.arc(cx,cy,1.2,0,7);x.fill();}}
    x.restore();
    const rim=x.createRadialGradient(cx,cy,Rf*.84,cx,cy,Rf);rim.addColorStop(0,"rgba(0,0,0,0)");rim.addColorStop(1,"rgba(0,0,0,.88)");x.fillStyle=rim;x.beginPath();x.arc(cx,cy,Rf,0,7);x.fill();
    x.strokeStyle="#1c2340";x.lineWidth=10;x.beginPath();x.arc(cx,cy,Rf+5,0,7);x.stroke();x.strokeStyle="rgba(126,224,255,.5)";x.lineWidth=1.6;x.beginPath();x.arc(cx,cy,Rf,0,7);x.stroke();x.beginPath();x.arc(cx,cy,Rf+10,0,7);x.strokeStyle="rgba(126,224,255,.18)";x.stroke();
    for(let i=0;i<60;i++){const a=i*Math.PI/30;x.strokeStyle="rgba(159,230,255,.35)";x.lineWidth=1;x.beginPath();x.moveTo(cx+Math.cos(a)*(Rf+2),cy+Math.sin(a)*(Rf+2));x.lineTo(cx+Math.cos(a)*(Rf+(i%5?5:9)),cy+Math.sin(a)*(Rf+(i%5?5:9)));x.stroke();}
    gmPill(x,(S.d===7?"عينك":S.d<1000?S.d+" مم":xpFmt(S.d/1000,1)+" م")+" · "+S.mag+"×",cx,H-16,{fs:11,c:"#9fe6ff"});}
  const stop=xpLoop(frame);const ro=new ResizeObserver(()=>{cv.fit();ins.fit();});ro.observe(bench);upd();return ()=>{stop();ro.disconnect();};}
