/* ===== 3.12 «الصالة كلها أسطورية»: بطلب خالد (20 ديسمبر 2026): «خل باقي الالعاب نفس مستوى الاربعه الجداد ... الأسطوري الفنان ابي شي ناااار»
   صيد السماء وميزان الكون (وتحدي اليوم) ومقلاع الجاذبية بنفس قواعدها ونجومها، لكن كل جولة ومرحلة صار لها عالم مرسوم:
   الشمس تطل في جولة الكواكب الصخرية، والمشتري تحتك في جولة الأقمار، وحلقات زحل في جولة العمالقة، وحزام كايبر في جولة الأقزام؛
   والميزان ذهبي يميل بقدر الفرق، وبعد كل إجابة مقارنة بالمقياس الحقيقي؛ والمقلاع على شبكة زمكان تنحني حول كل جرم، والبوابة ثقب دودي. */

/* ---------- أدوات رسم مشتركة ---------- */
function gmA2(hex,a){const n=parseInt(hex.slice(1),16);return `rgba(${n>>16},${n>>8&255},${n&255},${a})`;}
function gmCanvas(W,H,dpr){const c=document.createElement("canvas");c.width=Math.max(1,Math.round(W*dpr));c.height=Math.max(1,Math.round(H*dpr));const b=c.getContext("2d");b.scale(dpr,dpr);return [c,b];}
/* فضاء مرسوم مرة واحدة: تدرج، وسدم بألوان المرحلة، وغبار نجمي ثابت */
function gmSpacePaint(b,W,H,R,pal){const g=b.createLinearGradient(0,0,0,H);g.addColorStop(0,pal[0]);g.addColorStop(1,pal[1]);b.fillStyle=g;b.fillRect(0,0,W,H);
  b.save();b.globalCompositeOperation="screen";
  for(let i=0;i<7;i++){const cx=R()*W,cy=R()*H,r=(.22+R()*.4)*Math.max(W,H),c=pal[2+(i%(pal.length-2))],gg=b.createRadialGradient(cx,cy,0,cx,cy,r);
    gg.addColorStop(0,gmA2(c,.13+R()*.12));gg.addColorStop(.55,gmA2(c,.05));gg.addColorStop(1,gmA2(c,0));b.fillStyle=gg;b.fillRect(0,0,W,H);}
  b.restore();
  for(let i=0;i<Math.round(W*H/650);i++){b.globalAlpha=.06+R()*.26;b.fillStyle=R()<.18?"#cfe0ff":R()<.1?"#ffe2c4":"#fff";const s=R()<.92?1:1.7;b.fillRect(R()*W,R()*H,s,s);}b.globalAlpha=1;}
/* مجرة حلزونية بعيدة */
function gmGalaxy(b,cx,cy,r,rot,col){b.save();b.translate(cx,cy);b.rotate(rot);b.scale(1,.36);b.globalCompositeOperation="screen";
  const g=b.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,"rgba(255,246,226,.6)");g.addColorStop(.16,gmA2(col,.32));g.addColorStop(1,gmA2(col,0));b.fillStyle=g;b.beginPath();b.arc(0,0,r,0,7);b.fill();
  b.strokeStyle=gmA2(col,.2);b.lineWidth=r*.07;b.lineCap="round";
  for(let k=0;k<2;k++){b.beginPath();for(let i=0;i<=44;i++){const a=i*.1,rr=r*.1+a*r*.19,xx=Math.cos(a+k*Math.PI)*rr,yy=Math.sin(a+k*Math.PI)*rr;i?b.lineTo(xx,yy):b.moveTo(xx,yy);}b.stroke();}
  b.restore();}
/* صور الأجرام للواجهات (مرة لكل جرم) */
const gmImgC={};function gmImg(k,r){const key=k+"|"+(r||52);if(gmImgC[key])return gmImgC[key];return gmImgC[key]=gmSprite(k,r||52,2).toDataURL();}

/* ================= صيد السماء ================= */
/* لكل جولة عالمها: [لون أعلى السماء، لون أسفلها، ألوان السدم...] */
const GMC_PAL={rocky:["#14060f","#2c0c1c","#ff8a3d","#ff4f6d","#8b5cff"],moon:["#040a1e","#0a1636","#4fa3ff","#8b5cff","#d9a066"],
  giant:["#0c0618","#1e1030","#e8b86b","#8b5cff","#ff9ad6"],dwarf:["#020814","#05142a","#7ee0ff","#5b7cff","#c4abff"]};
function gmCatchBg(kind,W,H,dpr){const [c,b]=gmCanvas(W,H,dpr),R=gmRnd(gmHash("catch-"+kind));gmSpacePaint(b,W,H,R,GMC_PAL[kind]);
  if(kind==="rocky"){/* الشمس تطل من الطرف، وضوء البروج */
    b.save();b.translate(W*.5,H*.52);b.rotate(-.55);const zg=b.createLinearGradient(0,-H*.13,0,H*.13);zg.addColorStop(0,"rgba(255,200,140,0)");zg.addColorStop(.5,"rgba(255,200,140,.08)");zg.addColorStop(1,"rgba(255,200,140,0)");b.fillStyle=zg;b.fillRect(-W*1.3,-H*.13,W*2.6,H*.26);b.restore();
    const r=Math.max(W,H)*.3,cx=W+r*.42,cy=-r*.32;
    let g=b.createRadialGradient(cx,cy,r*.8,cx,cy,r*2.8);g.addColorStop(0,"rgba(255,200,100,.75)");g.addColorStop(.3,"rgba(255,130,60,.26)");g.addColorStop(1,"rgba(255,90,60,0)");b.fillStyle=g;b.fillRect(0,0,W,H);
    b.save();b.globalCompositeOperation="screen";for(let i=0;i<46;i++){const a=Math.PI*.45+R()*Math.PI*.75,rr=r*(.04+R()*.07),k=r*(.99+R()*.03);b.strokeStyle=`rgba(255,${130+R()*90|0},60,${.18+R()*.35})`;b.lineWidth=1+R()*2.2;b.beginPath();b.arc(cx+Math.cos(a)*k,cy+Math.sin(a)*k,rr,a-1.1,a+1.1);b.stroke();}b.restore();
    g=b.createRadialGradient(cx-r*.25,cy+r*.2,r*.1,cx,cy,r);g.addColorStop(0,"#fffbe8");g.addColorStop(.55,"#ffd35a");g.addColorStop(.9,"#ff8a2a");g.addColorStop(1,"#ff6a2a");b.fillStyle=g;b.beginPath();b.arc(cx,cy,r,0,7);b.fill();
    for(let i=0;i<70;i++){b.fillStyle=`rgba(255,${200+R()*55|0},${120+R()*80|0},${.08+R()*.14})`;b.beginPath();b.arc(cx+(R()-.5)*r*1.8,cy+(R()-.5)*r*1.8,2+R()*5,0,7);b.fill();}}
  if(kind==="moon"){/* المشتري تحتك، وبقعته الحمراء */
    const r=W*1.3,cx=W*.32,cy=H+r*.74;
    b.save();b.beginPath();b.arc(cx,cy,r,0,7);b.clip();const bands=["#e2cdb0","#b98a62","#efe2c8","#a8724c","#dcc6a4","#c49a72","#f2e6cf","#9c6a46","#d8bf98","#bf8f66"];
    for(let i=0;i<120;i++){const h=r*2/120,y0=cy-r+i*h;b.fillStyle=bands[(i+(R()<.2?1:0))%bands.length];b.fillRect(cx-r,y0,r*2,h+1);}
    for(let i=0;i<50;i++){b.fillStyle=`rgba(${R()<.5?"255,245,225":"120,70,40"},${.08+R()*.12})`;b.beginPath();b.ellipse(cx-r*.5+R()*r*1.2,cy-r*(.82+R()*.18),8+R()*30,1.5+R()*3,0,0,7);b.fill();}
    b.fillStyle="rgba(196,92,62,.85)";b.beginPath();b.ellipse(cx+r*.3,cy-r*.9,r*.06,r*.022,0,0,7);b.fill();b.strokeStyle="rgba(255,220,190,.35)";b.lineWidth=1.5;b.stroke();
    const sh=b.createRadialGradient(cx-r*.25,cy-r*.95,r*.15,cx,cy,r);sh.addColorStop(0,"rgba(0,0,0,0)");sh.addColorStop(.8,"rgba(8,4,28,.3)");sh.addColorStop(1,"rgba(8,4,28,.9)");b.fillStyle=sh;b.fillRect(cx-r,cy-r,r*2,r*2);b.restore();
    const rim=b.createRadialGradient(cx,cy,r*.985,cx,cy,r*1.05);rim.addColorStop(0,"rgba(255,226,180,.5)");rim.addColorStop(1,"rgba(255,226,180,0)");b.fillStyle=rim;b.beginPath();b.arc(cx,cy,r*1.05,0,7);b.fill();
    gmGalaxy(b,W*.78,H*.16,W*.16,.5,"#8b5cff");}
  if(kind==="giant"){/* زحل وحلقاته في الزاوية */
    const r=Math.min(W,H)*.36,cx=W*.02,cy=H*.13,tilt=.34;
    const ring=front=>{b.save();b.translate(cx,cy);b.rotate(tilt);for(let i=0;i<40;i++){const k=1.32+i*.024,gap=i>=24&&i<=26;if(gap)continue;
      b.strokeStyle=`rgba(${236-i*2},${206-i*2},${156-i},${(i%6===4?.12:.42)*(front?1:.65)})`;b.lineWidth=r*.026;b.beginPath();b.ellipse(0,0,r*k,r*k*.22,0,front?0:Math.PI,front?Math.PI:2*Math.PI);b.stroke();}b.restore();};
    ring(false);
    const g=b.createRadialGradient(cx+r*.35,cy+r*.25,r*.1,cx,cy,r);g.addColorStop(0,"#f6e6c0");g.addColorStop(.6,"#cda66c");g.addColorStop(1,"#4a3520");b.fillStyle=g;b.beginPath();b.arc(cx,cy,r,0,7);b.fill();
    b.save();b.beginPath();b.arc(cx,cy,r,0,7);b.clip();b.translate(cx,cy);b.rotate(tilt);for(let i=-12;i<12;i++){b.fillStyle=i%2?"rgba(120,80,40,.13)":"rgba(255,240,210,.08)";b.fillRect(-r,i*r*.085,r*2,r*.05);}b.restore();
    ring(true);
    gmGalaxy(b,W*.8,H*.62,W*.13,-.4,"#ff9ad6");}
  if(kind==="dwarf"){/* أطراف المجموعة الشمسية: الشمس نجم ساطع صغير، وحزام كايبر */
    const sx=W*.8,sy=H*.13,g=b.createRadialGradient(sx,sy,0,sx,sy,70);g.addColorStop(0,"rgba(255,250,232,1)");g.addColorStop(.07,"rgba(255,236,184,.85)");g.addColorStop(.3,"rgba(255,220,160,.12)");g.addColorStop(1,"rgba(255,220,160,0)");b.fillStyle=g;b.beginPath();b.arc(sx,sy,70,0,7);b.fill();
    b.strokeStyle="rgba(255,245,220,.4)";b.lineWidth=1;b.beginPath();b.moveTo(sx-30,sy);b.lineTo(sx+30,sy);b.moveTo(sx,sy-30);b.lineTo(sx,sy+30);b.stroke();
    for(let i=0;i<Math.round(W*2.2);i++){const u=R(),xx=-W*.1+u*W*1.2,yy=H*.58+Math.sin(u*3+.6)*H*.08+(R()-.5)*R()*H*.2;b.globalAlpha=.12+R()*.5;b.fillStyle=R()<.3?"#bfe8ff":"#e6ecff";const s=R()<.93?1.1:2.3;b.fillRect(xx,yy,s,s);}b.globalAlpha=1;
    gmGalaxy(b,W*.2,H*.3,W*.12,.3,"#7ee0ff");}
  return c;}
function gmCatch(st,hud){
  const cv=el("canvas","gm-cv");cv.setAttribute("aria-label","ساحة صيد السماء: اضغط على الأجرام المطلوبة");st.append(cv);
  const x=cv.getContext("2d"),dpr=Math.min(2,devicePixelRatio||1),RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,raf=0,alive=true,run=false,paused=false,last=0,rnd=Math.random,bgc=null,streaks=[],comboT=0;
  let round=0,score=0,lives=3,combo=0,tLeft=0,objs=[],fx=[],spawnT=0,stats=null,hintUsed=false,goldDone=false,goldAt=-1,res=[];
  const bg=[];
  function size(){const r=st.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";x.setTransform(dpr,0,0,dpr,0,0);
    bg.length=0;const R=gmRnd(11);for(let i=0;i<Math.round(W*H/2600);i++)bg.push([R()*W,R()*H,R()*1.3+.3,R()*6]);
    streaks=[];const Q=gmRnd(77);for(let i=0;i<Math.round(W*H/7000);i++)streaks.push([Q()*W,Q()*H,5+Q()*14,30+Q()*90,.06+Q()*.16]);bgc=null;}
  size();const onR=()=>size();addEventListener("resize",onR);
  const RS=()=>Math.max(27,Math.min(42,Math.min(W,H)*.076));
  function setHud(){hud.innerHTML=`<span class="gm-h-sc">${gmNum(score,0)}</span><span class="gm-h-lv" aria-label="${lives} محاولات باقية">${gmHearts(lives)}</span>`;}
  const SHORT=["الصخرية","الأقمار","العمالقة","الأقزام"];
  function rounds(){return `<ol class="gm-rds" aria-label="الجولات الأربع">${GM_ROUNDS.map((r,i)=>`<li class="${i<round?"done":i===round?"cur":""}"><b>${i+1}</b><span>${SHORT[i]}</span><small>${i<round?"★".repeat(res[i])+"☆".repeat(3-res[i]):i===round?"الآن":""}</small></li>`).join("")}</ol>`;}
  function intro(){run=false;const R=GM_ROUNDS[round];hintUsed=false;bgc=null;
    const p=gmPanel(st,`${rounds()}<span class="gm-chip">الجولة ${round+1} من 4</span><h2>اصطد <em>${R[1]}</em></h2><p>${R[2]}</p>
      <p class="gm-small">اضغط على كل جرم من ${R[1]} قبل أن يخرج من الشاشة. الضغطة الخطأ تكلفك قلبًا، والإصابات المتتالية تضاعف نقاطك.</p>
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">ابدأ الجولة</button><button class="btn gm-hint" type="button">تلميح من أفق</button></div><div class="gm-hintbox" hidden></div>`,"gm-pn-catch");
    p.querySelector(".gm-go").onclick=()=>{p.remove();start();};
    p.querySelector(".gm-hint").onclick=ev=>{ev.currentTarget.remove();hintUsed=true;const hb=p.querySelector(".gm-hintbox");hb.hidden=false;hb.append(el("p",null,gmHintText(R[0])));const b=gmAskBtn(R[3]);if(b)hb.append(b);};
    setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
  function start(){objs=[];fx=[];spawnT=.3;tLeft=30;combo=0;stats={hit:0,targets:0,miss:0,wrong:0,got:new Map(),lost:new Set(),best:0};run=true;last=performance.now();
    if(round>=1&&!goldDone&&rnd()<.45)goldAt=6+rnd()*18;else goldAt=-1;
    setHud();}
  function spawn(){const R=GM_ROUNDS[round],keys=Object.keys(GM_B),tg=keys.filter(k=>GM_B[k][1]===R[0]),ot=keys.filter(k=>GM_B[k][1]!==R[0]);
    const isT=rnd()<.48,k=isT?tg[Math.floor(rnd()*tg.length)]:ot[Math.floor(rnd()*ot.length)],r=RS()*(GM_B[k][1]==="giant"?1.15:GM_B[k][1]==="star"?1.2:GM_B[k][1]==="moon"||GM_B[k][1]==="dwarf"?.85:1);
    const sp=(68+round*18+(30-tLeft)*1.5)*(W<500?.85:1)*(.85+rnd()*.35),side=rnd();let px,py,ang;
    if(side<.38){px=-r*1.5;py=H*(.17+rnd()*.6);ang=(rnd()-.5)*.6;}else if(side<.76){px=W+r*1.5;py=H*(.17+rnd()*.6);ang=Math.PI+(rnd()-.5)*.6;}else{px=W*(.15+rnd()*.7);py=-r*1.5;ang=Math.PI/2+(rnd()-.5)*.8;}
    objs.push({k,r,x:px,y:py,vx:Math.cos(ang)*sp,vy:Math.sin(ang)*sp,rot:rnd()*6,vr:(rnd()-.5)*.6,t:isT,age:0,out:false});
    if(isT)stats.targets++;}
  function burst(px,py,col,n,sp){if(RM)n=Math.min(n,6);for(let i=0;i<n;i++){const a=rnd()*7,v=(sp||140)*(.3+rnd());fx.push({x:px,y:py,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:1,c:col,s:1.5+rnd()*2.5});}}
  function ring(px,py,r0,col){fx.push({ring:1,x:px,y:py,r:r0,l:1,c:col});}
  function float(px,py,txt,col){fx.push({x:px,y:py,vx:0,vy:-40,l:1.3,txt,c:col});}
  function tap(ev){if(!run||paused)return;const b=cv.getBoundingClientRect(),px=ev.clientX-b.left,py=ev.clientY-b.top;
    for(let i=objs.length-1;i>=0;i--){const o=objs[i],d=Math.hypot(o.x-px,o.y-py);if(d>o.r+(ev.pointerType==="touch"?16:8))continue;
      if(o.gold){goldDone=true;objs.splice(i,1);score+=500;burst(o.x,o.y,"#ffd25a",40,220);ring(o.x,o.y,20,"#ffd25a");float(o.x,o.y-20,"+500 الأسطوانة الذهبية!","#ffd25a");gmSfx("gold");gmVib(40);gmBadge("record");setHud();return;}
      objs.splice(i,1);
      if(o.t){combo++;comboT=1;stats.hit++;stats.best=Math.max(stats.best,combo);stats.got.set(o.k,(stats.got.get(o.k)||0)+1);const add=100+Math.min(combo-1,8)*25;score+=add;
        burst(o.x,o.y,"#c4abff",22);ring(o.x,o.y,o.r,"#ffd796");float(o.x,o.y-o.r,"+"+add+(combo>2?" ×"+combo:""),"#ffd796");gmSfx("ok",combo-1);gmVib(12);gmBadge("first");}
      else{combo=0;stats.wrong++;lives--;burst(o.x,o.y,"#ff5a6e",16,90);ring(o.x,o.y,o.r,"#ff5a6e");float(o.x,o.y-o.r,GM_B[o.k][0]+": "+GM_KIND[GM_B[o.k][1]],"#ff8a9a");gmSfx("bad");gmVib([30,40,30]);st.classList.remove("gm-shake");void st.offsetWidth;if(!RM)st.classList.add("gm-shake");
        if(lives<=0){setHud();end(true);return;}}
      setHud();return;}}
  cv.addEventListener("pointerdown",tap);
  function loop(t){if(!alive)return;const dt=Math.min(.05,(t-last)/1000)||0;last=t;
    if(run&&!paused){tLeft-=dt;spawnT-=dt;
      if(spawnT<=0){spawn();spawnT=Math.max(.4,.9-round*.12-(30-tLeft)*.011)*(.75+rnd()*.5);}
      if(goldAt>0&&30-tLeft>=goldAt){goldAt=-1;objs.push({k:"_gold",gold:true,r:18,x:W+30,y:H*(.2+rnd()*.3),vx:-(W/2.6),vy:H*.05,rot:0,vr:0,age:0});}
      for(const o of objs){o.x+=o.vx*dt;o.y+=o.vy*dt;o.rot+=o.vr*dt;o.age+=dt;}
      objs=objs.filter(o=>{const gone=o.x<-o.r*2-10||o.x>W+o.r*2+10||o.y>H+o.r*2+10||o.y<-o.r*3;if(gone&&o.t){stats.miss++;stats.lost.add(o.k);combo=0;}return !gone;});
      if(tLeft<=0){tLeft=0;roundEnd();}}
    if(!paused){if(!RM)for(const s of streaks){s[1]+=s[3]*dt*(run?1:.25);s[0]-=s[3]*dt*.32*(run?1:.25);if(s[1]>H+20){s[1]=-20;s[0]=Math.random()*W*1.3;}if(s[0]<-20)s[0]+=W+40;}
      if(comboT>0)comboT=Math.max(0,comboT-dt*2.5);
      for(const f of fx){if(f.ring){f.r+=dt*90;f.l-=dt*1.8;continue;}f.x+=f.vx*dt;f.y+=f.vy*dt;f.vx*=.96;f.vy*=.96;f.l-=dt*(f.txt?.8:1.6);}fx=fx.filter(f=>f.l>0);}
    draw(t);raf=requestAnimationFrame(loop);}
  function draw(t){x.setTransform(dpr,0,0,dpr,0,0);
    if(!bgc)bgc=gmCatchBg(GM_ROUNDS[round][0],W,H,dpr);x.drawImage(bgc,0,0,W,H);
    gmDrawStars(x,bg,t,RM,.8);
    /* خطوط الطيران: إحساس بالحركة بين الأجرام */
    x.lineCap="round";for(const [sx,sy,len,,a] of streaks){x.strokeStyle=`rgba(220,214,255,${a})`;x.lineWidth=1;x.beginPath();x.moveTo(sx,sy);x.lineTo(sx+len*.32,sy-len);x.stroke();}
    const lab=Math.max(11,Math.min(14,W*.034));
    for(const o of objs){if(o.gold){x.save();x.translate(o.x,o.y);x.rotate(-.3);x.shadowColor="#ffd25a";x.shadowBlur=18;gmProbe(x,1.6,true,t/1000);x.restore();continue;}
      /* ذيل الحركة والهالة */
      const v=Math.hypot(o.vx,o.vy)||1,ux=o.vx/v,uy=o.vy/v,tl=o.r*2.6,tg=x.createLinearGradient(o.x,o.y,o.x-ux*tl,o.y-uy*tl);tg.addColorStop(0,"rgba(214,204,255,.26)");tg.addColorStop(1,"rgba(214,204,255,0)");
      x.strokeStyle=tg;x.lineWidth=o.r*1.15;x.beginPath();x.moveTo(o.x,o.y);x.lineTo(o.x-ux*tl,o.y-uy*tl);x.stroke();
      const hg=x.createRadialGradient(o.x,o.y,o.r*.7,o.x,o.y,o.r*1.7);hg.addColorStop(0,"rgba(230,224,255,.2)");hg.addColorStop(1,"rgba(230,224,255,0)");x.fillStyle=hg;x.beginPath();x.arc(o.x,o.y,o.r*1.7,0,7);x.fill();
      const s=gmSprite(o.k,Math.round(o.r),dpr);x.save();x.translate(o.x,o.y);if(GM_ART[o.k]&&!GM_ART[o.k].ring&&!GM_ART[o.k].sun)x.rotate(o.rot*.15);x.drawImage(s,-s.width/dpr/2,-s.height/dpr/2,s.width/dpr,s.height/dpr);x.restore();
      gmPill(x,GM_B[o.k][0],o.x,o.y+o.r+(GM_ART[o.k].ring==="sat"?4:12),{fs:lab,bg:"rgba(11,8,34,.66)",line:"rgba(196,171,255,.25)",pad:14});}
    for(const f of fx){x.globalAlpha=Math.max(0,Math.min(1,f.l));
      if(f.ring){x.strokeStyle=f.c;x.lineWidth=2.4*f.l+.4;x.beginPath();x.arc(f.x,f.y,f.r,0,7);x.stroke();}
      else if(f.txt){x.save();x.direction="rtl";x.textAlign="center";x.font="800 16px Cairo,sans-serif";x.shadowColor="rgba(0,0,0,.6)";x.shadowBlur=6;x.fillStyle=f.c;x.fillText(f.txt,f.x,f.y);x.restore();}
      else{x.fillStyle=f.c;x.beginPath();x.arc(f.x,f.y,f.s,0,7);x.fill();}}x.globalAlpha=1;
    if(run){const R=GM_ROUNDS[round],u=tLeft/30,bw=Math.min(W*.66,300),bx=(W-bw)/2;
      gmPill(x,"اصطد: "+R[1],W/2,22,{fs:14,c:"#ffd796",bg:"rgba(11,8,34,.72)",line:"rgba(255,215,150,.35)"});
      /* شريط الوقت يتوهج، ويحمرّ في آخر خمس ثوان */
      x.fillStyle="rgba(196,171,255,.16)";gmRR(x,bx,40,bw,6,3);x.fill();
      const low=tLeft<5,g=x.createLinearGradient(bx,0,bx+bw,0);g.addColorStop(0,low?"#ff5a6e":"#8b5cff");g.addColorStop(1,low?"#ffb36b":"#ffd796");x.fillStyle=g;x.shadowColor=low?"#ff5a6e":"#c4abff";x.shadowBlur=10;
      gmRR(x,bx+bw*(1-u),40,Math.max(6,bw*u),6,3);x.fill();x.shadowBlur=0;
      x.save();x.direction="rtl";x.textAlign="center";x.font="800 11px Cairo,sans-serif";x.fillStyle=low?"#ffb3bf":"#d8d0ff";x.fillText(Math.ceil(tLeft)+" ث",bx-18,47);x.restore();
      if(combo>=2){const sc=1+comboT*.25;x.save();x.translate(W/2,70);x.scale(sc,sc);gmPill(x,"سلسلة ×"+combo,0,0,{fs:13,c:"#160f2e",bg:combo>=5?"#ffd796":"#c4abff",w:800});x.restore();}
      if(low&&!RM){const a=.18+.12*Math.sin(t*.012),vg=x.createRadialGradient(W/2,H/2,Math.min(W,H)*.35,W/2,H/2,Math.max(W,H)*.75);vg.addColorStop(0,"rgba(255,60,90,0)");vg.addColorStop(1,`rgba(255,60,90,${a})`);x.fillStyle=vg;x.fillRect(0,0,W,H);}}}
  function gotList(){const a=[...stats.got.keys()];if(!a.length)return "";
    return `<div class="gm-got" aria-label="ما اصطدته">${a.slice(0,8).map(k=>`<span><img alt="" src="${gmImg(k,40)}" width="44" height="44"><b>${GM_B[k][0]}</b>${stats.got.get(k)>1?`<small>×${stats.got.get(k)}</small>`:""}</span>`).join("")}</div>`;}
  function roundEnd(){run=false;const pc=stats.targets?stats.hit/stats.targets:0;let s=pc>=.9&&!stats.wrong?3:pc>=.7?2:pc>=.4?1:0;if(hintUsed)s=Math.min(2,s);
    res.push(s);if(s>GM.catch.stars[round]){GM.catch.stars[round]=s;gmSave();}
    if(s===3&&!stats.wrong)gmBadge("hawk");if(GM.catch.stars.every(v=>v===3))gmBadge("hunter");
    objs=[];if(round<3){const lost=[...stats.lost].filter(k=>!stats.got.has(k)).map(k=>GM_B[k][0]);
      const p=gmPanel(st,`<span class="gm-chip">انتهت الجولة ${round+1}</span><h2>اصطدت ${stats.hit} من ${stats.targets}</h2>
      <div class="gm-rstars" aria-label="${s} من 3 نجوم">${[0,1,2].map(i=>`<i class="${i<s?"on":""}" style="--d:${i*.25+.15}s">★</i>`).join("")}</div>
      ${gotList()}<p class="gm-small">${stats.wrong?"أخطأت "+stats.wrong+" "+(stats.wrong===1?"مرة":"مرات")+". ":"بلا أي خطأ! "}${stats.best>2?"أطول سلسلة: "+stats.best+". ":""}${lost.length?"فاتك: "+lost.join("، ")+". ":""}${hintUsed?"استعملت التلميح، فأعلى ما تناله في الجولة نجمتان.":""}</p>
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">الجولة التالية</button></div>`);
      for(let i=0;i<s;i++)setTimeout(()=>gmSfx("star",i),250+i*250);
      p.querySelector(".gm-go").onclick=()=>{round++;intro();};setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
    else end(false);}
  function end(dead){run=false;objs=[];const isBest=score>GM.catch.best;if(isBest){GM.catch.best=score;gmSave();}
    const st3=res.reduce((a,b)=>a+b,0);gmSfx(dead?"lose":"win");
    gmResult(st,{title:"صيد السماء",score,label:"نقطة",stars:Math.round(st3/4),best:GM.catch.best,isBest:isBest&&score>0,art:["saturn","mars","moon"],
      lines:[dead?"انتهت قلوبك في الجولة "+(round+1)+".":"أنهيت الجولات الأربع!","نجوم الجولات: "+res.map(v=>"★".repeat(v)||"—").join(" · ")],
      ask:[GM_ROUNDS[Math.min(round,3)][3]],again:()=>{round=0;score=0;lives=3;res=[];setHud();intro();}});}
  setHud();intro();last=performance.now();raf=requestAnimationFrame(loop);
  return {stop(){alive=false;cancelAnimationFrame(raf);removeEventListener("resize",onR);},pause(){if(run&&!paused&&!st.querySelector(".gm-pn")){paused=true;const p=gmPanel(st,`<h2>توقفت اللعبة</h2><div class="gm-btns"><button class="btn btn-accent gm-go" type="button">تابع</button></div>`);p.querySelector(".gm-go").onclick=()=>{p.remove();paused=false;last=performance.now();};}}};}
function gmRR(x,X,Y,w,h,r){x.beginPath();if(x.roundRect)x.roundRect(X,Y,w,h,r);else x.rect(X,Y,w,h);}

/* ================= ميزان الكون (وتحدي اليوم) ================= */
/* الميزان ذهبي يميل بقدر الفرق بين الجرمين، والكفتان تتدليان معه، وبعد كل إجابة مقارنة بالمقياس الحقيقي من الأرقام نفسها */
const SC_NAME=["القطر","جاذبية السطح","طول اليوم","البعد عن الشمس","طول السنة","الحرارة"];
const SC_ICO=['<circle cx="12" cy="12" r="8"/><path d="M5 12h14M8 9l-3 3 3 3M16 9l3 3-3 3"/>','<path d="M12 3v11M8 10l4 4 4-4M4 20h16"/>',
  '<path d="M4 17h16M7 17a5 5 0 0 1 10 0M12 6v2M6.3 9.3l1.4 1.4M17.7 9.3l-1.4 1.4"/>','<circle cx="20" cy="12" r="3"/><path d="M3 12h11" stroke-dasharray="2 3"/><circle cx="5" cy="12" r="1.6"/>',
  '<ellipse cx="12" cy="12" rx="9" ry="5"/><circle cx="12" cy="12" r="2"/><circle cx="20.5" cy="10.5" r="1.4"/>','<path d="M10 4a2 2 0 0 1 4 0v10a4 4 0 1 1-4 0z"/><path d="M12 9v7"/>'];
const scIco=p=>`<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${SC_ICO[p]}</svg>`;
function scX(r){return gmNum(r,r<10?1:0);}
/* المقارنة بالمقياس: دائرتان للقطر، وخط من الشمس للبعد، وميزان حرارة، وأشرطة لغيرها */
function scCmp(p,ks,v,fmt){const n=ks.map(k=>GM_B[k][0]),hi=v[0]>v[1]?0:1,lo=1-hi;
  if(p===5){const d=Math.abs(v[0]-v[1]),pos=t=>Math.max(0,Math.min(100,(t+240)/720*100));
    return `<div class="gm-cmp-h"><b dir="ltr">+${gmNum(d,0)}°</b><span>${n[hi]} أسخن من ${n[lo]} بنحو ${gmNum(d,0)} درجة</span></div>
      <div class="gm-thermo" role="img" aria-label="ميزان حرارة من −240 إلى 480 درجة"><i class="gm-th-bar"></i><i class="gm-th-z" style="inset-inline-start:${pos(0)}%"><small>0°</small></i>
      ${ks.map((k,j)=>`<span class="gm-th-m${j===hi?" hi":""}" style="inset-inline-start:${pos(v[j])}%"><img alt="" src="${gmImg(k,40)}" width="30" height="30"><small>${n[j]}</small></span>`).join("")}</div>`;}
  const r=v[hi]/v[lo],cap=[`قطر ${n[hi]} مقارنة بقطر ${n[lo]}`,`جاذبية ${n[hi]} مقارنة بجاذبية ${n[lo]}`,`يوم ${n[hi]} مقارنة بيوم ${n[lo]}`,`بعد ${n[hi]} عن الشمس مقارنة ببعد ${n[lo]}`,`سنة ${n[hi]} مقارنة بسنة ${n[lo]}`][p];
  const head=`<div class="gm-cmp-h"><b dir="ltr">×${scX(r)}</b><span>${cap}</span></div>`;
  if(p===0){const D=108;return head+`<div class="gm-sizes" role="img" aria-label="الجرمان بحجمهما النسبي الحقيقي">${ks.map((k,j)=>{const d=Math.max(3,D*v[j]/v[hi]);
      return `<span><i style="width:${d}px;height:${d}px"><img alt="" src="${gmImg(k,60)}"></i><small>${n[j]}</small></span>`;}).join("")}</div><p class="gm-cmp-f">بالحجم النسبي الحقيقي</p>`;}
  if(p===3)return head+`<div class="gm-dist" role="img" aria-label="البعد عن الشمس بالمقياس"><i class="gm-ds-sun"></i><i class="gm-ds-line"></i>${ks.map((k,j)=>`<span style="inset-inline-start:calc(${(v[j]/v[hi]*100).toFixed(1)}% - 4px)" class="${j===hi?"hi":""}"><img alt="" src="${gmImg(k,40)}" width="24" height="24"><small>${n[j]}</small></span>`).join("")}</div>`;
  return head+`<div class="gm-bars">${ks.map((k,j)=>`<div class="gm-br${j===hi?" hi":""}"><img alt="" src="${gmImg(k,40)}" width="26" height="26"><b>${n[j]}</b><span class="gm-br-t"><i style="--w:${Math.max(1.5,v[j]/v[hi]*100).toFixed(1)}%"></i></span><small>${fmt(v[j])}</small></div>`).join("")}</div>`;}
function gmScale(st,hud,daily){
  const today=gmDay();if(daily&&GM.daily[today]&&GM.daily[today].done){location.hash="games";return {stop(){}};}
  const rng=daily?gmRnd(gmHash("ufuq-daily-"+today)):Math.random,RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let n=0,score=0,lives=daily?99:3,streak=0,used=new Set(),busy=false,res=[],tm=0;
  const box=el("div","gm-scale"+(daily?" gm-daily-on":""));st.append(box);
  box.innerHTML=`<canvas class="gm-sc-sky" aria-hidden="true"></canvas><div class="gm-sc-in">
    <div class="gm-sc-top"><span class="gm-sc-prop"></span><span class="gm-sc-stk" aria-live="polite"></span></div>
    ${daily?`<ol class="gm-dots" aria-hidden="true">${"<li></li>".repeat(10)}</ol>`:""}
    <p class="gm-q" aria-live="polite"></p>
    <div class="gm-bal gm-sway">
      <svg class="gm-bal-svg" viewBox="0 0 320 96" aria-hidden="true"><defs>
        <linearGradient id="gsb-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1cc"/><stop offset=".5" stop-color="#ffd796"/><stop offset="1" stop-color="#b88a3e"/></linearGradient>
        <linearGradient id="gsb-p" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a5bd6"/><stop offset=".5" stop-color="#d9c8ff"/><stop offset="1" stop-color="#7a5bd6"/></linearGradient>
        <radialGradient id="gsb-o"><stop offset="0" stop-color="#ffd796" stop-opacity=".55"/><stop offset="1" stop-color="#ffd796" stop-opacity="0"/></radialGradient></defs>
        <ellipse cx="160" cy="22" rx="46" ry="30" fill="url(#gsb-o)"/>
        <path d="M156 26h8l5 62h-18z" fill="url(#gsb-p)"/><ellipse cx="160" cy="90" rx="38" ry="5" fill="#2a1f5e" stroke="#c4abff" stroke-opacity=".5"/>
        <g class="gm-arm"><path d="M58 20.5Q160 15 262 20.5V24.5Q160 21 58 24.5Z" fill="url(#gsb-g)"/>
          <path d="M96 21v4M128 19.5v4M192 19.5v4M224 21v4" stroke="#8a6526" stroke-width="1.2"/>
          <circle cx="70" cy="22" r="4.6" fill="#ffd796" stroke="#8a6526"/><circle cx="250" cy="22" r="4.6" fill="#ffd796" stroke="#8a6526"/>
          <path d="M54 22l-6-4v8zM266 22l6-4v8z" fill="#ffd796"/></g>
        <circle class="gm-bal-ring" cx="160" cy="22" r="15" fill="none" stroke="#c4abff" stroke-width="1.2" stroke-dasharray="2 4"/>
        <circle cx="160" cy="22" r="9" fill="#1d1450" stroke="#ffd796" stroke-width="2.2"/><path d="M160 16l1.6 4.4 4.4 1.6-4.4 1.6-1.6 4.4-1.6-4.4-4.4-1.6 4.4-1.6z" fill="#ffd796"/></svg>
      <div class="gm-pans"><button class="gm-pan" type="button" data-s="0"></button><span class="gm-vs" aria-hidden="true">أم</span><button class="gm-pan" type="button" data-s="1"></button></div>
    </div>
    <p class="gm-sc-tip">المس الكفة التي تظنها الجواب</p>
    <div class="gm-cmp" hidden></div>
    <div class="gm-why" hidden></div>
    <p class="gm-small gm-src">الأرقام من جدول ناسا للكواكب.</p></div>`;
  const q=box.querySelector(".gm-q"),bal=box.querySelector(".gm-bal"),pans=[...box.querySelectorAll(".gm-pan")],arm=box.querySelector(".gm-arm"),why=box.querySelector(".gm-why"),cmp=box.querySelector(".gm-cmp"),
    prop=box.querySelector(".gm-sc-prop"),stk=box.querySelector(".gm-sc-stk"),inner=box.querySelector(".gm-sc-in");
  const skyOff=gmSky(box.querySelector(".gm-sc-sky"));
  const U=()=>bal.getBoundingClientRect().width/320||1;
  const fitU=()=>bal.style.setProperty("--u",U()+"px");fitU();addEventListener("resize",fitU);
  let cur=null;
  function setHud(){hud.innerHTML=daily?`<span class="gm-h-sc">${n} / 10</span><span class="gm-h-ok">✓ ${score}</span>`:`<span class="gm-h-sc">${score}</span><span class="gm-h-lv" aria-label="${lives} محاولات باقية">${gmHearts(lives)}</span>`;
    stk.innerHTML=streak>=2?`<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2c1 4 5 5.5 5 11a5 5 0 0 1-10 0c0-2.4 1.2-4 2.6-5-.2 2 .6 3.4 1.8 3.8C11 9 10.2 5.6 12 2z" fill="currentColor"/></svg> سلسلة ${streak}`:"";
    stk.classList.toggle("on",streak>=2);stk.classList.toggle("hot",streak>=5);}
  function tilt(deg){const u=U(),dy=90*u*Math.sin(deg*Math.PI/180);arm.style.transform=`rotate(${deg}deg)`;pans[0].style.transform=`translateY(${dy}px)`;pans[1].style.transform=`translateY(${-dy}px)`;}
  function next(){if(daily&&n>=10){end();return;}clearTimeout(tm);
    cur=gmPick(rng,daily?Math.floor(n*1.4):score,used);n++;busy=false;why.hidden=true;why.replaceChildren();cmp.hidden=true;cmp.replaceChildren();
    bal.classList.add("gm-sway");box.classList.remove("gm-ans");arm.style.transform="";pans.forEach(b=>b.style.transform="");
    const P=GM_P[cur.p];q.textContent=P[0];prop.innerHTML=scIco(cur.p)+" "+SC_NAME[cur.p];box.dataset.p=cur.p;
    [cur.a,cur.b].forEach((k,i)=>{const b=pans[i];b.className="gm-pan";b.disabled=false;b.innerHTML=`<span class="gm-pan-orb"><img alt="" src="${gmImg(k)}" width="104" height="104"></span><strong>${GM_B[k][0]}</strong><span class="gm-val" aria-live="polite"></span>`;
      b.setAttribute("aria-label",GM_B[k][0]);});
    if(!RM){q.classList.remove("gm-qin");void q.offsetWidth;q.classList.add("gm-qin");pans.forEach(b=>{b.classList.add("gm-in");});}
    setHud();inner.scrollTop=0;}
  function sparks(b,col){if(RM)return;const r=b.getBoundingClientRect(),o=box.getBoundingClientRect();for(let i=0;i<18;i++){const s=el("i","gm-spark");const a=Math.random()*Math.PI*2,d=40+Math.random()*70;
    s.style.cssText=`left:${r.left-o.left+r.width/2}px;top:${r.top-o.top+r.height*.36}px;--dx:${Math.cos(a)*d}px;--dy:${Math.sin(a)*d}px;background:${col}`;box.append(s);setTimeout(()=>s.remove(),900);}}
  function count(sp,v,fmt){if(RM){sp.textContent=fmt(v);return;}const t0=performance.now(),D=650;const step=t=>{const u=Math.min(1,(t-t0)/D),e=1-Math.pow(1-u,3),w=v*e;sp.textContent=u<1?fmt(Math.abs(v)>=100?Math.round(w):Math.round(w*10)/10):fmt(v);if(u<1&&api.alive)requestAnimationFrame(step);};requestAnimationFrame(step);}
  function pick(i){if(busy||!cur)return;busy=true;gmAudio();const P=GM_P[cur.p],ks=[cur.a,cur.b],v=ks.map(k=>GM_FS[k][P[1]]),win=v[0]>v[1]?0:1,ok=i===win;
    bal.classList.remove("gm-sway");
    box.classList.add("gm-ans");pans.forEach((b,j)=>{b.disabled=true;b.classList.remove("gm-in");b.classList.add(j===win?"gm-w":"gm-l");if(j===i)b.classList.add(ok?"gm-ok":"gm-no");count(b.querySelector(".gm-val"),v[j],P[2]);});
    /* الذراع يميل نحو الأكبر، بقدر الفرق */
    const r=cur.p===5?Math.abs(v[0]-v[1])/60+1:Math.max(v[0],v[1])/Math.min(v[0],v[1]),mag=Math.min(13,5+8*Math.min(1,Math.log(r)/Math.log(30)));tilt(win===0?mag:-mag);
    res.push(ok?1:0);if(daily){const d=box.querySelectorAll(".gm-dots li")[n-1];if(d)d.className=ok?"ok":"no";}
    if(ok){score++;streak++;gmSfx("ok",Math.min(7,streak-1));gmVib(12);sparks(pans[win],streak>=5?"#ffd796":"#c4abff");if(!daily&&score>=10)gmBadge("scale10");if(!daily&&score>=25)gmBadge("scale25");}
    else{streak=0;lives--;gmSfx("bad");gmVib([30,40,30]);const b=pans[i];b.classList.remove("gm-shk");void b.offsetWidth;if(!RM)b.classList.add("gm-shk");}
    setHud();
    cmp.innerHTML=scCmp(cur.p,ks,v,P[2]);cmp.hidden=false;
    const k2=[cur.p,...ks.slice().sort()].join("|"),sw=GM_WHY[k2],gi=ks.some(k=>GM_B[k][1]==="giant"),note=sw?sw[0]:(cur.p===1||cur.p===5)&&!gi?"":P[5]||"";
    if(!ok||sw){why.hidden=false;why.append(el("p",null,(ok?"صح! ":"الجواب: "+GM_B[ks[win]][0]+". ")+note));
      const b=gmAskBtn(sw?sw[1]:P[3]);if(b)why.append(b);
      const go=el("button","btn btn-accent gm-next",(!daily&&lives<=0)||(daily&&n>=10)?"النتيجة":"التالي");go.type="button";go.onclick=()=>{if(!daily&&lives<=0)end();else next();};why.append(go);setTimeout(()=>go.focus({preventScroll:true}),40);}
    else tm=setTimeout(()=>{if(api.alive)next();},1900);}
  pans.forEach((b,i)=>b.onclick=()=>pick(i));
  function end(){busy=true;clearTimeout(tm);
    if(daily){const prev=GM.daily[gmDay(-1)],dd={done:true,score,res};GM.daily[today]=dd;GM.dstreak=prev&&prev.done?(GM.dstreak||1)+1:1;
      for(const d of Object.keys(GM.daily))if(d<gmDay(-14))delete GM.daily[d];gmSave();gmBadge("daily");if(GM.dstreak>=3)gmBadge("daily3");
      gmSfx(score>=7?"win":"lose");
      const p=gmResult(st,{title:"تحدي اليوم",score,label:"من 10",stars:score>=10?3:score>=8?2:score>=5?1:0,best:score,isBest:false,art:["saturn","earth","moon"],grid:res.map(r=>r?"🟪":"⬛").join(""),
        lines:["التحدي القادم بعد منتصف الليل بتوقيت السعودية."],ask:["K340"],againLabel:"العب «ميزان الكون»",again:()=>{location.hash="games-scale";},
        shareText:"تحدي أفق اليومي · "+gmDayName(today)+"\n"+res.map(r=>r?"🟪":"⬛").join("")+"\n"+score+" من 10"});
      p.querySelector(".gm-bst").textContent=res.map(r=>r?"🟪":"⬛").join("");return;}
    const isBest=score>GM.scale.best;if(isBest){GM.scale.best=score;gmSave();}gmSfx("lose");
    gmResult(st,{title:"ميزان الكون",score,label:"إجابة صحيحة",stars:score>=25?3:score>=15?2:score>=8?1:0,best:GM.scale.best,isBest:isBest&&score>0,art:["jupiter","earth","venus"],
      lines:["النجوم: 8 إجابات لنجمة، و15 لنجمتين، و25 لثلاث."],ask:["K340","K344"],again:()=>{n=0;score=0;lives=3;streak=0;used=new Set();res=[];const p=st.querySelector(".gm-pn");if(p)p.remove();next();}});}
  next();
  const api={alive:true,stop(){api.alive=false;clearTimeout(tm);skyOff();removeEventListener("resize",fitU);},pause(){}};return api;}

/* ================= مقلاع الجاذبية ================= */
/* لكل مرحلة سماء: [أعلى، أسفل، ألوان السدم...] */
const SL_PAL=[["#0b0630","#1c0b3e","#c45cff","#4fd8ff"],["#030f2c","#081f48","#4f7dff","#7ee0ff"],["#10061f","#2a0f3d","#e8b86b","#ff9ad6"],
  ["#020c1c","#06223c","#4fa3ff","#8b5cff"],["#1a0905","#2c0f0a","#ffb347","#ff6f5a"],["#0a0420","#1d0c40","#ff6fae","#8b5cff"]];
const SL_COL={mars:"#d4643a",neptune:"#4f7dff",saturn:"#e3c48a",uranus:"#8fe3e8",earth:"#4fa3ff",moon:"#c9c9c9",jupiter:"#e0b088",venus:"#f2d49a"};
/* خريطة المرحلة الصغيرة في لوحة البداية */
function slMap(L){const b=L.b.map(o=>{const c=SL_COL[o.k]||"#c4abff",[px,py]=slPos(o,0);
    const orb=o.mv&&o.mv[0]==="orb"?`<circle cx="${o.mv[1]}" cy="${o.mv[2]}" r="${o.mv[3]}" fill="none" stroke="rgba(255,255,255,.3)" stroke-width="2" stroke-dasharray="5 7"/>`:"";
    const lin=o.mv&&o.mv[0]==="lin"?`<path d="M14 ${o.mv[2]}H346" stroke="rgba(255,215,150,.5)" stroke-width="2" stroke-dasharray="6 9"/>`:"";
    return orb+lin+`<circle cx="${o.mv&&o.mv[0]==="lin"?180:px}" cy="${py}" r="${o.r}" fill="${c}"/>`;}).join("");
  return `<svg class="gm-slmap" viewBox="0 0 360 600" aria-hidden="true"><rect width="360" height="600" rx="26" fill="#0b0822" stroke="rgba(196,171,255,.35)" stroke-width="3"/>${L.sun?'<circle cx="180" cy="900" r="360" fill="#ffb347" opacity=".45"/>':""}${b}
    <circle cx="${L.g[0]}" cy="${L.g[1]}" r="${L.g[2]}" fill="none" stroke="#ffd796" stroke-width="5" stroke-dasharray="10 8"/><circle cx="${L.s[0]}" cy="${L.s[1]}" r="10" fill="#fff"/></svg>`;}
/* شبكة الزمكان: نقاط شبكة تنسحب نحو كل جرم بقدر جاذبيته (رسم توضيحي، لا حساب نسبية حقيقي) */
function slGrid(L,bt){const step=24,x0=-48,y0=-48,nx=Math.ceil((SL_W+96)/step)+1,ny=Math.ceil((SL_H+96)/step)+1,G=new Float32Array(nx*ny*2);
  const bs=L.b.map(o=>{const p=slPos(o,bt);return [p[0],p[1],Math.sqrt(o.mu)/40];});
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const px=x0+i*step,py=y0+j*step;let dx=0,dy=0;
    for(const [bx,by,m] of bs){const ex=bx-px,ey=by-py,d=Math.hypot(ex,ey)||1;const s=Math.min(m*2*Math.exp(-d/(m*4.6)),d*.82);dx+=ex/d*s;dy+=ey/d*s;}
    if(L.sun)dy+=30*Math.exp(-(SL_H-py)/260);
    G[(j*nx+i)*2]=px+dx;G[(j*nx+i)*2+1]=py+dy;}
  return {G,nx,ny};}
function gmSling(st,hud){
  const cv=el("canvas","gm-cv");cv.setAttribute("aria-label","ساحة مقلاع الجاذبية: اسحب المسبار للخلف وأفلته");st.append(cv);
  const x=cv.getContext("2d"),dpr=Math.min(2,devicePixelRatio||1),RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,S=1,ox=0,oy=0,raf=0,alive=true,last=0,clock=0,lv=Math.max(0,GM.sling.stars.findIndex(s=>!s));if(lv<0)lv=0;
  let L=null,tries=0,hinted=false,drag=null,shot=null,trail=[],boom=[],rings=[],state="aim",paused=false,bgc=null,grid=null,warp=0;
  let bg=[];
  function size(){const r=st.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";x.setTransform(dpr,0,0,dpr,0,0);
    S=Math.min(W/SL_W,H/SL_H);ox=(W-SL_W*S)/2;oy=(H-SL_H*S)/2;bg=gmStarfield(5+lv,W,H,1700);bgc=null;}
  size();const onR=()=>size();addEventListener("resize",onR);
  const toW=(px,py)=>[(px-ox)/S,(py-oy)/S];
  function paintBg(){const [c,b]=gmCanvas(W,H,dpr),R=gmRnd(gmHash("sling-"+lv));gmSpacePaint(b,W,H,R,SL_PAL[lv%SL_PAL.length]);
    gmGalaxy(b,W*(.15+R()*.7),H*(.12+R()*.3),Math.min(W,H)*(.08+R()*.05),(R()-.5)*.8,SL_PAL[lv%SL_PAL.length][2]);
    if(L.sun){const cx=ox+180*S,cy=oy+(SL_H+150)*S,r=260*S,g=b.createRadialGradient(cx,cy,r*.3,cx,cy,r*2.2);g.addColorStop(0,"rgba(255,230,150,.95)");g.addColorStop(.3,"rgba(255,160,60,.45)");g.addColorStop(1,"rgba(255,110,40,0)");b.fillStyle=g;b.fillRect(0,0,W,H);
      b.save();b.globalCompositeOperation="screen";for(let i=0;i<40;i++){const a=Math.PI*(1.1+R()*.8),rr=r*(.9+R()*.25);b.strokeStyle=`rgba(255,${150+R()*80|0},70,${.1+R()*.25})`;b.lineWidth=(1+R()*2)*S;b.beginPath();b.arc(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr,r*(.06+R()*.1),a-1.6,a+1.6);b.stroke();}b.restore();}
    bgc=c;}
  function setHud(){hud.innerHTML=`<span class="gm-h-ok">مرحلة</span><span class="gm-h-sc">${lv+1}/${SL_LV.length}</span><span class="gm-h-ok">محاولة ${tries+1}</span>`;hud.setAttribute("aria-label","المرحلة "+(lv+1)+" من "+SL_LV.length+"، المحاولة "+(tries+1));}
  function intro(){L=SL_LV[lv];tries=0;hinted=false;state="intro";shot=null;trail=[];drag=null;rings=[];bgc=null;grid=null;if(hb){hb.remove();hb=null;}bg=gmStarfield(5+lv,W,H,1700);setHud();
    const p=gmPanel(st,`<div class="gm-slhead">${slMap(L)}<div><span class="gm-chip">المرحلة ${lv+1} من ${SL_LV.length}</span><h2>${L.n}</h2></div></div><p>${L.tip}</p>
      ${lv===4?`<p class="gm-small">${gmKb("K339").split(".").slice(0,2).join(".")}.</p>`:`<p class="gm-small">الخطوط المنحنية في الخلفية ترسم قوة الجاذبية: كلما غاصت حول الجرم كان شدّه أقوى.</p>`}
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">جاهز</button>${lv>0||GM.sling.stars[0]?'<button class="btn gm-pick" type="button">اختر مرحلة</button>':""}</div>`,"gm-pn-sling");
    p.querySelector(".gm-go").onclick=()=>{p.remove();state="aim";};
    const pk=p.querySelector(".gm-pick");if(pk)pk.onclick=()=>gmLevels(st,SL_LV.map(l=>l.n),GM.sling.stars,i=>{lv=i;intro();});
    setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
  /* التحكم: اسحب من المسبار (أو من أي مكان قريب) للخلف، والسرعة عكس اتجاه السحب */
  const MAXD=120;
  function vel(){if(!drag)return null;const vm=L.vmax||SL_VMAX;let dx=drag.sx-drag.x,dy=drag.sy-drag.y;const d=Math.hypot(dx,dy);if(d<6)return null;const k=Math.min(1,d/MAXD)*vm/d;return [dx*k,dy*k,Math.min(1,d/MAXD)];}
  cv.addEventListener("pointerdown",ev=>{if(state!=="aim"||paused)return;gmAudio();const b=cv.getBoundingClientRect(),p=toW(ev.clientX-b.left,ev.clientY-b.top);
    drag={sx:L.s[0],sy:L.s[1],x:p[0],y:p[1],id:ev.pointerId};
    if(Math.hypot(p[0]-L.s[0],p[1]-L.s[1])>90){drag.sx=p[0];drag.sy=p[1];}
    cv.setPointerCapture(ev.pointerId);ev.preventDefault();});
  cv.addEventListener("pointermove",ev=>{if(!drag||ev.pointerId!==drag.id)return;const b=cv.getBoundingClientRect(),p=toW(ev.clientX-b.left,ev.clientY-b.top);
    const prev=vel();drag.x=p[0];drag.y=p[1];const v=vel();if(v&&(!prev||Math.round(v[2]*10)!==Math.round(prev[2]*10)))gmSfx("tick");});
  cv.addEventListener("pointerup",ev=>{if(!drag||ev.pointerId!==drag.id)return;const v=vel();drag=null;if(!v)return;launch(v[0],v[1]);});
  cv.addEventListener("pointercancel",()=>{drag=null;});
  let kAng=-90,kPow=.6;
  cv.tabIndex=0;cv.addEventListener("keydown",ev=>{if(state!=="aim")return;const m={ArrowLeft:[-3,0],ArrowRight:[3,0],ArrowUp:[0,.05],ArrowDown:[0,-.05]}[ev.key];
    if(m){ev.preventDefault();kAng=Math.max(-178,Math.min(-2,kAng+m[0]));kPow=Math.max(.15,Math.min(1,kPow+m[1]));const a=kAng*Math.PI/180;drag={sx:L.s[0],sy:L.s[1],x:L.s[0]-Math.cos(a)*kPow*MAXD,y:L.s[1]-Math.sin(a)*kPow*MAXD,id:-1,key:1};}
    else if((ev.key===" "||ev.key==="Enter")&&drag&&drag.key){ev.preventDefault();const v=vel();drag=null;if(v)launch(v[0],v[1]);}});
  function launch(vx,vy){state="fly";gmSfx("launch");gmVib(15);const t0=clock;shot={o:slSim(L,vx,vy,t0,SL_TMAX,2),t:0,t0,v0:Math.hypot(vx,vy)};trail=[];rings.push({x:L.s[0],y:L.s[1],r:10,l:1,c:"#ffd796"});}
  function finish(){const o=shot.o;
    if(o.loops)gmBadge("loop");
    if(o.res==="win"){state="won";warp=1;gmSfx("gate");gmVib(40);const s=Math.min(hinted?2:3,tries===0?3:tries<=2?2:1);
      if(s>GM.sling.stars[lv]){GM.sling.stars[lv]=s;gmSave();}
      gmBadge("orbit1");if(lv===4)gmBadge("assist");if(GM.sling.stars.every(v=>v>0))gmBadge("sling");
      burst(L.g[0],L.g[1],"#ffd796",44);rings.push({x:L.g[0],y:L.g[1],r:L.g[2],l:1,c:"#ffd796"},{x:L.g[0],y:L.g[1],r:L.g[2]*.6,l:1.3,c:"#c4abff"});
      setTimeout(()=>{if(!alive)return;const last=lv===SL_LV.length-1;
        const p=gmResult(st,{title:"مقلاع الجاذبية · "+L.n,score:lv+1,label:"المرحلة",stars:s,max:3,best:lv+1,isBest:false,art:[SL_LV[lv].b[0].k,"saturn","moon"],
          lines:[tries===0?"من أول محاولة!":"وصلت في المحاولة "+(tries+1)+".",o.vmax>(L.vmax||SL_VMAX)*1.08?"أسرع سرعة بلغها المسبار: "+Math.round(o.vmax)+"، أي أسرع من إطلاقك بفضل الجاذبية.":"",
            hinted?"استعملت التلميح، فأعلى ما تناله نجمتان.":"",s<3?"للنجوم الثلاث: صل من أول محاولة.":""].filter(Boolean),
          ask:lv>=4?["K339"]:[],againLabel:last?"العب المراحل من جديد":"المرحلة التالية",
          again:()=>{lv=last?0:lv+1;const pn=st.querySelector(".gm-pn");if(pn)pn.remove();intro();},
          shareText:"أنهيت المرحلة "+(lv+1)+" «"+L.n+"» في «مقلاع الجاذبية» بـ"+s+" "+(s===1?"نجمة":"نجوم")+" في صالة ألعاب أفق. تقدر؟"});
        p.querySelector(".gm-bst").textContent=GM.sling.stars.filter(Boolean).length+" من "+SL_LV.length+" مراحل منتهية";
        if(s<3){const r=el("button","btn gm-retry","أعد المرحلة للنجوم الثلاث");r.type="button";r.onclick=()=>{const pn=st.querySelector(".gm-pn");if(pn)pn.remove();intro();};p.querySelector(".gm-btns").append(r);}},RM?200:1100);}
    else{tries++;setHud();state="aim";
      if(o.res==="hit"){burst(o.x,o.y,"#ff8a5a",34);rings.push({x:o.x,y:o.y,r:6,l:1,c:"#ff8a5a"});gmSfx("boom");gmVib([40,30,40]);}else gmSfx("bad");
      const msg=o.res==="hit"?"اصطدم المسبار بـ"+GM_B[o.hitK][0]+".":o.res==="out"?"خرج المسبار من الساحة.":"نفد وقت الرحلة.";
      flash(msg+(tries===2&&!hinted?" جرّب التلميح.":""));
      if(tries>=2&&!hinted)showHintBtn();}}
  let flashT=0,flashM="";function flash(m){flashM=m;flashT=2.6;}
  let hb=null;function showHintBtn(){if(hb)return;hb=el("button","gm-hintfab","تلميح: أرني الطريق كاملًا");hb.type="button";st.append(hb);
    hb.onclick=()=>{hinted=true;hb.remove();hb=null;flash("صار الخط المنقط يريك الطريق كله. النجوم القصوى صارت نجمتين.");};}
  function burst(wx,wy,col,n){if(RM)n=6;for(let i=0;i<n;i++){const a=Math.random()*7,v=60+Math.random()*160;boom.push({x:wx,y:wy,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:1,c:col});}}
  function loop(t){if(!alive)return;const dt=Math.min(.05,(t-last)/1000)||0;last=t;
    if(!paused){if(state==="aim"||state==="intro")clock+=dt;
      if(state==="fly"&&shot){shot.t+=dt*(RM?1.4:1);const n=Math.min(shot.o.pts.length/2-1,Math.floor(shot.t/(SL_DT*2)));trail=shot.o.pts.slice(0,(n+1)*2);if(n>=shot.o.pts.length/2-1){finish();}}
      for(const b of boom){b.x+=b.vx*dt;b.y+=b.vy*dt;b.vx*=.95;b.vy*=.95;b.l-=dt*1.2;}boom=boom.filter(b=>b.l>0);
      for(const r of rings){r.r+=dt*70;r.l-=dt*1.5;}rings=rings.filter(r=>r.l>0);if(warp>0)warp=Math.max(0,warp-dt*1.2);
      if(flashT>0)flashT-=dt;}
    draw(t);raf=requestAnimationFrame(loop);}
  function draw(t){x.setTransform(dpr,0,0,dpr,0,0);
    if(!L){x.clearRect(0,0,W,H);return;}if(!bgc)paintBg();x.drawImage(bgc,0,0,W,H);gmDrawStars(x,bg,t,RM,.85);
    x.setTransform(dpr*S,0,0,dpr*S,dpr*ox,dpr*oy);
    const bt=state==="fly"&&shot?shot.t0+shot.t:clock;
    /* شبكة الزمكان (تُحسب مرة للمراحل الثابتة، وكل إطار إن تحرك جرم) */
    if(!grid||L.b.some(o=>o.mv))grid=slGrid(L,bt);
    {const {G,nx,ny}=grid;x.lineWidth=1/S;x.strokeStyle="rgba(170,140,255,.13)";x.beginPath();
      for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const k=(j*nx+i)*2;i?x.lineTo(G[k],G[k+1]):x.moveTo(G[k],G[k+1]);}
      for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const k=(j*nx+i)*2;j?x.lineTo(G[k],G[k+1]):x.moveTo(G[k],G[k+1]);}x.stroke();}
    /* الأجرام: هالة ومسار */
    for(const o of L.b){const [bx,by]=slPos(o,bt),c=SL_COL[o.k]||"#c4abff";
      const hg=x.createRadialGradient(bx,by,o.r*.8,bx,by,o.r*2.4);hg.addColorStop(0,gmA2(c,.32));hg.addColorStop(1,gmA2(c,0));x.fillStyle=hg;x.beginPath();x.arc(bx,by,o.r*2.4,0,7);x.fill();
      if(o.mv&&o.mv[0]==="orb"){x.strokeStyle="rgba(255,255,255,.12)";x.lineWidth=1.2/S;x.setLineDash([3,6]);x.beginPath();x.arc(o.mv[1],o.mv[2],o.mv[3],0,7);x.stroke();x.setLineDash([]);}
      if(o.mv&&o.mv[0]==="lin"){x.strokeStyle="rgba(255,215,150,.45)";x.lineWidth=1.6;const dir=Math.sign(o.mv[3]);x.beginPath();x.moveTo(bx-dir*(o.r+14),by);x.lineTo(bx-dir*(o.r+50),by);x.stroke();
        x.beginPath();x.moveTo(bx+dir*(o.r+10),by);x.lineTo(bx+dir*(o.r+24),by);x.moveTo(bx+dir*(o.r+17),by-6);x.lineTo(bx+dir*(o.r+24),by);x.lineTo(bx+dir*(o.r+17),by+6);x.stroke();}
      const k=Math.ceil(dpr*S)||1,s=gmSprite(o.k,o.r,k),sw=s.width/k;x.drawImage(s,bx-sw/2,by-sw/2,sw,sw);}
    /* البوابة: ثقب دودي بحلقات تدور وغبار ينسحب إلى داخله */
    {const [gx,gy,gr]=L.g,T=RM?0:t*.001;x.save();x.translate(gx,gy);const sc=1+warp*.35;x.scale(sc,sc);
      const core=x.createRadialGradient(0,0,0,0,0,gr*2);core.addColorStop(0,"rgba(6,2,22,.96)");core.addColorStop(.36,"rgba(70,24,140,.75)");core.addColorStop(.52,"rgba(255,215,150,.32)");core.addColorStop(.7,"rgba(196,171,255,.14)");core.addColorStop(1,"rgba(196,171,255,0)");
      x.fillStyle=core;x.beginPath();x.arc(0,0,gr*2,0,7);x.fill();
      for(let i=0;i<26;i++){const u=((i/26)+T*.32)%1,rr=gr*(1.8-1.55*u),a=i*2.4+T*2.4+u*3.2;x.globalAlpha=Math.sin(u*Math.PI)*.95;x.fillStyle=i%3?"#c4abff":"#ffd796";x.beginPath();x.arc(Math.cos(a)*rr,Math.sin(a)*rr,1+u*1.3,0,7);x.fill();}x.globalAlpha=1;
      x.rotate(T*1.2);x.strokeStyle="#ffd796";x.lineWidth=2.6;x.setLineDash([10,7]);x.beginPath();x.arc(0,0,gr,0,7);x.stroke();
      x.rotate(-T*2.6);x.setLineDash([3,8]);x.strokeStyle="rgba(196,171,255,.9)";x.lineWidth=1.5;x.beginPath();x.arc(0,0,gr*1.3,0,7);x.stroke();x.setLineDash([]);
      x.strokeStyle="rgba(255,154,214,.75)";x.lineWidth=1.4;x.beginPath();x.arc(0,0,gr*.64,0,Math.PI*1.3);x.stroke();x.restore();}
    /* منصة الإطلاق */
    if(state!=="fly"&&state!=="won"){x.save();x.translate(L.s[0],L.s[1]);x.rotate(RM?0:t*.0008);x.strokeStyle="rgba(255,215,150,.55)";x.lineWidth=1.4;x.setLineDash([4,5]);x.beginPath();x.arc(0,0,20,0,7);x.stroke();x.setLineDash([]);
      x.strokeStyle="rgba(196,171,255,.35)";x.beginPath();x.arc(0,0,28,0,7);x.stroke();x.restore();}
    /* الخط المنقط: بداية الطريق المتوقع، أو كله مع التلميح */
    const v=state==="aim"?vel():null;
    if(v){const pr=slSim(L,v[0],v[1],clock,hinted?7:(lv===4?1.6:.9),6),p=pr.pts;x.fillStyle="rgba(244,241,255,.9)";
      for(let i=0;i<p.length;i+=2){const a=1-i/p.length*.85;x.globalAlpha=a;x.beginPath();x.arc(p[i],p[i+1],2,0,7);x.fill();}x.globalAlpha=1;
      const tx=L.s[0]-v[0]/(L.vmax||SL_VMAX)*MAXD,ty=L.s[1]-v[1]/(L.vmax||SL_VMAX)*MAXD;
      x.strokeStyle="rgba(255,215,150,.85)";x.lineWidth=2.4;x.beginPath();x.moveTo(L.s[0]-12,L.s[1]+6);x.lineTo(tx,ty);x.lineTo(L.s[0]+12,L.s[1]+6);x.stroke();
      x.fillStyle="#ffd796";x.beginPath();x.arc(tx,ty,3.4,0,7);x.fill();
      x.setTransform(dpr,0,0,dpr,0,0);gmPill(x,Math.round(v[2]*100)+"%",ox+L.s[0]*S,oy+(L.s[1]+36)*S,{fs:12,c:"#ffd796",line:"rgba(255,215,150,.4)"});x.setTransform(dpr*S,0,0,dpr*S,dpr*ox,dpr*oy);}
    /* الأثر المتوهج */
    if(trail.length>3){x.save();x.globalCompositeOperation="lighter";x.lineCap="round";x.lineJoin="round";const n=trail.length/2;
      for(let i=1;i<n;i++){const a=i/n;x.strokeStyle=`rgba(150,110,255,${.1+.45*a})`;x.lineWidth=2+5*a;x.beginPath();x.moveTo(trail[i*2-2],trail[i*2-1]);x.lineTo(trail[i*2],trail[i*2+1]);x.stroke();}
      for(let i=1;i<n;i++){const a=i/n;x.strokeStyle=`rgba(255,226,170,${.2+.7*a})`;x.lineWidth=.8+1.4*a;x.beginPath();x.moveTo(trail[i*2-2],trail[i*2-1]);x.lineTo(trail[i*2],trail[i*2+1]);x.stroke();}x.restore();}
    let px=L.s[0],py=L.s[1],ang=-Math.PI/2,sp=0;
    if(state==="fly"&&trail.length>=4){px=trail[trail.length-2];py=trail[trail.length-1];ang=Math.atan2(py-trail[trail.length-3],px-trail[trail.length-4]);sp=Math.hypot(px-trail[trail.length-4],py-trail[trail.length-3])/(SL_DT*2);}
    else if(v)ang=Math.atan2(v[1],v[0]);
    if(state!=="won"){x.save();x.translate(px,py);x.rotate(ang+Math.PI/2);
      if(state==="fly"&&!RM){const fl=12+Math.random()*8+Math.min(14,sp/30);const fg=x.createLinearGradient(0,8,0,8+fl);fg.addColorStop(0,"rgba(255,240,200,.95)");fg.addColorStop(.4,"rgba(255,170,90,.8)");fg.addColorStop(1,"rgba(255,90,60,0)");x.fillStyle=fg;x.beginPath();x.moveTo(-3.4,8);x.lineTo(0,8+fl);x.lineTo(3.4,8);x.fill();}
      x.shadowColor="#c4abff";x.shadowBlur=12;gmProbe(x,1,false,t/1000);x.restore();}
    for(const r of rings){x.globalAlpha=Math.max(0,Math.min(1,r.l));x.strokeStyle=r.c;x.lineWidth=2.2*r.l+.4;x.beginPath();x.arc(r.x,r.y,r.r,0,7);x.stroke();}
    for(const b of boom){x.globalAlpha=Math.max(0,b.l);x.fillStyle=b.c;x.beginPath();x.arc(b.x,b.y,2.2,0,7);x.fill();}x.globalAlpha=1;
    x.setTransform(dpr,0,0,dpr,0,0);
    if(state==="fly"&&sp){const boost=shot&&sp>shot.v0*1.08;gmPill(x,"السرعة "+Math.round(sp)+(boost?" · الجاذبية تسرّعك":""),W/2,22,{fs:12,c:boost?"#160f2e":"#d8d0ff",bg:boost?"#ffd796":"rgba(11,8,34,.72)",w:boost?800:700});}
    if(warp>0){x.fillStyle=`rgba(255,240,210,${warp*.35})`;x.fillRect(0,0,W,H);}
    if(flashT>0){x.globalAlpha=Math.min(1,flashT);gmPill(x,flashM,W/2,H-46,{fs:14,c:"#ffd796",bg:"rgba(11,8,34,.86)"});x.globalAlpha=1;}
    if(state==="aim"&&!v&&tries===0&&lv===0){x.globalAlpha=.55+.35*Math.sin(t*.004);gmPill(x,"اسحب المسبار للأسفل ثم أفلته",W/2,oy+(L.s[1]+50)*S,{fs:14});x.globalAlpha=1;}}
  setHud();intro();last=performance.now();raf=requestAnimationFrame(loop);
  return {stop(){alive=false;cancelAnimationFrame(raf);removeEventListener("resize",onR);},pause(){if(paused||st.querySelector(".gm-pn"))return;paused=true;const p=gmPanel(st,`<h2>توقفت اللعبة</h2><div class="gm-btns"><button class="btn btn-accent gm-go" type="button">تابع</button></div>`);p.querySelector(".gm-go").onclick=()=>{p.remove();paused=false;last=performance.now();};}};}

/* ---------- رسوم بطاقات الألعاب الثلاث في الصالة، بمستوى بطاقات 3.11 ---------- */
function gmCardArt3(k){
  if(k==="catch")return `<svg viewBox="0 0 200 120"><defs><radialGradient id="gc3-sun" cx="1" cy="0" r="1"><stop offset="0" stop-color="#ffd35a" stop-opacity=".7"/><stop offset=".45" stop-color="#ff8a2a" stop-opacity=".18"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>
    <radialGradient id="gc3-m" cx=".35" cy=".35"><stop offset="0" stop-color="#ffc49a"/><stop offset=".6" stop-color="#d4643a"/><stop offset="1" stop-color="#5e1a0c"/></radialGradient>
    <radialGradient id="gc3-s" cx=".4" cy=".35"><stop offset="0" stop-color="#fbeac4"/><stop offset=".7" stop-color="#d6ae6e"/><stop offset="1" stop-color="#5b3e1c"/></radialGradient>
    <radialGradient id="gc3-e" cx=".35" cy=".35"><stop offset="0" stop-color="#bfe6ff"/><stop offset=".6" stop-color="#2f74d8"/><stop offset="1" stop-color="#0f2f74"/></radialGradient>
    <linearGradient id="gc3-t" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d6ccff" stop-opacity=".45"/><stop offset="1" stop-color="#d6ccff" stop-opacity="0"/></linearGradient></defs>
    <rect width="200" height="120" fill="url(#gc3-sun)"/><circle cx="214" cy="-14" r="40" fill="#ffd35a" opacity=".9"/>
    <g stroke="rgba(230,224,255,.25)" stroke-width="1" stroke-linecap="round"><path d="M20 30l4-12M58 100l4-12M120 112l4-12M176 92l4-12M96 14l4-12"/></g>
    <g class="gm-fly2"><path d="M128 76h52" stroke="url(#gc3-t)" stroke-width="24" stroke-linecap="round"/><ellipse cx="128" cy="76" rx="30" ry="7" fill="none" stroke="#e8cf9c" stroke-width="2.4" opacity=".8" transform="rotate(-14 128 76)"/><circle cx="128" cy="76" r="15" fill="url(#gc3-s)"/><path d="M100 82a30 7 -14 0 0 56 -12" fill="none" stroke="#f0dcae" stroke-width="2.4" transform="rotate(-2 128 76)"/></g>
    <g class="gm-fly1"><path d="M40 36h34" stroke="url(#gc3-t)" stroke-width="16" stroke-linecap="round"/><circle cx="40" cy="36" r="10" fill="url(#gc3-m)"/></g>
    <g class="gm-fly3"><path d="M84 62h22" stroke="url(#gc3-t)" stroke-width="12" stroke-linecap="round"/><circle cx="84" cy="62" r="7" fill="url(#gc3-e)"/></g>
    <g class="gm-cross" stroke="#ffd796" stroke-width="2" fill="none"><circle cx="40" cy="36" r="17"/><circle cx="40" cy="36" r="23" stroke-dasharray="3 5" opacity=".6"/><path d="M40 10v8M40 54v8M14 36h8M58 36h8"/></g>
    <circle cx="40" cy="36" r="27" fill="none" stroke="#c4abff" stroke-width="1.2" class="gm-pulse"/></svg>`;
  if(k==="scale")return `<svg viewBox="0 0 200 120"><defs><linearGradient id="gs3-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1cc"/><stop offset=".5" stop-color="#ffd796"/><stop offset="1" stop-color="#b88a3e"/></linearGradient>
    <radialGradient id="gs3-j" cx=".4" cy=".35"><stop offset="0" stop-color="#f6e6cc"/><stop offset=".7" stop-color="#c49a72"/><stop offset="1" stop-color="#6b4424"/></radialGradient>
    <radialGradient id="gs3-e" cx=".35" cy=".35"><stop offset="0" stop-color="#bfe6ff"/><stop offset=".6" stop-color="#2f74d8"/><stop offset="1" stop-color="#0f2f74"/></radialGradient>
    <radialGradient id="gs3-o"><stop offset="0" stop-color="#ffd796" stop-opacity=".5"/><stop offset="1" stop-color="#ffd796" stop-opacity="0"/></radialGradient></defs>
    <ellipse cx="100" cy="26" rx="60" ry="34" fill="url(#gs3-o)"/><path d="M97 28h6l5 78H92z" fill="#a98bff" opacity=".85"/><ellipse cx="100" cy="108" rx="30" ry="4" fill="#2a1f5e" stroke="#c4abff" stroke-opacity=".5"/>
    <g class="gm-tilt" style="transform-origin:100px 26px"><path d="M30 24Q100 20 170 24v4Q100 25 30 28z" fill="url(#gs3-g)"/>
      <path d="M38 26L22 68M38 26L54 68M162 26L146 52M162 26L178 52" stroke="rgba(255,215,150,.55)" stroke-width="1" stroke-dasharray="2 2"/>
      <path d="M18 68h40a20 7 0 0 1-40 0z" fill="#ffd796" opacity=".9"/><circle cx="38" cy="52" r="17" fill="url(#gs3-j)"/><path d="M24 48h28M22 55h32" stroke="#a5703f" stroke-width="2" opacity=".55"/>
      <path d="M142 52h40a20 7 0 0 1-40 0z" fill="#ffd796" opacity=".9"/><circle cx="162" cy="46" r="6" fill="url(#gs3-e)"/></g>
    <circle cx="100" cy="26" r="7" fill="#1d1450" stroke="#ffd796" stroke-width="2"/><path d="M100 21.5l1.2 3.3 3.3 1.2-3.3 1.2-1.2 3.3-1.2-3.3-3.3-1.2 3.3-1.2z" fill="#ffd796"/>
    <g fill="#fff"><circle cx="70" cy="12" r="1"/><circle cx="150" cy="96" r="1.2"/><circle cx="186" cy="14" r=".9"/><circle cx="12" cy="98" r=".9"/></g></svg>`;
  if(k==="sling")return `<svg viewBox="0 0 200 120"><defs><radialGradient id="gl3-p" cx=".35" cy=".35"><stop offset="0" stop-color="#cfe0ff"/><stop offset=".6" stop-color="#4f7dff"/><stop offset="1" stop-color="#1a2a7a"/></radialGradient>
    <radialGradient id="gl3-h"><stop offset=".45" stop-color="#4f7dff" stop-opacity=".4"/><stop offset="1" stop-color="#4f7dff" stop-opacity="0"/></radialGradient>
    <radialGradient id="gl3-w"><stop offset="0" stop-color="#06021a"/><stop offset=".45" stop-color="#46188c"/><stop offset=".7" stop-color="#ffd796" stop-opacity=".35"/><stop offset="1" stop-color="#c4abff" stop-opacity="0"/></radialGradient></defs>
    <g fill="none" stroke="rgba(170,140,255,.28)" stroke-width=".8">${[14,30,46,62,78,94,110].map(y=>`<path d="M0 ${y}C40 ${y} ${70} ${y+Math.max(0,24-Math.abs(y-70)*.5)} 100 ${y+Math.max(0,26-Math.abs(y-70)*.55)}S160 ${y} 200 ${y}"/>`).join("")}
      ${[20,44,68,92,116,140,164,188].map(x=>`<path d="M${x} 0C${x} 40 ${x+(100-x)*Math.max(0,.4-Math.abs(x-100)/200)} 60 ${x+(100-x)*Math.max(0,.45-Math.abs(x-100)/180)} 72S${x} 100 ${x} 120"/>`).join("")}</g>
    <circle cx="100" cy="72" r="34" fill="url(#gl3-h)"/><circle cx="100" cy="72" r="17" fill="url(#gl3-p)"/>
    <path class="gm-trail" d="M24 112C40 92 58 64 80 52S128 50 130 76 150 30 172 22" fill="none" stroke="#ffe2aa" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="4 5"/>
    <circle cx="172" cy="22" r="18" fill="url(#gl3-w)"/><g class="gm-gate" style="transform-origin:172px 22px"><circle cx="172" cy="22" r="11" fill="none" stroke="#ffd796" stroke-width="2.2" stroke-dasharray="5 4"/></g>
    <circle cx="24" cy="112" r="3.4" fill="#fff"/></svg>`;
  return "";}
