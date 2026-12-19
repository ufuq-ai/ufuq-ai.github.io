/* ===== 3.9 «أفق يسولف أكثر» =====
   كان أفق يعرف «شكرًا» وحدها، فإذا كتب الزائر «تمام شكرا» أو «حلو» أو «واو» ظنها سؤالًا ولم يجده، ونسي السؤال الذي قبلها.
   صار يقسم كلام الزائر إلى قطع سوالف معروفة (chatParse): سلام، شكر، مدح، دهشة، «تمام»، نعم، لا، ضحك، وداع، اعتذار، زعل من جواب،
   «زهقان»، وأسئلة عن أفق نفسه. القطع تُقطع من أول الكلام وآخره فقط، فـ«اي كوكب أكبر؟» و«صح أن الشمس نجم؟» تبقى أسئلة.
   - إن كان الكلام كله سوالف رد عليها (chatSmall)، ويبني رده على آخر جواب: يقترح سؤالًا قريبًا منه (CHAT.offer)،
     فإذا قال الزائر «اي» أو «نعم» أجابه عنه. و«لا» تُغلق العرض بلطف.
   - إن كان بعدها سؤال («تمام شكرا، وكم عمر القمر؟») يرد بكلمة ثم يجيب السؤال.
   - الردود مكتوبة هنا بأيدينا، وتتبدل بالدور (chV) فلا يكرر الجملة نفسها. ولا يقول أفق في سوالفه معلومة ليست في الموسوعة:
     «زهقان» تأتي بمعلومة من الموسوعة نفسها، و«وضح أكثر» تبسّط الجواب السابق من نصه ومن القاموس.
   - السوالف لا تمسح آخر جواب (CHAT.last)، فـ«حلو» ثم «ليش؟» ما زالت عن الجواب نفسه.
   الحروف هنا بعد التوحيد (chatN): أ=ا، ة=ه، ى=ي. */
const CH_V={};
function chV(k,arr){const i=CH_V[k]=(CH_V[k]||0)+1;return arr[(i-1)%arr.length];}
const CH_NICK="(?:يا (?:افق|حبيبي|حبيب|حبي|غالي|الغالي|رجال|شيخ|صديقي|اخوي|خوي|بطل|البطل|عسل|حلو)|افق|حبيبي|يالغالي|يا الغالي)";
const CH_PIECES=[
 ["bad","غلط|خطا|غلطان|مو صح|مب صح|مو صحيح|ليس صحيحا|ما فهمتني|مافهمتني|ما فهمت علي|ما فهمت قصدي|مو هذا قصدي|مو هذا|مب هذا|مو قصدي|ما قصدت كذا|ما قصدت هذا|مو كذا|غبي|انت غبي|ما تفهم|ماتفهم|ما تعرف شي|ما تعرف شيء|سيء|ما عجبني|ماعجبني|مو مفيد|ما افدتني|ما جاوبت|ما جاوبتني|ما جاوبت سوالي|جوابك غلط|الجواب غلط|كلام فاضي|خربان"],
 ["thanks","شكرا(?: لك| جزيلا| كثير| كثيرا| مره| والله| وايد| حيل| من القلب)*|شكرن|شكرًا|مشكور(?:ه|ين)?|تسلم(?:ين|ون)?(?: يدك| يمينك| ايدك| يداك| الايادي)?|يسلمو|يسلموا|يعطيك(?: الف)? العافيه|الله يعطيك(?: الف)? العافيه|جزاك الله(?: كل)? خير(?:ا)?|الله يجزاك(?: كل)? خير|الله يسعدك|الله يوفقك|الله يحفظك|ما قصرت|ماقصرت|ما تقصر|ما قصرتو|thanks(?: a lot)?|thank you(?: so much)?|thx|ty|ثانكس|ثانكيو|ميرسي|merci"],
 /* «هاي» و«great» تبدأ بها أسماء أيضًا («هاي رايز»، «Great Red Spot»): تُقطع من أول السؤال فقط إن لم يبقَ بعدها شيء */
 ["hi2","هاي|هلو|hi|hey|hello"],
 ["praise2","nice|cool|great|amazing|awesome|perfect|wow"],
 ["hi",CH_HI.source.slice(1,CH_HI.source.length-7).replace("|هاي|هلو|","|").replace("|hi|hello|hey)",")")],
 ["self","(?:انت|انتا|انتي) (?:ذكي|ذكيه|شاطر|شاطره|رهيب|رهيبه|حلو|مبدع|عبقري|فنان|كفو|اسطوره|جميل|رائع|بطل)"],
 ["praise","حلو(?:ه|ين)?|حلوو+|رهيب(?:ه)?|روعه|رائع(?:ه)?|جميل(?:ه)?|ابداع|مبدع|كفو(?: والله)?|كفوو+|يا سلام|ياسلام|ممتع(?:ه)?|خطير(?:ه)?|فنان|احسنت|عظيم|مذهل(?:ه)?|اسطوري|اسطوره|جبار|ممتاز(?:ه)?|نايس|ما شاء الله|ماشاء الله|تبارك الله|يعطيك ربي|معلومه حلوه|معلومه رهيبه|معلومه جميله"],
 ["wow","و+ا+و+|وو+اه|wow|سبحان الله|يا الله|ياالله|معقول|ما توقعت|ماتوقعت|مستحيل|لا يكون|يا ساتر|اوه+|او+و+|يمه|يمّه|جد|بجد|ما كنت اعرف|ماكنت اعرف|ما كنت ادري|ماكنت ادري|اول مره اعرف|اول مره اسمع|عجيب(?:ه)?|غريب(?:ه)?"],
 ["yes","اي|ايه|ايوه|ايوا|اكيد|نعم|يب|يس|yes|yeah|yep|ابي|ابغى|ابغي|ودي|هات|هاتها|يلا|يالله|تفضل|طبعا|ليش لا|اوكي ابي|ايه ابي|اي ابي"],
 ["no","لا|لاء|لا لا|ما ابي|مابي|ما ابغى|مابغى|ما ودي|مو لازم|no|nope|خلاص بس|بس خلاص|لا خلاص|لا شي|ولا شي|ولاشي|مو الحين"],
 ["ack","تمام(?: التمام)?|تم|اوك|اوكي|اوكيه|اوكاي|ok|okay|okey|k|ماشي|زين|طيب|طيب طيب|فهمت(?: عليك)?|فهمتها|فهمته|فهمتك|ا+ها+|اه+|اها|واضح|وصلت|وصلت الفكره|مفهوم|عرفت|حسنا|جيد|good|got it|i see|alright|صح|صحيح|خلاص|كذا|كذا يعني|اوكي فهمت"],
 ["laugh","(?:ه){3,}|(?:ها){2,}|(?:هه)+|خ{3,}|ض{3,}|lol|lmao|هههه+"],
 ["bye","مع السلامه|باي|باي باي|bye|في امان الله|فمان الله|في حفظ الله|تصبح علي خير|تصبحون علي خير|نشوفك|اشوفك|يلا باي|اشوفك بعدين|سلام عليكم وداعا|وداعا"],
 ["sorry","اسف|اسفه|سوري|sorry|معليش|معلش|المعذره"],
 ["bored","زهقان(?:ه)?|طفشان(?:ه)?|طفش|طفشت|مليت|ملل|زهقت|سولف(?: معي| لي)?|سوالف|نسولف|خلنا نسولف|قول(?: لي)? شي|قل(?: لي)? شي|قول(?: لي)? شيء|قل(?: لي)? شيئا|قول معلومه|قل معلومه|عطني معلومه|اعطني معلومه|ابي معلومه|ابغى معلومه|فاجئني|معلومه عشوائيه|معلومه غريبه|علمني شي|علمني شيء|وش عندك|ايش عندك|وش الجديد|عطني شي ممتع|شي ممتع|surprise me|tell me something|random fact|اي معلومه|معلومه"],
 ["age","كم عمرك|عمرك كم|متى انولدت|متى ولدت|متى سووك|متى انصنعت|كم صار لك"],
 ["maker","(?:مين|من) (?:سواك|صنعك|برمجك|صممك|سوا الموقع|سوى الموقع|صاحب الموقع|صنع الموقع|سوا افق|سوى افق|عملك|طورك)"],
 ["where","وين(?: انت| ساكن| تسكن| تعيش)|وينك(?: ساكن| تسكن| عايش| انت)?|اين تعيش|اين تسكن|وين عايش"],
 ["likes","(?:وش|ايش|شو|ماذا) (?:تحب|حبيت|هوايتك|هواياتك|يعجبك)|(?:وش|ايش) اكثر شي تحبه|(?:وش|ايش) (?:اكثر|افضل) شي (?:تحب|يعجبك)(?: في الفضاء)?"],
 ["love","احبك|احبك يا افق|حبيتك|افديك|فديتك"],
 ["opinion","(?:وش|ايش|شو|ما) رايك|رايك ايش|رايك وش|وش رايك انت"],
 ["fine","الحمد لله|الحمدلله|بخير|انا بخير|بخير وانت|تمام الحمد لله|زين الحمد لله|بخير الحمد لله|كويس|تمام وانت|زين وانت|i m fine|fine"],
 ["how","كيف الحال|كيف حالك|كيفك|كيف انت|شلونك|شخبارك|وش اخبارك|اخبارك|عساك طيب|عساك بخير|علومك|وش علومك|how are you"],
 ["you","انت|انتي|انتا|انت كيفك|انت شلونك|انت بخير"],
 ["nick",CH_NICK],
 ["filler","والله|بس|لكن|بالمره|مره|جدا|حيل|وايد|كثير|ترا|ترى|اصلا|اقول|طيب يا|اها طيب"]];
const CH_PS=CH_PIECES.map(([k,s])=>[k,new RegExp("^(?:و ?)?(?:"+s+")(?: "+CH_NICK+")?(?= |$)"),new RegExp("(?:^| )(?:و ?)?(?:"+s+")(?: "+CH_NICK+")?$")]);
/* قطع لا تُقطع من أول سؤال: «اي كوكب أكبر» و«صح أن الشمس نجم» و«لا يوجد…» و«بس ليش…» أسئلة، والقطعة نفسها جزء منها */
const CH_HEADONLY=new Set(["yes","no","ack","filler","fine","opinion","wow","bored","age","where","likes","you","bye","hi2","praise2"]);
/* ومن آخر الكلام لا يُقطع إلا الشكر والضحك والاعتذار والوداع والنداء: «هل الثقب الأسود خطير» سؤال، و«خطير» فيه ليست مدحًا */
const CH_TAIL=new Set(["thanks","laugh","bye","nick"]);
const CH_SAFEHEAD=/^(?:تمام|اوك|اوكي|اوكيه|ok|okay|ماشي|زين|طيب|فهمت|اها|واضح|حسنا|طيب طيب|والله)$/;
/* تحليل بلا أثر: يرجع قطع السوالف وما بقي من الكلام. يستعمله العرض أيضًا ليعرف أن الرد سوالف فيختصر «يقرأ سؤالك…» */
function chatParse(q){
  const raw=String(q).trim(),n=chatN(raw);
  if(!n){if(!raw)return {got:[],rest:""};
    if(/[\u{1F602}\u{1F923}\u{1F606}\u{1F604}\u{1F601}\u{1F605}\u{1F639}]/u.test(raw))return {got:["laugh"],rest:"",emo:1};
    if(/[\u{1F62E}\u{1F631}\u{1F92F}\u{1F633}\u{1F440}]/u.test(raw))return {got:["wow"],rest:"",emo:1};
    if(/[\u{1F44D}\u{1F44C}\u{2705}\u{1F197}]/u.test(raw))return {got:["ack"],rest:"",emo:1};
    if(/[\u{2764}\u{1F49C}\u{1F49B}\u{1F499}\u{1F49A}\u{1F5A4}\u{1F90D}\u{1F60D}\u{1F970}\u{1F525}\u{1F44F}\u{1F929}\u{2728}\u{1F31F}\u{2B50}\u{1F64F}]/u.test(raw))return {got:["praise"],rest:"",emo:1};
    return /\p{Extended_Pictographic}/u.test(raw)?{got:["ack"],rest:"",emo:1}:{got:[],rest:""};}
  const got=[];let s=n,head="",tail=0;
  /* من الأول: قطعة تامة، أو قطعة تتبعها قطعة أخرى، أو «تمام/طيب…» قبل سؤال */
  for(let moved=true;s&&moved;){moved=false;
    for(const [k,re] of CH_PS){const m=s.match(re);if(!m)continue;const after=s.slice(m[0].length).trim();
      const next=after&&!chatParse(after).rest;
      if(!after||next||!CH_HEADONLY.has(k)||CH_SAFEHEAD.test(m[0].replace(/^و ?/,"").trim())){got.push(k);head=(head+" "+s.slice(0,s.length-after.length)).trim();s=after;moved=true;break;}}}
  /* من الآخر: «كم عمر القمر شكرا» */
  for(let moved=true;s&&moved;){moved=false;
    for(const [k,,re] of CH_PS){if(!CH_TAIL.has(k))continue;const m=s.match(re);if(m&&m.index>0){got.push(k);tail+=m[0].trim().split(" ").length;s=s.slice(0,m.index).trim();moved=true;break;}}}
  return {got,rest:s,head,tail};}
const CH_SOFT=new Set(["filler","nick"]);
const chatIsSmall=q=>{const p=chatParse(q);return p.got.some(k=>!CH_SOFT.has(k))&&!p.rest;};
/* نص الزائر نفسه بعد قطع السوالف من أوله وآخره (حتى يقرأه «المخ الصغير» كما كُتب)، وإلا النص الموحّد */
function chatRestRaw(raw,P){let r=P.head?chatRest(raw,P.head):raw;if(r==null)return P.rest;
  if(P.tail){const ws=r.split(/\s+/);for(let k=P.tail;k<=P.tail+2&&k<ws.length;k++){const c=ws.slice(0,ws.length-k).join(" ");if(chatN(c)===P.rest)return c.replace(/[\s،,.!؟?:؛\-…]+$/,"");}return P.rest;}
  return chatN(r)===P.rest?r:P.rest;}
/* السؤال التالي الذي يقترحه أفق: أقرب معلومة للجواب السابق لم تُعرض بعد، ثم جاراتها في قسمها، وإلا معلومة من أي مكان */
function chatNext(n){const L=CHAT.last,seen=CHAT.seen,out=[],ok=e=>e&&!seen.has(e.id)&&!out.includes(e)&&(!L||e!==L.e)&&e.t.length<=70;
  if(L&&L.e){L.rel.forEach(e=>ok(e)&&out.push(e));
    const sib=KB.filter(e=>e.c===L.e.c),i=sib.indexOf(L.e);
    for(let d=1;out.length<n&&d<sib.length;d++)[sib[i+d],sib[i-d]].forEach(e=>out.length<n&&ok(e)&&out.push(e));}
  const pool=KB.filter(e=>e.c!=="glossary"&&e.t.length<=45);
  for(let g=0;out.length<n&&g<pool.length;g++){const e=pool[(CH_V.pool=(CH_V.pool||0)+7)%pool.length];if(ok(e))out.push(e);}
  /* ما يذكر موضوع الجواب السابق أولًا */
  if(L&&L.subj)out.sort((a,b)=>chatAbout(b,L.subj)-chatAbout(a,L.subj));
  return out.slice(0,n);}
/* موضوع آخر جواب بكلمة يفهمها الزائر: الجرم، أو المصطلح، أو لا شيء */
function chatTopic(){const L=CHAT.last;if(!L||!L.e)return "";if(L.subj&&L.subj.ent)return L.subj.ent;const f=chatEntIn(L.e.t);if(f)return f.e;
  return L.e.c==="glossary"?"«"+L.e.t+"»":"";}
/* يعرض سؤالًا قريبًا: يحفظه في CHAT.offer، فـ«اي» تجيبه */
function chatOffer(kind){const nx=chatNext(3);if(!nx.length){CHAT.offer=null;return {text:"",chips:[]};}
  CHAT.offer=nx[0];CHAT.offerTurn=CHAT.turn;const t0=nx[0].t.replace(/[؟?]+$/,""),t=/[«»]/.test(t0)?t0:"«"+t0+"»",L=CHAT.last,tp=L&&L.subj&&!chatAbout(nx[0],L.subj)?"":chatTopic();
  const lines=L&&L.e?(tp?["وبما أننا نتحدث عن "+tp+"، هل تحب أن تعرف: "+t+"؟","وعندي سؤال قريب من "+tp+" قد يعجبك: "+t+". أجيبك عنه؟","نكمل عن "+tp+"؟ مثلًا: "+t+"؟"]
      :["وعندي سؤال قريب قد يعجبك: "+t+". أجيبك عنه؟","هل تحب أن نكمل؟ مثلًا: "+t+"؟","وهذا سؤال قريب من سؤالك: "+t+". أجيبك عنه؟"])
    :["هل عندك سؤال عن الفضاء؟ جرّب مثلًا: "+t+"؟","ماذا تحب أن تعرف؟ عندي مثلًا: "+t+"؟"];
  return {text:chV("offer"+(kind||""),lines),chips:nx.map(e=>e.t),offer:1};}
/* عمر أفق بالأيام من أول ملف (12 نوفمبر 2026) */
const chatAge=()=>Math.max(1,Math.floor((Date.now()-Date.UTC(2026,10,12))/864e5));
function chatSmall(q){
  const raw=String(q).trim(),n=chatN(raw),nm=CHAT.name?" يا "+CHAT.name:"",L=CHAT.last;
  /* «صحيح؟» و«اكيد؟» بعد جواب تسأل عن مصدره (chatFollow)، لا موافقة */
  if(/[؟?]\s*$/.test(raw)&&CH_SURE.test(n))return null;
  /* «اسمي خالد» */
  let m=n.match(/^(?:(?:ال)?سلام عليكم |هلا |مرحبا |اهلا )?(?:انا )?اسمي ([\p{L}]{2,15})$/u);
  if(m){CHAT.name=raw.split(/\s+/).pop().replace(/[^\p{L}]/gu,"").slice(0,15)||m[1];
    const o=chatOffer("name");return {reply:"تشرّفنا بمعرفتك يا "+CHAT.name+"! 👋 ماذا تحب أن تعرف عن الفضاء؟",chips:o.chips,offer:1};}
  /* «من أنت؟» و«كيف تشتغل؟» */
  if(/^(?:(?:انت|انتا|انتي) (?:مين|من|وش|ايش|منو|شنو)|(?:مين|من|وش|ايش|شنو|منو|ما) (?:انت|انتا|انتي|اسمك|هو اسمك)|عرف(?:نا|ني)? (?:بنفسك|عن نفسك)|(?:وش|ايش|شنو|ماذا) (?:تقدر|تستطيع|تعرف) (?:تسوي|ان تفعل|تفعل)|(?:هل )?(?:انت|انتا|انتي) (?:ذكاء اصطناعي|روبوت|بوت|انسان|حقيقي)|كيف (?:تشتغل|تعمل)(?: يا افق)?)(?: يا افق)?$/.test(n)){
    const k=KB_BY_ID.K187;
    return {reply:"أنا «أفق»، مساعد هذه الموسوعة. أجيب من "+arN(KN,W_INFO)+" موثقة و"+arN(KB.length-KN,["مصطلح واحد","مصطلحين","مصطلحات","مصطلحًا"])+"، ولكل معلومة مصدر تفتحه بنفسك، ولا أؤلف جوابًا من عندي."
      +(MINI_URL?" وإذا لم أفهم سؤالك من كلماته، يفكّر «مخي الصغير» في معناه.":"")+" وأحب السوالف أيضًا، فقل لي «زهقان» وأعطيك معلومة 😄",chips:k?[k.t]:[]};}
  const P=chatParse(raw),got=P.got.filter(k=>!CH_SOFT.has(k)).map(k=>k==="hi2"?"hi":k==="praise2"?"praise":k),has=k=>got.includes(k);
  if(!got.length)return null;
  /* سوالف ثم سؤال: كلمة قصيرة ثم الجواب */
  if(P.rest){if(!P.rest.replace(/\s/g,"").length)return null;
    const lead=has("hi")?(/سلام/.test(n)?"وعليكم السلام"+nm+"! 👋":"أهلًا"+nm+"! 👋")+(has("how")?" بخير، شكرًا لسؤالك.":""):has("how")?"بخير، شكرًا لسؤالك 😊":has("thanks")?"العفو"+nm+"! 🌟":has("praise")||has("self")?"يسعدني ذلك"+nm+" 😊":has("sorry")?"لا عليك"+nm+" 😊":"";
    /* «تمام شكرا، وكم عمر القمر؟»: الواو هنا تصل الكلام بما قبله، وليست جزءًا من السؤال */
    let rest=chatRestRaw(raw,P);const w0=rest.split(/\s+/)[0]||"";
    if(/^و(?:كم|متي|ليش|ليه|لماذا|كيف|وش|ايش|هل|ما|ماذا|اين|وين|مين|من|اي|عندي|ابي|ابغي|ودي|سوال)$/.test(knorm(w0)))rest=rest.slice(1);
    return {lead,rest};}
  const off=()=>chatOffer(),withOffer=(t,kind)=>{const o=chatOffer(kind);return {reply:t+(o.text?" "+o.text:""),chips:o.chips,offer:o.offer};};
  const hi=has("hi")?(/سلام/.test(n)?"وعليكم السلام":"أهلًا وسهلًا")+nm+"! 👋 ":"";
  const wasHow=CHAT.asked==="how";CHAT.asked="";
  const fresh=CHAT.offer&&CHAT.offerTurn>=CHAT.turn-1;
  if(has("bad")){CHAT.offer=null;
    if(L&&L.e){const ch=L.rel.length?L.rel.map(e=>e.t):chatNext(3).map(e=>e.t);
      return {reply:chV("bad",["آسف"+nm+" إن جوابي لم يكن ما تقصده 🙏","معك حق"+nm+"، يبدو أني فهمت سؤالك خطأ 🙏"])+" أنا أبحث في نصوص الموسوعة فقط، وأحيانًا أخطئ في فهم السؤال. جرّب أن تكتبه بكلمات أخرى، أو اختر ما يقرب منه. وإن رأيت خطأ في المعلومة نفسها، فمصدرها مذكور تحت الجواب لتتأكد منه.",chips:ch};}
    return {reply:"آسف"+nm+" 🙏 أنا أبحث في نصوص الموسوعة فقط، وأحيانًا لا أفهم السؤال. جرّب أن تكتبه بكلمات أخرى، مثل:",chips:chatPicks(3)};}
  if(has("bye")){CHAT.offer=null;const tp=chatTopic();
    return {reply:(has("thanks")?"العفو"+nm+"، و":"")+(has("thanks")?"في أمان الله! 🌙":"في أمان الله"+nm+"! 🌙")+(tp?" استمتعت بالحديث معك عن "+tp+".":"")+" ارجع إليّ متى خطر ببالك سؤال عن السماء."};}
  if(wasHow&&(has("fine")||has("ack"))&&!has("thanks")&&!has("praise"))return withOffer(hi+"الحمد لله، دمت بخير"+nm+" 😊","fine");
  if(fresh&&!has("no")&&!has("thanks")&&got.every(k=>k==="yes"||k==="ack"))return {act:"yes"};
  if(has("no")){const o=CHAT.offer;CHAT.offer=null;
    return {reply:has("thanks")?"العفو"+nm+"! 🌙 وأنا هنا متى خطر ببالك سؤال عن السماء.":o?chV("no",["تمام"+nm+"، كما تحب 👍","لا بأس"+nm+" 👍"])+" وأنا هنا متى خطر ببالك سؤال آخر.":"تمام"+nm+" 👍 اسألني متى شئت."};}
  if(has("you")&&!has("how"))got.push("how");
  if(has("how")){const o=chatOffer("how");CHAT.asked="how";return {reply:hi+chV("how",["بخير، والسماء صافية عندي 😄 وأنت"+nm+"؟","بأفضل حال، ما دام عندي "+arN(KN,W_INFO)+" أسولف عنها 😄 وأنت"+nm+"؟"]),chips:o.chips,offer:o.offer};}
  if((has("fine")||wasHow&&has("ack"))&&!has("thanks")&&!has("praise"))return withOffer(hi+"الحمد لله، دمت بخير"+nm+" 😊","fine");
  if(has("bored"))return {act:"fact"};
  if(has("age")){const d=chatAge();return withOffer("بدأتُ ملفًا كتبه خالد وتركي يوم 12 نوفمبر 2026، فعمري الآن "+arN(d,["يوم واحد","يومان","أيام","يومًا"])+" فقط 🐣 صغير، لكني أعرف عن نجوم عمرها مليارات السنين.","age");}
  if(has("maker")){const k=KB_BY_ID.K187;return {reply:"صنعني فريق «أفق الذكاء»: خالد يزيد العنزي وتركي عبدالكريم الدغيمان 💜 بدأنا ملفًا صغيرًا في نوفمبر 2026، وكبرت الموسوعة معهم إصدارًا بعد إصدار.",chips:k?[k.t]:[]};}
  if(has("where"))return withOffer("أعيش داخل متصفحك 😄 أبحث في الموسوعة على جهازك نفسه، فسؤالك لا يخرج منه.","where");
  if(has("likes")){const bh=kbPick(searchKB("ما هو الثقب الأسود"));CHAT.offer=bh?bh.e:null;
    return {reply:"أحب كل ما في السماء، لكن الثقوب السوداء لها جاذبية خاصة عندي… حرفيًا 😄"+(bh?" أحكي لك عنها؟":""),chips:bh?[bh.e.t]:chatPicks(2),offer:!!bh};}
  if(has("love"))return withOffer("وأنا أحب كل من يسأل عن السماء 💜","love");
  if(has("opinion"))return withOffer("رأيي؟ أنا أعرض ما في الموسوعة مع مصدره، والحكم لك 😄","opinion");
  if(has("self"))return withOffer(chV("self",["شكرًا"+nm+"! 😊 لكن الذكاء الحقيقي عند العلماء الذين رصدوا وقاسوا، أنا أبحث في ما كتبوه فقط.","كلامك يرفع معنوياتي إلى المدار"+nm+" 🚀"]),"self");
  if(has("sorry"))return withOffer(hi+"لا عليك أبدًا"+nm+" 😊","sorry");
  if(has("thanks")){const T=L&&L.no&&!L.e?"العفو"+nm+"! وآسف أني لم أجد جواب سؤالك الأخير.":chV("thanks",["العفو"+nm+"! 🌟","على الرحب والسعة"+nm+" 😊","بكل سرور"+nm+"!","شكرًا لك أنت على السؤال"+nm+" 💜"]);
    return withOffer(hi+(has("praise")?chV("thpr",["العفو"+nm+"! ويسعدني أنها أعجبتك 🤩","بكل سرور"+nm+"! ويسعدني أنها أعجبتك ✨"]):T),"thanks");}
  if(has("praise"))return withOffer(hi+chV("praise",["يسعدني أنها أعجبتك"+nm+"! 🤩","أليس الكون مدهشًا؟ ✨","والفضل لمن رصدوا وقاسوا وكتبوا 🔭"]),"praise");
  if(has("wow"))return withOffer(hi+chV("wow",["صحيح، الكون لا يتوقف عن إدهاشنا 🤯","وأنا أنبهر بها كل مرة ✨","هذا شعور كل من يتأمل السماء 🌌"]),"wow");
  if(has("laugh"))return withOffer(hi+chV("laugh",[CH_LAUGH,"😄 يسعدني أنك مستمتع"+nm+"!"]),"laugh");
  if(has("hi")){const o=chatOffer("hi");return {reply:hi+"أنا أفق، مساعد هذه الموسوعة. اسألني عن النجوم والكواكب والفضاء"+(o.text?"، أو جرّب:":"."),chips:o.chips,offer:o.offer};}
  if(has("ack")||has("yes")||has("fine")){
    if(L&&L.no&&!L.e){const o=chatOffer("ack0");return {reply:"تمام"+nm+" 👍 جرّب أن تسأل بكلمات أخرى، أو اختر من هذه:",chips:o.chips,offer:o.offer};}
    return withOffer(chV("ack",["تمام"+nm+" 👍","جميل!","ممتاز"+nm+"!"]),"ack");}
  return null;
}
