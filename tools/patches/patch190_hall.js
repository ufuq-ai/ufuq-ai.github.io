/* ===== 3.16 «قاعة التجارب الأسطورية» (21 ديسمبر 2026)، بطلب خالد: «شفت وش سوينا في الالعاب والتطور الخورافي فيها؟ سو زيها في الجداد هذول، نفس مستوى الشغل».
   التجارب الخمس نفسها بقواعدها واكتشافاتها الخمسة عشر وتقدّم الزوار المحفوظ (المفتاح ufuq-xp كما هو)، لكن بمستوى ألعاب الصالة:
   كل تجربة صارت مختبرًا يملأ الشاشة بعالم مرسوم لها، ولوحة مهمة لكل اكتشاف (توقّع، ثم جرّب، ثم ختم الاكتشاف)، وصوت، ورسوم جديدة في كل منصة،
   وملف للباحث بلقب وأوسمة، ونقل للتقدم، وبطاقة إنجاز تُشارك. والحسابات في patch187_models.js بلا تغيير، فالأرقام كما هي.
   هذا الملف: القاعة، والألقاب والأوسمة، والدفتر، وبطاقة المشاركة، ونقل التقدم. وشاشة التجربة في patch190_lab.js، والمنصات في patch190_benches.js. */
const XP_DK={elements:["K352","K353","K249"],moon:["K8","K359","K357"],stars:["K360","K354","K333"],bh:["K355","K227","K236"],scope:["K356","K356","K358"]};
const XP_RANKS=[[0,"متدرّب في المختبر"],[1,"باحث مبتدئ"],[3,"راصد فضولي"],[6,"مجرّب ماهر"],[9,"مكتشف"],[12,"عالِم أفق"],[15,"أسطورة المختبر"]];
function xpRank(){const s=xpCount();let i=0;while(i<XP_RANKS.length-1&&s>=XP_RANKS[i+1][0])i++;return {i,name:XP_RANKS[i][1],s,next:XP_RANKS[i+1]||null,from:XP_RANKS[i][0]};}
/* [الاسم، الشرط، سري؟، الرمز] */
const XP_BADGES={
  first:["أول اكتشاف","اكتشف أول اكتشاف في القاعة.",0,"✦"],
  right3:["حدس العالِم","أصب في ثلاثة توقعات متتالية.",0,"◎"],
  elements:["كيميائي الكون","أكمل «من أين جاءت ذرّاتك؟».",0,"⬡"],
  moon:["راصد الأهلّة","أكمل «أطوار القمر».",0,"☾"],
  stars:["صانع النجوم","أكمل «مختبر النجوم».",0,"✶"],
  bh:["سيّد أفق الحدث","أكمل «اصنع ثقبًا أسود».",0,"◉"],
  scope:["عين الفلكي","أكمل «التلسكوب».",0,"⌖"],
  all:["أسطورة المختبر","أكمل الاكتشافات الخمسة عشر كلها.",0,"✪"],
  map:["خريطة المصانع","سر: تصفحت مصادر العناصر الثمانية كلها.",1,"✺"],
  m87:["عملاق M87","سر: صنعت حلقة أينشتاين بثقب المجرة M87.",1,"⬤"],
  book:["صاحب الدفتر","سر: طبعت دفترك أو نسخت ملخصه.",1,"✎"]};
let xpQ=[],xpQOn=false;
function xpBadge(k){XP.b=XP.b||{};if(XP.b[k]||!XP_BADGES[k])return false;XP.b[k]=Date.now();xpSave();xpQ.push(k);if(!xpQOn)xpBadgeShow();return true;}
function xpBadgeShow(){const k=xpQ.shift();if(!k){xpQOn=false;return;}xpQOn=true;const B=XP_BADGES[k];
  const d=el("div","gm-medal-pop xp-medal-pop");d.setAttribute("role","status");d.innerHTML=`<i class="gm-mdl${B[2]?" sec":""}" aria-hidden="true"><b>${B[3]}</b></i><div><small>${B[2]?"وسام سري جديد في المختبر!":"وسام جديد في المختبر"}</small><strong></strong></div>`;
  d.querySelector("strong").textContent=B[0];document.body.append(d);try{gmSfx("badge");gmVib(30);}catch(_){}
  setTimeout(()=>{d.classList.add("out");setTimeout(()=>{d.remove();xpBadgeShow();},420);},2600);}
function xpBadgeCheck(){if(xpCount()>=1)xpBadge("first");XP_LIST.forEach(x=>{if(xpCount(x.k)===3)xpBadge(x.k);});if(xpCount()===XP_N)xpBadge("all");if((XP.rs||0)>=3)xpBadge("right3");}
function xpTimeAdd(){if(xpT0){XP.time=(XP.time||0)+Math.min(1800,(Date.now()-xpT0)/1000);xpT0=0;xpSave();}}
const xpNoun=(n,one,few,many)=>n===1?one:n===2?(few==="اكتشافات"?"اكتشافان":few):n<=10?few:many;

/* ---------- لوحات العالم: لكل تجربة سماؤها (أعلى، أسفل، ألوان السدم...) ---------- */
const XP_PAL={elements:["#0e0618","#1c0b2e","#ff9a4d","#c9a7ff","#4fe3c1","#ff6f91"],moon:["#040817","#0c1532","#ffd796","#7ea8ff","#c4abff"],
  stars:["#110612","#220a26","#ff6f5b","#ffd25a","#7ee0ff","#ff9ad6"],bh:["#030208","#0c0616","#ff9a3d","#8b5cff","#ff5f8f"],scope:["#020a14","#071a2e","#7ee0ff","#5b7cff","#ffd796"],book:["#0b0822","#1a1040","#ffd796","#c4abff","#7ee0ff"]};
const XP_ACC={elements:"#c9a7ff",moon:"#ffd796",stars:"#ff9a4d",bh:"#ffb35a",scope:"#7ee0ff"};

/* ================= واجهة القاعة ================= */
function renderExp(sub){
  setNav("tools");XP=xpLoad();XP.b=XP.b||{};
  if(sub==="book")return xpBook();
  if(sub&&!XP_BY[sub]){history.replaceState(null,"","#exp");sub="";}
  const n=xpCount(),rk=xpRank(),ring=2*Math.PI*44,pct=n/XP_N,nB=Object.keys(XP_BADGES).length,gotB=Object.keys(XP.b).filter(k=>XP_BADGES[k]).length;
  const full=XP_LIST.filter(x=>xpCount(x.k)===3).length,nxt=XP_LIST.find(x=>xpCount(x.k)<3),toN=rk.next?rk.next[0]-n:0;
  const emb=`<svg viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="xpr-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7ee0ff"/><stop offset=".5" stop-color="#c4abff"/><stop offset="1" stop-color="#ffd796"/></linearGradient></defs>
    <circle cx="50" cy="50" r="44" fill="none" stroke="rgba(126,224,255,.16)" stroke-width="6"/><circle class="xp-ring-arc" cx="50" cy="50" r="44" fill="none" stroke="url(#xpr-g)" stroke-width="6" stroke-linecap="round" stroke-dasharray="${ring}" stroke-dashoffset="${ring*(1-pct)}" transform="rotate(-90 50 50)"/>
    <circle cx="50" cy="50" r="33" fill="#0c1336" stroke="rgba(126,224,255,.35)"/>
    <text x="50" y="50" text-anchor="middle" font-size="22" font-weight="800" fill="#ffd796" font-family="Cairo,sans-serif">${n}</text><text x="50" y="65" text-anchor="middle" font-size="9" fill="#9fe6ff" font-family="Cairo,sans-serif">من ${XP_N}</text></svg>`;
  view.innerHTML=`
  <section class="xp-hero" aria-labelledby="xp-h1">
    <canvas class="xp-spec" aria-hidden="true"></canvas>
    <div class="wrap narrow xp-hin">
      <div class="crumb"><a href="#home">الرئيسية</a> / <a href="#tools">جرّب بنفسك</a></div>
      <span class="xp-kick">خمس تجارب · ${XP_N} اكتشافًا · ${nB} وسامًا · دفتر يُطبع</span>
      <h1 id="xp-h1">قاعة <b>التجارب</b></h1>
      <p class="xp-lede">هنا لا نخبرك بالجواب أولًا. توقّع، ثم جرّب بيدك، ثم اكتشف بنفسك. كل رقم في هذه التجارب من مصدره الأصلي، وكل ما تكتشفه يُختم في دفترك.</p>
      <p class="xp-spec-cap" aria-hidden="true">الشريط فوق: طيف الشمس بخطوطه الداكنة الحقيقية. كل خط بصمة عنصر في جو الشمس.</p>
      <div class="gm-cons xp-cons2" role="group" aria-label="ملفك في القاعة">
        <div class="gm-cons-top"><div class="gm-emb xp-ring">${emb}</div>
          <div class="gm-who"><small>لقبك في المختبر</small><strong>${rk.name}</strong><small class="gm-rk-nx">${rk.next?"باقي "+toN+" "+xpNoun(toN,"اكتشاف","اكتشافات","اكتشافًا")+" على لقب «"+rk.next[1]+"»":"اكتشفت كل ما في القاعة. أنت أسطورة المختبر."}</small></div></div>
        <dl class="gm-stats">
          <div><dt>الاكتشافات</dt><dd><b>${n}</b><small>/${XP_N}</small></dd></div>
          <div><dt>توقعات صائبة</dt><dd><b>${xpRight()}</b><small>/${n}</small></dd></div>
          <div><dt>الأوسمة</dt><dd><b>${gotB}</b><small>/${nB}</small></dd></div>
          <div><dt>في المختبر</dt><dd><b>${gmFmtTime(XP.time)}</b></dd></div>
        </dl>
        <a class="xp-bk-l" href="#exp-book">افتح دفترك ←</a>
      </div>
      <button class="gm-snd" type="button" id="xp-snd" aria-pressed="${GM.snd}">${gmSndIcon(GM.snd)} الصوت ${GM.snd?"شغّال":"مطفأ"}</button>
    </div>
  </section>

  ${nxt?`<section class="sec xp-sec"><div class="wrap narrow">
    <a class="gm-feat xp-feat xp-f-${nxt.k}" href="#exp-${nxt.k}">
      <div class="gm-feat-art xp-feat-art" aria-hidden="true">${xpCardArt(nxt.k)}</div>
      <div class="gm-feat-tx"><span class="gm-kick">${n?"تجربتك التالية":"ابدأ من هنا"}</span><h2>${nxt.t}</h2><p>${nxt.d}</p><span class="gm-play">${xpCount(nxt.k)?"كمّل الاكتشاف "+(xpCount(nxt.k)+1)+" من 3":"ادخل المختبر"} ←</span></div>
    </a></div></section>`:""}

  <section class="sec xp-sec"><div class="wrap narrow">
    <h2 class="xp-h2">كيف تعمل التجربة</h2>
    <ol class="xp-how">
      <li><i aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M9 9a3 3 0 1 1 4 2.8c-.7.3-1 1-1 1.7V15"/><circle cx="12" cy="19" r=".6" fill="currentColor"/></svg></i><b>توقّع</b><span>تفتح لك المهمة بسؤال، فتختار ما تظنه قبل أن ترى الجواب.</span></li>
      <li><i aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M10 3v6L4.5 18.5A2 2 0 0 0 6.2 21.5h11.6a2 2 0 0 0 1.7-3L14 9V3M8.5 3h7"/></svg></i><b>جرّب</b><span>حرّك وغيّر في المختبر حتى تصل إلى الحالة المطلوبة.</span></li>
      <li><i aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 3l2.6 5.6L20.5 9l-4.3 4 1.1 6L12 16.2 6.7 19l1.1-6-4.3-4 5.9-.4z"/></svg></i><b>اكتشف</b><span>يُختم الاكتشاف في دفترك مع التفسير، وهل أصاب توقعك.</span></li>
    </ol>
  </div></section>

  <section class="sec xp-sec"><div class="wrap narrow">
    <h2 class="xp-h2">التجارب</h2>
    <p class="muted xp-sub">${full===5?"أكملت التجارب الخمس كلها.":full?"أكملت "+full+" من 5 تجارب.":"خمس تجارب، في كل واحدة ثلاثة اكتشافات."}</p>
    <div class="xp-cards" id="xp-cards"></div>
  </div></section>

  <section class="sec xp-sec"><div class="wrap narrow">
    <h2 class="xp-h2">أوسمة المختبر</h2>
    <p class="muted">${gotB} من ${nB}. ثلاثة منها سرية، لن تعرف شرطها حتى تجدها.</p>
    <ul class="gm-badges xp-badges" id="xp-badges"></ul>
  </div></section>

  <section class="sec xp-sec"><div class="wrap narrow">
    <a class="xp-bkcta" href="#exp-book">
      <div class="xp-bk-art" aria-hidden="true">${xpBookArt()}</div>
      <div><span class="xp-kick">ورقة نتائجك</span><h2>دفتر المختبر</h2><p>كل اكتشاف تصل إليه يُختم هنا مع توقعك وقياسك وتاريخه. اطبعه أو احفظه ملف PDF، أو شارك بطاقة إنجازك.</p><span class="xp-go-b">افتح الدفتر ←</span></div>
    </a>
  </div></section>

  <section class="sec xp-sec"><div class="wrap narrow">
    <div class="gm-move">
      <h2 class="xp-h2">انقل تقدمك</h2>
      <p class="muted">اكتشافاتك وأوسمتك محفوظة في هذا المتصفح فقط. انسخ كودك والصقه في جهاز ثانٍ، فنجمع لك الأفضل من الجهازين ولا نمسح شيئًا.</p>
      <div class="gm-btns gm-mv-b"><button class="btn btn-accent" type="button" id="xp-cp">انسخ كود تقدمي</button><button class="btn" type="button" id="xp-ps" aria-expanded="false" aria-controls="xp-in">عندي كود</button></div>
      <div class="gm-mv-in" id="xp-in" hidden><label for="xp-code">الصق الكود هنا</label><textarea id="xp-code" rows="3" dir="ltr" spellcheck="false" autocomplete="off"></textarea><button class="btn btn-accent" type="button" id="xp-ap">اجمع التقدم</button><p class="gm-mv-msg" role="status"></p></div>
    </div>
  </div></section>

  <section class="sec xp-sec"><div class="wrap narrow">
    <h2 class="xp-h2">تعلّم من التجارب</h2>
    <div class="schips" id="xp-ask"></div>
    <h3 class="sl-srch">المصادر</h3>
    <ul class="sl-src" id="xp-src"></ul>
    <p class="sl-fine">تقدمك ودفترك محفوظان في متصفحك فقط، ولا يُرسلان إلى أي مكان. الرسوم بمقياس يناسب الشاشة، أما الأرقام فحقيقية من مصادرها.</p>
  </div></section>`;
  const sp=xpSpecHero(view.querySelector(".xp-spec"));labOff=()=>{sp();xpClose();};
  $("#xp-snd").onclick=ev=>{GM.snd=!GM.snd;gmSave();const b=ev.currentTarget;b.setAttribute("aria-pressed",GM.snd);b.innerHTML=`${gmSndIcon(GM.snd)} الصوت ${GM.snd?"شغّال":"مطفأ"}`;if(GM.snd)gmSfx("ok",2);};
  const cards=$("#xp-cards");XP_LIST.forEach(x=>{const c=xpCount(x.k),a=el("a","xp-card xp-c-"+x.k+(c===3?" full":""));a.href="#exp-"+x.k;const fresh=!XP.seen[x.k];
    a.innerHTML=`<div class="xp-cart" aria-hidden="true">${xpCardArt(x.k)}${fresh?'<span class="xp-ribbon">لم تدخلها بعد</span>':c===3?'<span class="xp-ribbon xp-rb-ok">مكتملة</span>':""}</div>
      <div class="xp-ctx"><div class="gm-tags"><span class="gm-chip">${x.tag}</span><span class="gm-lvtag gm-lv-${x.lvl==="سهلة"?1:2}"><i aria-hidden="true"></i>${x.lvl}</span><span class="xp-min">${x.min}</span></div>
        <h3>${x.t}</h3><p>${x.d}</p>
        <div class="xp-dots" aria-label="${c} من 3 اكتشافات">${x.disc.map((_,i)=>`<i class="${xpDone(x.k,i)?"on":""}"></i>`).join("")}<span>${c===3?"أكملتها":c?c+" من 3 اكتشافات":"3 اكتشافات"}</span></div>
        <span class="gm-play">${c===3?"ادخلها مرة ثانية":c?"كمّل":"ادخل المختبر"} ←</span></div>`;cards.append(a);});
  const ul=$("#xp-badges");Object.entries(XP_BADGES).forEach(([k,B])=>{const got=!!XP.b[k],li=el("li","gm-bdg"+(got?" got":"")+(B[2]?" secret":""));
    li.innerHTML=`<i class="gm-mdl${B[2]?" sec":""}" aria-hidden="true"><b>${got||!B[2]?B[3]:"?"}</b></i>`;
    const t=el("div");t.append(el("strong",null,got||!B[2]?B[0]:"وسام سري"),el("small",null,got?(B[2]?B[1].replace(/^سر: /,""):B[1]):B[2]?"شرطه مخفي. استكشف التجارب.":B[1]));
    li.append(t);if(!got)li.setAttribute("aria-label",B[2]?"وسام سري لم تجده بعد":B[0]+": لم تنله بعد");ul.append(li);});
  /* نقل التقدم */
  $("#xp-cp").onclick=async ev=>{const c=xpCode(),b=ev.currentTarget;try{await navigator.clipboard.writeText(c);b.textContent="نسخنا الكود";toast("نسخنا كود تقدمك. الصقه في الجهاز الثاني.");}
    catch(_){const box=$("#xp-in");box.hidden=false;$("#xp-ps").setAttribute("aria-expanded","true");const ta=$("#xp-code");ta.value=c;ta.focus();ta.select();toast("انسخ الكود من المربع.");}};
  $("#xp-ps").onclick=ev=>{const box=$("#xp-in"),o=box.hidden;box.hidden=!o;ev.currentTarget.setAttribute("aria-expanded",o);if(o)$("#xp-code").focus();};
  $("#xp-ap").onclick=()=>{const B=xpImport($("#xp-code").value),msg=$("#xp-in .gm-mv-msg");
    if(!B){msg.textContent="هذا ليس كود تقدم من قاعة التجارب. تأكد أنك نسخته كاملًا.";return;}
    const before=xpCount();XP=xpMerge(XP,B);xpSave();const after=xpCount();
    msg.textContent=after>before?"تم! زادت اكتشافاتك من "+before+" إلى "+after+".":"تم الجمع. تقدمك هنا كان أفضل أو مساويًا، فلم يتغير شيء.";gmSfx("badge");setTimeout(()=>{if(location.hash==="#exp")renderExp("");},1400);};
  xpAskChips($("#xp-ask"),["K352","K357","K360","K354","K355","K356","K358","K359","K353"]);
  xpSrcList($("#xp-src"),Object.keys(XPSRC));
  if(sub)xpOpen(sub);
}
function xpAskChips(box,ids){ids.forEach(id=>{const e=KB_BY_ID[id];if(!e)return;const c=el("button","schip",e.t);c.type="button";c.onclick=()=>openDrawer(e.t);box.append(c);});}
function xpSrcList(ul,keys){keys.forEach(k=>{const [u,n]=XPSRC[k],li=el("li"),a=el("a",null,n);a.href=u;a.target="_blank";a.rel="noopener noreferrer";li.append(a);ul.append(li);});}

/* ---------- نقل التقدم بكود: نجمع الأفضل من الجهازين ولا نمسح شيئًا ---------- */
function xpCode(){return "AFX1-"+btoa(unescape(encodeURIComponent(JSON.stringify(XP))));}
function xpImport(txt){const m=String(txt||"").trim().match(/AFX1-([A-Za-z0-9+/=]+)/);if(!m)return null;
  try{const o=JSON.parse(decodeURIComponent(escape(atob(m[1]))));return o&&typeof o==="object"&&o.d&&typeof o.d==="object"?o:null;}catch(_){return null;}}
function xpMerge(A,B){const o=JSON.parse(JSON.stringify(A));["d","p","m","t","seen","b"].forEach(k=>{o[k]=o[k]||{};});
  Object.entries(B.d||{}).forEach(([k,arr])=>{if(!XP_BY[k]||!Array.isArray(arr))return;const a=o.d[k]||[0,0,0];o.d[k]=[0,1,2].map(i=>a[i]||arr[i]?1:0);});
  ["p","m","t"].forEach(f=>Object.entries(B[f]||{}).forEach(([k,v])=>{if(!(k in o[f]))o[f][k]=v;}));
  Object.entries(B.seen||{}).forEach(([k,v])=>{if(v)o.seen[k]=v;});Object.entries(B.b||{}).forEach(([k,v])=>{if(XP_BADGES[k]&&!o.b[k])o.b[k]=v;});
  o.time=Math.max(+o.time||0,+B.time||0);return o;}

/* طيف الشمس في أعلى القاعة: ألوان الضوء المرئي وخطوط فراونهوفر في أماكنها الحقيقية (نانومتر) */
const XP_FRAUN=[[393.4,"Ca"],[396.8,"Ca"],[410.2,"H"],[434.0,"H"],[486.1,"H"],[517.3,"Mg"],[527.0,"Fe"],[589.0,"Na"],[589.6,"Na"],[656.3,"H"],[686.7,"O₂"],[759.4,"O₂"]];
function xpWl(nm){/* لون تقريبي لطول موجة مرئي */let r=0,g=0,b=0;
  if(nm<440){r=-(nm-440)/60;b=1;}else if(nm<490){g=(nm-440)/50;b=1;}else if(nm<510){g=1;b=-(nm-510)/20;}else if(nm<580){r=(nm-510)/70;g=1;}else if(nm<645){r=1;g=-(nm-645)/65;}else r=1;
  const f=nm<420?.3+.7*(nm-380)/40:nm>700?.3+.7*(780-nm)/80:1;return [r,g,b].map(v=>Math.round(255*Math.pow(Math.max(0,v*f),.8)));}
function xpSpecHero(cv){if(!cv)return ()=>{};const x=cv.getContext("2d");let W=0,H=0,raf=0,stars=[];
  const fit=()=>{const d=Math.min(2,devicePixelRatio||1),b=cv.getBoundingClientRect();W=b.width;H=b.height;cv.width=W*d;cv.height=H*d;x.setTransform(d,0,0,d,0,0);stars=gmStarfield(77,W,H,1400);};
  const draw=t=>{x.clearRect(0,0,W,H);gmDrawStars(x,stars,t,XP_RM());
    const y0=18,bh=30,x0=W*.04,x1=W*.96;
    const gl=x.createLinearGradient(0,y0-bh,0,y0+bh*2);gl.addColorStop(0,"rgba(139,92,255,0)");gl.addColorStop(.5,"rgba(139,92,255,.22)");gl.addColorStop(1,"rgba(139,92,255,0)");x.fillStyle=gl;x.fillRect(0,y0-bh,W,bh*3);
    for(let i=0;i<=400;i++){const nm=380+i,X=x1-(nm-380)/400*(x1-x0);const [r,g,b]=xpWl(nm);x.fillStyle=`rgb(${r},${g},${b})`;x.fillRect(X-1,y0,(x1-x0)/400+1.2,bh);}
    x.save();x.globalAlpha=.85;for(const [nm] of XP_FRAUN){const X=x1-(nm-380)/400*(x1-x0);x.fillStyle="#05031a";x.fillRect(X-.9,y0,1.8,bh);}x.restore();
    if(!XP_RM()){const p=((t*.00006)%1.4)-.2,gx=x0+p*(x1-x0),sh=x.createLinearGradient(gx-60,0,gx+60,0);sh.addColorStop(0,"rgba(255,255,255,0)");sh.addColorStop(.5,"rgba(255,255,255,.35)");sh.addColorStop(1,"rgba(255,255,255,0)");x.fillStyle=sh;x.fillRect(x0,y0,x1-x0,bh);}
    x.font="600 10px Cairo,sans-serif";x.textAlign="center";x.fillStyle="rgba(244,241,255,.6)";
    for(const [nm,s] of [[393.4,"Ca"],[486.1,"H"],[517.3,"Mg"],[589.0,"Na"],[656.3,"H"]]){const X=x1-(nm-380)/400*(x1-x0);x.fillText(s,X,y0+bh+13);}
    raf=XP_RM()||document.documentElement.classList.contains("gm-on")?0:requestAnimationFrame(draw);};
  fit();draw(performance.now());const ro=new ResizeObserver(()=>{fit();draw(performance.now());});ro.observe(cv);
  return ()=>{cancelAnimationFrame(raf);ro.disconnect();};}

/* ---------- رسم الدفتر في القاعة ---------- */
function xpBookArt(){return `<svg viewBox="0 0 120 90"><rect x="22" y="12" width="84" height="72" rx="6" fill="#d9cfb2" transform="rotate(4 64 48)"/><rect x="18" y="8" width="84" height="74" rx="6" fill="#f6efd9"/><rect x="18" y="8" width="12" height="74" rx="4" fill="#8b5cff"/>${[0,1,2,3,4].map(i=>`<path d="M38 ${24+i*11}h${i===2?40:54}" stroke="#c9bfa0" stroke-width="1.4"/>`).join("")}
  <g transform="rotate(-14 84 62)"><circle cx="84" cy="62" r="15" fill="none" stroke="#c2410c" stroke-width="2.4"/><circle cx="84" cy="62" r="11" fill="none" stroke="#c2410c" stroke-width="1" stroke-dasharray="2 2"/><path d="M78 62l4 4 8-9" stroke="#c2410c" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></svg>`;}

/* ================= دفتر المختبر ================= */
function xpBook(){
  const n=xpCount(),r=xpRight(),rk=xpRank(),day=new Date().toLocaleDateString("ar-SA-u-nu-latn-ca-gregory",{year:"numeric",month:"long",day:"numeric"});
  const got=Object.keys(XP.b).filter(k=>XP_BADGES[k]);
  view.innerHTML=`
  <section class="xp-head xp-h-book"><canvas class="xp-hsky" aria-hidden="true"></canvas><div class="wrap narrow">
    <div class="crumb"><a href="#home">الرئيسية</a> / <a href="#exp">قاعة التجارب</a></div>
    <span class="xp-kick">ورقة نتائجك</span><h1>دفتر المختبر</h1>
    <p class="xp-lede">كل ما اكتشفته في قاعة التجارب، مختومًا مع توقعك قبل التجربة وما قسته فيها. اطبعه، أو احفظه ملف PDF من نافذة الطباعة، أو شارك بطاقة إنجازك.</p>
    <div class="xp-bk-act"><button class="btn btn-accent" type="button" id="xp-print">اطبع دفتري</button><button class="btn" type="button" id="xp-share">شارك بطاقة إنجازك</button><button class="btn" type="button" id="xp-copy">انسخ ملخصه</button></div>
  </div></section>
  <section class="sec xp-sec"><div class="wrap narrow">
    <article class="xp-paper" id="xp-paper" aria-labelledby="xp-ph">
      <header class="xp-ph"><div><small>أفق الذكاء · قاعة التجارب</small><h2 id="xp-ph">دفتر المختبر</h2><p class="xp-ph-rk">${rk.name}</p></div><dl><div><dt>الاكتشافات</dt><dd>${n} من ${XP_N}</dd></div><div><dt>توقعات صائبة</dt><dd>${r} من ${n}</dd></div><div><dt>التاريخ</dt><dd>${day}</dd></div></dl></header>
      ${got.length?`<div class="xp-ph-bd" aria-label="أوسمتك">${got.map(k=>`<span title="${XP_BADGES[k][0]}"><i class="gm-mdl${XP_BADGES[k][2]?" sec":""}" aria-hidden="true"><b>${XP_BADGES[k][3]}</b></i>${XP_BADGES[k][0]}</span>`).join("")}</div>`:""}
      <div id="xp-pent"></div>
      <footer class="xp-pf">ufuq-ai.github.io/#exp · الأرقام من ناسا والاتحاد الفلكي الدولي والجامعات، والمصادر في صفحة كل تجربة.</footer>
    </article>
  </div></section>`;
  const hs=xpHeadSky(view.querySelector(".xp-hsky"),"book");labOff=()=>hs();
  const box=$("#xp-pent");XP_LIST.forEach(X=>{const s=el("section","xp-pe xp-pe-"+X.k);const c=xpCount(X.k);
    s.innerHTML=`<h3><i aria-hidden="true">${xpIcon(X.k)}</i>${X.t}<small>${c} من 3</small></h3>`;const ul=el("ul");
    X.disc.forEach((D,i)=>{const key=X.k+"."+i,li=el("li");if(xpDone(X.k,i)){const p=XP.p[key],ok=p===D.ok,d=XP.t[key]?new Date(XP.t[key]).toLocaleDateString("ar-SA-u-nu-latn-ca-gregory",{month:"short",day:"numeric"}):"";
        li.className="ok";li.innerHTML=`<b></b><span class="xp-pm"></span><small class="xp-pv ${ok?"y":"n"}">${p==null?"":ok?"توقعت صح":"توقعت: "+D.ch[p]}${d?" · "+d:""}</small><i class="xp-seal${ok?" ok":""}" aria-hidden="true">${xpSealSvg(ok,i)}</i>`;li.querySelector("b").textContent=D.q;li.querySelector(".xp-pm").textContent=XP.m[key]||"";}
      else{li.className="todo";li.innerHTML=`<b></b><a href="#exp-${X.k}">لم تكتشفه بعد. جرّبه ←</a>`;li.querySelector("b").textContent=D.q;}ul.append(li);});
    s.append(ul);box.append(s);});
  $("#xp-print").onclick=()=>{xpBadge("book");document.documentElement.classList.add("xp-pr");const off=()=>{document.documentElement.classList.remove("xp-pr");removeEventListener("afterprint",off);};addEventListener("afterprint",off);setTimeout(()=>{window.print();setTimeout(off,1500);},60);};
  $("#xp-copy").onclick=async ev=>{const lines=["دفتر المختبر في أفق الذكاء: "+n+" من "+XP_N+" اكتشافًا · "+rk.name];XP_LIST.forEach(X=>X.disc.forEach((D,i)=>{if(xpDone(X.k,i))lines.push("✓ "+(XP.m[X.k+"."+i]||D.q));}));lines.push(SITE+"#exp");
    try{await navigator.clipboard.writeText(lines.join("\n"));ev.currentTarget.textContent="نسخناه";toast("نسخنا ملخص دفترك.");xpBadge("book");}catch(_){toast("ما قدرنا ننسخ. جرّب زر الطباعة.");}};
  $("#xp-share").onclick=ev=>xpShare({title:"دفتر المختبر",n,of:XP_N,label:"اكتشافًا في قاعة التجارب",k:null},ev.currentTarget);
}
/* ختم الاكتشاف: دائرة حبر مسننة، تميل قليلًا ميلًا مختلفًا لكل اكتشاف */
let xpSealN=0;
function xpSealSvg(ok,i){const c=ok?"#17794f":"#7a4bd6",rot=[-12,8,-4][i%3],id="xsl"+(++xpSealN);
  return `<svg viewBox="0 0 64 64" width="52" height="52" style="transform:rotate(${rot}deg)"><circle cx="32" cy="32" r="27" fill="none" stroke="${c}" stroke-width="2.6"/><circle cx="32" cy="32" r="18.5" fill="none" stroke="${c}" stroke-width="1" stroke-dasharray="2.5 2.5"/>
    <path id="${id}" d="M9.5 32a22.5 22.5 0 0 1 45 0" fill="none" stroke="none"/><text font-size="7" font-weight="800" fill="${c}" font-family="Cairo,sans-serif"><textPath href="#${id}" startOffset="50%" text-anchor="middle">${ok?"توقع صائب":"اكتشاف"}</textPath></text>
    <path d="M24.5 33.5l5 5 10-12" stroke="${c}" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`;}

/* ---------- بطاقة الإنجاز صورة 1080×1350 ---------- */
async function xpCardCanvas(o){const W=1080,H=1350,c=document.createElement("canvas");c.width=W;c.height=H;const x=c.getContext("2d");
  try{await Promise.race([Promise.all([document.fonts.load('800 64px Cairo'),document.fonts.load('400 42px "IBM Plex Sans Arabic"')]),new Promise(r=>setTimeout(r,800))]);}catch(_){}
  const D='Cairo,"IBM Plex Sans Arabic",Tahoma,sans-serif',B='"IBM Plex Sans Arabic",Tahoma,sans-serif';
  gmSpacePaint(x,W,H,gmRnd(gmHash(o.title+o.n)),XP_PAL[o.k||"book"]);gmGalaxy(x,W*.82,H*.2,260,-.5,XP_ACC[o.k]||"#c4abff");
  /* طيف الشمس بخطوطه، علامة القاعة */
  const sy=250,sh=46,sx0=84,sx1=W-84;for(let i=0;i<=400;i++){const nm=380+i,X=sx1-(nm-380)/400*(sx1-sx0);const [r,g,b]=xpWl(nm);x.fillStyle=`rgb(${r},${g},${b})`;x.fillRect(X-1.5,sy,(sx1-sx0)/400+2,sh);}
  for(const [nm] of XP_FRAUN){const X=sx1-(nm-380)/400*(sx1-sx0);x.fillStyle="rgba(5,3,26,.85)";x.fillRect(X-1.6,sy,3.2,sh);}
  x.direction="rtl";x.textAlign="right";const lg=await cardLogoImg();if(lg)x.drawImage(lg,W-84-92,74,92,92);
  x.fillStyle="#fff";x.font=`700 46px ${D}`;x.fillText("أفق الذكاء",W-84-(lg?114:0),134);
  x.fillStyle="#9fe6ff";x.font=`600 34px ${B}`;x.fillText("قاعة التجارب",W-84-(lg?114:0),180);
  x.textAlign="center";x.fillStyle="#ffd796";x.font=`800 ${o.title.length>16?60:72}px ${D}`;x.fillText(o.title,W/2,420,W-160);
  x.fillStyle="#fff";x.font=`800 210px ${D}`;x.direction="ltr";x.fillText(o.n+"/"+o.of,W/2,660);x.direction="rtl";
  x.fillStyle="#d8d0ff";x.font=`500 44px ${B}`;x.fillText(o.label,W/2,740);
  /* أختام */
  const k=Math.min(o.n,o.of<=3?3:5),gap=150;for(let i=0;i<(o.of<=3?3:5);i++){const cx=W/2+(i-((o.of<=3?3:5)-1)/2)*gap,cy=880,on=o.of<=3?i<o.n:i<XP_LIST.filter(X=>xpCount(X.k)===3).length;
    x.save();x.translate(cx,cy);x.rotate([-.2,.12,-.06,.18,-.1][i]);x.strokeStyle=on?"#ffd796":"rgba(255,255,255,.18)";x.lineWidth=6;x.beginPath();x.arc(0,0,56,0,7);x.stroke();x.lineWidth=2;x.setLineDash([6,6]);x.beginPath();x.arc(0,0,44,0,7);x.stroke();x.setLineDash([]);
    if(on){x.lineWidth=9;x.lineCap="round";x.lineJoin="round";x.beginPath();x.moveTo(-20,2);x.lineTo(-5,17);x.lineTo(23,-17);x.stroke();}x.restore();}void k;
  const rk=xpRank();x.fillStyle="#ece8ff";x.font=`600 40px ${B}`;x.fillText("لقبي: "+rk.name,W/2,1020);
  x.fillStyle="#ffd796";x.font=`700 50px ${D}`;x.fillText("جرّبها واكتشف بنفسك",W/2,1135);
  x.strokeStyle="rgba(126,224,255,.28)";x.lineWidth=2;x.beginPath();x.moveTo(84,H-176);x.lineTo(W-84,H-176);x.stroke();
  x.direction="ltr";x.textAlign="center";x.fillStyle="#9fe6ff";x.font=`600 38px ${B}`;x.fillText("ufuq-ai.github.io/#exp",W/2,H-96);
  return c;}
async function xpShare(o,btn){if(btn.getAttribute("aria-busy")==="true")return;btn.setAttribute("aria-busy","true");
  const text="اكتشفت "+o.n+" من "+o.of+" في «"+o.title+"» في قاعة تجارب أفق. جرّبها واكتشف بنفسك:\n"+SITE+"#exp";
  try{const cv=await xpCardCanvas(o);const blob=await new Promise((ok,no)=>cv.toBlob(b=>b?ok(b):no(new Error("jpg")),"image/jpeg",.9));
    const file=new File([blob],"ufuq-lab.jpg",{type:"image/jpeg"});
    if(navigator.canShare&&navigator.canShare({files:[file]})){try{await navigator.share({files:[file],title:"قاعة تجارب أفق",text});return;}catch(e){if(e&&e.name==="AbortError")return;}}
    if(navigator.share){try{await navigator.share({title:"قاعة تجارب أفق",text});return;}catch(e){if(e&&e.name==="AbortError")return;}}
    toast(await qSaveImage(cv.toDataURL("image/png"),"ufuq-lab.png")?"حفظنا صورة إنجازك في جهازك.":"تعذّر حفظ الصورة.");}
  catch(_){toast("تعذّر تجهيز الصورة. جرّب مرة أخرى.");}
  finally{btn.removeAttribute("aria-busy");}}

/* ---------- سماء مرسومة لرؤوس الصفحات والعالم خلف المختبر ---------- */
function xpHeadSky(cv,k){if(!cv)return ()=>{};const x=cv.getContext("2d");let W=0,H=0,raf=0,bg=null,st=[],on=true;
  const fit=()=>{const d=Math.min(2,devicePixelRatio||1),b=cv.getBoundingClientRect();W=Math.max(1,b.width);H=Math.max(1,b.height);cv.width=Math.round(W*d);cv.height=Math.round(H*d);x.setTransform(d,0,0,d,0,0);
    const [c,b2]=gmCanvas(W,H,d),R=gmRnd(gmHash("xpw-"+k));gmSpacePaint(b2,W,H,R,XP_PAL[k]||XP_PAL.book);xpMotif(b2,W,H,k,R);bg=c;st=gmStarfield(gmHash(k)%997+3,W,H,2400);};
  const draw=t=>{if(!on)return;x.clearRect(0,0,W,H);if(bg)x.drawImage(bg,0,0,W,H);gmDrawStars(x,st,t,XP_RM());raf=XP_RM()?0:requestAnimationFrame(draw);};
  fit();draw(performance.now());const ro=new ResizeObserver(()=>{fit();if(XP_RM())draw(0);});ro.observe(cv);
  return ()=>{on=false;cancelAnimationFrame(raf);ro.disconnect();};}
/* علامة من موضوع كل تجربة في عالمها، مرسومة مرة واحدة */
function xpMotif(b,W,H,k,R){const M=Math.max(W,H);b.save();
  if(k==="elements"){/* بقايا مستعر أعظم: قشرة متوهجة بخيوط */b.globalCompositeOperation="screen";const cx=W*.85,cy=H*.18,r=M*.32;
    for(let i=0;i<160;i++){const a=R()*7,rr=r*(.78+R()*.28);b.strokeStyle=gmA2(["#ff9a4d","#4fe3c1","#c9a7ff","#ff6f91"][i%4],.05+R()*.08);b.lineWidth=1+R()*2.5;b.beginPath();b.arc(cx,cy,rr,a,a+.2+R()*.5);b.stroke();}
    gmGalaxy(b,W*.15,H*.82,M*.16,.6,"#c9a7ff");}
  else if(k==="moon"){/* هلال كبير خافت في الزاوية */const cx=W*.9,cy=H*.12,r=M*.2;b.globalAlpha=.12;b.fillStyle="#fff3d0";b.beginPath();b.arc(cx,cy,r,0,7);b.fill();b.globalCompositeOperation="destination-out";b.globalAlpha=1;b.beginPath();b.arc(cx-r*.38,cy+r*.12,r*.95,0,7);b.fill();}
  else if(k==="stars"){/* سحابة ولادة نجوم مع نجوم شابة زرقاء */b.globalCompositeOperation="screen";for(let i=0;i<9;i++){const cx=W*(.55+R()*.5),cy=H*(R()*.5),r=M*(.08+R()*.16),g=b.createRadialGradient(cx,cy,0,cx,cy,r);g.addColorStop(0,gmA2(["#ff6f5b","#ff9ad6","#ffd25a"][i%3],.2));g.addColorStop(1,gmA2("#ff6f5b",0));b.fillStyle=g;b.fillRect(0,0,W,H);}
    for(let i=0;i<14;i++){const px=W*(.6+R()*.4),py=H*R()*.5,s=1+R()*2.4;const g=b.createRadialGradient(px,py,0,px,py,s*5);g.addColorStop(0,"rgba(210,230,255,.95)");g.addColorStop(1,"rgba(160,200,255,0)");b.fillStyle=g;b.fillRect(px-s*5,py-s*5,s*10,s*10);}}
  else if(k==="bh"){gmGalaxy(b,W*.8,H*.16,M*.3,-.4,"#ff9a3d");gmGalaxy(b,W*.12,H*.78,M*.18,.8,"#8b5cff");}
  else if(k==="scope"){/* درب التبانة يقطع السماء */b.globalCompositeOperation="screen";b.translate(W/2,H/2);b.rotate(-.55);for(let i=0;i<1400;i++){const px=(R()-.5)*M*1.6,py=(R()+R()+R()-1.5)*M*.07;b.globalAlpha=.05+R()*.3;b.fillStyle=R()<.2?"#ffe8c4":"#dfe9ff";b.fillRect(px,py,1.2,1.2);}
    const g=b.createLinearGradient(0,-M*.12,0,M*.12);g.addColorStop(0,"rgba(126,224,255,0)");g.addColorStop(.5,"rgba(170,190,255,.1)");g.addColorStop(1,"rgba(126,224,255,0)");b.globalAlpha=1;b.fillStyle=g;b.fillRect(-M,-M*.12,M*2,M*.24);}
  else if(k==="book"){gmGalaxy(b,W*.85,H*.2,M*.22,-.3,"#ffd796");}
  b.restore();}
