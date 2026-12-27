# 4.0.3 (28 ديسمبر 2026)، الجزء الثاني: كل الأقسام كما يراها زائر جاء من رابط ولا يعرف أفق.
# السبب: خالد طلب أن يُدرس باقي الموقع كما دُرست أول شاشة. القاعدة هنا: أول ما يراه الزائر هو ما جاء من أجله.
# لا ميزة جديدة ولا معلومة جديدة: تغيّر الترتيب، واختُصرت ثلاث جمل، ولم يُحذف قسم.
import os,json
D=os.path.dirname(os.path.abspath(__file__))
def edit(path,L):
    p=os.path.join(D,'..',*path.split('/'));s=open(p,encoding='utf-8').read()
    for x in L:
        o,n=x[0],x[1];c=x[2] if len(x)>2 else 1
        assert s.count(o)==c,(path,s.count(o),o[:100])
        s=s.replace(o,n)
    open(p,'w',encoding='utf-8').write(s)

edit('src/ai-horizon.html',[
# ---------- 1) صفحة الموضوع: الشرح، ثم الأسئلة، ثم الأرقام والرحلات ----------
('  const items=KQ.filter(e=>e.c===s.id);\n  qs.append(','  const items=topicOrder(s.id,KQ.filter(e=>e.c===s.id));\n  qs.append('),
('''  const facts=el("div","facts");
  s.facts.forEach(''','''  /* 4.0.3: الأرقام والرحلات بعد الأسئلة، فمن جاء بسؤال يجده تحت الشرح مباشرة */
  const more=el("article","wrap narrow article t-more");more.append(el("h2",null,s.name+" بالأرقام"));
  const facts=el("div","facts");
  s.facts.forEach('''),
('  art.append(facts,el("p","legend",','  more.append(facts,el("p","legend",'),
('if(s.id==="exploration")art.append(','if(s.id==="exploration")more.append('),
('if(s.id==="astrophysics"||s.id==="blackholes")art.append(','if(s.id==="astrophysics"||s.id==="blackholes")more.append('),
('if(s.id==="ai")art.append(','if(s.id==="ai")more.append('),
('  view.append(head,art,qs,pager);','  view.append(head,art,qs,more,pager);'),
('function renderTopic(id){','''/* 4.0.3: أول الأسئلة ما سمع عنه الجميع، ثم البقية بترتيبها. وصفحات topic/ تقرأ القائمة نفسها (seo.py) */
const TOPIC_FIRST={"planets":["K20","K21","K30","K77"],"blackholes":["K33","K34","K234","K235","K355"],"astrophysics":["K322","K70","K245","K249","K307"],"exploration":["K363","K50","K141","K328","K361"]};
function topicOrder(id,L){const F=TOPIC_FIRST[id]||[],r=e=>{const i=F.indexOf(e.id);return i<0?F.length:i;};return L.map((e,i)=>[e,i]).sort((a,b)=>r(a[0])-r(b[0])||a[1]-b[1]).map(x=>x[0]);}
function renderTopic(id){'''),
('{v:"≈ 4 × 10⁶ M☉", l:"كتلة القوس A*','{v:"≈ 4 ملايين شمس", ar:true, l:"كتلة القوس A*'),
('.qs h2{font-size:1.4rem}','.qs h2,.t-more h2{font-size:1.4rem}.t-more{padding-top:18px}.t-more h2{margin:0}'),

# ---------- 2) المختبر: «اصطد كوكبًا» يبدأ بالصيد نفسه ----------
('$("#x-hunt").prepend(k90Cta()); /* 2.9: باب مهمة «الكوكب الثامن» */','$("#hunt").after(k90Cta()); /* 2.9: باب مهمة «الكوكب الثامن» (4.0.3: بعد الصيد، لا قبله) */'),
('هذا سطوع نجم على مدى 60 يومًا، وكل نقطة قياس واحد. حين يمر كوكب أمام النجم يخفت ضوؤه قليلًا ثم يعود. اضغط على كل مكان ترى فيه خفوتًا، واضغط على العلامة مرة أخرى لتحذفها.','هذا ضوء نجم على مدى 60 يومًا. حين يمر كوكب أمامه يخفت قليلًا ثم يعود. اضغط على كل مكان ترى فيه خفوتًا.'),
('`علّمت ${arN(marks.length,W_PLACE)}.`','`علّمت ${arN(marks.length,W_PLACE)}. اضغط العلامة مرة أخرى لتحذفها.`'),

# ---------- 3) الصالة والقاعة: اللعب قبل ملف اللاعب، لمن لم يلعب بعد ----------
('  const sky=gmSky(view.querySelector(".gm-sky"));','  if(!rk.s&&!tried)$("#gm-badges").closest(".wrap").prepend(view.querySelector(".gm-cons")); /* 4.0.3: ملف كله أصفار لا يسبق الألعاب */\n  const sky=gmSky(view.querySelector(".gm-sky"));'),

# ---------- 4) تشريح الصاروخ: الصاروخ وأجزاؤه أولًا، ثم المهمة ----------
('''  <section class="wrap k90 skm" id="rk-m"></section>
  <section class="wrap rk">
''','''  <section class="wrap rk rk-1">
'''),
('''وتقسيم الأجزاء إلى أربعة أنظمة مأخوذ من دليل ناسا للمبتدئين.</p>
    </div>
''','''وتقسيم الأجزاء إلى أربعة أنظمة مأخوذ من دليل ناسا للمبتدئين.</p>
    </div>
  </section>
  <section class="wrap k90 skm" id="rk-m"></section>
  <section class="wrap rk">
'''),
('.rk{padding-block:26px 60px;','.rk.rk-1{padding-bottom:10px}\n.rk{padding-block:26px 60px;'),

# ---------- 5) «صفحة خاصة» تُقرأ «ممنوعة»: مكانها من أين جاءت الصفحة ----------
('el("span","kick","صفحة خاصة")','el("span","kick","من موسوعة أفق")',3),
('<span class="kick">صفحة خاصة</span>','<span class="kick">من موسوعة أفق</span>'),

# ---------- 6) الكسوف: جملتان ثم مدينتك، والتفاصيل في «عن هذا الكسوف» ----------
('''يمر ظل القمر فوق غرب السعودية وجنوبها، فيصير النهار كالليل دقائق في جدة ومكة والطائف والباحة وأبها وجازان ونجران، وترى بقية المملكة كسوفًا جزئيًا. وقبل السعودية يمر ظله فوق المغرب والجزائر وتونس وليبيا ومصر، وبعدها فوق اليمن والصومال، ويُرى جزئيًا في بقية الدول العربية. اختر دولتك ومدينتك لترى ما سيحدث في سمائها بالضبط.`}''','''يصير النهار كالليل دقائق في جدة ومكة وغرب السعودية وجنوبها. اختر مدينتك لترى ما سيحدث في سمائها بالضبط.`}'''),
('''<h2 class="ec-h">عن هذا الكسوف</h2>
    <ul class="ec-list">
''','''<h2 class="ec-h">عن هذا الكسوف</h2>
    <ul class="ec-list">
      ${past?"":"<li>يكون كليًا في جدة ومكة والطائف والباحة وأبها وجازان ونجران، وجزئيًا في بقية المملكة. وقبل السعودية يمر ظل القمر فوق المغرب والجزائر وتونس وليبيا ومصر، وبعدها فوق اليمن والصومال، ويُرى جزئيًا في بقية الدول العربية.</li>"}
'''),

# ---------- 7) الاختبار والقاموس: المواضيع في سطر واحد يُسحب على الجوال، فيظهر ما بعدها ----------
('"اختر موضوعًا ومستوى"),el("p","muted",`${QUIZ.length} سؤالًا من معلومات الموسوعة الموثقة. خمسة أسئلة في كل جولة، ومع كل إجابة شرح قصير ورابط للمعلومة.`)','"اختر مستوى وابدأ"),el("p","muted","خمسة أسئلة في كل جولة، ومع كل إجابة شرح قصير ورابط للمعلومة.")'),
('    box.append(tp);\n    const P=pool()','    box.append(tp);rowTo(tp);\n    const P=pool()'),
('    letters.replaceChildren();','    rowTo(chips);letters.replaceChildren();'),
('function renderGlossary(){','''/* 4.0.3: المختار يبقى ظاهرًا في سطر المواضيع الذي يُسحب */
function rowTo(r){requestAnimationFrame(()=>{const a=r.querySelector('[aria-pressed="true"]');if(!a||r.scrollWidth<=r.clientWidth)return;const x=a.getBoundingClientRect(),y=r.getBoundingClientRect();r.scrollLeft+=x.left+x.width/2-y.left-y.width/2;});}
function renderGlossary(){'''),
('.g-chips button:hover,.g-letters button:hover','''@media (max-width:560px){.g-chips,.g-letters{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding:2px 2px 6px;-webkit-mask-image:linear-gradient(to left,#000 86%,transparent);mask-image:linear-gradient(to left,#000 86%,transparent)}
.g-chips::-webkit-scrollbar,.g-letters::-webkit-scrollbar{display:none}.g-chips button,.g-letters button{flex:none;white-space:nowrap}
[dir="ltr"] :is(.g-chips,.g-letters){-webkit-mask-image:linear-gradient(to right,#000 86%,transparent);mask-image:linear-gradient(to right,#000 86%,transparent)}}
.g-chips button:hover,.g-letters button:hover'''),

# ---------- 8) «حقيقة أم خرافة؟»: الادعاءات أولًا، ومحكمة القمر بعدها ----------
('w.append(mtCta(),bar,list,done);','w.append(bar,list,done,mtCta());'),

# ---------- 9) «عن المشروع»: ما أفق أولًا ----------
('''      <p>يشهد العالم تطورًا تقنيًا متسارعًا، وأصبح الذكاء الاصطناعي من أهم التقنيات التي تسهم في تطوير العلوم والمعرفة، ومن أبرز المجالات التي تستفيد منه علوم الفلك والفضاء.</p>
''',''),
('لتصبح المعرفة أسهل وأوضح للطلاب والباحثين وكل المهتمين.</p>\n','لتصبح المعرفة أسهل وأوضح للطلاب والباحثين وكل المهتمين.</p>\n      <p>يشهد العالم تطورًا تقنيًا متسارعًا، وأصبح الذكاء الاصطناعي من أهم التقنيات التي تسهم في تطوير العلوم والمعرفة، ومن أبرز المجالات التي تستفيد منه علوم الفلك والفضاء.</p>\n'),

# ---------- 10) فقاعة السهر: لا تغطي أول صفحة في أول زيارة، وتقال في الصفحة التالية ----------
('  fwSig();fwNight();fwDay();},2500);','  fwSig();if(fwVisit!==1)fwNight();fwDay();},2500); /* 4.0.3: في أول زيارة ينتظر السهر الصفحة الثانية */'),

# ---------- 11) ورشة الصواريخ: المنصة تحت الشاشة على الجوال، فالسطر تحت القطع يقول ما رُكّب وما بعده ----------
(''':"اضغط قطعة لتضعها فوق الصاروخ، أو اسحبها إلى المنصة. ابدأ من الأسفل: محرك، ثم خزان، ثم الحمولة.";''',''':rwJust?`ركّبت «${rwJust}» على المنصة. ${(h=>!h("tank")?"التالي: خزان من «الخزانات».":!h("pay")?"التالي: حمولة من «الحمولات».":"انزل إلى «افحص ثم أطلق»، أو أضف قطعة أخرى.")(c=>stackOf().some(x=>RW_PARTS[x].cat===c))}`:"اضغط قطعة لتضعها فوق الصاروخ، أو اسحبها إلى المنصة. ابدأ من الأسفل: محرك، ثم خزان، ثم الحمولة.";rwJust="";'''),
('    sel=null;save();bay();panel();items();\n  }\n  function bay(){','    sel=null;rwJust=P.n;save();bay();panel();items();\n  }\n  function bay(){'),
('<p class="lab-note" id="rw-hint"></p>','<p class="lab-note" id="rw-hint" aria-live="polite"></p>'),
('function renderWorkshop(){','let rwJust=""; /* 4.0.3: آخر قطعة رُكّبت، لسطر الإرشاد تحت القطع */\nfunction renderWorkshop(){'),

# السجل
('ومواضيع الموسوعة الثمانية قريبة من أول الصفحة وفي أول «كل أقسام أفق»، والألعاب في أول «جرّب»."','ومواضيع الموسوعة الثمانية قريبة من أول الصفحة وفي أول «كل أقسام أفق»، والألعاب في أول «جرّب». وفي بقية الأقسام صار أول ما تراه هو ما جئت من أجله: الأسئلة تحت شرح كل موضوع، والصاروخ قبل مهمته، والصيد أول المختبر، وبطاقات الاحتفال في آخر كل قسم."'),
])

# قاعة التجارب: التجارب، ثم «كيف تعمل»، ثم ملف الباحث لمن لم يكتشف شيئًا بعد
P=os.path.join(D,'..','src','ai-horizon.html');s=open(P,encoding='utf-8').read()
a=s.index('  <section class="sec xp-sec"><div class="wrap narrow">\n    <h2 class="xp-h2">كيف تعمل التجربة</h2>');b=s.index('  <section class="sec xp-sec"><div class="wrap narrow">\n    <h2 class="xp-h2">التجارب</h2>',a);c=s.index('  <section class="sec xp-sec"><div class="wrap narrow">\n    <h2 class="xp-h2">أوسمة المختبر</h2>',b)
s=s[:a]+s[b:c]+s[a:b]+s[c:]
o='$("#xp-snd").onclick=';assert s.count(o)==1,s.count(o);s=s.replace(o,'if(!n)$("#xp-badges").closest(".wrap").prepend(view.querySelector(".xp-cons2")); /* 4.0.3 */\n  '+o)
open(P,'w',encoding='utf-8').write(s)

# الإنجليزية: الرقم نفسه بصيغة تُقرأ، وعنوان الأرقام
edit('src/en/content.json',[('     "v": "≈ 4 × 10⁶ M☉",\n     "l": "Mass','     "v": "≈ 4 million Suns",\n     "l": "Mass'),('      "v": "≈ 4 × 10⁶ M☉",\n      "l": "كتلة','      "v": "≈ 4 ملايين شمس",\n      "ar": true,\n      "l": "كتلة')])
edit('src/en/ui.py',[('''    ('qs.append(el("h2",null,"أسئلة عن "+s.name));',''','''    ('more.append(el("h2",null,s.name+" بالأرقام"));', 'more.append(el("h2",null,s.name+" in numbers"));'),
    ('qs.append(el("h2",null,"أسئلة عن "+s.name));',''')])
p=os.path.join(D,'..','src','en','ui.py');u=open(p,encoding='utf-8').read()
import re
u,n=re.subn(r'(\)|"\);?)?((?:if\(s\.id==="[a-z]+"(?:\|\|s\.id==="[a-z]+")?\))|  )art\.append\((facts,|rocketCta|slCta|labCta)',lambda m:(m.group(1) or '')+m.group(2)+'more.append('+m.group(3),u);print('ui.py',n)
open(p,'w',encoding='utf-8').write(u)

# الصفحات الثابتة: الترتيب نفسه، ومسافة بين المصطلح واسمه الإنجليزي
edit('seo.py',[("        facts = [r for r in KB if r[1] == t['id']]\n","        facts = [r for r in KB if r[1] == t['id']]\n        first = re.search(r'\"%s\":(\\[[^\\]]*\\])' % t['id'], re.search(r'const TOPIC_FIRST=(\\{.*?\\});', src).group(1))  # 4.0.3: ترتيب صفحة الموضوع في أفق نفسه\n        first = json.loads(first.group(1)) if first else []\n        facts.sort(key=lambda r: first.index(r[0]) if r[0] in first else len(first))\n"),
 ('margin-inline-start:8px;direction:ltr','margin-right:8px;direction:ltr')])

# الاحتفال: آخر كل قسم، ومعه سطر يشرحه. ومن جاء من «خذني إليها» ينزل إليه مباشرة
edit('fest/fest.js',[
('w.append(el("p","kf-why","وصل أفق إلى ألف زيارة، وهذا احتفاله حتى 31 ديسمبر."),c);','w.append(kfWhy(),c);'),
('function kfRoute(h){','const kfWhy=()=>el("p","kf-why","وصل أفق إلى ألف زيارة، وهذا احتفاله حتى 31 ديسمبر.");let kfTake=0;\nfunction kfRoute(h){'),
('''  const c=kfWrap(k),hd=view.querySelector(".page-head,.sa-hero"),h1=view.querySelector("h1");
''','''  const c=kfWrap(k);if(!c.querySelector(".kf-bar"))c.prepend(kfWhy());view.append(c);if(kfTake){kfTake=0;setTimeout(()=>c.isConnected&&c.scrollIntoView({block:"center"}),350);}}
'''),
('''  if(k==="quiz"||k==="tools")view.append(c);else if(hd)hd.after(c);else if(h1&&h1.nextElementSibling&&h1.nextElementSibling.matches("p")){c.classList.remove("wrap");h1.nextElementSibling.after(c);}else view.append(c);}
''',''),
('kfBtn("خذني إليها",()=>{location.hash=KF_WHERE[k];}','kfBtn("خذني إليها",()=>{kfTake=1;location.hash=KF_WHERE[k];}'),
])
edit('fest/fest.css',[('.kf-why{margin:36px 0 -4px;','.kf-sec>.kf-why{margin-bottom:14px}.kf-why{margin:36px 0 -4px;')])
# سماء أفق: من جاء من رابط يعرف ما هذه النجوم قبل أن يلمس
edit('sky/app.js',[('await wait(900);hint("المسه");','await wait(900);hint("كل زيارة إلى أفق نجمة هنا. المس مكان نجمتك");')])
print('patch211 ok')
