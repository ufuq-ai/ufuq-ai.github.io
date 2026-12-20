/* ---------- 3.17: صفحتا الفريق السريتان ----------
   خمس نقرات سريعة (في ثانيتين) على اسم خالد أو اسم تركي في التذييل تفتح صفحة صاحب الاسم (#khalid و#turki).
   من النقرة الثانية يتوهج الاسم شيئًا فشيئًا بلون صاحبه، والنقرة الواحدة لا تفعل شيئًا كما كانت.
   الصفحة لا تُفتح إلا لمن وجد بابها (ufuq-team في جهاز الزائر)، وإلا ترجع إلى الرئيسية مثل #wow.
   الفكرة من شعار أفق نفسه: خالد هو الأفق البنفسجي، وتركي هو الشمس الذهبية فوقه، ومن يجد الصفحتين يكتمل له الشعار.
   لا تُحسب في المفاجآت السبع ولا في «أسرار أعمق»، فلا يتغير القبو ولا عدّها. ولا معلومات فلكية جديدة فيها.
   النصوص في TEAM، وخالد يعدّلها متى شاء. والنسخة الإنجليزية لا تفتحها (eggTap فيها لا يعمل، و#khalid ليست صفحة إنجليزية). */
const TEAM_KEYS=["khalid","turki"];
const TEAM={
 khalid:{name:"خالد يزيد العنزي",part:"الأفق",code:"UFQ · 01",
  lede:"طالب يحب الفلك والفيزياء الفلكية، وبدأ مع تركي «أفق الذكاء» ملفًا صغيرًا في نوفمبر 2026. وحلمه أن يصير يومًا أستاذًا في الفيزياء الفلكية.",
  rows:[["في أفق","الفكرة والتخطيط، مع تركي"],["شغفه","الفلك والفيزياء الفلكية"],["حلمه","أن يصير أستاذًا في الفيزياء الفلكية"],
   ["لونه","البنفسجي. نعم، هذا يفسّر أشياء كثيرة في هذا الموقع",1],["نقطة ضعفه","الأسرار المخفية… وأنت الآن داخل واحد منها"]],
  half:"هذا نصف خالد من الشعار: الأفق. والشمس التي تطلع فوقه لها صاحب ثانٍ… وبابه في المكان نفسه."},
 turki:{name:"تركي عبدالكريم الدغيمان",part:"الشمس",code:"UFQ · 02",
  lede:"شريك خالد في «أفق الذكاء»، واسمه أول اسم تحت «فريق العمل» في ورقة المشروع. وإذا كان خالد الأفق، فتركي الشمس التي تطلع فوقه.",
  rows:[["في أفق","الفكرة والتخطيط، مع خالد"],["أول ظهور","أول اسم تحت «فريق العمل» في ورقة المشروع"],["في الشعار","الدائرة الذهبية فوق الأفق، وحولها هالة من الضوء"],
   ["لونه","الذهبي، لون الشمس في الشعار",2],["شغفه","سرّي… حتى عن أفق نفسه"]],
  half:"هذا نصف تركي من الشعار: الشمس. والأفق الذي تطلع منه له صاحب ثانٍ… وبابه في المكان نفسه."}
};
EGG_EV.khalid="سر: صفحة خالد";EGG_EV.turki="سر: صفحة تركي";
function teamFound(){const s=new Set(store.get("ufuq-team",[]));return TEAM_KEYS.filter(k=>s.has(k));}
function teamMark(k){const s=new Set(store.get("ufuq-team",[]));if(!s.has(k)){s.add(k);store.set("ufuq-team",[...s]);}}
function teamOpen(k){teamMark(k);eggCount(k);eggFx("tm"+k,1700,()=>{if(location.hash==="#"+k)route();else location.hash=k;});}
function teamDoors(){document.querySelectorAll(".foot .team>div").forEach((d,i)=>{const k=TEAM_KEYS[i];if(!k)return;d.dataset.tm=k;
  d.addEventListener("click",()=>{const hit=eggTap("tm-"+k,5,2000),n=hit?5:(eggTaps["tm-"+k]||[]).length;if(n<2)return;
    d.style.setProperty("--tm-n",n);d.classList.add("tm-tap");clearTimeout(d._tm);
    d._tm=setTimeout(()=>{d.classList.remove("tm-tap");d.style.removeProperty("--tm-n");},hit?1800:2000);
    if(hit)teamOpen(k);});});}
/* السماء: نجوم، والأفق البنفسجي (قوس الشعار)، والشمس الذهبية فوقه وعلى يمينه كما في الشعار.
   صفحة خالد: الأفق مضاء والشمس مكانها مرسوم بخط متقطع. صفحة تركي: العكس. ومن وجد الاثنين يراهما كاملين. */
function teamSky(k,both,cls){const r=mulberry32(k==="khalid"?1119:2711),id="tm"+k[0]+(cls==="fx-tm"?"f":"");let st="";
  for(let i=0;i<46;i++)st+=`<circle class="tw" cx="${(r()*400).toFixed(1)}" cy="${(r()*150).toFixed(1)}" r="${(.4+r()*1.1).toFixed(2)}" style="--t:${(2.5+r()*3).toFixed(1)}s;--d:-${(r()*4).toFixed(1)}s"/>`;
  const sun=k==="turki"||both,lit=k==="khalid"||both,A="M-20 214Q200 90 420 214";
  return `<svg class="${cls}" viewBox="0 0 400 240" preserveAspectRatio="xMidYMax slice" aria-hidden="true" style="direction:ltr"><defs>
<radialGradient id="${id}-gl"><stop offset="0" stop-color="#ffcd7a" stop-opacity=".6"/><stop offset=".45" stop-color="#ffb35c" stop-opacity=".18"/><stop offset="1" stop-color="#ffcd7a" stop-opacity="0"/></radialGradient>
<radialGradient id="${id}-sn" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#fff3d6"/><stop offset=".55" stop-color="#ffcd7a"/><stop offset="1" stop-color="#ffab4a"/></radialGradient>
<linearGradient id="${id}-pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b5cff"/><stop offset=".5" stop-color="#3b2296"/><stop offset="1" stop-color="#1b1150"/></linearGradient>
<linearGradient id="${id}-dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1442"/><stop offset="1" stop-color="#0a0720"/></linearGradient>
<radialGradient id="${id}-dw" cx=".66" cy=".78" r=".75"><stop offset="0" stop-color="#ff9f43" stop-opacity=".32"/><stop offset="1" stop-color="#ff9f43" stop-opacity="0"/></radialGradient>
<filter id="${id}-bl" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="4"/></filter></defs>
${sun?`<rect width="400" height="240" fill="url(#${id}-dw)"/>`:""}<g fill="#fff" opacity=".85">${st}</g>
${sun?`<g class="sun"><circle class="glow" cx="262" cy="96" r="70" fill="url(#${id}-gl)"/><circle cx="262" cy="96" r="24" fill="url(#${id}-sn)"/></g>`
 :`<circle class="ghost" cx="262" cy="96" r="24" fill="none" stroke="#ffcd7a" stroke-opacity=".45" stroke-width="1.4" stroke-dasharray="4 5"/>`}
<g class="land"><path d="${A}V260H-20Z" fill="url(#${id}-${lit?"pl":"dk"})"/>
${lit?`<path d="${A}" fill="none" stroke="#c4abff" stroke-width="9" opacity=".5" filter="url(#${id}-bl)"/><path class="rim" pathLength="1" d="${A}" fill="none" stroke="#e6dbff" stroke-width="2.4"/>`
 :`<path class="ghost" d="${A}" fill="none" stroke="#e6dbff" stroke-opacity=".4" stroke-width="1.4" stroke-dasharray="4 5"/>`}</g></svg>`;}
/* شعار أفق صغيرًا: نصف صاحب الصفحة مضاء، والنصف الآخر خط متقطع حتى يُعثر على بابه */
function teamLogo(k,both){const sun=k==="turki"||both,lit=k==="khalid"||both;
  return `<svg viewBox="0 0 64 64" aria-hidden="true"><defs><radialGradient id="tmL-bg" cx="30%" cy="18%" r="100%"><stop offset="0" stop-color="#3d1f96"/><stop offset=".55" stop-color="#1a1245"/><stop offset="1" stop-color="#0b0822"/></radialGradient><linearGradient id="tmL-pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b5cff"/><stop offset=".6" stop-color="#3b2296"/><stop offset="1" stop-color="#1b1150"/></linearGradient><radialGradient id="tmL-gl"><stop offset="0" stop-color="#ffcd7a" stop-opacity=".55"/><stop offset="1" stop-color="#ffcd7a" stop-opacity="0"/></radialGradient><clipPath id="tmL-cl"><rect width="64" height="64" rx="15"/></clipPath></defs>
<rect width="64" height="64" rx="15" fill="url(#tmL-bg)"/><g clip-path="url(#tmL-cl)"><circle cx="20" cy="17" r=".9" fill="#fff" opacity=".8"/><circle cx="50" cy="26" r=".8" fill="#fff" opacity=".6"/><circle cx="13" cy="31" r=".7" fill="#fff" opacity=".6"/>
${sun?`<g class="l-sun"><circle cx="41" cy="22" r="9" fill="url(#tmL-gl)"/><circle cx="41" cy="22" r="5" fill="#ffcd7a"/></g>`:`<circle cx="41" cy="22" r="5" fill="none" stroke="#ffcd7a" stroke-opacity=".55" stroke-width=".8" stroke-dasharray="1.6 1.6"/>`}
${lit?`<g class="l-land"><path d="M-2 47Q32 31 66 47V66H-2z" fill="url(#tmL-pl)"/><path d="M-2 47Q32 31 66 47" fill="none" stroke="#e6dbff" stroke-width="2.4"/></g>`:`<path d="M-2 47Q32 31 66 47" fill="none" stroke="#e6dbff" stroke-opacity=".5" stroke-width=".8" stroke-dasharray="1.6 1.6"/>`}</g>
<rect x=".75" y=".75" width="62.5" height="62.5" rx="14.3" fill="none" stroke="#c4abff" stroke-opacity=".3" stroke-width="1.5"/></svg>`;}
/* لحظة الظهور: أفق يرتفع ويضيء حافته لخالد، وشمس تطلع لتركي */
EGG_FX.tmkhalid=fx=>{fx.innerHTML=teamSky("khalid",false,"fx-tm")+'<b class="fx-tm-t">ملف سري · خالد</b>';};
EGG_FX.tmturki=fx=>{fx.innerHTML=teamSky("turki",false,"fx-tm")+'<b class="fx-tm-t">ملف سري · تركي</b>';};
function renderTeam(k){
  if(!teamFound().includes(k)){history.replaceState(null,"","#home");renderHome();return;}
  setNav("");const T=TEAM[k],got=teamFound(),both=got.length===TEAM_KEYS.length,other=TEAM_KEYS.find(x=>x!==k);
  const word=(n,w)=>n===1?w[0]:n===2?w[1]:(n%100>=3&&n%100<=10?w[2]:w[3]);
  view.innerHTML=`<section class="tm tm-${k}${both?" tm-both":""}"><div class="wrap narrow tm-head"><span class="tm-kick">سرّي · ملف الفريق ${TEAM_KEYS.indexOf(k)+1} من 2</span><h1></h1><p class="tm-role">${T.part==="الأفق"?"البنفسجي في شعار أفق: ":"الذهبي في شعار أفق: "}<b>${T.part}</b></p></div>
  ${teamSky(k,both,"tm-scene")}<div class="wrap narrow tm-body" id="tm-body"></div></section>`;
  view.querySelector(".tm-head h1").textContent=T.name;
  const body=$("#tm-body");body.append(el("p","tm-lede",T.lede));
  /* الملف */
  const f=el("article","tm-file"),hd=el("header"),cd=el("code",null,T.code);cd.dir="ltr";hd.append(el("span",null,"ملف سري"),cd);
  const dl=el("dl");T.rows.forEach(([a,v,sw])=>{const r=el("div","row"),dd=el("dd");if(sw){const s=el("span","tm-sw"+(sw===2?" gold":""));s.setAttribute("aria-hidden","true");dd.append(s);}dd.append(v);r.append(el("dt",null,a),dd);dl.append(r);});
  f.append(hd,dl);body.append(f);
  if(k==="khalid"){
    /* أفق بالأرقام: تُحسب من الموقع نفسه، فتكبر مع كل إصدار */
    const t=new Date(),days=Math.max(0,Math.round((new Date(t.getFullYear(),t.getMonth(),t.getDate())-new Date(2026,10,19))/864e5)),facts=KQ.length;
    const st=el("div","tm-stats");st.setAttribute("aria-label","أفق بالأرقام");
    [[days,word(days,["يوم منذ أول إصدار","يومان منذ أول إصدار","أيام منذ أول إصدار","يومًا منذ أول إصدار"])],[CHANGELOG.length,word(CHANGELOG.length,["إصدار","إصداران","إصدارات","إصدارًا"])],[facts,word(facts,["معلومة موثقة","معلومتان موثقتان","معلومات موثقة","معلومة موثقة"])]]
      .forEach(([n,w])=>{const c=el("div");c.append(el("b",null,String(n)),el("span",null,w));st.append(c);});
    body.append(el("h2","tm-h2","أفق بالأرقام"),st);
    /* مدار أفق: محطاته من سجل التحديثات */
    const day=v=>{const [y,m,d]=v.split("-").map(Number);return dateText(new Date(y,m-1,d));};
    const mil=["0.1","1.0","2.0","3.0"].map(v=>CHANGELOG.find(r=>r.v===v)).filter(Boolean),top=CHANGELOG[0];if(top&&!mil.includes(top))mil.push(top);
    const ol=el("ol","tm-orbit");mil.forEach((r,i,a)=>{const li=el("li",i===a.length-1?"now":null),v=el("span","v",r.v);v.dir="ltr";li.append(v,el("small",null,day(r.date)+(i===a.length-1?" · الآن":"")),el("b",null,r.title));ol.append(li);});
    body.append(el("h2","tm-h2","مدار أفق"),ol);
  }else{
    /* شمس الشعار، من رسم الشعار نفسه */
    const sp=el("div","tm-spec"),lg=el("div","tm-spec-logo");lg.innerHTML=teamLogo("turki",true);
    const tx=el("div");tx.append(el("b",null,"شمس الشعار"),el("p",null,"في شعار أفق، الشمس دائرة ذهبية فوق الأفق وعلى يمينه، وحولها هالة ضوء ضعف حجمها تقريبًا. وهي النقطة الوحيدة الدافئة في شعار كله بنفسجي."));
    sp.append(lg,tx);body.append(el("h2","tm-h2","الشمس في الشعار"),sp);
    const q=el("blockquote","tm-word");q.append(el("p",null,"مكان محجوز لكلمة تركي."),el("small",null,"قريبًا"));body.append(q);
  }
  /* نصف الشعار، أو الشعار كاملًا */
  const h=el("div","tm-half"+(both?" whole":"")),lg=el("div","tm-logo");lg.innerHTML=teamLogo(k,both);const tx=el("div");
  if(both)tx.append(el("b",null,"اكتمل الشعار"),el("p",null,"وجدت الصفحتين: أفق بنفسجي، وشمس ذهبية تطلع فوقه. هذا هو «أفق الذكاء»، وهؤلاء من صنعوه."));
  else tx.append(el("p",null,T.half),el("p","tm-prog","وجدت 1 من صفحتي الفريق"));
  h.append(lg,tx);body.append(h);
  if(both){const a=el("a","tm-btn","إلى ملف "+(other==="khalid"?"خالد":"تركي")+" ←");a.href="#"+other;body.append(a);}
  const home=el("a","tm-btn ghost","رجوع إلى الرئيسية");home.href="#home";body.append(home);
}
teamDoors();
