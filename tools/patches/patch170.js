/* ===== 3.4 «اسأل أفق» للأسئلة الطويلة: طبقة قرار متعلَّمة فوق 3.3 =====
   ASKM: ملف ai/askm.json (يكتبه tools/ai/askm/train.py)، يُجلب مع بنك الصيغ عند فتح «اسأل أفق». فيه ثلاثة نماذج خطية صغيرة:
   (1) مصنِّف كلمات: من كلمات سؤالك (بعد مطابقتها بكلمات البنك كما في pqTerms) يعطي احتمال كل معلومة؛
   (2) مرتِّب: يرتب أعلى الصيغ وأعلى ثلاث من المصنِّف بخصائص التطابق (التشابه، التغطية، اتفاق البحث القديم، الكلمات التي لم تجدها المعلومة…)؛
   (3) قابِل: يقدّر احتمال أن أولى الترتيب هي الجواب، ومعه «هل السؤال من موضوع الموسوعة أصلًا» (dom).
   القرار محافظ: جواب 3.3 يبقى كما هو، وحين يعتذر 3.3 يجيب أفق بأولى الترتيب إذا كان الاحتمال 0.95 فأكثر والسؤال من الموضوع،
   ولا يغيّر جوابًا لـ3.3 إلا باحتمال 0.85 فأكثر، ولا يبدّل معلومة بمصطلح قاموس، ولا يتجاوز حارس الموضوع (pqBlocked).
   الحدود اختيرت حتى لا يزيد عدد الأجوبة الغلط في أي اختبار (tools/tests/askfull.js). وإن تعذر جلب الملف بقي 3.3 كما هو */
let ASKM=null,ASKM_P=null;const ASKM_URL="";
function pmLoad(){
  if(ASKM||!ASKM_URL)return Promise.resolve();
  return ASKM_P||(ASKM_P=fetch(ASKM_URL).then(r=>{if(!r.ok)throw new Error("askm "+r.status);return r.json();})
    .then(j=>{ASKM=pmPrep(j);}).catch(()=>{ASKM_P=null;}));}
function pmPrep(j){j.ctm=new Map(Object.entries(j.ct));j.domm=new Map(Object.entries(j.dom));return j;}
window.pmSetModel=j=>{ASKM=pmPrep(j);};
const pmSig=z=>1/(1+Math.exp(-z));
function pmEV(P){if(P.ev)return P.ev;const m=new Map();for(const {e,ph,ts} of P.ents){const s=new Set(ts);for(const p of ph)for(const x of p)s.add(x);m.set(e.id,s);}return P.ev=m;}
function pmDecide(q,res){
  const M=ASKM,P=PQ;if(!M||!P||!M.cls)return;
  const T=PQ_LAST&&PQ_LAST[0]===q?PQ_LAST[1]:pqTerms(q),Qw=T.filter(t=>t.wt>0&&t.w[0]!="@"),tot=Qw.reduce((a,t)=>a+t.wt,0)||1;
  /* المصنِّف */
  const d=new Map();for(const t of T){if(t.wt<=0)continue;for(const [x,s] of t.m)if(M.ctm.has(x)){const v=s*t.wt;if(!(d.get(x)>=v))d.set(x,v);}}
  let n=0;d.forEach(v=>{n+=v*v;});n=Math.sqrt(n)||1;
  const z=M.b.map(b=>b/100);d.forEach((v,x)=>{const a=M.ctm.get(x);for(let i=0;i<a.length;i+=2)z[a[i]]+=a[i+1]/10*v/n;});
  const zm=Math.max(...z);let se=0;const ex=z.map(v=>{const e=Math.exp(v-zm);se+=e;return e;});
  const ord=ex.map((_,i)=>i).sort((a,b)=>ex[b]-ex[a]||a-b).slice(0,10);
  const cp=new Map(ord.map(i=>[M.cls[i],ex[i]/se])),cps=[...cp.values()],cmax=cps[0];
  /* «من موضوع الموسوعة؟» */
  let dz=M.db;new Set(Qw.map(t=>t.w)).forEach(w=>{dz+=M.domm.get(w)||0;});const dom=pmSig(dz);
  /* كلمات سؤالك التي لم تجدها المعلومة */
  const EV=pmEV(P),VV=P.idf,has=(t,s)=>{for(const x of t.m.keys())if(s.has(x))return true;return false;};
  let uk=0;for(const t of Qw)if(!has(t,VV))uk+=t.wt;const unk=uk/tot,nq=Qw.length;
  const um=id=>{const v=EV.get(id)||new Set();let s=0,mx=0;for(const t of Qw)if(!has(t,v)){s+=t.wt;if(t.wt>mx)mx=t.wt;}return [s/tot,mx];};
  const got=(kbPick(res)||{e:{id:"none"}}).e.id,o0=kbPick0(res),old=o0?o0.e.id:null,oh=res.slice(0,3).map(h=>h.e.id);
  const c=(res.pq?res.pq.top:[]).map(x=>({id:x.e.id,e:x.e,sim:x.sim,sim0:x.sim0,cq:x.cq,cp:x.cp,tc:x.tc,blk:pqBlocked(q,x.e)}));
  const have=new Set(c.map(x=>x.id));
  for(const k of [...cp.keys()].slice(0,3))if(!have.has(k))c.push({id:k,e:KB_BY_ID[k],sim:0,sim0:0,cq:0,cp:0,tc:0,blk:false,miss:1});
  if(!c.length)return;
  const UM=new Map(c.map(x=>[x.id,um(x.id)])),s0=c.map(x=>x.sim0);
  const f1=(t,i)=>{let oth=0;s0.forEach((v,j)=>{if(j!==i&&v>oth)oth=v;});const p=cp.get(t.id)||0,cpo=cps.length&&Math.abs(cps[0]-p)<1e-12?cps[1]:cps[0],u=UM.get(t.id);
    return [t.sim,t.sim0,t.cq,t.cp,t.tc,Math.min(i,8)/8,t.sim0-oth,old===t.id?1:0,oh.includes(t.id)?1:0,t.blk?1:0,t.id[0]=="G"?1:0,got===t.id?1:0,u[0],u[1]/10,unk,p,Math.log(p+1e-4),p-cpo,t.miss?1:0];};
  const lin=(w,b,f)=>pmSig(f.reduce((a,v,i)=>a+w[i]*v,b));
  const pr=c.map((t,i)=>lin(M.w1,M.b1,f1(t,i))),ri=pr.map((_,i)=>i).sort((a,b)=>pr[b]-pr[a]||a-b);
  const t=c[ri[0]],p=pr[ri[0]],p2=ri.length>1?pr[ri[1]]:0,u=UM.get(t.id);
  const pa=lin(M.w2,M.b2,[p,p-p2,u[0],u[1]/10,unk,Math.min(nq,12)/12,t.sim0,t.cq,t.tc,cmax,cp.get(t.id)||0,t.blk?1:0,got===t.id?1:0,got==="none"?1:0,dom]);
  res.pm={id:t.id,pa,dom,blk:t.blk};
  let pick=null;
  if(got==="none"){if(pa>=M.tf&&dom>=M.dm&&!t.blk)pick=t;}
  else if(t.id!==got&&pa>=M.tk&&dom>=M.dm&&!t.blk&&!(got[0]=="K"&&t.id[0]=="G"))pick=t;
  if(!pick||!pick.e)return;
  let i=res.findIndex(h=>h.e===pick.e),h;
  if(i<0)h={e:pick.e,score:2,rank:0,cov:pick.cq,str:1,wk:0};else h=res.splice(i,1)[0];
  h.pq={...pick,ml:pa};res.unshift(h);delete res.pqVeto;
}
