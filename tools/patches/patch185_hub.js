/* ===== 3.11 «الصالة الكبرى»: الصالة بعد ترقيتها، بطلب خالد (20 ديسمبر 2026): «ناخد افكار اكثر من ذاك الموقع ... ابي شي ثقيل شي اسطوري»
   أخذنا من صالة ألعاب مختبر العلوم العربي الأفكار وحدها: ملف لاعب فيه رتبته ونجومه ووقت لعبه، وتصنيف الألعاب بنوعها وصعوبتها، وعلامة «جديدة»
   لما لم يُلعب بعد، ونقل التقدم إلى جهاز آخر بكود. وأربع ألعاب جديدة كلها فلك: «رمية الكواكب» و«ارسم الكوكبة» و«عجلة الفصول» و«حارس الأرض». */
const GM_GAMES=[
 {k:"guard",t:"حارس الأرض",type:"speed",lvl:"متوسطة",nw:1,d:"كويكبات تتجه نحو الأرض، وعندك مركبات قليلة تدفعها بها عن طريقها، كما فعلت مركبة DART. اكتشف الخطر مبكرًا، فالدفعة المبكرة تكفي والمتأخرة لا تكفي.",
  st:()=>[GM.guard.best>=8?3:GM.guard.best>=5?2:GM.guard.best>=3?1:0,3],info:()=>"أبعد موجة: <b>"+GM.guard.best+"</b> من 8"},
 {k:"throw",t:"رمية الكواكب",type:"phys",lvl:"سهلة",nw:1,d:"ارمِ الكرة على الأرض والقمر والمريخ وعطارد وبلوتو. الرمية نفسها تطير أبعد كلما ضعفت الجاذبية، وكل جاذبية هنا من جدول ناسا.",
  st:()=>[gmSum(GM.throw.stars),24],info:()=>"المراحل: <b>"+GM.throw.stars.filter(Boolean).length+"</b> من 8"},
 {k:"sky",t:"ارسم الكوكبة",type:"sky",lvl:"سهلة",nw:1,d:"انظر إلى الكوكبة لحظة، ثم ارسمها من الذاكرة نجمًا نجمًا. مواقع النجوم حقيقية من فهرس الاتحاد الفلكي الدولي، ومعها أسماؤها العربية.",
  st:()=>[gmSum(GM.sky.stars),18],info:()=>"الكوكبات: <b>"+GM.sky.stars.filter(Boolean).length+"</b> من 6"},
 {k:"seasons",t:"عجلة الفصول",type:"sky",lvl:"متوسطة",nw:1,d:"حرّك الأرض حول الشمس، وشاهد نهار الرياض يطول ويقصر وليل القطب يمتد شهورًا. ست مهام تكشف السبب الحقيقي للفصول.",
  st:()=>[gmSum(GM.seasons.stars),18],info:()=>"المهام: <b>"+GM.seasons.stars.filter(Boolean).length+"</b> من 6"},
 {k:"catch",t:"صيد السماء",type:"speed",lvl:"سهلة",d:"أجرام تطير أمامك، وعليك اصطياد فئة واحدة: الكواكب الصخرية، أو الأقمار، أو العمالقة، أو الكواكب القزمة. أسرع، ولا تخطئ.",
  st:()=>[gmSum(GM.catch.stars),12],info:()=>"أعلى نتيجة: <b>"+gmNum(GM.catch.best,0)+"</b>"},
 {k:"scale",t:"ميزان الكون",type:"know",lvl:"متوسطة",d:"جرمان في كفتي الميزان: أيهما أكبر؟ أبعد؟ أسخن؟ يومه أطول؟ كل الأرقام من جدول ناسا للكواكب، وبعضها سيفاجئك.",
  st:()=>[GM.scale.best>=25?3:GM.scale.best>=15?2:GM.scale.best>=8?1:0,3],info:()=>"أطول سلسلة: <b>"+GM.scale.best+"</b>"},
 {k:"sling",t:"مقلاع الجاذبية",type:"phys",lvl:"متقدمة",d:"اسحب المسبار وأطلقه، ودع جاذبية الكواكب تلف به إلى البوابة. ست مراحل، منها الحيلة التي أوصلت فوييجر إلى أطراف المجموعة الشمسية.",
  st:()=>[gmSum(GM.sling.stars),18],info:()=>"المراحل: <b>"+GM.sling.stars.filter(Boolean).length+"</b> من 6"}];
const GM_TYPES={all:"الكل",speed:"سرعة ورد فعل",phys:"فيزياء ومهارة",sky:"سماء ونجوم",know:"معرفة وحدس"};
const gmSum=a=>a.reduce((s,v)=>s+v,0);
function gmFmtTime(s){s=Math.round(s||0);if(s<60)return s+" ث";const m=Math.round(s/60);if(m<60)return m+" د";const h=Math.floor(m/60);return h+" س"+(m%60?" "+(m%60)+" د":"");}

/* ---------- نقل التقدم: كود نصي فيه كل ما في ufuq-gm، والاستيراد يدمج ولا يمسح (يأخذ الأفضل من الاثنين) ---------- */
function gmCode(){return "AFQ1-"+btoa(unescape(encodeURIComponent(JSON.stringify(GM))));}
function gmMergeArr(a,b){const n=Math.max((a||[]).length,(b||[]).length),o=[];for(let i=0;i<n;i++)o.push(Math.max(+(a||[])[i]||0,+(b||[])[i]||0));return o;}
function gmMerge(A,B){const o=JSON.parse(JSON.stringify(A));
  for(const g of ["catch","sling","throw","sky","seasons"])if(B[g]&&B[g].stars){o[g]=o[g]||{};o[g].stars=gmMergeArr(o[g].stars,B[g].stars);}
  o.catch.best=Math.max(o.catch.best||0,(B.catch&&+B.catch.best)||0);o.scale.best=Math.max(o.scale.best||0,(B.scale&&+B.scale.best)||0);
  o.guard.best=Math.max(o.guard.best||0,(B.guard&&+B.guard.best)||0);o.guard.score=Math.max(o.guard.score||0,(B.guard&&+B.guard.score)||0);
  if(B.sky&&B.sky.t)o.sky.t=(o.sky.t||[]).map((v,i)=>{const w=+B.sky.t[i]||0;return v&&w?Math.min(v,w):v||w;});
  for(const [k,v] of Object.entries(B.badges||{}))if(GM_BADGES[k])o.badges[k]=o.badges[k]?Math.min(o.badges[k],+v||o.badges[k]):(+v||Date.now());
  for(const [d,v] of Object.entries(B.daily||{}))if(/^\d{4}-\d\d-\d\d$/.test(d)&&v&&!o.daily[d])o.daily[d]=v;
  for(const [k,v] of Object.entries(B.seen||{}))if(v)o.seen[k]=1;
  o.plays=Math.max(o.plays||0,+B.plays||0);o.time=Math.max(o.time||0,+B.time||0);o.dstreak=Math.max(o.dstreak||0,+B.dstreak||0);return o;}
function gmImport(txt){const m=String(txt||"").trim().match(/AFQ1-([A-Za-z0-9+/=]+)/);if(!m)return null;
  try{const B=JSON.parse(decodeURIComponent(escape(atob(m[1]))));if(!B||typeof B!=="object"||!B.badges)return null;return B;}catch(_){return null;}}

/* ================= واجهة الصالة ================= */
function renderGames(sub){
  setNav("");GM=gmLoad();gmNight();
  const rk=gmRank(),pct=rk.next?Math.round((rk.s-rk.from)/(rk.next[0]-rk.from)*100):100,today=gmDay(),dd=GM.daily[today];
  const nB=Object.keys(GM_BADGES).length,gotB=Object.keys(GM.badges).filter(k=>GM_BADGES[k]).length,tried=GM_GAMES.filter(g=>GM.seen[g.k]).length;
  const ring=2*Math.PI*44,emb=`<svg viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="gme-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c4abff"/><stop offset=".5" stop-color="#ff9ad6"/><stop offset="1" stop-color="#ffd796"/></linearGradient></defs>
    <circle cx="50" cy="50" r="44" fill="none" stroke="rgba(196,171,255,.18)" stroke-width="6"/><circle class="gm-emb-arc" cx="50" cy="50" r="44" fill="none" stroke="url(#gme-g)" stroke-width="6" stroke-linecap="round" stroke-dasharray="${ring}" stroke-dashoffset="${ring*(1-pct/100)}" transform="rotate(-90 50 50)"/>
    <circle cx="50" cy="50" r="33" fill="#160f3a" stroke="rgba(255,215,150,.35)"/>
    <text x="50" y="47" text-anchor="middle" font-size="22" font-weight="800" fill="#ffd796" font-family="Cairo,sans-serif">${rk.i+1}</text><text x="50" y="64" text-anchor="middle" font-size="9" fill="#c4abff" font-family="Cairo,sans-serif">الرتبة</text></svg>`;
  view.innerHTML=`
  <section class="gm-hero" aria-labelledby="gm-h1">
    <canvas class="gm-sky" aria-hidden="true"></canvas>
    <div class="wrap narrow gm-hin">
      <div class="crumb"><a href="#home">الرئيسية</a></div>
      <span class="gm-kick">سبع ألعاب · ${nB} وسامًا · أسرار مخفية</span>
      <h1 id="gm-h1"><span>صالة ألعاب</span> <b>أفق</b></h1>
      <p class="gm-lede">العب بالكواكب والنجوم والجاذبية نفسها. كل رقم هنا من مصدره الأصلي، وكل لعبة تعلّمك شيئًا حقيقيًا، و«اسأل أفق» معك إذا احتجت تلميحًا.</p>
      <div class="gm-cons" role="group" aria-label="ملفك في الصالة">
        <div class="gm-cons-top"><div class="gm-emb">${emb}</div>
          <div class="gm-who"><small>رتبتك</small><strong>${rk.name}</strong><small class="gm-rk-nx">${rk.next?"باقي "+(rk.next[0]-rk.s)+" "+(rk.next[0]-rk.s===1?"نجمة":rk.next[0]-rk.s<=10?"نجوم":"نجمة")+" على رتبة «"+rk.next[1]+"»":"وصلت أعلى رتبة في الصالة. أنت أسطورة أفق."}</small></div></div>
        <dl class="gm-stats">
          <div><dt>النجوم</dt><dd><b>${rk.s}</b><small>/${GM_MAXST}</small></dd></div>
          <div><dt>الألعاب</dt><dd><b>${tried}</b><small>/${GM_GAMES.length}</small></dd></div>
          <div><dt>الأوسمة</dt><dd><b>${gotB}</b><small>/${nB}</small></dd></div>
          <div><dt>وقت اللعب</dt><dd><b>${gmFmtTime(GM.time)}</b></dd></div>
        </dl>
      </div>
      <button class="gm-snd" type="button" id="gm-snd" aria-pressed="${GM.snd}">${gmSndIcon(GM.snd)} الصوت ${GM.snd?"شغّال":"مطفأ"}</button>
    </div>
  </section>

  <section class="sec gm-sec"><div class="wrap narrow">
    <a class="gm-feat" href="#games-guard">
      <div class="gm-feat-art" aria-hidden="true">${gmCardArt2("guard",1)}</div>
      <div class="gm-feat-tx"><span class="gm-kick">جديد في الصالة</span><h2>حارس الأرض</h2><p>تتبّع الكويكبات، واعرف أيها في طريقنا، وادفعه قبل فوات الأوان.</p><span class="gm-play">العب الآن ←</span></div>
    </a>
  </div></section>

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
    <div class="gm-flt" role="group" aria-label="نوع اللعبة" id="gm-flt"></div>
    <div class="gm-cards" id="gm-cards"></div>
  </div></section>

  <section class="sec gm-sec"><div class="wrap narrow">
    <h2 class="gm-h2">الأوسمة</h2>
    <p class="muted">${gotB} من ${nB}. ستة منها سرية، لن تعرف شرطها حتى تجدها.</p>
    <ul class="gm-badges" id="gm-badges"></ul>
  </div></section>

  <section class="sec gm-sec"><div class="wrap narrow">
    <div class="gm-move">
      <h2 class="gm-h2">انقل تقدمك</h2>
      <p class="muted">نتائجك محفوظة في هذا المتصفح فقط. انسخ كودك والصقه في جهاز ثانٍ، فنجمع لك الأفضل من الجهازين ولا نمسح شيئًا.</p>
      <div class="gm-btns gm-mv-b"><button class="btn btn-accent" type="button" id="gm-cp">انسخ كود تقدمي</button><button class="btn" type="button" id="gm-ps" aria-expanded="false" aria-controls="gm-in">عندي كود</button></div>
      <div class="gm-mv-in" id="gm-in" hidden><label for="gm-code">الصق الكود هنا</label><textarea id="gm-code" rows="3" dir="ltr" spellcheck="false" autocomplete="off"></textarea><button class="btn btn-accent" type="button" id="gm-ap">اجمع التقدم</button><p class="gm-mv-msg" role="status"></p></div>
    </div>
  </div></section>

  <section class="sec gm-sec"><div class="wrap narrow">
    <h2 class="gm-h2">تعلّم من اللعب</h2>
    <div class="schips" id="gm-ask"></div>
    <h3 class="sl-srch">المصادر</h3>
    <ul class="sl-src" id="gm-src"></ul>
    <p class="sl-fine">نتائجك وأوسمتك محفوظة في متصفحك فقط، ولا تُرسل إلى أي مكان. في «مقلاع الجاذبية» قوة الجاذبية مكبّرة لتناسب الشاشة، وفي «رمية الكواكب» تجاهلنا مقاومة الهواء، وفي «حارس الأرض» مسارات الكويكبات مبسطة بخطوط مستقيمة. أما مواقع النجوم والجاذبية وطول النهار فحقيقية.</p>
  </div></section>`;
  const sky=gmSky(view.querySelector(".gm-sky"));
  labOff=()=>{sky();gmClose();};
  $("#gm-snd").onclick=ev=>{GM.snd=!GM.snd;gmSave();const b=ev.currentTarget;b.setAttribute("aria-pressed",GM.snd);b.innerHTML=`${gmSndIcon(GM.snd)} الصوت ${GM.snd?"شغّال":"مطفأ"}`;if(GM.snd)gmSfx("ok",2);};
  /* تحدي اليوم */
  const act=$("#gm-dl-act");
  if(dd&&dd.done){const ps=el("p","gm-dl-res");ps.innerHTML=`نتيجتك اليوم: <b>${dd.score} من 10</b> <span class="gm-sq" aria-hidden="true">${dd.res.map(r=>r?"🟪":"⬛").join("")}</span>`;
    const sh=el("button","btn btn-accent","شارك نتيجتك");sh.type="button";sh.onclick=()=>gmShareDaily(dd,today);
    const nx=el("small","gm-dl-nx");act.append(ps,sh,nx);
    const tick=()=>{const ms=new Date(gmDay(1)+"T00:00:00+03:00")-Date.now();if(ms<=0){route();return;}const h=Math.floor(ms/36e5),m=Math.floor(ms%36e5/6e4);nx.textContent="التحدي القادم بعد "+h+" ساعة و"+m+" دقيقة";};
    tick();const iv=setInterval(tick,30000);const p=labOff;labOff=()=>{clearInterval(iv);p();};
    if(GM.dstreak>1){const s=el("small","gm-dl-nx","سلسلة أيامك: "+GM.dstreak+" أيام متتالية");act.append(s);}}
  else{const b=el("a","btn btn-accent","ابدأ تحدي اليوم");b.href="#games-daily";act.append(b);}
  /* البطاقات والتصنيف */
  const cards=$("#gm-cards"),flt=$("#gm-flt");let cur=store.get("ufuq-gm-f","all");if(!GM_TYPES[cur])cur="all";
  function drawCards(){cards.innerHTML="";GM_GAMES.filter(g=>cur==="all"||g.type===cur).forEach(g=>{const [s,mx]=g.st(),fresh=!GM.seen[g.k],a=el("a","gm-card gm-c-"+g.k);a.href="#games-"+g.k;
      a.innerHTML=`<div class="gm-cart" aria-hidden="true">${gmCardArt2(g.k)||gmCardArt(g.k)}${fresh?`<span class="gm-ribbon">${g.nw?"جديدة":"لم تلعبها بعد"}</span>`:""}</div>
        <div class="gm-ctx"><div class="gm-tags"><span class="gm-chip">${GM_TYPES[g.type]}</span><span class="gm-lvtag gm-lv-${g.lvl==="سهلة"?1:g.lvl==="متوسطة"?2:3}"><i aria-hidden="true"></i>${g.lvl}</span></div><h3>${g.t}</h3><p>${g.d}</p>
          <div class="gm-cst"><span class="gm-stars" aria-label="${s} من ${mx} ${mx<=10?"نجوم":"نجمة"}">${gmStarRow(s,mx)}</span><span>${g.info()}</span></div>
          <span class="gm-play">${fresh?"جرّبها":"العب"} ←</span></div>`;cards.append(a);});}
  Object.entries(GM_TYPES).forEach(([k,t])=>{const b=el("button","gm-fb",t);b.type="button";b.setAttribute("aria-pressed",k===cur);
    b.onclick=()=>{cur=k;store.set("ufuq-gm-f",k);flt.querySelectorAll(".gm-fb").forEach(x=>x.setAttribute("aria-pressed",x===b));drawCards();};flt.append(b);});
  drawCards();
  /* الأوسمة */
  const ul=$("#gm-badges");Object.entries(GM_BADGES).forEach(([k,B])=>{const got=!!GM.badges[k],li=el("li","gm-bdg"+(got?" got":"")+(B[2]?" secret":""));
    li.innerHTML=`<i class="gm-mdl${B[2]?" sec":""}" aria-hidden="true"><b>${got||!B[2]?B[3]:"?"}</b></i>`;
    const t=el("div");t.append(el("strong",null,got||!B[2]?B[0]:"وسام سري"),el("small",null,got?(B[2]?B[1].replace(/^سر: /,""):B[1]):B[2]?"شرطه مخفي. استكشف الألعاب.":B[1]));
    li.append(t);if(!got)li.setAttribute("aria-label",(B[2]?"وسام سري لم تجده بعد":B[0]+": لم تنله بعد"));ul.append(li);});
  /* نقل التقدم */
  $("#gm-cp").onclick=async ev=>{const c=gmCode(),b=ev.currentTarget;try{await navigator.clipboard.writeText(c);b.textContent="نسخنا الكود";toast("نسخنا كود تقدمك. الصقه في الجهاز الثاني.");}
    catch(_){const box=$("#gm-in");box.hidden=false;$("#gm-ps").setAttribute("aria-expanded","true");const ta=$("#gm-code");ta.value=c;ta.focus();ta.select();toast("انسخ الكود من المربع.");}};
  $("#gm-ps").onclick=ev=>{const box=$("#gm-in"),o=box.hidden;box.hidden=!o;ev.currentTarget.setAttribute("aria-expanded",o);if(o)$("#gm-code").focus();};
  $("#gm-ap").onclick=()=>{const B=gmImport($("#gm-code").value),msg=$("#gm-in .gm-mv-msg");
    if(!B){msg.textContent="هذا ليس كود تقدم من صالة أفق. تأكد أنك نسخته كاملًا.";return;}
    const before=gmRank().s;GM=gmMerge(gmLoad(),B);gmSave();const after=gmRank().s;
    msg.textContent=after>before?"تم! زادت نجومك من "+before+" إلى "+after+".":"تم الجمع. تقدمك هنا كان أفضل أو مساويًا، فلم يتغير شيء.";gmSfx("badge");setTimeout(()=>{if(location.hash==="#games")renderGames("");},1400);};
  const ak=$("#gm-ask");["K66","K350","K346","K9","K347","K348","K339","K345"].forEach(id=>{const e=KB_BY_ID[id];if(!e)return;const c=el("button","schip",e.t);c.type="button";c.onclick=()=>openDrawer(e.t);ak.append(c);});
  const sl=$("#gm-src");Object.values(GMSRC).forEach(([u,n])=>{const li=el("li"),a=el("a",null,n);a.href=u;a.target="_blank";a.rel="noopener noreferrer";li.append(a);sl.append(li);});
  if(sub)gmOpen(sub);
}
const gmSndIcon=on=>`<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.5h3.5L12 5v14l-4.5-4.5H4z" fill="currentColor" stroke="none"/>${on?'<path d="M15.5 8.5a5 5 0 0 1 0 7M18.3 5.8a9 9 0 0 1 0 12.4"/>':'<path d="M16 9.5l5 5M21 9.5l-5 5"/>'}</svg>`;

/* رسوم البطاقات الجديدة (SVG، تتحرك قليلًا إلا مع «تقليل الحركة») */
function gmCardArt2(k,big){
  if(k==="guard")return `<svg viewBox="0 0 200 120"><defs><radialGradient id="gga-e${big?"b":""}" cx=".45" cy=".35"><stop offset="0" stop-color="#9fd6ff"/><stop offset=".6" stop-color="#2f74d8"/><stop offset="1" stop-color="#0f2f74"/></radialGradient><radialGradient id="gga-a${big?"b":""}"><stop offset="0" stop-color="#d9cbb5"/><stop offset="1" stop-color="#5e5243"/></radialGradient></defs>
    <circle cx="100" cy="196" r="96" fill="url(#gga-e${big?"b":""})"/><path d="M8 118a96 96 0 0 1 184 0" fill="none" stroke="#8fd0ff" stroke-width="2.5" opacity=".55"/>
    <path class="gm-trail" d="M36 14L86 98" stroke="#ff6f91" stroke-width="2" stroke-dasharray="5 5" fill="none"/><path d="M150 10L176 60" stroke="rgba(196,171,255,.55)" stroke-width="1.6" stroke-dasharray="4 6" fill="none"/>
    <g class="gm-fly1"><path d="M30 6l9 2 4 7-3 8-9 2-7-6 1-8z" fill="url(#gga-a${big?"b":""})"/></g><g class="gm-fly3"><circle cx="148" cy="8" r="5" fill="#9a8b78"/></g>
    <path class="gm-cross" d="M98 102L60 44" stroke="#ffd796" stroke-width="2.4" stroke-linecap="round"/><circle cx="60" cy="44" r="3.5" fill="#ffd796"/></svg>`;
  if(k==="throw")return `<svg viewBox="0 0 200 120"><defs><linearGradient id="gta-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b4b2ad"/><stop offset="1" stop-color="#5d5b58"/></linearGradient><radialGradient id="gta-e"><stop offset="0" stop-color="#9fd6ff"/><stop offset="1" stop-color="#1b4aa8"/></radialGradient></defs>
    <circle cx="40" cy="28" r="12" fill="url(#gta-e)"/><path d="M0 96Q60 88 110 94T200 92V120H0z" fill="url(#gta-g)"/><ellipse cx="40" cy="104" rx="16" ry="3.6" fill="none" stroke="#ffd796" stroke-width="1.6"/><ellipse cx="40" cy="104" rx="6" ry="1.5" fill="#ffd796"/>
    <path class="gm-trail" d="M170 82Q110 -10 42 100" fill="none" stroke="#f4f1ff" stroke-width="2" stroke-dasharray="3 6" stroke-linecap="round"/>
    <g transform="translate(172 66)"><rect x="-6" y="6" width="12" height="16" rx="5" fill="#eef0f6"/><circle cx="0" cy="2" r="7" fill="#eef0f6"/><path d="M-4 0h8a3 3 0 0 1-3 4h-2a3 3 0 0 1-3-4z" fill="#e9b949"/><path d="M-5 12l-8-8" stroke="#eef0f6" stroke-width="3.5" stroke-linecap="round"/></g>
    <circle cx="106" cy="20" r="3" fill="#fff"/></svg>`;
  if(k==="sky")return `<svg viewBox="0 0 200 120"><g fill="#fff">${[[50,30,1.4],[80,24,1.1],[130,40,.9],[160,20,1.2],[30,90,1],[170,96,1.3],[100,108,.8],[20,40,.7],[185,60,.8]].map(([a,b,r])=>`<circle cx="${a}" cy="${b}" r="${r}" opacity=".7"/>`).join("")}</g>
    <g class="gm-trail" stroke="#c4abff" stroke-width="1.8" stroke-dasharray="40 4" fill="none" stroke-linecap="round"><path d="M74 40L84 76M118 38L110 74M84 76L96 74L110 74M110 74L122 96M84 76L70 100M74 40L96 30L118 38"/></g>
    <g><circle cx="74" cy="40" r="4.2" fill="#ff9a6a"/><circle cx="118" cy="38" r="3" fill="#cfe0ff"/><circle cx="96" cy="30" r="2" fill="#cfe0ff"/><circle cx="84" cy="76" r="2.6" fill="#cfe0ff"/><circle cx="96" cy="74" r="2.6" fill="#cfe0ff"/><circle cx="110" cy="74" r="2.6" fill="#cfe0ff"/><circle cx="70" cy="100" r="3" fill="#cfe0ff"/><circle cx="122" cy="96" r="4.2" fill="#cfe0ff"/></g>
    <circle class="gm-pulse" cx="74" cy="40" r="9" fill="none" stroke="#ffd796" stroke-width="1.4"/></svg>`;
  if(k==="seasons")return `<svg viewBox="0 0 200 120"><defs><radialGradient id="gsa-s"><stop offset="0" stop-color="#fffbe8"/><stop offset=".5" stop-color="#ffd866"/><stop offset="1" stop-color="#ff9d2e" stop-opacity="0"/></radialGradient><radialGradient id="gsa-e" cx=".3" cy=".35"><stop offset="0" stop-color="#9fd6ff"/><stop offset="1" stop-color="#1b4aa8"/></radialGradient></defs>
    <ellipse cx="100" cy="62" rx="78" ry="34" fill="none" stroke="rgba(196,171,255,.45)" stroke-dasharray="3 5"/><circle cx="100" cy="62" r="22" fill="url(#gsa-s)" class="gm-pulse"/>
    <g class="gm-spin" style="transform-origin:100px 62px"><g transform="translate(178 62)"><circle r="9" fill="url(#gsa-e)"/><path d="M-4-12L4 12" stroke="#ffd796" stroke-width="1.6" stroke-linecap="round"/></g></g>
    <g transform="translate(22 62)"><circle r="7" fill="url(#gsa-e)"/><path d="M-3-10L3 10" stroke="#ffd796" stroke-width="1.4" stroke-linecap="round"/></g></svg>`;
  return "";}

/* ================= شاشة اللعبة ================= */
let gmT0=0;
function gmTimeAdd(){if(gmT0){GM.time=(GM.time||0)+Math.min(1800,(Date.now()-gmT0)/1000);gmT0=0;gmSave();}}
function gmClose(){gmTimeAdd();if(gmCur){gmCur.stop();gmCur=null;}document.documentElement.classList.remove("gm-on");const o=$("#gm-ov");if(o)o.remove();}
function gmOpen(k){gmClose();const T={catch:"صيد السماء",scale:"ميزان الكون",sling:"مقلاع الجاذبية",daily:"تحدي اليوم",throw:"رمية الكواكب",sky:"ارسم الكوكبة",seasons:"عجلة الفصول",guard:"حارس الأرض"}[k];if(!T){history.replaceState(null,"","#games");return;}
  GM.plays=(GM.plays||0)+1;GM.seen[k==="daily"?"scale":k]=1;gmSave();gmCount(k);gmNight();gmT0=Date.now();
  const o=el("div","gm-ov gm-ov-"+k);o.id="gm-ov";o.setAttribute("role","dialog");o.setAttribute("aria-modal","true");o.setAttribute("aria-label",T);
  o.innerHTML=`<div class="gm-bar"><button class="gm-x" type="button" aria-label="رجوع إلى الصالة"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
    <strong class="gm-ttl">${T}</strong><div class="gm-hud" aria-live="polite"></div>
    <button class="gm-mute" type="button" aria-label="${GM.snd?"أطفئ الصوت":"شغّل الصوت"}">${gmSndIcon(GM.snd)}</button></div>
    <div class="gm-stage"></div>`;
  view.append(o);document.documentElement.classList.add("gm-on");
  o.querySelector(".gm-x").onclick=()=>{location.hash="games";};
  const mu=o.querySelector(".gm-mute");mu.onclick=()=>{GM.snd=!GM.snd;gmSave();mu.innerHTML=gmSndIcon(GM.snd);mu.setAttribute("aria-label",GM.snd?"أطفئ الصوت":"شغّل الصوت");const s=$("#gm-snd");if(s){s.setAttribute("aria-pressed",GM.snd);s.innerHTML=`${gmSndIcon(GM.snd)} الصوت ${GM.snd?"شغّال":"مطفأ"}`;}};
  o.addEventListener("keydown",ev=>{if(ev.key==="Escape"&&drawer.hidden){ev.preventDefault();location.hash="games";}});
  o.addEventListener("pointerdown",()=>gmAudio(),{once:true});
  const st=o.querySelector(".gm-stage"),hud=o.querySelector(".gm-hud");
  gmCur=k==="catch"?gmCatch(st,hud):k==="sling"?gmSling(st,hud):k==="throw"?gmThrow(st,hud):k==="sky"?gmCons(st,hud):k==="seasons"?gmSeasons(st,hud):k==="guard"?gmGuard(st,hud):gmScale(st,hud,k==="daily");
  setTimeout(()=>{const b=o.querySelector(".gm-x");if(b)b.focus({preventScroll:true});},60);}
/* لوحة اختيار المرحلة، مشتركة بين الألعاب ذات المراحل */
function gmLevels(st,list,stars,pick,title){const p=gmPanel(st,`<h2>${title||"اختر مرحلة"}</h2><div class="gm-lvls"></div>`);const g=p.querySelector(".gm-lvls");
  list.forEach((n,i)=>{const open=i===0||stars[i-1]>0||stars[i]>0,b=el("button","gm-lvl");b.type="button";b.disabled=!open;
    b.innerHTML=`<b>${i+1}</b><span></span><small>${open?"★".repeat(stars[i])+"☆".repeat(3-stars[i]):'<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'}</small>`;b.querySelector("span").textContent=n;
    b.setAttribute("aria-label","المرحلة "+(i+1)+": "+n+(open?"، "+stars[i]+" من 3 نجوم":"، مقفلة"));b.onclick=()=>pick(i);g.append(b);});
  setTimeout(()=>{const b=g.querySelector(".gm-lvl:not(:disabled)");if(b)b.focus({preventScroll:true});},60);return p;}
/* سماء نجوم مشتركة للساحات: ترجع مصفوفة نجوم ثابتة بالبذرة */
function gmStarfield(seed,W,H,dens){const R=gmRnd(seed),a=[];for(let i=0;i<Math.round(W*H/(dens||1900));i++)a.push([R()*W,R()*H,R()*1.3+.3,R()*6]);return a;}
function gmDrawStars(x,bg,t,RM,a){for(const [sx,sy,sr,ph] of bg){x.globalAlpha=(a||1)*(.22+.32*(RM?.5:(.5+.5*Math.sin(t*.0016+ph))));x.fillStyle="#fff";x.fillRect(sx,sy,sr,sr);}x.globalAlpha=1;}
function gmPill(x,txt,cx,cy,o){o=o||{};x.save();x.direction="rtl";x.textAlign="center";x.font=`${o.w||700} ${o.fs||13}px Cairo,sans-serif`;const w=x.measureText(txt).width+(o.pad||16),h=(o.fs||13)*1.7;
  x.fillStyle=o.bg||"rgba(11,8,34,.72)";x.beginPath();if(x.roundRect)x.roundRect(cx-w/2,cy-h/2,w,h,h/2);else x.rect(cx-w/2,cy-h/2,w,h);x.fill();
  if(o.line){x.strokeStyle=o.line;x.lineWidth=1;x.stroke();}x.fillStyle=o.c||"#f4f1ff";x.textBaseline="middle";x.fillText(txt,cx,cy+1);x.restore();}
