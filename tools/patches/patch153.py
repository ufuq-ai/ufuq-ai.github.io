# 2.19 «قفزة على كل عالم» (16 ديسمبر 2026): الترقية الثانية عشرة، لبطاقات «وزنك على الكواكب» و«عمرك على الكواكب» و«قمر الليلة» في صفحة «جرّب».
# الوزن: مشهد يقفز فيه رائد فضاء بالقوة نفسها على سطح كل عالم (أعلى قفزة وزمنها)، وبطاقات الأجرام أزرار تختار العالم.
# العمر: الكواكب تدور حول الشمس من يوم ميلادك حتى عمرك، وكل كوكب يحكي كم دار منذ ولادتك.
# القمر: شريط يقلّب أيام الشهر، ورسم من أعلى للأطوار، وموعد البدر والمحاق القادمين.
# تبقى معرّفات الخانات (w-in، w-out، a-in، a-out، t-moon) وبيضة «المظلوم» على بطاقة بلوتو كما هي.
# يُطبَّق بعد patch152 (2.18).
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)
JS_OLD="/* ---------- lab: planet hunt engine"
JS_NEW=r"""/* 2.19: «وزنك على الكواكب» و«عمرك على الكواكب» و«قمر الليلة» بحلّة جديدة.
   الوزن: رائد فضاء يقفز بالقوة نفسها (نصف متر على الأرض) فوق سطح كل عالم، والزمن حقيقي حتى 5 ثوانٍ.
   العمر: الكواكب تدور حول الشمس من يوم ميلادك حتى اليوم، والمدارات ليست بمقياس حقيقي.
   القمر: شريط لأيام الشهر، ورسم من أعلى يشرح الأطوار، وموعد البدر والمحاق القادمين.
   المشاهد داكنة في الوضعين، فألوانها ثابتة: ذهب النجوم للتمييز، وضوء القمر، ولون كل كوكب من صوره. */
const PL_C={"عطارد":["#c4bdb2","#6f6860"],"الزهرة":["#f5d9a2","#c08a3e"],"الأرض":["#9fe0ff","#1d5bd8"],"القمر":["#e6e3da","#8f8b82"],"المريخ":["#ec9568","#9c3f22"],"المشتري":["#f2cfa6","#b07a50"],"زحل":["#f5e6b4","#c4a25a"],"أورانوس":["#d2f7f6","#5fbcc8"],"نبتون":["#9db3ff","#2e47b8"],"بلوتو":["#f4e6d2","#b39478"]};
const PL_GAS=["المشتري","زحل","أورانوس","نبتون"];
const PW_V0=Math.sqrt(9.8); /* سرعة قفزة ترفعك نصف متر على الأرض، والساقان نفسهما في كل مكان */
const pwN=x=>x<10?x.toFixed(1):Math.round(x).toLocaleString("en-US");
const PW_SAY={
  "عطارد":"عطارد أصغر من الأرض بكثير، فجاذبيته أقل من نصف جاذبيتها.",
  "الزهرة":"الزهرة توأم الأرض في الحجم، فوزنك فيها قريب من وزنك هنا. لكن هواءها أثقل من هوائنا بنحو 90 مرة، وحرارتها تذيب الرصاص.",
  "القمر":"لهذا كان رواد أبولو يتنقلون على القمر بقفزات صغيرة متتالية، فهي أسهل هناك من المشي.",
  "المريخ":"على المريخ تقفز أعلى من قفزتك على الأرض بنحو مرتين ونصف.",
  "المشتري":"المشتري بلا سطح صلب، فتخيّل منصة عند قمة سحبه. هناك يصير جسمك أثقل بمرتين ونصف، وكل خطوة جهد.",
  "زحل":"زحل أكبر من الأرض بكثير، لكنه قليل الكثافة، فجاذبيته عند قمة سحبه قريبة من جاذبية الأرض.",
  "أورانوس":"قطر أورانوس أربعة أضعاف قطر الأرض، لكن جاذبيته عند قمة سحبه أقل قليلًا من جاذبيتها.",
  "نبتون":"جاذبية نبتون عند قمة سحبه أكبر قليلًا من جاذبية الأرض، وفيه أسرع رياح في المجموعة الشمسية.",
  "بلوتو":"على بلوتو تقفز نحو ثمانية أمتار، وتبقى في الهواء عشر ثوانٍ تقريبًا."
};
function plRR(g,x,y,w,h,r){g.beginPath();if(g.roundRect)g.roundRect(x,y,w,h,r);else g.rect(x,y,w,h);g.fill();}
function plStars(g,w,h,seed,n,a){const R=mulberry32(seed);for(let i=0;i<n;i++){const x=R()*w,y=R()*h,s=R();g.fillStyle=`rgba(255,250,235,${(a*(.25+s*.75)).toFixed(2)})`;g.fillRect(x,y,s>.92?1.6:1,s>.92?1.6:1);}}
/* رائد فضاء ينظر يمينًا: y عند قدميه، وs طوله بالبكسل، وsq للانضغاط عند القفز والهبوط */
function pwAstro(g,x,y,s,sq){
  const u=s/10.7;g.save();g.translate(x,y);g.scale(1+(1-sq)*.7,sq);
  g.fillStyle="#9aa3b8";plRR(g,-2.9*u,-7.7*u,1.5*u,3.9*u,.5*u);
  g.fillStyle="#dfe4ee";plRR(g,-1.7*u,-3.9*u,1.5*u,3.9*u,.7*u);plRR(g,.2*u,-3.9*u,1.5*u,3.9*u,.7*u);
  g.fillStyle="#7f879c";plRR(g,-2*u,-.8*u,1.9*u,.8*u,.35*u);plRR(g,0,-.8*u,2*u,.8*u,.35*u);
  const tg=g.createLinearGradient(-2*u,0,2.2*u,0);tg.addColorStop(0,"#ffffff");tg.addColorStop(1,"#c3cad8");g.fillStyle=tg;plRR(g,-2*u,-8*u,4.2*u,4.7*u,1.3*u);
  g.fillStyle="#e9edf4";plRR(g,1.5*u,-7.4*u,1.3*u,3.5*u,.65*u);
  g.fillStyle="#ff8a94";g.fillRect(-.7*u,-6.7*u,.55*u,.55*u);g.fillStyle="#7dffb0";g.fillRect(.05*u,-6.7*u,.55*u,.55*u);g.fillStyle="#8fb2ff";g.fillRect(.8*u,-6.7*u,.55*u,.55*u);
  g.fillStyle="#f6f8fc";g.beginPath();g.arc(.2*u,-9*u,1.8*u,0,7);g.fill();
  const vg=g.createLinearGradient(0,-10*u,0,-8*u);vg.addColorStop(0,"#ffe6a8");vg.addColorStop(1,"#c98a2e");g.fillStyle=vg;g.beginPath();g.ellipse(.8*u,-9*u,1.1*u,.85*u,0,0,7);g.fill();
  g.fillStyle="rgba(255,255,255,.75)";g.beginPath();g.ellipse(.5*u,-9.35*u,.38*u,.18*u,-.5,0,7);g.fill();
  g.restore();
}
/* سماء العالم وأرضه */
function pwWorld(g,w,h,gy,n){
  const [c1,c2]=PL_C[n],gas=PL_GAS.includes(n),R=mulberry32(n.length*97+n.charCodeAt(1));
  const sk=g.createLinearGradient(0,0,0,gy);
  if(n==="الزهرة"){sk.addColorStop(0,"#4a2c12");sk.addColorStop(1,"#c98a3c");}
  else if(n==="المريخ"){sk.addColorStop(0,"#0d0810");sk.addColorStop(1,"#5a3024");}
  else if(gas){sk.addColorStop(0,"#05040d");sk.addColorStop(1,n==="نبتون"||n==="أورانوس"?"#102048":"#22183a");}
  else{sk.addColorStop(0,"#04030b");sk.addColorStop(1,"#141029");}
  g.fillStyle=sk;g.fillRect(0,0,w,h);
  if(n!=="الزهرة")plStars(g,w,gy,n.charCodeAt(0)+n.length,Math.round(w*gy/(n==="المريخ"?900:420)),n==="المريخ"?.5:.9);
  if(n==="القمر"){const ex=w*.27,ey=gy*.2,er=Math.max(10,gy*.09),eg=g.createRadialGradient(ex-er*.3,ey-er*.3,1,ex,ey,er);eg.addColorStop(0,"#bfeaff");eg.addColorStop(.6,"#3f86e0");eg.addColorStop(1,"#1a3f9a");g.fillStyle=eg;g.beginPath();g.arc(ex,ey,er,0,7);g.fill();
    g.fillStyle="rgba(255,255,255,.7)";g.beginPath();g.ellipse(ex-er*.2,ey-er*.25,er*.45,er*.16,.3,0,7);g.fill();g.fillStyle="rgba(4,3,11,.55)";g.beginPath();g.arc(ex,ey,er,Math.PI*.5,Math.PI*1.5);g.fill();}
  if(n==="بلوتو"||n==="عطارد"){const sx=w*.3,sy=gy*.18,sr=n==="عطارد"?gy*.2:1.6,sg=g.createRadialGradient(sx,sy,0,sx,sy,sr*(n==="عطارد"?2.2:9));sg.addColorStop(0,"rgba(255,248,225,1)");sg.addColorStop(.25,"rgba(255,226,160,.6)");sg.addColorStop(1,"rgba(255,200,120,0)");g.fillStyle=sg;g.beginPath();g.arc(sx,sy,sr*(n==="عطارد"?2.2:9),0,7);g.fill();}
  if(n==="زحل"){g.save();g.strokeStyle="rgba(245,230,180,.55)";g.lineWidth=3;g.beginPath();g.ellipse(w*.55,gy*.95,w*.9,gy*.32,-.12,Math.PI*1.08,Math.PI*1.92);g.stroke();g.strokeStyle="rgba(245,230,180,.25)";g.lineWidth=7;g.beginPath();g.ellipse(w*.55,gy*.95,w*.84,gy*.29,-.12,Math.PI*1.1,Math.PI*1.9);g.stroke();g.restore();}
  if(gas){
    const bh=(h-gy)/5;for(let i=0;i<6;i++){g.fillStyle=i%2?c2:c1;g.globalAlpha=.9-i*.08;g.beginPath();const y0=gy+i*bh-2;g.moveTo(0,h);g.lineTo(0,y0);for(let x=0;x<=w;x+=8)g.lineTo(x,y0+Math.sin(x/23+i*1.7)*2.2);g.lineTo(w,h);g.fill();}
    g.globalAlpha=1;const pg=g.createLinearGradient(0,gy-4,0,gy+4);pg.addColorStop(0,"#5b637a");pg.addColorStop(1,"#272b3a");g.fillStyle=pg;plRR(g,w*.42-34,gy-3,w*.2+68,6,3);
    g.fillStyle="#ffd796";[0,1,2,3].forEach(k=>{g.beginPath();g.arc(w*.42-26+k*(w*.2+52)/3,gy,1.3,0,7);g.fill();});
  }else{
    const gr=g.createLinearGradient(0,gy,0,h);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.beginPath();g.moveTo(0,h);g.lineTo(0,gy+3);g.quadraticCurveTo(w/2,gy-5,w,gy+3);g.lineTo(w,h);g.fill();
    for(let i=0;i<w*(h-gy)/70;i++){const x=R()*w,y=gy+3+R()*(h-gy-3),r=.5+R()*1.4;g.fillStyle=R()<.5?"rgba(0,0,0,.16)":"rgba(255,255,255,.12)";g.fillRect(x,y,r,r);}
    if(n==="القمر"||n==="عطارد")for(let i=0;i<5;i++){const x=R()*w,y=gy+8+R()*(h-gy-12),r=3+R()*7;g.fillStyle="rgba(0,0,0,.14)";g.beginPath();g.ellipse(x,y,r,r*.3,0,0,7);g.fill();g.strokeStyle="rgba(255,255,255,.18)";g.lineWidth=1;g.beginPath();g.ellipse(x,y+.6,r,r*.3,0,0,Math.PI);g.stroke();}
    if(n==="المريخ"||n==="الزهرة")for(let i=0;i<6;i++){const x=R()*w,y=gy+6+R()*(h-gy-8),r=1.5+R()*3;g.fillStyle=n==="المريخ"?"#6e2f1a":"#5a3a1c";g.beginPath();g.ellipse(x,y,r,r*.6,0,Math.PI,0);g.fill();}
    if(n==="بلوتو"){g.fillStyle="rgba(255,255,255,.35)";g.beginPath();g.moveTo(w*.6,gy+1);g.lineTo(w*.68,gy-9);g.lineTo(w*.74,gy-3);g.lineTo(w*.8,gy-12);g.lineTo(w*.9,gy+2);g.fill();}
  }
  const hz=g.createLinearGradient(0,gy-10,0,gy+2);hz.addColorStop(0,"rgba(255,255,255,0)");hz.addColorStop(1,"rgba(255,240,210,.14)");g.fillStyle=hz;g.fillRect(0,gy-10,w,12);
}
function pwTool(){
  const wi=$("#w-in"),wo=$("#w-out"),cv=$("#w-cv"),hud=$("#w-hud"),st=$("#w-st"),say=$("#w-say"),jb=$("#w-jump"),still=eggStill();
  let sel=store.get("ufuq-pw","القمر");if(!BODIES.some(b=>b[0]===sel))sel="القمر";
  let raf=0,F=null,last=[0,1,1,0];
  const W=()=>Math.min(500,Math.max(0,parseFloat(wi.value)||0)),gOf=()=>BODIES.find(b=>b[0]===sel)[1];
  const fit=()=>F=k90Fit(cv,210);
  function paint(y,sq,peak,k){last=[y,sq,peak,k];const {g,w,h}=F||fit(),gv=gOf(),H=.5*9.8/gv,top=Math.max(3.5,H+3.4),gy=h-30,ppm=(gy-16)/top,Y=m=>gy-m*ppm;
    pwWorld(g,w,h,gy,sel);
    g.font="500 10px 'IBM Plex Mono',ui-monospace,monospace";g.textAlign="left";
    const step=top>9?2:1;for(let m=step;m<top;m+=step){const yy=Y(m);g.strokeStyle="rgba(255,255,255,.22)";g.lineWidth=1;g.beginPath();g.moveTo(8,yy);g.lineTo(15,yy);g.stroke();g.fillStyle="rgba(255,255,255,.55)";g.fillText(String(m),18,yy+3.5);}
    const x0=w*.4,x1=w*.58;
    if(top>3.3){const hx=Math.max(46,w*.14),hy=Y(3.05);g.strokeStyle="rgba(220,225,240,.55)";g.lineWidth=2;g.beginPath();g.moveTo(hx-16,gy);g.lineTo(hx-16,hy-16);g.lineTo(hx-4,hy-16);g.stroke();g.fillStyle="rgba(240,244,255,.85)";g.fillRect(hx-5,hy-26,3,24);g.strokeStyle="#ff9a5a";g.lineWidth=2.2;g.beginPath();g.ellipse(hx+7,hy,10,3,0,0,7);g.stroke();
      g.strokeStyle="rgba(255,255,255,.4)";g.lineWidth=.8;for(let i=-2;i<=2;i++){g.beginPath();g.moveTo(hx+7+i*4,hy+2);g.lineTo(hx+7+i*2.5,hy+12);g.stroke();}}
    g.setLineDash([4,4]);g.strokeStyle="rgba(143,178,255,.75)";g.lineWidth=1.2;g.beginPath();g.moveTo(x0-26,Y(.5));g.lineTo(x1+30,Y(.5));g.stroke();g.setLineDash([]);
    g.font="600 11px 'IBM Plex Sans Arabic',system-ui,sans-serif";g.textAlign="left";g.fillStyle="#8fb2ff";g.fillText("الأرض",x1+34,Y(.5)+4);
    const fx=k==null?x0:x0+(x1-x0)*k;
    if(peak){g.setLineDash([2,4]);g.strokeStyle="rgba(255,215,150,.85)";g.lineWidth=1.3;g.beginPath();g.moveTo(x0-26,Y(H));g.lineTo(x1+30,Y(H));g.stroke();g.setLineDash([]);
      g.font="600 11px 'IBM Plex Mono',ui-monospace,monospace";g.fillStyle="#ffd796";g.fillText(pwN(H),x1+34,Y(H)+4);}
    const s=Math.max(26,Math.min(84,1.75*ppm)),sh=Math.max(.25,1-y/(H+.6));
    if(k!=null&&k>0){g.fillStyle="rgba(255,215,150,.6)";const T=2*PW_V0/gv;for(let j=0;j<=24;j++){const kk=k*j/24,tt=kk*T,yy=PW_V0*tt-.5*gv*tt*tt;g.beginPath();g.arc(x0+(x1-x0)*kk,Y(Math.max(0,yy))-s*.45,1.1,0,7);g.fill();}}
    g.fillStyle=`rgba(0,0,0,${(.38*sh).toFixed(2)})`;g.beginPath();g.ellipse(fx+2,gy+1,s*.28*sh+3,3*sh+1,0,0,7);g.fill();
    pwAstro(g,fx,Y(y),s,sq);
  }
  function stats(){const w=W(),gv=gOf(),H=.5*9.8/gv,T=2*PW_V0/gv;
    hud.innerHTML=`<b>${sel}</b><small>جاذبيته ${pct(Math.round(gv/9.8*100))} من جاذبية الأرض</small>`;
    st.innerHTML=`<div><small>ميزانك هنا</small><b>${w?pwN(w*gv/9.8)+" <i>كجم</i>":"؟"}</b></div><div><small>أعلى قفزة</small><b>${pwN(H)} <i>م</i></b></div><div><small>في الهواء</small><b>${pwN(T)} <i>ثانية</i></b></div>`;
    say.textContent=PW_SAY[sel];}
  function tiles(){const w=W();wo.replaceChildren();if(!w){wo.append(el("p","muted","اكتب وزنك لترى النتيجة."));return;}
    BODIES.forEach(([n,gv])=>{const [p1,p2]=PL_C[n],c=el("button","out tl-t");c.type="button";c.style.setProperty("--p1",p1);c.style.setProperty("--p2",p2);c.setAttribute("aria-pressed",String(n===sel));
      const bar=el("span","tl-bar"),bi=el("i");bi.style.width=Math.max(4,Math.round(gv/24.79*100))+"%";bar.append(bi);
      c.append(el("small",null,n),el("b",null,pwN(w*gv/9.8)+" كجم"),bar);c.onclick=()=>{if(sel===n){jump();return;}sel=n;store.set("ufuq-pw",n);wo.querySelectorAll(".tl-t").forEach(t=>t.setAttribute("aria-pressed",String(t===c)));stats();jump();};wo.append(c);});}
  function jump(){cancelAnimationFrame(raf);const gv=gOf(),H=.5*9.8/gv,T=2*PW_V0/gv,D=Math.min(5,Math.max(.8,T)),pre=.2,post=.22;
    if(still){paint(H,1,true,.5);return;}
    const t0=performance.now();
    const fr=now=>{const s=(now-t0)/1000;
      if(s<pre)paint(0,1-.22*Math.sin(Math.PI*s/pre),false,null);
      else if(s<pre+D){const k=(s-pre)/D,tt=k*T,y=PW_V0*tt-.5*gv*tt*tt;paint(Math.max(0,y),1,y>=H*.98||k>.5,k);}
      else if(s<pre+D+post){paint(0,1-.18*Math.sin(Math.PI*(s-pre-D)/post),true,1);}
      else{paint(0,1,true,1);return;}
      raf=requestAnimationFrame(fr);};
    raf=requestAnimationFrame(fr);}
  wi.addEventListener("input",()=>{tiles();stats();});
  jb.onclick=jump;cv.onclick=jump;
  tiles();stats();fit();paint(0,1,false,null);
  const ro=new ResizeObserver(()=>{if(F&&Math.abs(F.w-k90W(cv))>2){fit();paint(...last);}});ro.observe(cv.parentElement);
  let io=null;if("IntersectionObserver" in window&&!still){io=new IntersectionObserver(es=>{if(es[0].isIntersecting){io.disconnect();io=null;setTimeout(jump,350);}},{threshold:.6});io.observe(cv);}
  const prev=stopStars;stopStars=()=>{cancelAnimationFrame(raf);ro.disconnect();if(io)io.disconnect();prev();};
}
/* العمر: تسعة مدارات، والأرض بينها مرجعًا */
const PA_ORB=[["عطارد",.2408,2.6],["الزهرة",.6152,3.6],["الأرض",1,3.8],["المريخ",1.8809,3],["المشتري",11.862,6.4],["زحل",29.457,5.4],["أورانوس",84.01,4.4],["نبتون",164.8,4.3],["بلوتو",247.9,2.4]];
const PA_Y={"عطارد":"88 يومًا","الزهرة":"225 يومًا","المريخ":"687 يومًا","المشتري":"11.9 سنة","زحل":"29.5 سنة","أورانوس":"84 سنة","نبتون":"165 سنة","بلوتو":"248 سنة"};
const PA_LAP=["مرة واحدة","مرتين","مرات","مرة"];
function paTool(){
  const ai=$("#a-in"),ao=$("#a-out"),cv=$("#a-cv"),yr=$("#a-yr"),say=$("#a-say"),pb=$("#a-play"),still=eggStill();
  let sel=null,F=null,raf=0,tNow=0;
  const A=()=>Math.min(120,Math.max(0,parseFloat(ai.value)||0)),fmtA=a=>Number.isInteger(a)?String(a):a.toFixed(1);
  const fit=()=>{const w=k90W(cv);F=k90Fit(cv,Math.round(Math.min(260,Math.max(196,w*.66))));};
  function paint(t){tNow=t;if(!F)fit();const {g,w,h}=F,cx=w/2,cy=h/2+6,RX=w/2-14,RY=Math.min(h/2-16,RX*.52);
    g.fillStyle="#06051a";g.fillRect(0,0,w,h);
    const nb=g.createRadialGradient(w*.85,h*.1,0,w*.85,h*.1,w*.6);nb.addColorStop(0,"rgba(140,80,255,.22)");nb.addColorStop(1,"rgba(140,80,255,0)");g.fillStyle=nb;g.fillRect(0,0,w,h);
    const nb2=g.createRadialGradient(w*.1,h*.95,0,w*.1,h*.95,w*.5);nb2.addColorStop(0,"rgba(79,216,255,.12)");nb2.addColorStop(1,"rgba(79,216,255,0)");g.fillStyle=nb2;g.fillRect(0,0,w,h);
    plStars(g,w,h,1919,Math.round(w*h/380),.85);
    const a0=-Math.PI/2,P=PA_ORB.map(([n,p,r],i)=>{const f=.17+.83*i/8,rx=RX*f,ry=RY*f,k=t/p,an=a0+2*Math.PI*k;return {n,p,r,rx,ry,k,an,x:cx+rx*Math.cos(an),y:cy+ry*Math.sin(an)};});
    P.forEach(o=>{const on=o.n===sel,c=PL_C[o.n][0];
      g.strokeStyle=on?c:o.k>=1?"rgba(255,215,150,.26)":"rgba(200,190,255,.17)";g.lineWidth=on?1.6:1;g.beginPath();g.ellipse(cx,cy,o.rx,o.ry,0,0,7);g.stroke();
      if(t>0){const fr=o.k%1;g.strokeStyle=c;g.globalAlpha=on?.95:.6;g.lineWidth=on?2.4:1.8;g.lineCap="round";g.beginPath();g.ellipse(cx,cy,o.rx,o.ry,0,a0,a0+2*Math.PI*(o.k>=1&&fr<.001?1:fr));g.stroke();g.globalAlpha=1;}});
    g.setLineDash([2,4]);g.strokeStyle="rgba(255,215,150,.35)";g.lineWidth=1;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx,cy-RY-6);g.stroke();g.setLineDash([]);
    const sg=g.createRadialGradient(cx,cy,0,cx,cy,22);sg.addColorStop(0,"#fffbe8");sg.addColorStop(.35,"#ffd77a");sg.addColorStop(.6,"rgba(255,170,60,.45)");sg.addColorStop(1,"rgba(255,150,40,0)");g.fillStyle=sg;g.beginPath();g.arc(cx,cy,22,0,7);g.fill();
    [...P].sort((a,b)=>a.y-b.y).forEach(o=>{const [c1,c2]=PL_C[o.n],on=o.n===sel,r=o.r*(.85+.3*(o.y-cy+RY)/(2*RY||1));
      if(on){g.fillStyle="rgba(255,215,150,.25)";g.beginPath();g.arc(o.x,o.y,r+6,0,7);g.fill();}
      const pg=g.createRadialGradient(o.x-r*.35,o.y-r*.35,.5,o.x,o.y,r);pg.addColorStop(0,c1);pg.addColorStop(1,c2);g.fillStyle=pg;g.beginPath();g.arc(o.x,o.y,r,0,7);g.fill();
      if(o.n==="زحل"){g.strokeStyle="rgba(245,230,180,.8)";g.lineWidth=1.2;g.beginPath();g.ellipse(o.x,o.y,r*2,r*.6,-.35,0,7);g.stroke();}
      if(on||(o.n==="الأرض"&&!sel)){g.font="600 11px 'IBM Plex Sans Arabic',system-ui,sans-serif";g.textAlign="center";g.fillStyle=on?"#ffd796":"#9fd0ff";g.fillText(o.n,o.x,o.y-r-6);}});
  }
  function line(){const a=A();if(!a){say.textContent="";return;}
    if(sel){const o=PA_ORB.find(x=>x[0]===sel),v=a/o[1],laps=Math.floor(v),fem=sel==="الزهرة";
      say.textContent=`سنة ${sel} ${PA_Y[sel]}. لو وُلدت هناك لكان عمرك ${v<1?"أقل من سنة":v.toFixed(1)+" سنة"}، ${laps?`و${fem?"دارت":"دار"} حول الشمس ${arN(laps,PA_LAP)} منذ ولادتك.`:`ولم ${fem?"تكمل":"يكمل"} دورة واحدة منذ ولادتك.`}`;return;}
    say.textContent=`منذ ولادتك دار عطارد حول الشمس ${arN(Math.floor(a/.2408),PA_LAP)}، ولم يقطع نبتون إلا ${pct(Math.max(1,Math.round(a/164.8*100)))} من دورته الأولى.`;}
  function tiles(){const a=A();ao.replaceChildren();if(!a){ao.append(el("p","muted","اكتب عمرك لترى النتيجة."));return;}
    BODIES.filter(b=>b[2]).forEach(([n,,p])=>{const v=a/p,[p1,p2]=PL_C[n],c=el("button","out tl-t");c.type="button";c.style.setProperty("--p1",p1);c.style.setProperty("--p2",p2);c.setAttribute("aria-pressed",String(n===sel));
      c.append(el("small",null,n),el("b",null,v<1?"أقل من سنة":v.toFixed(1)+" سنة"),el("em",null,"سنته "+PA_Y[n]));
      c.onclick=()=>{sel=sel===n?null:n;ao.querySelectorAll(".tl-t").forEach(t=>t.setAttribute("aria-pressed",String(t===c&&!!sel)));line();if(!raf)paint(tNow);};ao.append(c);});}
  function play(){cancelAnimationFrame(raf);raf=0;const a=A();yr.textContent=fmtA(a);if(!a){paint(0);return;}
    if(still){paint(a);return;}
    const D=Math.min(6,2.2+a*.05)*1000,t0=performance.now();
    const fr=now=>{const k=Math.min(1,(now-t0)/D),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,t=a*e;paint(t);yr.textContent=k<1?String(Math.floor(t)):fmtA(a);
      if(k<1)raf=requestAnimationFrame(fr);else raf=0;};
    raf=requestAnimationFrame(fr);}
  let tm=0;
  ai.addEventListener("input",()=>{tiles();line();const a=A();yr.textContent=fmtA(a);cancelAnimationFrame(raf);raf=0;paint(a);clearTimeout(tm);if(a&&!still)tm=setTimeout(play,700);});
  pb.onclick=play;
  tiles();line();yr.textContent=fmtA(A());fit();paint(A());
  const ro=new ResizeObserver(()=>{if(F&&Math.abs(F.w-k90W(cv))>2){fit();if(!raf)paint(tNow);}});ro.observe(cv.parentElement);
  let io=null;if("IntersectionObserver" in window&&!still){io=new IntersectionObserver(es=>{if(es[0].isIntersecting){io.disconnect();io=null;setTimeout(play,300);}},{threshold:.55});io.observe(cv);}
  const prev=stopStars;stopStars=()=>{cancelAnimationFrame(raf);clearTimeout(tm);ro.disconnect();if(io)io.disconnect();prev();};
}
/* القمر: بحاره كما تُرى من نصف الكرة الشمالي، والجانب المظلم يلمع قليلًا بضوء الأرض */
const MN_MARIA=[[33,48,10],[40,33,8],[57,34,6],[61,46,7],[72,38,4],[44,62,5],[68,56,4.5],[59,59,3.5],[31,61,4]];
function mnArt(m){
  const r=40,c=50,q=m.f<=.5?m.f:1-m.f,rx=r*Math.cos(2*Math.PI*q),d=`M ${c} ${c-r} A ${r} ${r} 0 0 1 ${c} ${c+r} A ${Math.abs(rx).toFixed(2)} ${r} 0 0 ${rx>0?0:1} ${c} ${c-r} Z`,tf=m.f>.5?' transform="translate(100 0) scale(-1 1)"':"";
  const ma=MN_MARIA.map(([x,y,s])=>`<circle cx="${x}" cy="${y}" r="${s}"/>`).join("");
  return `<svg viewBox="0 0 100 100" role="img" aria-label="${m.name}"><defs><radialGradient id="mnL" cx="42%" cy="40%" r="68%"><stop offset="0" stop-color="#fffbef"/><stop offset=".72" stop-color="#ece3c6"/><stop offset="1" stop-color="#c7bb96"/></radialGradient><radialGradient id="mnD" cx="45%" cy="42%" r="70%"><stop offset="0" stop-color="#2f2953"/><stop offset="1" stop-color="#17132c"/></radialGradient><clipPath id="mnC"><path d="${d}"${tf}/></clipPath></defs><circle cx="50" cy="50" r="40" fill="url(#mnD)"/><g fill="#fff" opacity=".05">${ma}</g><g clip-path="url(#mnC)"><circle cx="50" cy="50" r="40" fill="url(#mnL)"/><g fill="#a89c7b" opacity=".42">${ma}</g><circle cx="47" cy="76" r="1.6" fill="#fffdf4"/><circle cx="47" cy="76" r="4" fill="#fffdf4" opacity=".18"/></g><circle cx="50" cy="50" r="40" fill="none" stroke="rgba(255,255,255,.14)"/></svg>`;
}
/* من أعلى: الشمس من اليمين، والقمر يدور عكس عقارب الساعة */
function mnOrb(f){
  const th=2*Math.PI*f,mx=(78+48*Math.cos(th)).toFixed(1),my=(70-48*Math.sin(th)).toFixed(1);
  const rays=[22,70,118].map(y=>`<path d="M158 ${y} H134 m6 -4 l-6 4 l6 4" fill="none" stroke="#ffd796" stroke-opacity=".7" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>`).join("");
  return `<defs><linearGradient id="mnS" x1="1" x2="0"><stop offset="0" stop-color="#ffd796" stop-opacity=".38"/><stop offset="1" stop-color="#ffd796" stop-opacity="0"/></linearGradient><radialGradient id="mnE" cx="62%" cy="42%" r="70%"><stop offset="0" stop-color="#bfeaff"/><stop offset=".6" stop-color="#3f86e0"/><stop offset="1" stop-color="#1a3f9a"/></radialGradient></defs>
  <rect x="104" y="0" width="56" height="140" fill="url(#mnS)"/>${rays}
  <circle cx="78" cy="70" r="48" fill="none" stroke="rgba(200,190,255,.32)" stroke-dasharray="2 4"/>
  <path d="M40 34 A48 48 0 0 0 34 46" fill="none" stroke="rgba(200,190,255,.6)" stroke-width="1.2"/><path d="M31 41 l3 6 l4 -5" fill="none" stroke="rgba(200,190,255,.6)" stroke-width="1.2" stroke-linejoin="round"/>
  <line x1="78" y1="70" x2="${mx}" y2="${my}" stroke="#ffd796" stroke-opacity=".55" stroke-dasharray="3 3"/>
  <circle cx="78" cy="70" r="12" fill="url(#mnE)"/><path d="M78 58 A12 12 0 0 0 78 82 Z" fill="rgba(4,3,18,.58)"/>
  <circle cx="${mx}" cy="${my}" r="11" fill="#f1ead2" opacity=".1"/><circle cx="${mx}" cy="${my}" r="7" fill="#2c2650"/><path d="M${mx} ${(my-7).toFixed(1)} A7 7 0 0 1 ${mx} ${(+my+7).toFixed(1)} Z" fill="#f4ecd4"/>`;
}
/* موعد الطور k (عدد صحيح للمحاق، ونصف للبدر) من أشهر حدود «ميوس» (الفصل 49)، وخطؤه دقائق */
function mnPhaseAt(k){const T=k/1236.85,r=Math.PI/180,E=1-.002516*T,fl=Math.abs(k%1)>.25,s=Math.sin,
  M=(2.5534+29.1053567*k)*r,Mp=(201.5643+385.81693528*k)*r,F=(160.7108+390.67050284*k)*r,O=(124.7746-1.56375588*k)*r;
  let jd=2451550.09766+29.530588861*k+.00015437*T*T;
  jd+=(fl?-.40614:-.4072)*s(Mp)+(fl?.17302:.17241)*E*s(M)+(fl?.01614:.01608)*s(2*Mp)+(fl?.01043:.01039)*s(2*F)+(fl?.00734:.00739)*E*s(Mp-M)-(fl?.00515:.00514)*E*s(Mp+M)+(fl?.00209:.00208)*E*E*s(2*M)-.00111*s(Mp-2*F)-.00057*s(Mp+2*F)+.00056*E*s(2*Mp+M)-.00042*s(3*Mp)+.00042*E*s(M+2*F)+.00038*E*s(M-2*F)-.00024*E*s(2*Mp-M)-.00017*s(O);
  return (jd-2440587.5)*864e5-69e3;}
function mnNext(t,now){let k=Math.floor((now-Date.UTC(2000,0,6,18,14))/(29.530588861*864e5))+t;for(let i=0;i<4;i++,k++){const ms=mnPhaseAt(k);if(ms>now)return ms;}return now;}
const MN_PH=[["محاق",0],["هلال متزايد",.125],["تربيع أول",.25],["أحدب متزايد",.375],["بدر",.5],["أحدب متناقص",.625],["تربيع أخير",.75],["هلال متناقص",.875]];
function mnWhen(d){if(!d)return "الليلة";if(d===1)return "غدًا";if(d===-1)return "أمس";const n=Math.abs(d);return (d>0?"بعد ":"قبل ")+(n===2?"يومين":n<=10?n+" أيام":n+" يومًا");}
function mnTool(tm){
  tm.classList.add("mn-card");
  tm.innerHTML=`<span class="kick">قمر الليلة</span>
  <div class="tl-scene mn-scene"><div class="mn-art" id="mn-art"></div><figure class="mn-fig"><svg class="mn-orb" id="mn-orb" viewBox="0 0 160 140" role="img" aria-label="القمر حول الأرض كما يُرى من أعلى، وضوء الشمس يأتي من اليمين"></svg><figcaption>من أعلى: الشمس تضيء نصف القمر دائمًا</figcaption></figure></div>
  <div class="mn-info" aria-live="polite"><h3 id="mn-name"></h3><p id="mn-pct"></p><p class="muted" id="mn-age"></p></div>
  <div class="mn-scrub"><div class="mn-when"><span>قلّب أيام الشهر</span><b id="mn-when"></b><small id="mn-date"></small></div>
  <input type="range" class="mn-rng" id="mn-d" dir="ltr" min="-15" max="15" step="1" value="0" aria-label="اختر يومًا قبل الليلة أو بعدها بأسبوعين">
  <div class="mn-ends" dir="ltr"><span>قبل أسبوعين</span><button type="button" class="wow-again" id="mn-back" hidden>عُد إلى الليلة</button><span>بعد أسبوعين</span></div>
  <div class="mn-strip" id="mn-strip" dir="ltr"></div></div>
  <div class="mn-next" id="mn-next"></div>
  <p class="legend">حساب تقريبي من متوسط طول الشهر القمري (29.53 يومًا)، وقد يختلف عن الواقع بضع ساعات. والشكل كما يُرى من نصف الكرة الشمالي. وفي الرسم من أعلى ترى لماذا تتغير الأطوار: نصف القمر المواجه للشمس مضاء دائمًا، ونحن نرى من الأرض جزءًا مختلفًا منه كل ليلة.</p>`;
  const rng=$("#mn-d"),art=$("#mn-art"),orb=$("#mn-orb"),strip=$("#mn-strip"),back=$("#mn-back");
  MN_PH.forEach(([n,t])=>{const b=el("button","mn-ph");b.type="button";b.setAttribute("aria-label",n);b.title=n;b.innerHTML=moonSVG({f:t,name:n},26);b.dataset.f=t;
    b.onclick=()=>{const f0=moonNow().f;let d=((t-f0)%1+1)%1*SYN;if(d>15)d-=SYN;rng.value=String(Math.max(-15,Math.min(15,Math.round(d))));show();};strip.append(b);});
  function show(){const d=+rng.value||0,at=Date.now()+d*864e5,m=moonNow(at);
    art.innerHTML=mnArt(m);art.style.setProperty("--il",m.illum.toFixed(2));orb.innerHTML=mnOrb(m.f);
    $("#mn-name").textContent=m.name;$("#mn-pct").innerHTML=`مضاء منه نحو <b>${pct(Math.round(m.illum*100))}</b>`;$("#mn-age").textContent=`عمره ${m.age.toFixed(1)} يومًا منذ المحاق`;
    $("#mn-when").textContent=mnWhen(d);$("#mn-date").textContent=dateText(new Date(at));back.hidden=!d;
    strip.querySelectorAll(".mn-ph").forEach(b=>b.setAttribute("aria-pressed",String(b.title===m.name)));
    rng.style.setProperty("--p",((d+15)/30*100).toFixed(1)+"%");}
  rng.addEventListener("input",show);back.onclick=()=>{rng.value="0";show();};
  const nx=$("#mn-next");[["البدر القادم",.5],["المحاق القادم",0]].forEach(([k,t])=>{const dt=new Date(mnNext(t,Date.now())),c=el("div");c.append(el("small",null,k),el("b",null,daysText(dt)),el("span",null,dateText(dt)));nx.append(c);});
  show();
}

/* ---------- lab: planet hunt engine"""
CSS_OLD=".lab-cta{display:grid;"
CSS_NEW=r"""/* 2.19: «وزنك على الكواكب» و«عمرك على الكواكب» و«قمر الليلة». المشهد نافذة داكنة على الفضاء في الوضعين، وما تحته يتبع ألوان الموقع */
.tl-card{gap:12px}
.tl-scene{position:relative;border-radius:16px;overflow:hidden;background:#07061a;border:1px solid rgba(255,255,255,.1);box-shadow:inset 0 1px 0 rgba(255,255,255,.06),0 14px 34px rgba(10,6,40,.28)}
.tl-scene::after{content:"";position:absolute;inset-inline:22px;top:0;height:1px;background:linear-gradient(90deg,transparent,#ffd796,transparent);opacity:.75;pointer-events:none}
.tl-cv{display:block;width:100%;direction:ltr;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.tl-hud{position:absolute;inset-inline-start:14px;top:11px;display:flex;flex-direction:column;gap:0;color:#fff;text-shadow:0 1px 10px rgba(0,0,0,.75);pointer-events:none;max-width:62%}
.tl-hud b{font-family:var(--f-display);font-size:1.15rem;line-height:1.4}
.tl-hud small{font-size:.76rem;color:#e7e1ff;line-height:1.6}
.pa-hud{flex-direction:column-reverse}
.pa-hud b{font-size:1.9rem;line-height:1.1;color:#ffd796;font-variant-numeric:tabular-nums;text-shadow:0 0 18px rgba(255,215,150,.45)}
.tl-say{min-height:3.7em;margin:0;line-height:1.85;font-size:.94rem}
.tl-in{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.tl-in .num{flex:0 1 130px;min-height:46px}
.tl-go{position:relative;overflow:hidden;appearance:none;min-height:46px;padding:9px 20px;border-radius:999px;border:1px solid rgba(255,215,150,.7);background:linear-gradient(135deg,#ffe8b8,#ffd796 45%,#ffb98a);color:#1c1236;font:inherit;font-weight:700;cursor:pointer;box-shadow:0 6px 18px rgba(255,190,110,.28);transition:transform .15s,box-shadow .2s}
.tl-go:hover{box-shadow:0 8px 24px rgba(255,190,110,.42)}
.tl-go:active{transform:scale(.97)}
.tl-go:focus-visible,.tl-t:focus-visible,.mn-ph:focus-visible,.mn-rng:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.tl-grid{grid-template-columns:repeat(auto-fill,minmax(84px,1fr))}
.tl-t{appearance:none;font:inherit;color:inherit;text-align:start;border:1px solid var(--line);border-radius:12px;padding:8px 10px 10px;min-height:60px;display:flex;flex-direction:column;gap:1px;cursor:pointer;transition:border-color .2s,box-shadow .25s,transform .15s,background .2s}
.tl-t:hover{border-color:color-mix(in srgb,var(--accent) 45%,var(--line))}
.tl-t:active{transform:scale(.97)}
.tl-t small{display:flex;align-items:center;gap:6px}
.tl-t small::before{content:"";flex:none;width:10px;height:10px;border-radius:50%;background:radial-gradient(circle at 35% 35%,var(--p1),var(--p2));box-shadow:0 0 0 1px rgba(0,0,0,.12)}
.tl-t b{font-family:var(--f-display);font-size:.98rem;line-height:1.5}
.tl-t em{font-style:normal;font-size:.72rem;line-height:1.5;color:var(--muted)}
.tl-t[aria-pressed="true"]{border-color:var(--accent);background:var(--accent-soft);box-shadow:0 0 0 1px var(--accent)}
.tl-bar{display:block;height:4px;margin-top:5px;border-radius:4px;background:var(--line);overflow:hidden}
.tl-bar i{display:block;height:100%;border-radius:4px;background:linear-gradient(90deg,var(--p2),var(--p1))}
.pw-st{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.pw-st div{background:var(--surface-2);border-radius:12px;padding:8px 10px;display:flex;flex-direction:column;min-width:0}
.pw-st small{font-size:.74rem;color:var(--muted)}
.pw-st b{font-family:var(--f-display);font-size:1.3rem;line-height:1.35;color:var(--accent);font-variant-numeric:tabular-nums;white-space:nowrap}
.pw-st i{font-style:normal;font-size:.78rem;font-weight:600;color:var(--muted)}
/* القمر */
.mn-scene{display:grid;grid-template-columns:minmax(0,.92fr) minmax(0,1.08fr);align-items:center;gap:12px;padding:16px 14px 12px;background:radial-gradient(70% 90% at 25% 40%,rgba(241,234,210,.10),transparent 62%),radial-gradient(80% 120% at 100% 100%,rgba(140,80,255,.28),transparent 62%),#07061a}
.mn-scene::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:.8;background-image:radial-gradient(1px 1px at 12% 18%,#fff,transparent),radial-gradient(1px 1px at 33% 82%,#fff,transparent),radial-gradient(1px 1px at 52% 12%,#fff,transparent),radial-gradient(1.4px 1.4px at 88% 22%,#fff,transparent),radial-gradient(1px 1px at 70% 66%,#fff,transparent),radial-gradient(1px 1px at 8% 64%,#fff,transparent),radial-gradient(1px 1px at 44% 48%,rgba(255,255,255,.7),transparent),radial-gradient(1px 1px at 94% 86%,#fff,transparent)}
.mn-art{position:relative;max-width:168px;width:100%;margin-inline:auto}
.mn-art svg{display:block;width:100%;height:auto;filter:drop-shadow(0 0 calc(4px + var(--il,.5) * 22px) rgba(255,240,205,calc(.15 + var(--il,.5) * .35)))}
.mn-fig{position:relative;margin:0;display:flex;flex-direction:column;align-items:center;gap:2px}
.mn-orb{display:block;width:100%;max-width:220px;height:auto;direction:ltr}
.mn-fig figcaption{font-size:.72rem;line-height:1.6;color:#cfc8ee;text-align:center}
.mn-info h3{font-size:1.2rem}
.mn-info p{margin:0;line-height:1.8}
.mn-info b{color:var(--accent)}
.mn-scrub{display:flex;flex-direction:column;gap:6px;padding:12px;border-radius:14px;background:var(--surface-2)}
.mn-when{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px}
.mn-when span{font-size:.82rem;color:var(--muted)}
.mn-when b{font-family:var(--f-display);font-size:1.05rem;color:var(--accent)}
.mn-when small{font-size:.78rem;color:var(--muted)}
.mn-rng{-webkit-appearance:none;appearance:none;width:100%;height:44px;margin:0;background:transparent;cursor:pointer;touch-action:pan-y}
.mn-rng::-webkit-slider-runnable-track{height:6px;border-radius:6px;background:linear-gradient(90deg,#2c2650,#f1ead2 50%,#2c2650)}
.mn-rng::-moz-range-track{height:6px;border-radius:6px;background:linear-gradient(90deg,#2c2650,#f1ead2 50%,#2c2650)}
.mn-rng::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;margin-top:-10px;border-radius:50%;background:radial-gradient(circle at 38% 36%,#fffbef,#e6dcbc 70%,#bdb08a);border:2px solid #ffd796;box-shadow:0 0 14px rgba(255,215,150,.6)}
.mn-rng::-moz-range-thumb{width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 38% 36%,#fffbef,#e6dcbc 70%,#bdb08a);border:2px solid #ffd796;box-shadow:0 0 14px rgba(255,215,150,.6)}
.mn-ends{display:flex;align-items:center;justify-content:space-between;gap:8px;font-size:.74rem;color:var(--muted);margin-top:-6px}
.mn-ends .wow-again{min-height:32px;color:var(--accent);opacity:1}
.mn-strip{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:4px;margin-top:4px}
.mn-ph{appearance:none;display:grid;place-items:center;min-height:44px;padding:0;border:1px solid transparent;border-radius:10px;background:transparent;cursor:pointer;transition:background .2s,border-color .2s,transform .15s}
.mn-ph svg{width:26px;height:26px;display:block}
.mn-ph:hover{background:var(--surface)}
.mn-ph:active{transform:scale(.94)}
.mn-ph[aria-pressed="true"]{border-color:var(--accent);background:var(--surface)}
.mn-next{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.mn-next div{border:1px solid var(--line);border-radius:12px;padding:9px 12px;display:flex;flex-direction:column}
.mn-next small{font-size:.76rem;color:var(--muted)}
.mn-next b{font-family:var(--f-display);font-size:1.08rem;line-height:1.5}
.mn-next span{font-size:.8rem;color:var(--muted)}
@media (prefers-reduced-motion:no-preference){
  .tl-go::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.55) 50%,transparent 70%);transform:translateX(-120%);animation:tl-sh 4.5s ease-in-out 1.2s infinite;pointer-events:none}
  .mn-art svg{transition:filter .5s}
  .tl-t b{transition:color .2s}
}
@keyframes tl-sh{0%,70%{transform:translateX(-120%)}100%{transform:translateX(120%)}}
.lab-cta{display:grid;"""
TPL_OLD=r"""    <div class="card" id="t-weight">
      <span class="kick">وزنك على الكواكب</span>
      <label class="field" for="w-in">كم يقرأ الميزان على الأرض؟ (كجم)</label>
      <input class="num" id="w-in" type="number" inputmode="decimal" min="1" max="500" value="50">
      <div class="out-grid" id="w-out"></div>
      <p class="legend">كتلتك لا تتغير، لكن الجاذبية تختلف من جرم إلى آخر فيتغير ما يقرؤه الميزان. الكواكب الغازية بلا سطح صلب، والقيمة عند قمة سحبها.</p>
    </div>
    <div class="card" id="t-age">
      <span class="kick">عمرك على الكواكب</span>
      <label class="field" for="a-in">كم عمرك بالسنوات الأرضية؟</label>
      <input class="num" id="a-in" type="number" inputmode="decimal" min="1" max="120" value="15">
      <div class="out-grid" id="a-out"></div>
      <p class="legend">سنة الكوكب هي مدة دورته حول الشمس. كلما ابتعد الكوكب عن الشمس طالت سنته.</p>
    </div>
"""
TPL_NEW=r"""    <div class="card tl-card" id="t-weight">
      <span class="kick">وزنك على الكواكب</span>
      <div class="tl-scene pw-scene"><canvas id="w-cv" class="tl-cv" role="img" aria-label="رائد فضاء يقفز على سطح العالم الذي تختاره، ومسطرة بالأمتار"></canvas><div class="tl-hud" id="w-hud"></div></div>
      <div class="pw-st" id="w-st"></div>
      <p class="tl-say" id="w-say" aria-live="polite"></p>
      <label class="field" for="w-in">كم يقرأ الميزان على الأرض؟ (كجم)</label>
      <div class="tl-in"><input class="num" id="w-in" type="number" inputmode="decimal" min="1" max="500" value="50"><button type="button" class="tl-go" id="w-jump">اقفز ↑</button></div>
      <div class="out-grid tl-grid" id="w-out"></div>
      <p class="legend">كتلتك لا تتغير، لكن الجاذبية تختلف من جرم إلى آخر فيتغير ما يقرؤه الميزان. الكواكب الغازية بلا سطح صلب، والقيمة عند قمة سحبها. وفي المشهد تقفز بالقوة التي ترفعك نصف متر على الأرض (الخط الأزرق)، والخط الذهبي أعلى قفزتك هناك، والسلة على ارتفاع سلة كرة السلة (3.05 م)، والأرقام على اليسار بالأمتار.</p>
    </div>
    <div class="card tl-card" id="t-age">
      <span class="kick">عمرك على الكواكب</span>
      <div class="tl-scene pa-scene"><canvas id="a-cv" class="tl-cv" role="img" aria-label="الكواكب تدور حول الشمس من يوم ميلادك حتى اليوم"></canvas><div class="tl-hud pa-hud"><small>عمرك على الأرض</small><b id="a-yr">15</b></div></div>
      <p class="tl-say" id="a-say" aria-live="polite"></p>
      <label class="field" for="a-in">كم عمرك بالسنوات الأرضية؟</label>
      <div class="tl-in"><input class="num" id="a-in" type="number" inputmode="decimal" min="1" max="120" value="15"><button type="button" class="tl-go" id="a-play">شغّل عمرك ▶</button></div>
      <div class="out-grid tl-grid" id="a-out"></div>
      <p class="legend">سنة الكوكب هي مدة دورته حول الشمس، وكلما ابتعد عن الشمس طالت سنته. في الرسم تبدأ الكواكب على خط واحد يوم ميلادك لتسهل المقارنة، والمدارات ليست بمقياسها الحقيقي. اضغط على كوكب لترى قصته.</p>
    </div>
"""
MOON_OLD=r"""  tm.innerHTML=`<span class="kick">قمر الليلة</span><div class="moon-big">${moonSVG(m,120)}<div><h3>${m.name}</h3><p>مضاء منه نحو <b>${pct(Math.round(m.illum*100))}</b></p><p class="muted">عمره ${m.age.toFixed(1)} يومًا منذ المحاق</p></div></div><p class="legend">حساب تقريبي من متوسط طول الشهر القمري (29.53 يومًا)، وقد يختلف عن الواقع بضع ساعات. والشكل كما يُرى من نصف الكرة الشمالي.</p>`;"""
MOON_NEW=r"""  mnTool(tm); /* 2.19 */"""
CALC_OLD=r"""  const wi=$("#w-in"),wo=$("#w-out");
  const pw=()=>{const w=Math.min(500,Math.max(0,parseFloat(wi.value)||0));wo.replaceChildren();if(!w){wo.append(el("p","muted","اكتب وزنك لترى النتيجة."));return;}BODIES.forEach(([n,g])=>{const c=el("div","out");c.append(el("small",null,n),el("b",null,(w*g/9.8).toFixed(1)+" كجم"));wo.append(c);});};
  wi.addEventListener("input",pw);pw();
  const ai=$("#a-in"),ao=$("#a-out");
  const pa=()=>{const a=Math.min(120,Math.max(0,parseFloat(ai.value)||0));ao.replaceChildren();if(!a){ao.append(el("p","muted","اكتب عمرك لترى النتيجة."));return;}BODIES.filter(b=>b[2]).forEach(([n,,p])=>{const v=a/p;const c=el("div","out");c.append(el("small",null,n),el("b",null,v<1?"أقل من سنة":v.toFixed(1)+" سنة"));ao.append(c);});};
  ai.addEventListener("input",pa);pa();
"""
CALC_NEW=r"""  const wo=$("#w-out"),ao=$("#a-out");pwTool();paTool(); /* 2.19 */
"""
CL_NEW=r""" {v:"2.19",date:"2026-12-16",title:"قفزة على كل عالم",items:["صارت «وزنك على الكواكب» مشهدًا: رائد فضاء يقفز بالقوة نفسها على سطح العالم الذي تختاره، فترى كم يرتفع وكم يبقى في الهواء، من 20 سنتيمترًا على المشتري إلى نحو ثمانية أمتار على بلوتو.","وفي «عمرك على الكواكب» تدور الكواكب حول الشمس من يوم ميلادك حتى اليوم، واضغط على أي كوكب لترى كم دار حولها منذ ولادتك.","و«قمر الليلة» صار يقلّب أيام الشهر: اسحب الشريط لترى القمر قبل الليلة أو بعدها بأسبوعين، ومعه رسم من أعلى يشرح لماذا تتغير الأطوار، وموعد البدر والمحاق القادمين."]},
"""
edit('src/ai-horizon.html',[
 (JS_OLD,JS_NEW),(CSS_OLD,CSS_NEW),(TPL_OLD,TPL_NEW),(MOON_OLD,MOON_NEW),(CALC_OLD,CALC_NEW),
 ("الإصدار 2.18 · آخر تحديث 16 ديسمبر 2026","الإصدار 2.19 · آخر تحديث 16 ديسمبر 2026"),
 (' {v:"2.18",date:"2026-12-16",title:"تحديات المفاجآت",items:[',CL_NEW+' {v:"2.18",date:"2026-12-16",title:"تحديات المفاجآت",items:['),
])
