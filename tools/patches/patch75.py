# 1.6: «قبو أفق الذكاء» (#vault)، فكرة خالد: من يجد المفاجآت السبع كلها يُفتح له القبو، وفيه ماضي أفق.
#  - تتبع المفاجآت في جهاز الزائر فقط (ufuq-eggs في localStorage)، بلا إرسال أي شيء. وكل بطاقة مفاجأة تعرض «وجدت N من 7».
#  - القبو المقفل يعرض ما وُجد وما بقي (بلا كشف الأماكن). والمفتوح يبدأ بحركة باب خزنة (تُلغى عند «تقليل الحركة»)، وفيه:
#    النص الأول (VAULT_FIRST: يظهر حين يُكتب)، والشكل القديم (صورة أول نسخة في 16 نوفمبر 2026 من تاريخ المستودع بعد حذف اسم المدرسة،
#    وبجانبها صورة 29 نوفمبر 2026؛ الصورتان في vault/)،
#    ورحلة أفق من سجل التحديثات، وأسرار صنع المفاجآت، وشهادة «مكتشف القبو».
#  - العدّاد: حدث egg-vault حين يُفتح القبو، بلا أي نص.
#  المستودع عام: من يقرأ الكود يستطيع فتح القبو مباشرة. هذا مقبول، فهو لعبة لا سر.
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# ---- CSS ----
rep('''.egg-found{color:var(--sky-muted);font-size:.8rem}''','''.egg-found{color:var(--sky-muted);font-size:.8rem}
.egg-prog{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;font-size:.85rem;color:#ffd796}
.egg-bar{flex:1 1 120px;height:6px;border-radius:99px;background:rgba(255,255,255,.12);overflow:hidden;position:relative}
.egg-bar::after{content:"";position:absolute;inset:0 auto 0 0;width:var(--p);background:linear-gradient(90deg,#ffd796,#ff8a5c);border-radius:99px}
[dir=rtl] .egg-bar::after{inset:0 0 0 auto}
.egg-prog .btn{min-height:44px}
/* قبو أفق الذكاء */
.vault h2{font-size:clamp(1.2rem,3.6vw,1.45rem);margin-bottom:6px}
.vault .lab-card p{line-height:1.9}
.v-list{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
.v-list li{display:flex;align-items:center;gap:10px;padding:8px 12px;border-radius:12px;background:rgba(255,255,255,.05)}
.v-list li b{color:#ffd796;width:1.2em;text-align:center}
.v-list li.no{color:var(--sky-muted)}
.v-first{background:#f6efe2;color:#2b2333;border-radius:14px;padding:18px 20px;line-height:2;font-size:1rem;box-shadow:0 10px 30px rgba(0,0,0,.35);white-space:pre-line}
.v-shots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.v-shots figure{margin:0;display:flex;flex-direction:column;gap:6px}
.v-shots img{width:100%;height:auto;border-radius:14px;border:1px solid var(--sky-line);background:#0b0822}
.v-shots figcaption{font-size:.85rem;color:var(--sky-muted);line-height:1.7}
.v-shots figcaption b{color:var(--sky-fg);display:block}
.v-tl{list-style:none;margin:0;padding:0;border-inline-start:2px solid rgba(255,215,150,.35);display:flex;flex-direction:column;gap:10px}
.v-tl li{position:relative;padding-inline-start:16px;line-height:1.7}
.v-tl li::before{content:"";position:absolute;inset-inline-start:-6px;top:.55em;width:10px;height:10px;border-radius:50%;background:#ffd796;box-shadow:0 0 8px #ffd796}
.v-tl li b{font-variant-numeric:tabular-nums}
.v-tl li small{display:block;color:var(--sky-muted)}
.v-sec{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.v-sec div{background:rgba(255,255,255,.05);border:1px solid var(--sky-line);border-radius:14px;padding:12px 14px;line-height:1.8}
.v-sec b{display:block;color:#ffd796;font-family:var(--f-display)}
@media (max-width:560px){.v-sec{grid-template-columns:minmax(0,1fr)}.v-shots{gap:8px}.v-shots figcaption{font-size:.78rem}}
.egg-fx-vault{background:radial-gradient(circle,#2a2150,#05040c 70%);animation:fxfade 2.7s both;display:grid;place-items:center;perspective:900px}
.egg-fx-vault::before{content:"";grid-area:1/1;width:min(72vw,300px);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#fff6c8,#ffb800 60%,transparent 72%);opacity:0;animation:fx-in .6s 1.55s forwards}
.fx-vdoor{grid-area:1/1;width:min(72vw,300px);aspect-ratio:1;border-radius:50%;position:relative;background:radial-gradient(circle at 35% 30%,#d7d2ee,#6e6790 55%,#3b3560);border:12px solid #8d84b8;box-shadow:0 0 0 6px #2a2448,0 24px 70px rgba(0,0,0,.65);transform-origin:left center;animation:fx-vopen .9s cubic-bezier(.5,0,.3,1) 1.35s forwards}
.fx-vwheel{position:absolute;inset:24%;border-radius:50%;border:8px solid #ffd796;animation:fx-vspin 1.1s ease-in-out .15s both}
.fx-vwheel i{position:absolute;left:50%;top:50%;width:8px;height:150%;border-radius:4px;background:#ffd796;transform:translate(-50%,-50%) rotate(var(--r))}
.fx-vbolts{position:absolute;inset:6%;border-radius:50%;border:3px dashed rgba(255,255,255,.35)}
@keyframes fx-vspin{to{transform:rotate(240deg)}}
@keyframes fx-vopen{to{transform:rotateY(-100deg);opacity:.15}}''')

# ---- JS: تتبع المفاجآت ----
rep('''function eggShow(k,o){
  eggCount(k);''','''/* المفاجآت السبع: تُحفظ في جهاز الزائر فقط (ufuq-eggs)، ومن يجدها كلها يُفتح له «قبو أفق الذكاء» */
const EGG_ALL=[["jupiter","إشارة من المشتري"],["hk","هولو نايت"],["silk","سلكسونغ"],["drone","آليات القتل"],["exit","السرك الرقمي"],["dash","جيومتري داش"],["glitch","قليتش"]];
function eggFound(){const s=new Set(store.get("ufuq-eggs",[]));return new Set(EGG_ALL.map(e=>e[0]).filter(k=>s.has(k)));}
function eggMark(k){const s=new Set(store.get("ufuq-eggs",[]));if(!s.has(k)){s.add(k);store.set("ufuq-eggs",[...s]);}}
function eggProgress(onOpen){const n=eggFound().size,N=EGG_ALL.length,p=el("div","egg-prog"),bar=el("span","egg-bar");bar.style.setProperty("--p",Math.round(n/N*100)+"%");
  p.append(el("span",null,n>=N?`وجدت المفاجآت السبع كلها!`:`وجدت ${n} من ${N} مفاجآت`),bar);
  if(n>=N){const a=el("a","btn btn-accent","افتح القبو 🔐");a.href="#vault";a.onclick=()=>{if(onOpen)onOpen();};p.append(a);}
  return p;}
function eggShow(k,o){
  eggCount(k);eggMark(k);''')
rep('''  c.append(row,el("small","egg-found","وجدت مفاجأة مخفية في أفق! وفي الموقع مفاجآت أخرى…"));''','''  c.append(row,eggProgress(()=>close()));''')
rep('''  real.append(more,el("span","note","وجدت البيضة المخفية في أفق! شاركها: اكتب November 2011 في «اسأل أفق»."));''','''  eggMark("jupiter");
  real.append(more,el("span","note","وجدت مفاجأة مخفية في أفق! وفي الموقع مفاجآت أخرى…"),eggProgress(()=>closeDrawer()));''')
rep('''const EGG_EV={hk:"بيضة: هولو نايت",''','''const EGG_EV={vault:"قبو أفق الذكاء: انفتح",hk:"بيضة: هولو نايت",''')
rep(''' dash(fx){let s="";''',''' vault(fx){let w="";for(let i=0;i<3;i++)w+=`<i style="--r:${i*60}deg"></i>`;fx.innerHTML=`<div class="fx-vdoor"><span class="fx-vbolts"></span><span class="fx-vwheel">${w}</span></div>`;},
 dash(fx){let s="";''')

# ---- JS: صفحة القبو ----
rep('''function renderMyths(){''','''/* «قبو أفق الذكاء» */
const VAULT_FIRST="";  /* النص الأول لأفق الذكاء: يظهر في القبو حين يُكتب هنا */
const VAULT_SECRETS=[
 ["إشارة من المشتري","جاءت من ترند «November 2011»: قصة خيالية عن طاقم اختفى عند المشتري. فصنعنا «تسجيلًا» يكشف بعده أفق الحقيقة: لم يصل إنسان إلى المشتري، والتي ذهبت إليه في 2011 مركبة «جونو»."],
 ["هولو نايت","مملكة «هالونست» مملكة حشرات، فبحثنا عن أول الحشرات في الفضاء: ذباب الفاكهة على صواريخ «في-2». وخبأناها في حمولة الصاروخ، لأن ذلك الذباب كان حمولة تلك الصواريخ."],
 ["سلكسونغ","«هورنت» تنسج الحرير، فخبأناها في البحث مع عناكب «سكايلاب» التي نسجت شباكها بلا جاذبية."],
 ["آليات القتل","مسلسل عن درونات، فجعلناها عن درونات حقيقية: «إنجينيويتي» على المريخ، و«دراغونفلاي» التي ستطير على تيتان. وبحثنا عن «السولفر»… ولم نجده."],
 ["السرك الرقمي","شخصياته تبحث عن مخرج لا تجده، فخبأنا بابًا صغيرًا، وخلفه سؤال: هل للكون حافة؟"],
 ["جيومتري داش","لعبة هندسة وقفز، فقفز المكعب إلى إراتوستينس الذي قاس الأرض بالهندسة."],
 ["قليتش","الخلل يصيب المركبات الفضائية أيضًا: فوييجر 1 أصلحه المهندسون وهو على بعد 24 مليار كيلومتر."]];
async function vaultCertImage(name){
  const c=document.createElement("canvas");c.width=1600;c.height=1130;const x=c.getContext("2d");
  try{await Promise.race([Promise.all([document.fonts.load('700 80px Cairo'),document.fonts.load('400 34px "IBM Plex Sans Arabic"')]),new Promise(r=>setTimeout(r,1500))]);}catch(_){}
  const D='Cairo,"IBM Plex Sans Arabic",Tahoma,sans-serif',B='"IBM Plex Sans Arabic",Tahoma,sans-serif';
  const g=x.createLinearGradient(0,0,1600,1130);g.addColorStop(0,"#120a02");g.addColorStop(.55,"#2a1a06");g.addColorStop(1,"#3a2208");x.fillStyle=g;x.fillRect(0,0,1600,1130);
  let a=7;const r=()=>(a=(a*16807)%2147483647)/2147483647;for(let i=0;i<140;i++){x.globalAlpha=r()*.55+.15;x.fillStyle="#ffe9b0";x.beginPath();x.arc(r()*1600,r()*1130,r()*1.8+.4,0,7);x.fill();}x.globalAlpha=1;
  x.strokeStyle="#ffd796";x.lineWidth=6;x.strokeRect(40,40,1520,1050);x.lineWidth=1.5;x.strokeStyle="rgba(255,215,150,.6)";x.strokeRect(62,62,1476,1006);
  x.direction="rtl";x.textAlign="center";x.textBaseline="alphabetic";
  x.fillStyle="#ffcf7a";x.font=`700 34px ${D}`;x.fillText("أفق الذكاء · سرّي",800,150);
  x.fillStyle="#ffd796";x.font=`700 92px ${D}`;x.fillText("شهادة مكتشف القبو",800,270);
  x.fillStyle="#f3e6c8";x.font=`400 40px ${B}`;x.fillText("تشهد موسوعة «أفق الذكاء» بأنّ",800,375);
  let fs=92;x.font=`700 ${fs}px ${D}`;while(x.measureText(name).width>1180&&fs>40){fs-=4;x.font=`700 ${fs}px ${D}`;}
  x.fillStyle="#ffffff";x.fillText(name,800,505);
  x.strokeStyle="rgba(255,215,150,.7)";x.lineWidth=2;x.beginPath();x.moveTo(420,540);x.lineTo(1180,540);x.stroke();
  x.fillStyle="#f3e6c8";x.font=`400 40px ${B}`;x.fillText("وجد المفاجآت السبع المخفية، وفتح «قبو أفق الذكاء»",800,625);
  x.fillStyle="#ffd796";x.font=`600 34px ${B}`;x.fillText("المشتري • هولو نايت • سلكسونغ • آليات القتل • السرك الرقمي • جيومتري داش • قليتش",800,705);
  x.fillStyle="#d9c49a";x.font=`400 32px ${B}`;x.fillText("بتاريخ "+dateText(new Date()),800,790);
  x.fillStyle="#efdcb5";x.font=`400 28px ${B}`;x.fillText("فريق أفق الذكاء: خالد يزيد العنزي وتركي عبدالكريم الدغيمان",800,940);
  x.direction="ltr";x.fillStyle="#b89c6a";x.font=`400 22px ${B}`;x.fillText("ufuq-ai.github.io",800,1035);
  return c.toDataURL("image/png");
}
let vaultSeen=false;
function renderVault(){
  setNav("");
  const found=eggFound(),N=EGG_ALL.length,open=found.size>=N;
  view.innerHTML=`<section class="page-head" style="--h:38"><div class="wrap"><span class="kick">سرّي</span><h1>قبو أفق الذكاء 🔐</h1><p class="muted" id="v-lead"></p></div></section><section class="wrap sk vault" id="v-body"></section>`;
  const body=$("#v-body"),card=t=>{const c=el("div","lab-card");if(t)c.append(el("h2",null,t));body.append(c);return c;};
  if(!open){
    $("#v-lead").textContent="القبو مقفل. لا يُفتح إلا لمن يجد المفاجآت السبع المخفية في صفحات أفق.";
    const c=card("ما وجدته حتى الآن"),ul=el("ul","v-list");
    EGG_ALL.forEach(([k,n])=>{const li=el("li",found.has(k)?"":"no");li.append(el("b",null,found.has(k)?"✓":"؟"),el("span",null,found.has(k)?n:"مفاجأة لم تجدها بعد"));ul.append(li);});
    c.append(eggProgress(),ul,el("p","muted","تلميح: المفاجآت في صفحات مختلفة، وبعضها لا يظهر إلا لمن يضغط أكثر من مرة… وإحداها في «اسأل أفق»."));
    return;}
  $("#v-lead").textContent="وجدت المفاجآت السبع، فانفتح لك القبو. هنا ماضي أفق الذكاء: كيف بدأ، وكيف كان شكله، وأسرار صنع مفاجآته.";
  if(!vaultSeen){vaultSeen=true;eggCount("vault");body.hidden=true;eggFx("vault",2700,()=>{body.hidden=false;});}
  if(VAULT_FIRST){const c=card("النص الأول");c.append(el("div","v-first",VAULT_FIRST));}
  {const c=card("الشكل القديم"),g=el("div","v-shots");
   const fig=(src,t,cap)=>{const f=el("figure"),i=el("img");i.src=src;i.loading="lazy";i.alt=t;i.width=540;i.height=1107;const fc=el("figcaption");fc.append(el("b",null,t),document.createTextNode(cap));f.append(i,fc);return f;};
   g.append(fig("vault/ufuq-2026-11-16.webp","أول نسخة: 16 نوفمبر 2026، الساعة 5:17 فجرًا","أول ما نُشر من أفق: ألوان أهدأ، وبحث في الموسوعة، و69 سؤالًا تنتظر الزائر."));
   g.append(fig("vault/ufuq-2026-11-29.webp","وبعد 13 يومًا: 29 نوفمبر 2026",`${KQ.length} معلومة موثقة بمصادرها، و«اسأل أفق»، والمختبر، والورش، وسماء الليلة… وسبع مفاجآت مخفية.`));
   c.append(g);}
  {const c=card("رحلة أفق"),ul=el("ol","v-tl");
   [...CHANGELOG].reverse().forEach(r=>{const li=el("li");li.append(el("b",null,"الإصدار "+r.v+" · "),document.createTextNode(r.title),el("small",null,dateText(new Date(r.date+"T12:00:00"))));ul.append(li);});
   c.append(ul);}
  {const c=card("أسرار صنع المفاجآت"),g=el("div","v-sec");VAULT_SECRETS.forEach(([n,t])=>{const d=el("div");d.append(el("b",null,n),document.createTextNode(t));g.append(d);});c.append(g);}
  {const c=card("شهادة «مكتشف القبو»");c.append(el("p",null,"اكتب اسمك، واحصل على شهادة تثبت أنك من القلة الذين فتحوا القبو."));
   const f=el("form","q-name"),inp=el("input"),go=el("button","btn btn-accent","اصنع شهادتي"),out=el("div","q-cert-out");
   inp.type="text";inp.maxLength=40;inp.placeholder="اكتب اسمك كما تريده في الشهادة";inp.setAttribute("aria-label","الاسم");inp.value=store.get("ufuq-cert-name","");go.type="submit";f.append(inp,go);c.append(f,out);
   f.onsubmit=async e=>{e.preventDefault();const name=inp.value.trim().replace(/\\s+/g," ");if(!name){inp.focus();return;}store.set("ufuq-cert-name",name);go.disabled=true;
     const url=await vaultCertImage(name);go.disabled=false;out.replaceChildren();const img=el("img","q-cert-img");img.src=url;img.alt="شهادة مكتشف القبو باسم "+name;
     const dl=el("button","btn btn-accent","حمّل الشهادة صورة");dl.type="button";dl.onclick=async()=>{const ok=await qSaveImage(url,"ufuq-vault-certificate.png");if(!ok)toast("لم يبدأ التحميل. اضغط مطولًا على الصورة واحفظها.");};
     out.append(img,dl);};}
  body.append(el("p","pt-src","لا تخبر أحدًا بالطريق إلى هنا… أو أخبر من تحب 😉"));
}
function renderMyths(){''')
rep('''  else if(h==="birthstar") renderBirth();''','''  else if(h==="birthstar") renderBirth();
  else if(h==="vault") renderVault();''')
open(P,'w',encoding='utf-8').write(s);print('patch75 ok')
