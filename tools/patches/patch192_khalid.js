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
function teamKhalidMore(body){
  const head=(t,sub)=>{const h=el("div","tm-sec");h.append(el("h2","tm-h2",t));if(sub)h.append(el("p","tm-sub",sub));body.append(h);};
  /* إنجازاته */
  head("إنجازاته");
  const win=el("article","tm-win");
  win.innerHTML=`<div class="tm-medal" aria-hidden="true">${TM_ICON.medal}</div><div><span class="tm-tag">أسبوع الفضاء العالمي 2026 · المركز العلمي بالرياض</span><h3>المركز الأول على منطقة الرياض</h3><p>بمشروعه «أنت مهندس المهمة»، وهو محاكاة تعليمية عرضها بنفسه لزوار الفعالية.</p></div>
<ul class="tm-chips"><li><b>20</b>مشروعًا فقط اختيرت للعرض، ومشروعه منها</li><li><b>4</b>مرشّحين لمسابقة على مستوى المملكة، وهو منهم</li></ul>`;
  body.append(win);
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
