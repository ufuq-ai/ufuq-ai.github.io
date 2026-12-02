# الإصدار 1.10 (طلب خالد: «نسوي ١ و٢»، صفحتان جديدتان مستقلتان لا إضافة إلى صفحة موجودة):
#  1) «للطلاب» (#students): بحث في الموسوعة ونسخ المعلومة مع مصدرها، وطريقة كتابة المصدر، وأفكار بحوث جاهزة، ونصائح أمانة.
#  2) «للمعلمين» (#teachers): اختبار للطباعة بورقة إجابات، وبطاقات معلومات للطباعة، وأدوات الموقع للفصل.
#  كله من معلومات الموسوعة وأسئلة QUIZ الموجودة، بلا معلومات جديدة. والطباعة تنسخ الورقة إلى #print-root وتخفي ما سواه.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# ---------- القائمة ----------
rep('''      <a href="#quiz" data-r="quiz">اختبر نفسك</a>
''','''      <a href="#quiz" data-r="quiz">اختبر نفسك</a>
      <a href="#students" data-r="students">للطلاب</a>
      <a href="#teachers" data-r="teachers">للمعلمين</a>
''')
rep('''  else if(h==="vault") renderVault();''','''  else if(h==="vault") renderVault();
  else if(h==="students") renderStudents();
  else if(h==="teachers") renderTeachers();''')

# ---------- التنسيق ----------
CSS='''
/* ===== للطلاب وللمعلمين (1.10) ===== */
.st-search{width:100%;max-width:none;margin-top:6px}
.st-res{display:flex;flex-direction:column;gap:12px;margin-top:14px}
.st-card{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:16px 18px;display:flex;flex-direction:column;gap:8px}
.st-card h3{font-size:1.08rem}
.st-card p{margin:0;line-height:1.85}
.st-empty{color:var(--muted);background:var(--surface-2);border-radius:14px;padding:14px 16px;margin:12px 0 0}
.st-cite{background:var(--surface-2);border-radius:14px;padding:14px 16px;line-height:1.9;margin:0 0 10px;overflow-wrap:anywhere}
.st-cite b{display:block;font-family:var(--f-display);margin-bottom:2px}
.st-ideas{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.st-ideas ol{margin:4px 0 0;padding-inline-start:20px;display:flex;flex-direction:column;gap:2px}
.st-ideas li .link-btn{text-align:start;min-height:36px}
.st-tips{margin:0;padding-inline-start:20px;display:flex;flex-direction:column;gap:8px;line-height:1.85}
.tc-ctl{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:flex-end;margin-top:6px}
.tc-ctl label{display:flex;flex-direction:column;gap:4px;font-size:.9rem;color:var(--muted)}
.tc-ctl select{min-height:44px;background:var(--surface);color:var(--fg);border:1px solid var(--line);border-radius:12px;padding:8px 12px;font:inherit;min-width:160px}
.tc-ctl .seg button{min-height:40px}
.tc-acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
.paper{background:#fff;color:#16132a;border:1px solid var(--line);border-radius:14px;padding:22px 24px;margin-top:14px;font-family:var(--f-body);line-height:1.8;overflow-wrap:anywhere}
.paper h3{font-family:var(--f-display);font-size:1.2rem;color:#16132a}
.paper .pr-meta{display:flex;flex-wrap:wrap;gap:8px 30px;margin:8px 0 14px;color:#3d3758}
.paper ol.pr-qs{margin:0;padding-inline-start:22px;display:flex;flex-direction:column;gap:14px}
.paper .pr-q b{font-weight:700}
.paper .pr-opts{list-style:none;margin:6px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px 16px}
.paper .pr-key{margin-top:22px;border-top:2px dashed #b9b2d6;padding-top:14px}
.paper .pr-key ol{margin:6px 0 0;padding-inline-start:22px;display:flex;flex-direction:column;gap:8px}
.paper .pr-key small,.paper .pr-src{color:#4a4466;font-size:.85rem}
.paper .pr-foot{margin-top:18px;color:#4a4466;font-size:.85rem;border-top:1px solid #ddd8ee;padding-top:8px}
.paper .pr-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.paper .pr-card{border:1.5px solid #c9c2e6;border-radius:12px;padding:12px 14px;display:flex;flex-direction:column;gap:4px}
.paper .pr-card b{font-family:var(--f-display)}
.paper .pr-card p{margin:0;font-size:.95rem}
#print-root{display:none}
@media (max-width:640px){.st-ideas,.paper .pr-cards,.paper .pr-opts{grid-template-columns:minmax(0,1fr)}.paper{padding:16px}}
@media print{
  html.print-on body>*:not(#print-root){display:none!important}
  html.print-on::after,html.print-on body::before{display:none!important}
  html.print-on body{background:#fff!important;color:#000!important;padding:0!important}
  html.print-on #print-root{display:block!important}
  html.print-on #print-root .paper{border:0;border-radius:0;padding:0;margin:0;color:#000}
  html.print-on #print-root .paper *{color:#000!important}
  .pr-q,.pr-card,.pr-key li{break-inside:avoid}
  .pr-key{break-before:page}
}
'''
rep('''@media (max-width:640px){.pt-grid{grid-template-columns:minmax(0,1fr)}}''','''@media (max-width:640px){.pt-grid{grid-template-columns:minmax(0,1fr)}}'''+CSS)

# ---------- الكود ----------
JS='''/* ===== صفحة «للطلاب» (1.10): كل ما فيها من معلومات الموسوعة الموثقة ===== */
const ST_IDEAS=[
 ["astronomy","لماذا تتغير أطوار القمر وتحدث الكسوفات؟",["K8","K59","K60","K58"]],
 ["galaxies","أين نحن في الكون؟",["K218","K121","K14","K225"]],
 ["planets","هل توجد حياة على عوالم أخرى؟",["K21","K26","K141","K140"]],
 ["blackholes","كيف يولد النجم ويموت؟",["K245","K31","K247","K248"]],
 ["astrophysics","كيف عرفنا عمر الكون؟",["K40","K41","K244","K12"]],
 ["exploration","رحلة الإنسان إلى الفضاء",["K320","K50","K49","K255"]],
 ["phenomena","الشهب والنيازك: زوار من السماء",["K62","K63","K281","K156"]],
 ["ai","كيف يساعد الذكاء الاصطناعي علماء الفلك؟",["K171","K172","K186","K183"]]];
const stToday=()=>new Date().toLocaleDateString("ar-SA-u-ca-gregory-nu-latn",{day:"numeric",month:"long",year:"numeric"});
function stCite(e){const src=e.src?cleanTxt(e.src):"";
  return (e.url?"المصدر الأصلي: "+src+"، "+e.url+"\\n":"")+"من موسوعة «أفق الذكاء»: «"+cleanTxt(e.t)+"»، "+factLink(e)+"، اطّلعت عليه في "+stToday()+".";}
async function stCopy(text,ok){
  try{await navigator.clipboard.writeText(text);toast(ok);return true;}catch(_){}
  try{const t=el("textarea");t.value=text;t.setAttribute("readonly","");t.style.cssText="position:fixed;opacity:0;top:0";document.body.append(t);t.select();const r=document.execCommand("copy");t.remove();if(r){toast(ok);return true;}}catch(_){}
  toast("تعذّر النسخ. حدّد النص وانسخه بنفسك.");return false;}
function stCard(e){
  const c=el("article","st-card"),row=el("div","pt-row");
  const cp=el("button","btn btn-soft","انسخها مع المصدر");cp.type="button";
  cp.onclick=()=>stCopy(e.a+"\\n\\n"+stCite(e),"نُسخت المعلومة مع مصدرها. اكتبها في بحثك بأسلوبك.");
  row.append(cp,ptRead(e,"اقرأ في قسمها ←"));
  c.append(el("h3",null,e.t),el("p",null,e.a),ptSrc(e),row);return c;}
function renderStudents(){
  setNav("students");
  view.replaceChildren();
  const w=el("section","wrap narrow path");
  w.append(el("span","kick","صفحة خاصة"),el("h1",null,"للطلاب: واجبك وبحثك"),
    el("p","muted","تكتب بحثًا أو تحل واجبًا عن الفضاء؟ كل معلومة هنا موثقة بمصدرها الرسمي. ابحث عنها، وانسخها مع مصدرها، ثم اكتبها في بحثك بأسلوبك."));
  const sec=(t,sub)=>{const x=el("section","pt-sec");x.append(el("h2",null,t));if(sub)x.append(el("p","muted",sub));w.append(x);return x;};
  /* ابحث */
  const s1=sec("ابحث عن معلومة لبحثك"),f=el("input","filter st-search");f.type="search";f.id="st-q";
  f.placeholder="اكتب موضوعك، مثل: الثقوب السوداء";f.setAttribute("aria-label","ابحث عن معلومة لبحثك");
  const res=el("div","st-res");res.setAttribute("aria-live","polite");
  const show=()=>{const q=f.value.trim();res.replaceChildren();
    if(!q){res.append(el("p","st-empty","اكتب موضوع بحثك، مثل: المريخ، أو الكسوف، أو الذكاء الاصطناعي."));return;}
    const hits=searchKB(q).filter(h=>h.score>=2&&h.e.c!=="glossary").slice(0,8);
    if(!hits.length){res.append(el("p","st-empty","لم نجد معلومات بهذه الكلمات. جرّب كلمة أبسط، أو اسأل «أفق»."));return;}
    hits.forEach(h=>res.append(stCard(h.e)));};
  let tm=0;f.addEventListener("input",()=>{clearTimeout(tm);tm=setTimeout(show,150);});show();
  s1.append(f,res);
  /* المصدر */
  const s2=sec("اكتب المصدر في بحثك","ضع في آخر بحثك قائمة اسمها «المراجع»، واذكر فيها المصدر الأصلي لكل معلومة أخذتها. وزر «انسخها مع المصدر» يكتبه لك هكذا:");
  const ex=KB_BY_ID.K20,ce=el("p","st-cite");ce.append(el("b",null,"مثال من معلومة «"+cleanTxt(ex.t)+"»"));
  stCite(ex).split("\\n").forEach((l,i)=>{if(i)ce.append(el("br"));l.split(/(https:\\/\\/[^\\s،]+)/).forEach(x=>{if(/^https:/.test(x)){const u=el("span",null,x);u.dir="ltr";ce.append(u);}else if(x)ce.append(x);});});
  s2.append(ce,el("p","muted","والمصدر الأصلي (مثل ناسا) أهم من الموسوعة نفسها، فهو الذي يثبت المعلومة."));
  /* أفكار */
  const s3=sec("أفكار بحوث جاهزة","اختر فكرة، وابدأ من هذه المعلومات الموثقة، ثم اقرأ أكثر في قسمها."),g=el("div","st-ideas");
  ST_IDEAS.forEach(([c,t,ids])=>{const card=el("div","pt-card st-idea"),ol=el("ol");
    ids.forEach(id=>{const e=KB_BY_ID[id];if(!e)return;const li=el("li");li.append(ptRead(e,e.t));ol.append(li);});
    card.append(el("span","kick",CAT_NAMES[c]||""),el("h3",null,t),ol);g.append(card);});
  s3.append(g);
  /* نصائح */
  const s4=sec("قبل أن تسلّم بحثك"),ul=el("ul","st-tips");
  ["اكتب بأسلوبك: افهم المعلومة ثم أعد صياغتها. والنسخ الحرفي دون ذكر المصدر ليس أمينًا.",
   "اذكر المصدر الأصلي لكل معلومة، وأفضل المصادر الرسمية مثل ناسا ووكالة الفضاء الأوروبية.",
   "بعض المعلومات يتغير، مثل عدد الأقمار وأخبار المهمات، فاكتب تاريخ اطّلاعك عليها.",
   "لم تجد ما تريد؟ اسأل «أفق»، أو ابحث في القاموس، أو اسأل معلمك."].forEach(t=>ul.append(el("li",null,t)));
  const lk=el("div","pt-links");[["#glossary","القاموس"],["#quiz","اختبر نفسك"],["#myths","حقيقة أم خرافة؟"]].forEach(([h,t])=>{const a=el("a","btn btn-soft",t);a.href=h;lk.append(a);});
  s4.append(ul,lk);
  view.append(w);
}
/* ===== صفحة «للمعلمين» (1.10): اختبار وبطاقات للطباعة من أسئلة الموسوعة ومعلوماتها ===== */
const TC_LETTERS=["أ","ب","ج","د"];
function tcShuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function tcCat(q){const e=KB_BY_ID[q[4]];return e?e.c:"";}
function tcPrint(paper){
  let root=$("#print-root");if(!root){root=el("div");root.id="print-root";document.body.append(root);}
  root.replaceChildren(paper.cloneNode(true));
  const H=document.documentElement,done=()=>{H.classList.remove("print-on");removeEventListener("afterprint",done);};
  H.classList.add("print-on");addEventListener("afterprint",done);
  try{window.print();}catch(_){done();}}
function tcSelect(id,label,withGloss){
  const l=el("label",null,label),sl=el("select");sl.id=id;
  [["all","كل المواضيع"],...SECTIONS.map(x=>[x.id,x.name])].forEach(([v,t])=>{const o=el("option",null,t);o.value=v;sl.append(o);});
  l.append(sl);return [l,sl];}
function tcSeg(opts,cur,on){const g=el("div","seg");g.setAttribute("role","group");
  opts.forEach(([v,t])=>{const b=el("button",null,t);b.type="button";b.setAttribute("aria-pressed",String(v===cur));b.onclick=()=>{[...g.children].forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");on(v);};g.append(b);});return g;}
function renderTeachers(){
  setNav("teachers");
  view.replaceChildren();
  const w=el("section","wrap narrow path");
  w.append(el("span","kick","صفحة خاصة"),el("h1",null,"للمعلمين: أدوات للفصل"),
    el("p","muted","اختبارات وبطاقات جاهزة للطباعة، من أسئلة الموسوعة ومعلوماتها الموثقة. استخدامها في الفصل مجاني، مع ذكر «أفق الذكاء» مصدرًا."));
  const sec=(t,sub)=>{const x=el("section","pt-sec");x.append(el("h2",null,t));if(sub)x.append(el("p","muted",sub));w.append(x);return x;};
  /* اختبار */
  const s1=sec("اختبار للطباعة","اختر الموضوع وعدد الأسئلة، ثم اطبع الاختبار، وتأتي ورقة الإجابات في صفحة مستقلة.");
  const [ql,qs]=tcSelect("tc-topic","الموضوع");let qn=5,qlv=0;
  const ctl=el("div","tc-ctl"),nl=el("label",null,"عدد الأسئلة"),ll=el("label",null,"المستوى");
  nl.append(tcSeg([[5,"5"],[10,"10"],[15,"15"]],5,v=>{qn=v;}));
  ll.append(tcSeg([[0,"الكل"],[1,"سهل"],[2,"متوسط"],[3,"صعب"]],0,v=>{qlv=v;}));
  ctl.append(ql,nl,ll);
  const acts=el("div","tc-acts"),mk=el("button","btn btn-accent","اصنع الاختبار");mk.type="button";mk.id="tc-make";
  const pr=el("button","btn btn-line","اطبع الاختبار");pr.type="button";pr.id="tc-print";pr.hidden=true;
  const out=el("div");out.id="tc-quiz";
  mk.onclick=()=>{
    const pool=QUIZ.filter(q=>(qs.value==="all"||tcCat(q)===qs.value)&&(!qlv||q[5]===qlv)),pick=tcShuffle(pool).slice(0,qn);
    out.replaceChildren();
    if(!pick.length){out.append(el("p","st-empty","لا توجد أسئلة بهذا الموضوع والمستوى. جرّب «الكل».") );pr.hidden=true;return;}
    const p=el("div","paper"),topic=qs.value==="all"?"الفلك والفضاء":CAT_NAMES[qs.value];
    p.append(el("h3",null,"اختبار: "+topic));
    const meta=el("div","pr-meta");["الاسم: ……………………","الفصل: ……………","الدرجة: …… من "+pick.length].forEach(t=>meta.append(el("span",null,t)));p.append(meta);
    const ol=el("ol","pr-qs"),key=el("div","pr-key"),kol=el("ol");
    pick.forEach(q=>{const order=tcShuffle([0,1,2,3]),li=el("li","pr-q"),ul=el("ul","pr-opts");
      li.append(el("b",null,q[0]));order.forEach((o,i)=>ul.append(el("li",null,TC_LETTERS[i]+") "+q[1][o])));li.append(ul);ol.append(li);
      const e=KB_BY_ID[q[4]],k=el("li");k.append(el("b",null,TC_LETTERS[order.indexOf(q[2])]+") "+q[1][q[2]]),el("br"),el("span",null,q[3]));
      if(e&&e.src){const sm=el("small",null,"المصدر: "+cleanTxt(e.src));if(e.url){const u=el("span",null,e.url);u.dir="ltr";sm.append(" · ",u);}k.append(el("br"),sm);}kol.append(k);});
    key.append(el("h3",null,"ورقة الإجابات"),kol);
    p.append(ol,key,el("p","pr-foot","من موسوعة «أفق الذكاء» · ufuq-ai.github.io · أسئلة من معلومات موثقة بمصادرها"));
    out.append(p);pr.hidden=false;pr.onclick=()=>tcPrint(p);};
  acts.append(mk,pr);s1.append(ctl,acts,out);
  /* بطاقات */
  const s2=sec("بطاقات معلومات للطباعة","بطاقات قصيرة، في كل منها سؤال وجوابه ومصدره. تصلح للتوزيع على المجموعات أو لوحة الفصل.");
  const [cl,cs]=tcSelect("tc-ctopic","الموضوع");let cn=6;
  const ctl2=el("div","tc-ctl"),nl2=el("label",null,"عدد البطاقات");nl2.append(tcSeg([[6,"6"],[12,"12"]],6,v=>{cn=v;}));ctl2.append(cl,nl2);
  const acts2=el("div","tc-acts"),mk2=el("button","btn btn-accent","اصنع البطاقات");mk2.type="button";mk2.id="tc-cmake";
  const pr2=el("button","btn btn-line","اطبع البطاقات");pr2.type="button";pr2.id="tc-cprint";pr2.hidden=true;
  const out2=el("div");out2.id="tc-cards";
  mk2.onclick=()=>{
    const pool=KQ.filter(e=>!e.custom&&e.c!=="glossary"&&(cs.value==="all"||e.c===cs.value)),pick=tcShuffle(pool).slice(0,cn);
    const p=el("div","paper"),g=el("div","pr-cards");p.append(el("h3",null,"بطاقات: "+(cs.value==="all"?"الفلك والفضاء":CAT_NAMES[cs.value])));
    pick.forEach(e=>{const c=el("div","pr-card");c.append(el("b",null,e.t),el("p",null,e.a),el("span","pr-src","المصدر: "+cleanTxt(e.src||"")));g.append(c);});
    p.append(g,el("p","pr-foot","من موسوعة «أفق الذكاء» · ufuq-ai.github.io"));
    out2.replaceChildren(p);pr2.hidden=false;pr2.onclick=()=>tcPrint(p);};
  acts2.append(mk2,pr2);s2.append(ctl2,acts2,out2);
  /* في الفصل مباشرة */
  const s3=sec("في الفصل مباشرة","صفحات من أفق تصلح للعرض على شاشة الفصل:"),g3=el("div","pt-grid");
  [["#myths","حقيقة أم خرافة؟","ادعاءات منتشرة عن الفضاء، يصوّت عليها الطلاب ثم يقرؤون التصحيح ومصدره."],
   ["#quiz","اختبر نفسك","ثلاثة مستويات وشرح لكل إجابة، يناسب المنافسة بين المجموعات."],
   ["#sky","سماء الليلة","أين الكواكب الليلة من مدينتكم، لدرس عن الرصد."],
   ["#build","ورشة الصواريخ","يركّب الطلاب صاروخًا ويطلقونه، ويتعلمون أجزاءه."],
   ["#lab","مختبر الذكاء","تجارب تشرح كيف يكتشف الذكاء الاصطناعي الكواكب ويصنّف المجرات."],
   ["#glossary","القاموس","أكثر من 90 مصطلحًا مشروحًا ببساطة، مع بطاقات مراجعة."]].forEach(([h,t,d])=>{const a=el("a","pt-card",null);a.href=h;a.style.textDecoration="none";a.append(el("h3",null,t),el("p",null,d));g3.append(a);});
  s3.append(g3);
  w.append(el("p","pt-src","الأسئلة والبطاقات من معلومات الموسوعة نفسها، ولكل معلومة مصدرها الرسمي. وإن وجدت خطأ فأخبرنا."));
  view.append(w);
}
'''
rep('''/* «نجم يوم ميلادك»: المسافات من اختلاف المنظر''',JS+'''/* «نجم يوم ميلادك»: المسافات من اختلاف المنظر''')

# ---------- سجل التحديثات ورقم الإصدار ----------
rep('''const CHANGELOG=[
 {v:"1.9",''','''const CHANGELOG=[
 {v:"1.10",date:"2026-12-02",title:"للطلاب وللمعلمين",items:[
  "صفحة جديدة «للطلاب»: ابحث عن معلومة لواجبك أو بحثك وانسخها مع مصدرها جاهزًا، وأفكار بحوث لكل موضوع، وطريقة كتابة المصدر.",
  "صفحة جديدة «للمعلمين»: اختبار للطباعة مع ورقة الإجابات، وبطاقات معلومات للطباعة، وصفحات من أفق تصلح للعرض في الفصل."]},
 {v:"1.9",''')
rep('''<small class="ver">الإصدار 1.9.4 · آخر تحديث 2 ديسمبر 2026</small>''','''<small class="ver">الإصدار 1.10 · آخر تحديث 2 ديسمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
print('patch91 ok')
