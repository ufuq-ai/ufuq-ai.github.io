# 2.6.5 قليتشات صغيرة وجدها اختبار 13 ديسمبر 2026.
# 1) «ماذا ينتظرنا في السماء؟» في «جرّب»: الأحداث التي مضت (فوييجر 18 نوفمبر) تأتي بعد القادمة، لا قبلها.
# 2) العدّ التنازلي للكسوف يقول 231 يومًا والقائمة تقول «بعد 232 يومًا»: العدّ يحسب الأيام الكاملة الباقية،
#    والقائمة كانت تحسب أيام التقويم. صارت daysText للمواعيد البعيدة (أكثر من 30 يومًا) تحسب الأيام الكاملة مثل العدّ،
#    ويبقى «اليوم/غدًا/بعد يومين...» القريب بأيام التقويم.
# 3) K187 «كيف يعمل أفق؟» قديمة: لا تذكر «فكّر أعمق» و«مخ أفق الصغير»، وتقول إنه يرسل المعلومات إلى نموذج لغوي
#    وهذا داخل Claude فقط. وكانت المعلومة الوحيدة بلا مصدر، فصار مصدرها ورقة «البحث المعزز بالاسترجاع» (لويس وزملاؤه 2020).
# 4) أشرطة التمرير بيضاء في نافذة الإعدادات ونافذة «اسأل أفق» حين يكون الجهاز على المظهر الفاتح، لأن النافذتين داكنتان دائمًا.
# 5) «مدينتك» في الإعدادات و«سماء الليلة»: طرابلس مرتين. القائمة مقسومة بالدول، لكن الاختيار يظهر «طرابلس» وحدها،
#    وقارئ الشاشة لا يقرأ اسم المجموعة. صار الاسم المكرر يحمل دولته: «طرابلس (لبنان)» و«طرابلس (ليبيا)».
# 6) «لوحة الفريق» (#panel) تعمل داخل Claude فقط. في الموقع العام كانت تفتح لأي أحد بنص قديم
#    («اطلبها من صاحب الموقع عبر قائمة المشاركة»). صار الرابط يرجع إلى الرئيسية حين لا يوجد Claude.
# 7) رابط غير معروف (#xyz) يعرض الرئيسية لكن يبقى عنوانه، فيصير اسم التبويب «أُفُقُ الذَّكَاءِ · أفق الذكاء».
#    صار يرجع إلى #home ويبقى اسم التبويب «أفق الذكاء».
# 8) «ابدأ من هنا»: قارئ الشاشة يقرأ «جرّبتها (جرّبتها)» لأن النص الظاهر ونسخة قارئ الشاشة كلاهما موجود. حُذفت النسخة المخفية.
import os,json
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

K187_OLD="أفق يعمل بطريقة اسمها «البحث المعزز بالاسترجاع». حين تسأله يحوّل سؤالك إلى كلمات مفتاحية، ويبحث عنها في معلومات الموسوعة الموثقة، ويعطي كل معلومة درجة تطابق. ثم يعرض لك المعلومة الأعلى درجة كما هي إذا غطّت نصف كلمات سؤالك المهمة على الأقل، وإلا أخبرك أنه لم يجد الجواب. أو يرسل أفضل المعلومات إلى نموذج لغوي ليكتب منها جوابًا ويذكر أرقامها. اضغط «كيف فكّر أفق؟» تحت أي جواب لترى هذه الخطوات."
K187_NEW="أفق يعمل بطريقة اسمها «البحث المعزز بالاسترجاع»: يبحث أولًا في معلومات الموسوعة الموثقة، ثم يجيب منها. حين تسأله يحوّل سؤالك إلى كلمات مفتاحية، ويعطي كل معلومة درجة تطابق، ويعرض لك المعلومة الأعلى درجة كما هي إذا غطّت كلمات سؤالك المهمة بما يكفي. وإذا لم يجد الجواب بالكلمات، يعرض عليك «فكّر أعمق»، فيحوّل «مخ أفق الصغير» سؤالك إلى أرقام تمثل معناه داخل جهازك، ويختار المعلومة الأقرب إليه في المعنى، وإلا أخبرك أنه لم يجد الجواب. وفي نسخة أفق داخل Claude يرسل أفضل المعلومات إلى نموذج لغوي ليكتب منها جوابًا ويذكر أرقامها. اضغط «كيف فكّر أفق؟» تحت أي جواب لترى هذه الخطوات."
K187_KW_OLD='"كيف يعمل افق كيف تشتغل كيف تجاوب كيف تفكر rag بحث معزز بالاسترجاع افق نفسه مساعد الموسوعه"'
K187_KW_NEW='"كيف يعمل افق كيف تشتغل كيف تجاوب كيف تفكر rag بحث معزز بالاسترجاع افق نفسه مساعد الموسوعه فكر اعمق مخ افق الصغير"'
SRC_NAME="arXiv (ورقة لويس وزملائه 2020)"

edit('src/ai-horizon.html',[
  # 1) و2)
  ('  evs.forEach(e=>{const past=evEnd(e)<=Date.now();const r=el("div","ev"+(past?" past":""));',
   '  /* القادمة أولًا، ثم ما مضى (2.6.5) */\n  [...evs.filter(e=>evEnd(e)>Date.now()),...evs.filter(e=>evEnd(e)<=Date.now())].forEach(e=>{const past=evEnd(e)<=Date.now();const r=el("div","ev"+(past?" past":""));'),
  ('function daysText(d){const t0=new Date();t0.setHours(0,0,0,0);const t1=new Date(d);t1.setHours(0,0,0,0);return daysN(Math.round((t1-t0)/864e5));}',
   '/* القريب بأيام التقويم (اليوم، غدًا...)، والبعيد (أكثر من شهر) بالأيام الكاملة الباقية مثل عدّاد الكسوف (2.6.5) */\nfunction daysText(d){const t0=new Date();t0.setHours(0,0,0,0);const t1=new Date(d);t1.setHours(0,0,0,0);const n=Math.round((t1-t0)/864e5);return daysN(n>30?Math.floor((new Date(d)-Date.now())/864e5):n);}'),
  # 3)
  (K187_KW_OLD+', "'+K187_OLD+'", "", ""]', K187_KW_NEW+', "'+K187_NEW+'", "", "'+SRC_NAME+'"]'),
  ('Object.assign(SRC,{"K169":', 'Object.assign(SRC,{"K187": ["https://arxiv.org/abs/2005.11401", "'+SRC_NAME+'"], "K169":'),
  # 4)
  ('.set::backdrop{background:rgba(4,2,14,.66)}',
   '.set::backdrop{background:rgba(4,2,14,.66)}\n/* نافذتا الإعدادات و«اسأل أفق» داكنتان في كل المظاهر، فأشرطة التمرير فيهما داكنة (2.6.5) */\n.set-card,.drawer{color-scheme:dark}'),
  # 5)
  ('function skCityOpts(sel){let g=null;SK_CITIES.forEach(([n,,,,c],i)=>{if(!g||g.label!==c){g=el("optgroup");g.label=c;sel.append(g);}const o=el("option",null,n);',
   '/* المدينة التي يتكرر اسمها تحمل دولتها: طرابلس (لبنان) وطرابلس (ليبيا) (2.6.5) */\nfunction skCityOpts(sel){let g=null;SK_CITIES.forEach(([n,,,,c],i)=>{if(!g||g.label!==c){g=el("optgroup");g.label=c;sel.append(g);}const o=el("option",null,SK_CITIES.filter(x=>x[0]===n).length>1?n+" ("+c+")":n);'),
  # 6) و7)
  ('  const h=location.hash.slice(1);\n  visitRoute(h);',
   '  let h=location.hash.slice(1);\n  visitRoute(h);'),
  ('  else if(h==="panel") renderPanel();',
   '  else if(h==="panel"&&window.claude) renderPanel(); /* لوحة الفريق داخل Claude فقط (2.6.5) */'),
  ('  else renderHome();\n  const h1=view.querySelector("h1")',
   '  else{if(h&&h!=="home"){h="home";history.replaceState(null,"","#home");}renderHome();} /* رابط غير معروف: الرئيسية باسمها (2.6.5) */\n  const h1=view.querySelector("h1")'),
  # 8)
  ('<span class="go">${t[x.k]?"جرّبتها":x.go+" ←"}</span>${t[x.k]?\'<span class="sr-only"> (جرّبتها)</span>\':""}</span>',
   '<span class="go">${t[x.k]?"جرّبتها":x.go+" ←"}</span></span>'),
  # الإصدار
  ('<small class="ver">الإصدار 2.6.4 · آخر تحديث 13 ديسمبر 2026</small>','<small class="ver">الإصدار 2.6.5 · آخر تحديث 13 ديسمبر 2026</small>'),
  ('fixes:[{v:"2.6.4",date:"2026-12-13",','fixes:[{v:"2.6.5",date:"2026-12-13",text:"إصلاحات صغيرة: قائمة «ماذا ينتظرنا في السماء؟» تبدأ بالقادم، وتتفق مع عدّاد الكسوف في عدد الأيام. ومعلومة «كيف يعمل أفق؟» صارت تشرح «فكّر أعمق» ولها مصدر. وأشرطة التمرير داكنة في نافذتي الإعدادات و«اسأل أفق»، و«طرابلس» تظهر مع دولتها في قائمة المدن. والرابط غير المعروف يرجع إلى الرئيسية، وقارئ الشاشة لا يكرر كلمة «جرّبتها»."},{v:"2.6.4",date:"2026-12-13",'),
])

# الإنجليزية: نص K187 ومصدره
P=os.path.join(D,'..','src','en','content.json')
d=json.load(open(P,encoding='utf-8'))
f=[x for x in d['facts'] if x.get('id')=='K187'] if isinstance(d['facts'],list) else [d['facts']['K187']]
assert len(f)==1 and f[0]['ar']['a']==K187_OLD,f
f[0]['ar']['a']=K187_NEW
f[0]['a']=("Ufuq works with a method called “retrieval-augmented generation” (RAG): it first searches the encyclopedia's sourced facts, then answers from them. "
  "When you ask it something, it turns your question into keywords, gives each fact a match score, and shows you the top-scoring fact as it is if it covers enough of the important words in your question. "
  "If it does not find the answer by keywords, the Arabic edition offers “Think deeper”: Ufuq's small brain turns your question into numbers that represent its meaning, on your own device, and picks the fact closest to it in meaning; otherwise, it tells you it did not find the answer. "
  "In the edition of Ufuq inside Claude, it sends the best facts to a language model, which writes an answer from them and cites their numbers. "
  "In the Arabic edition, the “How did Ufuq think?” button under each answer shows these steps.")
assert SRC_NAME not in d['sources']
d['sources'][SRC_NAME]="arXiv (Lewis et al. 2020)"
open(P,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,indent=1)+'\n')

# اختبار التدفقات: اللوحة في الموقع العام ترجع إلى الرئيسية، والرابط غير المعروف يرجع إلى #home باسم الموقع
edit('tests/flows.js',[
  ("await t('panel locked offline',async()=>/لفريق أفق الذكاء|يتحقق/.test(await p.textContent('#view')));",
   "await t('panel -> home outside Claude',async()=>await p.locator('.hero').count()===1&&(await p.evaluate(()=>location.hash))==='#home');"),
  ("await t('observatory -> home',async()=>await p.locator('.hero').count()===1);",
   "await t('observatory -> home',async()=>await p.locator('.hero').count()===1&&(await p.evaluate(()=>location.hash))==='#home'&&await p.title()==='أفق الذكاء');"),
])
