# 2.18 «تحديات المفاجآت» (16 ديسمبر 2026): الترقية الحادية عشرة، للمفاجآت القديمة.
# في بطاقة ست من المفاجآت السبع تحدٍّ صغير يُلعب بالإصبع عن المعلومة التي تكشفها، مطوي حتى يُضغط «جرّب التحدي»:
# جيومتري داش: قِس الأرض بعصا (إراتوستينس)؛ قليتش: أصلِح فوييجر 1 بنقل برنامجه؛ آليات القتل: طيّر إنجينيويتي؛
# السرك الرقمي: انفخ الكون (قانون هابل)؛ هولو نايت: أطلِق ذباب الفاكهة؛ سلكسونغ: نسيج بلا وزن (سكايلاب 3).
# الحل يُحفظ في ufuq-eggx ولا يغيّر عدّ المفاجآت ولا القبو. وفي القبو بطاقة «تحديات المفاجآت» بكوكبة من ست نجوم تعيد فتحها.
# يُطبَّق بعد patch151 (2.17).
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)
CL_NEW=r""" {v:"2.18",date:"2026-12-16",title:"تحديات المفاجآت",items:["في بطاقة ست من المفاجآت السبع صار تحدٍّ صغير عن المعلومة التي تكشفها: قِس محيط الأرض بعصا كما فعل إراتوستينس، وأصلِح برنامج فوييجر 1 من على بعد 24 مليار كيلومتر، وطيّر إنجينيويتي في هواء المريخ الرقيق، وانفخ الكون واكتشف قانون هابل، وأطلِق ذباب الفاكهة إلى الفضاء وأعِده سالمًا، وراقب عنكبوت سكايلاب بلا جاذبية.","لكل تحدٍّ مصدره من ناسا أو الجمعية الفيزيائية الأمريكية. وفي القبو بطاقة جديدة، «تحديات المفاجآت»، تضيء فيها نجمة لكل تحدٍّ تحلّه، وتعيد فتحها منها."]},
"""
JS_OLD="/* ---------- sky tools ---------- */"
JS_NEW=r"""/* ---------- 2.18: تحديات المفاجآت السبع ----------
   ست من المفاجآت صار في بطاقتها «تحدٍّ» صغير يُلعب بالإصبع، عن المعلومة نفسها التي تكشفها
   (الأولى، إشارة المشتري، في «اسأل أفق» ولها لوحتها). التحديات اختيارية ولا تغيّر عدّ المفاجآت ولا القبو.
   ما حُلّ منها يُحفظ في جهاز الزائر فقط (ufuq-eggx)، والقبو يعرضها كوكبةً من ست نجوم ويعيد فتحها.
   البطاقة داكنة في الوضعين (--sky-2)، فألوان الرسم ثابتة. */
const EGGX_ALL=[["dash","قِس الأرض بعصا","جيومتري داش"],["glitch","أصلِح فوييجر 1","قليتش"],["drone","طيّر إنجينيويتي","آليات القتل"],["exit","انفخ الكون","السرك الرقمي"],["hk","أطلِق الذباب","هولو نايت"],["silk","نسيج بلا وزن","سلكسونغ"]];
const EGGX_NAME=Object.fromEntries(EGGX_ALL.map(([k,n])=>[k,n]));
const EGGX_C={gold:"#ffd796",mint:"#7dffb0",coral:"#ff8a94",ice:"#8fb2ff",fg:"#efeaff",dim:"rgba(239,234,255,.55)"};
function eggxGet(){const v=store.get("ufuq-eggx",[]);return new Set(Array.isArray(v)?v.filter(k=>EGGX_NAME[k]):[]);}
function eggxMark(k){const s=eggxGet();if(!s.has(k)){s.add(k);store.set("ufuq-eggx",[...s]);}}
function eggxCount(){const n=eggxGet().size,N=EGGX_ALL.length;return n>=N?"حللت التحديات الست كلها!":`حللت ${n} من ${N} تحديات`;}
const eggxFont=(px,wt)=>`${wt||400} ${px}px `+getComputedStyle(document.body).fontFamily;
/* كوكبة التقدم: ست نجوم، تضيء نجمة لكل تحدٍّ محلول، ويضيء الخط بين نجمتين مضيئتين */
function eggxStars(big){const f=eggxGet(),W=136,H=34,P=[[10,26],[34,10],[58,22],[82,8],[104,24],[126,14]].map(([x,y])=>[W-x,y]); /* من اليمين، مثل القراءة */
  let s=`<svg class="egx-stars${big?" big":""}" viewBox="0 0 ${W} ${H}" width="${big?W*1.6:W}" height="${big?H*1.6:H}" aria-hidden="true">`;
  for(let i=1;i<P.length;i++){const on=f.has(EGGX_ALL[i-1][0])&&f.has(EGGX_ALL[i][0]);s+=`<line x1="${P[i-1][0]}" y1="${P[i-1][1]}" x2="${P[i][0]}" y2="${P[i][1]}" stroke="${on?EGGX_C.gold:"rgba(239,234,255,.18)"}" stroke-width="${on?1.3:1}"${on?"":' stroke-dasharray="2 3"'}/>`;}
  P.forEach(([x,y],i)=>{const on=f.has(EGGX_ALL[i][0]);s+=on?`<circle cx="${x}" cy="${y}" r="6" fill="${EGGX_C.gold}" opacity=".22"/><path d="M${x} ${y-4.6}L${x+1.3} ${y-1.3}L${x+4.6} ${y}L${x+1.3} ${y+1.3}L${x} ${y+4.6}L${x-1.3} ${y+1.3}L${x-4.6} ${y}L${x-1.3} ${y-1.3}Z" fill="${EGGX_C.gold}"/>`:`<circle cx="${x}" cy="${y}" r="2" fill="rgba(239,234,255,.35)"/>`;});
  return s+"</svg>";}
/* لوحة رسم بعرض الحاوية، حادة على الشاشات عالية الدقة */
function eggxCv(box,h){const cv=el("canvas","egx-cv");box.append(cv);const w=Math.max(240,Math.round(box.clientWidth||300)),d=Math.min(2,window.devicePixelRatio||1);
  cv.width=Math.round(w*d);cv.height=Math.round(h*d);cv.style.height=h+"px";const g=cv.getContext("2d");g.setTransform(d,0,0,d,0,0);return {cv,g,w,h};}
/* نجوم ثابتة (لا ترتجف بين الإطارات) */
function eggxStarfield(w,h,n,seed){let a=seed||7;const r=()=>(a=(a*16807)%2147483647)/2147483647,s=[];for(let i=0;i<n;i++)s.push([r()*w,r()*h,r()*1.2+.3,r()*.6+.25]);return s;}
function eggxDrawStars(g,S,k){S.forEach(([x,y,r,o])=>{g.globalAlpha=o*(k==null?1:k);g.fillStyle="#fff";g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fill();});g.globalAlpha=1;}
/* لافتة صغيرة فوق الرسم */
function eggxTag(g,t,x,y,c,al){g.font=eggxFont(12,600);const m=g.measureText(t).width+14;let L=al==="right"?x-m:al==="left"?x:x-m/2;
  g.fillStyle="rgba(10,8,28,.72)";g.beginPath();g.roundRect?g.roundRect(L,y-11,m,20,10):g.rect(L,y-11,m,20);g.fill();g.fillStyle=c||EGGX_C.fg;g.textAlign="center";g.textBaseline="middle";g.fillText(t,L+m/2,y);g.textBaseline="alphabetic";}
function eggxSrc(t,u){const p=el("p","egx-src"),a=el("a",null,t);a.href=u;a.target="_blank";a.rel="noopener noreferrer";p.append(a);return p;}
function eggxShow(n){setTimeout(()=>{if(n&&n.isConnected&&n.scrollIntoView)n.scrollIntoView({behavior:eggStill()?"auto":"smooth",block:"nearest"});},80);}
function eggxWin(box,t,src,url){const w=el("div","egx-win");w.append(el("span","egx-seal","✓"),el("p",null,t),eggxSrc(src,url));box.append(w);eggxShow(w);return w;}
/* أزرار خيارات: الخطأ يُشرح ويبقى السؤال، والصواب يكمل */
function eggxAsk(box,q,opts,ok,why,next){
  const w=el("div","egx-q");w.append(el("p","egx-ask",q));const r=el("div","egx-opts"),say=el("p","egx-say");say.setAttribute("role","status");
  opts.forEach((o,i)=>{const b=el("button","egx-opt",o);b.type="button";b.onclick=()=>{if(i===ok){r.querySelectorAll("button").forEach(x=>x.disabled=true);b.classList.add("hit");say.className="egx-say hit";say.textContent="صحيح!";next(w);}
    else{b.classList.add("miss");b.disabled=true;say.className="egx-say miss";say.textContent=why[i]||"ليس هذا. جرّب غيره.";}};r.append(b);});
  w.append(r,say);box.append(w);eggxShow(w);return w;}
function eggxSay(n,t,c){n.className="egx-say"+(c?" "+c:"");n.textContent=t;}
const EGGX={
 /* جيومتري داش: إراتوستينس. APS News (يونيو 2006): 7.2 درجة = 1/50 من الدائرة، و5,000 ستاديون، فالمحيط 250,000 ستاديون، والستاديون بين 500 و600 قدم تقريبًا */
 dash(box,done){
  box.append(el("p",null,"ظهر يوم الانقلاب الصيفي كانت الشمس فوق أسوان تمامًا، فلا ظل للعصا. وفي الإسكندرية شمالها كان للعصا ظل. أشعة الشمس متوازية، فزاوية الظل هي نفسها الزاوية بين المدينتين عند مركز الأرض."));
  const {g,w,h}=eggxCv(box,220),cx=Math.round(w*.62),R=330,cy=150+R,a=-7.2*2.5*Math.PI/180;
  /* سماء الظهيرة */
  const sk=g.createLinearGradient(0,0,0,h);sk.addColorStop(0,"#2b2a6a");sk.addColorStop(.55,"#5b5a9c");sk.addColorStop(1,"#c89b6a");g.fillStyle=sk;g.fillRect(0,0,w,h);
  const sun=g.createRadialGradient(cx,-30,4,cx,-30,120);sun.addColorStop(0,"rgba(255,240,200,.95)");sun.addColorStop(.25,"rgba(255,215,150,.5)");sun.addColorStop(1,"rgba(255,215,150,0)");g.fillStyle=sun;g.fillRect(0,0,w,140);
  g.strokeStyle="rgba(255,226,170,.3)";g.lineWidth=1;for(let x=10;x<w;x+=22){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke();}
  /* سطح الأرض */
  const gr=g.createLinearGradient(0,150,0,h);gr.addColorStop(0,"#d8b07a");gr.addColorStop(1,"#8a5f36");g.fillStyle=gr;g.beginPath();g.arc(cx,cy,R,Math.PI*1.2,Math.PI*1.8);g.lineTo(w,h);g.lineTo(0,h);g.closePath();g.fill();
  g.strokeStyle="rgba(255,240,210,.7)";g.lineWidth=1.5;g.beginPath();g.arc(cx,cy,R,Math.PI*1.2,Math.PI*1.8);g.stroke();
  const P=t=>[cx+R*Math.sin(t),cy-R*Math.cos(t)],[sx,sy]=P(0),[ax,ay]=P(a),L=46,ux=Math.sin(a),uy=-Math.cos(a),tx=ax+ux*L,ty=ay+uy*L;
  /* الظل: من قاعدة العصا إلى حيث يقع شعاع الشمس المار برأسها */
  const s=(tx-ax)/Math.cos(a),ex=tx,ey=ay+s*Math.sin(a);
  g.strokeStyle="rgba(40,22,10,.75)";g.lineWidth=5;g.lineCap="round";g.beginPath();g.moveTo(ax,ay);g.lineTo(ex,ey);g.stroke();
  g.strokeStyle=EGGX_C.gold;g.lineWidth=1.6;g.setLineDash([4,3]);g.beginPath();g.moveTo(tx,0);g.lineTo(ex,ey);g.stroke();g.setLineDash([]);
  g.strokeStyle="#fff7e6";g.lineWidth=3.2;g.beginPath();g.moveTo(sx,sy);g.lineTo(sx,sy-L);g.moveTo(ax,ay);g.lineTo(tx,ty);g.stroke();g.lineCap="butt";
  g.strokeStyle=EGGX_C.gold;g.lineWidth=2;g.beginPath();g.arc(tx,ty,18,Math.atan2(-uy,-ux),Math.PI/2,Math.atan2(-uy,-ux)>Math.PI/2);g.stroke();
  /* نصفا القطر نحو المركز البعيد */
  g.strokeStyle="rgba(255,255,255,.4)";g.setLineDash([2,4]);g.beginPath();g.moveTo(sx,sy);g.lineTo(cx,h);g.moveTo(ax,ay);g.lineTo(cx+(ax-cx)*.15,h);g.stroke();g.setLineDash([]);
  eggxTag(g,"أسوان",sx+8,sy-L-14,EGGX_C.fg,"left");eggxTag(g,"الإسكندرية",ax,ay+22);eggxTag(g,"7.2°",tx+16,ty+36,EGGX_C.gold,"left");
  eggxTag(g,"نحو مركز الأرض ↓",cx,h-14);
  g.font=eggxFont(11);g.fillStyle="rgba(255,255,255,.75)";g.textAlign="center";g.fillText("الزاوية مكبَّرة في الرسم لتراها",w/2,16);
  eggxAsk(box,"ظل العصا في الإسكندرية يميل 7.2 درجة. كم مرة تدخل 7.2 درجة في الدائرة الكاملة (360 درجة)؟",["25 مرة","50 مرة","72 مرة"],1,["25 × 7.2 = 180 درجة فقط، نصف الدائرة.",null,"72 × 7.2 أكثر من 500 درجة. اقسم 360 على 7.2."],()=>{
   eggxAsk(box,"فالمسافة بين أسوان والإسكندرية جزء من 50 جزءًا متساوية من محيط الأرض. وقاسها المسّاحون بخطواتهم فكانت نحو 5,000 ستاديون (وحدة طول يونانية). فكم محيط الأرض؟",["5,050 ستاديون","100 ستاديون","250,000 ستاديون"],2,["الجمع لا يكفي: المسافة جزء واحد من 50 جزءًا.","القسمة تصغّرها، والمحيط أكبر من المسافة بخمسين مرة.",null],()=>{
     eggxWin(box,"هذا ما حسبه إراتوستينس قبل أكثر من 2,200 سنة: نحو 250,000 ستاديون. ولا يُعرف طول الستاديون الذي استعمله بالضبط، ويقدّره العلماء بين 500 و600 قدم تقريبًا، فيكون محيطه بين 38 و46 ألف كيلومتر. ومحيط الأرض عند خط الاستواء نحو 40 ألف كيلومتر.","المصدر: الجمعية الفيزيائية الأمريكية (APS)","https://www.aps.org/apsnews/2006/06/eratosthenes-measures-earth");done();});});},
 /* قليتش: فوييجر 1. ناسا (22 أبريل 2024): قسّموا البرنامج أجزاء ووزّعوها في ذاكرة حاسوب البيانات، وأرسلوه 18 أبريل، وجاء الرد 20 أبريل، والإشارة تقطع نحو 22.5 ساعة */
 glitch(box,done){
  box.append(el("p",null,"رقاقة في ذاكرة حاسوب البيانات في فوييجر 1 تعطلت، وعليها جزء من برنامجه. ولا توجد في الذاكرة مساحة فارغة واحدة تتسعه كله. انقل أجزاءه الأربعة إلى الخانات الفارغة: اضغط جزءًا، ثم خانة فارغة."));
  const C=6,L=["أ","ب","ج","د"],chip=[13,14,15,16],free=[1,5,9,20,24,27,29],board=el("div","egx-board"),grid=el("div","egx-mem"),cells=[],at={},say=el("p","egx-say");let sel=null,placed=0;
  say.setAttribute("role","status");board.append(el("span","egx-bl","ذاكرة حاسوب البيانات (FDS)"),grid);
  const hex="0123456789ABCDEF";
  for(let i=0;i<C*5;i++){const b=el("button","egx-cell");b.type="button";cells.push(b);grid.append(b);
    if(chip.includes(i)){const p=L[chip.indexOf(i)];b.classList.add("bad","piece");b.textContent=p;at[p]=i;b.setAttribute("aria-label","الجزء "+p+" على الرقاقة المعطلة");}
    else if(free.includes(i)){b.classList.add("free");b.setAttribute("aria-label","خانة فارغة");}
    else{b.classList.add("used");b.disabled=true;b.textContent=hex[(i*7)%16]+hex[(i*11+3)%16];b.setAttribute("aria-label","خانة مشغولة");}}
  const fix=el("div","egx-q"),fb=el("button","btn btn-accent egx-wide","حدّث العناوين ثم أرسل إلى فوييجر 1");fb.type="button";fix.append(fb);
  cells.forEach((b,i)=>b.onclick=()=>{
    if(b.classList.contains("bad")&&b.classList.contains("piece")){cells.forEach(x=>x.classList.remove("sel"));sel=b.textContent;b.classList.add("sel");grid.classList.add("picking");eggxSay(say,"اختر خانة فارغة للجزء «"+sel+"».");return;}
    if(b.classList.contains("free")&&sel){const from=cells[at[sel]];from.classList.remove("piece","sel");from.textContent="";from.disabled=true;from.setAttribute("aria-label","خانة معطلة");
      b.classList.remove("free");b.classList.add("piece","moved");b.textContent=sel;b.disabled=true;b.setAttribute("aria-label","الجزء "+sel);at[sel]=i;sel=null;placed++;grid.classList.remove("picking");
      if(placed<4){eggxSay(say,`نقلت ${placed} من 4.`);return;}
      eggxSay(say,"نقلت الأجزاء الأربعة! لكنها الآن متفرقة، وكل جزء يحتاج أن يعرف أين يجد الجزء الذي بعده.","hit");
      cells.forEach(x=>{if(x.classList.contains("free"))x.disabled=true;});box.append(fix);eggxShow(fix);return;}
    if(b.classList.contains("free"))eggxSay(say,"اختر جزءًا من الرقاقة المعطلة أولًا (الخانات الحمراء).");});
  const key=el("div","egx-legend");[["used","مشغولة"],["free","فارغة"],["bad","الرقاقة المعطلة"]].forEach(([c,t])=>{const s=el("span");s.append(el("i",c),document.createTextNode(t));key.append(s);});
  box.append(board,key,say);
  fb.onclick=()=>{fb.disabled=true;cells.filter(x=>x.classList.contains("moved")).forEach((x,j)=>{x.style.setProperty("--d",j*.12+"s");x.classList.add("linked");});
    const tr=el("div","egx-trip"),bar=el("span","egx-bar"),dot=el("i"),lab=el("p","egx-say","الأرض ← 22 ساعة ونصف ← فوييجر 1");
    tr.append(el("span","egx-end earth"),bar,el("span","egx-end craft"));bar.append(dot);fix.append(tr,lab);eggxShow(tr);
    const still=eggStill(),T=still?0:2600,end=()=>{eggxSay(lab,"وصل الرد: بيانات مفهومة!","hit");tr.classList.add("ok");
      eggxWin(fix,"هذا ما فعله مهندسو ناسا: أرسلوا البرنامج المقسَّم في 18 أبريل 2024. والإشارة تقطع نحو 22 ساعة ونصف في كل اتجاه، فوصلهم الرد في 20 أبريل، وفيه بيانات مفهومة لأول مرة منذ نوفمبر 2023، والمركبة على بعد 24 مليار كيلومتر.","المصدر: ناسا","https://science.nasa.gov/blogs/voyager/2024/04/22/nasas-voyager-1-resumes-sending-engineering-updates-to-earth/");done();};
    if(still){end();return;}
    dot.className="go";dot.style.animationDuration=T+"ms";
    setTimeout(()=>{if(!dot.isConnected)return;eggxSay(lab,"فوييجر 1 ← 22 ساعة ونصف ← الأرض");dot.className="back";setTimeout(()=>{if(dot.isConnected)end();},T);},T);};},
 /* آليات القتل: إنجينيويتي. JPL: المراوح نحو 2,400 دورة في الدقيقة، وجو المريخ نحو 1% من كثافة جو الأرض، وجاذبيته 38%.
    الرفع يتناسب مع كثافة الهواء ومربع سرعة الدوران، فسرعة التحليق على الأرض ≈ 2400 × √(0.01 ÷ 0.38) ≈ 390 */
 drone(box,done){
  box.append(el("p",null,"دوّر المراوح حتى ترتفع المروحية عن سطح المريخ. هواء المريخ رقيق جدًا، فكم يكفيها؟"));
  const P={mars:{n:"المريخ",H:2400,s1:"#3b2230",s2:"#c98a5a",g1:"#a5532f",g2:"#5e2a17",hill:"#7a3b22"},earth:{n:"الأرض",H:390,s1:"#1c3f78",s2:"#8cc3ee",g1:"#5c9a4f",g2:"#2c5a2c",hill:"#3e7444"}};
  let pl="mars",rpm=0,y=0,vy=0,ang=0,raf=0,ok=false,dust=[];
  const tabs=el("div","egx-tabs");box.append(tabs);const {cv,g,w,h}=eggxCv(box,190),meter=el("div","egx-meter"),fill=el("i"),rl=el("p","egx-rl"),rng=el("input"),out=el("p","egx-say");
  meter.append(fill,el("b",null,"100%"));meter.dir="ltr"; /* مع المنزلقة: من اليسار */out.setAttribute("role","status");
  Object.entries(P).forEach(([k,p])=>{const b=el("button","egx-tab"+(k===pl?" on":""),p.n);b.type="button";b.setAttribute("aria-pressed",String(k===pl));b.onclick=()=>{pl=k;tabs.querySelectorAll("button").forEach(x=>{x.classList.toggle("on",x===b);x.setAttribute("aria-pressed",String(x===b));});y=0;vy=0;tell();};tabs.append(b);});
  rng.type="range";rng.min=0;rng.max=3000;rng.step=50;rng.value=0;rng.dir="ltr";rng.className="egx-rng";rng.setAttribute("aria-label","سرعة دوران المراوح");
  box.append(meter,rl,rng,out);
  const lift=()=>Math.pow(rpm/P[pl].H,2);
  const tell=()=>{const Lf=lift(),pc=Math.round(Lf*100);rl.textContent=`سرعة المراوح: ${rpm.toLocaleString("en-US")} دورة في الدقيقة`;
    fill.style.width=Math.min(100,Lf*50)+"%";meter.classList.toggle("up",Lf>=1);
    eggxSay(out,Lf>=1?`ترتفع! قوة الرفع ${Lf>=10?"أكبر من وزنها بعشر مرات":pc+"% من وزنها"} على ${P[pl].n}.`:`قوة الرفع ${pc}% من وزنها على ${P[pl].n}. تحتاج 100% على الأقل.`,Lf>=1?"hit":"");
    if(Lf>=1&&pl==="mars"&&!ok){ok=true;eggxWin(box,"طارت! تقول ناسا إن مراوح إنجينيويتي تدور نحو 2,400 دورة في الدقيقة، لأن كثافة جو المريخ نحو 1% من كثافة جو الأرض، مع أن جاذبيته 38% منها فقط. جرّب الأرض: هواؤها الكثيف يرفعها بسرعة أقل بكثير، نحو 390 دورة في هذا الحساب التقريبي.","المصدر: مختبر الدفع النفاث في ناسا","https://www.jpl.nasa.gov/news/press_kits/ingenuity/landing/quick_facts/");done();}};
  rng.oninput=()=>{rpm=+rng.value;tell();};
  const draw=()=>{if(!cv.isConnected){cancelAnimationFrame(raf);return;}const p=P[pl],Lf=lift(),gy=h-34,still=eggStill();
    vy+=(Lf>=1?Math.min(2.4,(Lf-1)*1.5+.5):-1.4)*.06;vy=Math.max(-2.6,Math.min(2.2,vy));y=Math.max(0,Math.min(gy-104,y+vy));if(y===0)vy=Math.max(0,vy);
    const sk=g.createLinearGradient(0,0,0,gy);sk.addColorStop(0,p.s1);sk.addColorStop(1,p.s2);g.fillStyle=sk;g.fillRect(0,0,w,gy);
    g.fillStyle=p.hill;g.beginPath();g.moveTo(0,gy);for(let x=0;x<=w;x+=w/8)g.lineTo(x,gy-14-10*Math.sin(x*.03)-6*Math.cos(x*.071));g.lineTo(w,gy);g.fill();
    const gg=g.createLinearGradient(0,gy,0,h);gg.addColorStop(0,p.g1);gg.addColorStop(1,p.g2);g.fillStyle=gg;g.fillRect(0,gy,w,h-gy);
    const x=w/2,by=gy-10-y,sp=rpm/3000;ang+=still?0:sp*1.1;
    g.fillStyle="rgba(0,0,0,.28)";g.beginPath();g.ellipse(x,gy+4,Math.max(8,26-y*.18),4,0,0,Math.PI*2);g.fill();
    if(!still&&y<30&&sp>.3&&dust.length<60)for(let i=0;i<3;i++)dust.push({x:x+(Math.random()-.5)*20,y:gy,vx:(Math.random()<.5?-1:1)*(1+Math.random()*2.4)*sp,vy:-Math.random()*.9,l:1});
    dust=dust.filter(d=>(d.l-=.025)>0);dust.forEach(d=>{d.x+=d.vx;d.y+=d.vy;g.fillStyle=`rgba(${pl==="mars"?"230,170,120":"230,230,210"},${d.l*.5})`;g.beginPath();g.arc(d.x,d.y,2.2,0,Math.PI*2);g.fill();});
    /* المروحية: جسم وأرجل ولوح شمسي ومحور ومروحتان، مكبَّرة قليلًا حول قدميها */
    g.save();g.translate(x,by+10);g.scale(1.35,1.35);g.translate(-x,-(by+10));
    g.strokeStyle="#d7dbe4";g.lineWidth=2;g.beginPath();[[-1,1],[1,1]].forEach(([sx])=>{g.moveTo(x+sx*9,by-2);g.lineTo(x+sx*20,by+10);});g.stroke();
    g.fillStyle="#e9ecf2";g.beginPath();g.roundRect?g.roundRect(x-11,by-14,22,14,4):g.rect(x-11,by-14,22,14);g.fill();g.fillStyle="#c9a44a";g.fillRect(x-7,by-10,14,3);
    g.fillStyle="#2b3f72";g.fillRect(x-15,by-46,30,5);g.strokeStyle="#d7dbe4";g.beginPath();g.moveTo(x,by-14);g.lineTo(x,by-46);g.stroke();
    [by-24,by-34].forEach((ry,i)=>{const c=Math.cos(ang*(i?1:-1)*3);if(sp>.55&&!still){g.fillStyle="rgba(255,215,150,.22)";g.beginPath();g.ellipse(x,ry,40,3.2,0,0,Math.PI*2);g.fill();}
      g.strokeStyle="rgba(255,226,170,"+(sp>.55&&!still?.45:.95)+")";g.lineWidth=3;g.beginPath();g.moveTo(x-40*c,ry);g.lineTo(x+40*c,ry);g.stroke();});
    g.restore();eggxTag(g,p.n,12,18,EGGX_C.fg,"left");eggxTag(g,Math.round(y/4)+" م",w-12,18,EGGX_C.gold,"right");
    raf=requestAnimationFrame(draw);};
  tell();raf=requestAnimationFrame(draw);},
 /* السرك الرقمي: الكون بلا حافة. ناسا (Imagine the Universe): تشبيه البالون، وقانون هابل v = H × r */
 exit(box,done){
  box.append(el("p",null,"هذه مجرات مرسومة على بالون، والنجمة الذهبية مجرتك. اسحب لتنفخ البالون، ثم اضغط المجرة التي ابتعدت عن مجرتك أكثر من غيرها."));
  const {cv,g,w,h}=eggxCv(box,250),rng=el("input"),say=el("p","egx-say"),S=eggxStarfield(w,h,60,11);say.setAttribute("role","status");
  rng.type="range";rng.min=100;rng.max=200;rng.value=100;rng.dir="ltr";rng.className="egx-rng";rng.setAttribute("aria-label","انفخ البالون");box.append(rng,say);
  const D=[[.05,-.1],[-.45,-.3],[.4,-.42],[-.2,.45],[.55,.25],[-.55,.18],[.15,.66],[.3,.05],[-.3,-.62],[.66,-.1],[-.08,.2]],home=0,R0=Math.min(w,h)*.25,hx0=w/2+D[0][0]*R0,hy0=h/2+D[0][1]*R0;
  const far=D.reduce((b,p,i)=>{const d=Math.hypot(p[0]-D[home][0],p[1]-D[home][1]);return d>b[0]?[d,i]:b;},[0,-1])[1];
  let s=1,won=false,miss=-1;
  const pos=(p,k)=>[hx0+(p[0]-D[home][0])*R0*k,hy0+(p[1]-D[home][1])*R0*k];
  const gal=(x,y,i,c)=>{g.save();g.translate(x,y);g.rotate(i*.7);const gl=g.createRadialGradient(0,0,0,0,0,9);gl.addColorStop(0,c);gl.addColorStop(1,"rgba(255,255,255,0)");g.fillStyle=gl;g.beginPath();g.ellipse(0,0,9,4.5,0,0,Math.PI*2);g.fill();g.fillStyle="#fff";g.beginPath();g.arc(0,0,1.6,0,Math.PI*2);g.fill();g.restore();};
  const draw=()=>{g.clearRect(0,0,w,h);eggxDrawStars(g,S,.8);const R=R0*s*1.05,[cx,cy]=pos([0,0],s);
    const halo=g.createRadialGradient(cx,cy,R*.9,cx,cy,R*1.25);halo.addColorStop(0,"rgba(255,140,200,.18)");halo.addColorStop(1,"rgba(255,140,200,0)");g.fillStyle=halo;g.beginPath();g.arc(cx,cy,R*1.25,0,Math.PI*2);g.fill();
    const b=g.createRadialGradient(cx-R*.35,cy-R*.4,R*.05,cx,cy,R);b.addColorStop(0,"rgba(255,190,225,.55)");b.addColorStop(.6,"rgba(190,90,200,.35)");b.addColorStop(1,"rgba(90,40,160,.45)");g.fillStyle=b;g.beginPath();g.arc(cx,cy,R,0,Math.PI*2);g.fill();
    g.fillStyle="rgba(255,255,255,.35)";g.beginPath();g.ellipse(cx-R*.42,cy-R*.48,R*.16,R*.08,-.7,0,Math.PI*2);g.fill();
    g.strokeStyle="rgba(255,190,225,.7)";g.lineWidth=1.5;g.beginPath();g.moveTo(cx,cy+R);g.quadraticCurveTo(cx+6,cy+R+12,cx-2,cy+R+24);g.stroke();
    const [hx,hy]=pos(D[home],s);
    D.forEach((p,i)=>{if(i===home)return;const [x,y]=pos(p,s),[x0,y0]=pos(p,1);
      if(s>1.02){g.strokeStyle=won&&i===far?"rgba(125,255,176,.85)":"rgba(255,255,255,.28)";g.lineWidth=won&&i===far?2:1;g.setLineDash([2,3]);g.beginPath();g.moveTo(x0,y0);g.lineTo(x,y);g.stroke();g.setLineDash([]);}
      gal(x,y,i,won&&i===far?"rgba(125,255,176,.95)":i===miss?"rgba(255,138,148,.9)":"rgba(220,230,255,.85)");});
    if(won){const [fx,fy]=pos(D[far],s);g.strokeStyle="rgba(125,255,176,.5)";g.lineWidth=1.2;g.beginPath();g.moveTo(hx,hy);g.lineTo(fx,fy);g.stroke();}
    g.shadowColor=EGGX_C.gold;g.shadowBlur=12;g.fillStyle=EGGX_C.gold;g.font="20px sans-serif";g.textAlign="center";g.textBaseline="middle";g.fillText("★",hx,hy);g.shadowBlur=0;g.textBaseline="alphabetic";
    eggxTag(g,"× "+s.toFixed(2),w-12,18,EGGX_C.gold,"right");};
  rng.oninput=()=>{s=+rng.value/100;miss=-1;draw();if(!won)eggxSay(say,s<1.9?"انفخ أكثر.":"كل المسافات تضاعفت. اضغط المجرة التي ابتعدت عن مجرتك أكثر من غيرها.");};
  cv.onclick=e=>{if(won)return;if(s<1.9){eggxSay(say,"انفخ البالون إلى آخره أولًا.");return;}
    const q=cv.getBoundingClientRect(),mx=e.clientX-q.left,my=e.clientY-q.top;let best=-1,bd=30;
    D.forEach((p,i)=>{if(i===home)return;const [x,y]=pos(p,s),d=Math.hypot(x-mx,y-my);if(d<bd){bd=d;best=i;}});
    if(best<0){eggxSay(say,"اضغط على إحدى المجرات.");return;}
    if(best!==far){miss=best;draw();eggxSay(say,"ابتعدت هذه فعلًا، لكن غيرها ابتعد أكثر. قارن أطوال الخطوط المنقطة: كل خط هو المسافة التي ابتعدتها المجرة عنك.","miss");return;}
    won=true;draw();eggxSay(say,"صحيح! أبعد مجرة عنك هي التي ابتعدت أكثر.","hit");
    eggxWin(box,"تضاعفت كل المسافات في الوقت نفسه، فالمجرة البعيدة قطعت مسافة أطول، أي ابتعدت أسرع. وهذا ما وجده الفلكي إدوين هابل: كلما بعدت المجرة زادت سرعة ابتعادها عنا. ولو جعلت أي مجرة أخرى مجرتك لرأيت الشيء نفسه: لا مركز للتمدد، ولا حافة لسطح البالون.","المصدر: ناسا","https://imagine.gsfc.nasa.gov/ask_astro/cosmology.html");done();};
  draw();},
 /* هولو نايت: ذباب الفاكهة على «في-2». ناسا (تاريخ الطب الفضائي): بلغت حاوية الذباب 106 أميال، ونزلت بمظلة والذباب حي.
    فيزياء اللعبة مبسطة ومسرَّعة، وليست أرقام «في-2» الحقيقية */
 hk(box,done){
  box.append(el("p",null,"اضغط مطولًا لتشغيل المحرك، وأوصل حاوية الذباب إلى ارتفاع رحلتها الحقيقية، ثم افتح المظلة وهي تهبط لتعود سالمة."));
  const {cv,g,w,h}=eggxCv(box,250),hold=el("button","btn btn-accent egx-hold","اضغط مطولًا للإطلاق"),chute=el("button","btn btn-ghost","افتح المظلة"),say=el("p","egx-say"),S=eggxStarfield(w,h*.55,50,5);
  hold.type="button";chute.type="button";chute.disabled=true;say.setAttribute("role","status");const r=el("div","egx-acts");r.append(hold,chute);box.append(r,say);
  const TOP=240,GOAL=171,A=75,G=40,BURN=2.5;let st="pad",fuel=BURN,alt=0,v=0,peak=0,on=false,open=false,last=0,raf=0,trail=[];
  const yOf=a=>h-24-(a/TOP)*(h-44);
  const draw=()=>{const k=Math.min(1,alt/120);
    const sk=g.createLinearGradient(0,0,0,h);sk.addColorStop(0,"#03020c");sk.addColorStop(.45,"#0d1240");sk.addColorStop(1,"#3a6db0");g.fillStyle=sk;g.fillRect(0,0,w,h);eggxDrawStars(g,S,.9);
    g.fillStyle="#2f5a34";g.fillRect(0,h-24,w,24);g.fillStyle="#244827";g.fillRect(0,h-24,w,3);
    g.font=eggxFont(10);g.fillStyle="rgba(239,234,255,.55)";g.textAlign="right";[50,100,150,200].forEach(a=>{const yy=yOf(a);g.fillRect(w-6,yy,6,1);g.fillText(a+"",w-10,yy+3);});
    const gy=yOf(GOAL);g.strokeStyle=EGGX_C.gold;g.lineWidth=1.2;g.setLineDash([5,4]);g.beginPath();g.moveTo(0,gy);g.lineTo(w-34,gy);g.stroke();g.setLineDash([]);
    eggxTag(g,"171 كم: الرحلة الحقيقية",12,gy-14,EGGX_C.gold,"left");
    const x=Math.round(w*.64),y=yOf(alt);
    trail.forEach((t,i)=>{g.fillStyle=`rgba(220,220,235,${.04+.18*i/trail.length})`;g.beginPath();g.arc(x+Math.sin(i)*2,yOf(t),3+(trail.length-i)*.12,0,Math.PI*2);g.fill();});
    if(open){g.fillStyle="#ff8a5c";g.beginPath();g.arc(x,y-26,16,Math.PI,0);g.fill();g.fillStyle="#ffd796";g.beginPath();g.arc(x,y-26,16,Math.PI*1.33,Math.PI*1.66);g.lineTo(x,y-26);g.fill();
      g.strokeStyle="rgba(239,234,255,.8)";g.lineWidth=1;g.beginPath();g.moveTo(x-16,y-26);g.lineTo(x,y-6);g.lineTo(x+16,y-26);g.stroke();}
    g.fillStyle="#eef0f6";g.beginPath();g.moveTo(x,y-16);g.quadraticCurveTo(x+7,y-8,x+6,y+10);g.lineTo(x-6,y+10);g.quadraticCurveTo(x-7,y-8,x,y-16);g.fill();
    g.fillStyle="#1d1d24";g.fillRect(x-6,y-2,12,3);g.fillStyle="#c9c3e6";g.beginPath();g.moveTo(x-6,y+4);g.lineTo(x-11,y+12);g.lineTo(x-6,y+10);g.fill();g.beginPath();g.moveTo(x+6,y+4);g.lineTo(x+11,y+12);g.lineTo(x+6,y+10);g.fill();
    if(on&&fuel>0){const fl=g.createLinearGradient(0,y+10,0,y+34);fl.addColorStop(0,"#fff2c0");fl.addColorStop(.4,"#ffb347");fl.addColorStop(1,"rgba(255,90,40,0)");g.fillStyle=fl;g.beginPath();g.moveTo(x-5,y+10);g.lineTo(x,y+30+Math.random()*8);g.lineTo(x+5,y+10);g.fill();}
    eggxTag(g,Math.round(alt)+" كم",12,18,EGGX_C.fg,"left");
    g.fillStyle="rgba(239,234,255,.2)";g.fillRect(12,32,70,6);g.fillStyle=fuel/BURN>.25?"#ffb347":"#ff6a5c";g.fillRect(12,32,70*fuel/BURN,6);g.font=eggxFont(10);g.fillStyle=EGGX_C.dim;g.textAlign="left";g.fillText("الوقود",86,38);};
  const end=(t,cls,win)=>{st="end";on=false;eggxSay(say,t,cls);chute.disabled=true;hold.disabled=false;hold.textContent="أعد الإطلاق";hold.classList.remove("on");draw();
    if(win){eggxWin(box,"عاد الذباب حيًا! تقول ناسا إن ذباب الفاكهة كان أول الحيوانات في الفضاء: حملته صواريخ «في-2» بعد الحرب العالمية الثانية، وفي إحدى تلك الرحلات بلغت حاويته 106 أميال (نحو 171 كيلومترًا)، ثم نزلت بمظلة، ووُجد الذباب حيًا وبصحة جيدة. وما زال العلماء يدرسونه في الفضاء حتى اليوم.","المصدر: ناسا","https://www.nasa.gov/wp-content/uploads/static/history/afspbio/part1.htm");done();}};
  const step=t=>{if(!cv.isConnected){cancelAnimationFrame(raf);return;}const dt=Math.min(.05,(t-last)/1000||0);last=t;
    if(st==="fly"){if(on&&fuel>0){fuel=Math.max(0,fuel-dt);v+=A*dt;}v-=G*dt;if(open)v=Math.max(v,-34);alt+=v*dt;peak=Math.max(peak,alt);
      if(Math.random()<.6)trail.push(alt);if(trail.length>40)trail.shift();
      chute.disabled=open||v>=0;if(fuel<=0){hold.disabled=true;hold.classList.remove("on");}
      if(alt<=0){alt=0;trail=[];if(peak<GOAL)end(`بلغت الحاوية ${Math.round(peak)} كم فقط. أبقِ المحرك يعمل مدة أطول.`,"miss");else if(!open)end("بلغت الارتفاع، لكن المظلة لم تُفتح فتحطمت الحاوية. افتحها وهي تهبط.","miss");else end(`وصلت ${Math.round(peak)} كم وعادت بالمظلة سالمة!`,"hit",true);return;}}
    draw();raf=requestAnimationFrame(step);};
  const go=e=>{if(e)e.preventDefault();if(st==="end"||st==="pad"){st="fly";fuel=BURN;alt=0;v=0;peak=0;open=false;trail=[];eggxSay(say,"المحرك يعمل… أبقِ إصبعك.");hold.textContent="اضغط مطولًا للإطلاق";last=performance.now();cancelAnimationFrame(raf);raf=requestAnimationFrame(step);}
    if(fuel>0){on=true;hold.classList.add("on");}};
  const stop=()=>{on=false;hold.classList.remove("on");if(st==="fly"&&fuel>0&&v>0)eggxSay(say,"أوقفت المحرك. افتح المظلة حين تبدأ الحاوية بالهبوط.");};
  hold.addEventListener("pointerdown",go);["pointerup","pointerleave","pointercancel"].forEach(e=>hold.addEventListener(e,stop));
  hold.addEventListener("keydown",e=>{if((e.key===" "||e.key==="Enter")&&!e.repeat)go(e);});hold.addEventListener("keyup",e=>{if(e.key===" "||e.key==="Enter")stop();});
  hold.addEventListener("contextmenu",e=>e.preventDefault());
  chute.onclick=()=>{open=true;chute.disabled=true;eggxSay(say,"انفتحت المظلة.");};
  draw();},
 /* سلكسونغ: عناكب سكايلاب 3. ناسا: العنكبوت تحس بوزنها لتعرف كم تجعل خيطها سميكًا، ونسجت «أرابيلا» شبكتها بلا جاذبية (1973) */
 silk(box,done){
  box.append(el("p",null,"بدّل بين الجاذبية وانعدامها، وراقب العنكبوت المعلقة بخيطها."));
  const tabs=el("div","egx-tabs");box.append(tabs);const {cv,g,w,h}=eggxCv(box,200),say=el("p","egx-say");say.setAttribute("role","status");let grav=true,t=0,raf=0,seen={on:1},asked=false,sx=w/2,sy=h*.7;
  [["on","الجاذبية تعمل"],["off","بلا جاذبية"]].forEach(([k,n])=>{const b=el("button","egx-tab"+(k==="on"?" on":""),n);b.type="button";b.setAttribute("aria-pressed",String(k==="on"));b.onclick=()=>{grav=k==="on";seen[k]=1;tabs.querySelectorAll("button").forEach(x=>{x.classList.toggle("on",x===b);x.setAttribute("aria-pressed",String(x===b));});tell();};tabs.append(b);});
  box.append(say);
  const tell=()=>{eggxSay(say,grav?"وزنها يشدّ الخيط فيستقيم، فتحسّ كم هي ثقيلة.":"لا وزن يشدّها: تطفو والخيط مرتخٍ.");
    if(seen.on&&seen.off&&!asked){asked=true;eggxAsk(box,"قبل التجربة خشي العلماء ألا تعرف العنكبوت كيف تنسج في الفضاء. لماذا؟",["لأن حريرها يتجمد في الفضاء","لأنها تحس بوزنها لتعرف كم تجعل خيطها سميكًا","لأن المحطة مظلمة دائمًا"],1,["داخل المحطة هواء ودفء مثل أي غرفة.",null,"في المحطة إضاءة، والمشكلة في شيء غاب عنها هناك."],()=>{
      eggxWin(box,"ولهذا اقترحت الطالبة جوديث مايلز التجربة. وفي 1973 حملت رحلة «سكايلاب 3» عنكبوتين، «أرابيلا» و«أنيتا»، فنسجت «أرابيلا» شبكتها بلا جاذبية وصوّرها الرواد.","المصدر: ناسا","https://www.nasa.gov/image-article/judiths-web-student-experiment-aboard-skylab-3/");done();});}};
  /* شبكة خافتة في الخلفية */
  const web=()=>{const ox=w*.78,oy=h*.32;g.strokeStyle="rgba(239,234,255,.13)";g.lineWidth=1;for(let i=0;i<10;i++){const a=i*Math.PI/5;g.beginPath();g.moveTo(ox,oy);g.lineTo(ox+70*Math.cos(a),oy+70*Math.sin(a));g.stroke();}
    [18,34,50,66].forEach(r=>{g.beginPath();for(let i=0;i<=10;i++){const a=i*Math.PI/5,x=ox+r*Math.cos(a),y=oy+r*Math.sin(a);i?g.lineTo(x,y):g.moveTo(x,y);}g.stroke();});};
  const draw=()=>{if(!cv.isConnected){cancelAnimationFrame(raf);return;}const still=eggStill();t+=still?0:.016;
    const bg=g.createLinearGradient(0,0,0,h);bg.addColorStop(0,"#2a2f3f");bg.addColorStop(1,"#171a26");g.fillStyle=bg;g.fillRect(0,0,w,h);
    g.strokeStyle="rgba(200,210,230,.25)";g.lineWidth=2;g.strokeRect(10,8,w-20,h-16);g.fillStyle="rgba(200,210,230,.3)";for(let x=22;x<w-14;x+=28){g.beginPath();g.arc(x,14,1.5,0,Math.PI*2);g.arc(x,h-14,1.5,0,Math.PI*2);g.fill();}
    g.fillStyle="rgba(255,240,200,.07)";g.beginPath();g.ellipse(w/2,14,w*.3,24,0,0,Math.PI);g.fill();web();
    const ax=w*.4,ay=14,tx=grav?ax:ax+Math.sin(t*.7)*w*.2,ty=grav?h*.7:h*.48+Math.sin(t*1.1)*h*.14;sx+=(tx-sx)*.06;sy+=(ty-sy)*.06;if(still){sx=tx;sy=ty;}
    g.strokeStyle="rgba(239,234,255,.9)";g.lineWidth=1.1;g.beginPath();g.moveTo(ax,ay);
    const sl=Math.min(1,Math.hypot(sx-ax,sy-ay)/(h*.7));if(grav&&Math.abs(sx-ax)<3)g.lineTo(sx,sy-10);else g.bezierCurveTo(ax+50*Math.sin(t)*(1-sl*.5),ay+70,sx-50*Math.cos(t*.8),sy-50,sx,sy-10);g.stroke();
    const k=grav?0:Math.sin(t*3);g.strokeStyle="#b9b2db";g.lineWidth=1.4;
    for(let i=0;i<4;i++){const yy=sy-3+i*3.4,d=(i-1.5)*.5+k*.25;g.beginPath();g.moveTo(sx-4,yy);g.quadraticCurveTo(sx-12,yy-6+d*4,sx-17,yy+2+i*2);g.moveTo(sx+4,yy);g.quadraticCurveTo(sx+12,yy-6-d*4,sx+17,yy+2+i*2);g.stroke();}
    const bd=g.createRadialGradient(sx-2,sy+2,1,sx,sy+4,9);bd.addColorStop(0,"#a796d8");bd.addColorStop(1,"#4b3f7a");g.fillStyle=bd;g.beginPath();g.ellipse(sx,sy+5,7,8.5,0,0,Math.PI*2);g.fill();
    g.fillStyle="#6a5ca3";g.beginPath();g.arc(sx,sy-5,4.6,0,Math.PI*2);g.fill();g.fillStyle="#f2ecff";g.beginPath();g.arc(sx,sy+5,1.4,0,Math.PI*2);g.arc(sx-2.2,sy+2,1,0,Math.PI*2);g.arc(sx+2.2,sy+2,1,0,Math.PI*2);g.fill();
    if(grav){g.strokeStyle=EGGX_C.gold;g.lineWidth=2;g.beginPath();g.moveTo(sx+30,sy-10);g.lineTo(sx+30,sy+18);g.lineTo(sx+25,sy+12);g.moveTo(sx+30,sy+18);g.lineTo(sx+35,sy+12);g.stroke();eggxTag(g,"الوزن",sx+34,sy+32,EGGX_C.gold);}
    eggxTag(g,"سكايلاب 3 · 1973",w-16,h-26,EGGX_C.dim,"right");
    raf=requestAnimationFrame(draw);};
  tell();raf=requestAnimationFrame(draw);}
};
/* صندوق التحدي داخل بطاقة المفاجأة: مطوي حتى يُضغط، فلا تطول البطاقة على الجوال */
function eggxBox(k){
  const w=el("section","egx"),hd=el("div","egx-h"),state=el("div","egx-state"),txt=el("span");w.setAttribute("aria-label","تحدّي المفاجأة: "+EGGX_NAME[k]);
  hd.append(el("span","egx-kick","تحدّي المفاجأة"),el("b",null,EGGX_NAME[k]));w.append(hd);
  const mark=()=>{const d=eggxGet().has(k);state.innerHTML=eggxStars();txt.textContent=(d?"✓ حللته · ":"")+eggxCount();state.append(txt);state.classList.toggle("hit",d);};
  const go=el("button","egx-go",eggxGet().has(k)?"العب التحدي مرة أخرى ←":"جرّب التحدي ←");go.type="button";
  const start=()=>{w.querySelectorAll(".egx-body").forEach(x=>x.remove());go.remove();w.classList.add("open");const b=el("div","egx-body");w.insertBefore(b,state);
    EGGX[k](b,()=>{const first=!eggxGet().has(k);eggxMark(k);mark();if(first&&!eggStill()){state.classList.remove("pop");void state.offsetWidth;state.classList.add("pop");}});
    const again=el("button","wow-again","العبه من البداية");again.type="button";again.onclick=start;b.append(again);
    const mo=new MutationObserver(()=>{if(again.nextSibling)b.append(again);});mo.observe(b,{childList:true});
    eggxShow(b);};
  go.onclick=start;w.append(go,state);mark();w.egxStart=start;return w;}
/* من القبو: بطاقة فيها التحدي وحده */
function eggxOpen(k){
  const old=document.getElementById("egg-pop");if(old)old.remove();
  const p=el("div","egg-pop"),c=el("div","egg-card");p.id="egg-pop";p.setAttribute("role","dialog");p.setAttribute("aria-modal","true");p.setAttribute("aria-label",EGGX_NAME[k]);
  const close=()=>{p.remove();document.removeEventListener("keydown",esc);const v=document.querySelector(".egx-vault");if(v)v.replaceWith(eggxVault());},esc=e=>{if(e.key==="Escape")close();};
  const x=el("button","btn btn-accent","تم");x.type="button";x.onclick=close;const r=el("div","egg-acts");r.append(x);
  const from=(EGGX_ALL.find(e=>e[0]===k)||[])[2];c.append(el("span","kick","تحديات المفاجآت · من مفاجأة "+from));p.append(c);document.body.append(p);
  const bx=eggxBox(k);c.append(bx,r);bx.egxStart();p.onclick=e=>{if(e.target===p)close();};document.addEventListener("keydown",esc);x.focus({preventScroll:true});}
/* بطاقة القبو: الكوكبة كبيرة، وتحت كل نجمة تحديها */
function eggxVault(){const c=el("div","lab-card egx-vault"),f=eggxGet(),top=el("div","egx-vtop");c.append(el("h2",null,"تحديات المفاجآت"));
  top.innerHTML=eggxStars(true);top.append(el("p",null,eggxCount()));
  const ul=el("div","egx-vlist");EGGX_ALL.forEach(([k,n,from])=>{const b=el("button","egx-vi"+(f.has(k)?" done":""));b.type="button";
    b.append(el("i",null,f.has(k)?"✓":""),el("b",null,n),el("small",null,"من مفاجأة "+from));b.onclick=()=>eggxOpen(k);ul.append(b);});
  c.append(el("p","muted","في بطاقة كل مفاجأة تحدٍّ صغير عن معلومتها. حلّها كلها لتضيء الكوكبة."),top,ul);return c;}

/* ---------- sky tools ---------- */"""
CSS_OLD=".lab-cta{display:grid;"
CSS_NEW=r"""/* 2.18: تحديات المفاجآت. البطاقة داكنة في الوضعين، فالألوان ثابتة: ذهب النجوم للتمييز، ونعناع الشفق للصواب، والمرجاني للخطأ */
.egx{position:relative;margin-top:6px;border:1px solid rgba(255,215,150,.22);border-radius:16px;padding:14px;background:linear-gradient(180deg,rgba(255,255,255,.055),rgba(255,255,255,.015));box-shadow:inset 0 1px 0 rgba(255,255,255,.06),0 10px 30px rgba(0,0,0,.25);display:flex;flex-direction:column;gap:12px;min-width:0}
.egx::before{content:"";position:absolute;inset-inline:22px;top:-1px;height:1px;background:linear-gradient(90deg,transparent,#ffd796,transparent)}
.egx-h{display:flex;flex-direction:column;gap:2px}
.egx-kick{font-size:.78rem;color:#ffd796;font-weight:600}
.egx-h b{font-family:var(--f-display);font-size:1.15rem;color:#fff;line-height:1.5}
.egx-go{position:relative;overflow:hidden;appearance:none;border:1px solid rgba(255,215,150,.6);border-radius:12px;min-height:48px;padding:10px 16px;font:inherit;font-weight:700;font-size:1rem;color:#1c1236;background:linear-gradient(135deg,#ffe8b8,#ffd796 45%,#ffb98a);cursor:pointer;box-shadow:0 6px 20px rgba(255,200,120,.25);transition:transform .15s,box-shadow .2s}
.egx-go:hover{box-shadow:0 8px 26px rgba(255,200,120,.4)}
.egx-go:active{transform:scale(.98)}
.egx-go::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.6) 50%,transparent 70%);transform:translateX(-120%);pointer-events:none}
.egx-body{display:flex;flex-direction:column;gap:12px;min-width:0}
.egg-card .egx-body>p{line-height:1.85;color:#e6e0fa}
.egx-cv{display:block;width:100%;border-radius:12px;border:1px solid rgba(255,255,255,.12);box-shadow:0 10px 26px rgba(0,0,0,.35);background:#07061a;touch-action:manipulation}
.egx-q{display:flex;flex-direction:column;gap:8px}
.egg-card .egx-ask{font-weight:600;color:#fff;line-height:1.8}
.egx-opts{display:grid;gap:8px}
.egx-opt{appearance:none;text-align:start;min-height:46px;padding:10px 14px;border-radius:12px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.05);color:#efeaff;font:inherit;line-height:1.6;cursor:pointer;transition:background .2s,border-color .2s,transform .15s,box-shadow .25s,opacity .2s}
.egx-opt:hover:not(:disabled){background:rgba(255,255,255,.09);border-color:rgba(255,215,150,.5)}
.egx-opt:active:not(:disabled){transform:scale(.98)}
.egx-opt:disabled{cursor:default}
.egx-opt:disabled:not(.hit):not(.miss){opacity:.5}
.egx-opt.hit{border-color:#7dffb0;background:rgba(125,255,176,.13);color:#dcffea;box-shadow:0 0 0 3px rgba(125,255,176,.14),0 0 22px rgba(125,255,176,.22)}
.egx-opt.miss{border-color:rgba(255,138,148,.6);background:rgba(255,138,148,.08);color:#ffc6cc}
.egg-card .egx-say{min-height:1.7em;font-size:.92rem;color:#cfc8ea;line-height:1.75}
.egg-card .egx-say.hit{color:#7dffb0}
.egg-card .egx-say.miss{color:#ff9fa8}
.egx-win{position:relative;border-radius:14px;padding:14px;padding-inline-start:16px;background:linear-gradient(135deg,rgba(255,215,150,.15),rgba(125,255,176,.06));border:1px solid rgba(255,215,150,.35);border-inline-start:3px solid #ffd796;display:flex;flex-direction:column;gap:8px;margin-top:6px}
.egx-seal{position:absolute;inset-inline-end:12px;top:-13px;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:#7dffb0;color:#0b2a19;font-weight:800;box-shadow:0 0 0 4px rgba(125,255,176,.18),0 0 18px rgba(125,255,176,.5)}
.egg-card .egx-win p{color:#f6f1ff}
.egg-card .egx-src{font-size:.82rem}
.egg-card .egx-src a{color:#ffd796}
.egx-state{display:flex;align-items:center;gap:10px;flex-wrap:wrap;font-size:.86rem;color:#cfc8ea;padding-top:10px;border-top:1px dashed rgba(255,255,255,.12)}
.egx-state.hit span{color:#ffd796;font-weight:600}
.egx-stars{flex:none;overflow:visible}
.egx .wow-again{margin-top:2px}
.egx-board{border-radius:12px;padding:10px;border:1px solid rgba(125,255,176,.25);background:repeating-linear-gradient(0deg,rgba(125,255,176,.045) 0 1px,transparent 1px 16px),repeating-linear-gradient(90deg,rgba(125,255,176,.045) 0 1px,transparent 1px 16px),linear-gradient(160deg,#0f2a22,#07140e);box-shadow:inset 0 0 30px rgba(0,0,0,.5)}
.egx-bl{display:block;font-size:.74rem;font-weight:600;color:rgba(125,255,176,.8);margin-bottom:8px}
.egx-mem{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px}
.egx-cell{appearance:none;min-height:44px;border-radius:8px;border:1px solid rgba(125,255,176,.18);background:rgba(125,255,176,.06);color:rgba(190,255,215,.45);font-family:var(--f-mono);font-size:.72rem;padding:0;cursor:default;transition:background .25s,border-color .25s,box-shadow .25s}
.egx-cell:disabled{opacity:1}
.egx-cell.free{background:rgba(0,0,0,.25);border-style:dashed;border-color:rgba(125,255,176,.45);cursor:pointer}
.egx-mem.picking .egx-cell.free{border-color:#7dffb0;background:rgba(125,255,176,.1)}
.egx-cell.bad{background:repeating-linear-gradient(135deg,rgba(255,138,148,.24) 0 5px,rgba(255,138,148,.07) 5px 10px);border-color:rgba(255,138,148,.6)}
.egx-cell.piece{font-family:var(--f-display);font-size:1.1rem;font-weight:700;color:#fff;cursor:pointer}
.egx-cell.sel{outline:2px solid #ffd796;outline-offset:2px;box-shadow:0 0 16px rgba(255,215,150,.55)}
.egx-cell.moved{background:rgba(125,255,176,.2);border:1px solid #7dffb0;color:#eafff2;box-shadow:0 0 12px rgba(125,255,176,.35)}
.egx-legend{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.8rem;color:#bdb6d8}
.egx-legend span{display:inline-flex;align-items:center;gap:6px}
.egx-legend i{width:14px;height:14px;border-radius:4px;display:inline-block;border:1px solid rgba(125,255,176,.3)}
.egx-legend i.used{background:rgba(125,255,176,.12)}
.egx-legend i.free{border-style:dashed;border-color:rgba(125,255,176,.6)}
.egx-legend i.bad{background:repeating-linear-gradient(135deg,rgba(255,138,148,.5) 0 3px,rgba(255,138,148,.15) 3px 6px);border-color:rgba(255,138,148,.7)}
.egx-wide{width:100%;justify-content:center;min-height:48px;font:inherit;font-weight:700;cursor:pointer}
.egx-trip{display:flex;align-items:center;gap:10px;padding:10px 4px 2px}
.egx-end{flex:none;width:22px;height:22px;border-radius:50%}
.egx-end.earth{background:radial-gradient(circle at 35% 35%,#9ad6ff,#2a6fd1 60%,#123a7a);box-shadow:0 0 12px rgba(143,178,255,.6)}
.egx-end.craft{width:26px;height:14px;border-radius:50% 50% 3px 3px;background:linear-gradient(#f0f2f7,#9aa3b8);transition:box-shadow .4s}
.egx-trip.ok .egx-end.craft{box-shadow:0 0 16px #7dffb0}
.egx-bar{position:relative;flex:1;height:2px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.35) 0 4px,transparent 4px 8px)}
.egx-bar i{position:absolute;top:50%;inset-inline-start:0;width:10px;height:10px;margin-top:-5px;border-radius:50%;background:#ffd796;box-shadow:0 0 12px #ffd796;opacity:0}
.egx-bar i.go{animation:egx-go linear both}
.egx-bar i.back{animation:egx-go linear reverse both;background:#7dffb0;box-shadow:0 0 12px #7dffb0}
.egx-tabs{display:flex;padding:4px;gap:4px;border-radius:999px;background:rgba(0,0,0,.3);border:1px solid rgba(255,255,255,.1)}
.egx-tab{flex:1;appearance:none;border:0;border-radius:999px;min-height:44px;font:inherit;font-weight:600;color:#cfc8ea;background:transparent;cursor:pointer;transition:background .25s,color .25s,box-shadow .25s}
.egx-tab.on{background:linear-gradient(135deg,#ffe8b8,#ffd796);color:#1c1236;box-shadow:0 4px 14px rgba(255,215,150,.3)}
.egx-rng{width:100%;height:44px;margin:0;accent-color:#ffd796;cursor:pointer;touch-action:pan-y}
.egg-card .egx-rl{font-size:.9rem;color:#efeaff;font-variant-numeric:tabular-nums}
.egx-meter{position:relative;height:10px;margin-top:22px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.1)}
.egx-meter i{position:absolute;top:0;bottom:0;left:0;width:0;border-radius:999px;background:linear-gradient(90deg,#ff8a94,#ffd796);transition:width .25s,box-shadow .3s}
.egx-meter.up i{background:linear-gradient(90deg,#ffd796,#7dffb0);box-shadow:0 0 12px rgba(125,255,176,.5)}
.egx-meter b{position:absolute;left:50%;top:-22px;transform:translateX(-50%);font-family:var(--f-mono);font-size:.7rem;font-weight:600;color:#fff}
.egx-meter b::after{content:"";position:absolute;left:50%;top:18px;width:2px;height:18px;margin-left:-1px;background:rgba(255,255,255,.85);border-radius:2px}
.egx-acts{display:flex;gap:8px;flex-wrap:wrap}
.egx-acts .btn{flex:1 1 0;min-width:0;min-height:48px;padding-inline:12px;justify-content:center;font:inherit;font-weight:700;cursor:pointer;white-space:nowrap}
.egx-acts .egx-hold{flex-grow:1.8}
.egx-hold{touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;transition:box-shadow .2s,transform .15s}
.egx-hold.on{box-shadow:0 0 0 4px rgba(255,180,90,.25),0 0 26px rgba(255,160,80,.6);transform:scale(.98)}
.egx-vault{gap:14px}
.egx-vtop{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.egx-vtop p{margin:0;color:#ffd796;font-weight:600}
.egx-vlist{display:grid;grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:8px}
.egx-vi{appearance:none;text-align:start;display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:10px;align-items:center;padding:12px;border-radius:14px;border:1px solid var(--sky-line);background:rgba(255,255,255,.04);color:var(--sky-fg);font:inherit;cursor:pointer;min-height:64px;transition:background .2s,border-color .2s,transform .15s}
.egx-vi:hover{background:rgba(255,255,255,.08);border-color:rgba(255,215,150,.45)}
.egx-vi:active{transform:scale(.98)}
.egx-vi i{grid-row:span 2;width:28px;height:28px;border-radius:50%;border:1px dashed rgba(255,215,150,.5);display:grid;place-items:center;font-style:normal;color:#2a1a08;font-weight:800}
.egx-vi.done i{background:#ffd796;border:0;box-shadow:0 0 14px rgba(255,215,150,.5)}
.egx-vi b{font-family:var(--f-display);font-size:.95rem;line-height:1.5}
.egx-vi small{color:var(--sky-muted);font-size:.78rem}
.egx button:focus-visible,.egx-vi:focus-visible,.egx-rng:focus-visible{outline:2px solid #ffd796;outline-offset:2px}
@media (prefers-reduced-motion:no-preference){
.egx-go::after{animation:egx-shim 3.4s ease-in-out 1s infinite}
.egx-body{animation:egx-rise .45s both}
.egx-q{animation:egx-rise .4s both}
.egx-opt.miss{animation:egx-shake .35s}
.egx-win{animation:egx-stamp .55s cubic-bezier(.2,1.4,.4,1) both}
.egx-seal{animation:egx-pop .5s .25s both}
.egx-mem.picking .egx-cell.free{animation:egx-blink 1.1s infinite}
.egx-cell.moved{animation:egx-pop .35s both}
.egx-cell.linked{animation:egx-link .8s var(--d,0s) both}
.egx-state.pop svg{animation:egx-glow 1.4s}
}
@keyframes egx-rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes egx-shake{0%,100%{transform:none}25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
@keyframes egx-stamp{0%{opacity:0;transform:scale(.92)}100%{opacity:1;transform:none}}
@keyframes egx-pop{0%{transform:scale(.5);opacity:0}100%{transform:none;opacity:1}}
@keyframes egx-blink{50%{background:rgba(125,255,176,.22)}}
@keyframes egx-link{50%{box-shadow:0 0 22px #ffd796;border-color:#ffd796}}
@keyframes egx-glow{0%{filter:none}40%{filter:drop-shadow(0 0 8px #ffd796)}100%{filter:none}}
@keyframes egx-shim{0%{transform:translateX(-120%)}40%,100%{transform:translateX(120%)}}
@keyframes egx-go{from{inset-inline-start:0;opacity:1}to{inset-inline-start:calc(100% - 10px);opacity:1}}
.lab-cta{display:grid;"""
edit('src/ai-horizon.html',[
 (JS_OLD,JS_NEW),(CSS_OLD,CSS_NEW),
 ("if(o.extra)c.append(o.extra);","if(o.extra)c.append(o.extra);\n  if(!o.sec&&EGGX[k])c.append(eggxBox(k)); /* 2.18 */"),
 ('{const c=card("أسرار أعمق")','body.append(eggxVault()); /* 2.18 */\n  {const c=card("أسرار أعمق")'),
 ("الإصدار 2.17 · آخر تحديث 16 ديسمبر 2026","الإصدار 2.18 · آخر تحديث 16 ديسمبر 2026"),
 (' {v:"2.17",date:"2026-12-16",title:"مهمة المدرّب",items:[',CL_NEW+' {v:"2.17",date:"2026-12-16",title:"مهمة المدرّب",items:['),
])
