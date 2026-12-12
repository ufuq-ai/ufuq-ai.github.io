# 2.6 «أفق الذكي» (1 من 3): «مخ أفق الصغير» و«أفق يسولف». خالد، 12 ديسمبر 2026: «سو الثلاث مع بعض و فكرة الصفحه حلوه ضيفها بعد ابي شي حلو»
# (الثلاث: أفق يفهم أكثر، ويسولف، وتجربة «سوّ ذكاءك بنفسك»؛ والصفحة في patch130.py).
#
# 1. «مخ أفق الصغير»: نموذج مفتوح المصدر يفهم معنى السؤال، في جهاز الزائر (لا يُرسل السؤال إلى أي مكان).
#    - النموذج paraphrase-multilingual-MiniLM-L12-v2 (sentence-transformers، Apache 2.0)، صغّرناه في tools/ai/export_mini.py
#      من 118 ميغابايت (أصغر نسخة رسمية) إلى 31: قطع الكلمات العربية وأشهر اللاتينية فقط، وأوزان بثمانية بتات (تشابه 0.9999 مع الأصل).
#    - قارنّا ثلاثة نماذج مفتوحة على ask.js وعلى 51 سؤالًا جديدًا كُتبت قبل القياس (CHECK8 في ask.js):
#      static-similarity-mrl-multilingual-v1 وpotion-multilingual-128M (بلا طبقات، خفيفة) لم تحسّن شيئًا دون أن تجيب عن أسئلة خارج الموسوعة؛
#      وMiniLM حسّن حين لا يعمل وحده بل يؤكد البحث بالكلمات. وخفض حد التغطية وحده (بلا نموذج) يجيب عن 17 إلى 45 سؤالًا خارج الموسوعة.
#    - القاعدة (MINI_RULE، اختيرت على ask.js وحده ثم قيست على الأسئلة الجديدة): إذا اعتذر البحث بالكلمات، يعتمد أفق أعلى معلومة بالكلمات
#      فقط إذا كانت من أقرب ثلاث معلومات بالمعنى، وتشابهها 60% فأكثر، وكلمات السؤال تغطي 20% منها فأكثر.
#      النتيجة: ask.js 227 ← 233 من 252، والأسئلة الجديدة 22 ← 31 من 51، ولا جواب جديد عن سؤال خارج الموسوعة، وجواب خاطئ واحد زائد في كل مجموعة.
#    - لا يُحمَّل إلا بزر «فكّر أعمق» (31 ميغابايت أول مرة)، ثم يُحفظ في المتصفح (ufuq-mini) ويعمل وحده بعدها.
#    - لا يُعرض الزر إن كانت تغطية أعلى معلومة أقل من 20%: القاعدة لن تنجح، فلا فائدة من التحميل (مثل «كيف أسوي كيكة»).
#    - نسخة بايثون مطابقة في tools/ai/mini.py تحسب معاني المعلومات وقت البناء (ai/kb.*). وMINI_URL وMINI_VER (بصمة النموذج) يملؤهما
#      build_public.py، فهما فارغان في نسخة Claude والنسخة الإنجليزية (لا مخ صغير فيهما).
# 2. «أفق يسولف»: ردود قصيرة مكتوبة هنا للسلام والشكر و«من أنت» و«كيف حالك» و«اسمي ...» والوداع والضحك،
#    وأسئلة المتابعة بعد جواب: «طيب والمريخ؟» (السؤال السابق نفسه عن جرم آخر)، و«وكم حجمه؟» (يكمله بموضوع السؤال السابق)،
#    و«زيدني» و«ليش؟» (معلومات قريبة)، و«متأكد؟» (يدلّ على المصدر). يقول أفق كيف فهم السؤال، والجواب دائمًا من الموسوعة.
#    ولا يُجاب سؤال متابعة عن جرم إلا بمعلومة في عنوانها ذلك الجرم. لا يُحفظ شيء من المحادثة بعد إغلاق الصفحة.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)

# ---------- CSS (ألوان «السماء» نفسها، فتعمل في كل ثيمات المساعد) ----------
rep('.msg .schip{min-height:44px;padding:8px 14px}\n',
    '.msg .schip{min-height:44px;padding:8px 14px}\n'
    '.msg .lead{color:var(--sky-muted);font-size:.88rem;margin-bottom:6px}\n'
    '.msg .deep{margin-top:10px;padding:10px 12px;border-radius:12px;border:1px dashed var(--sky-line);background:rgba(255,255,255,.03);font-size:.92rem;line-height:1.8}\n'
    '.msg .deep p{margin:0}\n'
    '.msg .deep small{display:block;color:var(--sky-muted);font-size:.8rem;margin-top:6px;line-height:1.7}\n'
    '.msg .deep .dbtn{margin-top:8px;min-height:44px;padding:8px 18px;border-radius:999px;border:1px solid var(--sky-accent);background:transparent;color:var(--sky-fg);font:inherit;font-weight:600;cursor:pointer}\n'
    '.msg .deep .dbtn:hover{background:rgba(255,255,255,.08)}\n'
    '.msg .deep .dbtn:focus-visible{outline:2px solid var(--sky-accent);outline-offset:2px}\n'
    '.msg .deep progress{display:block;width:100%;height:6px;margin-top:8px;accent-color:var(--sky-accent)}\n'
    '.msg .deep .schip{margin-top:6px}\n')

# ---------- عدّاد «اسأل أفق»: أحداث جديدة بلا نص ----------
rep('const ASK_EV={open:"اسأل أفق: انفتح",answer:"اسأل أفق: جاوب",decline:"اسأل أفق: اعتذر",egg:"اسأل أفق: بيضة المشتري"};',
    'const ASK_EV={open:"اسأل أفق: انفتح",answer:"اسأل أفق: جاوب",decline:"اسأل أفق: اعتذر",egg:"اسأل أفق: بيضة المشتري",'
    'mini:"اسأل أفق: حمّل المخ الصغير",deep:"اسأل أفق: فهم بالتفكير الأعمق",deepno:"اسأل أفق: فكّر أعمق ولم يجد",chat:"اسأل أفق: سوالف"};')
rep('/* عدّاد «اسأل أفق» (GoatCounter في الموسوعة العامة فقط): انفتح، وجاوب، واعتذر. لا يُرسل نص السؤال أبدًا */',
    '/* عدّاد «اسأل أفق» (GoatCounter في الموسوعة العامة فقط): انفتح، وجاوب، واعتذر، و(2.6) حمّل المخ الصغير، وفهم بالتفكير الأعمق أو لم يجد، وسوالف.\n'
    '   لا يُرسل نص السؤال أبدًا */')

# ---------- «كيف فكّر أفق؟»: خطوة التفكير الأعمق ----------
rep('function thinkBlock(bubble,q,hits,mode){','function thinkBlock(bubble,q,hits,mode,deep){')
rep('  else{const pc=hits[0]?Math.round(hits[0].cov*100)+"%":"";\n',
    '  else if(deep&&deep.ok)l4.append(el("b",null,"اختار الجواب. "),(deep.cov<KCOV?`المعلومة الأعلى درجة لا تغطي إلا ${Math.round(deep.cov*100)}% من وزن كلماتك، والمطلوب النصف حتى يكتفي بالكلمات.`'
    ':"درجة المعلومة الأعلى أقل من 2، وهذا تطابق ضعيف لا يكتفي به.")+" فسأل «المخ الصغير» عن معنى سؤالك:");\n'
    '  else{const pc=hits[0]?Math.round(hits[0].cov*100)+"%":"";\n')
rep('  ol.append(l1,l2,l3,l4);\n','  ol.append(l1,l2,l3,l4);if(deep)ol.append(miniThink(deep));\n')

# ---------- answerLocal: سطر تمهيد، وجواب التفكير الأعمق، وزر «فكّر أعمق»، وتذكّر آخر جواب للمتابعة ----------
a=s.index('function answerLocal(bubble,hits,q){'); b=s.index('\n/* بيضة «November 2011»',a)
old=s[a:b]
R=[('function answerLocal(bubble,hits,q){\n  bubble.classList.remove("thinking");bubble.replaceChildren();\n',
    'function answerLocal(bubble,hits,q,deep,lead){\n  bubble.classList.remove("thinking");bubble.replaceChildren();\n  if(lead)bubble.append(el("p","lead",lead));\n'),
   ('const good=hits.filter(h=>h.score>=2),pick=kbPick(hits);','const good=hits.filter(h=>h.score>=2),pick=deep&&deep.ok?hits[0]:kbPick(hits);'),
   ('askCount(pick?"answer":"decline");','if(!deep)askCount(pick?"answer":"decline");'),
   ('  if(!pick){const sg=kbSuggest(hits);\n','  if(!pick){const sg=kbSuggest(hits);CHAT.last={e:null,q,rel:[],subj:CHAT.subj,no:1};\n'),
   ('sg.forEach(({e})=>{const c=el("button","schip",e.t);c.type="button";c.onclick=()=>ask(e.t);more.append(c);});bubble.append(more);}}',
    'sg.forEach(({e})=>{const c=el("button","schip",e.t);c.type="button";c.onclick=()=>ask(e.t);more.append(c);});bubble.append(more);}\n    miniOffer(bubble,q,hits,lead);}'),
   ('    const e=pick.e;\n','    const e=pick.e;\n    if(deep)bubble.append(el("p","lead","🧠 بعد تفكير أعمق في معنى سؤالك، أظن أنك تسأل:"));\n'),
   ('const rel=good.slice(1).filter(h=>h.score>=good[0].score*.5)','const rel=good.filter(h=>h!==pick&&h.score>=pick.score*.5)'),
   ('rel.forEach(({e})=>{const c=el("button","schip",e.t);c.type="button";c.onclick=()=>ask(e.t);more.append(c);});bubble.append(more);}\n  }',
    'rel.forEach(({e})=>{const c=el("button","schip",e.t);c.type="button";c.onclick=()=>ask(e.t);more.append(c);});bubble.append(more);}\n    CHAT.last={e,q,rel:rel.map(h=>h.e),subj:CHAT.subj};\n  }'),
   ('thinkBlock(bubble,q,hits,"local");','thinkBlock(bubble,q,hits,"local",deep);')]
new=old
for o,n in R:
    assert new.count(o)==1,('answerLocal',o[:70])
    new=new.replace(o,n)
s=s[:a]+new+s[b:]

MINI_JS=r'''
/* ===== 2.6 «مخ أفق الصغير» =====
   نموذج صغير مفتوح المصدر يفهم معنى السؤال: paraphrase-multilingual-MiniLM-L12-v2 من sentence-transformers (رخصة Apache 2.0، ai/LICENSE-MiniLM.txt)،
   صغّرناه في tools/ai/export_mini.py (قطع الكلمات العربية وأشهر اللاتينية، وأوزان بثمانية بتات) إلى ai/mini.json وai/mini.bin.
   يحوّل سؤال الزائر في جهازه إلى 384 رقمًا تمثل معناه (لا يُرسل السؤال إلى أي مكان)، ويقارنها بمعاني المعلومات المحسوبة وقت البناء
   (ai/kb.bin بنسخة بايثون مطابقة في tools/ai/mini.py). لا يكتب جوابًا ولا يختار معلومة وحده: إذا اعتذر البحث بالكلمات، يعتمد أفق أعلى
   معلومة بالكلمات فقط إذا كانت أيضًا من أقرب ثلاث بالمعنى، وتشابهها 60% فأكثر، وكلمات السؤال تغطي 20% منها فأكثر (MINI_RULE).
   MINI_URL وMINI_VER (بصمة ai/mini.bin) فارغان هنا، ويملؤهما build_public.py في الموقع العام؛ فلا مخ صغير في نسخة Claude ولا في الإنجليزية. */
/* MINI:BEGIN */
const MINI_URL="",MINI_VER="",MINI_MB=31,MINI_RULE={cov:.2,sim:.6,top:3};
const MINI={st:"off",p:null};
function miniErf(x){const s=x<0?-1:1;x=Math.abs(x);const t=1/(1+.3275911*x);return s*(1-((((1.061405429*t-1.453152027)*t+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-x*x));}
/* ملف من ai/: النموذج (keep) من نسخته المحفوظة في المتصفح أولًا، ومعاني المعلومات من الشبكة أولًا لأنها تتغير مع كل معلومة جديدة.
   عند حفظ نموذج جديد تُحذف النسخ الأقدم (مفتاحها ?v= ببصمة أخرى) */
async function miniGet(name,keep,prog,total){
  let c=null;try{c=await caches.open("ufuq-mini");}catch(_){}
  const url=MINI_URL+name,key=url+"?v="+MINI_VER;
  if(keep&&c){try{const r=await c.match(key);if(r)return await r.arrayBuffer();}catch(_){}}
  let buf;
  try{
    const res=await fetch(url,{cache:"no-cache"});if(!res.ok)throw new Error("http "+res.status);
    if(prog&&total&&res.body&&res.body.getReader){const rd=res.body.getReader(),parts=[];let got=0;
      for(;;){const {done,value}=await rd.read();if(done)break;parts.push(value);got+=value.length;prog(Math.min(1,got/total));}
      const u=new Uint8Array(got);let o=0;for(const p of parts){u.set(p,o);o+=p.length;}buf=u.buffer;}
    else buf=await res.arrayBuffer();
  }catch(e){if(!keep&&c){try{const r=await c.match(key);if(r)return await r.arrayBuffer();}catch(_){}}throw e;}
  if(c){try{await c.put(key,new Response(buf));if(keep)for(const r of await c.keys())if(!r.url.endsWith("?v="+MINI_VER))await c.delete(r);}catch(_){}}
  return buf;
}
function miniLoad(prog){
  if(MINI.p)return MINI.p;
  MINI.st="loading";
  MINI.p=(async()=>{
    const m=JSON.parse(new TextDecoder().decode(await miniGet("mini.json",1)));
    const buf=await miniGet("mini.bin",1,prog,m.bytes),T={};
    if(buf.byteLength!==m.bytes)throw new Error("mini.bin");
    for(const t of m.tensors){const n=t.shape.reduce((a,b)=>a*b,1);T[t.name]=t.dtype==="i8"?new Int8Array(buf,t.offset,n):new Float32Array(buf,t.offset,n);}
    const V=new Map(),S=new Float64Array(m.vocab.length);let mx=1,mn=0;
    m.vocab.forEach(([p,sc],i)=>{V.set(p,i);S[i]=sc;const l=Array.from(p).length;if(l>mx)mx=l;if(sc<mn)mn=sc;});
    const kj=JSON.parse(new TextDecoder().decode(await miniGet("kb.json",0)));
    if(MINI_VER&&kj.model!==MINI_VER)throw new Error("kb.json");
    const kb=await miniGet("kb.bin",0),D=kj.dim,step=D+4,vec=new Map();
    kj.ids.forEach((id,i)=>{const q=new Int8Array(kb,i*step,D),sc=new DataView(kb,i*step+D,4).getFloat32(0,true),v=new Float32Array(D);for(let k=0;k<D;k++)v[k]=q[k]*sc;vec.set(id,v);});
    Object.assign(MINI,{m,T,V,S,unk:mn-10,maxlen:mx,vec,st:"ready"});
  })().catch(e=>{MINI.st="off";MINI.p=null;throw e;});
  return MINI.p;
}
/* قطع الكلمات بطريقة Unigram (مثل sentencepiece): لكل كلمة أفضل تقطيع بمجموع درجات القطع، كما في mini.py حرفًا بحرف */
function miniPieces(text){
  const M=MINI,out=[];
  const t=String(text).replace(/[​-⁤﻿]/g,"").normalize("NFKC");
  for(const w of t.split(/[\s\x1c-\x1f\x85]+/)){if(!w)continue;
    const cs=Array.from("▁"+w),n=cs.length,bs=new Float64Array(n+1).fill(-1e18),bi=new Int32Array(n+1),bp=new Int32Array(n+1);bs[0]=0;
    for(let i=0;i<n;i++){if(bs[i]<=-1e17)continue;let hit=false,sub="";
      for(let j=i+1;j<=Math.min(n,i+M.maxlen);j++){sub+=cs[j-1];const id=M.V.get(sub);
        if(id!==undefined){const sc=bs[i]+M.S[id];if(j-i===1)hit=true;if(sc>bs[j]){bs[j]=sc;bi[j]=i;bp[j]=id;}}}
      if(!hit){const sc=bs[i]+M.unk;if(sc>bs[i+1]){bs[i+1]=sc;bi[i+1]=i;bp[i+1]=3;}}}
    const seg=[];for(let j=n;j>0;j=bi[j])seg.push(bp[j]);seg.reverse();
    for(const id of seg){if(id===3&&out.length&&out[out.length-1]===3)continue;out.push(id);}
  }
  return out;
}
function miniLin(x,n,inD,name,outD){
  const T=MINI.T,q=T[name+".q"],s=T[name+".s"],b=T[name+".bias"],y=new Float32Array(n*outD);
  for(let r=0;r<n;r++){const xo=r*inD,yo=r*outD;
    for(let j=0;j<outD;j++){let acc=0;const wo=j*inD;for(let k=0;k<inD;k++)acc+=x[xo+k]*q[wo+k];y[yo+j]=acc*s[j]+b[j];}}
  return y;
}
function miniLN(x,n,D,name){
  const g=MINI.T[name+".g"],b=MINI.T[name+".b"],e=MINI.m.eps;
  for(let r=0;r<n;r++){const o=r*D;let mu=0;for(let k=0;k<D;k++)mu+=x[o+k];mu/=D;let v=0;for(let k=0;k<D;k++){const d=x[o+k]-mu;v+=d*d;}
    const inv=1/Math.sqrt(v/D+e);for(let k=0;k<D;k++)x[o+k]=(x[o+k]-mu)*inv*g[k]+b[k];}
}
/* معنى نص: 12 طبقة انتباه، ثم متوسط الكلمات، ثم طول 1. tick بعد كل طبقة (لتحديث الشاشة) */
async function miniEmbed(text,tick){
  const M=MINI,m=M.m,T=M.T,D=m.dim,H=m.heads,dh=D/H,F=m.ffn;
  const ids=[0,...miniPieces(text).slice(0,m.maxlen-2),2],n=ids.length;
  let x=new Float32Array(n*D);const wq=T["emb.word.q"],ws=T["emb.word.s"],pe=T["emb.pos"],te=T["emb.type"];
  for(let r=0;r<n;r++){const id=ids[r];for(let k=0;k<D;k++)x[r*D+k]=wq[id*D+k]*ws[id]+pe[r*D+k]+te[k];}
  miniLN(x,n,D,"emb.ln");
  const sc=new Float64Array(n),inv=1/Math.sqrt(dh);
  for(let l=0;l<m.layers;l++){const a="l"+l+".";
    const q=miniLin(x,n,D,a+"q",D),k=miniLin(x,n,D,a+"k",D),v=miniLin(x,n,D,a+"v",D),c=new Float32Array(n*D);
    for(let h=0;h<H;h++){const ho=h*dh;
      for(let i=0;i<n;i++){let mx=-Infinity;
        for(let j=0;j<n;j++){let t=0;for(let d=0;d<dh;d++)t+=q[i*D+ho+d]*k[j*D+ho+d];t*=inv;sc[j]=t;if(t>mx)mx=t;}
        let z=0;for(let j=0;j<n;j++){sc[j]=Math.exp(sc[j]-mx);z+=sc[j];}
        for(let d=0;d<dh;d++){let acc=0;for(let j=0;j<n;j++)acc+=sc[j]*v[j*D+ho+d];c[i*D+ho+d]=acc/z;}}}
    const o=miniLin(c,n,D,a+"o",D);for(let i=0;i<n*D;i++)o[i]+=x[i];miniLN(o,n,D,a+"ln1");x=o;
    const f=miniLin(x,n,D,a+"i",F);for(let i=0;i<f.length;i++){const u=f[i];f[i]=.5*u*(1+miniErf(u/Math.SQRT2));}
    const y=miniLin(f,n,F,a+"f",D);for(let i=0;i<n*D;i++)y[i]+=x[i];miniLN(y,n,D,a+"ln2");x=y;
    if(tick)await tick(l);
  }
  const e=new Float32Array(D);for(let r=0;r<n;r++)for(let k=0;k<D;k++)e[k]+=x[r*D+k];
  let nn=0;for(let k=0;k<D;k++){e[k]/=n;nn+=e[k]*e[k];}nn=Math.sqrt(nn)||1;for(let k=0;k<D;k++)e[k]/=nn;
  return e;
}
/* القاعدة: أعلى معلومة بالكلمات تُعتمد إن كانت من أقرب ثلاث بالمعنى، وتشابهها 60% فأكثر، وتغطيتها 20% فأكثر */
async function miniDecide(q,hits,tick){
  const e=await miniEmbed(String(q).replace(GLOSS_TAIL,""),tick),all=[];
  for(const [id,v] of MINI.vec){let t=0;for(let k=0;k<e.length;k++)t+=e[k]*v[k];all.push([t,id]);}
  all.sort((a,b)=>b[0]-a[0]);
  const h=hits[0],top=all.slice(0,MINI_RULE.top).map(x=>x[1]),sim=h?((all.find(x=>x[1]===h.e.id)||[0])[0]):0,cov=h?h.cov||0:0;
  return {ok:!!h&&cov>=MINI_RULE.cov&&sim>=MINI_RULE.sim&&top.includes(h.e.id),h,sim,cov,near:all.slice(0,3)};
}
function miniSaved(){try{return caches.open("ufuq-mini").then(c=>c.match(MINI_URL+"mini.bin?v="+MINI_VER)).then(r=>!!r).catch(()=>false);}catch(_){return Promise.resolve(false);}}
/* MINI:END */
function miniThink(r){
  const li=el("li"),pc=x=>Math.round(x*100)+"%";
  li.append(el("b",null,"فكّر أعمق. "),"حوّل «المخ الصغير» سؤالك إلى 384 رقمًا تمثل معناه، وقارنها بمعاني كل المعلومات. الأقرب إلى سؤالك في المعنى (ودرجة التشابه من 100):");
  const tk=el("div","tk");r.near.forEach(([t,id])=>{const e=KB_BY_ID[id];if(e)tk.append(el("span",null,e.t+" · "+pc(t)));});li.append(tk);
  li.append(el("small",null,r.ok?`وأعلى معلومة بالكلمات («${r.h.e.t}») من الثلاث الأقرب في المعنى، وتشابهها ${pc(r.sim)}، وكلماتك تغطي ${pc(r.cov)} منها. فاتفقت الطريقتان، فعرضها كما هي دون أن يؤلف شيئًا.`
    :r.h?`أما أعلى معلومة بالكلمات («${r.h.e.t}») فتشابهها ${pc(r.sim)}${r.near.some(([,id])=>id===r.h.e.id)?"":"، وليست من الثلاث الأقرب"}. ولا يجيب إلا إذا اتفقت الطريقتان: من الثلاث الأقرب في المعنى، وتشابه 60% فأكثر، وتغطية 20% فأكثر. فبقي على اعتذاره.`
    :"ولم يجد بالكلمات معلومة يتأكد منها، فبقي على اعتذاره."));
  return li;
}
/* زر «فكّر أعمق» تحت الاعتذار، أو يفكّر وحده إن كان المخ محمّلًا أو محفوظًا في المتصفح */
function miniOffer(bubble,q,hits,lead){
  const h=hits[0];
  if(!MINI_URL||!h||!((h.cov||0)>=MINI_RULE.cov)||typeof fetch!=="function")return;
  const box=el("div","deep"),turn=CHAT.turn;bubble.append(box);
  const run=async()=>{
    box.replaceChildren(el("p",null,"🧠 أفق يفكّر أعمق في معنى سؤالك…"));
    const st=el("small",null,MINI.st==="ready"?"":"يجهّز المخ الصغير…");box.append(st);let bar=null;
    try{
      await miniLoad(f=>{if(!bar){bar=el("progress");bar.max=1;box.append(bar);}bar.value=f;st.textContent="يحمّل المخ الصغير: "+Math.round(f*100)+"%";});
      if(bar)bar.remove();
      const r=await miniDecide(q,hits,l=>{st.textContent="يقرأ سؤالك في طبقات المخ: "+(l+1)+" من "+MINI.m.layers;return new Promise(res=>setTimeout(res,0));});
      if(r.ok){askCount("deep");const nt=bubble.querySelector(":scope > .note"),keep=CHAT.last;answerLocal(bubble,hits,q,r,lead);if(nt)bubble.append(nt);if(CHAT.turn!==turn)CHAT.last=keep;}
      else{askCount("deepno");
        box.replaceChildren(el("p",null,"🧠 فكّرت أعمق، وما زلت غير متأكد أن عندي جواب سؤالك."));
        const n=r.near[0]&&KB_BY_ID[r.near[0][1]];
        if(n){box.append(el("small",null,"أقرب معلومة إلى سؤالك في المعنى:"));const c=el("button","schip",n.t);c.type="button";c.onclick=()=>ask(n.t);box.append(c);}
        const ol=bubble.querySelector("details.think ol");if(ol)ol.append(miniThink(r));}
    }catch(_){
      box.replaceChildren(el("p",null,"لم أستطع تحميل المخ الصغير الآن. تأكد من اتصالك بالإنترنت وجرّب مرة أخرى."));
      const b=el("button","dbtn","جرّب مرة أخرى");b.type="button";b.onclick=run;box.append(b);
    }
    if(CHAT.turn===turn)log.scrollTop=log.scrollHeight;
  };
  if(MINI.st!=="off"){run();return;}
  miniSaved().then(saved=>{
    if(saved){run();return;}
    box.append(el("p",null,"هل تريد أن يفكّر «مخي الصغير» في معنى سؤالك بعمق أكبر؟"));
    const b=el("button","dbtn","🧠 فكّر أعمق");b.type="button";b.onclick=()=>{askCount("mini");run();};
    box.append(b,el("small",null,"أول مرة يحمّل "+MINI_MB+" ميغابايت، وبعدها يعمل في جهازك دون تحميل. وسؤالك لا يخرج من جهازك."));
    if(CHAT.turn===turn)log.scrollTop=log.scrollHeight;
  });
}

/* ===== 2.6 «أفق يسولف» =====
   ردود قصيرة مكتوبة هنا بأيدينا للسلام والشكر و«من أنت» و«كيف حالك» و«اسمي ...» والوداع والضحك (chatSmall)،
   وأسئلة المتابعة بعد جواب (chatFollow): «طيب والمريخ؟» السؤال السابق نفسه عن جرم آخر، و«وكم حجمه؟» يكمله بموضوع السؤال السابق،
   و«زيدني» و«ليش؟» معلومات قريبة، و«متأكد؟» يدلّ على المصدر. يقول أفق كيف فهم السؤال، والجواب دائمًا من الموسوعة. الاسم وآخر جواب في الذاكرة فقط،
   فلا يُحفظ شيء من المحادثة بعد إغلاق الصفحة. */
const CHAT={name:"",last:null,turn:0,subj:null};
function chatN(s){return knorm(s).replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\u{FE0F}\u{200D}]/gu," ").replace(/[؟?!.,،؛:"'«»()\-…]+/g," ").replace(/\s+/g," ").trim();}
function chatPicks(n){const pool=KB.filter(e=>e.c!=="glossary"&&e.t.length<=40),out=[];
  while(out.length<n&&out.length<pool.length){const t=pool[Math.floor(Math.random()*pool.length)].t;if(!out.includes(t))out.push(t);}return out;}
const CH_HI=/^(?:(?:ال)?سلام عليكم(?: ورحمه الله(?: وبركاته)?)?|السلام|سلام|هلا والله|هلا|اهلين|اهلا|مرحبا|مراحب|هاي|هلو|يا هلا|صباح الخير|مساء الخير|مسا الخير|صباح النور|مساء النور|hi|hello|hey)(?: (?:بك|فيك|بكم|فيكم|وغلا|والله|وسهلا|ومرحبا))?(?: يا افق| افق)?(?= |$)/;
const CH_LAUGH="😄 يسعدني أنك مستمتع! وإن أردت أن تضحك أكثر، شغّل «وضع المزح» من الإعدادات.";
/* بقية الكلام بعد التحية، من نص الزائر نفسه (لا من النص الموحّد، حتى يقرأه «المخ الصغير» كما كُتب) */
function chatRest(q,head){const ws=q.split(/\s+/);for(let i=1;i<=ws.length;i++)if(chatN(ws.slice(0,i).join(" "))===head)return ws.slice(i).join(" ").replace(/^[\s،,.!؟?:؛\-…]+/,"").trim();return null;}
function chatSmall(q){
  const raw=String(q).trim(),n=chatN(raw),nm=CHAT.name?" يا "+CHAT.name:"";
  if(!n)return /^[\u{1F602}\u{1F923}\u{1F606}\u{1F604}\u{1F601}\u{1F605}\u{FE0F}\s]+$/u.test(raw)?{reply:CH_LAUGH}:null;
  let m=n.match(CH_HI);
  if(m){let head=m[0],tail=n.slice(head.length).trim(),m2;
    while(tail&&(m2=tail.match(CH_HI))){head+=" "+m2[0];tail=tail.slice(m2[0].length).trim();}
    const hi=(/سلام/.test(head)?"وعليكم السلام":"أهلًا وسهلًا")+nm+"! 👋",rest=tail?(chatRest(raw,head)??tail):"";
    if(rest){const r2=chatSmall(rest);if(r2&&r2.reply)return {reply:hi+" "+r2.reply,chips:r2.chips};return {lead:hi,rest};}
    return {reply:hi+" أنا أفق، مساعد هذه الموسوعة. اسألني عن النجوم والكواكب والفضاء، مثل:",chips:chatPicks(3)};}
  if(/^(?:شكرا(?: لك| جزيلا| كثير)?|مشكور|مشكوره|مشكورين|تسلم|تسلمين|تسلم يدك|تسلم يمينك|يعطيك العافيه|الله يعطيك العافيه|جزاك الله خير|جزاك الله خيرا|thanks|thank you|thx|ثانكس|كفو|كفو والله)(?: يا افق)?$/.test(n)){
    const rel=CHAT.last&&CHAT.last.rel.length?CHAT.last.rel.map(e=>e.t):null;
    return {reply:"العفو"+nm+"! 🌟 "+(rel?"وهذه أسئلة قريبة من سؤالك الأخير:":"هل عندك سؤال آخر؟ مثل:"),chips:rel||chatPicks(2)};}
  if(/^(?:(?:انت|انتا|انتي) (?:مين|من|وش|ايش|منو|شنو)|(?:مين|من|وش|ايش|شنو|منو|ما) (?:انت|انتا|انتي|اسمك|هو اسمك)|عرف(?:نا|ني)? (?:بنفسك|عن نفسك)|(?:وش|ايش|شنو|ماذا) (?:تقدر|تستطيع|تعرف) (?:تسوي|ان تفعل|تفعل)|(?:هل )?(?:انت|انتا|انتي) (?:ذكاء اصطناعي|روبوت|بوت|انسان|حقيقي)|كيف (?:تشتغل|تعمل) يا افق)(?: يا افق)?$/.test(n)){
    const k=KB_BY_ID.K187;
    return {reply:"أنا «أفق»، مساعد هذه الموسوعة. أجيب من "+arN(KN,W_INFO)+" موثقة و"+arN(KB.length-KN,["مصطلح واحد","مصطلحين","مصطلحات","مصطلحًا"])+"، ولكل معلومة مصدر تفتحه بنفسك، ولا أؤلف جوابًا من عندي."
      +(MINI_URL?" وإذا لم أفهم سؤالك من كلماته، يفكّر «مخي الصغير» في معناه.":"")+" وتحت كل جواب تجد «كيف فكّر أفق؟».",chips:k?[k.t]:[]};}
  if(/^(?:كيف الحال|كيف حالك|كيفك|كيف انت|شلونك|شخبارك|وش اخبارك|اخبارك|عساك طيب|عساك بخير|how are you)(?: يا افق)?$/.test(n))
    return {reply:"بخير، والسماء صافية عندي 😄 وأنت"+nm+"؟ اسألني عن أي شيء في الفضاء، مثل:",chips:chatPicks(2)};
  m=n.match(/^(?:انا )?اسمي ([\p{L}]{2,15})$/u);
  if(m){CHAT.name=raw.split(/\s+/).pop().replace(/[^\p{L}]/gu,"").slice(0,15)||m[1];
    return {reply:"تشرّفنا بمعرفتك يا "+CHAT.name+"! 👋 ماذا تحب أن تعرف عن الفضاء؟",chips:chatPicks(2)};}
  if(/^(?:مع السلامه|باي|باي باي|bye|في امان الله|فمان الله|تصبح علي خير|تصبحون علي خير|نشوفك|اشوفك|يلا باي)(?: يا افق)?$/.test(n))
    return {reply:"في أمان الله"+nm+"! 🌙 ارجع إليّ متى خطر ببالك سؤال عن السماء."};
  if(/^(?:ه{3,}|(?:ها){2,}|خ{3,}|ض{3,}|lol)$/.test(n))return {reply:CH_LAUGH};
  return null;
}
const CH_ENT=["الشمس","القمر","الأرض","عطارد","الزهرة","المريخ","المشتري","زحل","أورانوس","نبتون","بلوتو"];
/* صور كتابة الجرم: هو نفسه، وبـ و/ب/ف/ك/ل قبله. المعرّف بـ«ال» لا يُقبل بلا «ال» («قمر» و«زهرة» و«مشتري» كلمات عامة) */
const chatForms=k=>k.startsWith("ال")?[k,"و"+k,"ب"+k,"ف"+k,"ك"+k,"ل"+k.slice(1),"ول"+k.slice(1),"وب"+k]:[k,"و"+k,"ب"+k,"ف"+k,"ك"+k,"ل"+k,"ول"+k,"وب"+k];
function chatEntOf(w){for(const e of CH_ENT){const f=chatForms(knorm(e)).indexOf(w);if(f>=0)return {e,f};}return null;}
function chatEntIn(t){const ws=String(t).trim().split(/\s+/);for(let i=0;i<ws.length;i++){const x=chatEntOf(chatN(ws[i]));if(x)return {e:x.e,f:x.f,i,ws};}return null;}
/* عنوان المعلومة يذكر الجرم؟ («المريخ» أو «للمريخ»؛ و«قمرًا» لا تعني «القمر») */
function chatHas(t,ent){const k=knorm(t),e=knorm(ent);return e.startsWith("ال")?k.includes(e)||k.includes("ل"+e.slice(1)):k.includes(e);}
/* كلمات موضوع السؤال بلا «ال» وأخواتها: «الثقب الأسود» ← ثقب، اسود */
function chatWords(s){return String(s).split(/\s+/).map(w=>knorm(w).replace(/^(?:وال|بال|فال|كال|لل|ال)/,"")).filter(w=>w.length>=3);}
/* المعلومة عن موضوع السؤال؟ الجرم في عنوانها، أو كلمة من الموضوع في عنوانها وكلماتها المفتاحية */
function chatAbout(e,sj){if(!sj)return true;if(sj.ent)return chatHas(e.t,sj.ent);const t=knorm(e.t+" "+e.k);return chatWords(sj.s).some(w=>t.includes(w));}
/* موضوع السؤال: الجرم إن ذُكر، وإلا آخر ثلاث كلمات فيه ليست عامة ولا فيها ضمير */
function chatSubj(q){const f=chatEntIn(q);if(f)return {ent:f.e,s:f.e};
  const ws=String(q).replace(/[؟?!.,،؛:«»"()]+/g," ").trim().split(/\s+/).filter(w=>{const k=knorm(w);return k.length>2&&!KSTOP.has(k)&&!chatPron(w);});
  return ws.length?{ent:"",s:ws.slice(-3).join(" ")}:null;}
const CH_MORE=/^(?:و ?)?(?:زيدني|زدني|زودني|المزيد|كمل|اكمل|اكثر|وبعدين|بعدين|وش بعد|ايش بعد|شي ثاني|معلومه ثانيه|غيره|اعطني غيره|طيب وبعدين)$/;
const CH_WHY=/^(?:و ?)?(?:ليش|ليه|لماذا|كيف|كيف يعني|يعني|وش يعني|يعني ايش|يعني كيف|مثل ايش|مثل وش|اشرح|اشرح اكثر|وضح|وضح اكثر|فصل|ما فهمت|مافهمت)$/;
const CH_SURE=/^(?:متاكد|متاكده|اكيد|صدق|بجد|حقا|فعلا|صحيح)$/;
/* كلمة فيها ضمير متصل («حجمه»، «كتلتها»، «اكتشفوه»): لا تنتهي بـ«ة» ولا تبدأ بـ«ال»، وليست كلمة عامة («فيه»)، وتنتهي بـ ه/ها/هم/هن،
   وما قبل الضمير كلمة في الموسوعة («حجم»، «كتله»، «اكتشف») ولا ينتهي بياء («فضائيه» هي «فضائية») */
function chatPron(w){const r=String(w);if(/ة$/.test(r))return false;const k=knorm(r);if(k.length<3||KSTOP.has(k)||/^(?:[وبفك]?ال|لل)/.test(k))return false;
  const m=k.match(/^(.{2,}?)(?:ها|هم|هن|ه)$/);if(!m)return false;const b=m[1];if(b.endsWith("ي"))return false;
  return KB_VOCAB.has(b)||(b.endsWith("ت")&&KB_VOCAB.has(b.slice(0,-1)+"ه"))||(b.endsWith("و")&&(KB_VOCAB.has(b+"ا")||KB_VOCAB.has(b.slice(0,-1))));}
function chatFollow(q){
  const L=CHAT.last;if(!L)return null;
  const n=chatN(q),ws=n.split(" ").filter(Boolean);if(!ws.length||ws.length>5)return null;
  if(CH_MORE.test(n))return {more:1};
  if(CH_WHY.test(n))return {why:1};
  if(CH_SURE.test(n))return {sure:1};
  const rest=ws.filter(w=>!/^(?:طيب|طب|اوك|اوكي|زين|وطيب|عن|وعن|بالنسبه|يا|افق|و|وماذا|وش|ايش|وايش|ووش)$/.test(w));
  if(rest.length===1){const ne=chatEntOf(rest[0]);
    if(ne){const f=chatEntIn(L.q)||(L.e&&chatEntIn(L.e.t));
      if(f&&f.e!==ne.e){const w=f.ws.slice();w[f.i]=chatForms(ne.e)[f.f];return {q:w.join(" "),subj:{ent:ne.e,s:ne.e},lead:"فهمت أنك تسأل السؤال نفسه عن "+ne.e+":"};}
      return null;}}
  const raw=String(q).replace(/[؟?!.,،؛:]+/g," ").trim().split(/\s+/).filter(Boolean),sj=L.subj;
  if(sj&&raw.length<=4&&!raw.some(w=>chatEntOf(chatN(w)))&&((raw.length<=2&&/^و(?:كم|متي|ليش|ليه|كيف|وش|ايش|وين|اين|هل|مين|من|ماذا|لماذا)$/.test(knorm(raw[0])))||raw.some(chatPron)))
    return {q:raw.join(" ")+" "+sj.s,subj:sj,lead:"فهمت أنك تكمل سؤالك عن "+(sj.ent||"«"+sj.s+"»")+":"};
  return null;
}
function chatChips(bubble,list){if(!list||!list.length)return;const more=el("div","schips");more.style.marginTop="8px";
  list.forEach(t=>{const c=el("button","schip",t);c.type="button";c.onclick=()=>ask(t);more.append(c);});bubble.append(more);}
/* دور «اسأل أفق» في الموسوعة المحفوظة: سوالف، ثم متابعة، ثم البحث كالعادة.
   سؤال المتابعة لا يُجاب إلا بمعلومة عن موضوعه (الجرم في عنوانها، أو كلمة من الموضوع): البحث بالكلمات قد يجد لـ«كم حجم المريخ»
   معلومة عن حجم شيء آخر، فيقول أفق إنه لم يجد، ويقترح معلومات عن الموضوع نفسه. وإن رجع البحث إلى معلومة الجواب السابق نفسها،
   قال إن جوابه السابق فيه كل ما عنده. وآخر دور (CHAT.last) يُحفظ حتى لو اعتذر أفق، فيعرف أن «متأكد؟» بعد اعتذار عن الاعتذار */
function localTurn(bubble,q){
  CHAT.turn++;
  const say=(lead,text,chips,ev)=>{bubble.classList.remove("thinking");bubble.replaceChildren();if(lead)bubble.append(el("p","lead",lead));bubble.append(el("p",null,text));chatChips(bubble,chips);askCount(ev||"chat");};
  const sm=chatSmall(q);
  if(sm&&sm.reply){say("",sm.reply,sm.chips);return;}
  const lead=sm&&sm.lead||"",qq=sm&&sm.rest||q,f=chatFollow(qq),L=CHAT.last;
  const prev=()=>{const has=L.rel.length>0;return {lt:"«"+L.e.t.replace(/[؟?]+$/,"")+"»",has,chips:has?L.rel.map(e=>e.t):chatPicks(3)};};
  const all=({lt,has})=>"جوابي السابق فيه كل ما في الموسوعة الآن عن "+lt+(L.e.url?"، وتجد تفاصيل أكثر في مصدره":"")+". "+(has?"وهذه معلومات قريبة قد تفيدك:":"وجرّب سؤالًا آخر، مثل:");
  if(f&&!f.q){
    if(!L.e){say(lead,f.sure?"بحثت في كل معلومات الموسوعة، ولم أجد فيها جواب سؤالك السابق بعد. وأفضّل أن أقول «لا أعرف» على أن أخمّن.":"لم أجد جواب سؤالك السابق في الموسوعة بعد. اسألني عن شيء آخر، مثل:",f.sure?[]:chatPicks(3));return;}
    const P=prev();
    if(f.more)say(lead,P.has?"هذه معلومات أخرى قريبة من "+P.lt+":":"لا أعرف عن "+P.lt+" أكثر مما في جوابي السابق. اسألني عن شيء آخر، مثل:",P.chips);
    else if(f.why)say(lead,all(P),P.chips);
    else say(lead,"هذا نص "+(L.e.c==="glossary"?"القاموس":"الموسوعة")+" كما هو"+(L.e.src?"، ومصدره («"+L.e.src+"») مذكور تحت الجواب، فافتحه وتأكد بنفسك.":"."),[]);
    return;}
  if(f){const h2=searchKB(f.q),pk=kbPick(h2),ld=(lead?lead+" ":"")+f.lead;CHAT.subj=f.subj;
    if(pk&&L.e&&pk.e===L.e){const P=prev();say(ld,all(P),P.chips);return;}
    if(pk&&!chatAbout(pk.e,f.subj)){const ab=h2.filter(h=>chatAbout(h.e,f.subj)).slice(0,3).map(h=>h.e.t);CHAT.last={e:null,q:f.q,rel:[],subj:f.subj,no:1};
      say(ld,"لم أجد في الموسوعة جوابًا عن هذا بعد."+(ab.length?" وهذه معلومات عن "+(f.subj.ent||"«"+f.subj.s+"»")+":":" جرّب سؤالًا آخر، مثل:"),ab.length?ab:chatPicks(2),"decline");return;}
    answerLocal(bubble,h2,f.q,null,ld);return;}
  CHAT.subj=chatSubj(qq.replace(GLOSS_TAIL,""));
  answerLocal(bubble,searchKB(qq.replace(GLOSS_TAIL,"")),qq,null,lead);
}
'''
rep('\n/* بيضة «November 2011»: ترند قصة خيالية عن طاقم اختفى عند المشتري.',
    MINI_JS+'/* بيضة «November 2011»: ترند قصة خيالية عن طاقم اختفى عند المشتري.')

# ---------- ask(): الدور المحلي يمر بالسوالف والمتابعة، والبحث بعد ظهور فقاعة «يبحث» ----------
rep('  const hits=searchKB(q.replace(GLOSS_TAIL,""));\n  const bubble=addMsg("bot thinking");bubble.textContent="يبحث في الموسوعة";\n  setBusy(true);\n'
    '  const sample=aiOff?null:await samplePromise;\n'
    '  if(!sample){setAIOff();answerLocal(bubble,hits,q);setBusy(false);refocus();log.scrollTop=log.scrollHeight;return;}\n',
    '  const bubble=addMsg("bot thinking");bubble.textContent="يبحث في الموسوعة";\n  setBusy(true);\n'
    '  const sample=aiOff?null:await samplePromise;\n'
    '  if(!sample){setAIOff();localTurn(bubble,q);setBusy(false);refocus();log.scrollTop=log.scrollHeight;return;}\n'
    '  const hits=searchKB(q.replace(GLOSS_TAIL,""));\n')
rep('    if(UNAVAILABLE.has(code)&&!(e&&e.text)){setAIOff();answerLocal(bubble,hits,q);}',
    '    if(UNAVAILABLE.has(code)&&!(e&&e.text)){setAIOff();localTurn(bubble,q);}')

# ---------- الخصوصية ----------
rep('كم صوتًا نال كل خيار في استطلاع «تحديث أفق الجاي»، دون أن نحفظ نص أي سؤال.',
    'كم صوتًا نال كل خيار في استطلاع «تحديث أفق الجاي»، دون أن نحفظ نص أي سؤال. و«مخ أفق الصغير» في «اسأل أفق» يفهم سؤالك داخل جهازك، '
    'فلا يُرسل سؤالك إلى أي مكان، ونعدّ فقط كم مرة حُمّل وكم مرة وجد جوابًا، وكم مرة ردّ أفق على تحية أو شكر، دون نص الكلام.')

open(P,'w',encoding='utf-8').write(s)
print('patch129 ok')
