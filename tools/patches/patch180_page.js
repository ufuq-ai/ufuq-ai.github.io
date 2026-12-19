/* ===== 3.8 «حياة نجم» (#starlife): دورة حياة النجم بعمق، بطلب خالد (19 ديسمبر 2026) =====
   صديقة لخالد سألت «اسأل أفق» عن دورة حياة النجوم فجاءها جواب قصير، وحيّرتها جملة كتابها: «قوة الإشعاع تتغلب على قوة الجذب
   نحو المركز فيتمدد وتقل حرارته نسبيًا». هنا الرحلة كاملة بمسارين (نجم مثل الشمس، ونجم ضخم)، وشرح التمدد والبرودة خطوة بخطوة،
   ومختبر يحسب حرارة السطح من الحجم والسطوع (قانون ستيفان-بولتزمان)، والشمس ومنكب الجوزاء، وطبقات البصل.
   كل رقم من معلومات الموسوعة K245-K248 وK331-K338 أو من SLSRC، والأدلة الحرفية في tools/research/notes/starlife_3_8.json */
const SLSRC={"st":["https://science.nasa.gov/universe/stars/","ناسا: النجوم"],
 "ty":["https://science.nasa.gov/universe/stars/types/","ناسا: أنواع النجوم"],
 "sn":["https://science.nasa.gov/sun/facts/","ناسا: حقائق عن الشمس"],
 "gi":["https://science.nasa.gov/exoplanets/resources/life-and-death/chapter-6/","ناسا: الشيخوخة والتحول إلى عملاق"],
 "ch":["https://chandra.harvard.edu/stellarev/phases.html","ناسا (مرصد تشاندرا): مراحل تطور النجوم"],
 "es":["https://cesar.esa.int/upload/201809/mod_stellarevolution_booklet.pdf","وكالة الفضاء الأوروبية (برنامج CESAR): كتيّب تطور النجوم"],
 "lc":["https://imagine.gsfc.nasa.gov/educators/lessons/xray_spectra/background-lifecycles.html","ناسا: دورات حياة النجوم"],
 "bt":["https://science.nasa.gov/missions/hubble/what-is-betelgeuse-inside-the-strange-volatile-star/","ناسا (تلسكوب هابل): ما منكب الجوزاء؟"]};
/* المعلومات التي يظهر تحتها رابط الرحلة (في «اسأل أفق» والبحث وصفحات المواضيع) */
const SL_IDS=new Set(["K31","K32","K127","K245","K246","K247","K248","K250","K331","K332","K333","K334","K335","K336","K337","K338"]);
function slFor(e){if(!e||!SL_IDS.has(e.id))return null;const p=el("p","sl-gop"),a=el("a","sl-go");a.href="#starlife";
  a.innerHTML='<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="8.5" cy="13" r="6" fill="#ff8a4d"/><circle cx="19" cy="6.5" r="2.3" fill="#dfe8ff"/><circle cx="8.5" cy="13" r="2" fill="#fff3c4"/></svg><span>رحلة حياة نجم كاملة، بالرسوم ←</span>';
  a.onclick=()=>{if(typeof drawer!=="undefined"&&!drawer.hidden&&fullMQ.matches)closeDrawer();};p.append(a);return p;}
function slCta(){const a=el("a","lab-cta sl-cta");a.href="#starlife";
  a.innerHTML=`<div><span class="kick">رحلة كاملة بالرسوم</span><h3>حياة نجم، خطوة بخطوة</h3><p>من سحابة الغاز إلى القزم الأبيض أو المستعر الأعظم، ولماذا يتمدد العملاق الأحمر ويبرد سطحه وهو أسطع من قبل.</p><span class="link-btn">ابدأ الرحلة ←</span></div>${slMini()}`;return a;}
function slMini(){return `<svg class="mini-lc sl-mini" viewBox="0 0 240 70" aria-hidden="true"><defs><radialGradient id="slm-g"><stop offset="0" stop-color="#ffb070"/><stop offset=".7" stop-color="#ff6a3d"/><stop offset="1" stop-color="#ff6a3d" stop-opacity="0"/></radialGradient><radialGradient id="slm-s"><stop offset="0" stop-color="#fff6d8"/><stop offset=".55" stop-color="#ffd56b"/><stop offset="1" stop-color="#ffd56b" stop-opacity="0"/></radialGradient></defs>
  <path d="M18 35H222" stroke="rgba(220,205,255,.35)" stroke-width="1.5" stroke-dasharray="3 5"/>
  <circle cx="212" cy="35" r="9" fill="url(#slm-s)"/><circle cx="212" cy="35" r="4.5" fill="#fff1bd"/>
  <circle cx="132" cy="35" r="30" fill="url(#slm-g)"/><circle cx="132" cy="35" r="3" fill="#fff"/>
  <circle cx="52" cy="35" r="15" fill="none" stroke="#4fd8ff" stroke-opacity=".7" stroke-width="2"/><circle cx="52" cy="35" r="21" fill="none" stroke="#ff74c8" stroke-opacity=".45" stroke-width="1.5"/><circle cx="52" cy="35" r="3" fill="#eef3ff"/></svg>`;}

/* رسم كل مرحلة: مربع سماء داكن ثابت في الوضعين، ومعرّفات التدرج فريدة لكل رسم */
function slArt(k){const d={
  cloud:`<defs><radialGradient id="sa-c1"><stop offset="0" stop-color="#8f6bff" stop-opacity=".75"/><stop offset="1" stop-color="#8f6bff" stop-opacity="0"/></radialGradient><radialGradient id="sa-c2"><stop offset="0" stop-color="#ff74c8" stop-opacity=".5"/><stop offset="1" stop-color="#ff74c8" stop-opacity="0"/></radialGradient><radialGradient id="sa-c3"><stop offset="0" stop-color="#ffe3a6"/><stop offset="1" stop-color="#ffb35a" stop-opacity="0"/></radialGradient></defs>
    <ellipse class="sl-drift" cx="50" cy="56" rx="44" ry="30" fill="url(#sa-c1)"/><ellipse class="sl-drift2" cx="76" cy="70" rx="36" ry="24" fill="url(#sa-c2)"/><ellipse cx="66" cy="44" rx="30" ry="20" fill="url(#sa-c1)"/>
    <circle class="sl-pulse" cx="62" cy="58" r="9" fill="url(#sa-c3)"/><g fill="#fff"><circle cx="16" cy="18" r="1"/><circle cx="104" cy="24" r="1.3"/><circle cx="98" cy="102" r=".9"/><circle cx="20" cy="98" r="1.1"/></g>`,
  proto:`<defs><radialGradient id="sa-p1"><stop offset="0" stop-color="#fff2c8"/><stop offset=".45" stop-color="#ffb35a"/><stop offset="1" stop-color="#ff7a3d" stop-opacity="0"/></radialGradient><linearGradient id="sa-p2" x1="0" x2="1"><stop offset="0" stop-color="#8f6bff" stop-opacity="0"/><stop offset=".5" stop-color="#c3a6ff" stop-opacity=".8"/><stop offset="1" stop-color="#8f6bff" stop-opacity="0"/></linearGradient></defs>
    <path d="M60 8V40M60 80V112" stroke="#9fe6ff" stroke-opacity=".55" stroke-width="2.4" stroke-linecap="round" class="sl-jet"/>
    <ellipse cx="60" cy="60" rx="52" ry="10" fill="url(#sa-p2)" class="sl-spin"/><circle cx="60" cy="60" r="24" fill="url(#sa-p1)" class="sl-pulse"/>`,
  main:`<defs><radialGradient id="sa-m1"><stop offset="0" stop-color="#fffbe6"/><stop offset=".55" stop-color="#ffd56b"/><stop offset=".8" stop-color="#ffb84a"/><stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient></defs>
    <circle cx="60" cy="60" r="34" fill="url(#sa-m1)" class="sl-pulse"/>
    <g stroke-width="3" stroke-linecap="round" fill="none"><g stroke="#c3a6ff"><path d="M60 6v14M55 15l5 5 5-5"/><path d="M60 114v-14M55 105l5-5 5 5"/></g><g stroke="#ffd56b"><path d="M6 60h14M11 55l-5 5 5 5"/><path d="M114 60h-14M109 55l5 5-5 5"/></g></g>`,
  shell:`<defs><radialGradient id="sa-h1"><stop offset="0" stop-color="#ffe9b0"/><stop offset=".7" stop-color="#ffb35a"/><stop offset="1" stop-color="#ff8a3d" stop-opacity="0"/></radialGradient></defs>
    <circle cx="60" cy="60" r="44" fill="url(#sa-h1)" class="sl-grow"/><circle cx="60" cy="60" r="15" fill="none" stroke="#ff7a3d" stroke-width="5" class="sl-ring"/><circle cx="60" cy="60" r="10" fill="#d9d2f0"/>`,
  giant:`<defs><radialGradient id="sa-g1"><stop offset="0" stop-color="#ffc38a"/><stop offset=".6" stop-color="#ff7a45"/><stop offset=".86" stop-color="#e8502e"/><stop offset="1" stop-color="#e8502e" stop-opacity="0"/></radialGradient></defs>
    <circle cx="60" cy="60" r="56" fill="url(#sa-g1)" class="sl-boil"/><circle cx="60" cy="60" r="3.2" fill="#fff"/><circle cx="60" cy="60" r="9" fill="none" stroke="#fff3c4" stroke-dasharray="2 3" stroke-opacity=".8"/>`,
  flash:`<defs><radialGradient id="sa-f1"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#e6f3ff"/><stop offset="1" stop-color="#9fe6ff" stop-opacity="0"/></radialGradient><radialGradient id="sa-f2"><stop offset="0" stop-color="#ff9a5a" stop-opacity=".55"/><stop offset="1" stop-color="#ff6a3d" stop-opacity="0"/></radialGradient></defs>
    <circle cx="60" cy="60" r="56" fill="url(#sa-f2)"/><circle cx="60" cy="60" r="22" fill="url(#sa-f1)" class="sl-flash"/>`,
  pn:`<defs><radialGradient id="sa-n1"><stop offset=".55" stop-color="#4fd8ff" stop-opacity="0"/><stop offset=".72" stop-color="#4fd8ff" stop-opacity=".55"/><stop offset=".86" stop-color="#ff74c8" stop-opacity=".5"/><stop offset="1" stop-color="#ff74c8" stop-opacity="0"/></radialGradient></defs>
    <circle cx="60" cy="60" r="52" fill="url(#sa-n1)" class="sl-expand"/><ellipse cx="60" cy="60" rx="30" ry="38" fill="none" stroke="#9fe6ff" stroke-opacity=".45" stroke-width="2" transform="rotate(28 60 60)"/><circle cx="60" cy="60" r="3.2" fill="#fff"/>`,
  wd:`<defs><radialGradient id="sa-w1"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="#dfe8ff"/><stop offset="1" stop-color="#9fb8ff" stop-opacity="0"/></radialGradient></defs>
    <circle cx="60" cy="60" r="20" fill="url(#sa-w1)" class="sl-pulse"/><circle cx="60" cy="60" r="5" fill="#fff"/><g fill="#fff" opacity=".7"><circle cx="20" cy="26" r="1"/><circle cx="98" cy="30" r="1.2"/><circle cx="92" cy="96" r="1"/><circle cx="26" cy="92" r=".9"/></g>`,
  rsg:`<defs><radialGradient id="sa-r1"><stop offset="0" stop-color="#ffb070"/><stop offset=".55" stop-color="#ff5a36"/><stop offset=".85" stop-color="#c22d2a"/><stop offset="1" stop-color="#c22d2a" stop-opacity="0"/></radialGradient></defs>
    <circle cx="60" cy="60" r="74" fill="url(#sa-r1)" class="sl-boil"/><circle cx="44" cy="46" r="10" fill="#ff8a5a" opacity=".35"/><circle cx="76" cy="74" r="13" fill="#a8241f" opacity=".3"/><circle cx="60" cy="60" r="2.6" fill="#fff"/>`,
  onion:`<g class="sl-pulse"><circle cx="60" cy="60" r="54" fill="#e8502e" opacity=".85"/><circle cx="60" cy="60" r="44" fill="#ffb35a"/><circle cx="60" cy="60" r="34" fill="#8f6bff"/><circle cx="60" cy="60" r="25" fill="#4fd8ff"/><circle cx="60" cy="60" r="16" fill="#4fe3a1"/><circle cx="60" cy="60" r="8" fill="#9aa3b5"/></g>`,
  iron:`<circle cx="60" cy="60" r="54" fill="#e8502e" opacity=".5"/><circle cx="60" cy="60" r="30" fill="#4fe3a1" opacity=".35"/><circle cx="60" cy="60" r="12" fill="#9aa3b5" class="sl-crush"/>
    <g stroke="#fff" stroke-width="2.6" stroke-linecap="round" fill="none" opacity=".9"><path d="M60 22v14M55 31l5 5 5-5"/><path d="M60 98V84M55 89l5-5 5 5"/><path d="M22 60h14M31 55l5 5-5 5"/><path d="M98 60H84M89 55l-5 5 5 5"/></g>`,
  sn:`<defs><radialGradient id="sa-s1"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#fff1c4"/><stop offset=".62" stop-color="#ff8a4d" stop-opacity=".7"/><stop offset="1" stop-color="#ff4d6d" stop-opacity="0"/></radialGradient></defs>
    <g class="sl-burst"><circle cx="60" cy="60" r="58" fill="url(#sa-s1)"/><g stroke="#fff3c4" stroke-width="2" stroke-linecap="round" opacity=".85"><path d="M60 4v16M60 100v16M4 60h16M100 60h16M20 20l11 11M100 100l-11-11M100 20 89 31M20 100l11-11"/></g></g>`,
  rem:`<defs><radialGradient id="sa-x1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#9fe6ff"/><stop offset="1" stop-color="#4fd8ff" stop-opacity="0"/></radialGradient></defs>
    <g class="sl-spin2"><path d="M34 22 30 60 34 98" stroke="#9fe6ff" stroke-opacity=".5" stroke-width="2" fill="none"/></g><circle cx="32" cy="60" r="11" fill="url(#sa-x1)"/><circle cx="32" cy="60" r="3.2" fill="#fff"/>
    <ellipse cx="86" cy="60" rx="26" ry="8" fill="none" stroke="#ffb35a" stroke-width="3.4" stroke-opacity=".9" transform="rotate(-18 86 60)"/><circle cx="86" cy="60" r="11" fill="#000" stroke="#ffd28a" stroke-opacity=".5"/>`};
  return `<svg viewBox="0 0 120 120" role="presentation" aria-hidden="true" focusable="false">${d[k]||""}</svg>`;}

/* المراحل: [رسم، عنوان، شريحة الزمن، نص، المعلومة في الموسوعة، رابط داخلي اختياري] */
const SL_COMMON=[
 ["cloud","سحابة من الغاز والغبار","البداية","يبدأ كل نجم في سحابة جزيئية باردة، كتلتها بين ألف وعشرة ملايين ضعف كتلة الشمس. تشد الجاذبية كتلة منها فتنهار على نفسها.","K245"],
 ["proto","نجم رضيع","النجم الأولي","تسخن المادة المنهارة ويتكوّن «نجم أولي». وحين يسخن قلبه بما يكفي تبدأ أنوية الهيدروجين تندمج فتصير هيليومًا، فيولد النجم.","K245"]];
const SL_PATHS={
 sun:{name:"نجم مثل الشمس",note:"كتلته أقل من نحو 8 أضعاف كتلة الشمس. ينتهي بهدوء، بلا انفجار.",stages:[
  ["main","سنوات الاستقرار","أطول مرحلة","الجاذبية تشد إلى الداخل، والطاقة من الاندماج تسخّن الغاز فيدفع إلى الخارج. ما دامتا متعادلتين بقي النجم ثابتًا. والشمس في منتصف هذه المرحلة تقريبًا.","K331"],
  ["shell","ينفد الهيدروجين في القلب","البداية من النهاية","يتوقف الاندماج في القلب فينكمش ويسخن، فيشتعل الهيدروجين في قشرة حوله، وتخرج طاقة أكثر من قبل تنفخ الطبقات الخارجية.","K332","#sl-why"],
  ["giant","عملاق أحمر","قطره أكبر نحو 100 مرة","يبرد سطحه فيصير لونه برتقاليًا محمرًا، لكنه أسطع من قبل. وحين تصل الشمس إلى هنا قد تبتلع عطارد والزهرة، وربما الأرض.","K333"],
  ["flash","وميض الهيليوم","نحو 100 مليون كلفن","ينكمش قلب الهيليوم ويسخن حتى نحو 100 مليون كلفن، فيشتعل الهيليوم فجأة ويصير كربونًا، ثم يستقر النجم من جديد.","K334"],
  ["pn","السديم الكوكبي","يتخلى عن طبقاته","تنفصل الطبقات الخارجية وتتمدد في الفضاء سحابةً متوهجة من الغاز والغبار. والشمس ستفقد هكذا نحو نصف كتلتها.","K248"],
  ["wd","قزم أبيض","جمرة بحجم الأرض","يبقى القلب وحده: جمرة بحجم الأرض تقريبًا، أثقل منها مئات آلاف المرات، تبرد ببطء على مدى مليارات السنين.","K248"]]},
 big:{name:"نجم ضخم",note:"كتلته أكثر من نحو 8 أضعاف كتلة الشمس. يعيش بسرعة وينتهي بانفجار.",stages:[
  ["main","سنوات الاستقرار، لكنها قصيرة","نحو 10 ملايين سنة","يحرق وقوده أسرع بكثير من الشمس: نجم كتلته نحو 20 ضعف كتلة الشمس يدمج الهيدروجين نحو 10 ملايين سنة فقط.","K246"],
  ["rsg","عملاق أحمر فائق","مثل منكب الجوزاء","ينفد هيدروجين القلب فيتضخم النجم إلى عملاق فائق. ويبرد سطحه ويحمرّ للسبب نفسه: طاقة أكثر تتوزع على مساحة أكبر بكثير.","K338","#sl-why"],
  ["onion","طبقات البصل","السيليكون: نحو أسبوع","هيليوم ثم كربون ثم أكسجين ثم سيليكون، كل وقود يحترق في طبقة حول القلب، وكل مرحلة أقصر من التي قبلها.","K336","#sl-onion"],
  ["iron","قلب من حديد","ينهار في أقل من ثانية","حين يصير القلب حديدًا يتوقف الاندماج، فلا يبقى ما يسند القلب، فينهار على نفسه حتى توقفه القوى بين الأنوية فيرتد.","K247"],
  ["sn","مستعر أعظم","انفجار هائل","ترتد موجة صدمية عبر النجم فتمزقه، وتنتشر في الفضاء العناصر التي صنعها في حياته.","K247"],
  ["rem","نجم نيوتروني أو ثقب أسود","حسب الكتلة","من 8 إلى 20 ضعف كتلة الشمس تقريبًا يبقى نجم نيوتروني، قطعة منه بحجم مكعب السكر تزن نحو مليار طن. والأثقل يترك ثقبًا أسود.","K335"]]}};
/* خطوات «لماذا يتمدد ويبرد؟»: [عنوان، نص، حجم الغلاف، لونه، حجم القلب، لونه، القشرة، الجاذبية %، الدفع %] */
const SL_WHY=[
 ["1. توازن","في النجم الشاب تشد الجاذبية إلى الداخل، والطاقة الخارجة من اندماج الهيدروجين في القلب تسخّن الغاز فيدفع إلى الخارج. القوتان متعادلتان، فيبقى حجمه ثابتًا.",.42,"#ffd56b",1,"#fff3c4",0,50,50],
 ["2. نفد الهيدروجين في القلب","صار القلب هيليومًا لا يندمج بعد، فتوقف الدفع من المركز وغلبت الجاذبية: ينكمش القلب، ومع الانكماش يسخن أكثر.",.42,"#ffd56b",.62,"#d9d2f0",0,64,36],
 ["3. تشتعل القشرة","حرارة القلب المنكمش تكفي لإشعال الهيدروجين في قشرة رقيقة حوله، فتخرج من النجم طاقة أكثر من قبل وتدفع الطبقات الخارجية.",.5,"#ffc069",.55,"#f4efff",1,38,62],
 ["4. عملاق أحمر","تنتفخ الطبقات الخارجية حتى يكبر القطر نحو مئة مرة، ثم يتعادل الشد والدفع من جديد بحجم أكبر. السطح صار أبرد لأن الطاقة تتوزع على مساحة أكبر بكثير، والنجم كله أسطع.",1,"#ff7a45",.5,"#ffffff",1,50,50]];

function renderStarLife(){
  setNav("");
  let path="sun";try{if(store.get("ufuq-sl")==="big")path="big";}catch(_){}
  view.innerHTML=`
  <section class="page-head sl-head"><div class="wrap narrow">
    <div class="crumb"><a href="#home">الرئيسية</a> / <a href="#topic-astrophysics">${CAT_NAMES.astrophysics||"الفيزياء الفلكية"}</a></div>
    <h1>حياة نجم</h1>
    <p class="muted">كل نجم تراه الليلة يمر برحلة واحدة تقريبًا: يولد في سحابة، ويعيش طويلًا متوازنًا، ثم يشيخ فيتضخم. أما نهايته فتحددها كتلته: جمرة بيضاء هادئة، أو انفجار يضيء المجرة.</p>
  </div></section>
  <section class="sec sl-sec"><div class="wrap narrow">
    <div class="sl-switch" role="group" aria-label="اختر النجم">
      <button type="button" data-p="sun"><i class="sl-dot sun"></i>نجم مثل الشمس</button>
      <button type="button" data-p="big"><i class="sl-dot big"></i>نجم ضخم</button>
    </div>
    <p class="sl-pnote" id="sl-pnote" role="status"></p>
    <ol class="sl-road" id="sl-road"></ol>
  </div></section>

  <section class="sec sl-sec" id="sl-why"><div class="wrap narrow">
    <span class="sl-kick">السؤال الذي يحيّر الطلاب</span>
    <h2>لماذا يتمدد العملاق الأحمر ويبرد سطحه؟</h2>
    <figure class="sl-why">
      <div class="sl-whysky"><svg viewBox="0 0 300 220" aria-hidden="true">
        <defs><radialGradient id="slw-env"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".7" stop-color="#fff" stop-opacity="0"/></radialGradient><radialGradient id="slw-sh"><stop offset=".6" stop-color="#ff7a3d" stop-opacity="0"/><stop offset=".82" stop-color="#ffb35a" stop-opacity=".95"/><stop offset="1" stop-color="#ff7a3d" stop-opacity="0"/></radialGradient></defs>
        <g fill="#fff" opacity=".6"><circle cx="20" cy="22" r="1"/><circle cx="282" cy="40" r="1.3"/><circle cx="268" cy="196" r=".9"/><circle cx="34" cy="190" r="1.1"/><circle cx="150" cy="12" r=".8"/></g>
        <g class="sl-sc" id="slw-env-g" style="transform:scale(.42)"><circle cx="150" cy="110" r="100" id="slw-env-c" fill="#ffd56b"/><circle cx="150" cy="110" r="100" fill="url(#slw-env)"/></g>
        <g class="sl-sc" id="slw-sh-g" style="opacity:0"><circle cx="150" cy="110" r="24" fill="url(#slw-sh)"/></g>
        <g class="sl-sc" id="slw-core-g"><circle cx="150" cy="110" r="13" id="slw-core-c" fill="#fff3c4"/></g>
        <circle cx="150" cy="110" r="42" fill="none" stroke="rgba(240,232,255,.75)" stroke-width="1.4" stroke-dasharray="3 4" id="slw-ref"/>
      </svg>
      <div class="sl-wlab"><span><i class="sl-key core"></i>القلب</span><span><i class="sl-key shell"></i>قشرة تحرق الهيدروجين</span><span><i class="sl-key ref"></i>حجم النجم الأول</span><small>الرسم ليس بالمقياس الحقيقي: القطر يكبر نحو 100 مرة</small></div></div>
      <div class="sl-meter" aria-hidden="true">
        <div><span>الجاذبية تشد إلى الداخل</span><b><i id="slw-g"></i></b></div>
        <div><span>الطاقة تدفع إلى الخارج</span><b><i id="slw-p"></i></b></div>
      </div>
      <figcaption><h3 id="slw-t"></h3><p id="slw-x"></p></figcaption>
      <div class="sl-steps"><button type="button" class="btn btn-line" id="slw-prev">→ السابق</button><span class="sl-dots" id="slw-dots" aria-hidden="true"></span><button type="button" class="btn btn-accent" id="slw-next">التالي ←</button></div>
    </figure>
    <div class="sl-book">
      <span class="sl-kick">جملة الكتاب المدرسي</span>
      <blockquote>«قوة الإشعاع تتغلب على قوة الجذب نحو المركز فيتمدد وتقل حرارته نسبيًا»</blockquote>
      <p>الجملة صحيحة، لكنها مختصرة جدًا. وهذا معنى كل جزء منها:</p>
      <ul>
        <li><b>«قوة الإشعاع»:</b> الطاقة الزائدة التي تخرج من القشرة المشتعلة حول القلب، فتسخّن الغاز وتدفعه إلى الخارج.</li>
        <li><b>«تتغلب على قوة الجذب»:</b> مؤقتًا فقط. يتمدد النجم حتى يتعادل الدفع والجاذبية من جديد، فيستقر بحجم أكبر بكثير.</li>
        <li><b>«وتقل حرارته نسبيًا»:</b> المقصود حرارة السطح. أما القلب فصار أسخن من قبل.</li>
      </ul>
      <div class="sl-three"><div><b>القلب</b><span>أصغر وأسخن</span></div><div><b>السطح</b><span>أكبر وأبرد</span></div><div><b>النجم كله</b><span>أسطع من قبل</span></div></div>
    </div>
  </div></section>

  <section class="sec sl-sec" id="sl-lab"><div class="wrap narrow">
    <span class="sl-kick">جرّب بنفسك</span>
    <h2>كيف يكون النجم أبرد وأسطع في الوقت نفسه؟</h2>
    <p class="muted">سطوع النجم كله يعتمد على مساحة سطحه وعلى حرارته معًا. كبّر النجم وزد سطوعه، وشاهد ماذا يحدث لحرارة سطحه.</p>
    <div class="sl-lab">
      <div class="sl-labsky"><div class="sl-ref-sun" title="حجم الشمس اليوم"></div><div class="sl-star" id="sl-star"></div><span class="sl-labcap">الدائرة المنقطة: الشمس اليوم</span></div>
      <div class="sl-ctl">
        <label for="sl-r">قطر النجم: <b id="sl-rv"></b></label><input type="range" id="sl-r" min="0" max="1000" step="1">
        <label for="sl-l">سطوعه كله: <b id="sl-lv"></b></label><input type="range" id="sl-l" min="0" max="1000" step="1">
        <div class="sl-pre"><button type="button" class="btn btn-line" data-r="1" data-l="1">الشمس اليوم</button><button type="button" class="btn btn-line" data-r="100" data-l="1000">مثال لعملاق أحمر</button></div>
      </div>
      <div class="sl-out" role="status" aria-live="polite">
        <div><span>حرارة السطح</span><b id="sl-t"></b></div>
        <div><span>ما يطلقه كل متر مربع من سطحه</span><b id="sl-f"></b></div>
      </div>
      <p class="sl-fine">الحساب بقانون ستيفان-بولتزمان: السطوع = مساحة السطح × (الحرارة)<sup>4</sup>، وحرارة سطح الشمس نحو 5,800 كلفن. الأرقام في المثال للتوضيح، لا لنجم بعينه.</p>
    </div>
  </div></section>

  <section class="sec sl-sec"><div class="wrap narrow">
    <span class="sl-kick">نجمان نعرفهما</span>
    <h2>الشمس ومنكب الجوزاء</h2>
    <div class="sl-two">
      <article class="sl-card sun">
        <h3>الشمس</h3>
        <div class="sl-life" aria-hidden="true"><i style="width:${(4.6/9.6*100).toFixed(1)}%"></i><b style="inset-inline-start:${(4.6/9.6*100).toFixed(1)}%">الآن</b></div>
        <div class="sl-lifeax"><span>ولدت</span><span>قزم أبيض</span></div>
        <ul class="sl-stats"><li><b>نحو 4.6 مليار سنة</b><span>عمرها</span></li><li><b>نحو 5 مليارات سنة</b><span>باقية قبل أن تصير قزمًا أبيض (تقدير)</span></li></ul>
        <p>نجم متوسط في منتصف عمره تقريبًا. ستصير عملاقًا أحمر ثم قزمًا أبيض، وهي أخف من أن تنفجر.</p>
        <a class="link-btn" href="#k-K337">في الموسوعة ←</a>
      </article>
      <article class="sl-card bet">
        <h3>منكب الجوزاء</h3>
        <ul class="sl-stats"><li><b>نحو 15 شمسًا</b><span>كتلته</span></li><li><b>نحو 10 ملايين سنة</b><span>عمره</span></li><li><b>نحو 700 سنة ضوئية</b><span>بعده عنا</span></li><li><b>نحو 100,000 سنة</b><span>قبل انفجاره على الأرجح (تقدير غير مؤكد)</span></li></ul>
        <p>عملاق أحمر فائق في كوكبة الجبار. الشمس أكبر منه عمرًا بنحو 460 مرة، لكنه سيموت قبلها بكثير: النجوم الضخمة تعيش بسرعة.</p>
        <a class="link-btn" href="#k-K338">في الموسوعة ←</a>
      </article>
    </div>
  </div></section>

  <section class="sec sl-sec" id="sl-onion"><div class="wrap narrow">
    <span class="sl-kick">داخل النجم الضخم</span>
    <h2>طبقات البصل: كل وقود أسرع من الذي قبله</h2>
    <p class="muted">كم يدوم كل وقود في قلب نجم كتلته نحو 20 ضعف كتلة الشمس. والأشرطة بمقياس مضغوط (لوغاريتمي)، وإلا ما ظهر الأسبوع بجانب ملايين السنين.</p>
    <div class="sl-ob" id="sl-ob"></div>
    <p class="sl-fine">من نماذج تطور النجوم (وكالة الفضاء الأوروبية)، فهي تقديرات تقريبية. وانهيار قلب الحديد من ناسا.</p>
  </div></section>

  <section class="sec sl-sec"><div class="wrap narrow">
    <span class="sl-kick">اسأل أفق عنها</span>
    <h2>أسئلة يجيبك عنها أفق</h2>
    <div class="schips sl-ask" id="sl-ask"></div>
    <h3 class="sl-srch">المصادر</h3>
    <ul class="sl-src" id="sl-src"></ul>
  </div></section>`;

  /* المسار */
  const road=$("#sl-road"),note=$("#sl-pnote");
  function paint(){
    document.querySelectorAll(".sl-switch button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.p===path));
    const P=SL_PATHS[path];note.textContent=P.note;road.replaceChildren();road.dataset.p=path;
    [...SL_COMMON,...P.stages].forEach(([art,t,chip,x,id,jump],i)=>{
      const li=el("li","sl-st sl-"+art),a=el("div","sl-art");a.innerHTML=slArt(art);
      const tx=el("div","sl-tx"),hd=el("div","sl-hd");hd.append(el("span","sl-n",String(i+1)),el("h3",null,t));
      tx.append(hd,el("span","sl-chip",chip),el("p",null,x));
      const ln=el("div","sl-lnk");
      if(jump){const j=el("a","link-btn",jump==="#sl-why"?"لماذا يحدث هذا؟ ↓":"شاهد الطبقات ↓");j.href=jump;j.onclick=ev=>{ev.preventDefault();const t2=$(jump);if(t2)t2.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});};ln.append(j);}
      const e=KB_BY_ID[id];if(e){const g=el("a","link-btn quiet","في الموسوعة ←");g.href="#k-"+id;ln.append(g);}
      tx.append(ln);li.append(a,tx);road.append(li);});}
  document.querySelectorAll(".sl-switch button").forEach(b=>b.onclick=()=>{if(path===b.dataset.p)return;path=b.dataset.p;try{store.set("ufuq-sl",path);}catch(_){}paint();});
  paint();

  /* لماذا يتمدد ويبرد؟ */
  let w=0;const dots=$("#slw-dots");SL_WHY.forEach(()=>dots.append(el("i")));
  function why(){const [t,x,env,ec,core,cc,sh,g,p]=SL_WHY[w];
    $("#slw-t").textContent=t;$("#slw-x").textContent=x;
    $("#slw-env-g").style.transform="scale("+env+")";$("#slw-env-c").style.fill=ec;
    $("#slw-core-g").style.transform="scale("+core+")";$("#slw-core-c").style.fill=cc;
    $("#slw-sh-g").style.opacity=sh;$("#slw-sh-g").style.transform="scale("+(sh?core*1.25:core)+")";
    $("#slw-g").style.width=g+"%";$("#slw-p").style.width=p+"%";
    $("#slw-prev").disabled=w===0;$("#slw-next").textContent=w===SL_WHY.length-1?"من البداية ↺":"التالي ←";
    [...dots.children].forEach((d,i)=>d.classList.toggle("on",i===w));}
  $("#slw-prev").onclick=()=>{if(w>0){w--;why();}};
  $("#slw-next").onclick=()=>{w=w===SL_WHY.length-1?0:w+1;why();};
  why();

  /* مختبر الحرارة: القطر من 1 إلى 200 ضعف الشمس، والسطوع من 1 إلى 5,000 ضعفها (مقياس لوغاريتمي) */
  const R=$("#sl-r"),L=$("#sl-l"),RMAX=200,LMAX=5000;
  const toV=(x,max)=>Math.round(Math.log(x)/Math.log(max)*1000),fromV=(v,max)=>Math.exp(v/1000*Math.log(max));
  const nice=x=>x<10?Math.round(x*10)/10:x<100?Math.round(x):Math.round(x/10)*10;
  function lab(){const r=nice(fromV(+R.value,RMAX)),l=nice(fromV(+L.value,LMAX)),T=5800*Math.pow(l,.25)/Math.sqrt(r),f=l/(r*r);
    $("#sl-rv").textContent=r===1?"مثل الشمس":"أكبر من الشمس "+r.toLocaleString("en-US")+" مرة";
    $("#sl-lv").textContent=l===1?"مثل الشمس":"أسطع من الشمس "+l.toLocaleString("en-US")+" مرة";
    $("#sl-t").textContent="نحو "+(Math.round(T/100)*100).toLocaleString("en-US")+" كلفن";
    $("#sl-f").textContent=f>=.995&&f<=1.005?"مثل سطح الشمس":f<1?(f<.01?"أقل من 1%":Math.round(f*100)+"%")+" مما يطلقه سطح الشمس":nice(f).toLocaleString("en-US")+" أضعاف سطح الشمس";
    const s=$("#sl-star"),d=24+(214-24)*Math.log(r)/Math.log(RMAX);s.style.width=s.style.height=d+"px";
    const c=slTempRGB(T);s.style.background=`radial-gradient(circle at 50% 50%,#fff 0%,${c} ${T>5000?38:22}%,${c} 72%,rgba(0,0,0,0) 100%)`;s.style.boxShadow=`0 0 ${Math.round(14+d/5)}px ${c}`;}
  [R,L].forEach(i=>i.addEventListener("input",lab));
  document.querySelectorAll(".sl-pre button").forEach(b=>b.onclick=()=>{R.value=toV(+b.dataset.r,RMAX);L.value=toV(+b.dataset.l,LMAX);lab();});
  R.value=0;L.value=0;lab();

  /* طبقات البصل */
  const OB=[["الهيدروجين","#e8502e","نحو 10 ملايين سنة",3.156e14],["الهيليوم","#ffb35a","نحو مليون سنة",3.156e13],["الكربون","#8f6bff","نحو ألف سنة",3.156e10],["الأكسجين","#4fd8ff","نحو سنة",3.156e7],["السيليكون","#4fe3a1","نحو أسبوع",6.05e5],["انهيار قلب الحديد","#9aa3b5","أقل من ثانية",1]];
  const ob=$("#sl-ob"),LM=Math.log10(3.156e14);
  OB.forEach(([n,c,t,s])=>{const r=el("div","sl-orow");r.style.setProperty("--c",c);
    const bar=el("div","sl-obar"),i=el("i");i.style.width=Math.max(2.5,Math.log10(s)/LM*100)+"%";bar.append(i);
    r.append(el("span","sl-on",n),bar,el("b",null,t));ob.append(r);});

  /* أسئلة لأفق */
  const ak=$("#sl-ask");["K332","K333","K334","K335","K336","K337","K338","K31"].forEach(id=>{const e=KB_BY_ID[id];if(!e)return;const c=el("button","schip",e.t);c.type="button";c.onclick=()=>openDrawer(e.t);ak.append(c);});
  const sl=$("#sl-src");Object.values(SLSRC).forEach(([u,n])=>{const li=el("li"),a=el("a",null,n);a.href=u;a.target="_blank";a.rel="noopener noreferrer";li.append(a);sl.append(li);});
}
/* لون النجم من حرارة سطحه، للمختبر فقط: ألوان مشبعة قليلًا لتظهر الفروق على الشاشة (الأحمر البرتقالي للبارد، والأبيض المزرق للحار) */
const SL_TC=[[2400,[255,74,38]],[3300,[255,112,56]],[4300,[255,160,84]],[5800,[255,226,150]],[7500,[246,244,255]],[12000,[166,192,255]],[40000,[130,160,255]]];
function slTempRGB(T){let i=0;while(i<SL_TC.length-2&&T>SL_TC[i+1][0])i++;const [a,A]=SL_TC[i],[b,B]=SL_TC[i+1],u=Math.max(0,Math.min(1,(T-a)/(b-a)));
  return "rgb("+A.map((v,j)=>Math.round(v+(B[j]-v)*u)).join(",")+")";}
