/* ===== 3.10 «صالة ألعاب أفق» (#games): ثلاث ألعاب فلكية قصيرة، بطلب خالد (19 ديسمبر 2026) =====
   «صيد السماء» (اصطد أجرام فئة معيّنة وهي تطير)، و«ميزان الكون» (أيهما أكبر/أبعد/أسخن؟ بأرقام جدول ناسا)، و«مقلاع الجاذبية»
   (أطلق مسبارًا تلفه الجاذبية إلى البوابة). ومعها «تحدي اليوم» (عشرة أسئلة ميزان، نفسها لكل الناس في اليوم بتوقيت السعودية)،
   ورتب ونجوم وأوسمة، وثلاثة أسرار، وصوت مصنوع بالكود، وبطاقة نتيجة تُشارك صورة.
   كل رقم في «ميزان الكون» من جدول ناسا للكواكب (GM_FS)، وكل رقم منها موجود في معلومات الموسوعة K340-K345، فـ«اسأل أفق» يجيب عنه.
   والتصنيف في «صيد السماء» من K302 (صخرية وعمالقة) وK114 (الكواكب القزمة). وشرح «مساعدة الجاذبية» في K339.
   لا شيء يخرج من جهاز الزائر: النتائج في localStorage تحت ufuq-gm. والعدّاد يحسب «بدأ لعبة» فقط، بلا نتائج ولا بيانات شخصية. */
const GMSRC={"fs":["https://nssdc.gsfc.nasa.gov/planetary/factsheet/","ناسا: جدول بيانات الكواكب"],
 "pl":["https://science.nasa.gov/solar-system/planets/","ناسا: كواكب المجموعة الشمسية"],
 "dw":["https://science.nasa.gov/dwarf-planets/","ناسا: الكواكب القزمة"],
 "ga":["https://science.nasa.gov/learn/basics-of-space-flight/chapter4-1/","ناسا (أساسيات رحلات الفضاء): مسارات مساعدة الجاذبية"],
 "vg":["https://science.nasa.gov/mission/voyager/voyager-golden-record-overview/","ناسا: الأسطوانة الذهبية في فوييجر"]};

/* الأجرام: [الاسم، الفئة، رقم المعلومة، يدور حول] */
const GM_B={
 mercury:["عطارد","rocky","K19"],venus:["الزهرة","rocky","K77"],earth:["الأرض","rocky","K84"],mars:["المريخ","rocky","K20"],
 jupiter:["المشتري","giant","K97"],saturn:["زحل","giant","K23"],uranus:["أورانوس","giant","K24"],neptune:["نبتون","giant","K106"],
 pluto:["بلوتو","dwarf","K30"],ceres:["سيريس","dwarf","K113"],eris:["إيريس","dwarf","K114"],haumea:["هاوميا","dwarf","K114"],makemake:["ماكيماكي","dwarf","K114"],
 moon:["القمر","moon","","الأرض"],ganymede:["غانيميد","moon","K101","المشتري"],titan:["تيتان","moon","K27","زحل"],europa:["يوروبا","moon","K26","المشتري"],
 io:["آيو","moon","","المشتري"],callisto:["كاليستو","moon","","المشتري"],enceladus:["إنسيلادوس","moon","K26","زحل"],triton:["ترايتون","moon","K108","نبتون"],charon:["شارون","moon","K148","بلوتو"],
 sun:["الشمس","star","K70"]};
const GM_KIND={rocky:"كوكب صخري",giant:"كوكب عملاق",dwarf:"كوكب قزم",moon:"قمر",star:"نجم"};

/* ---------- رسم الأجرام (مرة واحدة لكل جرم وحجم، ثم تُنسخ الصورة) ---------- */
const GM_ART={
 mercury:{c:["#c9bdb3","#8a7f77","#4a433e"],cr:14},
 venus:{c:["#fff1c7","#e8c27a","#a8783a"],bd:["rgba(255,250,230,.35)","rgba(190,140,70,.25)"],atm:"#ffe3a0"},
 earth:{c:["#7cc4ff","#2f74d8","#0f2f74"],earth:1,atm:"#8fd0ff"},
 mars:{c:["#ffa46b","#d4562b","#6f2414"],spots:["rgba(90,30,15,.45)"],cap:1,atm:"#ffb38a"},
 jupiter:{c:["#f6e6cc","#d6a878","#7a4f2e"],bd:["#e7cfac","#b9845a","#f3e3c6","#a96f45","#e9d3b0","#c08f62","#f1dfc0"],grs:1},
 saturn:{c:["#f7ecc6","#dcc086","#7d6332"],bd:["#efdcaa","#d9bd80","#f4e6bc","#cdb071","#eedbab"],ring:"sat"},
 uranus:{c:["#e3fdff","#93e0ea","#3d8f9e"],ring:"ura",atm:"#b8f6ff"},
 neptune:{c:["#8fb1ff","#3c63f0","#14247a"],bd:["rgba(120,160,255,.3)","rgba(20,40,140,.25)"],dark:1,atm:"#7fa0ff"},
 pluto:{c:["#f0d9c0","#b98d6a","#5c3e2b"],heart:1},
 ceres:{c:["#c2beb9","#85807b","#403d3a"],cr:9,bright:1},
 eris:{c:["#ffffff","#d9d6d2","#8e8a86"],cr:4},
 haumea:{c:["#ffffff","#d6dbe3","#7f8794"],oval:1},
 makemake:{c:["#f3c39c","#c47f55","#6b3a22"],cr:4},
 moon:{c:["#f0efeb","#b4b2ad","#5d5b58"],maria:1,cr:10},
 ganymede:{c:["#d9cbb5","#9c8a72","#4e4335"],grooves:1,cr:6},
 titan:{c:["#ffd28a","#e0962f","#7a4510"],haze:1,atm:"#ffc56b"},
 europa:{c:["#fff8ea","#e5d3b4","#9a8462"],cracks:1},
 io:{c:["#fff7a8","#e8c43a","#9a6a10"],volc:1},
 callisto:{c:["#9a8b78","#5e5243","#2a241d"],cr:22,crl:1},
 enceladus:{c:["#ffffff","#e8f3fa","#9fb7c6"],tiger:1},
 triton:{c:["#fbe7e2","#d5b2ab","#7f625d"],cr:5},
 charon:{c:["#d6d0ca","#958f89","#4a4642"],pole:1,cr:5},
 sun:{sun:1}};
function gmRnd(seed){let a=seed>>>0||1;return ()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};}
function gmHash(s){let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619);}return h>>>0;}
const gmSprC={};
/* يرجع لوحة مربعة طول ضلعها 2.6r تقريبًا (لتتسع الحلقات والهالة)، والجرم في وسطها */
function gmSprite(k,r,dpr){const key=k+"|"+r+"|"+dpr;if(gmSprC[key])return gmSprC[key];
  const A=GM_ART[k]||GM_ART.moon,S=Math.ceil(r*2.7),c=document.createElement("canvas");c.width=S*dpr;c.height=S*dpr;
  const x=c.getContext("2d");x.scale(dpr,dpr);const cx=S/2,cy=S/2,R=gmRnd(gmHash(k));
  if(A.sun){const g=x.createRadialGradient(cx,cy,r*.2,cx,cy,r*1.32);g.addColorStop(0,"#fffbe8");g.addColorStop(.45,"#ffd866");g.addColorStop(.7,"#ff9d2e");g.addColorStop(.76,"rgba(255,140,40,.55)");g.addColorStop(1,"rgba(255,120,30,0)");
    x.fillStyle=g;x.beginPath();x.arc(cx,cy,r*1.32,0,7);x.fill();
    for(let i=0;i<24;i++){const a=i/24*Math.PI*2+R()*.2,l=r*(1.02+R()*.18);x.strokeStyle="rgba(255,220,120,"+(.25+R()*.3)+")";x.lineWidth=1.2;x.beginPath();x.moveTo(cx+Math.cos(a)*r*.96,cy+Math.sin(a)*r*.96);x.lineTo(cx+Math.cos(a)*l,cy+Math.sin(a)*l);x.stroke();}
    return gmSprC[key]=c;}
  const ry=A.oval?r*.62:r;
  const ring=(front)=>{if(!A.ring)return;x.save();x.translate(cx,cy);
    if(A.ring==="sat"){x.rotate(-.32);const rs=[[1.32,1.55,"rgba(214,190,140,.55)"],[1.58,1.98,"rgba(240,222,176,.85)"],[2.03,2.2,"rgba(200,176,128,.6)"]];
      for(const [a,b,col] of rs){x.strokeStyle=col;x.lineWidth=(b-a)*r;x.beginPath();x.ellipse(0,0,(a+b)/2*r,(a+b)/2*r*.28,0,front?0:Math.PI,front?Math.PI:2*Math.PI);x.stroke();}}
    else{x.rotate(1.38);x.strokeStyle="rgba(200,250,255,.45)";x.lineWidth=1.2;x.beginPath();x.ellipse(0,0,r*1.55,r*.3,0,front?0:Math.PI,front?Math.PI:2*Math.PI);x.stroke();}
    x.restore();};
  if(A.atm){const g=x.createRadialGradient(cx,cy,r*.9,cx,cy,r*1.28);g.addColorStop(0,A.atm+"66");g.addColorStop(1,A.atm+"00");x.fillStyle=g;x.beginPath();x.arc(cx,cy,r*1.28,0,7);x.fill();}
  ring(false);
  x.save();x.beginPath();x.ellipse(cx,cy,r,ry,A.oval?-.5:0,0,7);x.clip();
  {const g=x.createRadialGradient(cx-r*.38,cy-r*.42,r*.08,cx,cy,r*1.08);g.addColorStop(0,A.c[0]);g.addColorStop(.55,A.c[1]);g.addColorStop(1,A.c[2]);x.fillStyle=g;x.fillRect(cx-r,cy-r,2*r,2*r);}
  if(A.bd){const n=A.bd.length;for(let i=0;i<n*2;i++){const y0=cy-r+(i+.5)*(2*r/(n*2))+(R()-.5)*r*.08,h=r*(.08+R()*.13);x.fillStyle=A.bd[i%n];x.globalAlpha=.55+R()*.35;
      x.beginPath();x.ellipse(cx,y0,r*1.2,h/2,(R()-.5)*.05,0,7);x.fill();}x.globalAlpha=1;}
  if(A.grs){x.fillStyle="#c9603a";x.beginPath();x.ellipse(cx+r*.28,cy+r*.36,r*.24,r*.13,0,0,7);x.fill();x.strokeStyle="rgba(255,225,200,.6)";x.lineWidth=1;x.stroke();}
  if(A.earth){x.fillStyle="#4fae5f";for(let i=0;i<6;i++){x.beginPath();const ex=cx+(R()-.5)*r*1.4,ey=cy+(R()-.5)*r*1.3;
      for(let j=0;j<9;j++){const a=j/9*Math.PI*2,q=r*(.16+R()*.22);x[j?"lineTo":"moveTo"](ex+Math.cos(a)*q,ey+Math.sin(a)*q*.8);}x.closePath();x.fill();}
    x.fillStyle="rgba(210,180,120,.55)";x.beginPath();x.ellipse(cx-r*.15,cy+r*.05,r*.18,r*.12,.4,0,7);x.fill();
    x.strokeStyle="rgba(255,255,255,.85)";x.lineCap="round";for(let i=0;i<7;i++){x.lineWidth=r*(.05+R()*.07);x.beginPath();const y0=cy+(R()-.5)*r*1.6,x0=cx+(R()-.5)*r*1.4;x.moveTo(x0,y0);x.quadraticCurveTo(x0+r*.3,y0-r*.12,x0+r*(.5+R()*.4),y0+(R()-.5)*r*.2);x.stroke();}
    x.fillStyle="rgba(255,255,255,.9)";x.beginPath();x.ellipse(cx,cy-r*.97,r*.5,r*.12,0,0,7);x.fill();}
  if(A.spots)for(let i=0;i<7;i++){x.fillStyle=A.spots[0];x.beginPath();x.ellipse(cx+(R()-.5)*r*1.5,cy+(R()-.5)*r*1.2,r*(.1+R()*.22),r*(.06+R()*.12),R()*3,0,7);x.fill();}
  if(A.cap){x.fillStyle="rgba(255,250,245,.92)";x.beginPath();x.ellipse(cx-r*.1,cy-r*.94,r*.36,r*.14,0,0,7);x.fill();}
  if(A.maria){x.fillStyle="rgba(80,78,76,.38)";[[-.25,-.2,.32,.24],[.2,-.3,.22,.18],[.05,.15,.3,.2],[-.35,.25,.16,.12]].forEach(([a,b,c2,d])=>{x.beginPath();x.ellipse(cx+a*r,cy+b*r,c2*r,d*r,.3,0,7);x.fill();});}
  if(A.cr)for(let i=0;i<A.cr;i++){const qx=cx+(R()-.5)*r*1.7,qy=cy+(R()-.5)*r*1.7,q=r*(.04+R()*(A.crl?.08:.13));
    x.fillStyle=A.crl?"rgba(235,225,210,.55)":"rgba(0,0,0,.2)";x.beginPath();x.arc(qx,qy,q,0,7);x.fill();
    if(!A.crl){x.strokeStyle="rgba(255,255,255,.22)";x.lineWidth=Math.max(.6,q*.25);x.beginPath();x.arc(qx-q*.15,qy-q*.15,q,3.4,5.4);x.stroke();}}
  if(A.bright){x.fillStyle="rgba(255,255,255,.95)";x.beginPath();x.arc(cx+r*.2,cy-r*.1,r*.07,0,7);x.fill();x.beginPath();x.arc(cx+r*.3,cy-r*.04,r*.04,0,7);x.fill();}
  if(A.heart){x.fillStyle="rgba(255,244,228,.88)";x.beginPath();const hx=cx+r*.18,hy=cy+r*.12,s=r*.34;
    x.moveTo(hx,hy+s*.9);x.bezierCurveTo(hx-s*1.3,hy+s*.1,hx-s*.8,hy-s*.9,hx,hy-s*.35);x.bezierCurveTo(hx+s*.8,hy-s*.9,hx+s*1.3,hy+s*.1,hx,hy+s*.9);x.fill();
    x.fillStyle="rgba(90,50,40,.35)";x.beginPath();x.ellipse(cx-r*.5,cy+r*.3,r*.3,r*.2,.5,0,7);x.fill();}
  if(A.grooves){x.strokeStyle="rgba(240,230,210,.4)";for(let i=0;i<8;i++){x.lineWidth=r*(.04+R()*.08);x.beginPath();const a=R()*3,ox=cx+(R()-.5)*r,oy=cy+(R()-.5)*r;x.moveTo(ox-Math.cos(a)*r*.6,oy-Math.sin(a)*r*.6);x.lineTo(ox+Math.cos(a)*r*.6,oy+Math.sin(a)*r*.6);x.stroke();}}
  if(A.haze){const g=x.createLinearGradient(0,cy-r,0,cy+r);g.addColorStop(0,"rgba(255,230,170,.35)");g.addColorStop(.5,"rgba(255,200,110,0)");g.addColorStop(1,"rgba(150,80,20,.25)");x.fillStyle=g;x.fillRect(cx-r,cy-r,2*r,2*r);}
  if(A.cracks){x.strokeStyle="rgba(160,80,50,.6)";x.lineCap="round";for(let i=0;i<9;i++){x.lineWidth=Math.max(.7,r*.035);x.beginPath();let px=cx+(R()-.5)*r*1.8,py=cy+(R()-.5)*r*1.8;x.moveTo(px,py);for(let j=0;j<4;j++){px+=(R()-.5)*r*.7;py+=(R()-.5)*r*.7;x.lineTo(px,py);}x.stroke();}}
  if(A.volc){const vc=["rgba(200,80,20,.75)","rgba(60,30,10,.7)","rgba(255,250,220,.7)","rgba(220,120,30,.6)"];for(let i=0;i<14;i++){x.fillStyle=vc[i%4];x.beginPath();x.arc(cx+(R()-.5)*r*1.7,cy+(R()-.5)*r*1.7,r*(.04+R()*.09),0,7);x.fill();}}
  if(A.tiger){x.strokeStyle="rgba(90,170,230,.75)";x.lineWidth=Math.max(1,r*.06);x.lineCap="round";for(let i=0;i<4;i++){x.beginPath();x.moveTo(cx-r*.45+i*r*.08,cy+r*.45+i*r*.1);x.lineTo(cx+r*.25+i*r*.08,cy+r*.2+i*r*.1);x.stroke();}}
  if(A.pole){x.fillStyle="rgba(140,60,40,.55)";x.beginPath();x.ellipse(cx,cy-r*.92,r*.5,r*.25,0,0,7);x.fill();}
  if(A.dark){x.fillStyle="rgba(10,20,80,.55)";x.beginPath();x.ellipse(cx-r*.2,cy+r*.15,r*.2,r*.12,-.2,0,7);x.fill();x.strokeStyle="rgba(255,255,255,.7)";x.lineWidth=r*.05;x.beginPath();x.moveTo(cx+r*.05,cy+r*.32);x.lineTo(cx+r*.35,cy+r*.28);x.stroke();}
  /* الظل: ضوء من أعلى اليسار، وظلمة في الأسفل اليمين */
  {const g=x.createRadialGradient(cx-r*.55,cy-r*.6,r*.2,cx-r*.2,cy-r*.2,r*1.75);g.addColorStop(0,"rgba(255,255,255,.18)");g.addColorStop(.5,"rgba(0,0,0,0)");g.addColorStop(1,"rgba(5,2,20,.78)");x.fillStyle=g;x.fillRect(cx-r,cy-r,2*r,2*r);}
  x.restore();
  ring(true);
  return gmSprC[key]=c;}
/* مسبار فوييجر بأسطوانته الذهبية (سر في «صيد السماء»)، والمسبار الصغير في «مقلاع الجاذبية» */
function gmProbe(x,s,gold,t){x.save();x.scale(s,s);
  x.strokeStyle=gold?"#ffe3a0":"#d9ccff";x.lineWidth=1.6;x.lineCap="round";
  x.beginPath();x.moveTo(-14,4);x.lineTo(16,-6);x.moveTo(2,0);x.lineTo(-8,14);x.stroke();
  x.fillStyle=gold?"#fff3c8":"#f4efff";x.beginPath();x.ellipse(0,-2,9,4.2,-.35,0,7);x.fill();
  x.fillStyle=gold?"#e9b949":"#8b5cff";x.beginPath();x.arc(4,4,3.6,0,7);x.fill();
  if(gold){x.fillStyle="#ffd25a";x.beginPath();x.arc(4,4,2,0,7);x.fill();x.strokeStyle="rgba(255,240,190,"+(.5+.5*Math.sin((t||0)*8))+")";x.lineWidth=1;x.beginPath();x.arc(4,4,5.5,0,7);x.stroke();}
  x.restore();}

/* ---------- الحالة المحفوظة ---------- */
const GM_KEY="ufuq-gm";
function gmLoad(){const d=store.get(GM_KEY,null)||{};return Object.assign({catch:{best:0,stars:[0,0,0,0]},scale:{best:0},sling:{stars:[0,0,0,0,0,0]},badges:{},daily:{},snd:true,plays:0},d);}
let GM=gmLoad();
function gmSave(){store.set(GM_KEY,GM);}
function gmStars(){return GM.catch.stars.reduce((a,b)=>a+b,0)+(GM.scale.best>=25?3:GM.scale.best>=15?2:GM.scale.best>=8?1:0)+GM.sling.stars.reduce((a,b)=>a+b,0);}
const GM_MAXST=12+3+18;
const GM_RANKS=[[0,"راصد مبتدئ"],[4,"صائد أجرام"],[10,"ملّاح مداري"],[18,"قائد بعثة"],[26,"سيّد المدارات"]];
function gmRank(){const s=gmStars();let i=0;while(i<GM_RANKS.length-1&&s>=GM_RANKS[i+1][0])i++;return {i,name:GM_RANKS[i][1],s,next:GM_RANKS[i+1]||null,from:GM_RANKS[i][0]};}
/* الأوسمة: [الاسم، كيف تُنال، سر؟، شكلها] */
const GM_BADGES={
 first:["أول صيد","اصطد أول جرم صحيح في «صيد السماء».",0,"✦"],
 hawk:["عين الصقر","أنهِ جولة في «صيد السماء» بلا أي خطأ وبكل النجوم.",0,"◉"],
 hunter:["سيد الصيد","اجمع ثلاث نجوم في كل جولات «صيد السماء».",0,"✷"],
 scale10:["ميزان دقيق","أجب 10 إجابات صحيحة في جولة واحدة من «ميزان الكون».",0,"⚖"],
 scale25:["ميزان أفق","أجب 25 إجابة صحيحة في جولة واحدة.",0,"♎"],
 orbit1:["أول انطلاقة","أوصل المسبار إلى أول بوابة.",0,"➶"],
 assist:["مقلاع فوييجر","أنهِ مرحلة «مساعدة الجاذبية».",0,"☄"],
 sling:["ملّاح الجاذبية","أنهِ كل مراحل «مقلاع الجاذبية».",0,"✪"],
 daily:["تحدي اليوم","أكمل «تحدي اليوم» مرة.",0,"☀"],
 daily3:["ثلاثة أيام","أكمل «تحدي اليوم» ثلاثة أيام متتالية.",0,"☼"],
 record:["الأسطوانة الذهبية","سر: شيء ذهبي يعبر «صيد السماء» نادرًا. اصطده.",1,"◎"],
 loop:["دورة كاملة","سر: اجعل المسبار يدور حول جرم دورة كاملة قبل أن يصل.",1,"∞"],
 night:["راصد الليل","سر: العب بعد منتصف الليل.",1,"☾"]};

/* ---------- الصوت: نغمات قصيرة مصنوعة بالكود، تبدأ بعد أول لمسة ---------- */
const gmA={ctx:null};
function gmAudio(){if(gmA.ctx||!GM.snd)return gmA.ctx;const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;
  try{gmA.ctx=new C();gmA.out=gmA.ctx.createGain();gmA.out.gain.value=.35;gmA.out.connect(gmA.ctx.destination);}catch(_){gmA.ctx=null;}return gmA.ctx;}
function gmTone(f,d,type,vol,when,slide){const a=gmAudio();if(!a||!GM.snd)return;if(a.state==="suspended")a.resume();
  const t=a.currentTime+(when||0),o=a.createOscillator(),g=a.createGain();o.type=type||"sine";o.frequency.setValueAtTime(f,t);if(slide)o.frequency.exponentialRampToValueAtTime(slide,t+d);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol||.3,t+.012);g.gain.exponentialRampToValueAtTime(.0008,t+d);o.connect(g);g.connect(gmA.out);o.start(t);o.stop(t+d+.05);}
function gmSfx(k,n){const P=[523.25,587.33,659.25,783.99,880,1046.5,1174.66,1318.5];
  if(k==="ok"){const f=P[Math.min(P.length-1,n||0)];gmTone(f,.16,"triangle",.32);gmTone(f*2,.12,"sine",.12,.03);}
  else if(k==="bad"){gmTone(180,.25,"sawtooth",.16,0,90);gmTone(120,.3,"square",.08,.02,70);}
  else if(k==="tick")gmTone(1400,.04,"square",.05);
  else if(k==="star"){gmTone(880*(1+(n||0)*.25),.3,"triangle",.28);gmTone(1760*(1+(n||0)*.25),.25,"sine",.1,.05);}
  else if(k==="win")[523.25,659.25,783.99,1046.5].forEach((f,i)=>gmTone(f,.32,"triangle",.26,i*.09));
  else if(k==="lose")[392,349.2,293.7,220].forEach((f,i)=>gmTone(f,.34,"triangle",.2,i*.12));
  else if(k==="launch")gmTone(220,.5,"sawtooth",.12,0,880);
  else if(k==="boom"){gmTone(120,.6,"sawtooth",.22,0,40);gmTone(70,.7,"square",.12,.04,30);}
  else if(k==="gate")[783.99,1046.5,1318.5,1568].forEach((f,i)=>gmTone(f,.4,"sine",.22,i*.07));
  else if(k==="badge")[659.25,987.8,1318.5,1975.5].forEach((f,i)=>gmTone(f,.5,"triangle",.2,i*.11));
  else if(k==="gold")[1046.5,1318.5,1568,2093].forEach((f,i)=>gmTone(f,.55,"sine",.22,i*.06));}
const gmVib=ms=>{try{if(GM.snd&&navigator.vibrate)navigator.vibrate(ms);}catch(_){}};

/* ---------- العدّاد (في النسخة العربية فقط): بدأ لعبة ---------- */
function gmCount(k){if(document.documentElement.lang==="en")return;try{const g=window.goatcounter;if(g&&typeof g.count==="function")g.count({path:"games-"+k,title:"صالة الألعاب: "+k,event:true});}catch(_){}}

/* ---------- الأوسمة ---------- */
let gmQ=[],gmQOn=false;
function gmBadge(k){if(GM.badges[k])return false;GM.badges[k]=Date.now();gmSave();gmQ.push(k);if(!gmQOn)gmBadgeShow();return true;}
function gmBadgeShow(){const k=gmQ.shift();if(!k){gmQOn=false;return;}gmQOn=true;const B=GM_BADGES[k];
  const d=el("div","gm-medal-pop");d.setAttribute("role","status");d.innerHTML=`<i class="gm-mdl${B[2]?" sec":""}" aria-hidden="true"><b>${B[3]}</b></i><div><small>${B[2]?"وسام سري جديد!":"وسام جديد"}</small><strong></strong></div>`;
  d.querySelector("strong").textContent=B[0];document.body.append(d);gmSfx("badge");gmVib(30);
  setTimeout(()=>{d.classList.add("out");setTimeout(()=>{d.remove();gmBadgeShow();},420);},2600);}
function gmNight(){const h=new Date().getHours();if(h<4)gmBadge("night");}

/* ---------- تاريخ اليوم بتوقيت السعودية (UTC+3 طوال السنة) ---------- */
function gmDay(off){return new Date(Date.now()+3*36e5+(off||0)*864e5).toISOString().slice(0,10);}
const GM_MONTHS=["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"];
function gmDayName(d){const [y,m,dd]=d.split("-").map(Number);return dd+" "+GM_MONTHS[m-1];}

/* ================= ميزان الكون: جدول ناسا للكواكب =================
   [القطر كم، جاذبية السطح م/ث²، طول اليوم (من شروق إلى شروق) بالساعات، البعد عن الشمس مليون كم، السنة بالأيام، متوسط الحرارة °م]
   منقولة كما هي من جدول ناسا (المقياس المتري)، والقمر بلا بعد عن الشمس ولا سنة لأنه يدور حول الأرض. */
const GM_FS={mercury:[4879,3.7,4222.6,57.9,88.0,167],venus:[12104,8.9,2802.0,108.2,224.7,464],earth:[12756,9.8,24.0,149.6,365.2,15],
 moon:[3475,1.6,708.7,null,null,-20],mars:[6792,3.7,24.7,228.0,687.0,-65],jupiter:[142984,23.1,9.9,778.5,4331,-110],
 saturn:[120536,9.0,10.7,1432.0,10747,-140],uranus:[51118,8.7,17.2,2867.0,30589,-195],neptune:[49528,11.0,16.1,4515.0,59800,-200],pluto:[2376,0.6,153.3,5906.4,90560,-225]};
const gmNum=(v,d)=>v.toLocaleString("en-US",{maximumFractionDigits:d==null?1:d});
function gmDays(n){return n===1?"يوم واحد":n===2?"يومان":n<=10?n+" أيام":gmNum(n,0)+" يومًا";}
/* الخصائص: [السؤال، الفهرس، تنسيق القيمة، المعلومة، أصغر فرق مسموح (نسبة أو درجات)، ملاحظة] */
const GM_P=[
 ["أيهما أكبر قطرًا؟",0,v=>gmNum(v,0)+" كم","K340",1.12],
 ["أيهما جاذبية سطحه أقوى؟",1,v=>gmNum(v)+" م/ث²","K345",1.12,"جاذبية الكواكب العملاقة تقاس عند مستوى السحب، لأنها بلا سطح صلب."],
 ["أيهما يومه أطول؟ (من شروق الشمس إلى شروقها)",2,v=>v<72?gmNum(v)+" ساعة":"نحو "+gmDays(Math.round(v/24))+" أرضيًا","K343",1.15,"اليوم هنا من شروق الشمس إلى شروقها التالي، كما في جدول ناسا."],
 ["أيهما أبعد عن الشمس؟",3,v=>gmNum(v)+" مليون كم","K341",1.15,"البعد هنا متوسط بعده عن الشمس."],
 ["أيهما سنته أطول؟",4,v=>v<1000?gmNum(v)+" يوم":"نحو "+gmNum(v/365.25,1)+" سنة أرضية","K342",1.15,"السنة مدة دورة الكوكب حول الشمس."],
 ["أيهما أسخن في المتوسط؟",5,v=>(v<0?"−"+Math.abs(v):v)+"°م","K344",30,"حرارة الكواكب العملاقة تقاس عند مستوى السحب."]];
/* ملاحظات تشرح المفاجآت، لأزواج بعينها */
const GM_WHY={"5|mercury|venus":["الزهرة أسخن من عطارد مع أنه أقرب إلى الشمس، لأن غلافها الجوي الكثيف يحبس الحرارة.","K77"],
 "2|mars|earth":["يوم المريخ قريب جدًا من يومنا: أطول منه بأقل من ساعة.","K92"],
 "1|saturn|earth":["زحل أكبر من الأرض بكثير، لكن جاذبيته عند سحبه قريبة من جاذبية الأرض، لأن مادته خفيفة.","K345"],
 "1|uranus|earth":["أورانوس أعرض من الأرض أربع مرات، لكن جاذبيته عند سحبه أقل قليلًا من جاذبية الأرض.","K345"],
 "2|venus|earth":["الزهرة تدور ببطء شديد، فبين شروق الشمس وشروقها عليها نحو 117 يومًا أرضيًا.","K78"],
 "0|venus|earth":["الزهرة توأم الأرض في الحجم تقريبًا، والأرض أعرض قليلًا.","K79"]};
function gmPairKey(p,a,b){return [p,a,b].join("|");}
function gmPick(rng,level,used){const keys=Object.keys(GM_FS);
  for(let tries=0;tries<400;tries++){const pi=Math.floor(rng()*GM_P.length),P=GM_P[pi];
    const a=keys[Math.floor(rng()*keys.length)],b=keys[Math.floor(rng()*keys.length)];if(a===b)continue;
    if(pi===2&&((a==="mercury"&&b==="venus")||(a==="venus"&&b==="mercury")))continue; /* يوم عطارد والزهرة يحيّر: بالدوران حول نفسها الزهرة أبطأ، وبين شروقين عطارد أطول (K78) */
    const va=GM_FS[a][P[1]],vb=GM_FS[b][P[1]];if(va==null||vb==null)continue;
    let gap=pi===5?Math.abs(va-vb):Math.max(va,vb)/Math.min(va,vb);if(gap<P[4])continue;
    /* الصعوبة: في البداية فروق كبيرة، ثم تقترب */
    const hard=pi===5?gap/400:Math.log(gap)/Math.log(40);if(level<4&&hard<.35)continue;if(level>=10&&hard>.6&&rng()<.6)continue;
    const k=[pi,a,b].sort().join();if(used&&used.has(k))continue;if(used)used.add(k);
    return {p:pi,a,b};}
  return {p:0,a:"jupiter",b:"earth"};}

/* ================= واجهة الصالة ================= */
let gmCur=null; /* اللعبة المفتوحة */
function gmClose(){if(gmCur){gmCur.stop();gmCur=null;}document.documentElement.classList.remove("gm-on");const o=$("#gm-ov");if(o)o.remove();}
function renderGames(sub){
  setNav("");GM=gmLoad();gmNight();
  const rk=gmRank(),pct=rk.next?Math.round((rk.s-rk.from)/(rk.next[0]-rk.from)*100):100,today=gmDay(),dd=GM.daily[today];
  view.innerHTML=`
  <section class="gm-hero" aria-labelledby="gm-h1">
    <canvas class="gm-sky" aria-hidden="true"></canvas>
    <div class="wrap narrow gm-hin">
      <div class="crumb"><a href="#home">الرئيسية</a></div>
      <span class="gm-kick">ثلاث ألعاب · أوسمة · أسرار</span>
      <h1 id="gm-h1"><span>صالة ألعاب</span> <b>أفق</b></h1>
      <p class="gm-lede">العب بالكواكب والجاذبية نفسها. كل رقم هنا من ناسا، وكل لعبة تعلّمك شيئًا حقيقيًا، و«اسأل أفق» معك إذا احتجت تلميحًا.</p>
      <div class="gm-rank" role="group" aria-label="رتبتك">
        <div class="gm-rk-top"><span class="gm-rk-badge" aria-hidden="true">${"★".repeat(rk.i+1)}</span><div><small>رتبتك</small><strong>${rk.name}</strong></div><span class="gm-rk-st"><b>${rk.s}</b> من ${GM_MAXST} نجمة</span></div>
        <div class="gm-rk-bar" aria-hidden="true"><i style="width:${pct}%"></i></div>
        <small class="gm-rk-nx">${rk.next?"باقي "+(rk.next[0]-rk.s)+" "+(rk.next[0]-rk.s===1?"نجمة":"نجوم")+" على رتبة «"+rk.next[1]+"»":"وصلت أعلى رتبة في الصالة. أنت سيّد المدارات."}</small>
      </div>
      <button class="gm-snd" type="button" id="gm-snd" aria-pressed="${GM.snd}"><span aria-hidden="true">${GM.snd?"🔊":"🔈"}</span> الصوت ${GM.snd?"شغّال":"مطفأ"}</button>
    </div>
  </section>

  <section class="sec gm-sec"><div class="wrap narrow">
    <div class="gm-daily" id="gm-daily">
      <div class="gm-dl-art" aria-hidden="true"><svg viewBox="0 0 120 120"><defs><radialGradient id="gmd-s"><stop offset="0" stop-color="#fff8dc"/><stop offset=".6" stop-color="#ffc94a"/><stop offset="1" stop-color="#ff9d2e" stop-opacity="0"/></radialGradient></defs><circle cx="60" cy="60" r="44" fill="url(#gmd-s)" class="gm-pulse"/><g class="gm-spin" style="transform-origin:60px 60px"><circle cx="60" cy="10" r="4" fill="#c4abff"/><circle cx="110" cy="60" r="3" fill="#7ee0ff"/><circle cx="60" cy="110" r="3.4" fill="#ff8ad0"/></g><text x="60" y="68" text-anchor="middle" font-size="26" font-weight="800" fill="#3a1a00" font-family="Cairo,sans-serif">${today.slice(8)}</text></svg></div>
      <div class="gm-dl-tx">
        <span class="gm-chip">تحدي اليوم · ${gmDayName(today)}</span>
        <h2>عشرة أسئلة ميزان، نفسها لكل الناس اليوم</h2>
        <p>محاولة واحدة في اليوم، وتتجدد الأسئلة عند منتصف الليل بتوقيت السعودية. قارن نتيجتك بأصحابك.</p>
        <div class="gm-dl-act" id="gm-dl-act"></div>
      </div>
    </div>
  </div></section>

  <section class="sec gm-sec"><div class="wrap narrow">
    <h2 class="gm-h2">اختر لعبتك</h2>
    <div class="gm-cards">
      <a class="gm-card gm-c-catch" href="#games-catch">
        <div class="gm-cart" aria-hidden="true">${gmCardArt("catch")}</div>
        <div class="gm-ctx"><span class="gm-chip">سرعة ومعرفة</span><h3>صيد السماء</h3><p>أجرام تطير أمامك، وعليك اصطياد فئة واحدة: الكواكب الصخرية، أو الأقمار، أو العمالقة، أو الكواكب القزمة. أسرع، ولا تخطئ.</p>
          <div class="gm-cst"><span class="gm-stars" aria-label="${GM.catch.stars.reduce((a,b)=>a+b,0)} من 12 نجمة">${gmStarRow(GM.catch.stars.reduce((a,b)=>a+b,0),12)}</span><span>أعلى نتيجة: <b>${gmNum(GM.catch.best,0)}</b></span></div>
          <span class="gm-play">العب ←</span></div></a>
      <a class="gm-card gm-c-scale" href="#games-scale">
        <div class="gm-cart" aria-hidden="true">${gmCardArt("scale")}</div>
        <div class="gm-ctx"><span class="gm-chip">معرفة وحدس</span><h3>ميزان الكون</h3><p>جرمان في كفتي الميزان: أيهما أكبر؟ أبعد؟ أسخن؟ يومه أطول؟ كل الأرقام من جدول ناسا للكواكب، وبعضها سيفاجئك.</p>
          <div class="gm-cst"><span class="gm-stars" aria-label="${GM.scale.best>=25?3:GM.scale.best>=15?2:GM.scale.best>=8?1:0} من 3 نجوم">${gmStarRow(GM.scale.best>=25?3:GM.scale.best>=15?2:GM.scale.best>=8?1:0,3)}</span><span>أطول سلسلة: <b>${GM.scale.best}</b></span></div>
          <span class="gm-play">العب ←</span></div></a>
      <a class="gm-card gm-c-sling" href="#games-sling">
        <div class="gm-cart" aria-hidden="true">${gmCardArt("sling")}</div>
        <div class="gm-ctx"><span class="gm-chip">فيزياء ومهارة</span><h3>مقلاع الجاذبية</h3><p>اسحب المسبار وأطلقه، ودع جاذبية الكواكب تلف به إلى البوابة. ست مراحل، منها الحيلة التي أوصلت فوييجر إلى أطراف المجموعة الشمسية.</p>
          <div class="gm-cst"><span class="gm-stars" aria-label="${GM.sling.stars.reduce((a,b)=>a+b,0)} من 18 نجمة">${gmStarRow(GM.sling.stars.reduce((a,b)=>a+b,0),18)}</span><span>المراحل: <b>${GM.sling.stars.filter(Boolean).length}</b> من 6</span></div>
          <span class="gm-play">العب ←</span></div></a>
    </div>
  </div></section>

  <section class="sec gm-sec"><div class="wrap narrow">
    <h2 class="gm-h2">الأوسمة</h2>
    <p class="muted">${Object.keys(GM.badges).length} من ${Object.keys(GM_BADGES).length}. ثلاثة منها سرية، لن تعرف شرطها حتى تجدها.</p>
    <ul class="gm-badges" id="gm-badges"></ul>
  </div></section>

  <section class="sec gm-sec"><div class="wrap narrow">
    <h2 class="gm-h2">تعلّم من اللعب</h2>
    <div class="schips" id="gm-ask"></div>
    <h3 class="sl-srch">المصادر</h3>
    <ul class="sl-src" id="gm-src"></ul>
    <p class="sl-fine">نتائجك وأوسمتك محفوظة في متصفحك فقط، ولا تُرسل إلى أي مكان. وفي «مقلاع الجاذبية» قوة الجاذبية مكبّرة لتناسب الشاشة، لكن الحركة تتبع قانون نيوتن نفسه.</p>
  </div></section>`;
  /* السماء المتحركة في الأعلى */
  const sky=gmSky(view.querySelector(".gm-sky"));
  labOff=()=>{sky();gmClose();};
  $("#gm-snd").onclick=ev=>{GM.snd=!GM.snd;gmSave();const b=ev.currentTarget;b.setAttribute("aria-pressed",GM.snd);b.innerHTML=`<span aria-hidden="true">${GM.snd?"🔊":"🔈"}</span> الصوت ${GM.snd?"شغّال":"مطفأ"}`;if(GM.snd)gmSfx("ok",2);};
  /* تحدي اليوم */
  const act=$("#gm-dl-act");
  if(dd&&dd.done){const ps=el("p","gm-dl-res");ps.innerHTML=`نتيجتك اليوم: <b>${dd.score} من 10</b> <span class="gm-sq" aria-hidden="true">${dd.res.map(r=>r?"🟪":"⬛").join("")}</span>`;
    const sh=el("button","btn btn-accent","شارك نتيجتك");sh.type="button";sh.onclick=()=>gmShareDaily(dd,today);
    const nx=el("small","gm-dl-nx");act.append(ps,sh,nx);
    const tick=()=>{const ms=new Date(gmDay(1)+"T00:00:00+03:00")-Date.now();if(ms<=0){route();return;}const h=Math.floor(ms/36e5),m=Math.floor(ms%36e5/6e4);nx.textContent="التحدي القادم بعد "+h+" ساعة و"+m+" دقيقة";};
    tick();const iv=setInterval(tick,30000);const p=labOff;labOff=()=>{clearInterval(iv);p();};
    if(GM.dstreak>1){const s=el("small","gm-dl-nx","سلسلة أيامك: "+GM.dstreak+" أيام متتالية");act.append(s);}}
  else{const b=el("a","btn btn-accent","ابدأ تحدي اليوم");b.href="#games-daily";act.append(b);}
  /* الأوسمة */
  const ul=$("#gm-badges");Object.entries(GM_BADGES).forEach(([k,B])=>{const got=!!GM.badges[k],li=el("li","gm-bdg"+(got?" got":"")+(B[2]?" secret":""));
    li.innerHTML=`<i class="gm-mdl${B[2]?" sec":""}" aria-hidden="true"><b>${got||!B[2]?B[3]:"?"}</b></i>`;
    const t=el("div");t.append(el("strong",null,got||!B[2]?B[0]:"وسام سري"),el("small",null,got?(B[2]?B[1].replace(/^سر: /,""):B[1]):B[2]?"شرطه مخفي. استكشف الألعاب.":B[1]));
    li.append(t);if(!got)li.setAttribute("aria-label",(B[2]?"وسام سري لم تجده بعد":B[0]+": لم تنله بعد"));ul.append(li);});
  const ak=$("#gm-ask");["K339","K302","K114","K340","K344","K343"].forEach(id=>{const e=KB_BY_ID[id];if(!e)return;const c=el("button","schip",e.t);c.type="button";c.onclick=()=>openDrawer(e.t);ak.append(c);});
  const sl=$("#gm-src");Object.values(GMSRC).forEach(([u,n])=>{const li=el("li"),a=el("a",null,n);a.href=u;a.target="_blank";a.rel="noopener noreferrer";li.append(a);sl.append(li);});
  if(sub)gmOpen(sub);
}
function gmStarRow(n,max){const m=Math.min(max,3)===max?max:3,f=max<=3?n:Math.round(n/max*3);let s="";for(let i=0;i<m;i++)s+=`<i class="${i<f?"on":""}">★</i>`;return s;}
function gmCardArt(k){
  if(k==="catch")return `<svg viewBox="0 0 200 120"><defs><radialGradient id="gca-m"><stop offset="0" stop-color="#ffb07a"/><stop offset="1" stop-color="#9c3418"/></radialGradient><radialGradient id="gca-e"><stop offset="0" stop-color="#9fd6ff"/><stop offset="1" stop-color="#1b4aa8"/></radialGradient><radialGradient id="gca-j"><stop offset="0" stop-color="#f6e6cc"/><stop offset="1" stop-color="#a06c42"/></radialGradient></defs>
    <g class="gm-fly1"><circle cx="40" cy="40" r="13" fill="url(#gca-m)"/></g><g class="gm-fly2"><circle cx="150" cy="78" r="22" fill="url(#gca-j)"/><path d="M130 72h40M130 82h40" stroke="#b98560" stroke-width="3" opacity=".7"/></g><g class="gm-fly3"><circle cx="96" cy="30" r="10" fill="url(#gca-e)"/></g>
    <g class="gm-cross" stroke="#ffd796" stroke-width="2.4" fill="none"><circle cx="96" cy="30" r="17"/><path d="M96 7v9M96 44v9M73 30h9M110 30h9"/></g><g fill="#fff"><circle cx="20" cy="100" r="1"/><circle cx="180" cy="20" r="1.2"/><circle cx="70" cy="90" r=".9"/></g></svg>`;
  if(k==="scale")return `<svg viewBox="0 0 200 120"><defs><radialGradient id="gcs-j"><stop offset="0" stop-color="#f6e6cc"/><stop offset="1" stop-color="#a06c42"/></radialGradient><radialGradient id="gcs-e"><stop offset="0" stop-color="#9fd6ff"/><stop offset="1" stop-color="#1b4aa8"/></radialGradient></defs>
    <path d="M100 30v74M78 106h44" stroke="#c4abff" stroke-width="3" stroke-linecap="round"/><g class="gm-tilt" style="transform-origin:100px 32px"><path d="M40 32h120" stroke="#ffd796" stroke-width="3.4" stroke-linecap="round"/>
    <path d="M40 32l-14 36h28zM160 32l-14 36h28z" fill="none" stroke="#c4abff" stroke-width="1.6"/><circle cx="40" cy="50" r="16" fill="url(#gcs-j)"/><circle cx="160" cy="60" r="6" fill="url(#gcs-e)"/></g><circle cx="100" cy="30" r="5" fill="#ffd796"/></svg>`;
  return `<svg viewBox="0 0 200 120"><defs><radialGradient id="gcl-p"><stop offset="0" stop-color="#cfe0ff"/><stop offset="1" stop-color="#2a3fb8"/></radialGradient></defs>
    <path class="gm-trail" d="M30 110C60 80 70 70 96 62S140 64 150 46 158 18 172 14" fill="none" stroke="#c4abff" stroke-width="2.4" stroke-dasharray="4 6" stroke-linecap="round"/>
    <circle cx="112" cy="78" r="20" fill="url(#gcl-p)"/><g class="gm-gate" style="transform-origin:172px 14px"><circle cx="172" cy="14" r="11" fill="none" stroke="#ffd796" stroke-width="2.4" stroke-dasharray="5 4"/></g><circle cx="30" cy="110" r="4" fill="#fff"/></svg>`;}
/* سماء الصالة: نجوم بطبقات تتحرك ببطء، وسديم بنفسجي، وشهب نادرة. تتوقف مع «تقليل الحركة» وحين تختفي الصفحة */
function gmSky(cv){if(!cv)return ()=>{};const x=cv.getContext("2d"),dpr=Math.min(2,devicePixelRatio||1),RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,raf=0,alive=true,st=[];const R=gmRnd(7);
  function size(){const r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);
    st=[];const n=Math.round(W*H/2600);for(let i=0;i<n;i++)st.push([R()*W,R()*H,R()*1.4+.3,R()*3+1,R()*6]);}
  let shoot=null;
  function draw(t){if(!alive)return;x.clearRect(0,0,W,H);
    for(const [sx,sy,sr,l,ph] of st){const yy=(sy+(RM?0:t*.004*l))%H,a=.35+.4*Math.sin(t*.0012*l+ph);x.globalAlpha=Math.max(.1,a);x.fillStyle="#fff";x.beginPath();x.arc(sx,yy,sr,0,7);x.fill();}
    x.globalAlpha=1;
    if(!RM){if(!shoot&&R()<.004)shoot={x:R()*W,y:R()*H*.4,t:0};
      if(shoot){shoot.t+=16;const p=shoot.t/700,sx=shoot.x-p*260,sy=shoot.y+p*120,g=x.createLinearGradient(sx,sy,sx+70,sy-32);g.addColorStop(0,"rgba(255,240,200,.9)");g.addColorStop(1,"rgba(255,240,200,0)");
        x.strokeStyle=g;x.lineWidth=1.6;x.beginPath();x.moveTo(sx,sy);x.lineTo(sx+70,sy-32);x.stroke();if(p>1)shoot=null;}}
    if(!RM&&document.visibilityState==="visible")raf=requestAnimationFrame(draw);}
  size();draw(0);const onR=()=>{size();if(RM)draw(0);};addEventListener("resize",onR);
  const onV=()=>{if(document.visibilityState==="visible"&&!RM){cancelAnimationFrame(raf);raf=requestAnimationFrame(draw);}};document.addEventListener("visibilitychange",onV);
  return ()=>{alive=false;cancelAnimationFrame(raf);removeEventListener("resize",onR);document.removeEventListener("visibilitychange",onV);};}

/* ================= شاشة اللعبة (تغطي الشاشة كلها) ================= */
function gmOpen(k){gmClose();const T={catch:"صيد السماء",scale:"ميزان الكون",sling:"مقلاع الجاذبية",daily:"تحدي اليوم"}[k];if(!T){history.replaceState(null,"","#games");return;}
  GM.plays=(GM.plays||0)+1;gmSave();gmCount(k);gmNight();
  const o=el("div","gm-ov");o.id="gm-ov";o.setAttribute("role","dialog");o.setAttribute("aria-modal","true");o.setAttribute("aria-label",T);
  o.innerHTML=`<div class="gm-bar"><button class="gm-x" type="button" aria-label="رجوع إلى الصالة"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
    <strong class="gm-ttl">${T}</strong><div class="gm-hud" aria-live="polite"></div>
    <button class="gm-mute" type="button" aria-label="${GM.snd?"أطفئ الصوت":"شغّل الصوت"}">${GM.snd?"🔊":"🔈"}</button></div>
    <div class="gm-stage"></div>`;
  view.append(o);document.documentElement.classList.add("gm-on");
  o.querySelector(".gm-x").onclick=()=>{location.hash="games";};
  const mu=o.querySelector(".gm-mute");mu.onclick=()=>{GM.snd=!GM.snd;gmSave();mu.textContent=GM.snd?"🔊":"🔈";mu.setAttribute("aria-label",GM.snd?"أطفئ الصوت":"شغّل الصوت");const s=$("#gm-snd");if(s)s.setAttribute("aria-pressed",GM.snd);};
  o.addEventListener("keydown",ev=>{if(ev.key==="Escape"&&drawer.hidden){ev.preventDefault();location.hash="games";}});
  o.addEventListener("pointerdown",()=>gmAudio(),{once:true});
  const st=o.querySelector(".gm-stage"),hud=o.querySelector(".gm-hud");
  gmCur=k==="catch"?gmCatch(st,hud):k==="sling"?gmSling(st,hud):gmScale(st,hud,k==="daily");
  setTimeout(()=>{const b=o.querySelector(".gm-x");if(b)b.focus({preventScroll:true});},60);}
/* لوحة فوق اللعبة: بداية الجولة، والنتيجة، والتلميح */
function gmPanel(st,html,cls){const old=st.querySelector(".gm-pn");if(old)old.remove();const p=el("div","gm-pn"+(cls?" "+cls:""));p.innerHTML=`<div class="gm-pc">${html}</div>`;st.append(p);return p;}
function gmAskBtn(id,label){const e=KB_BY_ID[id];if(!e)return null;const b=el("button","gm-ask");b.type="button";
  b.innerHTML=`<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 3a9 9 0 1 0 4.5 16.8L21 21l-1.2-4.5A9 9 0 0 0 12 3z"/><path d="M9.6 9.4a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .8-1 1.5v.3M12 16.6v.1"/></svg><span></span>`;
  b.querySelector("span").textContent=label||("اسأل أفق: "+e.t);b.onclick=()=>{if(gmCur&&gmCur.pause)gmCur.pause();openDrawer(e.t);};return b;}
function gmKb(id){const e=KB_BY_ID[id];return e?e.a:"";}
function gmResult(st,o){/* o: {game,title,score,label,stars,max,best,isBest,lines,ask:[ids],again,share} */
  const p=gmPanel(st,`<span class="gm-chip">${o.title}</span><div class="gm-big"><b class="gm-cnt">0</b><small>${o.label}</small></div>
    <div class="gm-rstars" aria-label="${o.stars} من ${o.max||3} نجوم">${[0,1,2].map(i=>`<i class="${i<o.stars?"on":""}" style="--d:${i*.28+.3}s">★</i>`).join("")}</div>
    ${o.isBest?'<p class="gm-new">رقم قياسي جديد!</p>':`<p class="gm-bst">أفضل نتيجة لك: ${gmNum(o.best,0)}</p>`}
    <div class="gm-lines"></div><div class="gm-asks"></div>
    <div class="gm-btns"><button class="btn btn-accent gm-again" type="button">${o.againLabel||"العب مرة ثانية"}</button><button class="btn gm-share" type="button">شارك نتيجتك</button></div>
    <a class="gm-back" href="#games">رجوع إلى الصالة</a>`,"gm-res");
  const ln=p.querySelector(".gm-lines");(o.lines||[]).forEach(t=>ln.append(el("p",null,t)));
  const as=p.querySelector(".gm-asks");(o.ask||[]).forEach(id=>{const b=gmAskBtn(id);if(b)as.append(b);});
  p.querySelector(".gm-again").onclick=o.again;p.querySelector(".gm-share").onclick=ev=>gmShareCard(o,ev.currentTarget);
  /* العدّ إلى النتيجة، والنجوم واحدة واحدة */
  const c=p.querySelector(".gm-cnt"),RM=matchMedia("(prefers-reduced-motion: reduce)").matches,t0=performance.now(),D=RM?0:900;
  const step=t=>{const u=D?Math.min(1,(t-t0)/D):1;c.textContent=gmNum(Math.round(o.score*(1-Math.pow(1-u,3))),0);if(u<1)requestAnimationFrame(step);};requestAnimationFrame(step);
  for(let i=0;i<o.stars;i++)setTimeout(()=>gmSfx("star",i),RM?0:300+i*280);
  setTimeout(()=>{const b=p.querySelector(".gm-again");if(b)b.focus({preventScroll:true});},80);
  return p;}

/* ---------- بطاقة النتيجة صورة 1080×1350 ---------- */
async function gmCardCanvas(o){const W=1080,H=1350,c=document.createElement("canvas");c.width=W;c.height=H;const x=c.getContext("2d");
  try{await Promise.race([Promise.all([document.fonts.load('800 64px Cairo'),document.fonts.load('400 42px "IBM Plex Sans Arabic"')]),new Promise(r=>setTimeout(r,800))]);}catch(_){}
  const D='Cairo,"IBM Plex Sans Arabic",Tahoma,sans-serif',B='"IBM Plex Sans Arabic",Tahoma,sans-serif';
  const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,"#0b0822");g.addColorStop(.55,"#1d1150");g.addColorStop(1,"#3a1a6e");x.fillStyle=g;x.fillRect(0,0,W,H);
  const gl=x.createRadialGradient(W*.5,H*.42,0,W*.5,H*.42,640);gl.addColorStop(0,"rgba(139,92,255,.5)");gl.addColorStop(1,"rgba(139,92,255,0)");x.fillStyle=gl;x.fillRect(0,0,W,H);
  const R=gmRnd(gmHash(o.title+o.score));for(let i=0;i<170;i++){x.globalAlpha=R()*.6+.15;x.fillStyle="#fff";x.beginPath();x.arc(R()*W,R()*H,R()*1.8+.4,0,7);x.fill();}x.globalAlpha=1;
  /* أجرام اللعبة في الخلفية */
  const pl=o.art||["jupiter","saturn","earth"],dp=1;[[pl[0],880,300,120],[pl[1],170,1010,92],[pl[2],930,1080,54]].forEach(([k,px,py,r])=>{if(!k)return;const s=gmSprite(k,r,dp);x.globalAlpha=.9;x.drawImage(s,px-s.width/2,py-s.height/2);});x.globalAlpha=1;
  x.direction="rtl";x.textAlign="right";
  const lg=await cardLogoImg();if(lg)x.drawImage(lg,W-84-92,74,92,92);
  x.fillStyle="#fff";x.font=`700 46px ${D}`;x.fillText("أفق الذكاء",W-84-(lg?114:0),134);
  x.fillStyle="#c4abff";x.font=`600 34px ${B}`;x.fillText("صالة ألعاب أفق",W-84-(lg?114:0),180);
  x.textAlign="center";x.fillStyle="#ffd796";x.font=`800 ${o.title.length>16?60:76}px ${D}`;x.fillText(o.title,W/2,430,W-160);
  x.fillStyle="#fff";x.font=`800 230px ${D}`;x.direction="ltr";x.fillText(gmNum(o.score,0),W/2,690);x.direction="rtl";
  x.fillStyle="#d8d0ff";x.font=`500 44px ${B}`;x.fillText(o.label,W/2,770);
  if(o.grid){x.font=`400 64px ${B}`;x.direction="ltr";x.fillText(o.grid,W/2,870);x.direction="rtl";}
  else for(let i=0;i<3;i++){const sx=W/2+(i-1)*120,sy=880,on=i<o.stars;x.fillStyle=on?"#ffd25a":"rgba(255,255,255,.18)";x.beginPath();for(let j=0;j<10;j++){const a=-Math.PI/2+j*Math.PI/5,rr=j%2?26:60;x[j?"lineTo":"moveTo"](sx+Math.cos(a)*rr,sy+Math.sin(a)*rr);}x.closePath();x.fill();}
  const rk=gmRank();x.fillStyle="#ece8ff";x.font=`600 40px ${B}`;x.fillText("رتبتي: "+rk.name,W/2,1010);
  x.fillStyle="#ffd796";x.font=`700 52px ${D}`;x.fillText("تقدر تغلبني؟",W/2,1130);
  x.strokeStyle="rgba(196,171,255,.28)";x.lineWidth=2;x.beginPath();x.moveTo(84,H-176);x.lineTo(W-84,H-176);x.stroke();
  x.direction="ltr";x.textAlign="center";x.fillStyle="#c4abff";x.font=`600 38px ${B}`;x.fillText("ufuq-ai.github.io/#games",W/2,H-96);
  return c;}
async function gmShareCard(o,btn){if(btn.getAttribute("aria-busy")==="true")return;btn.setAttribute("aria-busy","true");
  const text=(o.shareText||("حققت "+gmNum(o.score,0)+" "+o.label+" في «"+o.title+"» في صالة ألعاب أفق. تقدر تغلبني؟"))+"\n"+SITE+"#games";
  try{const cv=await gmCardCanvas(o);const blob=await new Promise((ok,no)=>cv.toBlob(b=>b?ok(b):no(new Error("jpg")),"image/jpeg",.9));
    const file=new File([blob],"ufuq-games.jpg",{type:"image/jpeg"});
    if(navigator.canShare&&navigator.canShare({files:[file]})){try{await navigator.share({files:[file],title:"صالة ألعاب أفق",text});return;}catch(e){if(e&&e.name==="AbortError")return;}}
    if(navigator.share){try{await navigator.share({title:"صالة ألعاب أفق",text});return;}catch(e){if(e&&e.name==="AbortError")return;}}
    toast(await qSaveImage(cv.toDataURL("image/png"),"ufuq-games.png")?"حفظنا صورة نتيجتك في جهازك.":"تعذّر حفظ الصورة.");}
  catch(_){toast("تعذّر تجهيز الصورة. جرّب مرة أخرى.");}
  finally{btn.removeAttribute("aria-busy");}}
async function gmShareDaily(dd,day){const grid=dd.res.map(r=>r?"🟪":"⬛").join(""),text="تحدي أفق اليومي · "+gmDayName(day)+"\n"+grid+"\n"+dd.score+" من 10\n"+SITE+"#games";
  if(navigator.share){try{await navigator.share({title:"تحدي أفق اليومي",text});return;}catch(e){if(e&&e.name==="AbortError")return;}}
  try{await navigator.clipboard.writeText(text);toast("نسخنا نتيجتك، الصقها لأصحابك.");}catch(_){toast(text);}}

/* ================= صيد السماء ================= */
const GM_ROUNDS=[["rocky","الكواكب الصخرية","لها أسطح صلبة، وهي الأقرب إلى الشمس.","K302"],["moon","الأقمار","أجرام تدور حول كوكب أو كوكب قزم، لا حول الشمس مباشرة.","K26"],
 ["giant","الكواكب العملاقة","كواكب ضخمة بلا سطح صلب: غازية أو جليدية.","K302"],["dwarf","الكواكب القزمة","تدور حول الشمس، لكنها لم تنظف مدارها من الأجرام الأخرى.","K114"]];
function gmCatch(st,hud){
  const cv=el("canvas","gm-cv");cv.setAttribute("aria-label","ساحة صيد السماء: اضغط على الأجرام المطلوبة");st.append(cv);
  const x=cv.getContext("2d"),dpr=Math.min(2,devicePixelRatio||1),RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,raf=0,alive=true,run=false,paused=false,last=0,rnd=Math.random;
  let round=0,score=0,lives=3,combo=0,tLeft=0,objs=[],fx=[],spawnT=0,stats=null,hintUsed=false,goldDone=false,goldAt=-1,res=[];
  const bg=[];
  function size(){const r=st.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";x.setTransform(dpr,0,0,dpr,0,0);
    bg.length=0;const R=gmRnd(11);for(let i=0;i<Math.round(W*H/2200);i++)bg.push([R()*W,R()*H,R()*1.3+.3,R()*6]);}
  size();const onR=()=>size();addEventListener("resize",onR);
  const RS=()=>Math.max(24,Math.min(38,Math.min(W,H)*.068));
  function setHud(){hud.innerHTML=`<span class="gm-h-sc">${gmNum(score,0)}</span><span class="gm-h-lv" aria-label="${lives} محاولات باقية">${"<i>♥</i>".repeat(lives)}${"<i class=off>♥</i>".repeat(3-lives)}</span>`;}
  function intro(){run=false;const R=GM_ROUNDS[round];hintUsed=false;
    const p=gmPanel(st,`<span class="gm-chip">الجولة ${round+1} من 4</span><h2>اصطد <em>${R[1]}</em></h2><p>${R[2]}</p>
      <p class="gm-small">اضغط على كل جرم من ${R[1]} قبل أن يخرج من الشاشة. الضغطة الخطأ تكلفك قلبًا.</p>
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">ابدأ الجولة</button><button class="btn gm-hint" type="button">تلميح من أفق</button></div><div class="gm-hintbox" hidden></div>`);
    p.querySelector(".gm-go").onclick=()=>{p.remove();start();};
    p.querySelector(".gm-hint").onclick=ev=>{ev.currentTarget.remove();hintUsed=true;const hb=p.querySelector(".gm-hintbox");hb.hidden=false;hb.append(el("p",null,gmHintText(R[0])));const b=gmAskBtn(R[3]);if(b)hb.append(b);};
    setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
  function start(){objs=[];fx=[];spawnT=.3;tLeft=30;combo=0;stats={hit:0,targets:0,miss:0,wrong:0};run=true;last=performance.now();
    if(round>=1&&!goldDone&&rnd()<.45)goldAt=6+rnd()*18;else goldAt=-1;
    setHud();loop(last);}
  function spawn(){const R=GM_ROUNDS[round],keys=Object.keys(GM_B),tg=keys.filter(k=>GM_B[k][1]===R[0]),ot=keys.filter(k=>GM_B[k][1]!==R[0]);
    const isT=rnd()<.48,k=isT?tg[Math.floor(rnd()*tg.length)]:ot[Math.floor(rnd()*ot.length)],r=RS()*(GM_B[k][1]==="giant"?1.15:GM_B[k][1]==="star"?1.2:GM_B[k][1]==="moon"||GM_B[k][1]==="dwarf"?.85:1);
    const sp=(68+round*18+(30-tLeft)*1.5)*(W<500?.85:1)*(.85+rnd()*.35),side=rnd();let px,py,ang;
    if(side<.38){px=-r*1.5;py=H*(.15+rnd()*.6);ang=(rnd()-.5)*.6;}else if(side<.76){px=W+r*1.5;py=H*(.15+rnd()*.6);ang=Math.PI+(rnd()-.5)*.6;}else{px=W*(.15+rnd()*.7);py=-r*1.5;ang=Math.PI/2+(rnd()-.5)*.8;}
    objs.push({k,r,x:px,y:py,vx:Math.cos(ang)*sp,vy:Math.sin(ang)*sp,rot:rnd()*6,vr:(rnd()-.5)*.6,t:isT,age:0,out:false});
    if(isT)stats.targets++;}
  function burst(px,py,col,n,sp){if(RM)n=Math.min(n,6);for(let i=0;i<n;i++){const a=rnd()*7,v=(sp||140)*(.3+rnd());fx.push({x:px,y:py,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:1,c:col,s:1.5+rnd()*2.5});}}
  function float(px,py,txt,col){fx.push({x:px,y:py,vx:0,vy:-40,l:1.3,txt,c:col});}
  function tap(ev){if(!run||paused)return;const b=cv.getBoundingClientRect(),px=ev.clientX-b.left,py=ev.clientY-b.top;
    for(let i=objs.length-1;i>=0;i--){const o=objs[i],d=Math.hypot(o.x-px,o.y-py);if(d>o.r+(ev.pointerType==="touch"?16:8))continue;
      if(o.gold){goldDone=true;objs.splice(i,1);score+=500;burst(o.x,o.y,"#ffd25a",40,220);float(o.x,o.y-20,"+500 الأسطوانة الذهبية!","#ffd25a");gmSfx("gold");gmVib(40);gmBadge("record");setHud();return;}
      objs.splice(i,1);
      if(o.t){combo++;stats.hit++;const add=100+Math.min(combo-1,8)*25;score+=add;burst(o.x,o.y,"#c4abff",22);float(o.x,o.y-o.r,"+"+add+(combo>2?" ×"+combo:""),"#ffd796");gmSfx("ok",combo-1);gmVib(12);gmBadge("first");}
      else{combo=0;stats.wrong++;lives--;burst(o.x,o.y,"#ff5a6e",16,90);float(o.x,o.y-o.r,GM_B[o.k][0]+": "+GM_KIND[GM_B[o.k][1]],"#ff8a9a");gmSfx("bad");gmVib([30,40,30]);st.classList.remove("gm-shake");void st.offsetWidth;if(!RM)st.classList.add("gm-shake");
        if(lives<=0){setHud();end(true);return;}}
      setHud();return;}}
  cv.addEventListener("pointerdown",tap);
  function loop(t){if(!alive)return;const dt=Math.min(.05,(t-last)/1000)||0;last=t;
    if(run&&!paused){tLeft-=dt;spawnT-=dt;
      if(spawnT<=0){spawn();spawnT=Math.max(.4,.9-round*.12-(30-tLeft)*.011)*(.75+rnd()*.5);}
      if(goldAt>0&&30-tLeft>=goldAt){goldAt=-1;objs.push({k:"_gold",gold:true,r:18,x:W+30,y:H*(.2+rnd()*.3),vx:-(W/2.6),vy:H*.05,rot:0,vr:0,age:0});}
      for(const o of objs){o.x+=o.vx*dt;o.y+=o.vy*dt;o.rot+=o.vr*dt;o.age+=dt;}
      objs=objs.filter(o=>{const gone=o.x<-o.r*2-10||o.x>W+o.r*2+10||o.y>H+o.r*2+10||o.y<-o.r*3;if(gone&&o.t){stats.miss++;combo=0;}return !gone;});
      if(tLeft<=0){tLeft=0;roundEnd();}}
    for(const f of fx){f.x+=f.vx*dt;f.y+=f.vy*dt;f.vx*=.96;f.vy*=.96;f.l-=dt*(f.txt?.8:1.6);}fx=fx.filter(f=>f.l>0);
    draw(t);raf=requestAnimationFrame(loop);}
  function draw(t){x.clearRect(0,0,W,H);
    for(const [sx,sy,sr,ph] of bg){x.globalAlpha=.25+.35*(RM?.5:(.5+.5*Math.sin(t*.002+ph)));x.fillStyle="#fff";x.fillRect(sx,sy,sr,sr);}x.globalAlpha=1;
    if(run){const R=GM_ROUNDS[round];x.save();x.direction="rtl";x.textAlign="center";x.font="700 15px Cairo,sans-serif";x.fillStyle="rgba(255,215,150,.9)";x.fillText("اصطد: "+R[1],W/2,24);
      /* شريط الوقت */
      const u=tLeft/30;x.fillStyle="rgba(196,171,255,.18)";x.fillRect(W*.2,34,W*.6,4);x.fillStyle=u<.2?"#ff7a8a":"#c4abff";x.fillRect(W*.2+W*.6*(1-u),34,W*.6*u,4);x.restore();}
    const lab=Math.max(11,Math.min(14,W*.034));
    for(const o of objs){if(o.gold){x.save();x.translate(o.x,o.y);x.rotate(-.3);x.shadowColor="#ffd25a";x.shadowBlur=18;gmProbe(x,1.6,true,t/1000);x.restore();continue;}
      const s=gmSprite(o.k,Math.round(o.r),dpr);x.save();x.translate(o.x,o.y);if(GM_ART[o.k]&&!GM_ART[o.k].ring&&!GM_ART[o.k].sun)x.rotate(o.rot*.15);x.drawImage(s,-s.width/dpr/2,-s.height/dpr/2,s.width/dpr,s.height/dpr);x.restore();
      x.save();x.direction="rtl";x.textAlign="center";x.font=`700 ${lab}px Cairo,sans-serif`;const nm=GM_B[o.k][0],w=x.measureText(nm).width+14,ly=o.y+o.r+(GM_ART[o.k].ring==="sat"?2:10);
      x.fillStyle="rgba(11,8,34,.62)";x.beginPath();if(x.roundRect)x.roundRect(o.x-w/2,ly-lab*.9,w,lab*1.5,8);else x.rect(o.x-w/2,ly-lab*.9,w,lab*1.5);x.fill();x.fillStyle="#f4f1ff";x.fillText(nm,o.x,ly+lab*.3);x.restore();}
    for(const f of fx){x.globalAlpha=Math.max(0,Math.min(1,f.l));if(f.txt){x.save();x.direction="rtl";x.textAlign="center";x.font="800 16px Cairo,sans-serif";x.fillStyle=f.c;x.fillText(f.txt,f.x,f.y);x.restore();}
      else{x.fillStyle=f.c;x.beginPath();x.arc(f.x,f.y,f.s,0,7);x.fill();}}x.globalAlpha=1;}
  function roundEnd(){run=false;const pc=stats.targets?stats.hit/stats.targets:0;let s=pc>=.9&&!stats.wrong?3:pc>=.7?2:pc>=.4?1:0;if(hintUsed)s=Math.min(2,s);
    res.push(s);if(s>GM.catch.stars[round]){GM.catch.stars[round]=s;gmSave();}
    if(s===3&&!stats.wrong)gmBadge("hawk");if(GM.catch.stars.every(v=>v===3))gmBadge("hunter");
    objs=[];if(round<3){const p=gmPanel(st,`<span class="gm-chip">انتهت الجولة ${round+1}</span><h2>اصطدت ${stats.hit} من ${stats.targets}</h2>
      <div class="gm-rstars" aria-label="${s} من 3 نجوم">${[0,1,2].map(i=>`<i class="${i<s?"on":""}" style="--d:${i*.25+.15}s">★</i>`).join("")}</div>
      <p class="gm-small">${stats.wrong?"أخطأت "+stats.wrong+" "+(stats.wrong===1?"مرة":"مرات")+". ":"بلا أي خطأ! "}${hintUsed?"استعملت التلميح، فأعلى ما تناله في الجولة نجمتان.":""}</p>
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">الجولة التالية</button></div>`);
      for(let i=0;i<s;i++)setTimeout(()=>gmSfx("star",i),250+i*250);
      p.querySelector(".gm-go").onclick=()=>{round++;intro();};setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
    else end(false);}
  function end(dead){run=false;objs=[];const isBest=score>GM.catch.best;if(isBest){GM.catch.best=score;gmSave();}
    const st3=res.reduce((a,b)=>a+b,0);gmSfx(dead?"lose":"win");
    gmResult(st,{title:"صيد السماء",score,label:"نقطة",stars:Math.round(st3/4),best:GM.catch.best,isBest:isBest&&score>0,art:["saturn","mars","moon"],
      lines:[dead?"انتهت قلوبك في الجولة "+(round+1)+".":"أنهيت الجولات الأربع!","نجوم الجولات: "+res.map(v=>"★".repeat(v)||"—").join(" · ")],
      ask:[GM_ROUNDS[Math.min(round,3)][3]],again:()=>{round=0;score=0;lives=3;res=[];intro();}});}
  setHud();intro();raf=requestAnimationFrame(loop);
  return {stop(){alive=false;cancelAnimationFrame(raf);removeEventListener("resize",onR);},pause(){if(run&&!paused&&!st.querySelector(".gm-pn")){paused=true;const p=gmPanel(st,`<h2>توقفت اللعبة</h2><div class="gm-btns"><button class="btn btn-accent gm-go" type="button">تابع</button></div>`);p.querySelector(".gm-go").onclick=()=>{p.remove();paused=false;last=performance.now();};}}};}
function gmHintText(kind){
  if(kind==="rocky")return "الكواكب الصخرية أربعة فقط: عطارد والزهرة والأرض والمريخ. وكل ما بعدها من الكواكب عمالقة بلا سطح صلب.";
  if(kind==="giant")return "العمالقة أربعة: المشتري وزحل غازيان، وأورانوس ونبتون جليديان.";
  if(kind==="dwarf")return "الكواكب القزمة المسماة رسميًا خمسة: سيريس وبلوتو وإيريس وهاوميا وماكيماكي.";
  return "الأقمار هنا: "+Object.entries(GM_B).filter(([,b])=>b[1]==="moon").map(([,b])=>b[0]+" ("+b[3]+")").join("، ")+". وانتبه: الشمس نجم، وبلوتو كوكب قزم.";}

/* ================= ميزان الكون (وتحدي اليوم) ================= */
function gmScale(st,hud,daily){
  const today=gmDay();if(daily&&GM.daily[today]&&GM.daily[today].done){location.hash="games";return {stop(){}};}
  const rng=daily?gmRnd(gmHash("ufuq-daily-"+today)):Math.random;
  let n=0,score=0,lives=daily?99:3,streak=0,used=new Set(),busy=false,res=[];
  const box=el("div","gm-scale");st.append(box);
  box.innerHTML=`<p class="gm-q" aria-live="polite"></p>
    <div class="gm-beam" aria-hidden="true"><svg viewBox="0 0 320 70" preserveAspectRatio="xMidYMid meet"><path d="M160 14v52M136 66h48" stroke="#c4abff" stroke-width="3" stroke-linecap="round"/><g class="gm-arm"><path d="M30 16h260" stroke="#ffd796" stroke-width="4" stroke-linecap="round"/><path d="M30 16l-20 40M30 16l20 40M290 16l-20 40M290 16l20 40" stroke="rgba(196,171,255,.6)" stroke-width="1.4"/></g><circle cx="160" cy="14" r="6" fill="#ffd796"/></svg></div>
    <div class="gm-pans"><button class="gm-pan" type="button" data-s="0"></button><span class="gm-vs" aria-hidden="true">أم</span><button class="gm-pan" type="button" data-s="1"></button></div>
    <div class="gm-why" hidden></div>
    <p class="gm-small gm-src">الأرقام من جدول ناسا للكواكب.</p>`;
  const q=box.querySelector(".gm-q"),pans=[...box.querySelectorAll(".gm-pan")],arm=box.querySelector(".gm-arm"),why=box.querySelector(".gm-why");
  let cur=null;
  function setHud(){hud.innerHTML=daily?`<span class="gm-h-sc">${n} / 10</span><span class="gm-h-ok">✓ ${score}</span>`:`<span class="gm-h-sc">${score}</span><span class="gm-h-lv" aria-label="${lives} محاولات باقية">${"<i>♥</i>".repeat(lives)}${"<i class=off>♥</i>".repeat(3-lives)}</span>`;}
  const imgC={};function img(k){if(imgC[k])return imgC[k];const s=gmSprite(k,52,2);return imgC[k]=s.toDataURL();}
  function next(){if(daily&&n>=10){end();return;}
    cur=gmPick(rng,daily?Math.floor(n*1.4):score,used);n++;busy=false;why.hidden=true;why.replaceChildren();arm.style.transform="";
    const P=GM_P[cur.p];q.textContent=P[0];
    [cur.a,cur.b].forEach((k,i)=>{const b=pans[i];b.className="gm-pan";b.disabled=false;b.innerHTML=`<img alt="" src="${img(k)}" width="104" height="104"><strong>${GM_B[k][0]}</strong><span class="gm-val" aria-live="polite"></span>`;
      b.setAttribute("aria-label",GM_B[k][0]);});
    setHud();}
  function pick(i){if(busy||!cur)return;busy=true;gmAudio();const P=GM_P[cur.p],ks=[cur.a,cur.b],v=ks.map(k=>GM_FS[k][P[1]]),win=v[0]>v[1]?0:1,ok=i===win;
    pans.forEach((b,j)=>{b.disabled=true;b.classList.add(j===win?"gm-w":"gm-l");if(j===i)b.classList.add(ok?"gm-ok":"gm-no");
      const sp=b.querySelector(".gm-val");sp.textContent=P[2](v[j]);});
    /* الذراع يميل نحو الأكبر */
    arm.style.transform=`rotate(${win===0?7:-7}deg)`;
    res.push(ok?1:0);
    if(ok){score++;streak++;gmSfx("ok",Math.min(7,streak-1));gmVib(12);if(!daily&&score>=10)gmBadge("scale10");if(!daily&&score>=25)gmBadge("scale25");}
    else{streak=0;lives--;gmSfx("bad");gmVib([30,40,30]);}
    setHud();
    const k2=[cur.p,...ks.slice().sort()].join("|"),sw=GM_WHY[k2],gi=ks.some(k=>GM_B[k][1]==="giant"),note=sw?sw[0]:(cur.p===1||cur.p===5)&&!gi?"":P[5]||"";
    if(!ok||sw){why.hidden=false;why.append(el("p",null,(ok?"صح! ":"الجواب: "+GM_B[ks[win]][0]+". ")+note));
      const b=gmAskBtn(sw?sw[1]:P[3]);if(b)why.append(b);
      const go=el("button","btn btn-accent gm-next",(!daily&&lives<=0)||(daily&&n>=10)?"النتيجة":"التالي");go.type="button";go.onclick=()=>{if(!daily&&lives<=0)end();else next();};why.append(go);setTimeout(()=>go.focus({preventScroll:true}),40);}
    else setTimeout(()=>{if(gmCur&&gmCur.alive)next();},1250);}
  pans.forEach((b,i)=>b.onclick=()=>pick(i));
  function end(){busy=true;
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
  const api={alive:true,stop(){api.alive=false;},pause(){}};return api;}

/* ================= مقلاع الجاذبية ================= */
function gmSling(st,hud){
  const cv=el("canvas","gm-cv");cv.setAttribute("aria-label","ساحة مقلاع الجاذبية: اسحب المسبار للخلف وأفلته");st.append(cv);
  const x=cv.getContext("2d"),dpr=Math.min(2,devicePixelRatio||1),RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,S=1,ox=0,oy=0,raf=0,alive=true,last=0,clock=0,lv=Math.max(0,GM.sling.stars.findIndex(s=>!s));if(lv<0)lv=0;
  let L=null,tries=0,hinted=false,drag=null,shot=null,trail=[],boom=[],state="aim",paused=false;
  const bg=[];
  function size(){const r=st.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+"px";cv.style.height=H+"px";x.setTransform(dpr,0,0,dpr,0,0);
    S=Math.min(W/SL_W,H/SL_H);ox=(W-SL_W*S)/2;oy=(H-SL_H*S)/2;bg.length=0;const R=gmRnd(5);for(let i=0;i<Math.round(W*H/1800);i++)bg.push([R()*W,R()*H,R()*1.3+.3,R()*6]);}
  size();const onR=()=>size();addEventListener("resize",onR);
  const toW=(px,py)=>[(px-ox)/S,(py-oy)/S];
  function setHud(){hud.innerHTML=`<span class="gm-h-ok">مرحلة</span><span class="gm-h-sc">${lv+1}/${SL_LV.length}</span><span class="gm-h-ok">محاولة ${tries+1}</span>`;hud.setAttribute("aria-label","المرحلة "+(lv+1)+" من "+SL_LV.length+"، المحاولة "+(tries+1));}
  function intro(){L=SL_LV[lv];tries=0;hinted=false;state="intro";shot=null;trail=[];drag=null;if(hb){hb.remove();hb=null;}setHud();
    const p=gmPanel(st,`<span class="gm-chip">المرحلة ${lv+1} من ${SL_LV.length}</span><h2>${L.n}</h2><p>${L.tip}</p>
      ${lv===4?`<p class="gm-small">${gmKb("K339").split(".").slice(0,2).join(".")}.</p>`:""}
      <div class="gm-btns"><button class="btn btn-accent gm-go" type="button">جاهز</button>${lv>0?'<button class="btn gm-pick" type="button">اختر مرحلة</button>':""}</div>`);
    p.querySelector(".gm-go").onclick=()=>{p.remove();state="aim";};
    const pk=p.querySelector(".gm-pick");if(pk)pk.onclick=()=>levels();
    setTimeout(()=>{const b=p.querySelector(".gm-go");if(b)b.focus({preventScroll:true});},60);}
  function levels(){const p=gmPanel(st,`<h2>اختر مرحلة</h2><div class="gm-lvls"></div>`);const g=p.querySelector(".gm-lvls");
    SL_LV.forEach((l,i)=>{const open=i===0||GM.sling.stars[i-1]>0||GM.sling.stars[i]>0,b=el("button","gm-lvl");b.type="button";b.disabled=!open;
      b.innerHTML=`<b>${i+1}</b><span></span><small>${open?"★".repeat(GM.sling.stars[i])+"☆".repeat(3-GM.sling.stars[i]):"🔒"}</small>`;b.querySelector("span").textContent=l.n;
      b.onclick=()=>{lv=i;intro();};g.append(b);});}
  /* التحكم: اسحب من المسبار (أو من أي مكان قريب) للخلف، والسرعة عكس اتجاه السحب */
  const MAXD=120;
  function vel(){if(!drag)return null;const vm=L.vmax||SL_VMAX;let dx=drag.sx-drag.x,dy=drag.sy-drag.y;const d=Math.hypot(dx,dy);if(d<6)return null;const k=Math.min(1,d/MAXD)*vm/d;return [dx*k,dy*k,Math.min(1,d/MAXD)];}
  cv.addEventListener("pointerdown",ev=>{if(state!=="aim"||paused)return;gmAudio();const b=cv.getBoundingClientRect(),p=toW(ev.clientX-b.left,ev.clientY-b.top);
    drag={sx:L.s[0],sy:L.s[1],x:p[0],y:p[1],id:ev.pointerId};
    if(Math.hypot(p[0]-L.s[0],p[1]-L.s[1])>90){drag.sx=p[0];drag.sy=p[1];} /* سحب من أي مكان: نقطة البداية هي مكان الضغطة */
    cv.setPointerCapture(ev.pointerId);ev.preventDefault();});
  cv.addEventListener("pointermove",ev=>{if(!drag||ev.pointerId!==drag.id)return;const b=cv.getBoundingClientRect(),p=toW(ev.clientX-b.left,ev.clientY-b.top);
    const prev=vel();drag.x=p[0];drag.y=p[1];const v=vel();if(v&&(!prev||Math.round(v[2]*10)!==Math.round(prev[2]*10)))gmSfx("tick");});
  cv.addEventListener("pointerup",ev=>{if(!drag||ev.pointerId!==drag.id)return;const v=vel();drag=null;if(!v)return;launch(v[0],v[1]);});
  cv.addEventListener("pointercancel",()=>{drag=null;});
  /* لوحة المفاتيح: الأسهم للاتجاه والقوة، والمسافة للإطلاق */
  let kAng=-90,kPow=.6;
  cv.tabIndex=0;cv.addEventListener("keydown",ev=>{if(state!=="aim")return;const m={ArrowLeft:[-3,0],ArrowRight:[3,0],ArrowUp:[0,.05],ArrowDown:[0,-.05]}[ev.key];
    if(m){ev.preventDefault();kAng=Math.max(-178,Math.min(-2,kAng+m[0]));kPow=Math.max(.15,Math.min(1,kPow+m[1]));const vm=L.vmax||SL_VMAX,a=kAng*Math.PI/180;drag={sx:L.s[0],sy:L.s[1],x:L.s[0]-Math.cos(a)*kPow*MAXD,y:L.s[1]-Math.sin(a)*kPow*MAXD,id:-1,key:1};}
    else if((ev.key===" "||ev.key==="Enter")&&drag&&drag.key){ev.preventDefault();const v=vel();drag=null;if(v)launch(v[0],v[1]);}});
  function launch(vx,vy){state="fly";gmSfx("launch");gmVib(15);const t0=clock;shot={o:slSim(L,vx,vy,t0,SL_TMAX,2),t:0,t0};trail=[];}
  function finish(){const o=shot.o;
    if(o.loops)gmBadge("loop");
    if(o.res==="win"){state="won";gmSfx("gate");gmVib(40);const s=Math.min(hinted?2:3,tries===0?3:tries<=2?2:1);
      if(s>GM.sling.stars[lv]){GM.sling.stars[lv]=s;gmSave();}
      gmBadge("orbit1");if(lv===4)gmBadge("assist");if(GM.sling.stars.every(v=>v>0))gmBadge("sling");
      burst(L.g[0],L.g[1],"#ffd796",40);
      setTimeout(()=>{if(!alive)return;const last=lv===SL_LV.length-1;
        const p=gmResult(st,{title:"مقلاع الجاذبية · "+L.n,score:lv+1,label:"المرحلة",stars:s,max:3,best:lv+1,isBest:false,art:[SL_LV[lv].b[0].k,"saturn","moon"],
          lines:[tries===0?"من أول محاولة!":"وصلت في المحاولة "+(tries+1)+".",o.vmax>(L.vmax||SL_VMAX)*1.08?"أسرع سرعة بلغها المسبار: "+Math.round(o.vmax)+"، أي أسرع من إطلاقك بفضل الجاذبية.":"",
            hinted?"استعملت التلميح، فأعلى ما تناله نجمتان.":""].filter(Boolean),
          ask:lv>=4?["K339"]:[],againLabel:last?"العب المراحل من جديد":"المرحلة التالية",
          again:()=>{lv=last?0:lv+1;const pn=st.querySelector(".gm-pn");if(pn)pn.remove();intro();},
          shareText:"أنهيت المرحلة "+(lv+1)+" «"+L.n+"» في «مقلاع الجاذبية» بـ"+s+" "+(s===1?"نجمة":"نجوم")+" في صالة ألعاب أفق. تقدر؟"});
        p.querySelector(".gm-bst").textContent=GM.sling.stars.filter(Boolean).length+" من "+SL_LV.length+" مراحل منتهية";},RM?200:900);}
    else{tries++;setHud();state="aim";
      if(o.res==="hit"){burst(o.x,o.y,"#ff8a5a",30);gmSfx("boom");gmVib([40,30,40]);}else gmSfx("bad");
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
      if(flashT>0)flashT-=dt;}
    draw(t);raf=requestAnimationFrame(loop);}
  function draw(t){x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,W,H);
    for(const [sx,sy,sr,ph] of bg){x.globalAlpha=.2+.3*(RM?.5:(.5+.5*Math.sin(t*.0015+ph)));x.fillStyle="#fff";x.fillRect(sx,sy,sr,sr);}x.globalAlpha=1;
    if(!L)return;x.setTransform(dpr*S,0,0,dpr*S,dpr*ox,dpr*oy);
    const bt=state==="fly"&&shot?shot.t0+shot.t:clock;
    /* الشمس في مرحلة المساعدة: قوس متوهج في الأسفل */
    if(L.sun){const g=x.createRadialGradient(180,SL_H+120,40,180,SL_H+120,260);g.addColorStop(0,"rgba(255,220,120,.85)");g.addColorStop(.35,"rgba(255,160,60,.35)");g.addColorStop(1,"rgba(255,120,40,0)");x.fillStyle=g;x.fillRect(-80,SL_H-160,SL_W+160,300);
      x.strokeStyle="rgba(255,210,140,.25)";x.lineWidth=1;for(let i=0;i<5;i++){const yy=SL_H-30-i*90;x.beginPath();x.moveTo(30,yy);x.lineTo(30,yy+16);x.moveTo(25,yy+10);x.lineTo(30,yy+16);x.lineTo(35,yy+10);x.moveTo(330,yy);x.lineTo(330,yy+16);x.moveTo(325,yy+10);x.lineTo(330,yy+16);x.lineTo(335,yy+10);x.stroke();}}
    /* حقل الجاذبية: حلقات خفيفة حول كل جرم */
    for(const o of L.b){const [bx,by]=slPos(o,bt);for(let i=1;i<=3;i++){x.strokeStyle=`rgba(196,171,255,${.11/i})`;x.lineWidth=1;x.beginPath();x.arc(bx,by,o.r+Math.sqrt(o.mu)*.045*i,0,7);x.stroke();}
      if(o.mv&&o.mv[0]==="orb"){x.strokeStyle="rgba(255,255,255,.08)";x.setLineDash([3,6]);x.beginPath();x.arc(o.mv[1],o.mv[2],o.mv[3],0,7);x.stroke();x.setLineDash([]);}
      if(o.mv&&o.mv[0]==="lin"){x.strokeStyle="rgba(255,215,150,.35)";x.lineWidth=1.5;const dir=Math.sign(o.mv[3]);x.beginPath();x.moveTo(bx-dir*(o.r+14),by);x.lineTo(bx-dir*(o.r+44),by);x.stroke();
        x.beginPath();x.moveTo(bx+dir*(o.r+10),by);x.lineTo(bx+dir*(o.r+22),by);x.moveTo(bx+dir*(o.r+16),by-5);x.lineTo(bx+dir*(o.r+22),by);x.lineTo(bx+dir*(o.r+16),by+5);x.stroke();}
      const s=gmSprite(o.k,o.r,Math.ceil(dpr*S*1.0)||1),sw=s.width/(Math.ceil(dpr*S*1.0)||1);x.drawImage(s,bx-sw/2,by-sw/2,sw,sw);}
    /* البوابة */
    {const [gx,gy,gr]=L.g;x.save();x.translate(gx,gy);const pul=RM?0:Math.sin(t*.004)*2;
      const gg=x.createRadialGradient(0,0,gr*.2,0,0,gr*1.6);gg.addColorStop(0,"rgba(255,215,150,.25)");gg.addColorStop(1,"rgba(255,215,150,0)");x.fillStyle=gg;x.beginPath();x.arc(0,0,gr*1.6,0,7);x.fill();
      x.rotate(RM?0:t*.0012);x.strokeStyle="#ffd796";x.lineWidth=3;x.setLineDash([8,6]);x.beginPath();x.arc(0,0,gr+pul,0,7);x.stroke();x.setLineDash([]);
      x.rotate(RM?0:-t*.0024);x.strokeStyle="rgba(196,171,255,.8)";x.lineWidth=1.5;x.beginPath();x.arc(0,0,gr*.62,0,Math.PI*1.4);x.stroke();x.restore();}
    /* الخط المنقط: بداية الطريق المتوقع، أو كله مع التلميح */
    const v=state==="aim"?vel():null;
    if(v){const pr=slSim(L,v[0],v[1],clock,hinted?7:(lv===4?1.6:.9),6),p=pr.pts;x.fillStyle="rgba(244,241,255,.85)";
      for(let i=0;i<p.length;i+=2){const a=1-i/p.length*.85;x.globalAlpha=a;x.beginPath();x.arc(p[i],p[i+1],1.9,0,7);x.fill();}x.globalAlpha=1;
      /* المقلاع: شريطان من المسبار إلى مكان الإصبع */
      x.strokeStyle="rgba(255,215,150,.75)";x.lineWidth=2.2;x.beginPath();x.moveTo(L.s[0]-10,L.s[1]+6);x.lineTo(L.s[0]-v[0]/(L.vmax||SL_VMAX)*MAXD,L.s[1]-v[1]/(L.vmax||SL_VMAX)*MAXD);x.lineTo(L.s[0]+10,L.s[1]+6);x.stroke();
      x.fillStyle="#ffd796";x.font="700 13px Cairo,sans-serif";x.textAlign="center";x.fillText(Math.round(v[2]*100)+"%",L.s[0],L.s[1]+30);}
    /* الأثر والمسبار */
    if(trail.length>3){x.lineCap="round";x.lineJoin="round";const n=trail.length/2;
      for(let i=1;i<n;i++){const a=i/n;x.strokeStyle=`rgba(196,171,255,${.15+.75*a})`;x.lineWidth=1+2.2*a;x.beginPath();x.moveTo(trail[i*2-2],trail[i*2-1]);x.lineTo(trail[i*2],trail[i*2+1]);x.stroke();}}
    let px=L.s[0],py=L.s[1],ang=-Math.PI/2;
    if(state==="fly"&&trail.length>=4){px=trail[trail.length-2];py=trail[trail.length-1];ang=Math.atan2(py-trail[trail.length-3],px-trail[trail.length-4]);}
    else if(v)ang=Math.atan2(v[1],v[0]);
    if(state!=="won"){x.save();x.translate(px,py);x.rotate(ang+Math.PI/2);
      if(state==="fly"&&!RM){x.fillStyle="rgba(255,200,120,.8)";x.beginPath();x.moveTo(-3,10);x.lineTo(0,16+Math.random()*6);x.lineTo(3,10);x.fill();}
      x.shadowColor="#c4abff";x.shadowBlur=10;gmProbe(x,1,false,t/1000);x.restore();}
    for(const b of boom){x.globalAlpha=Math.max(0,b.l);x.fillStyle=b.c;x.beginPath();x.arc(b.x,b.y,2.2,0,7);x.fill();}x.globalAlpha=1;
    x.setTransform(dpr,0,0,dpr,0,0);
    if(flashT>0){x.globalAlpha=Math.min(1,flashT);x.direction="rtl";x.textAlign="center";x.font="700 15px Cairo,sans-serif";const w=Math.min(W-24,x.measureText(flashM).width+28);
      x.fillStyle="rgba(11,8,34,.82)";x.beginPath();if(x.roundRect)x.roundRect(W/2-w/2,H-64,w,36,18);else x.rect(W/2-w/2,H-64,w,36);x.fill();x.fillStyle="#ffd796";x.fillText(flashM,W/2,H-40,W-40);x.globalAlpha=1;}
    if(state==="aim"&&!v&&tries===0&&lv===0){x.direction="rtl";x.textAlign="center";x.font="600 14px Cairo,sans-serif";x.fillStyle="rgba(244,241,255,"+(.55+.35*Math.sin(t*.004))+")";x.fillText("اسحب المسبار للأسفل ثم أفلته",W/2,oy+(L.s[1]+44)*S);}}
  setHud();intro();last=performance.now();raf=requestAnimationFrame(loop);
  return {stop(){alive=false;cancelAnimationFrame(raf);removeEventListener("resize",onR);},pause(){if(paused||st.querySelector(".gm-pn"))return;paused=true;const p=gmPanel(st,`<h2>توقفت اللعبة</h2><div class="gm-btns"><button class="btn btn-accent gm-go" type="button">تابع</button></div>`);p.querySelector(".gm-go").onclick=()=>{p.remove();paused=false;last=performance.now();};}};}

/* ---------- بطاقة الصالة في الرئيسية ---------- */
function gmHome(){const h=$("#gm-home");if(!h)return;const rk=gmRank();
  h.innerHTML=`<section class="sec" style="padding-top:0"><div class="wrap"><a class="gm-tease" href="#games">
    <div class="gm-tz-art" aria-hidden="true">${gmCardArt("sling")}</div>
    <div class="gm-tz-tx"><span class="gm-kick">جديد · صالة ألعاب أفق</span><h3>العب بالكواكب والجاذبية</h3><p>صيد السماء، وميزان الكون، ومقلاع الجاذبية، وتحدي جديد كل يوم.${rk.s?" رتبتك الآن: «"+rk.name+"».":""}</p><span class="gm-play">ادخل الصالة ←</span></div></a></div></section>`;}
