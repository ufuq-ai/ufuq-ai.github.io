# 2.6.1 «حارس الموضوع» في «اسأل أفق»: لا يجيب بثقة عن جرم آخر.
# قبله: «كم حجم المريخ» ← «ما حجم الكون المرئي؟»، و«كم قمر للمريخ» و«كم جاذبية المريخ» ← «متى تصل مركبة يوروبا كليبر إلى المشتري؟»،
# و«فيه كائنات فضائية؟» ← «طقس الفضاء».
# 1) الحارس (chatOff): إذا ذكر السؤال جرمًا (CH_ENT) ولم يذكره عنوان المعلومة الأعلى، فليست جوابه إذا كان عنوانها عن جرم آخر من نوعه
#    (كوكب بدل كوكب)، أو لم يرد الجرم في كلماتها المفتاحية ونصها أبدًا. أما «وش أقرب كوكب للشمس» فجوابها عن عطارد صحيح:
#    الشمس في السؤال مرجع، وعطارد كوكب لا نجم. قيس على أسئلة ask.js كلها قبل كتابته (CHECK9 كُتبت قبله): أصلح 3 ولم يُفسد شيئًا.
#    يعتذر أفق ويقترح معلومات عن الجرم نفسه، ولا يعرض «فكّر أعمق» (المخ الصغير لا يختار إلا المعلومة الأعلى بالكلمات، وهي عن شيء آخر).
# 2) «فضائيين» و«فضايين» كانتا تُقطعان إلى «فضا» (الفضاء) وهما في أخوات «كائنات»، فصارت كل معلومة فيها «الفضاء» أختًا لـ«كائنات».
# 3) سجل التحديثات: 2.6.1 تحت 2.6، وتاريخ 2.6 صار 13 ديسمبر (نُشر بعد منتصف الليل بتوقيت السعودية).
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)

# ---- 2) «فضائيين» لا تصير «فضا»
rep('''  if(!cut&&t.length>=4&&/^[ولبفك]/.test(t)&&!KB_VOCAB.has("ال"+t)&&KB_VOCAB.has(t.slice(1))) t=t.slice(1);
''','''  if(!cut&&t.length>=4&&/^[ولبفك]/.test(t)&&!KB_VOCAB.has("ال"+t)&&KB_VOCAB.has(t.slice(1))) t=t.slice(1);
  /* 2.6.1: «فضائيين» و«فضايين» (الكائنات الفضائية) كلمة واحدة لا تُقطع إلى «فضا» (الفضاء)، وإلا صارت كل معلومة فيها «الفضاء» أختًا لـ«كائنات» */
  if(/^فضاي{1,2}ين$/.test(t)) return "فضايين";
''')

# ---- 1) الحارس: الأجرام المذكورة في السؤال تُحفظ مع نتائج البحث، وkbPick لا يختار معلومة عن جرم آخر
rep('''  return out.sort((a,b)=>b.rank-a.rank||b.score-a.score);
}
const GLOSS_TAIL=''','''  const res=out.sort((a,b)=>b.rank-a.rank||b.score-a.score);
  res.ents=chatEnts(q);
  return res;
}
const GLOSS_TAIL=''')
rep('''/* «اسأل أفق» يجيب من المعلومة الأعلى درجة فقط إذا كانت درجتها 2 أو أكثر وغطّت نصف وزن كلمات السؤال على الأقل، وإلا اعتذر */
const KCOV=.5;
function kbPick(hits){const h=hits[0];return h&&h.score>=2&&h.cov>=KCOV?h:null;}''','''/* «اسأل أفق» يجيب من المعلومة الأعلى درجة فقط إذا كانت درجتها 2 أو أكثر وغطّت نصف وزن كلمات السؤال على الأقل،
   وكانت عن الجرم الذي سألت عنه إن ذكرت جرمًا (2.6.1، kbOff)، وإلا اعتذر */
const KCOV=.5;
function kbPick(hits){const h=hits[0];return h&&h.score>=2&&h.cov>=KCOV&&!kbOff(hits)?h:null;}
/* 2.6.1: المعلومة الأعلى قوية بالكلمات لكنها عن غير الجرم الذي في السؤال؟ */
function kbOff(hits){const h=hits[0];return !!h&&!!hits.ents&&h.score>=2&&h.cov>=KCOV&&chatOff(h.e,hits.ents);}
/* معلومات عن أجرام السؤال (في عنوانها) للاقتراح، من نتائج البحث أولًا ثم من الموسوعة */
function kbAbout(hits){const E=hits.ents||[],on=e=>e.c!=="glossary"&&E.some(x=>chatHas(e.t,x));
  const a=hits.filter(h=>on(h.e)).map(h=>h.e);for(const e of KB)if(a.length<3&&on(e)&&!a.includes(e))a.push(e);return a.slice(0,3);}''')
rep('''function chatHas(t,ent){const k=knorm(t),e=knorm(ent);return e.startsWith("ال")?k.includes(e)||k.includes("ل"+e.slice(1)):k.includes(e);}
''','''function chatHas(t,ent){const k=knorm(t),e=knorm(ent);return e.startsWith("ال")?k.includes(e)||k.includes("ل"+e.slice(1)):k.includes(e);}
/* 2.6.1 «حارس الموضوع»: كل الأجرام المذكورة في السؤال، ونوع كل جرم (الشمس نجم، والقمر قمر، والباقي كواكب) */
function chatEnts(q){const E=[];String(q).trim().split(/\\s+/).forEach(w=>{const x=chatEntOf(chatN(w));if(x&&!E.includes(x.e))E.push(x.e);});return E;}
const chatCls=x=>x==="الشمس"?1:x==="القمر"?2:0;
/* المعلومة ليست عن أي جرم في السؤال؟ لا يذكره عنوانها، وعنوانها عن جرم آخر من نوعه («كم قمر للمريخ» ومعلومة عن المشتري)،
   أو لا يرد الجرم في كلماتها المفتاحية ونصها أبدًا («كم حجم المريخ» و«ما حجم الكون المرئي؟»). و«وش أقرب كوكب للشمس» جوابها
   عن عطارد: الشمس فيه مرجع، وعطارد كوكب لا نجم */
function chatOff(e,E){
  if(!E||!E.length||E.some(x=>chatHas(e.t,x)))return false;
  if(CH_ENT.some(x=>!E.includes(x)&&chatHas(e.t,x)&&E.some(y=>chatCls(y)===chatCls(x))))return true;
  return !E.some(x=>chatHas(e.k+" "+e.a,x));}
const chatAnd=E=>E.map((x,i)=>i?"و"+x:x).join(" ");
''')

# الاعتذار: يقول إنه لم يجد، ويقترح معلومات عن الجرم نفسه، بلا «فكّر أعمق»
rep('''  if(!pick){const sg=kbSuggest(hits);CHAT.last={e:null,q,rel:[],subj:CHAT.subj,no:1};
    bubble.append(el("p","fun-x fun-say",funPick(FUN_NO)));
    if(!sg.length)''','''  if(!pick){const off=kbOff(hits),sg=off?kbAbout(hits).map(e=>({e})):kbSuggest(hits);CHAT.last={e:null,q,rel:[],subj:CHAT.subj,no:1};
    bubble.append(el("p","fun-x fun-say",funPick(FUN_NO)));
    if(off){bubble.append(el("p",null,"لم أجد في الموسوعة جوابًا عن هذا بعد."+(sg.length?" وهذه معلومات عن "+chatAnd(hits.ents)+":":"")));
      if(sg.length){const more=el("div","schips");more.style.marginTop="8px";
        sg.forEach(({e})=>{const c=el("button","schip",e.t);c.type="button";c.onclick=()=>ask(e.t);more.append(c);});bubble.append(more);}}
    else if(!sg.length)''')
rep('''  if(!MINI_URL||!h||!((h.cov||0)>=MINI_RULE.cov)||typeof fetch!=="function")return;''',
    '''  if(!MINI_URL||!h||!((h.cov||0)>=MINI_RULE.cov)||typeof fetch!=="function"||(hits.ents&&chatOff(h.e,hits.ents)))return;''')

# «كيف فكّر أفق؟»: سبب الاعتذار
rep('''    l4.append(el("b",null,"اختار الجواب. "),kbPick(hits)?''','''    if(kbOff(hits))l4.append(el("b",null,"اختار الجواب. "),`سؤالك عن ${chatAnd(hits.ents)}، والمعلومة الأعلى درجة («${hits[0].e.t}») عن شيء آخر. فاعتذر بدل أن يعرض جوابًا عن غير ما سألت عنه، واقترح معلومات عن ${chatAnd(hits.ents)}.`);
    else l4.append(el("b",null,"اختار الجواب. "),kbPick(hits)?''')

# المخ الصغير: لا يعتمد معلومة عن جرم آخر (فهو لا يختار إلا المعلومة الأعلى بالكلمات)
rep('''  return {ok:!!h&&cov>=MINI_RULE.cov&&sim>=MINI_RULE.sim&&top.includes(h.e.id),h,sim,cov,near:all.slice(0,3)};''',
    '''  return {ok:!!h&&cov>=MINI_RULE.cov&&sim>=MINI_RULE.sim&&top.includes(h.e.id)&&!(hits.ents&&chatOff(h.e,hits.ents)),h,sim,cov,near:all.slice(0,3)};''')

# المتابعة («طيب والمريخ؟»): اعتذار الحارس مثل اعتذار المعلومة التي ليست عن موضوع السؤال
rep('''    if(pk&&!chatAbout(pk.e,f.subj)){''','''    if((pk&&!chatAbout(pk.e,f.subj))||kbOff(h2)){''')

# ---- 3) سجل التحديثات ورقم الإصدار
rep(''' {v:"2.6",date:"2026-12-12",title:"أفق الذكي",items:[''',''' {v:"2.6",date:"2026-12-13",title:"أفق الذكي",items:[''')
rep('''ثم اكتشف: هل تعرف ما تكتب؟"]},''','''ثم اكتشف: هل تعرف ما تكتب؟"],fixes:[{v:"2.6.1",date:"2026-12-13",text:"«اسأل أفق» صار أصدق: إذا سألت عن جرم وليس في الموسوعة جواب سؤالك عنه، يقول ذلك ويقترح عليك معلومات عن الجرم نفسه، بدل أن يجيب بثقة عن شيء آخر. فقد كان يجيب «كم حجم المريخ؟» بحجم الكون. وصار يجيب «فيه كائنات فضائية؟» عن البحث عن حياة خارج الأرض، لا عن طقس الفضاء."}]},''')
rep('<small class="ver">الإصدار 2.6 · آخر تحديث 12 ديسمبر 2026</small>','<small class="ver">الإصدار 2.6.1 · آخر تحديث 13 ديسمبر 2026</small>')

open(P,'w',encoding='utf-8').write(s)
print('patch132 ok')
