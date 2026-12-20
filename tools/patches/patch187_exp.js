/* ===== 3.13 «قاعة التجارب» (20 ديسمبر 2026)، بطلب خالد: «خل ناخذ افكار من الموقع هذاك بس مو ألعاب اشياء ثانيه ... خلها فنااانه، نفس المستوى».
   من مختبر العلوم العربي أخذنا أفكارًا غير الألعاب، لا شكلها ولا نصوصها: الجدول الدوري التفاعلي (صار جدولًا لأصول العناصر في الكون)،
   والتجارب الموجهة بالاستقصاء (توقّع ثم جرّب ثم اكتشف)، والسؤال بعد كل تجربة مع شرح الجواب، و«ورقة النتائج» التي تُطبع (صارت «دفتر المختبر»)،
   والمساعد الذي يربط الجواب بتجربة (صار رابطًا تحت إجابات «اسأل أفق»). ومن قائمة تجاربه الفلكية اخترنا أربعًا: أطوار القمر، وألوان النجوم وأحجامها،
   ومبدأ الثقب الأسود، والتلسكوب. والحسابات كلها في patch187_models.js ويختبرها tools/tests/exp.js، والواجهة يختبرها tools/tests/exp_ui.js. */
const XP_KEY="ufuq-xp";let XP=null;
function xpLoad(){const d=store.get(XP_KEY,null)||{};return Object.assign({d:{},p:{},m:{},t:{},seen:{}},d);}
function xpSave(){store.set(XP_KEY,XP);}
const XP_RM=()=>matchMedia("(prefers-reduced-motion: reduce)").matches;
const xpFmt=(v,d)=>Number(v).toLocaleString("en-US",{maximumFractionDigits:d==null?0:d,minimumFractionDigits:0});

/* ---------- التجارب واكتشافاتها: توقّع، ثم جرّب، ثم اكتشف ---------- */
const XP_LIST=[
 {k:"elements",t:"من أين جاءت ذرّاتك؟",tag:"كيمياء الكون",lvl:"سهلة",min:"5 دقائق",
  d:"جدول دوري كامل لأصل كل عنصر: أيها صنعه الانفجار العظيم، وأيها صنعته النجوم وهي تموت، وأيها خرج من اصطدام نجمين نيوترونيين.",
  lede:"كل ذرة في جسمك أقدم من الأرض نفسها. هذا جدول ناسا لأصول العناصر، مرسومًا من جديد: المس أي عنصر لتعرف أين صُنع، أو اختر مصدرًا لترى كل ما صنعه.",
  ask:["K352","K353","K249","K247"],
  disc:[
   {q:"الهيدروجين موجود في كل جزيء ماء في جسمك. أين صُنع؟",ch:["في قلب الشمس","في الانفجار العظيم","في مختبرات العلماء"],ok:1,
    try:"المس الهيدروجين (H)، أول عنصر في الجدول.",test:S=>S.sel==="H",
    res:"صنعه الانفجار العظيم في الدقائق الأولى من عمر الكون، ولا تصنع أي عملية طبيعية أخرى كميات كبيرة منه. فالماء الذي تشربه اليوم فيه ذرات عمرها نحو 13.8 مليار سنة.",m:()=>"الهيدروجين: الانفجار العظيم"},
   {q:"الحديد في دمك يحمل الأكسجين إلى خلاياك. من صنع معظمه؟",ch:["نجم مثل الشمس مات بهدوء","قزم أبيض انفجر","أشعة كونية اصطدمت بالذرات"],ok:1,
    try:"المس الحديد (Fe) في الصف الرابع.",test:S=>S.sel==="Fe",
    res:"مصدره الأساسي انفجار الأقزام البيضاء: قلب نجم ميت يسحب المادة من نجم مرافق حتى ينفجر مستعرًا أعظم من النوع Ia. وفي الصف نفسه ستة عناصر أخرى من المصدر نفسه، من التيتانيوم إلى النيكل.",m:()=>"الحديد: أقزام بيضاء تنفجر"},
   {q:"الذهب في الخواتم. أين صُنع؟",ch:["في انفجار نجم ضخم","في اندماج نجمين نيوترونيين","في الانفجار العظيم"],ok:1,
    try:"المس الذهب (Au) في الصف السادس.",test:S=>S.sel==="Au",
    res:"صُنع في اندماج نجمين نيوترونيين، وهي أقوى «مصانع» العناصر الثقيلة. ورصد العلماء أحدها مباشرة عام 2017 بموجات الجاذبية والضوء معًا. وهذا المصدر وحده صنع "+xpElCount("ns")+" عنصرًا في الجدول، كليًا أو مناصفة.",m:()=>"الذهب: اندماج نجمين نيوترونيين"}]},
 {k:"moon",t:"أطوار القمر",tag:"الأرض والقمر",lvl:"سهلة",min:"5 دقائق",
  d:"حرّك القمر حول الأرض وانظر إليه من فوق ومن الأرض معًا: لماذا يتغير شكله، ومتى يطلع، ولماذا الشهر الهجري أطول من دورته حول الأرض.",
  lede:"الشمس تضيء نصف القمر دائمًا. ما يتغير هو مقدار ما نراه من هذا النصف. حرّك القمر في مداره، وشاهد شكله يتغير في سماء الأرض.",
  ask:["K8","K357","K359","K324","K7"],
  disc:[
   {q:"متى نرى البدر؟",ch:["حين يكون القمر بين الأرض والشمس","حين تكون الأرض بين الشمس والقمر","حين يكون القمر بجانب الأرض بزاوية قائمة"],ok:1,
    try:"اسحب القمر في مداره حتى يصير بدرًا.",test:S=>S.e>=176&&S.e<=184,
    res:"في البدر تكون الأرض بين الشمس والقمر تقريبًا، فنرى نصفه المضاء كله. ولهذا يطلع البدر مع غروب الشمس ويغيب مع شروقها. ولا يحدث الخسوف كل شهر لأن مدار القمر مائل قليلًا، فيمر عادة فوق ظل الأرض أو تحته.",m:S=>"البدر: الجزء المضاء "+Math.round(xpLit(S.e)*100)+"%"},
   {q:"في التربيع الأول، كم نرى من وجه القمر مضاءً؟",ch:["ربعه","نصفه","كله"],ok:1,
    try:"حرّك القمر إلى ربع مداره بعد المحاق، حتى يصير «التربيع الأول».",test:S=>S.e>=86&&S.e<=94,
    res:"نرى نصف قرصه مضاءً. اسمه «تربيع» لأن القمر قطع ربع مداره، لا لأننا نرى ربعه. فنحن نرى نصف النصف المضاء، وهو نصف القرص المواجه لنا. ويطلع قرب الظهر ويغيب قرب منتصف الليل.",m:S=>"التربيع الأول: الجزء المضاء "+Math.round(xpLit(S.e)*100)+"%"},
   {q:"يدور القمر حول الأرض في 27.3 يومًا، فلماذا يطول الشهر الهجري إلى 29.5 يومًا؟",ch:["لأن القمر يبطئ في آخر الشهر","لأن الأرض تتحرك حول الشمس في الأثناء","لأن التقويم يقرّب الأيام"],ok:1,
    try:"اضغط «لماذا 29.5 يومًا؟» وتابع الشهر حتى آخره.",test:S=>!!S.month,
    res:"بعد 27.3 يومًا يعود القمر إلى مكانه نفسه بين النجوم، لكن الأرض تكون قد قطعت جزءًا من مدارها حول الشمس، فتغيّرت زاوية الشمس. فيحتاج القمر نحو يومين إضافيين ليعود بين الأرض والشمس، ويبدأ شهر جديد بعد 29.5 يومًا.",m:()=>"الشهر القمري 29.5 يومًا، والدورة 27.3"}]},
 {k:"stars",t:"مختبر النجوم",tag:"النجوم",lvl:"متوسطة",min:"7 دقائق",
  d:"اصنع نجمًا بيدك: سخّنه وبرّده، كبّره وصغّره، وشاهد لونه وطيفه وسطوعه يتغير بقوانين الفيزياء نفسها التي تحكم نجوم السماء.",
  lede:"لون النجم يكشف حرارته، وسطوعه يكشف حرارته وحجمه معًا. غيّر الاثنين، وشاهد طيف ضوئه يتحرك أمامك.",
  ask:["K45","K360","K354","K333"],
  disc:[
   {q:"سخّن النجم إلى 20,000 كلفن أو أكثر. ماذا يحدث للونه؟",ch:["يصير أحمر أكثر","يصير أزرق","لا يتغير لونه، يزيد سطوعه فقط"],ok:1,
    try:"ارفع الحرارة إلى 20,000 كلفن أو أكثر.",test:S=>S.T>=20000,
    res:"كلما سخن الجسم انتقلت ذروة ضوئه إلى موجات أقصر، فصار أزرق. وهذا قانون فين: الذروة تساوي 2,898 ميكرومتر·كلفن مقسومة على الحرارة. فذروة الشمس نحو 500 نانومتر في الضوء المرئي، أما نجم حرارته 20,000 كلفن فذروته نحو 145 نانومتر، في الأشعة فوق البنفسجية التي لا تراها عينك.",m:S=>"عند "+xpFmt(S.T)+" كلفن: اللون "+xpColorName(S.T)+"، والذروة "+xpFmt(xpWien(S.T))+" نانومتر"},
   {q:"ضاعف حرارة الشمس وأبقِ حجمها كما هو. كم مرة يزيد سطوعها؟",ch:["مرتين","4 مرات","16 مرة"],ok:2,
    try:"اجعل نصف القطر 1 (حجم الشمس)، والحرارة نحو 11,500 كلفن، أي ضعف حرارة الشمس. زر «ضعف حرارة الشمس» يساعدك.",test:S=>Math.abs(S.R-1)<=.03&&Math.abs(xpLum(S.R,S.T)/16-1)<=.05,
    res:"16 مرة. فالسطوع يتناسب مع مربع نصف القطر ومع الحرارة مرفوعة للقوة الرابعة (قانون ستيفان-بولتزمان): مضاعفة الحرارة تضرب السطوع في 2×2×2×2. أما مضاعفة نصف القطر فتضربه في 4 فقط.",m:S=>"ضعف حرارة الشمس: السطوع "+xpFmt(xpLum(S.R,S.T),1)+" ضعفًا"},
   {q:"هل تستطيع صنع نجم أبرد من الشمس وأسطع منها 100 مرة؟",ch:["مستحيل، فالأبرد أخفت دائمًا","ممكن إذا كبر حجمه كثيرًا","ممكن إذا صغر حجمه"],ok:1,
    try:"اجعل الحرارة أقل من حرارة الشمس (5,772 كلفن)، والسطوع 100 ضعف أو أكثر.",test:S=>S.T<XP_SUN_T&&xpLum(S.R,S.T)>=100,
    res:"ممكن، والسماء مليئة بأمثلته: العمالقة الحمراء. كل متر مربع من سطحها أبرد وأخفت من سطح الشمس، لكن مساحة سطحها أكبر بآلاف المرات، فمجموع ضوئها أكبر بكثير. وستصير الشمس نفسها عملاقًا أحمر بعد مليارات السنين.",m:S=>"نجم أبرد من الشمس ("+xpFmt(S.T)+" كلفن) وأسطع منها "+xpFmt(xpLum(S.R,S.T))+" ضعفًا، نصف قطره "+xpFmt(S.R,S.R<10?1:0)+" ضعف الشمس"}]},
 {k:"bh",t:"اصنع ثقبًا أسود",tag:"الجاذبية",lvl:"متوسطة",min:"5 دقائق",
  d:"اضغط الأرض أو الشمس حتى تصير ثقبًا أسود، ثم حرّكه أمام النجوم وشاهد جاذبيته تحني ضوءها إلى أقواس وحلقات.",
  lede:"أي جرم يصير ثقبًا أسود لو ضغطناه إلى حجم معين. اختر جرمًا واضغطه، ثم حرّك الثقب الأسود أمام النجوم وشاهد ما تفعله جاذبيته بضوئها.",
  ask:["K355","K234","K235","K227","K236","K36"],
  disc:[
   {q:"لو ضغطنا الأرض كلها حتى صارت ثقبًا أسود، ما حجمها؟",ch:["بحجم ملعب كرة قدم","بحجم بلية زجاجية","بحجم مدينة"],ok:1,
    try:"اختر «الأرض» واضغطها إلى آخرها.",test:S=>S.obj==="earth"&&S.sq>=1,
    res:"يصير نصف قطرها أقل من سنتيمتر واحد، فتكون بحجم بلية زجاجية وكتلتها كتلة الأرض كلها. وهذا الحد يسمى نصف قطر شفارتزشيلد: R = 2GM/c²، فهو يكبر مع الكتلة. والأرض لن تصير ثقبًا أسود، فلا شيء في الطبيعة يضغطها إلى هذا الحد.",m:()=>"الأرض ثقبًا أسود: نصف القطر "+xpLen(xpRs(5.972e24)).join(" ")},
   {q:"حين يمر ثقب أسود أمام نجم بعيد، ماذا نرى؟",ch:["يختفي النجم تمامًا","يحني الثقب ضوء النجم فنرى صورتين أو حلقة","لا يتغير شيء"],ok:1,
    try:"اسحب الثقب الأسود فوق النجم الساطع المعلَّم حتى تتكون حلقة.",test:S=>!!S.ring,
    res:"جاذبية الثقب تحني ضوء النجم الذي خلفه، فنرى منه صورتين على جانبين متقابلين، وحين يصطف الثلاثة تمامًا تلتف الصورتان إلى حلقة كاملة تسمى حلقة أينشتاين. ويستعمل الفلكيون هذه «العدسة» لرؤية مجرات أبعد وأخفت من أن تُرى بدونها.",m:()=>"صنعت حلقة أينشتاين"},
   {q:"في مركز مجرتنا ثقب أسود كتلته نحو 4 ملايين شمس. كم حجم أفق حدثه؟",ch:["أصغر من الأرض","بحجم الشمس تقريبًا","أكبر من الشمس بنحو 17 مرة"],ok:2,
    try:"اختر «القوس أ*».",test:S=>S.obj==="sgr",
    res:"نصف قطر أفق حدثه نحو 12 مليون كيلومتر، أي نحو 17 ضعف نصف قطر الشمس، وأصغر من مدار عطارد. ومع ذلك يبدو في سمائنا صغيرًا جدًا لأنه يبعد عنا نحو 27,000 سنة ضوئية. أما ثقب المجرة M87 فأفق حدثه أكبر من مدار نبتون بنحو أربع مرات.",m:()=>"القوس أ*: نصف القطر "+xpLen(xpRs(4e6*XP_MSUN)).join(" ")}]},
 {k:"scope",t:"التلسكوب",tag:"أدوات الفلكي",lvl:"متوسطة",min:"5 دقائق",
  d:"انظر إلى القمر وزحل وعنقود نجمي بعينك، ثم بتلسكوبات تكبر حتى جيمس ويب. واكتشف لماذا يهتم الفلكيون بالفتحة أكثر من التكبير.",
  lede:"التلسكوب لا يكبّر فقط، بل يجمع الضوء. اختر الفتحة والتكبير، وانظر من العينية إلى القمر وزحل وعنقود من النجوم.",
  ask:["K356","K358","K55"],
  disc:[
   {q:"حدقة عينك في الظلام نحو 7 مم، وتلسكوب صغير فتحته 70 مم. كم مرة يجمع التلسكوب ضوءًا أكثر؟",ch:["10 مرات","100 مرة","1,000 مرة"],ok:1,
    try:"اختر «تلسكوب 70 مم» وانظر إلى العنقود النجمي.",test:S=>S.d===70&&S.tg==="cluster",
    res:"100 مرة. فالضوء يجمعه سطح العدسة كله، والمساحة تكبر مع مربع القطر: الفتحة أكبر 10 مرات، والمساحة أكبر 10×10 مرة. ولهذا تظهر في العنقود نجوم خافتة لا تراها عينك وحدها.",m:()=>"فتحة 70 مم: ضوء أكثر من العين 100 مرة"},
   {q:"كبّر زحل 300 مرة أو أكثر بتلسكوب صغير فتحته 50 مم. هل ترى تفاصيل أكثر؟",ch:["نعم، كلما زاد التكبير زادت التفاصيل","لا، تكبر الصورة لكنها تصير باهتة وضبابية"],ok:1,
    try:"اختر «تلسكوب 50 مم» وزحل، وارفع التكبير إلى 300 مرة أو أكثر.",test:S=>S.d===50&&S.tg==="saturn"&&S.mag>=300,
    res:"لا. الفتحة تحدد أصغر تفصيلة يستطيع التلسكوب فصلها، والتكبير لا يضيف تفصيلة غير موجودة. فإذا تجاوزته صارت الصورة أكبر وأبهت وأكثر ضبابية فقط. وحتى مراقبو النجوم المزدوجة، وهم من أكثر الراصدين حاجة إلى التكبير، يقفون عند نحو 50 ضعفًا لكل بوصة من الفتحة، أي نحو 100 مرة لهذا التلسكوب.",m:S=>"50 مم بتكبير "+S.mag+" مرة: صورة ضبابية"},
   {q:"مرآة هابل قطرها 2.4 متر، ومرآة جيمس ويب 6.5 متر. كم مرة يجمع ويب ضوءًا أكثر؟",ch:["مرتين ونصفًا","أكثر من 6 مرات","نحو 40 مرة"],ok:1,
    try:"اختر «هابل»، ثم «جيمس ويب».",test:S=>S.d===6500&&!!S.hst,
    res:"أكثر من 6 مرات، كما تقول ناسا. ولو كانت المرآتان دائرتين كاملتين لكانت النسبة مربع 6.5 على 2.4، أي نحو 7.3. لكن مرآة ويب مكونة من 18 قطعة سداسية بينها فواصل، فمساحتها الفعلية أقل قليلًا من دائرة بقطرها.",m:()=>"جيمس ويب: أكثر من 6 أضعاف ضوء هابل"}]}];
const XP_BY=Object.fromEntries(XP_LIST.map(x=>[x.k,x]));
const XP_N=XP_LIST.reduce((a,x)=>a+x.disc.length,0);
const xpDone=(k,i)=>!!(XP.d[k]&&XP.d[k][i]);
const xpCount=k=>XP_LIST.filter(x=>!k||x.k===k).reduce((a,x)=>a+x.disc.filter((_,i)=>xpDone(x.k,i)).length,0);
const xpRight=()=>XP_LIST.reduce((a,x)=>a+x.disc.filter((D,i)=>xpDone(x.k,i)&&XP.p[x.k+"."+i]===D.ok).length,0);
const XPSRC={nasaEl:["https://science.nasa.gov/svs/periodic-table-of-the-elements-origins-of-the-elements/","ناسا: جدول أصول العناصر (من بيانات جينيفر جونسون، جامعة ولاية أوهايو)"],
 moon:["https://science.nasa.gov/moon/moon-phases","ناسا: أطوار القمر"],moonq:["https://science.nasa.gov/moon/top-moon-questions/","ناسا: أشهر الأسئلة عن القمر"],
 wien:["https://courses.ems.psu.edu/meteo300/node/685","جامعة ولاية بنسلفانيا: قانون فين"],sb:["https://astro.unl.edu/newRTs/Luminosity/Background/HR_Luminosity1.html","جامعة نبراسكا-لينكولن: سطوع النجم"],
 iau:["https://www.iau.org/static/resolutions/IAU2015_English.pdf","الاتحاد الفلكي الدولي: قيم الشمس الاسمية (2015)"],
 bh:["https://imagine.gsfc.nasa.gov/science/activities/try_l2/black_holes.html","ناسا: كم تنضغط الأرض لتصير ثقبًا أسود"],
 st:["https://skyandtelescope.org/astronomy-equipment/choosing-your-telescopes-magnification/","مجلة سكاي آند تلسكوب: اختيار تكبير التلسكوب"],
 webb:["https://science.nasa.gov/mission/hubble/observatory/hubble-vs-webb/","ناسا: هابل وجيمس ويب"]};
const XP_SRCK={elements:["nasaEl"],moon:["moon","moonq"],stars:["wien","sb","iau"],bh:["bh"],scope:["st","webb"]};
/* المعلومات التي يظهر تحتها رابط التجربة في «اسأل أفق» والبحث وصفحات المواضيع */
const XP_FOR={K352:"elements",K353:"elements",K249:"elements",K8:"moon",K357:"moon",K359:"moon",K324:"moon",K7:"moon",K45:"stars",K360:"stars",K354:"stars",K333:"stars",K355:"bh",K234:"bh",K235:"bh",K227:"bh",K356:"scope",K358:"scope",K55:"scope"};
function xpFor(e){const k=e&&XP_FOR[e.id];if(!k)return null;const x=XP_BY[k],p=el("p","sl-gop xp-gop"),a=el("a","sl-go xp-go");a.href="#exp-"+k;
  a.innerHTML=`<i aria-hidden="true">${xpIcon(k)}</i><span>جرّبها بيدك في «قاعة التجارب»: ${x.t} ←</span>`;
  a.onclick=()=>{if(typeof drawer!=="undefined"&&!drawer.hidden&&fullMQ.matches)closeDrawer();};p.append(a);return p;}
function xpIcon(k){return {elements:'<svg viewBox="0 0 24 24" width="20" height="20"><rect x="3" y="3" width="8" height="8" rx="2" fill="#c9a7ff"/><rect x="13" y="3" width="8" height="8" rx="2" fill="#4fe3c1"/><rect x="3" y="13" width="8" height="8" rx="2" fill="#ff9a4d"/><rect x="13" y="13" width="8" height="8" rx="2" fill="#ffe08a"/></svg>',
  moon:'<svg viewBox="0 0 24 24" width="20" height="20"><circle cx="12" cy="12" r="9" fill="#2b2846"/><path d="M12 3a9 9 0 0 1 0 18 5 9 0 0 0 0-18z" fill="#f1ead2"/></svg>',
  stars:'<svg viewBox="0 0 24 24" width="20" height="20"><circle cx="8" cy="14" r="6" fill="#ff9a4d"/><circle cx="18" cy="7" r="3.5" fill="#a9c4ff"/></svg>',
  bh:'<svg viewBox="0 0 24 24" width="20" height="20"><circle cx="12" cy="12" r="8.5" fill="none" stroke="#ffb35a" stroke-width="2.4"/><circle cx="12" cy="12" r="5.5" fill="#000"/></svg>',
  scope:'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#7ee0ff" stroke-width="2" stroke-linecap="round"><path d="M3 15l14-7 2 4-14 7z" fill="rgba(126,224,255,.25)"/><path d="M10 15l-2 6M12 14l3 7"/></svg>'}[k];}

/* ---------- رسوم مصادر العناصر (SVG صغيرة، من تصميمنا) ---------- */
function xpOrArt(k,s){s=s||56;const c=XP_OR[k][1],u="xo"+k+Math.round(Math.random()*1e6);
  const A={bb:`<defs><radialGradient id="${u}"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="${c}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient></defs><circle cx="32" cy="32" r="30" fill="url(#${u})" class="xp-pulse"/>${[0,40,80,120,160,200,240,280,320].map(a=>`<path d="M32 32L${32+28*Math.cos(a*Math.PI/180)} ${32+28*Math.sin(a*Math.PI/180)}" stroke="#fff" stroke-opacity=".35" stroke-width="1"/>`).join("")}`,
   lm:`<defs><radialGradient id="${u}"><stop offset="0" stop-color="#fff3c4"/><stop offset=".55" stop-color="${c}"/><stop offset="1" stop-color="#c2410c"/></radialGradient></defs><circle cx="32" cy="32" r="27" fill="none" stroke="${c}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="3 4" class="xp-spin"/><circle cx="32" cy="32" r="16" fill="url(#${u})"/>`,
   hm:`<defs><radialGradient id="${u}"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="${c}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient></defs><circle cx="32" cy="32" r="26" fill="url(#${u})" class="xp-pulse"/><path d="M32 4v56M4 32h56M12 12l40 40M52 12L12 52" stroke="#fff" stroke-opacity=".5" stroke-width="1.2"/>`,
   wd:`<circle cx="40" cy="30" r="13" fill="#ff9a4d"/><path d="M28 30Q20 26 16 33" stroke="${c}" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="16" cy="34" rx="9" ry="2.6" fill="${c}" opacity=".55" class="xp-spin"/><circle cx="16" cy="34" r="4.5" fill="#fff"/>`,
   ns:`<g class="xp-spin" style="transform-origin:32px 32px"><circle cx="22" cy="32" r="5" fill="#fff"/><circle cx="42" cy="32" r="5" fill="#fff"/></g><path d="M8 32a24 10 0 0 1 48 0M14 32a18 6 0 0 0 36 0" stroke="${c}" stroke-width="2" fill="none"/><circle cx="32" cy="32" r="26" fill="none" stroke="${c}" stroke-opacity=".35" class="xp-pulse"/>`,
   cr:[0,1,2,3,4].map(i=>`<path d="M${6+i*9} ${44-i*7}l${20} ${-12}" stroke="${c}" stroke-width="2" stroke-linecap="round" opacity="${.5+i*.1}"/><circle cx="${26+i*9}" cy="${32-i*7}" r="2" fill="#fff"/>`).join(""),
   rd:`<g>${[[28,28],[36,28],[32,35],[26,36],[38,36],[32,26]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="5" fill="${i%2?"#ff6f91":c}"/>`).join("")}</g><circle cx="52" cy="14" r="4" fill="#9fd6ff" class="xp-fly"/><path d="M40 24l8-6" stroke="#9fd6ff" stroke-width="1.5" stroke-dasharray="2 2"/>`,
   hu:`<path d="M26 8h12M28 8v14L16 50a4 4 0 0 0 4 6h24a4 4 0 0 0 4-6L36 22V8" fill="rgba(154,163,199,.18)" stroke="${c}" stroke-width="2" stroke-linejoin="round"/><path d="M20 44h24l3 7a3 3 0 0 1-3 3H20a3 3 0 0 1-3-3z" fill="${c}" opacity=".7"/><circle cx="30" cy="38" r="2" fill="#fff"/><circle cx="35" cy="32" r="1.4" fill="#fff"/>`};
  return `<svg viewBox="0 0 64 64" width="${s}" height="${s}" aria-hidden="true">${A[k]}</svg>`;}

/* ---------- رسوم بطاقات التجارب ---------- */
function xpCardArt(k){
  if(k==="elements"){let g="";XP_EL.forEach(e=>{const [r,c]=e.p;if(r>7)return;const a=XP_OR[e.o[0]][1],b=XP_OR[e.o[1]||e.o[0]][1];g+=`<rect x="${12+(c-1)*9.8}" y="${12+(r-1)*13.4}" width="8.6" height="12" rx="1.6" fill="${a}" opacity=".9"/>${e.o[1]?`<path d="M${12+(c-1)*9.8+8.6} ${12+(r-1)*13.4}v12h-8.6z" fill="${b}"/>`:""}`;});
    return `<svg viewBox="0 0 200 120">${g}<rect class="xp-glint" x="${12+10*9.8-2}" y="${12+5*13.4-2}" width="12.6" height="16" rx="3" fill="none" stroke="#fff" stroke-width="1.6"/></svg>`;}
  if(k==="moon")return `<svg viewBox="0 0 200 120"><defs><radialGradient id="xca-e" cx=".35" cy=".35"><stop offset="0" stop-color="#9fd6ff"/><stop offset="1" stop-color="#1b4aa8"/></radialGradient></defs>
    ${[...Array(8)].map((_,i)=>{const a=i*Math.PI/4,x=100+70*Math.cos(a),y=60+40*Math.sin(a),f=(1-Math.cos(a))/2;return `<g transform="translate(${x} ${y})"><circle r="8" fill="#2b2846"/><circle r="8" fill="#f1ead2" opacity="${(.15+.85*f).toFixed(2)}" clip-path="inset(0 ${a<Math.PI?0:8}px 0 ${a<Math.PI?8-16*f:0}px)"/></g>`;}).join("")}
    <ellipse cx="100" cy="60" rx="70" ry="40" fill="none" stroke="rgba(196,171,255,.35)" stroke-dasharray="3 5"/><circle cx="100" cy="60" r="15" fill="url(#xca-e)"/><path d="M200 10L180 18M200 60h-20M200 110l-20-8" stroke="#ffd796" stroke-width="1.6" opacity=".6"/></svg>`;
  if(k==="stars"){const T=[3200,4500,5772,9000,20000],R=[22,16,12,9,6];return `<svg viewBox="0 0 200 120">${T.map((t,i)=>{const c=xpBB(t);return `<circle cx="${30+i*36}" cy="60" r="${R[i]+8}" fill="rgb(${c})" opacity=".18"/><circle cx="${30+i*36}" cy="60" r="${R[i]}" fill="rgb(${c})"/>`;}).join("")}<path d="M10 104h180" stroke="url(#xcs-g)" stroke-width="6" stroke-linecap="round"/><defs><linearGradient id="xcs-g"><stop offset="0" stop-color="#ff3b30"/><stop offset=".3" stop-color="#ffd60a"/><stop offset=".55" stop-color="#34c759"/><stop offset=".8" stop-color="#0a84ff"/><stop offset="1" stop-color="#bf5af2"/></linearGradient></defs></svg>`;}
  if(k==="bh")return `<svg viewBox="0 0 200 120"><defs><radialGradient id="xcb-g"><stop offset=".45" stop-color="#ffb35a" stop-opacity="0"/><stop offset=".6" stop-color="#ffd796"/><stop offset=".72" stop-color="#ff7a3d" stop-opacity=".5"/><stop offset="1" stop-color="#ff7a3d" stop-opacity="0"/></radialGradient></defs>
    ${[[20,20],[170,30],[40,100],[160,96],[60,40],[140,80],[30,60],[178,64]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="1.2" fill="#fff" opacity=".7"/>`).join("")}<circle cx="100" cy="60" r="42" fill="url(#xcb-g)" class="xp-pulse"/><circle cx="100" cy="60" r="20" fill="#000"/><path d="M62 54a40 12 0 0 1 76 0" stroke="#ffd796" stroke-width="2.4" fill="none" opacity=".8"/></svg>`;
  if(k==="scope")return `<svg viewBox="0 0 200 120"><defs><radialGradient id="xct-v"><stop offset=".8" stop-color="#05031a"/><stop offset="1" stop-color="#000"/></radialGradient><linearGradient id="xct-s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d9a0"/><stop offset="1" stop-color="#b98c4a"/></linearGradient></defs>
    <circle cx="70" cy="60" r="48" fill="url(#xct-v)" stroke="#7ee0ff" stroke-opacity=".5" stroke-width="2"/><ellipse cx="70" cy="60" rx="30" ry="9" fill="none" stroke="#e8d3a2" stroke-width="3" transform="rotate(-18 70 60)"/><circle cx="70" cy="60" r="13" fill="url(#xct-s)"/>
    <path d="M128 92l52-26 7 14-52 26z" fill="rgba(126,224,255,.2)" stroke="#7ee0ff" stroke-width="2"/><path d="M152 92l-8 22M160 88l10 24" stroke="#7ee0ff" stroke-width="2" stroke-linecap="round"/></svg>`;
  return "";}

/* ================= واجهة القاعة ================= */
function renderExp(sub){
  setNav("tools");XP=xpLoad();
  if(sub==="book")return xpBook();
  if(sub&&XP_BY[sub])return xpPage(XP_BY[sub]);
  if(sub){history.replaceState(null,"","#exp");}
  const n=xpCount(),ring=2*Math.PI*44,pct=n/XP_N;
  view.innerHTML=`
  <section class="xp-hero" aria-labelledby="xp-h1">
    <canvas class="xp-spec" aria-hidden="true"></canvas>
    <div class="wrap narrow xp-hin">
      <div class="crumb"><a href="#home">الرئيسية</a> / <a href="#tools">جرّب بنفسك</a></div>
      <span class="xp-kick">خمس تجارب · ${XP_N} اكتشافًا · دفتر مختبر يُطبع</span>
      <h1 id="xp-h1">قاعة <b>التجارب</b></h1>
      <p class="xp-lede">هنا لا نخبرك بالجواب أولًا. توقّع، ثم جرّب بيدك، ثم اكتشف بنفسك. كل رقم في هذه التجارب من مصدره الأصلي، وكل ما تكتشفه يُكتب في دفترك.</p>
      <p class="xp-spec-cap" aria-hidden="true">الشريط فوق: طيف الشمس بخطوطه الداكنة الحقيقية. كل خط بصمة عنصر في جو الشمس.</p>
      <div class="xp-cons" role="group" aria-label="دفترك في القاعة">
        <div class="xp-ring"><svg viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="xpr-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7ee0ff"/><stop offset=".5" stop-color="#c4abff"/><stop offset="1" stop-color="#ffd796"/></linearGradient></defs>
          <circle cx="50" cy="50" r="44" fill="none" stroke="rgba(126,224,255,.16)" stroke-width="6"/><circle class="xp-ring-arc" cx="50" cy="50" r="44" fill="none" stroke="url(#xpr-g)" stroke-width="6" stroke-linecap="round" stroke-dasharray="${ring}" stroke-dashoffset="${ring*(1-pct)}" transform="rotate(-90 50 50)"/>
          <text x="50" y="50" text-anchor="middle" font-size="24" font-weight="800" fill="#ffd796" font-family="Cairo,sans-serif">${n}</text><text x="50" y="67" text-anchor="middle" font-size="9.5" fill="#9fe6ff" font-family="Cairo,sans-serif">من ${XP_N}</text></svg></div>
        <div class="xp-who"><small>دفتر المختبر</small><strong>${n?n+" "+(n===1?"اكتشاف":n<=10?"اكتشافات":"اكتشافًا"):"لم تكتشف شيئًا بعد"}</strong>
          <small>${n?"توقعاتك الصائبة: "+xpRight()+" من "+n:"ابدأ بأي تجربة. كل واحدة فيها ثلاثة اكتشافات."}</small>
          <a class="xp-bk-l" href="#exp-book">افتح دفترك ←</a></div>
      </div>
    </div>
  </section>

  <section class="sec xp-sec"><div class="wrap narrow">
    <h2 class="xp-h2">كيف تعمل التجربة</h2>
    <ol class="xp-how">
      <li><i aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M9 9a3 3 0 1 1 4 2.8c-.7.3-1 1-1 1.7V15"/><circle cx="12" cy="19" r=".6" fill="currentColor"/></svg></i><b>توقّع</b><span>اختر ما تظنه قبل أن ترى الجواب.</span></li>
      <li><i aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M10 3v6L4.5 18.5A2 2 0 0 0 6.2 21.5h11.6a2 2 0 0 0 1.7-3L14 9V3M8.5 3h7"/></svg></i><b>جرّب</b><span>حرّك وغيّر في المنصة حتى تصل إلى الحالة المطلوبة.</span></li>
      <li><i aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 3l2.6 5.6L20.5 9l-4.3 4 1.1 6L12 16.2 6.7 19l1.1-6-4.3-4 5.9-.4z"/></svg></i><b>اكتشف</b><span>يظهر لك التفسير، وهل أصاب توقعك، ويُكتب في دفترك.</span></li>
    </ol>
  </div></section>

  <section class="sec xp-sec"><div class="wrap narrow">
    <h2 class="xp-h2">التجارب</h2>
    <div class="xp-cards" id="xp-cards"></div>
  </div></section>

  <section class="sec xp-sec"><div class="wrap narrow">
    <a class="xp-bkcta" href="#exp-book">
      <div class="xp-bk-art" aria-hidden="true"><svg viewBox="0 0 120 90"><rect x="18" y="8" width="84" height="74" rx="6" fill="#f6efd9"/><rect x="18" y="8" width="12" height="74" rx="4" fill="#8b5cff"/>${[0,1,2,3,4].map(i=>`<path d="M38 ${24+i*11}h${i===2?40:54}" stroke="#c9bfa0" stroke-width="1.4"/>`).join("")}<path d="M38 46l5 5 9-11" stroke="#17794f" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div><span class="xp-kick">ورقة نتائجك</span><h2>دفتر المختبر</h2><p>كل اكتشاف تصل إليه يُكتب هنا مع توقعك وقياسك وتاريخه. اطبعه أو احفظه ملف PDF من زر الطباعة.</p><span class="xp-go-b">افتح الدفتر ←</span></div>
    </a>
  </div></section>

  <section class="sec xp-sec"><div class="wrap narrow">
    <h2 class="xp-h2">تعلّم من التجارب</h2>
    <div class="schips" id="xp-ask"></div>
    <h3 class="sl-srch">المصادر</h3>
    <ul class="sl-src" id="xp-src"></ul>
    <p class="sl-fine">تقدمك ودفترك محفوظان في متصفحك فقط، ولا يُرسلان إلى أي مكان. الرسوم بمقياس يناسب الشاشة، أما الأرقام فحقيقية من مصادرها.</p>
  </div></section>`;
  const sp=xpSpecHero(view.querySelector(".xp-spec"));labOff=()=>sp();
  const cards=$("#xp-cards");XP_LIST.forEach(x=>{const c=xpCount(x.k),a=el("a","xp-card xp-c-"+x.k);a.href="#exp-"+x.k;const fresh=!XP.seen[x.k];
    a.innerHTML=`<div class="xp-cart" aria-hidden="true">${xpCardArt(x.k)}${fresh?'<span class="xp-ribbon">جديدة</span>':""}</div>
      <div class="xp-ctx"><div class="gm-tags"><span class="gm-chip">${x.tag}</span><span class="gm-lvtag gm-lv-${x.lvl==="سهلة"?1:2}"><i aria-hidden="true"></i>${x.lvl}</span><span class="xp-min">${x.min}</span></div>
        <h3>${x.t}</h3><p>${x.d}</p>
        <div class="xp-dots" aria-label="${c} من 3 اكتشافات">${x.disc.map((_,i)=>`<i class="${xpDone(x.k,i)?"on":""}"></i>`).join("")}<span>${c===3?"أكملتها":c?c+" من 3 اكتشافات":"3 اكتشافات"}</span></div>
        <span class="gm-play">${c===3?"ادخلها مرة ثانية":c?"كمّل":"ابدأ التجربة"} ←</span></div>`;cards.append(a);});
  xpAskChips($("#xp-ask"),["K352","K357","K360","K354","K355","K356","K358","K359","K353"]);
  xpSrcList($("#xp-src"),Object.keys(XPSRC));
}
function xpAskChips(box,ids){ids.forEach(id=>{const e=KB_BY_ID[id];if(!e)return;const c=el("button","schip",e.t);c.type="button";c.onclick=()=>openDrawer(e.t);box.append(c);});}
function xpSrcList(ul,keys){keys.forEach(k=>{const [u,n]=XPSRC[k],li=el("li"),a=el("a",null,n);a.href=u;a.target="_blank";a.rel="noopener noreferrer";li.append(a);ul.append(li);});}

/* طيف الشمس في أعلى القاعة: ألوان الضوء المرئي وخطوط فراونهوفر في أماكنها الحقيقية (نانومتر) */
const XP_FRAUN=[[393.4,"Ca"],[396.8,"Ca"],[410.2,"H"],[434.0,"H"],[486.1,"H"],[517.3,"Mg"],[527.0,"Fe"],[589.0,"Na"],[589.6,"Na"],[656.3,"H"],[686.7,"O₂"],[759.4,"O₂"]];
function xpWl(nm){/* لون تقريبي لطول موجة مرئي */let r=0,g=0,b=0;
  if(nm<440){r=-(nm-440)/60;b=1;}else if(nm<490){g=(nm-440)/50;b=1;}else if(nm<510){g=1;b=-(nm-510)/20;}else if(nm<580){r=(nm-510)/70;g=1;}else if(nm<645){r=1;g=-(nm-645)/65;}else r=1;
  const f=nm<420?.3+.7*(nm-380)/40:nm>700?.3+.7*(780-nm)/80:1;return [r,g,b].map(v=>Math.round(255*Math.pow(Math.max(0,v*f),.8)));}
function xpSpecHero(cv){if(!cv)return ()=>{};const x=cv.getContext("2d"),R=gmRnd(1313);let W=0,H=0,raf=0,stars=[];
  const fit=()=>{const d=Math.min(2,devicePixelRatio||1),b=cv.getBoundingClientRect();W=b.width;H=b.height;cv.width=W*d;cv.height=H*d;x.setTransform(d,0,0,d,0,0);stars=gmStarfield(77,W,H,1400);};
  const draw=t=>{x.clearRect(0,0,W,H);gmDrawStars(x,stars,t,XP_RM());
    const y0=18,bh=30,x0=W*.04,x1=W*.96;
    /* ظل وتوهج */
    const gl=x.createLinearGradient(0,y0-bh,0,y0+bh*2);gl.addColorStop(0,"rgba(139,92,255,0)");gl.addColorStop(.5,"rgba(139,92,255,.22)");gl.addColorStop(1,"rgba(139,92,255,0)");x.fillStyle=gl;x.fillRect(0,y0-bh,W,bh*3);
    for(let i=0;i<=400;i++){const nm=380+i,X=x1-(nm-380)/400*(x1-x0);const [r,g,b]=xpWl(nm);x.fillStyle=`rgb(${r},${g},${b})`;x.fillRect(X-1,y0,(x1-x0)/400+1.2,bh);}
    x.save();x.globalAlpha=.85;for(const [nm] of XP_FRAUN){const X=x1-(nm-380)/400*(x1-x0);x.fillStyle="#05031a";x.fillRect(X-.9,y0,1.8,bh);}x.restore();
    /* لمعة تمر على الشريط */
    if(!XP_RM()){const p=((t*.00006)%1.4)-.2,gx=x0+p*(x1-x0),sh=x.createLinearGradient(gx-60,0,gx+60,0);sh.addColorStop(0,"rgba(255,255,255,0)");sh.addColorStop(.5,"rgba(255,255,255,.35)");sh.addColorStop(1,"rgba(255,255,255,0)");x.fillStyle=sh;x.fillRect(x0,y0,x1-x0,bh);}
    x.font="600 10px Cairo,sans-serif";x.textAlign="center";x.fillStyle="rgba(244,241,255,.6)";
    for(const [nm,s] of [[393.4,"Ca"],[486.1,"H"],[517.3,"Mg"],[589.0,"Na"],[656.3,"H"]]){const X=x1-(nm-380)/400*(x1-x0);x.fillText(s,X,y0+bh+13);}
    raf=XP_RM()?0:requestAnimationFrame(draw);};
  fit();draw(performance.now());const ro=new ResizeObserver(()=>{fit();if(XP_RM())draw(0);});ro.observe(cv);
  return ()=>{cancelAnimationFrame(raf);ro.disconnect();};}

/* ================= صفحة التجربة ================= */
function xpPage(X){
  XP.seen[X.k]=1;xpSave();
  view.innerHTML=`
  <section class="xp-head xp-h-${X.k}"><div class="wrap narrow">
    <div class="crumb"><a href="#home">الرئيسية</a> / <a href="#exp">قاعة التجارب</a></div>
    <span class="xp-kick">${X.tag} · تجربة تفاعلية</span>
    <h1>${X.t}</h1>
    <p class="xp-lede">${X.lede}</p>
  </div></section>
  <section class="sec xp-sec xp-bsec"><div class="wrap narrow"><div class="xp-bench" id="xp-bench"></div></div></section>
  <section class="sec xp-sec"><div class="wrap narrow">
    <div class="xp-dh"><h2 class="xp-h2">اكتشافاتك</h2><a class="xp-bk-s" href="#exp-book">دفترك ←</a></div>
    <ol class="xp-disc" id="xp-disc"></ol>
  </div></section>
  <section class="sec xp-sec"><div class="wrap narrow">
    <h2 class="xp-h2">اسأل أفق عن هذه التجربة</h2>
    <div class="schips" id="xp-ask"></div>
    <nav class="xp-nx" id="xp-nx" aria-label="تجارب أخرى"></nav>
    <h3 class="sl-srch">المصادر</h3>
    <ul class="sl-src" id="xp-src"></ul>
  </div></section>`;
  const S={},bench=$("#xp-bench");let stop=()=>{};
  const disc=xpDiscUI($("#xp-disc"),X,S);
  const tick=()=>disc.check();
  stop=({elements:xpElements,moon:xpMoon,stars:xpStars,bh:xpBH,scope:xpScope})[X.k](bench,S,tick)||stop;
  labOff=()=>stop();
  xpAskChips($("#xp-ask"),X.ask);xpSrcList($("#xp-src"),XP_SRCK[X.k]);
  const nx=$("#xp-nx");XP_LIST.filter(o=>o.k!==X.k).forEach(o=>{const a=el("a","xp-nx-a");a.href="#exp-"+o.k;a.innerHTML=`<i aria-hidden="true">${xpIcon(o.k)}</i><span>${o.t}</span>`;nx.append(a);});
  tick();
}

/* ---------- لوحة الاكتشافات ---------- */
function xpDiscUI(ol,X,S){let live=-1,just=-1;
  const cur=()=>X.disc.findIndex((_,i)=>!xpDone(X.k,i));
  function draw(){ol.replaceChildren();const c=cur();live=-1;
    X.disc.forEach((D,i)=>{const key=X.k+"."+i,done=xpDone(X.k,i),li=el("li","xp-d"+(done?" done":"")+(i===c?" cur":"")+(i===just?" new":""));
      const pick=XP.p[key],head=el("div","xp-dhd");head.innerHTML=`<i class="xp-dn" aria-hidden="true">${done?'<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>':i+1}</i>`;
      head.append(el("b",null,D.q));li.append(head);
      if(done){const r=el("div","xp-res");const ok=pick===D.ok;
        r.innerHTML=`<p class="xp-verd ${ok?"ok":"no"}">${pick==null?"اكتشفته":ok?"توقعك كان صحيحًا":"توقعت «"+D.ch[pick]+"»، والجواب «"+D.ch[D.ok]+"»"}</p>`;
        r.append(el("p",null,D.res));const m=el("p","xp-meas");m.innerHTML=`<span>في دفترك</span>`;m.append(document.createTextNode(XP.m[key]||""));r.append(m);
        if(i!==just){const d=el("details","xp-old");d.append(el("summary",null,"اقرأ ما اكتشفته"),r);li.append(d);}else li.append(r);}
      else if(i===c){
        if(pick==null){li.append(el("p","xp-step","توقّع أولًا:"));const g=el("div","xp-chs");
          D.ch.forEach((t,j)=>{const b=el("button","xp-ch",t);b.type="button";b.onclick=()=>{XP.p[key]=j;xpSave();draw();check();setTimeout(()=>{const s=ol.querySelector(".xp-try");if(s)s.focus({preventScroll:true});},40);};g.append(b);});li.append(g);}
        else{const p=el("p","xp-mine");p.innerHTML=`توقعك: <b></b>`;p.querySelector("b").textContent=D.ch[pick];li.append(p);
          const t=el("p","xp-try");t.tabIndex=-1;t.innerHTML=`<span>الآن جرّب</span>`;t.append(document.createTextNode(D.try));li.append(t);
          const ch=el("button","xp-chg","غيّر توقعك");ch.type="button";ch.onclick=()=>{delete XP.p[key];xpSave();draw();};li.append(ch);live=i;}}
      else li.append(el("p","xp-lock","يُفتح بعد الاكتشاف الذي قبله."));
      ol.append(li);});
    if(cur()<0){const f=el("li","xp-fin");f.innerHTML=`<b>أكملت اكتشافات «${X.t}» الثلاثة.</b> <a href="#exp-book">افتح دفترك ←</a>`;ol.append(f);}}
  function check(){if(live<0){if(ol.childElementCount===0)draw();return;}const D=X.disc[live],key=X.k+"."+live;
    if(!D.test(S))return;XP.d[X.k]=XP.d[X.k]||[0,0,0];XP.d[X.k][live]=1;XP.m[key]=D.m(S);XP.t[key]=Date.now();xpSave();just=live;draw();xpCelebrate(ol.querySelector(".xp-d.new"),XP.p[key]===D.ok);
    try{if(typeof gmSfx==="function"&&GM&&GM.snd)gmSfx(XP.p[key]===D.ok?"badge":"ok");}catch(_){}}
  draw();return {check};}
/* لا نحرّك الصفحة والإصبع ما زال يسحب في المنصة، بل بعد أن يرفعه */
let xpPtr=0;addEventListener("pointerdown",()=>{xpPtr=1;},true);["pointerup","pointercancel"].forEach(n=>addEventListener(n,()=>{xpPtr=0;},true));
function xpCelebrate(li,ok){if(!li)return;const go=()=>{const r=li.getBoundingClientRect();if(r.top>innerHeight-80||r.bottom<60)li.scrollIntoView({block:"nearest",behavior:XP_RM()?"auto":"smooth"});};
  if(xpPtr)addEventListener("pointerup",()=>setTimeout(go,350),{once:true});else go();
  const t=el("div","xp-pop");t.setAttribute("role","status");t.innerHTML=`<i aria-hidden="true">${ok?"✦":"✧"}</i><div><small>اكتشاف جديد في دفترك</small><strong>${ok?"وتوقعك كان صحيحًا":"والآن تعرف الجواب"}</strong></div>`;document.body.append(t);
  setTimeout(()=>{t.classList.add("out");setTimeout(()=>t.remove(),450);},2600);}

/* ================= دفتر المختبر ================= */
function xpBook(){
  const n=xpCount(),r=xpRight(),day=new Date().toLocaleDateString("ar-SA-u-nu-latn-ca-gregory",{year:"numeric",month:"long",day:"numeric"});
  view.innerHTML=`
  <section class="xp-head xp-h-book"><div class="wrap narrow">
    <div class="crumb"><a href="#home">الرئيسية</a> / <a href="#exp">قاعة التجارب</a></div>
    <span class="xp-kick">ورقة نتائجك</span><h1>دفتر المختبر</h1>
    <p class="xp-lede">كل ما اكتشفته في قاعة التجارب، مع توقعك قبل التجربة وما قسته فيها. اطبعه، أو احفظه ملف PDF من نافذة الطباعة.</p>
    <div class="xp-bk-act"><button class="btn btn-accent" type="button" id="xp-print">اطبع دفتري</button><button class="btn" type="button" id="xp-copy">انسخ ملخصه</button></div>
  </div></section>
  <section class="sec xp-sec"><div class="wrap narrow">
    <article class="xp-paper" id="xp-paper" aria-labelledby="xp-ph">
      <header class="xp-ph"><div><small>أفق الذكاء · قاعة التجارب</small><h2 id="xp-ph">دفتر المختبر</h2></div><dl><div><dt>الاكتشافات</dt><dd>${n} من ${XP_N}</dd></div><div><dt>توقعات صائبة</dt><dd>${r} من ${n}</dd></div><div><dt>التاريخ</dt><dd>${day}</dd></div></dl></header>
      <div id="xp-pent"></div>
      <footer class="xp-pf">ufuq-ai.github.io/#exp · الأرقام من ناسا والاتحاد الفلكي الدولي والجامعات، والمصادر في صفحة كل تجربة.</footer>
    </article>
  </div></section>`;
  const box=$("#xp-pent");XP_LIST.forEach(X=>{const s=el("section","xp-pe");const c=xpCount(X.k);
    s.innerHTML=`<h3><i aria-hidden="true">${xpIcon(X.k)}</i>${X.t}<small>${c} من 3</small></h3>`;const ul=el("ul");
    X.disc.forEach((D,i)=>{const key=X.k+"."+i,li=el("li");if(xpDone(X.k,i)){const p=XP.p[key],ok=p===D.ok,d=XP.t[key]?new Date(XP.t[key]).toLocaleDateString("ar-SA-u-nu-latn-ca-gregory",{month:"short",day:"numeric"}):"";
        li.className="ok";li.innerHTML=`<b></b><span class="xp-pm"></span><small class="xp-pv ${ok?"y":"n"}">${p==null?"":ok?"توقعت صح":"توقعت: "+D.ch[p]}${d?" · "+d:""}</small>`;li.querySelector("b").textContent=D.q;li.querySelector(".xp-pm").textContent=XP.m[key]||"";}
      else{li.className="todo";li.innerHTML=`<b></b><a href="#exp-${X.k}">لم تكتشفه بعد. جرّبه ←</a>`;li.querySelector("b").textContent=D.q;}ul.append(li);});
    s.append(ul);box.append(s);});
  $("#xp-print").onclick=()=>{document.documentElement.classList.add("xp-pr");const off=()=>{document.documentElement.classList.remove("xp-pr");removeEventListener("afterprint",off);};addEventListener("afterprint",off);setTimeout(()=>{window.print();setTimeout(off,1500);},60);};
  $("#xp-copy").onclick=async ev=>{const lines=["دفتر المختبر في أفق الذكاء: "+n+" من "+XP_N+" اكتشافًا"];XP_LIST.forEach(X=>X.disc.forEach((D,i)=>{if(xpDone(X.k,i))lines.push("✓ "+(XP.m[X.k+"."+i]||D.q));}));lines.push(SITE+"#exp");
    try{await navigator.clipboard.writeText(lines.join("\n"));ev.currentTarget.textContent="نسخناه";toast("نسخنا ملخص دفترك.");}catch(_){toast("ما قدرنا ننسخ. جرّب زر الطباعة.");}};
}

/* ================= أدوات مشتركة للمنصة ================= */
function xpCanvas(host,ratio,label){const w=el("div","xp-cvw");const cv=el("canvas","xp-cv");cv.setAttribute("role","img");cv.setAttribute("aria-label",label);w.style.aspectRatio=ratio;w.append(cv);host.append(w);
  const x=cv.getContext("2d");const o={cv,x,W:0,H:0,fit(){const d=Math.min(2,devicePixelRatio||1),b=w.getBoundingClientRect();o.W=b.width;o.H=b.height;cv.width=Math.round(o.W*d);cv.height=Math.round(o.H*d);x.setTransform(d,0,0,d,0,0);}};o.fit();return o;}
function xpLoop(draw){let raf=0,on=true;const f=t=>{if(!on)return;draw(t);raf=requestAnimationFrame(f);};raf=requestAnimationFrame(f);return ()=>{on=false;cancelAnimationFrame(raf);};}
function xpRead(host,items){host.replaceChildren();items.forEach(([l,v,cls])=>{const d=el("div","xp-rd"+(cls?" "+cls:""));d.append(el("small",null,l),el("b",null,v));host.append(d);});}
function xpSeg(host,label,opts,cur,on){const g=el("div","xp-seg");g.setAttribute("role","group");g.setAttribute("aria-label",label);
  opts.forEach(([k,t])=>{const b=el("button",null,t);b.type="button";b.dataset.k=k;b.setAttribute("aria-pressed",k===cur);b.onclick=()=>{g.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b));on(k);};g.append(b);});host.append(g);return g;}
function xpSlider(host,id,label,min,max,step,val,on,fmt){const w=el("div","xp-sl");const l=el("label",null,label);l.htmlFor=id;const o=el("output");o.htmlFor=id;
  const r=el("input");r.type="range";r.id=id;r.min=min;r.max=max;r.step=step;r.value=val;r.oninput=()=>{on(+r.value);o.textContent=fmt(+r.value);r.setAttribute("aria-valuetext",fmt(+r.value));};
  o.textContent=fmt(val);r.setAttribute("aria-valuetext",fmt(val));const top=el("div","xp-slt");top.append(l,o);w.append(top,r);host.append(w);return {r,o,set(v){r.value=v;o.textContent=fmt(+r.value);r.setAttribute("aria-valuetext",fmt(+r.value));}};}

/* ================= التجربة 1: من أين جاءت ذرّاتك؟ ================= */
function xpElements(bench,S,tick){S.sel=null;let flt=null;
  bench.className="xp-bench xp-b-el";
  bench.innerHTML=`<div class="xp-stage xp-st-el">
      <div class="xp-orf" role="group" aria-label="اعرض العناصر حسب مصدرها" id="xp-orf"></div>
      <div class="xp-ptab" id="xp-ptab" role="group" aria-label="الجدول الدوري لأصول العناصر"></div>
      <p class="xp-ptn">كل خانة ملونة بمصدر العنصر الأساسي على الأرض. الخانة ذات اللونين يتقاسمها مصدران بالتساوي تقريبًا.</p>
    </div>
    <div class="xp-elcard" id="xp-elcard" aria-live="polite"></div>`;
  const tab=$("#xp-ptab"),card=$("#xp-elcard"),orf=$("#xp-orf");
  XP_EL.forEach(e=>{const [r,c]=e.p,b=el("button","xp-elc");b.type="button";b.dataset.s=e.s;b.dataset.o=e.o.join(" ");
    b.style.gridRow=r;b.style.gridColumn=c;b.style.setProperty("--a",XP_OR[e.o[0]][1]);b.style.setProperty("--b",XP_OR[e.o[1]||e.o[0]][1]);if(e.o[1])b.classList.add("two");
    b.innerHTML=`<span>${e.s}</span>`;b.setAttribute("aria-label",e.z+" "+e.n+" ("+e.s+"): "+e.o.map(o=>XP_OR[o][0]).join(" و"));
    b.onclick=()=>pick(e.s);tab.append(b);});
  [[6,"57–71"],[7,"89–103"]].forEach(([r,t])=>{const d=el("span","xp-elgap",t);d.style.gridRow=r;d.style.gridColumn=3;d.setAttribute("aria-hidden","true");tab.append(d);});
  /* المرشحات: كل مصدر، و«حياتك» */
  const chips=[["all","الكل",null]].concat(XP_ORK.map(k=>[k,XP_OR[k][0],XP_OR[k][1]]),[["life","من حياتك","#fff"]]);
  chips.forEach(([k,t,c])=>{const b=el("button","xp-of");b.type="button";b.setAttribute("aria-pressed",k==="all");b.dataset.k=k;
    b.innerHTML=(c?`<i style="background:${c}"></i>`:"")+`<span>${t}</span>`+(k!=="all"&&k!=="life"?`<small>${xpElCount(k)}</small>`:"");
    b.onclick=()=>{flt=k==="all"?null:k;orf.querySelectorAll(".xp-of").forEach(x=>x.setAttribute("aria-pressed",x===b));
      tab.querySelectorAll(".xp-elc").forEach(x=>{const on=!flt||(flt==="life"?!!XP_LIFE[x.dataset.s]:x.dataset.o.split(" ").includes(flt));x.classList.toggle("dim",!on);});
      if(flt&&flt!=="life")showOrigin(flt);else if(flt==="life")showLife();};orf.append(b);});
  function showOrigin(k){const [n,c,d]=XP_OR[k],els=XP_EL.filter(e=>e.o.includes(k));
    card.innerHTML=`<div class="xp-ec-or" style="--c:${c}"><div class="xp-ec-art">${xpOrArt(k,84)}</div><div><small>مصدر</small><h3>${n}</h3><p>${d}</p>
      <p class="xp-ec-n">صنع ${els.length} ${els.length<=10?"عناصر":"عنصرًا"} في الجدول${els.some(e=>e.o.length>1)?"، بعضها مناصفة مع مصدر آخر":""}: ${els.slice(0,14).map(e=>e.n).join("، ")}${els.length>14?"، وغيرها":""}.</p></div></div>`;}
  function showLife(){card.innerHTML=`<div class="xp-ec-life"><h3>من حياتك</h3><ul>${Object.entries(XP_LIFE).map(([s,t])=>{const e=XP_EL.find(q=>q.s===s);return `<li><button type="button" data-s="${s}" style="--a:${XP_OR[e.o[0]][1]};--b:${XP_OR[e.o[1]||e.o[0]][1]}">${s}</button><span><b>${e.n}</b> ${t}</span></li>`;}).join("")}</ul></div>`;
    card.querySelectorAll("button[data-s]").forEach(b=>b.onclick=()=>pick(b.dataset.s));}
  function pick(s){const e=XP_EL.find(q=>q.s===s);S.sel=s;tab.querySelectorAll(".xp-elc").forEach(x=>x.classList.toggle("sel",x.dataset.s===s));
    card.innerHTML=`<div class="xp-ec">
      <div class="xp-ec-tile ${e.o[1]?"two":""}" style="--a:${XP_OR[e.o[0]][1]};--b:${XP_OR[e.o[1]||e.o[0]][1]}"><small>${e.z}</small><b>${e.s}</b><span>${e.n}</span></div>
      <div class="xp-ec-tx"><small>${e.o.length>1?"يتقاسمه مصدران":"مصدره الأساسي"}</small><h3>${e.o.map(o=>XP_OR[o][0]).join(" + ")}</h3>${XP_LIFE[s]?`<p class="xp-ec-life1">تجده ${XP_LIFE[s]}.</p>`:""}</div></div>
      ${e.o.map(o=>`<div class="xp-ec-or" style="--c:${XP_OR[o][1]}"><div class="xp-ec-art">${xpOrArt(o,64)}</div><div><h4>${XP_OR[o][0]}</h4><p>${XP_OR[o][2]}</p></div></div>`).join("")}`;
    if(matchMedia("(max-width:700px)").matches)card.scrollIntoView({block:"nearest",behavior:XP_RM()?"auto":"smooth"});tick();}
  card.innerHTML=`<p class="xp-ec-hint">المس أي عنصر في الجدول، أو اختر مصدرًا من الأعلى.</p>`;
  return ()=>{};}

/* ================= التجربة 2: أطوار القمر ================= */
function xpMoon(bench,S,tick){S.e=40;S.month=0;let mode="top",play=0,mStart=0,mDay=0,eShow=40;
  bench.className="xp-bench xp-b-moon";
  bench.innerHTML=`<div class="xp-stage xp-st-moon"><div id="xp-mtop"></div><div class="xp-mrow"><div id="xp-msky"></div><div class="xp-msky"><small>من الأرض تراه هكذا</small><b id="xp-mph"></b><p class="xp-say" id="xp-msay" aria-live="polite"></p></div></div></div>
    <div class="xp-ctl" id="xp-mctl"></div><div class="xp-reads" id="xp-mrd"></div>`;
  const top=xpCanvas($("#xp-mtop"),"1/.9","الأرض والقمر من فوق، والشمس على اليمين"),sky=xpCanvas($("#xp-msky"),"1/1","القمر كما يُرى من الأرض"),ctl=$("#xp-mctl"),rd=$("#xp-mrd"),say=$("#xp-msay");
  const R=gmRnd(42),maria=[...Array(9)].map(()=>[R()*1.2-.6,R()*1.2-.6,.12+R()*.22,R()]),bg=gmStarfield(9,600,600,2600);
  const sl=xpSlider(ctl,"xp-mday","يوم الشهر القمري",0,29.5,.1,+(S.e/360*XP_SYN).toFixed(1),v=>{stopPlay();setE(v/XP_SYN*360);},v=>xpFmt(v,1));
  const bt=el("div","xp-btns");const pb=el("button","btn","شغّل شهرًا ▶");pb.type="button";const wb=el("button","btn btn-accent","لماذا 29.5 يومًا؟");wb.type="button";bt.append(pb,wb);ctl.append(bt);
  pb.onclick=()=>{if(mode!=="top")back();if(play){stopPlay();return;}play=performance.now();pb.textContent="أوقف ⏸";};
  wb.onclick=()=>{if(mode==="month"){back();return;}stopPlay();mode="month";mStart=performance.now();mDay=0;wb.textContent="ارجع للمنظر الأول";top.cv.setAttribute("aria-label","الأرض تدور حول الشمس والقمر حولها خلال شهر");};
  function back(){mode="top";upd();wb.textContent="لماذا 29.5 يومًا؟";top.cv.setAttribute("aria-label","الأرض والقمر من فوق، والشمس على اليمين");}
  function stopPlay(){play=0;pb.textContent="شغّل شهرًا ▶";}
  function setE(e){S.e=((e%360)+360)%360;sl.set(+(S.e/360*XP_SYN).toFixed(1));upd();tick();}
  function upd(){const ph=xpPhase(S.e),lit=Math.round(xpLit(S.e)*100);$("#xp-mph").textContent=ph[0];
    xpRead(rd,[["الطور",ph[0]],["الجزء المضاء",lit+"%"],["يوم الشهر",xpFmt(S.e/360*XP_SYN,1)],["متى يطلع؟",ph[2].split("،")[0].replace(/^يطلع /,"")]]);
    if(mode==="top")say.textContent=ph[2];}
  /* سحب القمر */
  let drag=false;const ang=ev=>{const b=top.cv.getBoundingClientRect(),dx=ev.clientX-b.left-top.W/2,dy=ev.clientY-b.top-top.H/2;return Math.atan2(-dy,dx)*180/Math.PI;};
  top.cv.addEventListener("pointerdown",ev=>{if(mode!=="top")return;drag=true;stopPlay();top.cv.setPointerCapture(ev.pointerId);setE(ang(ev));});
  top.cv.addEventListener("pointermove",ev=>{if(drag)setE(ang(ev));});
  const up=()=>{drag=false;};top.cv.addEventListener("pointerup",up);top.cv.addEventListener("pointercancel",up);
  function moonDisc(x,cx,cy,r,e,dim){/* القرص المظلم، ثم الجزء المضاء بحدّه البيضاوي */
    x.save();x.beginPath();x.arc(cx,cy,r,0,7);x.fillStyle=dim?"#1d1a33":"#24203d";x.fill();x.clip();
    x.fillStyle="rgba(140,150,190,.12)";x.fillRect(cx-r,cy-r,2*r,2*r); /* ضوء الأرض الخافت */
    e=((e%360)+360)%360;const k=Math.cos(e*Math.PI/180),right=e<180;if(Math.abs(e-0)<.6||Math.abs(e-360)<.6){x.restore();return;}
    x.beginPath();if(right)x.arc(cx,cy,r,-Math.PI/2,Math.PI/2,false);else x.arc(cx,cy,r,Math.PI/2,Math.PI*1.5,false);
    if(right)x.ellipse(cx,cy,r*Math.abs(k)+.01,r,0,Math.PI/2,-Math.PI/2,k>0);else x.ellipse(cx,cy,r*Math.abs(k)+.01,r,0,-Math.PI/2,Math.PI/2,k>0);x.closePath();
    const g=x.createRadialGradient(cx-r*.3,cy-r*.3,r*.1,cx,cy,r);g.addColorStop(0,"#fffbea");g.addColorStop(1,"#d8cfb2");x.fillStyle=g;x.fill();
    x.clip();for(const [mx,my,mr,s] of maria){x.fillStyle=`rgba(120,112,98,${.25+s*.2})`;x.beginPath();x.ellipse(cx+mx*r,cy+my*r,mr*r,mr*r*.8,s*3,0,7);x.fill();}
    x.restore();}
  function earth(x,cx,cy,r){const g=x.createRadialGradient(cx+r*.3,cy-r*.2,r*.1,cx,cy,r);g.addColorStop(0,"#bfe6ff");g.addColorStop(.6,"#2f74d8");g.addColorStop(1,"#0f2f74");x.fillStyle=g;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();
    x.fillStyle="rgba(4,3,20,.62)";x.beginPath();x.arc(cx,cy,r,Math.PI/2,Math.PI*1.5);x.fill();}
  function drawTop(t){const {x,W,H}=top;x.clearRect(0,0,W,H);x.fillStyle="#05031a";x.fillRect(0,0,W,H);gmDrawStars(x,bg.map(([a,b,c,d])=>[a*W/600,b*H/600,c,d]),t,XP_RM(),.8);
    const cx=W/2,cy=H/2,Ro=Math.min(W,H)*.36;
    /* ضوء الشمس من اليمين */
    const sg=x.createLinearGradient(W,0,W*.55,0);sg.addColorStop(0,"rgba(255,214,120,.32)");sg.addColorStop(1,"rgba(255,214,120,0)");x.fillStyle=sg;x.fillRect(W*.55,0,W*.45,H);
    x.strokeStyle="rgba(255,215,150,.35)";x.lineWidth=1;for(let i=-3;i<=3;i++){const y=cy+i*H*.12;x.beginPath();x.moveTo(W-4,y);x.lineTo(W-W*.12,y);x.stroke();x.beginPath();x.moveTo(W-W*.12+6,y-4);x.lineTo(W-W*.12,y);x.lineTo(W-W*.12+6,y+4);x.stroke();}
    gmPill(x,"ضوء الشمس ←",W-48,18,{fs:11,c:"#ffd796"});
    x.setLineDash([3,6]);x.strokeStyle="rgba(196,171,255,.4)";x.beginPath();x.arc(cx,cy,Ro,0,7);x.stroke();x.setLineDash([]);
    earth(x,cx,cy,H*.075);
    const a=S.e*Math.PI/180,mx=cx+Ro*Math.cos(a),my=cy-Ro*Math.sin(a),mr=H*.045;
    /* خط النظر من الأرض إلى القمر */
    x.strokeStyle="rgba(126,224,255,.45)";x.lineWidth=1.4;x.beginPath();x.moveTo(cx+H*.075*Math.cos(a),cy-H*.075*Math.sin(a));x.lineTo(mx-mr*Math.cos(a),my+mr*Math.sin(a));x.stroke();
    /* القمر من فوق: نصفه المواجه للشمس مضاء دائمًا */
    x.beginPath();x.arc(mx,my,mr,0,7);x.fillStyle="#2a2640";x.fill();x.beginPath();x.arc(mx,my,mr,-Math.PI/2,Math.PI/2);x.fillStyle="#f1ead2";x.fill();
    x.strokeStyle=drag?"#ffd796":"rgba(255,215,150,.6)";x.lineWidth=2;x.beginPath();x.arc(mx,my,mr+5,0,7);x.stroke();
    if(!XP.seen.moonDrag&&!drag){x.fillStyle="rgba(255,215,150,.9)";x.font="700 11px Cairo,sans-serif";x.textAlign="center";x.fillText("اسحبني",mx,my-mr-10);}
    [[0,"محاق"],[90,"تربيع أول"],[180,"بدر"],[270,"تربيع أخير"]].forEach(([d,n])=>{const b=d*Math.PI/180,lx=cx+(Ro+H*.085)*Math.cos(b),ly=cy-(Ro+H*.085)*Math.sin(b);x.fillStyle="rgba(244,241,255,.55)";x.font="600 10px Cairo,sans-serif";x.textAlign="center";x.fillText(n,lx,ly+3);});}
  function drawMonth(t){const {x,W,H}=top;x.clearRect(0,0,W,H);x.fillStyle="#05031a";x.fillRect(0,0,W,H);gmDrawStars(x,bg.map(([a,b,c,d])=>[a*W/600,b*H/600,c,d]),t,XP_RM(),.55);
    const dur=XP_RM()?3500:13000;mDay=Math.min(XP_SYN,(t-mStart)/dur*XP_SYN);
    /* الشمس بعيدة على اليسار، ونرى من مدار الأرض قوسًا بطول شهر حقيقي (29.1 درجة) */
    const Sx=-1.1*W,Sy=H*.5,RE=1.75*W,dth=2*Math.PI*XP_SYN/365.25,th0=dth/2,th=th0-mDay/XP_SYN*dth,P=a=>[Sx+RE*Math.cos(a),Sy+RE*Math.sin(a)];
    const sg=x.createRadialGradient(0,Sy,0,0,Sy,W*.55);sg.addColorStop(0,"rgba(255,214,120,.42)");sg.addColorStop(1,"rgba(255,214,120,0)");x.fillStyle=sg;x.fillRect(0,0,W*.6,H);
    gmPill(x,"← الشمس",40,18,{fs:11,c:"#ffd796"});
    x.setLineDash([3,6]);x.strokeStyle="rgba(196,171,255,.4)";x.lineWidth=1.2;x.beginPath();x.arc(Sx,Sy,RE,-dth/2-.04,dth/2+.04);x.stroke();x.setLineDash([]);
    /* أثر الأرض */
    for(let d=0;d<mDay;d+=1.5){const [a,b]=P(th0-d/XP_SYN*dth);x.fillStyle="rgba(159,214,255,.35)";x.beginPath();x.arc(a,b,1.6,0,7);x.fill();}
    const [ex0,ey0]=P(th0),[ex,ey]=P(th),rm=W*.17,sunDir0=Math.atan2(Sy-ey0,Sx-ex0),sunDir=Math.atan2(Sy-ey,Sx-ex),psi=sunDir0-mDay*2*Math.PI/XP_SID;
    const ray=(a,c,lb)=>{x.strokeStyle=c;x.lineWidth=1.6;x.setLineDash([4,4]);x.beginPath();x.moveTo(ex,ey);x.lineTo(ex+Math.cos(a)*rm*1.4,ey+Math.sin(a)*rm*1.4);x.stroke();x.setLineDash([]);
      x.save();x.fillStyle=c;x.font="700 10px Cairo,sans-serif";x.textAlign="center";x.fillText(lb,ex+Math.cos(a)*rm*1.4,ey+Math.sin(a)*rm*1.4+(a===sunDir0?-7:13));x.restore();};
    x.strokeStyle="rgba(196,171,255,.35)";x.lineWidth=1;x.beginPath();x.arc(ex,ey,rm,0,7);x.stroke();
    ray(sunDir0,"rgba(159,230,255,.9)","نجم بعيد");ray(sunDir,"rgba(255,214,120,.95)","الشمس");
    earth(x,ex,ey,W*.045);
    const mx=ex+rm*Math.cos(psi),my=ey+rm*Math.sin(psi),mr=W*.03;x.beginPath();x.arc(mx,my,mr,0,7);x.fillStyle="#2a2640";x.fill();
    x.beginPath();x.arc(mx,my,mr,sunDir-Math.PI/2,sunDir+Math.PI/2);x.fillStyle="#f1ead2";x.fill();
    eShow=((sunDir-psi)*180/Math.PI%360+360)%360;
    /* شريط الأيام */
    const bx=W*.12,bw=W*.76,by=H-30;x.fillStyle="rgba(255,255,255,.12)";x.fillRect(bx,by,bw,5);
    const k27=bw*(1-XP_SID/XP_SYN);x.fillStyle="rgba(159,230,255,.9)";x.fillRect(bx+k27-1,by-4,2,13);
    x.fillStyle="#ffd796";x.fillRect(bx+bw*(1-mDay/XP_SYN),by,bw*mDay/XP_SYN,5);
    x.fillStyle="#fff";x.font="800 14px Cairo,sans-serif";x.textAlign="center";x.fillText("اليوم "+xpFmt(mDay,1),W/2,by-10);
    x.font="600 9.5px Cairo,sans-serif";x.fillStyle="rgba(159,230,255,.9)";x.textAlign="left";x.fillText("27.3",bx+k27+4,by+19);x.fillStyle="rgba(255,215,150,.9)";x.textAlign="right";x.fillText("29.5",bx-5,by+6);
    const msg=mDay<XP_SID-.15?"القمر يدور حول الأرض، والأرض تتحرك حول الشمس في الوقت نفسه. راقب الخطين: اتجاه نجم بعيد ثابت، واتجاه الشمس يتغير.":mDay<XP_SYN-.05?"اليوم 27.3: عاد القمر إلى اتجاه النجم البعيد نفسه، لكنه لم يصل بعد بين الأرض والشمس. يحتاج يومين تقريبًا.":"اليوم 29.5: صار القمر بين الأرض والشمس من جديد. هذا محاق جديد، وبداية شهر قمري جديد.";
    if(say.textContent!==msg)say.textContent=msg;
    if(mDay>=XP_SYN&&!S.month){S.month=1;tick();}}
  function frame(t){if(play&&mode==="top"){S.e=(S.e+(XP_RM()?2.2:.9))%360;sl.set(+(S.e/360*XP_SYN).toFixed(1));upd();tick();}
    if(mode==="top")drawTop(t);else drawMonth(t);const {x,W,H}=sky;x.clearRect(0,0,W,H);
    const g=x.createRadialGradient(W/2,H/2,W*.1,W/2,H/2,W*.6);g.addColorStop(0,"#16123a");g.addColorStop(1,"#05031a");x.fillStyle=g;x.fillRect(0,0,W,H);moonDisc(x,W/2,H/2,W*.36,mode==="top"?S.e:eShow);if(mode!=="top"){const p=xpPhase(eShow)[0];const b=$("#xp-mph");if(b&&b.textContent!==p)b.textContent=p;}}
  const stop=xpLoop(frame);const ro=new ResizeObserver(()=>{top.fit();sky.fit();});ro.observe(bench);
  top.cv.addEventListener("pointerdown",()=>{if(!XP.seen.moonDrag){XP.seen.moonDrag=1;xpSave();}},{once:true});
  upd();return ()=>{stop();ro.disconnect();};}

/* ================= التجربة 3: مختبر النجوم ================= */
function xpStars(bench,S,tick){S.T=XP_SUN_T;S.R=1;
  bench.className="xp-bench xp-b-stars";
  bench.innerHTML=`<div class="xp-stage xp-st-stars"><div id="xp-sstar"></div><div id="xp-sspec"></div></div><div class="xp-ctl" id="xp-sctl"></div><div class="xp-reads" id="xp-srd"></div>`;
  const sc=xpCanvas($("#xp-sstar"),"16/10","نجمك بجانب الشمس بالحجم النسبي"),sp=xpCanvas($("#xp-sspec"),"16/7","طيف ضوء النجم وذروته"),ctl=$("#xp-sctl"),rd=$("#xp-srd");
  const lT=v=>Math.round(Math.exp(Math.log(2500)+v/1000*(Math.log(40000)-Math.log(2500)))),iT=T=>1000*(Math.log(T)-Math.log(2500))/(Math.log(40000)-Math.log(2500));
  const lR=v=>+Math.exp(Math.log(.1)+v/1000*(Math.log(1000)-Math.log(.1))).toPrecision(3),iR=R=>1000*(Math.log(R)-Math.log(.1))/(Math.log(1000)-Math.log(.1));
  const sT=xpSlider(ctl,"xp-st","حرارة السطح",0,1000,1,iT(S.T),v=>{S.T=lT(v);upd();},v=>xpFmt(lT(v))+" كلفن");
  const sR=xpSlider(ctl,"xp-sr","نصف القطر (الشمس = 1)",0,1000,1,iR(S.R),v=>{S.R=lR(v);upd();},v=>xpFmt(lR(v),lR(v)<10?2:0));
  const pr=el("div","xp-btns xp-pre");[["الشمس",XP_SUN_T,1],["ضعف حرارة الشمس",XP_SUN_T*2,1],["قزم أحمر",3200,.3],["عملاق أحمر",3900,90]].forEach(([n,T,R])=>{const b=el("button","btn",n);b.type="button";b.onclick=()=>{S.T=T;S.R=R;sT.set(iT(T));sR.set(iR(R));upd();};pr.append(b);});
  ctl.append(pr,el("p","xp-note","القزم الأحمر والعملاق الأحمر هنا نماذج تقريبية للتجربة، لا نجوم بعينها."));
  const bg=gmStarfield(5,800,500,2200);
  function upd(){const L=xpLum(S.R,S.T),pk=xpWien(S.T);
    xpRead(rd,[["اللون",xpColorName(S.T)],["ذروة الضوء ("+xpBand(pk)+")",xpFmt(pk)+" نانومتر"],["السطوع مقارنة بالشمس",(L<.01?L.toExponential(1):xpFmt(L,L<10?2:0))+" ضعف","big"]]);tick();}
  function frame(t){
    {const {x,W,H}=sc;x.clearRect(0,0,W,H);x.fillStyle="#04030f";x.fillRect(0,0,W,H);gmDrawStars(x,bg.map(([a,b,c,d])=>[a*W/800,b*H/500,c,d]),t,XP_RM(),.6);
     const c=xpBB(S.T),base=Math.min(W,H)*.13,r=Math.max(2.5,Math.min(H*.43,base*Math.pow(S.R,.42))),cx=W*.6,cy=H*.5,L=xpLum(S.R,S.T);
     const halo=r*(1.6+Math.min(2.2,Math.log10(1+L)*.45)),g=x.createRadialGradient(cx,cy,r*.6,cx,cy,halo);g.addColorStop(0,`rgba(${c},.55)`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;x.beginPath();x.arc(cx,cy,halo,0,7);x.fill();
     const b=x.createRadialGradient(cx-r*.25,cy-r*.25,r*.05,cx,cy,r);b.addColorStop(0,"#fff");b.addColorStop(.35,`rgb(${c})`);b.addColorStop(1,`rgb(${c.map(v=>Math.round(v*.72))})`);x.fillStyle=b;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();
     /* الشمس للمقارنة: دائرة منقطة بحجمها، على اليسار */
     const rs=Math.max(2.5,Math.min(H*.43,base)),sx=W*.18,sy=H*.5;x.setLineDash([3,4]);x.strokeStyle="rgba(255,215,150,.75)";x.lineWidth=1.4;x.beginPath();x.arc(sx,sy,rs,0,7);x.stroke();x.setLineDash([]);
     const sc2=xpBB(XP_SUN_T);x.fillStyle=`rgba(${sc2},.16)`;x.beginPath();x.arc(sx,sy,rs,0,7);x.fill();
     gmPill(x,"الشمس",sx,Math.min(H-12,sy+rs+16),{fs:11,c:"#ffd796"});gmPill(x,"نجمك",cx,Math.min(H-12,cy+Math.min(r,H*.4)+16),{fs:11,c:"#fff"});
     if(S.R>2.3){x.fillStyle="rgba(255,255,255,.6)";x.font="600 10px Cairo,sans-serif";x.textAlign="center";x.fillText("الحجم بمقياس مضغوط ليتسع",cx,14);}}
    {const {x,W,H}=sp;x.clearRect(0,0,W,H);x.fillStyle="#07051a";x.fillRect(0,0,W,H);
     const pad=10,lo=100,hi=2500,X=nm=>W-pad-(nm-lo)/(hi-lo)*(W-2*pad),Y0=H-22,top=12;
     /* شريط الضوء المرئي */
     for(let nm=380;nm<=750;nm+=2){const [r,g,b]=xpWl(nm);x.fillStyle=`rgba(${r},${g},${b},.28)`;x.fillRect(X(nm+2),top,X(nm)-X(nm+2)+.6,Y0-top);}
     const sun=[],cur=[];let ms=0,mc=0;for(let nm=lo;nm<=hi;nm+=8){const a=xpPlanck(nm,XP_SUN_T),b=xpPlanck(nm,S.T);sun.push([nm,a]);cur.push([nm,b]);ms=Math.max(ms,a);mc=Math.max(mc,b);}
     const draw=(arr,m,col,w,dash,fill)=>{x.beginPath();arr.forEach(([nm,v],i)=>{const px=X(nm),py=Y0-(v/m)*(Y0-top-6);i?x.lineTo(px,py):x.moveTo(px,py);});x.setLineDash(dash||[]);x.strokeStyle=col;x.lineWidth=w;x.stroke();x.setLineDash([]);
       if(fill){x.lineTo(X(hi),Y0);x.lineTo(X(lo),Y0);x.closePath();x.fillStyle=fill;x.fill();}};
     const c=xpBB(S.T);draw(cur,mc,`rgb(${c})`,2.4,null,`rgba(${c},.14)`);draw(sun,ms,"rgba(255,215,150,.7)",1.3,[4,4]);
     const pk=xpWien(S.T);if(pk>=lo&&pk<=hi){x.strokeStyle="#fff";x.lineWidth=1;x.beginPath();x.moveTo(X(pk),top);x.lineTo(X(pk),Y0);x.stroke();gmPill(x,"الذروة",X(pk),top+10,{fs:10});}
     else gmPill(x,pk<lo?"الذروة أبعد يمينًا، في فوق البنفسجي ←":"→ الذروة أبعد يسارًا، في تحت الحمراء",W/2,top+10,{fs:10});
     x.fillStyle="rgba(244,241,255,.62)";x.font="600 10px Cairo,sans-serif";
     x.textAlign="right";x.fillText("فوق البنفسجي",W-pad,H-7);x.textAlign="center";x.save();x.fillStyle="rgba(255,255,255,.85)";x.fillText("المرئي",X(565),Y0-6);x.restore();x.textAlign="left";x.fillText("تحت الحمراء ← طول الموجة",pad,H-7);
     x.fillStyle="rgba(255,215,150,.85)";x.fillText("- - - منحنى الشمس",pad,top+8);}}
  const stop=xpLoop(frame);const ro=new ResizeObserver(()=>{sc.fit();sp.fit();});ro.observe(bench);upd();return ()=>{stop();ro.disconnect();};}

/* ================= التجربة 4: اصنع ثقبًا أسود ================= */
function xpBH(bench,S,tick){S.obj="earth";S.sq=0;S.ring=0;let lx=.5,ly=.5;
  bench.className="xp-bench xp-b-bh";
  bench.innerHTML=`<div class="xp-stage xp-st-bh"><div id="xp-bcv"></div><p class="xp-say" id="xp-bsay" aria-live="polite"></p></div><div class="xp-ctl" id="xp-bctl"></div><div class="xp-reads" id="xp-brd"></div>`;
  const cv=xpCanvas($("#xp-bcv"),"4/3.4","جرم ينضغط حتى يصير ثقبًا أسود، ونجوم خلفه ينحني ضوءها"),ctl=$("#xp-bctl"),rd=$("#xp-brd"),say=$("#xp-bsay");
  xpSeg(ctl,"اختر الجرم",XP_BH.map(o=>[o.k,o.k==="sgr"?"القوس أ*":o.k==="m87"?"ثقب M87":o.n]),S.obj,k=>{S.obj=k;S.sq=k==="sgr"||k==="m87"?1:0;sl.set(S.sq*100);sl.r.disabled=S.sq===1&&!o().r;upd();});
  const sl=xpSlider(ctl,"xp-bsq","اضغط الجرم",0,100,1,0,v=>{S.sq=v/100;upd();},v=>v+"%");
  const o=()=>XP_BH.find(q=>q.k===S.obj);
  /* النجوم الخلفية ثابتة، ومنها نجم ساطع معلَّم */
  const Rn=gmRnd(7),bgs=[...Array(240)].map(()=>[Rn(),Rn(),.4+Rn()*1.1,Rn()*6,Rn()<.12]),hero=[.7,.34];
  function upd(){const O=o(),rs=xpRs(O.m),bh=S.sq>=1;let rows;
    if(O.r){const r=Math.exp(Math.log(O.r)+(Math.log(rs)-Math.log(O.r))*S.sq);rows=[["نصف قطره الآن",xpLen(r).map(v=>typeof v==="number"?xpFmt(v,v<10?2:1):v).join(" ")],["كثافته مقارنة بالماء",bh?"هائلة":xpDens(O.m,r)],["نصف قطر أفق الحدث",xpLen(rs).map(v=>typeof v==="number"?xpFmt(v,v<10?2:1):v).join(" "),"big"]];
      say.textContent=bh?(O.k==="earth"?"صارت الأرض ثقبًا أسود بحجم بلية زجاجية. حرّكه أمام النجوم وشاهد ضوءها ينحني.":"صارت الشمس ثقبًا أسود قطره نحو 6 كيلومترات فقط. حرّكه أمام النجوم."):S.sq>0?"استمر في الضغط حتى يصل إلى نصف قطر أفق الحدث.":"اضغط الجرم بالشريط حتى آخره.";}
    else{rows=[["الكتلة",O.note.replace("كتلته ","")],["مقارنة",O.k==="sgr"?"نحو "+Math.round(rs/6.957e8)+" ضعف نصف قطر الشمس":"نحو "+Math.round(rs/1.496e11)+" ضعف بعد الأرض عن الشمس"],["نصف قطر أفق الحدث",xpLen(rs).map(v=>typeof v==="number"?xpFmt(v,1):v).join(" "),"big"]];
      say.textContent="هذا ثقب أسود حقيقي. اسحبه أمام النجوم الخلفية.";}
    xpRead(rd,rows);tick();}
  let drag=false;const mv=ev=>{const b=cv.cv.getBoundingClientRect();lx=Math.min(.95,Math.max(.05,(ev.clientX-b.left)/cv.W));ly=Math.min(.95,Math.max(.05,(ev.clientY-b.top)/cv.H));};
  cv.cv.addEventListener("pointerdown",ev=>{if(S.sq<1)return;drag=true;cv.cv.setPointerCapture(ev.pointerId);mv(ev);});cv.cv.addEventListener("pointermove",ev=>{if(drag&&ev.pointerType==="mouse"&&!ev.buttons)drag=false;if(drag)mv(ev);});
  const up=()=>{drag=false;};addEventListener("pointerup",up);cv.cv.addEventListener("pointercancel",up);
  cv.cv.tabIndex=0;cv.cv.addEventListener("keydown",ev=>{if(S.sq<1)return;const d=.01,m={ArrowLeft:[-d,0],ArrowRight:[d,0],ArrowUp:[0,-d],ArrowDown:[0,d]}[ev.key];if(m){ev.preventDefault();lx=Math.min(.95,Math.max(.05,lx+m[0]));ly=Math.min(.95,Math.max(.05,ly+m[1]));}});
  function frame(t){const {x,W,H}=cv,O=o(),bh=S.sq>=1;x.fillStyle="#020108";x.fillRect(0,0,W,H);
    if(!bh){/* الجرم ينكمش */gmDrawStars(x,bgs.map(([a,b,c,d])=>[a*W,b*H,c,d]),t,XP_RM(),.7);const cx=W/2,cy=H/2,r0=Math.min(W,H)*.36,r=Math.max(5,r0*(1-S.sq*.93));
      const g=x.createRadialGradient(cx-r*.3,cy-r*.3,r*.1,cx,cy,r);if(O.k==="earth"){g.addColorStop(0,"#bfe6ff");g.addColorStop(.55,"#2f74d8");g.addColorStop(1,"#0f2f74");}else{g.addColorStop(0,"#fffbe8");g.addColorStop(.5,"#ffd866");g.addColorStop(1,"#ff8a2e");}
      const hot=S.sq;x.fillStyle=g;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();
      if(hot>.2){x.fillStyle=`rgba(190,210,255,${(hot-.2)*.6})`;x.beginPath();x.arc(cx,cy,r,0,7);x.fill();}
      const gl=x.createRadialGradient(cx,cy,r,cx,cy,r*2.2);gl.addColorStop(0,`rgba(180,200,255,${.12+hot*.3})`);gl.addColorStop(1,"rgba(180,200,255,0)");x.fillStyle=gl;x.beginPath();x.arc(cx,cy,r*2.2,0,7);x.fill();
      /* أسهم الضغط */
      x.strokeStyle=`rgba(255,215,150,${.35+hot*.4})`;x.lineWidth=2;for(let i=0;i<8;i++){const a=i*Math.PI/4+t*.0004*(XP_RM()?0:1),d1=r+18+8*Math.sin(t*.004+i),d2=d1+16;x.beginPath();x.moveTo(cx+Math.cos(a)*d2,cy+Math.sin(a)*d2);x.lineTo(cx+Math.cos(a)*d1,cy+Math.sin(a)*d1);x.stroke();}
      return;}
    /* العدسة الثقالية: كل نجم خلفي يظهر صورتين، وقرب الاصطفاف تصير حلقة */
    const cx=lx*W,cy=ly*H,tE=Math.min(W,H)*(O.k==="m87"?.2:O.k==="sgr"?.17:.14);let ring=0;
    const star=(px,py,b,big,isHero)=>{const dx=px-cx,dy=py-cy,d=Math.hypot(dx,dy)||1e-3,u=d/tE,ux=dx/d,uy=dy/d,ang=Math.atan2(dy,dx);
      for(const [pos,amp] of xpLens(u)){const rr=pos*tE,ix=cx+ux*rr,iy=cy+uy*rr,A=Math.min(9,Math.abs(amp)),al=Math.min(1,(.25+.75*b)*(.3+.7*Math.min(1,A)));
        if(Math.abs(rr)<tE*.34)continue; /* داخل الظل */
        const s0=big?2.2:1.1,mt=Math.min(40,Math.abs(pos)/Math.max(u,1e-3)),stretch=Math.min(2.6,s0*mt/Math.max(1,Math.abs(rr))); /* قوس مماسّي بقدر التكبير المماسّي |θ/β| */
        x.strokeStyle=isHero?`rgba(255,226,160,${al})`:`rgba(235,240,255,${al})`;x.lineWidth=(big?2.2:1.1)*Math.sqrt(Math.min(4,A));x.lineCap="round";
        const ca=pos>0?ang:ang+Math.PI;
        if(stretch*Math.abs(rr)<2.5){x.fillStyle=x.strokeStyle;x.beginPath();x.arc(cx+Math.cos(ca)*Math.abs(rr),cy+Math.sin(ca)*Math.abs(rr),x.lineWidth*.6,0,7);x.fill();}
        else{x.beginPath();x.arc(cx,cy,Math.abs(rr),ca-stretch/2,ca+stretch/2);x.stroke();}}
      return u;};
    bgs.forEach(([a,b,c,d,big])=>star(a*W,b*H,(.35+.4*Math.sin(t*.0015+d)*(XP_RM()?0:1))*c,big,false));
    const hu=star(hero[0]*W,hero[1]*H,1,true,true);
    if(hu<.2){ring=1;const g=x.createRadialGradient(cx,cy,tE*.82,cx,cy,tE*1.2);g.addColorStop(0,"rgba(255,226,160,0)");g.addColorStop(.5,"rgba(255,236,190,.95)");g.addColorStop(1,"rgba(255,226,160,0)");x.fillStyle=g;x.beginPath();x.arc(cx,cy,tE*1.2,0,7);x.fill();}
    /* الظل */
    const sh=x.createRadialGradient(cx,cy,tE*.28,cx,cy,tE*.42);sh.addColorStop(0,"#000");sh.addColorStop(1,"rgba(0,0,0,0)");x.fillStyle=sh;x.beginPath();x.arc(cx,cy,tE*.42,0,7);x.fill();
    x.strokeStyle="rgba(255,179,90,.55)";x.lineWidth=1.2;x.beginPath();x.arc(cx,cy,tE*.36,0,7);x.stroke();
    if(!ring){x.strokeStyle="rgba(255,215,150,.6)";x.setLineDash([3,4]);x.beginPath();x.arc(hero[0]*W,hero[1]*H,9,0,7);x.stroke();x.setLineDash([]);gmPill(x,"نجم ساطع خلف الثقب",hero[0]*W,hero[1]*H-20,{fs:10,c:"#ffe2a0"});}
    else gmPill(x,"حلقة أينشتاين!",cx,Math.max(14,cy-tE*1.35),{fs:12,c:"#ffe2a0",w:800});
    if(ring&&!S.ring){S.ring=1;tick();}}
  const stop=xpLoop(frame);const ro=new ResizeObserver(()=>cv.fit());ro.observe(bench);upd();return ()=>{stop();ro.disconnect();removeEventListener("pointerup",up);};}
function xpDens(m,r){const rho=m/(4/3*Math.PI*r*r*r)/1000;return rho<1e4?xpFmt(rho,1)+" ضعف":rho<1e9?xpFmt(rho/1e6,1)+" مليون ضعف":"أكثر من مليار ضعف";}

/* ================= التجربة 5: التلسكوب ================= */
function xpScope(bench,S,tick){S.d=7;S.mag=1;S.tg="moon";S.hst=0;
  bench.className="xp-bench xp-b-scope";
  bench.innerHTML=`<div class="xp-stage xp-st-scope"><div id="xp-tcv"></div><p class="xp-say" id="xp-tsay" aria-live="polite"></p></div><div class="xp-ctl" id="xp-tctl"></div><div class="xp-reads" id="xp-trd"></div>`;
  const cv=xpCanvas($("#xp-tcv"),"1/1","المنظر من عينية التلسكوب"),ctl=$("#xp-tctl"),rd=$("#xp-trd"),say=$("#xp-tsay");
  const defMag={moon:12,saturn:120,cluster:3},setMag=m=>{S.mag=m;msl.set(im(m));};
  xpSeg(ctl,"الهدف",[["moon","القمر"],["saturn","زحل"],["cluster","عنقود نجمي"]],S.tg,k=>{S.tg=k;if(S.d>7)setMag(defMag[k]);upd();});
  xpSeg(ctl,"الفتحة",XP_SC.map(s=>[String(s.d),s.d===7?"عينك":s.d<1000?s.d+" مم":s.n]),"7",k=>{const was=S.d;S.d=+k;if(S.d===2400)S.hst=1;if(S.d===7){S.mag=1;msl.set(0);}else if(was===7)setMag(defMag[S.tg]);msl.r.disabled=S.d===7;upd();});
  const lm=v=>Math.round(Math.exp(v/1000*Math.log(500))),im=m=>1000*Math.log(m)/Math.log(500);
  const msl=xpSlider(ctl,"xp-tmag","التكبير",0,1000,1,0,v=>{S.mag=lm(v);upd();},v=>lm(v)+"×");msl.r.disabled=true;
  /* الأهداف تُرسم مرة بدقة عالية، ثم تُصغَّر وتُكبَّر لتظهر حدود التفاصيل */
  const tex={};function mk(k){if(tex[k])return tex[k];const c=document.createElement("canvas"),N=k==="cluster"?900:700;c.width=c.height=N;const x=c.getContext("2d"),R=gmRnd(k==="moon"?3:k==="saturn"?5:11);
    if(k==="moon"){const g=x.createRadialGradient(N*.42,N*.4,N*.05,N/2,N/2,N/2);g.addColorStop(0,"#f4efe0");g.addColorStop(1,"#bdb5a0");x.fillStyle=g;x.beginPath();x.arc(N/2,N/2,N/2-2,0,7);x.fill();x.save();x.clip();
      for(let i=0;i<10;i++){x.fillStyle=`rgba(95,90,80,${.18+R()*.18})`;x.beginPath();x.ellipse(N*(.2+R()*.6),N*(.2+R()*.6),N*(.05+R()*.13),N*(.04+R()*.1),R()*3,0,7);x.fill();}
      for(let i=0;i<520;i++){const r=Math.pow(R(),3)*N*.045+1.2,px=R()*N,py=R()*N;x.strokeStyle=`rgba(255,255,255,${.25+R()*.3})`;x.lineWidth=Math.max(.6,r*.18);x.beginPath();x.arc(px,py,r,Math.PI*.9,Math.PI*1.9);x.stroke();x.strokeStyle=`rgba(60,55,45,${.3+R()*.3})`;x.beginPath();x.arc(px,py,r,-.1,Math.PI*.9);x.stroke();}x.restore();}
    else if(k==="saturn"){x.translate(N/2,N/2);x.rotate(-.42);x.scale(1,.38);const ring=(r1,r2,c)=>{x.beginPath();x.arc(0,0,r2,0,7);x.arc(0,0,r1,0,7,true);x.fillStyle=c;x.fill();};
      ring(N*.27,N*.44,"rgba(226,206,160,.85)");ring(N*.355,N*.37,"rgba(10,8,20,.9)");ring(N*.2,N*.26,"rgba(190,170,130,.4)");x.setTransform(1,0,0,1,0,0);
      x.save();x.translate(N/2,N/2);const g=x.createLinearGradient(0,-N*.2,0,N*.2);["#f1d9a0","#d9b778","#efd59b","#c39b5c","#e8cc8f","#b98c4a"].forEach((c,i,a)=>g.addColorStop(i/(a.length-1),c));x.fillStyle=g;x.beginPath();x.ellipse(0,0,N*.2,N*.18,-.08,0,7);x.fill();x.restore();
      x.save();x.translate(N/2,N/2);x.rotate(-.42);x.scale(1,.38);x.beginPath();x.rect(-N,-N*0.02,2*N,N);x.clip();ring(N*.27,N*.44,"rgba(226,206,160,.9)");ring(N*.355,N*.37,"rgba(10,8,20,.95)");x.restore();}
    else{for(let i=0;i<700;i++){const a=R()*7,rr=Math.pow(R(),1.6)*N*.47,px=N/2+Math.cos(a)*rr,py=N/2+Math.sin(a)*rr,m=Math.pow(R(),2.6);x.fillStyle=m>.4?"#dfe8ff":"#fff";x.globalAlpha=1;x.beginPath();x.arc(px,py,.6+m*3.2,0,7);x.fill();}}
    return tex[k]=c;}
  /* السطوع المرئي لكل نجم: يظهر إذا كان أسطع من حد يقل كلما زادت الفتحة */
  const Rs=gmRnd(11),cl=[...Array(700)].map(()=>{const a=Rs()*7,rr=Math.pow(Rs(),1.6)*.47;return [Math.cos(a)*rr,Math.sin(a)*rr,Math.pow(Rs(),2.6)];});
  const tgSize={moon:1860,saturn:50,cluster:7200}; /* القطر الظاهري بالثانية القوسية تقريبًا */
  function vw(){const fov=21600/Math.max(1,S.mag),blur=xpSeen(S.d,S.mag),ep=xpExit(S.d,S.mag);return {fov,blur,ep};}
  function upd(){const V=vw(),G=xpGain(S.d),mx=xpMaxMag(S.d);
    xpRead(rd,[["أصغر تفصيلة يفصلها",xpFmt(xpRes(S.d),S.d<100?1:2)+" ثانية قوسية"],["أعلى تكبير مفيد تقريبًا",S.d===7?"بلا تلسكوب":mx+"×"],["يجمع ضوءًا أكثر من عينك",S.d===7?"هذه عينك نفسها":xpFmt(G)+" مرة","big"]]);
    say.textContent=S.d===7?"هذه عينك وحدها. اختر تلسكوبًا لتجمع ضوءًا أكثر.":S.mag>mx?"تجاوزت التكبير المفيد لهذه الفتحة: الصورة أكبر لكنها باهتة وضبابية، ولا تفاصيل جديدة.":S.mag<12&&S.tg!=="cluster"?"ارفع التكبير لترى الهدف أكبر.":"الصورة واضحة. جرّب فتحة أصغر أو تكبيرًا أكبر وقارن.";
    tick();}
  const tmp=document.createElement("canvas"),tx=tmp.getContext("2d");
  function frame(t){const {x,W,H}=cv;x.clearRect(0,0,W,H);x.fillStyle="#000";x.fillRect(0,0,W,H);const cx=W/2,cy=H/2,Rf=Math.min(W,H)*.47,V=vw(),pxPerAs=2*Rf/V.fov;
    x.save();x.beginPath();x.arc(cx,cy,Rf,0,7);x.clip();x.fillStyle="#03020c";x.fillRect(0,0,W,H);
    const brightExt=Math.min(1,.18+.82*Math.sqrt(V.ep/XP_EYE)),bpx=Math.max(.5,V.blur*pxPerAs);
    if(S.tg==="cluster"){const th=.55-.12*Math.log10(xpGain(S.d)); /* أخفت نجم يُرى: ينزل كلما كبرت الفتحة */
      const sz=tgSize.cluster*pxPerAs;let shown=0;
      for(const [u,v,m] of cl){const vis=m-th;if(vis<=0)continue;const px=cx+u*sz,py=cy+v*sz;if(Math.hypot(px-cx,py-cy)>Rf)continue;shown++;
        const r=Math.max(.7,Math.min(3.4,.7+vis*3))+Math.min(4,bpx*.5);x.globalAlpha=Math.min(1,.35+vis*1.6);x.fillStyle=m>.5?"#dfe8ff":"#fff";x.beginPath();x.arc(px,py,r,0,7);x.fill();}x.globalAlpha=1;S.nstars=shown;}
    else{const img=mk(S.tg),sz=tgSize[S.tg]*pxPerAs;
      if(sz>1){const k=Math.max(1,bpx),sw=Math.max(2,Math.round(sz/k)),sh=sw;tmp.width=sw;tmp.height=sh;tx.imageSmoothingEnabled=true;tx.clearRect(0,0,sw,sh);tx.drawImage(img,0,0,sw,sh);
        x.globalAlpha=brightExt;x.imageSmoothingEnabled=true;x.drawImage(tmp,cx-sz/2,cy-sz/2,sz,sz);x.globalAlpha=1;
        if(S.mag>xpMaxMag(S.d)&&S.d>7){x.fillStyle=`rgba(3,2,12,${Math.min(.45,(S.mag/xpMaxMag(S.d)-1)*.3)})`;x.fillRect(0,0,W,H);}}
      else{x.fillStyle="#fff";x.beginPath();x.arc(cx,cy,1.2,0,7);x.fill();}}
    x.restore();
    /* حافة العينية */
    const rim=x.createRadialGradient(cx,cy,Rf*.86,cx,cy,Rf);rim.addColorStop(0,"rgba(0,0,0,0)");rim.addColorStop(1,"rgba(0,0,0,.85)");x.fillStyle=rim;x.beginPath();x.arc(cx,cy,Rf,0,7);x.fill();
    x.strokeStyle="rgba(126,224,255,.45)";x.lineWidth=2;x.beginPath();x.arc(cx,cy,Rf,0,7);x.stroke();
    gmPill(x,(S.d===7?"عينك":S.d<1000?S.d+" مم":xpFmt(S.d/1000,1)+" م")+" · "+S.mag+"×",cx,H-16,{fs:11,c:"#9fe6ff"});}
  const stop=xpLoop(frame);const ro=new ResizeObserver(()=>cv.fit());ro.observe(bench);upd();return ()=>{stop();ro.disconnect();};}

/* ---------- بطاقة القاعة في الرئيسية وفي «جرّب بنفسك» ---------- */
function xpTease(){const a=el("a","xp-tease");a.href="#exp";const n=xpCount();
  a.innerHTML=`<div class="xp-tz-art" aria-hidden="true">${xpCardArt("elements")}</div><div class="xp-tz-tx"><span class="xp-kick">جديد · قاعة التجارب</span><h3>خمس تجارب تكتشف فيها بنفسك</h3><p>من أين جاءت ذرّاتك، وأطوار القمر، ولون النجم وسطوعه، واصنع ثقبًا أسود، والتلسكوب. توقّع، ثم جرّب، ثم اكتشف، وكل اكتشاف في دفترك.${n?" اكتشفت حتى الآن "+n+" من "+XP_N+".":""}</p><span class="gm-play">ادخل القاعة ←</span></div>`;return a;}
function xpHome(){const h=$("#xp-home");if(!h)return;XP=xpLoad();const s=el("section","sec");s.style.paddingTop="0";const w=el("div","wrap");w.append(xpTease());s.append(w);h.replaceChildren(s);}
