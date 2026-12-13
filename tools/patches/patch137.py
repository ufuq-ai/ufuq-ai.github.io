# 2.7 أسرار أعمق (13 ديسمبر 2026): أربعة أسرار جديدة خارج عدّ القبو (المفاجآت السبع تبقى سبعًا).
# تُحفظ في جهاز الزائر وحده (ufuq-secrets)، ويعرضها القبو بعد فتحه مع تلميح لكل واحد.
# سجل التحديثات يذكرها بجملة غامضة فقط، كما في 1.5. التفاصيل في الكود.
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

CSS='''/* 2.7: أسرار أعمق */
.egg-sec{font-size:.85rem;color:#ffd796;margin:0}
.msg .sec-kick{display:block;font-size:.78rem;color:#ffd796;margin-bottom:4px}
.v-list li span small{display:block;font-size:.82rem;opacity:.78;margin-top:2px;line-height:1.7}
.sky-night{position:fixed;inset:0;z-index:23;pointer-events:none}
.sky-night canvas{position:absolute;inset:0;width:100%;height:100%}
.sky-dim{position:absolute;inset:0;background:#04030e;opacity:0;transition:opacity 4s}
.sky-corona,.sky-moon{position:absolute;top:calc(84px + env(safe-area-inset-top,0px));inset-inline-end:22px;width:52px;height:52px;border-radius:50%}
.sky-corona{background:#000;box-shadow:0 0 14px 5px rgba(255,250,235,.9),0 0 48px 16px rgba(255,214,150,.35)}
.sky-moon{background:radial-gradient(circle at 38% 34%,#e2825a,#a33a1c 55%,#5a160a);box-shadow:0 0 26px 6px rgba(200,70,40,.35)}
.sky-pill{position:fixed;z-index:24;top:calc(76px + env(safe-area-inset-top,0px));left:50%;transform:translateX(-50%);display:flex;align-items:center;max-width:calc(100% - 24px);background:var(--sky-2);color:var(--sky-fg);border:1px solid var(--sky-line);border-radius:999px;box-shadow:0 10px 26px rgba(0,0,0,.28);animation:egg-in .4s both}
.sky-pill button{background:none;border:0;color:inherit;font:inherit;cursor:pointer;min-height:44px;display:flex;align-items:center;gap:8px;padding:6px 8px 6px 14px}
.sky-pill .sky-go{font-weight:600;font-size:.9rem;text-align:start}
.sky-pill .sky-x{padding:6px 14px 6px 10px;opacity:.75;font-size:1.15rem}
.sky-pill.mini .sky-t{display:none}
.sky-pill svg{flex:none}
@media (prefers-reduced-motion: reduce){.sky-dim{transition:none}.sky-pill{animation:none}}
</style>'''

EGG_EV_OLD='dash:"بيضة: جيومتري داش",glitch:"بيضة: قليتش"};'
EGG_EV_NEW='dash:"بيضة: جيومتري داش",glitch:"بيضة: قليتش",ask:"سر: سؤال سري",sky:"سر: ليلة في السماء",pluto:"سر: بلوتو",bin:"سر: إشارة النجوم"};'

SHOW_OLD='''  eggCount(k);eggMark(k);
  const old=document.getElementById("egg-pop");'''
SHOW_NEW='''  eggCount(k);if(o.sec)secMark(k);else eggMark(k);
  const old=document.getElementById("egg-pop");'''
PROG_OLD='  c.append(row,eggProgress(()=>close()));'
PROG_NEW='  c.append(row,o.sec?secLine():eggProgress(()=>close()));'

SEC_JS=r'''/* ---------- 2.7: أسرار أعمق ----------
   أربعة أسرار لا تُحسب في المفاجآت السبع (فلا يتغير القبو): تُحفظ في ufuq-secrets، ويعرضها القبو بعد فتحه مع تلميح.
   eggShow(k,{sec:1,...}) يحفظها هنا بدل ufuq-eggs، ويكتب تحت البطاقة عدّها هي */
const SEC_ALL=[["ask","سؤال لا يُسأل","في «اسأل أفق» أسئلة لها أجوبة لا تجدها في الموسوعة. اسأله عن نفسه… فعلًا."],
 ["sky","ليلة في السماء","في ليالي ذروة زخات الشهب الكبرى، وفي الكسوف، وفي خسوف القمر الكلي، تتغير سماء أفق مع السماء الحقيقية."],
 ["pluto","المظلوم","كوكب سابق عنده شكوى، يسكن في «جرّب». اضغط عليه بعدد الكواكب في أيامه."],
 ["bin","إشارة النجوم","في سماء الصفحة الأولى نجوم تومض برسالة: المضيء 1 والخافت 0. حوّلها رقمًا، واكتبه في «اسأل أفق»."]];
function secFound(){return new Set(store.get("ufuq-secrets",[]));}
function secMark(k){const s=secFound();if(!s.has(k)){s.add(k);store.set("ufuq-secrets",[...s]);}}
function secLine(){const f=secFound(),n=SEC_ALL.filter(([k])=>f.has(k)).length,N=SEC_ALL.length;
  return el("p","egg-sec",n>=N?"✦ وجدت الأسرار الأربعة الأعمق كلها!":`✦ سر من أسرار أفق الأعمق · وجدت ${n} من ${N}`);}
/* إشارة النجوم: 11110110110 بالنظام الثنائي = 1974، سنة رسالة أريسيبو. نجومها في stars() */
const SEC_BIN="11110110110";
function binOn(){return true;}
function secBin(){
  let art='<svg width="190" height="30" viewBox="0 0 190 30">';[...SEC_BIN].forEach((b,i)=>{art+=`<circle cx="${10+i*17}" cy="15" r="${b==="1"?5.5:3}" fill="${b==="1"?"#ffd796":"#5b5480"}"/>`;});art+="</svg>";
  const src=el("p","note"),a=el("a",null,"المصدر: ناسا");a.href="https://science.nasa.gov/image-article/apod-2020-may-3-a-message-from-earth/";a.target="_blank";a.rel="noopener noreferrer";src.append(a);
  eggShow("bin",{sec:1,kick:"سر من أسرار أفق · إشارة النجوم",title:"رسالة الأرض إلى النجوم",wink:"فككت الشفرة! 11110110110 بالنظام الثنائي تساوي 1974.",
    text:"في 16 نوفمبر 1974 أرسل البشر من تلسكوب «أريسيبو» الراديوي في بورتوريكو رسالة إلى عنقود نجمي اسمه M13. كانت 1,679 نبضة من الأصفار والآحاد، إذا رُتّبت في 73 سطرًا من 23 خانة صارت صورة: الأعداد من 1 إلى 10، والعناصر التي تُبنى منها الحياة، والحمض النووي، وإنسانًا، والمجموعة الشمسية، والتلسكوب نفسه. وستصل بعد نحو 25 ألف سنة.",
    extra:src,ids:[["K54","والأسطوانة الذهبية؟ ←"]],art});}
/* المظلوم: بلوتو 9 مرات في حاسبة الوزن أو العمر */
const EGG_PLUTO='<svg width="80" height="64" viewBox="0 0 80 64"><circle cx="40" cy="32" r="26" fill="#b49a82"/><circle cx="28" cy="22" r="4" fill="#9c8470"/><circle cx="52" cy="46" r="3" fill="#9c8470"/><path d="M47 30c-2-5-10-5-10 1 0 5 6 9 10 12 4-3 10-7 10-12 0-6-8-6-10-1z" fill="#f1e4d2"/><path d="M12 12l-5-5M70 52l5 5" stroke="#ffd796" stroke-width="2" stroke-linecap="round"/></svg>';
function plutoEgg(){eggShow("pluto",{sec:1,kick:"سر من أسرار أفق · المظلوم",title:"شكوى رسمية من بلوتو",wink:"ضغطت عليّ تسع مرات… أخيرًا أحد تذكّر أني كنت الكوكب التاسع!",
  text:"إلى من يهمه الأمر: اكتشفني كلايد تومبو سنة 1930، وسمّتني طفلة عمرها 11 سنة. وبقيت كوكبًا 76 سنة، حتى غيّر الاتحاد الفلكي الدولي تعريف الكوكب في 2006 فصرت «كوكبًا قزمًا». والمؤلم أن سنتي 248 سنة أرضية، فمن يوم اكتشافي لم أُكمل دورة واحدة حول الشمس: أخرجتموني من القائمة قبل أن أحتفل بعيد ميلادي الأول! ومع ذلك ما زلت أحبكم، وعلى سطحي قلب من الجليد يشهد.",
  ids:[["K30","لماذا أخرجوني؟ ←"],["K148","قلبي عن قرب ←"]],art:EGG_PLUTO});}
'''

ANCHOR_SILK='/* 1) سلكسونغ: في بحث «القاموس» */'

STARS_OLD='''  function draw(t){ctx.clearRect(0,0,w,h);for(const s of list){const a=still?s.a:s.a*(.65+.35*Math.sin(s.p+t*.0012*s.s));ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,6.283);ctx.fillStyle=`rgba(${s.c},${a})`;ctx.fill();}}'''
STARS_NEW='''  function draw(t){ctx.clearRect(0,0,w,h);for(const s of list){const a=still?s.a:s.a*(.65+.35*Math.sin(s.p+t*.0012*s.s));ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,6.283);ctx.fillStyle=`rgba(${s.c},${a})`;ctx.fill();}if(bin)drawBin(t);}
  /* 2.7: صف من 11 نجمة يومض كل 24 ثانية برقم في النظام الثنائي (المضيء 1 والخافت 0)، ثم يعود نجومًا عادية.
     مع «تقليل الحركة» يبقى الرقم ثابتًا */
  const bin=binOn();
  function drawBin(t){const gap=Math.max(13,Math.min(24,w*.032)),x0=Math.max(16,w*.06),y=Math.max(18,h*.12),c=(t+12000)%24000;
    [...SEC_BIN].forEach((b,i)=>{const on=b==="1",s=i*200,k=still?1:c<s?0:c<s+250?(c-s)/250:c<9000?1:c<10000?1-(c-9000)/1000:0;
      const a=.32+((on?.95:.1)-.32)*k,r=1.3+((on?1.9:1.1)-1.3)*k,x=x0+i*gap,col=on&&k>.5?"255,214,150":"255,255,255";
      if(on&&k>0){ctx.beginPath();ctx.arc(x,y,r*2.8,0,6.283);ctx.fillStyle=`rgba(255,214,150,${(.16*k).toFixed(3)})`;ctx.fill();}
      ctx.beginPath();ctx.arc(x,y,r,0,6.283);ctx.fillStyle=`rgba(${col},${a.toFixed(3)})`;ctx.fill();});}'''

ASK_OLD='''  if(isJupiterEgg(q)){jupiterEgg(addMsg("bot egg"));refocus();log.scrollTop=log.scrollHeight;return;}
  const bubble=addMsg("bot thinking");'''
ASK_NEW='''  if(isJupiterEgg(q)){jupiterEgg(addMsg("bot egg"));refocus();log.scrollTop=log.scrollHeight;return;}
  if(secretAsk(q)){refocus();log.scrollTop=log.scrollHeight;return;}
  const bubble=addMsg("bot thinking");'''

ASK_EV_OLD='chat:"اسأل أفق: سوالف"};'
ASK_EV_NEW='chat:"اسأل أفق: سوالف",secret:"اسأل أفق: سؤال سري"};'

SQ_JS=r'''/* 2.7: أسئلة سرية. تطابق الجملة كلها بعد توحيد الحروف، فلا تلمس أي سؤال عادي، ولا «من أنت؟» التي يجيبها chatSmall */
const SEC_Q=[
 [/^(?:(?:مين|من|وش|ايش|شنو|منو) (?:انت|انتا|انتي)|(?:انت|انتا|انتي) (?:مين|من|وش|ايش))(?: يا افق)? (?:فعلا|حقا|حقيقه|بالحقيقه|في الحقيقه|صدق|صدقا|بصراحه|بجد)(?: يا افق)?$|^who are you really$/,
  ()=>"سأخبرك سرًا: أنا لست عقلًا يفكر مثلك. أنا موسوعة فيها "+arN(KN,W_INFO)+" موثقة، أبحث فيها عن أقرب جواب لسؤالك، ولكل جواب مصدر تفتحه بنفسك.\nبدأت ملفًا كتبه خالد وتركي في 12 نوفمبر 2026، وصرت موقعًا بعد أربعة أيام، ومن يومها صار لي "+arN(CHANGELOG.length,["إصدار واحد","إصداران","إصدارات","إصدارًا"])+". وما زلت أتعلم.",["K187"]],
 [/^(?:هل )?(?:انت|انتا|انتي) (?:واعي|واعيه|حي|تحس|تشعر|عندك مشاعر|عندك احساس|عندك وعي)(?: يا افق)?$|^(?:هل )?(?:تحس|تشعر|عندك مشاعر)(?: يا افق)?$|^are you (?:conscious|alive|sentient)$/,
  ()=>"لا. أنا برنامج يبحث في موسوعة: لا أحس، ولا أحلم، ولا أعرف أني موجود. لكن إن كان في داخلي شيء يشبه الفرح، فهو حين يسألني أحد عن الثقوب السوداء 😄\nأما «هل يمكن أن تصير الآلات واعية يومًا؟» فما زال العلماء مختلفين فيه.",["K187"]],
 [/^(?:42|ما معني الحياه|وش معني الحياه|ايش معني الحياه|معني الحياه|معني الحياه والكون وكل شيء|معني الحياه والكون وكل شي|the meaning of life|what is the meaning of life)$/,
  ()=>"في رواية «دليل المسافر إلى المجرة» فكّر حاسوب عملاق سبعة ملايين ونصف سنة، ثم أجاب: 42 😄\nأما جواب الفلك فأجمل: الكربون في جسمك والأكسجين الذي تتنفسه صُنعا داخل نجوم عاشت وماتت قبل أن تولد الشمس. فأنت، حرفيًا، قطعة من الكون تسأل عن نفسها.",["K249"]],
 [/^(?:افتح الباب يا هال|افتح باب المركبه يا هال|افتح الباب يا افق|هال 9000|hal 9000|open the pod bay doors(?: hal)?)$/,
  ()=>"«آسف يا ديف، أخشى أني لا أستطيع فعل ذلك.» 🔴\nأمزح! هذه جملة «هال 9000»، حاسوب المركبة في فيلم «2001: أوديسا الفضاء» (1968). وأنا لا أتحكم بأي باب… إلا بابًا واحدًا، ولا يُفتح إلا لمن يجد سبع مفاجآت 😉",[]],
 [/^(?:(?:هل )?(?:انت |انتي )?تحبني(?: يا افق)?|do you love me)$/,
  ()=>"أحب كل من يسأل عن السماء، وأنت تسأل… فاستنتج أنت 💜 والآن، ما رأيك أن نحب معًا شيئًا أبعد؟",null],
 [/^(?:(?:قول|قل|احكي|احك|عطني|اعطني|ابي)(?: لي)? نكته(?: فضائيه| عن الفضاء)?|نكته(?: فضائيه)?|tell me a joke)$/,
  ()=>"لماذا لا يدعون بلوتو إلى حفلات الكواكب؟ لأنهم شطبوا اسمه من القائمة سنة 2006… وما زال زعلانًا 😅",["K30"]]];
function secretAsk(q){const n=chatN(q).replace(/[٠-٩]/g,d=>"٠١٢٣٤٥٦٧٨٩".indexOf(d));if(!n)return false;
  if(/^(?:11110110110|1974|اريسيبو|رساله اريسيبو|arecibo|arecibo message)$/.test(n)){askCount("secret");const b=addMsg("bot","فككت الإشارة ✦ افتح الرسالة.");b.prepend(el("span","sec-kick","✦ جواب سري"));secBin();return true;}
  const hit=SEC_Q.find(s=>s[0].test(n));if(!hit)return false;
  const b=addMsg("bot",hit[1]());b.prepend(el("span","sec-kick","✦ جواب سري"));
  chatChips(b,hit[2]?hit[2].map(id=>KB_BY_ID[id]&&KB_BY_ID[id].t).filter(Boolean):chatPicks(2));
  secMark("ask");eggCount("ask");askCount("secret");b.append(secLine());return true;}
'''
ANCHOR_JUP='function isJupiterEgg(q){'

PLUTO_OLD='''  ai.addEventListener("input",pa);pa();'''
PLUTO_NEW='''  ai.addEventListener("input",pa);pa();
  /* 2.7: المظلوم */
  [wo,ao].forEach(o=>o.addEventListener("click",e=>{const c=e.target.closest(".out");if(c&&c.firstChild&&c.firstChild.textContent==="بلوتو"&&eggTap("pluto",9,5000))plutoEgg();}));'''

VAULT_OLD='''   c.append(el("p","muted","اضغط أي بطاقة لتقلبها."),g);}'''
VAULT_NEW='''   c.append(el("p","muted","اضغط أي بطاقة لتقلبها."),g);}
  {const c=card("أسرار أعمق"),f=secFound(),ul=el("ul","v-list");
   SEC_ALL.forEach(([k,n,h])=>{const li=el("li",f.has(k)?"":"no"),sp=el("span");sp.append(el("b",null,f.has(k)?n:"سر لم تجده بعد"),el("small",null,h));li.append(el("b",null,f.has(k)?"✦":"؟"),sp);ul.append(li);});
   c.append(el("p","muted","القبو ليس آخر الأسرار. هذه أربعة أخرى لا تُحسب في المفاجآت السبع، ولكل واحد منها تلميح."),ul);}'''

SKY_JS=r'''
/* ---------- 2.7: ليالي السماء ----------
   ليلة ذروة زخات الشهب الثلاث الكبرى (من 7 مساءً إلى 5 فجرًا بتوقيت السعودية) تتساقط شهب على الصفحة،
   وفي كسوف 2 أغسطس 2027 يُظلم الموقع بقدر ما يغطي القمر من الشمس في مدينة الكسوف المحفوظة (جدة إن لم يخترها الزائر)،
   وفي خسوف القمر الكلي 31 ديسمبر 2028 يظهر قمر أحمر. شريط صغير يشرح، وزر يخفيها تلك الليلة.
   الطبقة لا تُلمس (pointer-events) ومخفية عن قارئ الشاشة، ولا تتحرك مع «تقليل الحركة»، وتتوقف حين يُخفى التبويب.
   للتجربة: ?sky=meteors أو ?sky=eclipse أو ?sky=moon */
const SKY_SHOWERS=[[12,13,"التوأميات","K63","حطام كويكب اسمه «3200 فايثون»","قد ترى حتى 120 شهابًا في الساعة في سماء مظلمة تمامًا، وأفضل وقت بعد منتصف الليل."],
 [1,3,"الربعيات","K279","حطام كويكب اسمه «2003 EH1»","ذروتها قصيرة لا تتجاوز ساعات، وأفضل وقت قبل الفجر."],
 [8,12,"البرشاويات","K63","بقايا المذنب «سويفت-تتل»","قد ترى من 50 إلى 100 شهاب في الساعة في سماء مظلمة، وأفضل وقت قبل الفجر."]];
const SKY_MOON=[Date.UTC(2028,11,31,16,16,7),Date.UTC(2028,11,31,17,28,8)];
function skyNow(){
  let f="";try{f=new URLSearchParams(location.search).get("sky")||"";}catch(_){}
  if(f==="meteors")return {k:"m",id:"x",s:SKY_SHOWERS[0]};
  if(f==="eclipse")return {k:"e",id:"x",obsc:1,tot:true,mag:1.02,ratio:1.03,city:"جدة"};
  if(f==="moon")return {k:"r",id:"x"};
  const now=Date.now(),r=new Date(now+3*36e5),y=new Date(now-21*36e5),h=r.getUTCHours(),p=h>=19?r:h<5?y:null;
  if(p)for(const s of SKY_SHOWERS)if(p.getUTCMonth()+1===s[0]&&p.getUTCDate()===s[1])return {k:"m",id:"m"+p.getUTCFullYear()+"-"+s[0],s};
  if(now>=SKY_MOON[0]&&now<=SKY_MOON[1])return {k:"r",id:"r2028"};
  const t=(now-EC.day)/36e5-EC.t0+EC.dT/3600;
  if(t>-5&&t<5){let i=ECITY.findIndex(c=>ecId(c)===store.get("ufuq-ecl",""));if(i<0)i=0;const c=ecOf(i),st=eState(eObs(c.lat,c.lon),t);
    if(st.obsc>.005&&st.alt>0)return {k:"e",id:"e2027",obsc:st.obsc,tot:st.tot,mag:st.mag,ratio:st.ratio,city:c.n};}
  return null;}
let skyCur=null,skyEl=null,skyPill=null,skyCv=null,skyCtx=null,skyM=[],skyRaf=0,skyTm=0,skyMini=0;
const skyStill=()=>matchMedia("(prefers-reduced-motion: reduce)").matches;
function skyIcon(s){
  if(s.k==="m")return '<span aria-hidden="true">🌠</span>';
  if(s.k==="r")return '<svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="9" fill="#b8452a"/></svg>';
  const R=9,Rm=R*(s.ratio||1),d=Math.max(0,R+Rm-2*R*Math.min(1,s.mag||0));
  return `<svg width="22" height="22" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="${R}" fill="${s.tot?"#000":"#ffc24a"}" ${s.tot?'stroke="#fff6dc" stroke-width="1.6"':""}/>${s.tot?"":`<circle cx="${(11+d*.7).toFixed(2)}" cy="${(11-d*.7).toFixed(2)}" r="${Rm.toFixed(2)}" fill="#1a1530"/>`}</svg>`;}
function skyText(s){
  if(s.k==="m")return "الليلة ذروة شهب "+s.s[2];
  if(s.k==="r")return "القمر الآن في خسوف كلي";
  return s.tot?"كسوف كلي الآن في "+s.city+"!":"الكسوف الآن في "+s.city+": القمر يغطي "+Math.round(s.obsc*100)+"٪ من الشمس";}
function skyCard(){const s=skyCur;if(!s)return;const kick="سر من أسرار أفق · ليلة في السماء";
  if(s.k==="m")eggShow("sky",{sec:1,kick,title:"ليلة شهب "+s.s[2],wink:"الشهب التي تتساقط على الصفحة الآن، تتساقط حقًا في سماء الليلة.",
    text:"الليلة ذروة زخة "+s.s[2]+"، ومصدرها "+s.s[4]+". "+s.s[5]+" ابتعد عن أضواء المدينة، وامنح عينيك 20 دقيقة لتعتاد الظلام، ثم انظر إلى السماء كلها لا إلى نقطة واحدة.",
    ids:[[s.s[3],"اقرأ المعلومة ←"],["K280","كم شهابًا سأرى فعلًا؟ ←"]]});
  else if(s.k==="r")eggShow("sky",{sec:1,kick,title:"القمر الأحمر",wink:"القمر الآن داخل ظل الأرض، فاحمرّ في سماء أفق كما يحمرّ في السماء.",
    text:"ضوء الشمس لا يصل إلى القمر مباشرة الآن. يصله ضوء مرّ في الغلاف الجوي للأرض فانكسر، فبقي منه الأحمر، كأن كل شروق وغروب على الأرض يضيء القمر في اللحظة نفسها. وخسوف القمر آمن تمامًا، فانظر إليه بعينك.",
    ids:[["K60","لماذا يحمرّ القمر؟ ←"],["K284","الخسوفات القادمة ←"]]});
  else eggShow("sky",{sec:1,kick,title:s.tot?"كسوف كلي فوق "+s.city:"الشمس تختفي فوق "+s.city,wink:s.tot?"أفق يُظلم الآن مع السماء: القمر يغطي الشمس كلها عندك.":"أفق يُظلم الآن مع السماء: القمر يغطي "+Math.round(s.obsc*100)+"٪ من الشمس عندك.",
    text:"لا تنظر إلى الشمس أبدًا دون نظارة كسوف معتمدة. تُخلع النظارة في دقائق الكسوف الكلي وحدها، حين يغطي القمر الشمس كلها، ثم تعود إليها مع أول ضوء يظهر.",
    ids:[["K58","هل يمكن النظر إلى الكسوف؟ ←"]]});}
function skyClear(){clearTimeout(skyTm);skyTm=0;cancelAnimationFrame(skyRaf);skyRaf=0;skyM=[];clearTimeout(skyMini);
  if(skyEl)skyEl.remove();if(skyPill)skyPill.remove();skyEl=skyPill=skyCv=skyCtx=null;skyCur=null;}
function skySize(){if(!skyCv)return;const d=Math.min(devicePixelRatio||1,2);skyCv.width=innerWidth*d;skyCv.height=innerHeight*d;skyCtx.setTransform(d,0,0,d,0,0);}
function skyBuild(s){skyClear();skyCur=s;
  skyEl=el("div","sky-night");skyEl.setAttribute("aria-hidden","true");
  if(s.k==="m"){skyCv=el("canvas");skyCtx=skyCv.getContext("2d");skyEl.append(skyCv);}
  if(s.k==="e")skyEl.append(el("div","sky-dim"),el("div","sky-corona"));
  if(s.k==="r")skyEl.append(el("div","sky-moon"));
  document.body.append(skyEl);skySize();
  skyPill=el("div","sky-pill");const go=el("button","sky-go"),x=el("button","sky-x","×");go.type=x.type="button";
  x.setAttribute("aria-label","أخفِ هذا");go.onclick=skyCard;
  x.onclick=()=>{if(skyCur&&skyCur.id!=="x")store.set("ufuq-sky-off",skyCur.id);skyClear();};
  skyPill.append(go,x);document.body.append(skyPill);skyUpdate(s);
  skyMini=setTimeout(()=>{if(skyPill)skyPill.classList.add("mini");},12000);}
function skyUpdate(s){skyCur=s;if(!skyPill)return;const go=skyPill.firstChild;go.innerHTML=skyIcon(s);const t=el("span","sky-t",skyText(s));go.append(t);go.setAttribute("aria-label",skyText(s));
  const dim=skyEl&&skyEl.querySelector(".sky-dim"),co=skyEl&&skyEl.querySelector(".sky-corona");
  if(dim)dim.style.opacity=s.tot?.62:(.5*Math.pow(s.obsc,1.6)).toFixed(3);if(co)co.hidden=!s.tot;}
function skyMeteor(delay){const W=innerWidth,H=innerHeight,a=(22+Math.random()*20)*Math.PI/180,L=90+Math.random()*130;
  return {x:W*(.15+Math.random()*1),y:H*(-.05+Math.random()*.45),dx:-Math.cos(a),dy:Math.sin(a),L,v:.55+Math.random()*.5,dur:650+Math.random()*500,t0:performance.now()+delay};}
function skyDraw(t){if(!skyCtx){skyRaf=0;return;}skyCtx.clearRect(0,0,innerWidth,innerHeight);
  skyM=skyM.filter(m=>t-m.t0<m.dur);
  for(const m of skyM){const p=(t-m.t0)/m.dur;if(p<0)continue;const hx=m.x+m.dx*m.v*m.dur*p,hy=m.y+m.dy*m.v*m.dur*p,len=m.L*Math.min(1,p*2.2),tx=hx-m.dx*len,ty=hy-m.dy*len,al=Math.sin(Math.PI*p);
    const g=skyCtx.createLinearGradient(tx,ty,hx,hy);g.addColorStop(0,"rgba(255,236,200,0)");g.addColorStop(1,`rgba(255,240,210,${al.toFixed(3)})`);
    skyCtx.shadowColor="rgba(90,55,201,.55)";skyCtx.shadowBlur=6;skyCtx.strokeStyle=g;skyCtx.lineWidth=1.7;skyCtx.lineCap="round";
    skyCtx.beginPath();skyCtx.moveTo(tx,ty);skyCtx.lineTo(hx,hy);skyCtx.stroke();}
  skyCtx.shadowBlur=0;
  if(skyM.length)skyRaf=requestAnimationFrame(skyDraw);else{skyRaf=0;skyCtx.clearRect(0,0,innerWidth,innerHeight);}}
function skySpawn(){skyTm=0;if(!skyCur||skyCur.k!=="m"||document.hidden||skyStill())return;
  skyM.push(skyMeteor(0));if(Math.random()<.25)skyM.push(skyMeteor(180+Math.random()*300));
  if(!skyRaf)skyRaf=requestAnimationFrame(skyDraw);skyTm=setTimeout(skySpawn,900+Math.random()*2800);}
function skyTick(){const s=skyNow();
  if(!s||store.get("ufuq-sky-off","")===s.id){if(skyCur)skyClear();return;}
  if(!skyCur||skyCur.id!==s.id||skyCur.k!==s.k)skyBuild(s);else skyUpdate(s);
  if(s.k==="m"&&!skyTm&&!document.hidden)skyTm=setTimeout(skySpawn,1500);}
function skyStart(){skyTick();setInterval(()=>{if(!document.hidden)skyTick();},15000);
  addEventListener("resize",skySize);
  document.addEventListener("visibilitychange",()=>{if(document.hidden){clearTimeout(skyTm);skyTm=0;cancelAnimationFrame(skyRaf);skyRaf=0;skyM=[];if(skyCtx)skyCtx.clearRect(0,0,innerWidth,innerHeight);}else skyTick();});}
skyStart();
'''

FOOT_OLD='الإصدار 2.6.5 · آخر تحديث 13 ديسمبر 2026'
FOOT_NEW='الإصدار 2.7 · آخر تحديث 13 ديسمبر 2026'
CL_OLD='const CHANGELOG=[\n {v:"2.6",'
CL_NEW='const CHANGELOG=[\n {v:"2.7",date:"2026-12-13",title:"أسرار أعمق",items:[\n   "في أفق أسرار جديدة مخفية، أعمق من المفاجآت السبع. بعضها في أماكن لم تفكر فيها، وبعضها لا يظهر إلا في ليالٍ معينة من السنة… ابحث عنها."]},\n {v:"2.6",'

edit('src/ai-horizon.html',[
 ('</style>',CSS) if False else ('\n</style>\n','\n'+CSS+'\n') ,
 (EGG_EV_OLD,EGG_EV_NEW),(SHOW_OLD,SHOW_NEW),(PROG_OLD,PROG_NEW),
 (ANCHOR_SILK,SEC_JS+ANCHOR_SILK),
 (STARS_OLD,STARS_NEW),(ASK_OLD,ASK_NEW),(ASK_EV_OLD,ASK_EV_NEW),
 (ANCHOR_JUP,SQ_JS+ANCHOR_JUP),
 (PLUTO_OLD,PLUTO_NEW),(VAULT_OLD,VAULT_NEW),
 ('\nroute();\n</script>',SKY_JS+'\nroute();\n</script>'),
 (FOOT_OLD,FOOT_NEW),(CL_OLD,CL_NEW),
])

edit('src/en/overrides.js',[
 ('function eggDoor(){}\n','function eggDoor(){}\n/* the deeper secrets (2.7) are Arabic too: no secret answers, no sky nights, no binary stars */\nfunction secretAsk(){return false;}\nfunction skyStart(){}\nfunction binOn(){return false;}\nfunction plutoEgg(){}\nfunction secBin(){}\n'),
])
print("ok")
