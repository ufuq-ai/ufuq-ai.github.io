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
print('patch170 ok')
