/* ================= رمية الكواكب ================= */
/* الكرة تُرمى من اليمين نحو اليسار (اتجاه القراءة)، والمقياس واحد أفقيًا ورأسيًا، فارتفاع الرمية على الشاشة بنسبته الحقيقية.
   الزمن على الشاشة يُسرَّع في الرميات الطويلة، والساعة فوق تعرض زمن الطيران الحقيقي. */
const TH_SKY={earth:{sky:["#0d1b44","#2c5aa0","#f2b48a"],gr:["#4b7a3f","#22401d"],stars:0},moon:{sky:["#020109","#06041a","#0c0a1c"],gr:["#9a9893","#4c4a47"],stars:1},
 mars:{sky:["#2a1810","#9a5f3a","#e3ac80"],gr:["#b75a30","#5f2612"],stars:0},mercury:{sky:["#010008","#05031a","#120c1c"],gr:["#7a736b","#36322e"],stars:1},pluto:{sky:["#000006","#030312","#0a0a1d"],gr:["#efe3d2","#a8927a"],stars:1}};
function gmThrow(st,hud){
  const cv=el("canvas","gm-cv");cv.setAttribute("aria-label","ساحة رمية الكواكب: اسحب للخلف ثم أفلت لترمي الكرة، أو استعمل الأسهم والمسافة");st.append(cv);
  const x=cv.getContext("2d"),dpr=Math.min(2,devicePixelRatio||1),RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,S=1,gy=0,tx0=0,raf=0,alive=true,last=0,phys=0,lv=Math.max(0,GM.throw.stars.findIndex(s=>!s));if(lv<0)lv=0;
  let L=null,tries=0,hinted=false,drag=null,shot=null,state="intro",paused=false,fx=[],mark=null,ghost=null,flashT=0,flashM="",hb=null,bgc=null;
  const MAXD=120;
  function size(){const r=st.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";
    if(L){const span=(L.d+L.r[2]+(L.mv?L.mv[1]:0))*1.1;S=(W-96)/span;gy=H*.8;tx0=W-52;}bgc=null;}
  const X=m=>tx0-m*S,Y=m=>gy-m*S;
  const onR=()=>size();addEventListener("resize",onR);
  function setHud(){hud.innerHTML=`<span class="gm-h-ok">مرحلة</span><span class="gm-h-sc">${lv+1}/${TH_LV.length}</span><span class="gm-h-ok">محاولة ${tries+1}</span>`;hud.setAttribute("aria-label","المرحلة "+(lv+1)+" من "+TH_LV.length+"، المحاولة "+(tries+1));}
  function intro(){L=TH_LV[lv];tries=0;hinted=false;state="intro";shot=null;drag=null;mark=null;ghost=null;phys=0;if(hb){hb.remove();hb=null;}size();setHud();
    const w=TH_WORLD[L.w],p=gmPanel(st,`<span class="gm-chip">المرحلة ${lv+1} من ${TH_LV.length} · ${w[0]}</span><h2>${L.n}</h2><p>${L.tip}</p>
      <p class="gm-small">على ${w[0]}: ${w[2]}. الهدف على بعد ${gmNum(L.d,0)} مترًا.</p>
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">جاهز</button>${lv>0||GM.throw.stars[0]?'<button class="btn gm-pick" type="button">اختر مرحلة</button>':""}</div>`);
    p.querySelector(".gm-go").onclick=()=>{p.remove();state="aim";};
    const pk=p.querySelector(".gm-pick");if(pk)pk.onclick=()=>gmLevels(st,TH_LV.map(l=>l.n+" · "+TH_WORLD[l.w][0]),GM.throw.stars,i=>{lv=i;intro();});
    setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
  /* التحكم: اسحب للخلف (يمينًا ولأسفل) فتنطلق الكرة عكس السحب */
  function aim(){if(!drag)return null;const dx=drag.x-drag.sx,dy=drag.y-drag.sy,d=Math.hypot(dx,dy);if(d<8)return null;
    let a=Math.atan2(dy,dx);a=Math.max(2*Math.PI/180,Math.min(88*Math.PI/180,a));const p=Math.min(1,d/MAXD);return {a,p,v:p*TH_V};}
  cv.addEventListener("pointerdown",ev=>{if(state!=="aim"||paused)return;gmAudio();const b=cv.getBoundingClientRect();drag={sx:ev.clientX-b.left,sy:ev.clientY-b.top,x:ev.clientX-b.left,y:ev.clientY-b.top,id:ev.pointerId};cv.setPointerCapture(ev.pointerId);ev.preventDefault();});
  cv.addEventListener("pointermove",ev=>{if(!drag||ev.pointerId!==drag.id)return;const b=cv.getBoundingClientRect(),prev=aim();drag.x=ev.clientX-b.left;drag.y=ev.clientY-b.top;const v=aim();if(v&&(!prev||Math.round(v.p*10)!==Math.round(prev.p*10)))gmSfx("tick");});
  cv.addEventListener("pointerup",ev=>{if(!drag||ev.pointerId!==drag.id)return;const v=aim();drag=null;if(v)launch(v);});
  cv.addEventListener("pointercancel",()=>{drag=null;});
  let kA=45,kP=.7;cv.tabIndex=0;
  cv.addEventListener("keydown",ev=>{if(state!=="aim")return;const m={ArrowUp:[1,0],ArrowDown:[-1,0],ArrowLeft:[0,.03],ArrowRight:[0,-.03]}[ev.key];
    if(m){ev.preventDefault();kA=Math.max(2,Math.min(88,kA+m[0]));kP=Math.max(.1,Math.min(1,kP+m[1]));const a=kA*Math.PI/180;drag={sx:0,sy:0,x:Math.cos(a)*kP*MAXD,y:Math.sin(a)*kP*MAXD,id:-1,key:1};}
    else if((ev.key===" "||ev.key==="Enter")&&drag&&drag.key){ev.preventDefault();const v=aim();drag=null;if(v)launch(v);}});
  function launch(v){state="fly";gmSfx("launch");gmVib(12);const o=thSim(L,v.v,v.a);const D=RM?.9:Math.max(1.1,Math.min(4.2,.9+Math.sqrt(o.t)*.55));
    shot={o,u:0,D,p0:phys,v};mark=null;ghost=L.ghost&&L.w!=="earth"?thSim({w:"earth"},v.v,v.a).x:null;}
  function finish(){const o=shot.o,tl=shot.p0+o.t,tg=thTarget(L,tl),s0=o.res==="wall"?0:thStars(L,o.x,tl),s=hinted?Math.min(2,s0):s0;
    mark={x:o.x,wall:o.res==="wall",miss:o.x-tg,s};burst(X(o.x),Y(o.res==="wall"?Math.max(0,L.wall[1]*.5):0),s?"#ffd796":"#d8d0ff",s?28:12);
    if(s>0){state="won";gmSfx(s===3?"gate":"win");gmVib(40);gmBadge("throw1");const old=GM.throw.stars[lv];if(s>old){GM.throw.stars[lv]=s;gmSave();}
      if(lv===7)gmBadge("shepard");if(GM.throw.stars.every(v=>v>0))gmBadge("thrower");
      setTimeout(()=>{if(!alive)return;const lastL=lv===TH_LV.length-1;
        const p=gmResult(st,{title:"رمية الكواكب · "+L.n,score:Math.round(Math.abs(o.x)),label:"مترًا طارت الكرة",stars:s,best:0,isBest:false,art:[L.w==="pluto"?"charon":L.w==="mercury"?"sun":L.w==="earth"?"moon":"earth",L.w,"moon"],
          lines:[(Math.abs(mark.miss)<.05?"في المركز تمامًا!":"بعدت عن مركز الهدف "+gmNum(Math.abs(mark.miss),1)+" م.")+" وطارت "+gmNum(o.t,1)+" ثانية، وأعلى ارتفاع بلغته "+gmNum(o.apex,1)+" م.",
            ghost!=null?"الرمية نفسها على الأرض كانت ستقطع "+gmNum(ghost,1)+" م فقط.":"",hinted?"استعملت التلميح، فأعلى ما تناله نجمتان.":"",s<3?"للنجوم الثلاث: أصب الدائرة الذهبية في المركز.":""].filter(Boolean),
          ask:lv===7||lv===1?["K346"]:["K345"],againLabel:lastL?"العب المراحل من جديد":"المرحلة التالية",
          again:()=>{lv=lastL?0:lv+1;const pn=st.querySelector(".gm-pn");if(pn)pn.remove();intro();},
          shareText:"رميت الكرة "+gmNum(Math.abs(o.x),0)+" مترًا على "+TH_WORLD[L.w][0]+" وأصبت الهدف في «رمية الكواكب» بـ"+s+" "+(s===1?"نجمة":"نجوم")+" في صالة ألعاب أفق. تقدر؟"});
        const bs=p.querySelector(".gm-bst");if(bs)bs.textContent=GM.throw.stars.filter(Boolean).length+" من "+TH_LV.length+" مراحل منتهية";
        if(s<3){const r=el("button","btn gm-retry","أعد المرحلة للنجوم الثلاث");r.type="button";r.onclick=()=>{const pn=st.querySelector(".gm-pn");if(pn)pn.remove();intro();};p.querySelector(".gm-btns").append(r);}},RM?250:1000);}
    else{tries++;setHud();state="aim";gmSfx("bad");
      flash(o.res==="wall"?"اصطدمت الكرة بالصخرة. ارفع الرمية.":mark.miss>0?"تجاوزت الهدف بـ"+gmNum(mark.miss,1)+" م.":"قصّرت عن الهدف بـ"+gmNum(-mark.miss,1)+" م.");
      if(tries>=3&&!hinted&&!hb){hb=el("button","gm-hintfab","تلميح: أرني الطريق كاملًا");hb.type="button";st.append(hb);
        hb.onclick=()=>{hinted=true;hb.remove();hb=null;flash("صار الخط المنقط يريك الطريق كله. النجوم القصوى صارت نجمتين.");};}}}
  function flash(m){flashM=m;flashT=2.8;}
  function burst(px,py,col,n){if(RM)n=Math.min(n,6);for(let i=0;i<n;i++){const a=Math.random()*Math.PI,v=40+Math.random()*130;fx.push({x:px,y:py,vx:Math.cos(a)*v*(Math.random()<.5?-1:1),vy:-Math.sin(a)*v,l:1,c:col});}}
  /* الخلفية تُرسم مرة لكل مرحلة ومقاس */
  function paintBg(){bgc=document.createElement("canvas");bgc.width=W*dpr;bgc.height=H*dpr;const b=bgc.getContext("2d");b.scale(dpr,dpr);const T=TH_SKY[L.w],R=gmRnd(gmHash(L.n));
    const g=b.createLinearGradient(0,0,0,gy);g.addColorStop(0,T.sky[0]);g.addColorStop(.6,T.sky[1]);g.addColorStop(1,T.sky[2]);b.fillStyle=g;b.fillRect(0,0,W,gy+2);
    if(T.stars)for(let i=0;i<Math.round(W*gy/900);i++){b.globalAlpha=.25+R()*.6;b.fillStyle="#fff";b.fillRect(R()*W,R()*gy*.95,R()*1.4+.3,R()*1.4+.3);}b.globalAlpha=1;
    /* أجرام السماء: الأرض من القمر، والشمس الكبيرة من عطارد، والصغيرة من بلوتو مع شارون */
    if(L.w==="moon"){const s=gmSprite("earth",26,dpr);b.drawImage(s,W*.18-s.width/dpr/2,gy*.22-s.height/dpr/2,s.width/dpr,s.height/dpr);}
    if(L.w==="mercury"){const cx=W*.2,cy=gy*.32,gg=b.createRadialGradient(cx,cy,10,cx,cy,140);gg.addColorStop(0,"rgba(255,250,220,1)");gg.addColorStop(.22,"rgba(255,220,120,.95)");gg.addColorStop(.3,"rgba(255,170,60,.35)");gg.addColorStop(1,"rgba(255,140,40,0)");b.fillStyle=gg;b.beginPath();b.arc(cx,cy,140,0,7);b.fill();}
    if(L.w==="pluto"){b.fillStyle="#fff";b.shadowColor="#fff6c8";b.shadowBlur=14;b.beginPath();b.arc(W*.78,gy*.2,2.2,0,7);b.fill();b.shadowBlur=0;const s=gmSprite("charon",30,dpr);b.drawImage(s,W*.24-s.width/dpr/2,gy*.3-s.height/dpr/2,s.width/dpr,s.height/dpr);}
    if(L.w==="earth"){const cx=W*.16,cy=gy-14,gg=b.createRadialGradient(cx,cy,4,cx,cy,90);gg.addColorStop(0,"rgba(255,240,200,.95)");gg.addColorStop(.15,"rgba(255,200,130,.7)");gg.addColorStop(1,"rgba(255,160,90,0)");b.fillStyle=gg;b.beginPath();b.arc(cx,cy,90,0,7);b.fill();}
    if(L.w==="mars"){b.fillStyle="rgba(230,240,255,.8)";b.shadowColor="rgba(170,200,255,.9)";b.shadowBlur=12;b.beginPath();b.arc(W*.22,gy*.3,7,0,7);b.fill();b.shadowBlur=0;}
    if(L.w==="earth"||L.w==="mars")for(let i=0;i<6;i++){const cx2=R()*W,cy2=gy*(.25+R()*.5),w2=60+R()*120;b.fillStyle=L.w==="earth"?"rgba(255,220,200,.09)":"rgba(255,200,150,.08)";for(let j=0;j<5;j++){b.beginPath();b.ellipse(cx2+(j-2)*w2*.22,cy2+(R()-.5)*8,w2*.3,9+R()*8,0,0,7);b.fill();}}
    /* تلال بعيدة ثم الأرض */
    b.fillStyle=T.gr[0];b.globalAlpha=.45;b.beginPath();b.moveTo(0,gy);for(let i=0;i<=24;i++){const xx=W*i/24;b.lineTo(xx,gy-8-R()*22);}b.lineTo(W,gy);b.fill();b.globalAlpha=1;
    const gg=b.createLinearGradient(0,gy,0,H);gg.addColorStop(0,T.gr[0]);gg.addColorStop(1,T.gr[1]);b.fillStyle=gg;b.fillRect(0,gy,W,H-gy);
    b.strokeStyle="rgba(255,255,255,.12)";b.lineWidth=1;b.beginPath();b.moveTo(0,gy+.5);b.lineTo(W,gy+.5);b.stroke();
    /* فوهات أو صخور أو عشب */
    for(let i=0;i<22;i++){const xx=R()*W,yy=gy+6+R()*(H-gy-12),rr=2+R()*9;
      if(L.w==="earth"){b.strokeStyle="rgba(150,200,110,.35)";b.beginPath();b.moveTo(xx,yy);b.lineTo(xx-2,yy-5);b.moveTo(xx,yy);b.lineTo(xx+2,yy-6);b.stroke();}
      else{b.fillStyle="rgba(0,0,0,.16)";b.beginPath();b.ellipse(xx,yy,rr,rr*.32,0,0,7);b.fill();b.strokeStyle="rgba(255,255,255,.1)";b.beginPath();b.ellipse(xx,yy-rr*.06,rr,rr*.3,0,Math.PI,2*Math.PI);b.stroke();}}
    /* علامات المسافة */
    const steps=[1,2,5,10,20,25,50,100],step=steps.find(s=>s*S>=46)||200;b.direction="rtl";b.textAlign="center";b.font="600 11px Cairo,sans-serif";
    for(let m=step;X(m)>12;m+=step){const px=X(m);b.strokeStyle="rgba(255,255,255,.28)";b.beginPath();b.moveTo(px,gy+2);b.lineTo(px,gy+8);b.stroke();b.fillStyle="rgba(255,255,255,.55)";b.fillText(gmNum(m,0)+" م",px,gy+21);}
    /* الصخرة */
    if(L.wall){const wx=X(L.wall[0]),wh=L.wall[1]*S,ww=Math.max(10,.9*S);const rg=b.createLinearGradient(wx-ww,0,wx+ww,0);rg.addColorStop(0,T.gr[1]);rg.addColorStop(.5,T.gr[0]);rg.addColorStop(1,T.gr[1]);b.fillStyle=rg;
      b.beginPath();b.moveTo(wx-ww,gy);const n=7;for(let i=0;i<=n;i++){const u=i/n;b.lineTo(wx-ww+2*ww*u,gy-wh*(.86+.14*Math.sin(u*Math.PI))-(R()-.5)*Math.min(8,wh*.06));}b.lineTo(wx+ww,gy);b.fill();
      b.strokeStyle="rgba(255,255,255,.18)";b.stroke();b.fillStyle="rgba(255,255,255,.75)";b.font="700 11px Cairo,sans-serif";b.fillText(gmNum(L.wall[1],0)+" م",wx,gy-wh-8);}}
  function drawAstro(px,py,arm,t){x.save();x.translate(px,py);
    x.fillStyle="#eef0f6";x.strokeStyle="rgba(20,20,40,.35)";x.lineWidth=1;
    x.beginPath();if(x.roundRect)x.roundRect(-7,-30,14,18,6);else x.rect(-7,-30,14,18);x.fill();x.stroke(); /* الجسم */
    x.fillRect(-6,-13,5,13);x.fillRect(1,-13,5,13); /* الساقان */
    x.fillStyle="#cfd3de";x.fillRect(4,-28,5,11); /* حقيبة الظهر */
    x.fillStyle="#eef0f6";x.beginPath();x.arc(0,-37,8,0,7);x.fill();x.stroke();x.fillStyle="#e9b949";x.beginPath();x.ellipse(-2.6,-37,4.6,4,0,0,7);x.fill();
    x.fillStyle="rgba(255,255,255,.7)";x.beginPath();x.arc(-4,-39,1.3,0,7);x.fill();
    x.save();x.translate(-3,-26);x.rotate(arm);x.strokeStyle="#eef0f6";x.lineWidth=4.5;x.lineCap="round";x.beginPath();x.moveTo(0,0);x.lineTo(-12,0);x.stroke();x.restore();x.restore();}
  function loop(t){if(!alive)return;const dt=Math.min(.05,(t-last)/1000)||0;last=t;
    if(!paused){if(state==="aim"||state==="intro")phys+=dt;
      if(state==="fly"&&shot){shot.u=Math.min(1,shot.u+dt/shot.D);phys=shot.p0+shot.o.t*shot.u;if(shot.u>=1){shot.u=1;finish();}}
      for(const f of fx){f.x+=f.vx*dt;f.y+=f.vy*dt;f.vy+=220*dt;f.l-=dt*1.3;}fx=fx.filter(f=>f.l>0);if(flashT>0)flashT-=dt;}
    draw(t);raf=requestAnimationFrame(loop);}
  function draw(t){x.setTransform(dpr,0,0,dpr,0,0);if(!L){x.clearRect(0,0,W,H);return;}if(!bgc)paintBg();x.drawImage(bgc,0,0,W,H);
    /* الهدف: حلقات على الأرض، وعلى مركبة إن كان متحركًا */
    const tg=thTarget(L,phys),cx=X(tg),sq=.26;
    [[2,"rgba(255,215,150,.16)","rgba(255,215,150,.55)"],[1,"rgba(255,215,150,.26)","rgba(255,215,150,.7)"],[0,"rgba(255,210,90,.9)","#fff3c8"]].forEach(([i,f,s])=>{const r=Math.max(3+(2-i)*3,L.r[i]*S);x.fillStyle=f;x.strokeStyle=s;x.lineWidth=1.2;x.beginPath();x.ellipse(cx,gy+1,r,Math.max(2,r*sq),0,0,7);x.fill();x.stroke();});
    if(L.mv){x.save();x.translate(cx,gy);x.fillStyle="#d9dbe3";x.fillRect(-15,-13,30,8);x.fillStyle="#8b5cff";x.fillRect(-9,-19,18,6);x.fillStyle="#2b2840";[-10,0,10].forEach(o=>{x.beginPath();x.arc(o,-3,3.6,0,7);x.fill();});x.strokeStyle="#d9dbe3";x.lineWidth=1.2;x.beginPath();x.moveTo(8,-19);x.lineTo(12,-30);x.stroke();x.fillStyle="#ffd796";x.beginPath();x.arc(12,-31,2.2,0,7);x.fill();x.restore();}
    else{x.strokeStyle="rgba(255,255,255,.8)";x.lineWidth=1.4;x.beginPath();x.moveTo(cx,gy);x.lineTo(cx,gy-26);x.stroke();x.fillStyle="#ffd796";x.beginPath();x.moveTo(cx,gy-26);x.lineTo(cx+13,gy-22);x.lineTo(cx,gy-18);x.fill();}
    /* ظل رمية الأرض */
    if(ghost!=null&&mark){const gx=X(ghost);x.setLineDash([3,4]);x.strokeStyle="rgba(143,208,255,.85)";x.beginPath();x.moveTo(gx,gy);x.lineTo(gx,gy-34);x.stroke();x.setLineDash([]);gmPill(x,"على الأرض: "+gmNum(ghost,1)+" م",gx,gy-44,{fs:11,c:"#bfe4ff",line:"rgba(143,208,255,.5)"});}
    /* التصويب */
    const v=state==="aim"?aim():null;const ax=X(0)-8,ay=Y(TH_H0);
    if(v){const pr=thSim(L,v.v,v.a),n=pr.pts.length/2,lim=hinted?n:Math.max(4,Math.round(n*L.guide));x.fillStyle="rgba(244,241,255,.9)";
      for(let i=0;i<lim;i+=2){x.globalAlpha=Math.max(.1,1-i/lim*.85);x.beginPath();x.arc(X(pr.pts[i*2]),Y(pr.pts[i*2+1]),1.9,0,7);x.fill();}x.globalAlpha=1;
      gmPill(x,Math.round(v.a*180/Math.PI)+"° · "+Math.round(v.p*100)+"%",ax-6,ay-62,{fs:12,c:"#ffd796",line:"rgba(255,215,150,.4)"});
      x.strokeStyle="rgba(255,215,150,.55)";x.lineWidth=1.2;x.beginPath();x.arc(ax,ay,22,Math.PI,Math.PI+v.a,false);x.stroke();}
    drawAstro(X(0)+4,gy,v?-v.a*.8-.2:state==="fly"?-1.3:-.25,t);
    /* الكرة وأثرها */
    if(shot&&(state==="fly"||mark)){const o=shot.o,n=o.pts.length/2,k=Math.min(n-1,Math.floor(shot.u*(n-1)));
      x.strokeStyle="rgba(255,255,255,.35)";x.lineWidth=1.4;x.setLineDash([2,5]);x.beginPath();for(let i=0;i<=k;i++){const px=X(o.pts[i*2]),py=Y(o.pts[i*2+1]);i?x.lineTo(px,py):x.moveTo(px,py);}x.stroke();x.setLineDash([]);
      const bx=X(o.pts[k*2]),by=Y(o.pts[k*2+1]);
      if(by<6){x.fillStyle="#ffd796";x.beginPath();x.moveTo(bx,4);x.lineTo(bx-6,14);x.lineTo(bx+6,14);x.fill();gmPill(x,"↑ "+gmNum(o.pts[k*2+1],0)+" م",bx,28,{fs:11});}
      else{x.fillStyle="#fff";x.shadowColor="#fff";x.shadowBlur=8;x.beginPath();x.arc(bx,by-3,4.2,0,7);x.fill();x.shadowBlur=0;x.fillStyle="rgba(0,0,0,.25)";x.beginPath();x.arc(bx+1,by-2,1.4,0,7);x.fill();
        x.fillStyle="rgba(0,0,0,.3)";x.beginPath();x.ellipse(bx,gy+1,5,1.6,0,0,7);x.fill();}
      if(state==="fly")gmPill(x,"زمن الطيران الحقيقي: "+gmNum(o.t*shot.u,1)+" ث",W/2,22,{fs:12,c:"#ffd796"});}
    if(mark&&state!=="fly"){const mx=X(mark.x);x.strokeStyle=mark.s?"#ffd796":"#ff8a9a";x.lineWidth=2;x.beginPath();x.moveTo(mx-5,gy-5);x.lineTo(mx+5,gy+5);x.moveTo(mx+5,gy-5);x.lineTo(mx-5,gy+5);x.stroke();}
    for(const f of fx){x.globalAlpha=Math.max(0,f.l);x.fillStyle=f.c;x.beginPath();x.arc(f.x,f.y,2,0,7);x.fill();}x.globalAlpha=1;
    gmPill(x,TH_WORLD[L.w][0]+" · الجاذبية "+gmNum(TH_WORLD[L.w][1],1)+" م/ث²",W/2,state==="fly"?50:22,{fs:12,bg:"rgba(11,8,34,.6)",c:"#d8d0ff"});
    if(flashT>0){x.globalAlpha=Math.min(1,flashT);gmPill(x,flashM,W/2,H-38,{fs:14,c:"#ffd796",bg:"rgba(11,8,34,.86)"});x.globalAlpha=1;}
    if(state==="aim"&&!v&&tries===0&&lv===0){x.globalAlpha=.55+.35*Math.sin(t*.004);gmPill(x,"اسحب يمينًا وللأسفل ثم أفلت",W/2,gy-90,{fs:14});x.globalAlpha=1;}}
  L=TH_LV[lv];size();setHud();intro();last=performance.now();raf=requestAnimationFrame(loop);
  return {stop(){alive=false;cancelAnimationFrame(raf);removeEventListener("resize",onR);},pause(){if(paused||st.querySelector(".gm-pn"))return;paused=true;const p=gmPanel(st,`<h2>توقفت اللعبة</h2><div class="gm-btns"><button class="btn btn-accent gm-go" type="button">تابع</button></div>`);p.querySelector(".gm-go").onclick=()=>{p.remove();paused=false;last=performance.now();};}};}

/* ================= ارسم الكوكبة ================= */
function gmCons(st,hud){
  const cv=el("canvas","gm-cv");cv.setAttribute("aria-label","ساحة ارسم الكوكبة: صل نجوم الكوكبة بالترتيب الذي رأيته");st.append(cv);
  const x=cv.getContext("2d"),dpr=Math.min(2,devicePixelRatio||1),RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,raf=0,alive=true,last=0,lv=Math.max(0,GM.sky.stars.findIndex(s=>!s));if(lv<0)lv=0;
  let ptsA=[],ptsB=[],zoom=0;let C=null,P=[],pts=[],dec=[],done=[],seen=new Set(),sel=-1,drag=null,state="intro",paused=false,mist=0,hinted=false,t=0,study=0,fx=[],bad=null,hint=null,glow=0,flashT=0,flashM="",hbtn=null,bg=[];
  function size(){const r=st.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";bg=gmStarfield(31+lv,W,H,1500);if(C)fit();}
  /* ملاءمة الإسقاط للشاشة */
  /* الملاءمة على نجوم الكوكبة وحدها (A)، وعلى كل النجوم مع النجم القطبي (B) لما بعد الرسم */
  function fitOn(n){const Q=P.slice(0,n),xs=Q.map(p=>p[0]),ys=Q.map(p=>p[1]),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);
    const pad=54,top=78,bot=70,sc=Math.min((W-2*pad)/Math.max(1e-3,x1-x0),(H-top-bot)/Math.max(1e-3,y1-y0)),ox=(W-(x1-x0)*sc)/2,oy=top+(H-top-bot-(y1-y0)*sc)/2;
    return P.map(p=>[ox+(p[0]-x0)*sc,oy+(p[1]-y0)*sc]);}
  function fit(){ptsA=fitOn(N());ptsB=fitOn(P.length);setPts();
    const R=gmRnd(gmHash(C.k));dec=[];for(let i=0;i<Math.round(W*H/5200);i++){const px=12+R()*(W-24),py=50+R()*(H-110);if(pts.some(q=>Math.hypot(q[0]-px,q[1]-py)<30))continue;dec.push([px,py,4.2+R()*1.6,R()*6]);}}
  function setPts(){const u=zoom*zoom*(3-2*zoom);pts=ptsA.map((a,i)=>[a[0]+(ptsB[i][0]-a[0])*u,a[1]+(ptsB[i][1]-a[1])*u]);}
  const N=()=>C.s.length;
  function setHud(){hud.innerHTML=`<span class="gm-h-ok">${C?C.n:""}</span><span class="gm-h-sc">${done.filter(Boolean).length}/${C?C.e.length:0}</span>`;}
  function intro(){C=SK_CONS[lv];P=skProject(C);done=C.e.map(()=>false);seen=new Set();sel=-1;mist=0;hinted=false;t=0;state="intro";glow=0;zoom=0;fx=[];if(hbtn){hbtn.remove();hbtn=null;}size();setHud();
    const p=gmPanel(st,`<span class="gm-chip">الكوكبة ${lv+1} من ${SK_CONS.length}</span><h2>${C.n}</h2><p>${C.sub}. ${C.ar!==C.n?"وكان العرب يسمونها «"+C.ar+"».":""}</p>
      <p class="gm-small">ستظهر لك الكوكبة ثلاث ثوانٍ فقط، ثم تختفي خطوطها. ارسمها من ذاكرتك: المس نجمًا ثم نجمًا يتصل به، أو اسحب بينهما.</p>
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">أرني الكوكبة</button>${lv>0||GM.sky.stars[0]?'<button class="btn gm-pick" type="button">اختر كوكبة</button>':""}</div>`);
    p.querySelector(".gm-go").onclick=()=>{p.remove();state="study";study=0;};
    const pk=p.querySelector(".gm-pick");if(pk)pk.onclick=()=>gmLevels(st,SK_CONS.map(c=>c.n),GM.sky.stars,i=>{lv=i;intro();},"اختر كوكبة");
    setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
  function nearest(px,py,rad){let b=-1,bd=rad;for(let i=0;i<pts.length;i++){const d=Math.hypot(pts[i][0]-px,pts[i][1]-py);if(d<bd){bd=d;b=i;}}
    if(b>=0)return b;for(const q of dec)if(Math.hypot(q[0]-px,q[1]-py)<14)return -2;return -1;}
  function connect(a,b){const k=skEdge(C,a,b);
    if(k>=0){if(!done[k]){done[k]=true;seen.add(a);seen.add(b);gmSfx("ok",done.filter(Boolean).length-1);gmVib(10);const q=pts[b];for(let i=0;i<(RM?4:14);i++){const an=Math.random()*7,v=30+Math.random()*70;fx.push({x:q[0],y:q[1],vx:Math.cos(an)*v,vy:Math.sin(an)*v,l:1});}
        setHud();if(done.every(Boolean))complete();}sel=b;return;}
    mist++;bad={a,b,l:1};gmSfx("bad");gmVib([20,30,20]);sel=a;flash(b>=N()?"هذا النجم ليس من خطوط الكوكبة.":"هذان النجمان غير متصلين في الكوكبة.");if(mist>=2&&!hinted)showHint();}
  function flash(m){flashM=m;flashT=2.4;}
  function showHint(){if(hbtn||state!=="draw")return;hbtn=el("button","gm-hintfab","تلميح: أرني خطًا");hbtn.type="button";st.append(hbtn);
    hbtn.onclick=()=>{hinted=true;const k=done.findIndex(v=>!v);if(k>=0)hint={k,l:1.8};hbtn.remove();hbtn=null;setTimeout(()=>{if(state==="draw"&&!hbtn&&alive)showHint();},6000);};}
  const loc=ev=>{const b=cv.getBoundingClientRect();return [ev.clientX-b.left,ev.clientY-b.top];};
  cv.addEventListener("pointerdown",ev=>{if(paused)return;gmAudio();const [px,py]=loc(ev),i=nearest(px,py,ev.pointerType==="touch"?30:22);
    if(state==="done"){if(C.k==="uma"&&i===N()){gmBadge("north");flash("وجدت النجم القطبي، دليل الشمال!");}return;}
    if(state!=="draw")return;
    if(i>=N()||i===-2){if(sel>=0)connect(sel,i>=0?i:N()+99);return;}
    if(i<0){sel=-1;return;}
    if(sel>=0&&sel!==i){connect(sel,i);drag=null;return;}
    sel=i;drag={x:px,y:py,id:ev.pointerId,moved:false};cv.setPointerCapture(ev.pointerId);ev.preventDefault();});
  cv.addEventListener("pointermove",ev=>{if(!drag||ev.pointerId!==drag.id)return;const [px,py]=loc(ev);if(Math.hypot(px-drag.x,py-drag.y)>10)drag.moved=true;drag.x=px;drag.y=py;});
  cv.addEventListener("pointerup",ev=>{if(!drag||ev.pointerId!==drag.id)return;const [px,py]=loc(ev),m=drag.moved;drag=null;if(!m||sel<0)return;const i=nearest(px,py,ev.pointerType==="touch"?30:22);if(i>=0&&i!==sel)connect(sel,i);else if(i===-2)connect(sel,N()+99);});
  cv.addEventListener("pointercancel",()=>{drag=null;});
  /* لوحة المفاتيح: Tab بين النجوم بالترتيب، وEnter يختار أو يصل */
  let kf=0;cv.tabIndex=0;cv.addEventListener("keydown",ev=>{if(state!=="draw")return;if(ev.key==="ArrowLeft"||ev.key==="ArrowDown"){ev.preventDefault();kf=(kf+1)%N();}else if(ev.key==="ArrowRight"||ev.key==="ArrowUp"){ev.preventDefault();kf=(kf+N()-1)%N();}
    else if(ev.key==="Enter"||ev.key===" "){ev.preventDefault();if(sel>=0&&sel!==kf)connect(sel,kf);else sel=kf;}});
  function complete(){state="done";glow=0;if(hbtn){hbtn.remove();hbtn=null;}const par=C.e.length*3.2+6,s=hinted?(mist<=2?2:1):mist===0&&t<=par?3:mist<=2?2:1;
    gmSfx("gate");gmVib(40);gmBadge("sky1");const old=GM.sky.stars[lv];if(s>old)GM.sky.stars[lv]=s;const bt=GM.sky.t[lv],isBest=!bt||t<bt;if(isBest)GM.sky.t[lv]=Math.round(t*10)/10;gmSave();
    if(GM.sky.stars.every(v=>v>0))gmBadge("skyall");
    setTimeout(()=>{if(!alive)return;const lastL=lv===SK_CONS.length-1;
      const p=gmResult(st,{title:"ارسم الكوكبة · "+C.n,score:Math.max(1,Math.round(t)),label:"ثانية",stars:s,best:Math.round(GM.sky.t[lv]),isBest:isBest&&!!bt,art:["sun","moon","earth"],
        lines:[mist?"أخطأت "+mist+" "+(mist===1?"مرة":"مرات")+".":"بلا أي خطأ!",hinted?"استعملت التلميح، فأعلى ما تناله نجمتان.":s<3?"للنجوم الثلاث: ارسمها بلا خطأ في أقل من "+Math.round(par)+" ثانية.":""].filter(Boolean),
        ask:[C.kb,"K6"],againLabel:lastL?"ارسم الكوكبات من جديد":"الكوكبة التالية",
        again:()=>{lv=lastL?0:lv+1;const pn=st.querySelector(".gm-pn");if(pn)pn.remove();intro();},
        shareText:"رسمت كوكبة «"+C.n+"» من ذاكرتي في "+Math.round(t)+" ثانية في «ارسم الكوكبة» بصالة ألعاب أفق. تقدر؟"});
      {const bs=p.querySelector(".gm-bst");if(bs)bs.textContent="أفضل وقت لك: "+gmNum(GM.sky.t[lv],1)+" ثانية";}
      /* أسماء النجوم */
      const box=el("div","gm-names");box.append(el("h3",null,"نجوم "+C.n));const ul=el("ul");C.s.forEach(s2=>{const li=el("li");li.append(el("b",null,s2[0]));const sm=el("small",null,s2[4]);sm.dir="ltr";li.append(sm);ul.append(li);});box.append(ul);
      box.append(el("p","gm-small","المواقع حقيقية من فهرس أسماء النجوم في الاتحاد الفلكي الدولي، والاسم الصغير هو الاسم الرسمي المعتمد."));
      p.querySelector(".gm-lines").after(box);},RM?300:1500);}
  function loop(tt){if(!alive)return;const dt=Math.min(.05,(tt-last)/1000)||0;last=tt;
    if(!paused){if(state==="study"){study+=dt;if(study>=3.6){state="draw";}}
      if(state==="draw")t+=dt;if(state==="done"){glow=Math.min(1,glow+dt*.8);if(C.extra&&zoom<1){zoom=Math.min(1,zoom+dt*(RM?5:.55));setPts();}}
      for(const f of fx){f.x+=f.vx*dt;f.y+=f.vy*dt;f.vx*=.95;f.vy*=.95;f.l-=dt*1.6;}fx=fx.filter(f=>f.l>0);
      if(bad){bad.l-=dt*1.6;if(bad.l<=0)bad=null;}if(hint){hint.l-=dt;if(hint.l<=0)hint=null;}if(flashT>0)flashT-=dt;}
    draw(tt);raf=requestAnimationFrame(loop);}
  function line(a,b,w,col,al){x.globalAlpha=al;x.strokeStyle=col;x.lineWidth=w;x.lineCap="round";x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke();x.globalAlpha=1;}
  function draw(tt){x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,W,H);
    if(C&&(C.k==="cyg"||C.k==="sco")){const g=x.createLinearGradient(0,H,W,0);g.addColorStop(0,"rgba(196,171,255,0)");g.addColorStop(.5,"rgba(196,171,255,.09)");g.addColorStop(1,"rgba(196,171,255,0)");x.fillStyle=g;x.fillRect(0,0,W,H);}
    gmDrawStars(x,bg,tt,RM,.8);if(!C)return;
    for(const [px,py,ph] of dec.map(d=>[d[0],d[1],d[3]])){x.globalAlpha=.35+.25*(RM?.5:Math.sin(tt*.002+ph));x.fillStyle="#e8e4ff";x.beginPath();x.arc(px,py,1.3,0,7);x.fill();}x.globalAlpha=1;
    /* الدراسة: الخطوط كاملة ثم تختفي */
    if(state==="study"){const a=study<3?1:Math.max(0,1-(study-3)/.6);C.e.forEach(([i,j])=>{line(pts[i],pts[j],6,"#8b5cff",.22*a);line(pts[i],pts[j],2,"#e6dcff",.9*a);});
      const u=Math.min(1,study/3);x.strokeStyle="rgba(255,215,150,.8)";x.lineWidth=3;x.beginPath();x.arc(W/2,34,14,-Math.PI/2,-Math.PI/2+2*Math.PI*(1-u));x.stroke();gmPill(x,"احفظ الشكل",W/2,62,{fs:12,c:"#ffd796"});}
    /* الخطوط المرسومة */
    C.e.forEach(([i,j],k)=>{if(!done[k])return;const al=state==="done"?.25+.35*glow:.22;line(pts[i],pts[j],7,"#8b5cff",al);line(pts[i],pts[j],2.2,"#ffe9b8",.95);});
    if(hint){const [i,j]=C.e[hint.k];x.setLineDash([5,6]);line(pts[i],pts[j],2,"#7ee0ff",Math.min(1,hint.l));x.setLineDash([]);}
    if(bad){const a=pts[bad.a],b=bad.b<N()?pts[bad.b]:null;if(b)line(a,b,2.4,"#ff6f91",bad.l);}
    if(drag&&sel>=0&&drag.moved)line(pts[sel],[drag.x,drag.y],2,"rgba(255,233,184,.75)",.9);
    /* النجوم */
    pts.forEach((q,i)=>{const s=i<N()?C.s[i]:C.extra[i-N()],mag=s[3],r=Math.max(2.2,5.6-mag*1.05),col=SKC_COL[s[5]]||"#fff",tw=RM?1:.85+.15*Math.sin(tt*.003+i);
      if(i>=N()){if(state!=="done")return;x.globalAlpha=zoom;}
      const g=x.createRadialGradient(q[0],q[1],0,q[0],q[1],r*4.5);g.addColorStop(0,col);g.addColorStop(.25,col+"aa");g.addColorStop(1,col+"00");x.fillStyle=g;x.globalAlpha=tw;x.beginPath();x.arc(q[0],q[1],r*4.5,0,7);x.fill();
      x.globalAlpha=1;x.fillStyle="#fff";x.beginPath();x.arc(q[0],q[1],r*.8,0,7);x.fill();
      if(i===sel&&state==="draw"){x.strokeStyle="#ffd796";x.lineWidth=2;x.beginPath();x.arc(q[0],q[1],r+9+(RM?0:Math.sin(tt*.008)*2),0,7);x.stroke();}
      if(i===kf&&document.activeElement===cv&&state==="draw"){x.strokeStyle="#7ee0ff";x.lineWidth=1.5;x.setLineDash([3,3]);x.beginPath();x.arc(q[0],q[1],r+14,0,7);x.stroke();x.setLineDash([]);}
      if(i<N()&&(seen.has(i)||state==="done"))gmPill(x,s[0],q[0],q[1]+r+14,{fs:11,bg:"rgba(11,8,34,.55)",c:state==="done"?"#ffe9b8":"#d8d0ff",pad:12});});
    for(const f of fx){x.globalAlpha=Math.max(0,f.l);x.fillStyle="#ffe9b8";x.beginPath();x.arc(f.x,f.y,1.6,0,7);x.fill();}x.globalAlpha=1;
    /* البوصلة: في خرائط السماء الشرق على اليسار */
    x.save();x.globalAlpha=.6;x.strokeStyle="#c4abff";x.fillStyle="#c4abff";x.lineWidth=1.2;const bx=W-30,by=H-34;x.beginPath();x.moveTo(bx,by);x.lineTo(bx,by-18);x.moveTo(bx,by);x.lineTo(bx-18,by);x.stroke();
    x.font="700 10px Cairo,sans-serif";x.textAlign="center";x.fillText("شمال",bx,by-23);x.textAlign="right";x.fillText("شرق",bx-22,by+4);x.restore();
    if(state==="draw")gmPill(x,"الوقت "+gmNum(t,1)+" ث",W/2,24,{fs:12,c:"#ffd796"});
    if(state==="done"&&C.k==="uma"&&!GM.badges.north&&glow>=1){/* لا نلمّح للسر */}
    if(flashT>0){x.globalAlpha=Math.min(1,flashT);gmPill(x,flashM,W/2,H-30,{fs:13,c:"#ffd796",bg:"rgba(11,8,34,.86)"});x.globalAlpha=1;}}
  size();intro();last=performance.now();raf=requestAnimationFrame(loop);const onR=()=>size();addEventListener("resize",onR);
  return {stop(){alive=false;cancelAnimationFrame(raf);removeEventListener("resize",onR);},pause(){if(paused||st.querySelector(".gm-pn"))return;paused=true;const p=gmPanel(st,`<h2>توقفت اللعبة</h2><div class="gm-btns"><button class="btn btn-accent gm-go" type="button">تابع</button></div>`);p.querySelector(".gm-go").onclick=()=>{p.remove();paused=false;last=performance.now();};}};}

/* ================= عجلة الفصول ================= */
const SN_HINT=["الصيف في نصفنا الشمالي: جرّب يونيو.","ليل القطب الطويل في شتائنا: جرّب ديسمبر.","مرة في الربيع ومرة في الخريف: جرّب مارس.","هنا المفاجأة: جرّب يناير.","سيدني في نصف الأرض الجنوبي، وصيفها في شتائنا.","الشمس أعلى ما تكون في أطول أيام السنة."];
function gmSeasons(st,hud){
  const box=el("div","gm-sn");st.append(box);
  box.innerHTML=`<div class="gm-sn-cv"><canvas class="gm-cv" aria-hidden="true"></canvas></div>
    <div class="gm-sn-pn">
      <div class="gm-sn-ms" aria-live="polite"><span class="gm-chip"></span><p class="gm-sn-q"></p><div class="gm-sn-act"></div></div>
      <div class="gm-sn-date"><button class="gm-sn-st" type="button" aria-label="يوم إلى الوراء">›</button><label><span class="gm-sn-d"></span><input type="range" min="1" max="365" step="1" aria-label="يوم السنة: حرّك الأرض في مدارها"></label><button class="gm-sn-st" type="button" aria-label="يوم إلى الأمام">‹</button></div>
      <div class="gm-sn-places"></div>
      <details class="gm-sn-tilt"><summary>مختبر: غيّر ميل محور الأرض</summary><label>ميل المحور: <b class="gm-sn-tv"></b><input type="range" min="0" max="40" step="0.01" value="23.44" aria-label="ميل محور الأرض بالدرجات"></label><p class="gm-small">الميل الحقيقي نحو 23.4 درجة. المهام تُحسب دائمًا بالميل الحقيقي.</p></details>
    </div>`;
  const cv=box.querySelector("canvas"),x=cv.getContext("2d"),dpr=Math.min(2,devicePixelRatio||1),RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  const rng=box.querySelector(".gm-sn-date input"),dl=box.querySelector(".gm-sn-d"),pl=box.querySelector(".gm-sn-places"),q=box.querySelector(".gm-sn-q"),chip=box.querySelector(".gm-sn-ms .gm-chip"),act=box.querySelector(".gm-sn-act");
  const tr=box.querySelector(".gm-sn-tilt input"),tv=box.querySelector(".gm-sn-tv");
  let W=0,H=0,raf=0,alive=true,last=0,doy=80,eps=SN_EPS,mi=Math.max(0,GM.seasons.stars.findIndex(s=>!s)),mt=0,hold=0,hinted=false,solved=false,drag=false,bg=[],pulse=0,paused=false;if(mi<0)mi=0;
  const LAM=[];for(let d=1;d<=365;d++)LAM.push(snLambda(d));
  function size(){const r=cv.parentNode.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";bg=gmStarfield(77,W,H,1700);}
  const onR=()=>size();addEventListener("resize",onR);
  const cx=()=>W*.5,cy=()=>H*.5,RO=()=>Math.min(W*.4,H*.38);
  /* موضع الأرض: خط الطول الشمسي من الأرض λ، والأرض عند λ+180 من الشمس. الاعتدال الربيعي يسارًا، والانقلاب الصيفي أسفل */
  const ePos=d=>{const h=(LAM[d-1]+180)*Math.PI/180;return [cx()+RO()*Math.cos(h),cy()-RO()*Math.sin(h)];};
  function setDay(d){doy=((Math.round(d)-1)%365+365)%365+1;rng.value=doy;upd();}
  function hm(h){if(h>=24)return "شمس 24 ساعة";if(h<=0)return "ليل 24 ساعة";const t=Math.round(h*60);return Math.floor(t/60)+" س "+(t%60)+" د";}
  function upd(){const lam=LAM[doy-1],de=snDecl(lam,eps);dl.textContent=snDate(doy);rng.setAttribute("aria-valuetext",snDate(doy));
    pl.innerHTML="";SN_PLACES.forEach(([n,lat])=>{const h=snDay(lat,de),noon=snNoon(lat,de),c=el("div","gm-sn-pl");
      c.innerHTML=`<div class="gm-sn-ph"><b>${n}</b><span>${hm(h)}</span></div><div class="gm-sn-bar" aria-hidden="true"><i style="width:${(h/24*100).toFixed(1)}%"></i></div><small>${noon>0?'الشمس ظهرًا: <b dir="ltr">'+gmNum(noon,1)+'°</b>':"تحت الأفق طول اليوم"}</small>`;
      c.setAttribute("aria-label",n+": النهار "+hm(h)+(noon>0?"، وارتفاع الشمس ظهرًا "+gmNum(noon,1)+" درجة":""));pl.append(c);});
    hud.innerHTML=`<span class="gm-h-ok">مهمة</span><span class="gm-h-sc">${Math.min(mi+1,SN_MS.length)}/${SN_MS.length}</span>`;
    if(eps===0)gmBadge("notilt");}
  function mission(){const M=SN_MS[mi];solved=false;hinted=false;mt=0;hold=0;chip.textContent="المهمة "+(mi+1)+" من "+SN_MS.length+" · "+M.n;q.textContent=M.q;act.innerHTML="";
    const h=el("button","btn gm-sn-h","تلميح");h.type="button";h.onclick=()=>{hinted=true;h.replaceWith(el("p","gm-small",SN_HINT[mi]));};act.append(h);
    if(mi>0||GM.seasons.stars[0]){const pk=el("button","btn","المهام");pk.type="button";pk.onclick=()=>gmLevels(st,SN_MS.map(m=>m.n),GM.seasons.stars,i=>{const pn=st.querySelector(".gm-pn");if(pn)pn.remove();mi=i;mission();},"اختر مهمة");act.append(pk);}
    upd();}
  function win(){solved=true;pulse=1;const s=hinted?(mt<=60?2:1):mt<=25?3:mt<=60?2:1;if(s>GM.seasons.stars[mi]){GM.seasons.stars[mi]=s;gmSave();}gmSfx("gate");gmVib(30);
    if(GM.seasons.stars.every(v=>v>0))gmBadge("seasons");
    chip.textContent="أحسنت · "+"★".repeat(s)+"☆".repeat(3-s);q.textContent=SN_MS[mi].done(doy);act.innerHTML="";
    const lastM=mi===SN_MS.length-1,nb=el("button","btn btn-accent",lastM?"النتيجة":"المهمة التالية");nb.type="button";
    nb.onclick=()=>{if(lastM){const tot=gmSum(GM.seasons.stars);gmResult(st,{title:"عجلة الفصول",score:tot,label:"نجمة من 18",stars:tot>=16?3:tot>=11?2:1,best:tot,isBest:false,art:["sun","earth","moon"],
        lines:["سبب الفصول ميل محور الأرض، لا قربها من الشمس.","جرّب «مختبر الميل» تحت: ماذا يحدث لو لم تكن الأرض مائلة؟"],ask:["K9","K84"],againLabel:"العب المهام من جديد",
        again:()=>{const pn=st.querySelector(".gm-pn");if(pn)pn.remove();mi=0;mission();},shareText:"أنهيت مهام «عجلة الفصول» بـ"+tot+" نجمة من 18 في صالة ألعاب أفق. تعرف ليش عندنا فصول؟"});}
      else{mi++;mission();}};act.append(nb);const ab=gmAskBtn(mi===3?"K9":mi===5?"K84":"K9");if(ab)act.append(ab);setTimeout(()=>nb.focus({preventScroll:true}),50);}
  rng.oninput=()=>{gmAudio();setDay(+rng.value);gmSfx("tick");};
  box.querySelectorAll(".gm-sn-st").forEach((b,i)=>b.onclick=()=>{setDay(doy+(i?1:-1));});
  tr.oninput=()=>{eps=+tr.value;tv.textContent=gmNum(eps,1)+"°";upd();};tv.textContent=gmNum(SN_EPS,1)+"°";
  /* السحب على المدار */
  const toDay=(px,py)=>{let h=Math.atan2(cy()-py,px-cx())*180/Math.PI,lam=((h-180)%360+360)%360,b=1,bd=1e9;for(let d=1;d<=365;d++){let dd=Math.abs(LAM[d-1]-lam);dd=Math.min(dd,360-dd);if(dd<bd){bd=dd;b=d;}}return b;};
  cv.addEventListener("pointerdown",ev=>{gmAudio();const b=cv.getBoundingClientRect(),px=ev.clientX-b.left,py=ev.clientY-b.top;if(Math.hypot(px-cx(),py-cy())<RO()*.45)return;drag=true;cv.setPointerCapture(ev.pointerId);setDay(toDay(px,py));ev.preventDefault();});
  cv.addEventListener("pointermove",ev=>{if(!drag)return;const b=cv.getBoundingClientRect(),d=toDay(ev.clientX-b.left,ev.clientY-b.top);if(d!==doy){setDay(d);if(d%7===0)gmSfx("tick");}});
  cv.addEventListener("pointerup",()=>{drag=false;});cv.addEventListener("pointercancel",()=>{drag=false;});
  function loop(t){if(!alive)return;const dt=Math.min(.05,(t-last)/1000)||0;last=t;
    if(!paused&&!st.querySelector(".gm-pn")){if(!solved){mt+=dt;if(SN_MS[mi].test(doy,SN_EPS)){hold+=dt;if(hold>.5)win();}else hold=0;}if(pulse>0)pulse=Math.max(0,pulse-dt*.7);}
    draw(t);raf=requestAnimationFrame(loop);}
  function draw(t){x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,W,H);gmDrawStars(x,bg,t,RM,.8);const X0=cx(),Y0=cy(),R=RO();
    /* المدار وأسماء الشهور */
    x.strokeStyle="rgba(196,171,255,.35)";x.lineWidth=1.2;x.setLineDash([3,6]);x.beginPath();x.arc(X0,Y0,R,0,7);x.stroke();x.setLineDash([]);
    x.font="600 10px Cairo,sans-serif";x.textAlign="center";x.textBaseline="middle";
    for(let m=0;m<12;m++){const d=Math.round((Date.UTC(2026,m,15)-Date.UTC(2026,0,1))/864e5)+1,h=(LAM[d-1]+180)*Math.PI/180;x.fillStyle="rgba(216,208,255,.6)";x.fillText(SN_MON[m],X0+(R+20)*Math.cos(h),Y0-(R+20)*Math.sin(h));}
    /* أقرب وأبعد نقطة */
    [[3,"أقرب نقطة"],[185,"أبعد نقطة"]].forEach(([d,n])=>{const [px,py]=ePos(d);x.fillStyle="rgba(255,215,150,.85)";x.beginPath();x.arc(px,py,2.6,0,7);x.fill();
      x.fillStyle="rgba(255,215,150,.75)";x.font="600 9.5px Cairo,sans-serif";x.fillText(n,X0+(px-X0)*.78,Y0+(py-Y0)*.78);});
    /* الشمس */
    {const g=x.createRadialGradient(X0,Y0,4,X0,Y0,R*.34);g.addColorStop(0,"#fffbe8");g.addColorStop(.3,"#ffd866");g.addColorStop(.55,"rgba(255,157,46,.45)");g.addColorStop(1,"rgba(255,157,46,0)");x.fillStyle=g;x.beginPath();x.arc(X0,Y0,R*.34,0,7);x.fill();}
    /* الأرض: نصفها المضاء نحو الشمس، وقطبها الشمالي مائل دائمًا إلى الاتجاه نفسه في الفضاء (أعلى الشاشة) */
    const [ex,ey]=ePos(doy),er=Math.max(11,R*.11),s=gmSprite("earth",Math.round(er),dpr);x.drawImage(s,ex-s.width/dpr/2,ey-s.height/dpr/2,s.width/dpr,s.height/dpr);
    {const a=Math.atan2(Y0-ey,X0-ex);x.save();x.beginPath();x.arc(ex,ey,er,0,7);x.clip();x.fillStyle="rgba(5,2,20,.62)";x.beginPath();x.arc(ex,ey,er+1,a+Math.PI/2,a+3*Math.PI/2);x.fill();x.restore();}
    const pk=er*1.55*Math.sin(eps*Math.PI/180)/Math.sin(SN_EPS*Math.PI/180)*.7;x.strokeStyle="#ffd796";x.lineWidth=2;x.lineCap="round";x.beginPath();x.moveTo(ex,ey+pk*.5);x.lineTo(ex,ey-pk-er*.4);x.stroke();
    x.fillStyle="#ffd796";x.font="800 10px Cairo,sans-serif";x.fillText("ش",ex,ey-pk-er*.4-8);
    if(pulse>0){x.strokeStyle="rgba(255,215,150,"+pulse+")";x.lineWidth=3;x.beginPath();x.arc(ex,ey,er+8+(1-pulse)*30,0,7);x.stroke();}
    /* نافذة جانبية: الأرض من الجنب والشمس على يمينها، والمحور يميل نحوها أو بعيدًا عنها بقدر ميل الشمس */
    const ir=Math.min(W*.13,H*.14,46),ix=W-ir-16,iy=ir+18,de=snDecl(LAM[doy-1],eps)*Math.PI/180;
    x.save();x.fillStyle="rgba(11,8,34,.7)";x.strokeStyle="rgba(196,171,255,.35)";x.beginPath();if(x.roundRect)x.roundRect(ix-ir-10,iy-ir-12,2*ir+20,2*ir+40,14);else x.rect(ix-ir-10,iy-ir-12,2*ir+20,2*ir+40);x.fill();x.stroke();
    x.fillStyle="rgba(255,216,102,.9)";for(let i=-2;i<=2;i++){x.globalAlpha=.5;x.fillRect(ix+ir+2,iy+i*ir*.35-.6,8,1.2);}x.globalAlpha=1;
    x.beginPath();x.arc(ix,iy,ir,0,7);x.fillStyle="#1d4da8";x.fill();x.save();x.clip();x.fillStyle="#2f74d8";x.beginPath();x.arc(ix,iy,ir,-Math.PI/2,Math.PI/2);x.fill();
    x.translate(ix,iy);x.rotate(de);/* خطوط العرض بعد الميل: الشمس يمينًا، فيميل الشمال نحوها حين يكون ميل الشمس موجبًا */
    const latY=l=>-Math.sin(l*Math.PI/180)*ir,latW=l=>Math.cos(l*Math.PI/180)*ir;
    [[0,"rgba(255,255,255,.5)"],[24.71,"#ffd796"],[-33.87,"#7ee0ff"]].forEach(([l,c])=>{x.strokeStyle=c;x.lineWidth=l?1.6:1;x.beginPath();x.moveTo(-latW(l),latY(l));x.lineTo(latW(l),latY(l));x.stroke();});
    x.restore();x.strokeStyle="#fff";x.lineWidth=1.5;x.beginPath();x.moveTo(ix-Math.sin(de)*ir*1.25,iy+Math.cos(de)*ir*1.25);x.lineTo(ix+Math.sin(de)*ir*1.25,iy-Math.cos(de)*ir*1.25);x.stroke();
    x.fillStyle="#fff";x.font="800 9px Cairo,sans-serif";x.textAlign="center";x.fillText("ش",ix+Math.sin(de)*ir*1.42,iy-Math.cos(de)*ir*1.42+3);
    x.fillStyle="#d8d0ff";x.font="600 9.5px Cairo,sans-serif";x.textAlign="center";x.fillText("الأرض من الجنب",ix,iy+ir+16);x.restore();
    {const l=24.71*Math.PI/180,px=-Math.cos(l)*ir,py=-Math.sin(l)*ir,yy=iy+px*Math.sin(de)+py*Math.cos(de);x.fillStyle="#ffd796";x.font="700 9px Cairo,sans-serif";x.textAlign="right";x.fillText("الرياض",ix-ir-12,yy+3);}}
  mission();setDay(GM.seasons.stars[0]?doy:80);size();
  /* المقاس يتبع مساحة الرسم كلما تغيّرت (مثل تغيّر طول نص المهمة تحته) */
  let ro=null;if(window.ResizeObserver){ro=new ResizeObserver(()=>size());ro.observe(cv.parentNode);}last=performance.now();raf=requestAnimationFrame(loop);
  return {stop(){alive=false;cancelAnimationFrame(raf);removeEventListener("resize",onR);if(ro)ro.disconnect();},pause(){}};}

/* ================= حارس الأرض ================= */
/* الأرض الكبيرة: محيط متدرج، وقارات خافتة، وسحب رقيقة، وجانب الليل بأضواء المدن، وحافة الغلاف الجوي. تُرسم مرة واحدة */
const gdEarthC={};
function gdEarth(k){if(gdEarthC[k])return gdEarthC[k];const r=GD_E.r,S2=Math.ceil(r*2.2),c=document.createElement("canvas");c.width=S2*k;c.height=S2*k;const x=c.getContext("2d");x.scale(k,k);const cx=S2/2,cy=S2/2,R=gmRnd(2026);
  x.save();x.beginPath();x.arc(cx,cy,r,0,7);x.clip();
  let g=x.createRadialGradient(cx-r*.3,cy-r*.45,r*.1,cx,cy,r*1.05);g.addColorStop(0,"#3d8fe8");g.addColorStop(.55,"#1a5bb8");g.addColorStop(1,"#0a2a66");x.fillStyle=g;x.fillRect(0,0,S2,S2);
  const land=[[-.35,-.55,.42],[.25,-.62,.3],[.5,-.3,.24],[-.6,-.15,.26],[.05,-.2,.2]];
  for(const [ax,ay,ar] of land)for(let i=0;i<26;i++){const a=R()*7,d=R()*ar*r,rr=r*(.05+R()*.09);x.fillStyle=R()<.25?"rgba(196,170,110,.55)":"rgba(70,140,80,.55)";x.beginPath();x.ellipse(cx+ax*r+Math.cos(a)*d,cy+ay*r+Math.sin(a)*d*.7,rr,rr*.7,R()*3,0,7);x.fill();}
  x.lineCap="round";for(let i=0;i<34;i++){const y0=cy-r+R()*r*1.1,x0=cx-r+R()*2*r,l=r*(.12+R()*.3);x.strokeStyle="rgba(255,255,255,"+(.18+R()*.28)+")";x.lineWidth=r*(.008+R()*.02);x.beginPath();x.moveTo(x0,y0);x.quadraticCurveTo(x0+l*.5,y0-r*.02,x0+l,y0+(R()-.5)*r*.03);x.stroke();}
  g=x.createLinearGradient(cx-r*.1,0,cx+r,0);g.addColorStop(0,"rgba(3,4,20,0)");g.addColorStop(.45,"rgba(3,4,20,.55)");g.addColorStop(1,"rgba(3,4,20,.85)");x.fillStyle=g;x.fillRect(0,0,S2,S2);
  for(let i=0;i<160;i++){const px=cx+r*(.35+R()*.6),py=cy-r+R()*r*.9;x.fillStyle="rgba(255,214,140,"+(.35+R()*.5)+")";x.fillRect(px,py,.9,.9);}
  g=x.createRadialGradient(cx-r*.35,cy-r*.55,r*.2,cx,cy,r);g.addColorStop(0,"rgba(255,255,255,.14)");g.addColorStop(.7,"rgba(255,255,255,0)");x.fillStyle=g;x.fillRect(0,0,S2,S2);x.restore();
  g=x.createRadialGradient(cx,cy,r*.97,cx,cy,r*1.08);g.addColorStop(0,"rgba(140,205,255,.75)");g.addColorStop(1,"rgba(140,205,255,0)");x.fillStyle=g;x.beginPath();x.arc(cx,cy,r*1.08,0,7);x.arc(cx,cy,r*.97,0,7,true);x.fill();
  return gdEarthC[k]=c;}
function gmGuard(st,hud){
  const cv=el("canvas","gm-cv");cv.setAttribute("aria-label","ساحة حارس الأرض: المس الكويكب الخطر لترسل مركبة تدفعه عن طريق الأرض");st.append(cv);
  const x=cv.getContext("2d"),dpr=Math.min(2,devicePixelRatio||1),RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,S=1,ox=0,oy=0,raf=0,alive=true,last=0,paused=false,state="intro",wave=0,score=0,shields=3,probes=0,ast=[],shots=[],fx=[],queue=[],qT=0,clock=0,stat=null,bg=[],flashT=0,flashM="",rnd=Math.random,binDone=false,shake=0;
  function size(){const r=st.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";
    S=Math.min(W/GD_W,H/GD_H);ox=(W-GD_W*S)/2;oy=(H-GD_H*S)/2;bg=gmStarfield(99,W,H,1400);}
  size();const onR=()=>size();addEventListener("resize",onR);
  const toW=(px,py)=>[(px-ox)/S,(py-oy)/S];
  const shieldI=on=>`<i class="${on?"":"off"}"><svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M12 2.5 4 5.6v6.1c0 4.8 3.4 8.6 8 9.8 4.6-1.2 8-5 8-9.8V5.6z" fill="currentColor"/></svg></i>`;
  function setHud(){hud.innerHTML=`<span class="gm-h-sc">${gmNum(score,0)}</span><span class="gm-h-pr" aria-label="${probes} مركبات"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M12 2c2.6 2.2 3.8 5 3.8 8.4V15l2.4 2.6V20l-3.6-1.4h-5.2L5.8 20v-2.4L8.2 15v-4.6C8.2 7 9.4 4.2 12 2z" fill="currentColor"/><circle cx="12" cy="10" r="1.7" fill="#160f3a"/></svg>${probes}</span><span class="gm-h-lv" aria-label="${shields} دروع باقية">${shieldI(shields>0)+shieldI(shields>1)+shieldI(shields>2)}</span>`;}
  function intro(){state="intro";const Wv=GD_WAVES[wave];
    const p=gmPanel(st,`<span class="gm-chip">الموجة ${wave+1} من ${GD_WAVES.length}</span><h2>${wave===0?"حارس الأرض":Wv[5]?"كويكب ضخم قادم":"موجة أسرع"}</h2>
      <p>${wave===0?"الكويكب الذي ينتهي خطه الأحمر على الأرض في طريقنا. المسه فنرسل له مركبة تدفعه جانبًا، كما فعلت مركبة DART مع الكويكب ديمورفوس.":Wv[5]?"الكويكب الضخم ثقيل: يحتاج أكثر من دفعة. ابدأ مبكرًا.":"الكويكبات أكثر وأسرع. لا تضيّع مركباتك على الكويكبات الآمنة."}</p>
      <p class="gm-small">${wave===0?"السر كله في التوقيت: الدفعة نفسها تحرف الكويكب البعيد كثيرًا، وتكاد لا تحرف القريب.":"معك "+Wv[4]+" مركبات و"+Wv[0]+" كويكبات."}</p>
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">ابدأ الموجة</button></div>`);
    p.querySelector(".gm-go").onclick=()=>{p.remove();start();};setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
  function start(){const [n,dz,s0,s1,pr,big]=GD_WAVES[wave];probes=pr;ast=[];shots=[];queue=[];stat={threat:0,saved:0,hit:0,wasted:0};
    const kinds=[];for(let i=0;i<n;i++)kinds.push(i<dz);for(let i=kinds.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[kinds[i],kinds[j]]=[kinds[j],kinds[i]];}
    kinds.forEach((d,i)=>queue.push({at:.6+i*(1.55-wave*.07)+rnd()*.5,d,big:false}));for(let b=0;b<big;b++)queue.push({at:2.5+b*5+rnd(),d:true,big:true});
    if(wave>=2&&!binDone&&rnd()<.5)queue.push({at:4+rnd()*4,d:true,big:false,bin:true});
    queue.sort((a,b)=>a.at-b.at);qT=0;state="play";setHud();}
  function spawn(q){const s0=GD_WAVES[wave][2],s1=GD_WAVES[wave][3],a=gdMake(rnd,q.d,q.big?s0*.8:s0,q.big?s1*.8:s1,q.big);if(!a)return;a.age=0;a.danger0=q.d;a.nudged=0;a.early=false;
    if(q.bin){a.r=16;a.moon={ang:rnd()*6,d:30,r:5};}
    const R=gmRnd(a.seed);a.shape=[];const n=q.big?14:10;for(let i=0;i<n;i++)a.shape.push(.72+R()*.34);a.cr=[];for(let i=0;i<(q.big?6:3);i++)a.cr.push([(R()-.5)*1.1,(R()-.5)*1.1,.12+R()*.16]);
    if(q.d)stat.threat++;ast.push(a);}
  /* اللمس: أقرب كويكب، وقمر الكويكب المزدوج أولًا */
  cv.addEventListener("pointerdown",ev=>{if(state!=="play"||paused)return;gmAudio();const b=cv.getBoundingClientRect(),[px,py]=toW(ev.clientX-b.left,ev.clientY-b.top),tol=(ev.pointerType==="touch"?22:12)/S;
    let best=null,bd=1e9,moonHit=false;for(const a of ast){if(a.dead||a.age<.25)continue;if(a.moon){const mx=a.x+Math.cos(a.moon.ang)*a.moon.d,my=a.y+Math.sin(a.moon.ang)*a.moon.d,d=Math.hypot(mx-px,my-py);if(d<a.moon.r+tol&&d<bd){bd=d;best=a;moonHit=true;continue;}}
      const d=Math.hypot(a.x-px,a.y-py);if(d<a.r+tol&&d<bd){bd=d;best=a;moonHit=false;}}
    if(!best)return;if(probes<=0){flash("نفدت مركباتك في هذه الموجة.");gmSfx("bad");return;}
    probes--;setHud();const sx=GD_E.x+(best.x-GD_E.x)/Math.hypot(best.x-GD_E.x,best.y-GD_E.y)*GD_E.r,sy=GD_E.y+(best.y-GD_E.y)/Math.hypot(best.x-GD_E.x,best.y-GD_E.y)*GD_E.r;
    shots.push({a:best,x:sx,y:sy,t:0,moon:moonHit,danger:gdHits(best)});gmSfx("launch");gmVib(10);});
  function flash(m){flashM=m;flashT=2.4;}
  function burst(wx,wy,col,n,sp){if(RM)n=Math.min(n,6);for(let i=0;i<n;i++){const a=rnd()*7,v=(sp||90)*(.3+rnd());fx.push({x:wx,y:wy,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:1,c:col});}}
  function arrive(s){const a=s.a;if(a.dead)return;burst(a.x,a.y,"#ffd796",18,120);gmSfx("ok",Math.min(6,a.nudged));gmVib(15);
    if(!s.danger){stat.wasted++;score=Math.max(0,score-40);flash("هذا الكويكب كان سيمر بعيدًا. مركبة ضائعة.");return;}
    const far=a.y<GD_H*.35;gdNudge(a);a.nudged++;if(!gdHits(a)){if(a.nudged===1&&far){a.early=true;gmBadge("early");}flash(a.nudged===1&&far?"دفعة مبكرة! انحرف بسهولة.":"انحرف عن الأرض!");}
    else if(a.big)flash("ما زال في طريقنا. ادفعه مرة أخرى.");else flash("دفعة متأخرة: لم تكفِ. جرّب مرة أخرى.");
    if(s.moon&&a.moon&&!binDone){binDone=true;gmBadge("dimor");flash("صدمت القمر الصغير، مثلما صدمت DART ديمورفوس!");}}
  function loop(t){if(!alive)return;const dt=Math.min(.05,(t-last)/1000)||0;last=t;
    if(!paused&&state==="play"){clock+=dt;qT+=dt;while(queue.length&&queue[0].at<=qT)spawn(queue.shift());
      for(const s of shots){s.t+=dt/.42;if(s.t>=1&&!s.done){s.done=true;arrive(s);}}shots=shots.filter(s=>!s.done);
      for(const a of ast){if(a.dead)continue;a.x+=a.vx*dt;a.y+=a.vy*dt;a.rot+=a.vr*dt;a.age+=dt;if(a.moon)a.moon.ang+=dt*1.6;
        if(Math.hypot(a.x-GD_E.x,a.y-GD_E.y)<GD_E.r+a.r*.6){a.dead=true;shields--;stat.hit++;shake=RM?0:.5;burst(a.x,a.y,"#ff8a5a",36,160);gmSfx("boom");gmVib([60,40,60]);setHud();flash("اصطدم كويكب بالأرض!");if(shields<=0){end();return;}}
        else if(a.x<-80||a.x>GD_W+80||a.y>GD_H+60||a.y<-200){a.dead=true;if(a.danger0){stat.saved++;score+=a.big?400:a.early?250:150;setHud();}}}
      ast=ast.filter(a=>!a.dead);if(!queue.length&&!ast.length&&!shots.length)waveEnd();}
    for(const f of fx){f.x+=f.vx*dt;f.y+=f.vy*dt;f.vx*=.96;f.vy*=.96;f.l-=dt*1.4;}fx=fx.filter(f=>f.l>0);if(flashT>0)flashT-=dt;if(shake>0)shake-=dt;
    draw(t);raf=requestAnimationFrame(loop);}
  function waveEnd(){state="between";const bonus=probes*30;score+=bonus;wave++;GM.guard.best=Math.max(GM.guard.best,wave);GM.guard.score=Math.max(GM.guard.score||0,score);gmSave();
    if(wave>=5)gmBadge("guard5");gmSfx("win");setHud();
    if(wave>=GD_WAVES.length){gmBadge("guardall");end(true);return;}
    const p=gmPanel(st,`<span class="gm-chip">انتهت الموجة ${wave}</span><h2>حرفت ${stat.saved} من ${stat.threat} كويكبات خطرة</h2>
      <p class="gm-small">${stat.hit?"اصطدم بالأرض "+stat.hit+". ":""}${stat.wasted?"ضاعت "+stat.wasted+" مركبات على كويكبات آمنة. ":""}مكافأة المركبات الباقية: ${bonus}.</p>
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">الموجة التالية</button></div>`);
    p.querySelector(".gm-go").onclick=()=>{p.remove();intro();};setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
  function end(won){state="over";const best=GM.guard.score||0,isBest=score>=best&&score>0;GM.guard.score=Math.max(best,score);GM.guard.best=Math.max(GM.guard.best,wave);gmSave();gmSfx(won?"gate":"lose");
    const sN=GM.guard.best>=8?3:GM.guard.best>=5?2:GM.guard.best>=3?1:0,cur=wave>=8?3:wave>=5?2:wave>=3?1:0;
    const p=gmResult(st,{title:"حارس الأرض",score,label:"نقطة",stars:cur,best:GM.guard.score,isBest,art:["earth","moon","ceres"],
      lines:[won?"صمدت الأرض أمام الموجات الثماني كلها!":"وصلت إلى الموجة "+(wave+1)+".","الفكرة نفسها في الواقع: كلما اكتُشف الكويكب أبكر، كفته دفعة أصغر.","النجوم: الموجة 3 لنجمة، و5 لنجمتين، و8 لثلاث."],ask:["K350","K66"],
      againLabel:"العب من جديد",again:()=>{wave=0;score=0;shields=3;const pn=st.querySelector(".gm-pn");if(pn)pn.remove();setHud();intro();},
      shareText:"حميت الأرض من الكويكبات حتى الموجة "+Math.min(8,wave+(won?0:1))+" وجمعت "+gmNum(score,0)+" نقطة في «حارس الأرض» بصالة ألعاب أفق. تقدر؟"});
    const bs=p.querySelector(".gm-bst")||p.querySelector(".gm-new");bs.textContent=(isBest?"رقم قياسي جديد! ":"")+"أعلى نتيجة لك: "+gmNum(GM.guard.score,0)+" · أبعد موجة: "+GM.guard.best+" · نجومك: "+sN+" من 3";}
  function rock(a,r,tt){x.save();x.translate(a.x,a.y);x.rotate(a.rot);const n=a.shape.length;
    const g=x.createRadialGradient(-r*.35,-r*.35,r*.1,0,0,r*1.1);g.addColorStop(0,a.big?"#c9b8a0":"#bfb3a2");g.addColorStop(.7,a.big?"#6e5d4b":"#6a6158");g.addColorStop(1,"#2c2620");x.fillStyle=g;
    x.beginPath();for(let i=0;i<n;i++){const an=i/n*Math.PI*2,rr=r*a.shape[i];x[i?"lineTo":"moveTo"](Math.cos(an)*rr,Math.sin(an)*rr);}x.closePath();x.fill();
    x.fillStyle="rgba(0,0,0,.25)";for(const [cx2,cy2,cr] of a.cr){x.beginPath();x.arc(cx2*r,cy2*r,cr*r,0,7);x.fill();}x.restore();}
  function draw(tt){x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,W,H);gmDrawStars(x,bg,tt,RM,.9);
    const sh=shake>0?(Math.random()-.5)*10*shake:0;x.setTransform(dpr*S,0,0,dpr*S,dpr*(ox+sh),dpr*oy);
    /* القمر بعيدًا */
    {const s=gmSprite("moon",14,Math.ceil(dpr*S)||1),sw=s.width/(Math.ceil(dpr*S)||1);x.globalAlpha=.85;x.drawImage(s,48-sw/2,90-sw/2,sw,sw);x.globalAlpha=1;}
    /* الأرض وغلافها */
    {const g=x.createRadialGradient(GD_E.x,GD_E.y,GD_E.r*.95,GD_E.x,GD_E.y,GD_E.r*1.12);g.addColorStop(0,"rgba(120,190,255,.55)");g.addColorStop(1,"rgba(120,190,255,0)");x.fillStyle=g;x.beginPath();x.arc(GD_E.x,GD_E.y,GD_E.r*1.12,0,7);x.fill();
      const k=Math.min(3,Math.ceil(dpr*S)||1),s=gdEarth(k),sw=s.width/k;x.drawImage(s,GD_E.x-sw/2,GD_E.y-sw/2,sw,sw);
      if(shields<3){x.strokeStyle="rgba(255,110,140,"+(.25+.15*Math.sin(tt*.006))+")";x.lineWidth=2;x.beginPath();x.arc(GD_E.x,GD_E.y,GD_E.r+6,Math.PI*1.1,Math.PI*1.9);x.stroke();}}
    /* المسارات المتوقعة */
    for(const a of ast){if(a.dead)continue;const m=gdMiss(a),hz=gdHits(a);
      if(a.age<.7){x.strokeStyle="rgba(196,171,255,"+(.5+.3*Math.sin(tt*.02))+")";x.setLineDash([2,4]);x.lineWidth=1;x.beginPath();x.arc(a.x,a.y,a.r+10,0,7);x.stroke();x.setLineDash([]);
        x.fillStyle="#c4abff";x.font="600 10px Cairo,sans-serif";x.textAlign="center";x.fillText("نرصده…",a.x,a.y-a.r-14);continue;}
      const T=hz?m.t:Math.min(14,Math.max(m.t,4)),ex=a.x+a.vx*T,ey=a.y+a.vy*T;
      x.strokeStyle=hz?"rgba(255,111,145,.85)":"rgba(196,171,255,.28)";x.lineWidth=hz?1.6:1;x.setLineDash(hz?[6,5]:[3,7]);x.lineDashOffset=-tt*.02;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(ex,ey);x.stroke();x.setLineDash([]);
      if(hz){/* مكان الاصطدام وعدّه */const ix=a.x+a.vx*m.t,iy=a.y+a.vy*m.t;x.strokeStyle="#ff6f91";x.lineWidth=2;x.beginPath();x.moveTo(ix-5,iy-5);x.lineTo(ix+5,iy+5);x.moveTo(ix+5,iy-5);x.lineTo(ix-5,iy+5);x.stroke();
        x.fillStyle="#ff9ab0";x.font="700 11px Cairo,sans-serif";x.textAlign="center";x.fillText(gmNum(Math.max(0,m.t-(GD_E.r-m.d)/Math.hypot(a.vx,a.vy)),1)+" ث",a.x+(a.x<GD_W/2?a.r+20:-a.r-20),a.y+4);
        if(wave===0&&stat&&stat.saved===0&&!a.nudged){x.strokeStyle="rgba(255,215,150,"+(.4+.4*Math.sin(tt*.008))+")";x.lineWidth=2;x.beginPath();x.arc(a.x,a.y,a.r+12,0,7);x.stroke();}}}
    /* الكويكبات */
    for(const a of ast){if(a.dead)continue;rock(a,a.r,tt);if(a.big){x.fillStyle="#ffd796";x.font="800 11px Cairo,sans-serif";x.textAlign="center";x.fillText("×"+Math.max(1,a.m-a.nudged),a.x,a.y+a.r+14);}
      if(a.moon){const mx=a.x+Math.cos(a.moon.ang)*a.moon.d,my=a.y+Math.sin(a.moon.ang)*a.moon.d;x.strokeStyle="rgba(255,255,255,.12)";x.beginPath();x.arc(a.x,a.y,a.moon.d,0,7);x.stroke();
        x.fillStyle="#a89a88";x.beginPath();x.arc(mx,my,a.moon.r,0,7);x.fill();}}
    /* المركبات المنطلقة */
    for(const s of shots){const a=s.a,u=Math.min(1,s.t),tx=s.moon&&a.moon?a.x+Math.cos(a.moon.ang)*a.moon.d:a.x,ty=s.moon&&a.moon?a.y+Math.sin(a.moon.ang)*a.moon.d:a.y,px=s.x+(tx-s.x)*u,py=s.y+(ty-s.y)*u;
      const g=x.createLinearGradient(s.x,s.y,px,py);g.addColorStop(0,"rgba(255,215,150,0)");g.addColorStop(1,"rgba(255,215,150,.9)");x.strokeStyle=g;x.lineWidth=2;x.beginPath();x.moveTo(s.x+(tx-s.x)*Math.max(0,u-.35),s.y+(ty-s.y)*Math.max(0,u-.35));x.lineTo(px,py);x.stroke();
      x.fillStyle="#fff";x.beginPath();x.arc(px,py,2.4,0,7);x.fill();}
    for(const f of fx){x.globalAlpha=Math.max(0,f.l);x.fillStyle=f.c;x.beginPath();x.arc(f.x,f.y,2,0,7);x.fill();}x.globalAlpha=1;
    x.setTransform(dpr,0,0,dpr,0,0);
    if(flashT>0){x.globalAlpha=Math.min(1,flashT);gmPill(x,flashM,W/2,Math.min(H-40,oy+GD_H*S*.78),{fs:13,c:"#ffd796",bg:"rgba(11,8,34,.86)"});x.globalAlpha=1;}
    if(state==="play")gmPill(x,"الموجة "+(wave+1)+" من "+GD_WAVES.length,W/2,20,{fs:12,c:"#d8d0ff"});}
  setHud();intro();last=performance.now();raf=requestAnimationFrame(loop);
  return {stop(){alive=false;cancelAnimationFrame(raf);removeEventListener("resize",onR);},pause(){if(paused||st.querySelector(".gm-pn")||state!=="play")return;paused=true;const p=gmPanel(st,`<h2>توقفت اللعبة</h2><div class="gm-btns"><button class="btn btn-accent gm-go" type="button">تابع</button></div>`);p.querySelector(".gm-go").onclick=()=>{p.remove();paused=false;last=performance.now();};}};}
