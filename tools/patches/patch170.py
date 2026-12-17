# 3.4: «اسأل أفق» للأسئلة الطويلة: طبقة قرار متعلَّمة (ai/askm.json يكتبه tools/ai/askm/train.py) فوق مطابقة 3.3.
import os
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(rel,a[:70],s.count(a));s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
JS=open(os.path.join(T,'patches','patch170.js'),encoding='utf-8').read()
edit('src/ai-horizon.html',[
 ('function pqLoad(){\n  if(ASKQ_RAW||!ASKQ_URL)return Promise.resolve();','function pqLoad(){pmLoad();\n  if(ASKQ_RAW||!ASKQ_URL)return Promise.resolve();'),
 ('const pqReady=ms=>Promise.race([pqLoad(),new Promise(r=>setTimeout(r,ms))]);','const pqReady=ms=>Promise.race([Promise.all([pqLoad(),pmLoad()]),new Promise(r=>setTimeout(r,ms))]);'),
 ('  const T=pqTerms(q),tot=T.reduce((a,t)=>a+t.wt,0);\n  if(!T.length||!tot)return null;','  const T=pqTerms(q),tot=T.reduce((a,t)=>a+t.wt,0);PQ_LAST=[q,T];\n  if(!T.length||!tot)return null;'),
 ('let PQ_RX=new Set();','let PQ_RX=new Set(),PQ_LAST=null;'),
 ('    else if(d.veto)res.pqVeto=1;}catch(_){}\n  return res;\n}','    else if(d.veto)res.pqVeto=1;}catch(_){}\n  try{pmDecide(q,res);}catch(_){}\n  return res;\n}'),
 ('const stripCites = t =>',JS+'const stripCites = t =>'),
])
edit('src/ai-horizon.html',[
 ('    if(kbOff(hits))l4.append(el("b",null,"اختار الجواب. "),',
  '    /* 3.4: حين اختار الجوابَ بنكُ الصيغ أو طبقة القرار، يشرح ذلك بدل قاعدة «نصف وزن كلماتك» */\n'
  '    if(hits[0]&&hits[0].pq&&kbPick(hits)===hits[0])l4.append(el("b",null,"اختار الجواب. "),hits[0].pq.ml'
  '?`سؤالك طويل أو ملتف، فقارنه بآلاف الأسئلة التي تعلّم منها متى يجيب ومتى يعتذر، وقدّر أن «${hits[0].e.t}» تجيبه باحتمال ${Math.round(hits[0].pq.ml*100)}%، فعرض نصها كما هو، دون أن يؤلف شيئًا من عنده.`'
  ':`طابق سؤالك صيغة من آلاف صيغ الأسئلة المحفوظة لمعلومة «${hits[0].e.t}» (التشابه ${Math.round(hits[0].pq.sim0*100)}%)، فعرض نصها كما هو، دون أن يؤلف شيئًا من عنده.`);\n'
  '    else if(kbOff(hits))l4.append(el("b",null,"اختار الجواب. "),'),
])
edit('build_public.py',[
 ("    print('build_public: تنبيه: ai/askq.txt غير موجود، فـ«اسأل أفق» بلا بنك الصيغ')\n",
  "    print('build_public: تنبيه: ai/askq.txt غير موجود، فـ«اسأل أفق» بلا بنك الصيغ')\n"
  "# 3.4: طبقة القرار المتعلَّمة لـ«اسأل أفق» في ai/askm.json (يكتبها tools/ai/askm/train.py)، تُجلب مع بنك الصيغ\n"
  "ASKM_JSON=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'ai','askm.json')\n"
  "AM='const ASKM_URL=\"\";'\n"
  "if os.path.exists(ASKM_JSON) and body.count(AM)==1:\n"
  "    body=body.replace(AM,'const ASKM_URL=\"ai/askm.json?v=%s\";'%hashlib.sha1(open(ASKM_JSON,'rb').read()).hexdigest()[:12])\n"
  "else:\n"
  "    print('build_public: تنبيه: ai/askm.json غير موجود، فـ«اسأل أفق» بمطابقة 3.3 وحدها')\n"),
])
edit('src/ai-horizon.html',[
 ('function kbSuggest(hits){return hits.filter(h=>h.score>=2).slice(0,3);}',
  '/* 3.4: حين يعتذر أفق، تأتي أولًا المعلومة التي رجّحتها طبقة القرار إذا كان احتمالها 50% فأكثر (دون حدّ الجواب)، فهي الصحيحة في أغلب هذه الحالات */\n'
  'function kbSuggest(hits){const s=hits.filter(h=>h.score>=2),m=hits.pm,e=m&&m.pa>=.5&&m.dom>=.5&&!m.blk&&KB_BY_ID[m.id];\n'
  '  if(e){const i=s.findIndex(h=>h.e===e);s.unshift(i<0?{e,score:2}:s.splice(i,1)[0]);}\n'
  '  return s.slice(0,3);}'),
])
edit('src/ai-horizon.html',[
 ('      :"لم يجد معلومة قوية، فاعتذر بدل أن يخمّن.");}\n  ol.append(l1,l2,l3,l4);',
  '      :"لم يجد معلومة قوية، فاعتذر بدل أن يخمّن.");\n'
  '    /* 3.4: إن جاء أول اقتراح من طبقة القرار، يقول ذلك */\n'
  '    const pm=hits.pm,pe=!kbPick(hits)&&!kbOff(hits)&&pm&&pm.pa>=.5&&pm.dom>=.5&&!pm.blk&&KB_BY_ID[pm.id];\n'
  '    if(pe)l4.append(el("small",null,`وقارن سؤالك بآلاف الأسئلة التي تعلّم منها، فقدّر أن «${pe.t}» قد تجيبه باحتمال ${Math.round(pm.pa*100)}%. وهذا أقل من ${Math.round((ASKM?ASKM.tf:.95)*100)}% التي يجيب عندها، فجعلها أول اقتراح ولم يعرضها جوابًا.`));}\n'
  '  ol.append(l1,l2,l3,l4);'),
])
print('patch170 ok')
