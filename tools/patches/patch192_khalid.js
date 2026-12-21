/* 3.17.1: ملف خالد كاملًا (بطلبه: «حط في ملفي انجزاتي و افكاري و مشاريعي … نفس المستوى»).
   إنجازاته (أسبوع الفضاء العالمي 2026 ومسابقة «مداك»)، ومشاريعه، وطريقة تفكيره واهتماماته. كلها من كلامه هو،
   وبلا شيء عن عمره أو مدرسته أو عائلته أو من أين هو، فالموقع عام. وليست معلومات من الموسوعة، فلا تدخل «اسأل أفق». */
const TM_ICON={
 medal:`<svg viewBox="0 0 80 100"><defs><linearGradient id="tmm-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3d6"/><stop offset=".45" stop-color="#ffcd7a"/><stop offset="1" stop-color="#d98a2b"/></linearGradient><linearGradient id="tmm-r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b5cff"/><stop offset="1" stop-color="#4a2bb0"/></linearGradient></defs>
<path d="M22 2h14l10 34H32z" fill="url(#tmm-r)"/><path d="M58 2H44L34 36h14z" fill="#6b45e6"/><circle cx="40" cy="64" r="30" fill="url(#tmm-g)"/><circle cx="40" cy="64" r="23" fill="none" stroke="#fff6e0" stroke-opacity=".7" stroke-width="1.5"/>
<path d="M40 47l4.6 9.4 10.4 1.5-7.5 7.3 1.8 10.3L40 70.6l-9.3 4.9 1.8-10.3-7.5-7.3 10.4-1.5z" fill="#fff8e8" opacity=".95"/><circle class="tm-shine" cx="30" cy="52" r="5" fill="#fff" opacity=".5"/></svg>`,
 suit:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="5"/><path d="M9.5 7.5a3 3 0 0 1 5 0"/><path d="M5 21v-3a7 7 0 0 1 14 0v3"/><path d="M10 16h4"/></svg>`,
 band:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="6" width="10" height="12" rx="3"/><path d="M9 6V3h6v3M9 18v3h6v-3"/><path d="M9 12h1.5l1-2 1.5 4 1-2H15"/></svg>`,
 tube:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v15a2 2 0 0 0 4 0V3"/><path d="M10 9h4M10 13h4"/><path d="M12 21.5v.01"/></svg>`,
 yt:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5.5" width="18" height="13" rx="4"/><path d="M10.5 9.5v5l4-2.5z" fill="currentColor"/></svg>`,
 case:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5.5 5.5"/><path d="M10.5 8v3l2 1.5"/></svg>`,
 md:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h10l4 4v12H5z"/><path d="M15 4v4h4"/><path d="M8.5 12.5h7M8.5 16h4.5"/><circle cx="16.5" cy="16" r=".6" fill="currentColor"/></svg>`,
 phones:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4.5" height="7" rx="1.6"/><rect x="16.5" y="14" width="4.5" height="7" rx="1.6"/></svg>`,
 team:`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="2.6"/><circle cx="12" cy="3.8" r="1.6"/><circle cx="19.8" cy="9.5" r="1.6"/><circle cx="16.8" cy="19" r="1.6"/><circle cx="7.2" cy="19" r="1.6"/><circle cx="4.2" cy="9.5" r="1.6"/><path d="M12 5.4v4M18.3 10.1l-3.8 1.2M15.9 17.6l-2.4-3.4M8.1 17.6l2.4-3.4M5.7 10.1l3.8 1.2"/></svg>`
};
/* أنبوب «فلتريشن»: مكبس يضغط ماء ملوّثًا عبر القطن ثم الرمل ثم الفحم النشط */
function tmFilter(){const r=mulberry32(2026);let s="",c="",k="";
  for(let i=0;i<26;i++)s+=`<circle cx="${(172+r()*36).toFixed(1)}" cy="${(108+r()*38).toFixed(1)}" r="${(1+r()*1.3).toFixed(1)}" fill="#b88a4e" opacity=".8"/>`;
  for(let i=0;i<9;i++)c+=`<circle cx="${(174+r()*32).toFixed(1)}" cy="${(76+r()*24).toFixed(1)}" r="${(4+r()*3).toFixed(1)}" fill="#fff" opacity=".55"/>`;
  for(let i=0;i<22;i++)k+=`<rect x="${(172+r()*34).toFixed(1)}" y="${(152+r()*34).toFixed(1)}" width="${(2+r()*2.5).toFixed(1)}" height="${(2+r()*2.5).toFixed(1)}" fill="#55556a" transform="rotate(${Math.round(r()*80)} 190 170)"/>`;
  const lab=(y,t,yy)=>`<path d="M166 ${y}H${136}" stroke="#b3abd0" stroke-opacity=".5" stroke-width="1"/><text x="130" y="${yy||y+4}" text-anchor="end" class="tf-l">${t}</text>`;
  return `<svg viewBox="0 0 240 262" aria-hidden="true" style="direction:ltr"><defs><linearGradient id="tmf-w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a5a2e"/><stop offset="1" stop-color="#5e4a30"/></linearGradient><linearGradient id="tmf-g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".3" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="#fff" stop-opacity=".12"/></linearGradient></defs>
<g class="tf-pist"><rect x="187" y="4" width="6" height="22" rx="2" fill="#c4abff"/><rect x="168" y="24" width="44" height="10" rx="3" fill="#8b5cff"/><path d="M228 10v26m-5-6 5 6 5-6" stroke="#ffcd7a" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
<rect x="168" y="36" width="44" height="30" fill="url(#tmf-w)" opacity=".85"/><rect x="168" y="66" width="44" height="38" fill="#e9e4f5"/>${c}<rect x="168" y="104" width="44" height="46" fill="#d8b27a"/>${s}<rect x="168" y="150" width="44" height="42" fill="#232330"/>${k}
<path d="M168 36V200q0 8 8 8h28q8 0 8-8V36" fill="url(#tmf-g)" stroke="#e6dbff" stroke-opacity=".7" stroke-width="1.6"/><path d="M186 208v12h8v-12" fill="none" stroke="#e6dbff" stroke-opacity=".7" stroke-width="1.6"/>
<g class="tf-drop" fill="#7fd4ff"><path d="M190 226c-3 5-4 7-4 9a4 4 0 0 0 8 0c0-2-1-4-4-9z"/><path class="d2" d="M190 244c-2.4 4-3.2 5.6-3.2 7.2a3.2 3.2 0 0 0 6.4 0c0-1.6-.8-3.2-3.2-7.2z"/></g>
${lab(15,"مكبس يضغط")}${lab(51,"ماء ملوّث")}${lab(85,"قطن")}${lab(127,"رمل")}${lab(171,"فحم نشط")}${lab(238,"ماء أنقى")}</svg>`;}
/* أسبوع الفضاء العالمي 2026: لوحة تعيد رسم فكرة بنر مشروعه ومحاكاته، بلا صور (بقرار خالد «بدون صور») */
function tmWswSky(){const r=mulberry32(1004);let st="";for(let i=0;i<34;i++)st+=`<circle class="tw" cx="${(r()*400).toFixed(1)}" cy="${(r()*130).toFixed(1)}" r="${(.4+r()*1).toFixed(2)}" style="--t:${(2.5+r()*3).toFixed(1)}s;--d:-${(r()*4).toFixed(1)}s"/>`;
  return `<svg viewBox="0 0 400 210" preserveAspectRatio="xMidYMax slice" aria-hidden="true" style="direction:ltr"><defs>
<radialGradient id="tmw-e" cx=".5" cy=".15" r=".9"><stop offset="0" stop-color="#5fa8ff"/><stop offset=".45" stop-color="#1f5fbf"/><stop offset="1" stop-color="#0a1f4d"/></radialGradient>
<linearGradient id="tmw-x" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#ffcd7a" stop-opacity="0"/><stop offset=".6" stop-color="#ffcd7a" stop-opacity=".55"/><stop offset="1" stop-color="#fff3d6"/></linearGradient>
<filter id="tmw-b" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="5"/></filter></defs>
<g fill="#fff" opacity=".85">${st}</g>
<ellipse class="tm-orb" cx="200" cy="262" rx="236" ry="150" fill="none" stroke="#c4abff" stroke-opacity=".55" stroke-width="1.3" stroke-dasharray="5 6"/>
<ellipse cx="200" cy="300" rx="260" ry="118" fill="#5fa8ff" opacity=".35" filter="url(#tmw-b)"/><ellipse cx="200" cy="300" rx="250" ry="110" fill="url(#tmw-e)"/>
<path d="M92 214c10-14 30-20 44-16s14 12 34 10M232 200c16-6 30-2 40 6M300 214c8-6 20-8 30-4" stroke="#7fd99a" stroke-opacity=".45" stroke-width="7" fill="none" stroke-linecap="round"/>
<path class="tm-trail" pathLength="1" d="M150 196Q206 150 262 66" fill="none" stroke="url(#tmw-x)" stroke-width="5" stroke-linecap="round"/>
<g class="tm-rkt" transform="translate(268 56) rotate(32)"><path d="M0 -20C5 -14 6 -6 6 4V14H-6V4C-6 -6 -5 -14 0 -20Z" fill="#f4f1ff"/><circle cy="-4" r="2.6" fill="#8b5cff"/><path d="M-6 6L-11 15H-6ZM6 6L11 15H6Z" fill="#8b5cff"/><path class="tm-flame" d="M-4 15Q0 30 4 15Z" fill="#ffb347"/></g></svg>`;}
function tmWsw(){const a=el("article","tm-wsw");
  a.innerHTML=`<div class="tm-wsw-sky">${tmWswSky()}<div class="tm-wsw-head"><span class="tm-tag">أسبوع الفضاء العالمي 2026 · «ثورة الصواريخ»</span><h3>أنت مهندس المهمة</h3><p>محاكاة تفاعلية لإطلاق صاروخ فضائي، بناها مع Claude وعرضها في معرض المركز العلمي بالرياض.</p></div></div>`;
  const b=el("div","tm-wsw-body");
  /* النتيجة */
  const won=el("div","tm-won"),md=el("span","tm-medal");md.setAttribute("aria-hidden","true");md.innerHTML=TM_ICON.medal;
  const wt=el("div");wt.append(el("b",null,"المركز الأول على منطقة الرياض"),el("p",null,"ومرشّح مع ثلاثة آخرين لمسابقة على مستوى المملكة."));won.append(md,wt);b.append(won);
  /* كيف تعمل المحاكاة: لوحة تحكم مرسومة على فكرتها (توضيح، لا أرقام من المحاكاة نفسها) */
  const sim=el("div","tm-sim");sim.append(el("p","tm-sim-t","في المحاكاة أنت تقرر: غيّر الإعدادات، ثم أطلق، وشاهد هل تكفي سرعة صاروخك ليدخل المدار."));
  [["دفع المحرك",.82],["الوقود",.7],["كتلة الصاروخ",.38]].forEach(([t,v])=>{const r=el("div","tm-ctl"),bar=el("span","tm-bar"),f=el("i");f.style.setProperty("--v",v);bar.append(f);r.append(el("span",null,t),bar);sim.append(r);});
  const stg=el("div","tm-ctl"),dots=el("span","tm-stg");for(let i=0;i<3;i++)dots.append(el("i",i<2?"on":null));stg.append(el("span",null,"عدد المراحل"),dots);sim.append(stg);
  const sp=el("div","tm-speed"),track=el("span","tm-track"),fill=el("i"),mk=el("b",null,"سرعة المدار ≈ 7.8 كم/ث");track.append(fill,mk);sp.append(el("span",null,"سرعة الصاروخ"),track);sim.append(sp);
  const res=el("div","tm-res");res.append(el("span","tm-stars","★★★"),el("b",null,"دخلت الحمولة المدار!"),el("small",null,"وإن فشلت، تشرح لك المحاكاة السبب لتعيد المحاولة."));sim.append(res);
  b.append(sim);
  /* القصة بالأيام */
  const ol=el("ol","tm-days");[["4 أكتوبر","عرف بدعوة المدارس، واختار فكرة المحاكاة في اليوم نفسه"],["5 أكتوبر","آخر موعد للترشيح، نهاية الدوام"],["6 إلى 8 أكتوبر","المعرض: وقف عند مشروعه، والزوار يطلقون صواريخهم"],["النتيجة","المركز الأول على منطقة الرياض، من بين 20 مشروعًا اختيرت للعرض"]]
    .forEach(([d,t],i,A)=>{const li=el("li",i===A.length-1?"now":null);li.append(el("small",null,d),el("span",null,t));ol.append(li);});
  b.append(ol);
  const ch=el("ul","tm-chips");[["20","مشروعًا فقط اختيرت للعرض، ومشروعه منها"],["4","مرشّحين لمسابقة على مستوى المملكة، وهو منهم"],["gift","وهدية من مدرسته: سماعة، وشهادة مميزة"]].forEach(([n,t])=>{const li=el("li"),b=el("b");if(n==="gift"){b.className="ic";b.setAttribute("aria-hidden","true");b.innerHTML=TM_ICON.phones;}else b.textContent=n;li.append(b,t);ch.append(li);});
  b.append(ch);a.append(b);return a;}
function teamKhalidMore(body){
  const head=(t,sub)=>{const h=el("div","tm-sec");h.append(el("h2","tm-h2",t));if(sub)h.append(el("p","tm-sub",sub));body.append(h);};
  /* إنجازاته */
  head("إنجازاته");
  body.append(tmWsw());
  const mdk=el("article","tm-mdk"),pth=el("ol","tm-path");
  [["suit","بدلة نوفا الذكية","تراقب رائد الفضاء وتحميه"],["band","السوار الذكي","البدلة كلها في سوار"],["tube","فلتريشن","المشروع النهائي",1]].forEach(([i,t,s,f])=>{const li=el("li",f?"fin":null),ic=el("i");ic.innerHTML=TM_ICON[i];ic.setAttribute("aria-hidden","true");li.append(ic,el("b",null,t),el("small",null,s));pth.append(li);});
  const fl=el("div","tm-filter"),fs=el("div","tm-filter-art");fs.innerHTML=tmFilter();
  const ft=el("div");ft.append(el("b",null,"تجربة ترشيح في الجاذبية الصغرى"),el("p",null,"ماء ملوّث يمر في أنبوب شفاف عبر ثلاث طبقات: القطن، ثم الرمل، ثم الفحم النشط. على الأرض يدفع وزنُ الماء نفسه خلال الطبقات، وفي محطة فضائية يكاد هذا الدفع يختفي، فيصنع المكبس الضغط بدلًا منه."),
    el("p","tm-sub","والتجربة على الأرض تختبر هذه الطريقة البديلة لدفع الماء، ولا تحاكي كل ما يحدث في الجاذبية الصغرى."));
  fl.append(fs,ft);
  mdk.append(el("span","tm-tag","مسابقة الفضاء «مداك» · النسخة الثانية 2026"),el("h3",null,"ثلاث أفكار في شهرين"),pth,fl,el("p","tm-note","وسلّم المشروع النهائي قبل نهاية الموعد بساعتين، وهذا في عالم المسابقات يُحسب تسليمًا مبكرًا."));
  body.append(mdk);
  /* مشاريعه */
  head("مشاريعه","كلها بدأت فكرة في رأسه، وبعضها ما زال يكبر.");
  const pj=el("div","tm-proj");
  [["logo","أفق الذكاء",`موسوعة عربية للفلك والفضاء، من 0.1 إلى ${CHANGELOG[0].v}. وأنت داخلها الآن.`],["yt","قناة «أفق الذكاء»","قناة يوتيوب علمية جديدة، بدأت في ديسمبر 2026."],["case","غرفة التحقيق","لعبة تحقيق عربية، صنعها ليلعبها متابعوه."],
   ["md","أرشيف نظريات ميردر درونز","يحلل السلسلة مثل محقق: نظرية، ثم أدلة، ثم درجة ثقة."],["suit","محاكاة بدلة نوفا","فكرة بدلته الذكية لرواد الفضاء، صارت محاكاة تجرّبها."],["team","فريق ذكاء اصطناعي","خمسة نماذج، لكل واحد دوره، وهو صاحب القرار الأخير."]]
   .forEach(([i,t,s])=>{const a=el("article"),ic=el("i");ic.setAttribute("aria-hidden","true");ic.innerHTML=i==="logo"?teamLogo("khalid",true):TM_ICON[i];if(i==="logo")ic.className="lg";a.append(ic,el("b",null,t),el("p",null,s));pj.append(a);});
  body.append(pj);
  /* كيف يفكر */
  head("كيف يفكر");
  const q=el("blockquote","tm-quote");q.append(el("p",null,"لا يقبل الفكرة لأنها غريبة، ولا يرفضها لأنها غريبة. يختبرها."));body.append(q);
  const ways=el("ul","tm-ways");["يفصل الحقيقة عن الاستنتاج، ويعطي كل فكرة درجة ثقة.","يرجع إلى المصدر الأصلي، لا إلى أول نتيجة في البحث.","يحوّل ما يقرؤه من ناسا ووكالة الفضاء الأوروبية إلى محتوى بالعربي."].forEach(t=>ways.append(el("li",null,t)));body.append(ways);
  const tags=(t,list,note)=>{const w=el("div","tm-tagbox");w.append(el("b",null,t));const u=el("ul","tm-tags");list.forEach(x=>u.append(el("li",null,x)));w.append(u);if(note)w.append(el("p","tm-sub",note));body.append(w);};
  tags("يدور في رأسه",["الثقوب السوداء","المستعرات العظمى","المجرات","النسبية والزمكان","الحياة خارج الأرض","تلسكوب جيمس ويب"]);
  tags("يحبه",["هولو نايت","سلكسونغ","جيومتري داش","أندرتيل","ذا أميزنق ديجيتال سيركس","ميردر درونز","إنترستيلر"],"وبعضها مخبّأ في أفق في مكان ما. من يجد المفاجآت السبع يعرف ما يحب.");
}
/* 3.17.1: «كيف بدأ أفق» في صفحة تركي، كما رواها خالد (21 ديسمبر 2026). بلا اسم المدرسة ولا أسماء المعلمين،
   وبلا ما قال خالد إنه غير متأكد منه (إلى أين وصل الموقع بعد مدير المدرسة). */
function teamStory(body){
  const h=el("div","tm-sec");h.append(el("h2","tm-h2","كيف بدأ أفق"));body.append(h);
  const ol=el("ol","tm-story");
  [["الفكرة","أعجبت وكيلَ المدرسة معرفةُ تركي وخالد، فاقترح على تركي أن يصنعا مشروعًا مشتركًا. فقال تركي: تم."],
   ["الملف","كتب تركي ملف المشروع: فكرته وأهدافه وأقسامه. ومنه جاء «النص الأول» المحفوظ اليوم في قبو أفق."],
   ["الموقع","أخذ خالد الملف وحوّله إلى شيء تراه. قال لتركي إنه يصير موقعًا في يوم، ولم يتوقع أن يكبر بهذه السرعة."],
   ["أول عرض","بعد نحو يومين من التطوير، أرسل تركي الموقع إلى مدير المدرسة، فأعجبه."]]
   .forEach(([t,s])=>{const li=el("li");li.append(el("b",null,t),el("p",null,s));ol.append(li);});
  body.append(ol);
  const q=el("figure","tm-said"),bq=el("blockquote");bq.append(el("p",null,"السبب في كل هذا تركي والوكيل."));q.append(bq,el("figcaption",null,"خالد"));body.append(q);
}
