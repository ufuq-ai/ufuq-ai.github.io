/* ===== «اسأل أفق» يفهم (5): المخ الصغير جدًا ===== */
const AQ={ok:0};
const AQ_MAP={"أ":"ا","إ":"ا","آ":"ا","ٱ":"ا","ى":"ي","ة":"ه","ؤ":"و","ئ":"ي","گ":"ك","ک":"ك","ی":"ي","ڤ":"ف","پ":"ب","چ":"ج","ژ":"ز"};
function aqN(s){
  return String(s).replace(/\u064bا/g,"").replace(/[\u200b-\u200f\u2060-\u2064\ufeff\u064b-\u065f\u0670\u0640]/g,"").toLowerCase()
    .replace(/[أإآٱىةؤئگکیڤپچژ]/g,c=>AQ_MAP[c]).replace(/[٠-٩]/g,d=>d.charCodeAt(0)-1632).replace(/[۰-۹]/g,d=>d.charCodeAt(0)-1776)
    .replace(/[^\u0621-\u064aa-z0-9.²=]+/g," ").replace(/(^|\D)\./g,"$1 ").replace(/\.(?!\d)/g," ")
    .replace(/([\u0621-\u064aa-z])\1{2,}/g,"$1").replace(/\s+/g," ").trim();}
const AQ_QT=new Map();
[["متي امتي ايمتي موعد تاريخ","متي"],["كم بكم قد","كم"],["وين اين فين منين","وين"],["مين منو","مين"],["ليش ليه لماذا لش وشوله علاش سبب لويش لم","ليش"],["كيف شلون وشلون كيفيه ازاي طريقه","كيف"],["هل","هل"],["لو اذا","لو"],["فرق يفرق افرق الفرق اختلاف يختلف","فرق"],["اول","اول"],["اكبر اضخم","اكبر"],["اصغر","اصغر"],["ابعد","ابعد"],["اقرب","اقرب"],["احر اسخن","احر"],["ابرد","ابرد"]]
  .forEach(([w,k])=>w.split(" ").forEach(x=>AQ_QT.set(x,"@"+k)));
const aqTypes=W=>{const q=[];for(const w of W){const x=AQ_QT.get(w)||(w[0]==="و"&&AQ_QT.get(w.slice(1)));if(x&&!q.includes(x))q.push(x);}return q;};
function aqGrams(s){const out=[],W=s.split(" ");
  for(const w of W){const t="<"+w+">";out.push("#"+w);for(let n=2;n<5;n++)for(let i=0;i<=t.length-n;i++){const g=t.slice(i,i+n);if(g!==t)out.push(g);}}
  for(let i=1;i<W.length;i++)out.push("~"+W[i-1]+" "+W[i]);
  let q=aqTypes(W);if(!q.length)q=["@-"];out.push(...q,...q);for(const a of q)for(const b of q)if(a<b)out.push(a+b);
  return out;}
/* المخ شبكة واحدة أو أكثر (j.nets): كل واحدة تقرأ السؤال وحدها، ثم يؤخذ متوسط احتمالاتهما. فإن اختلفتا ضعف الاحتمال، فيسأل أفق بدل أن يخمّن */
function aqLoad(j,buf){const N=j.nets||[j];let o=0;AQ.NN=N.map(n=>{const b=j.nets?buf.slice(o,o+=n.len):buf;aqLoad1(Object.assign({ids:j.ids},n),b);return {T:AQ.T,d:AQ.d,sc:AQ.sc,V:AQ.V};});const L=AQ.NN[AQ.NN.length-1];Object.assign(AQ,L);}
function aqLoad1(j,buf){const T={};for(const [n,k,sh,o] of j.t){if(k==="f")T[n]=new Float32Array(buf,o,sh.reduce((a,b)=>a*b,1));else T[n]={s:new Float32Array(buf,o,sh[0]),q:new Int8Array(buf,o+4*sh[0],sh[0]*sh[1]),r:sh[0],c:sh[1]};}
  AQ.T=T;AQ.d=j.dim;AQ.sc=j.sc;AQ.ids=j.ids;AQ.V=new Map(j.v.map((g,i)=>[g,i]));AQ.ok=1;}
const aqGelu=x=>{const z=Math.abs(x)/Math.SQRT2,t=1/(1+.3275911*z),e=1-((((1.061405429*t-1.453152027)*t+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-z*z);return .5*x*(1+(x<0?-e:e));};
function aqMul(M,x){const y=new Float32Array(M.r);for(let r=0;r<M.r;r++){let a=0;const o=r*M.c;for(let k=0;k<M.c;k++)a+=M.q[o+k]*x[k];y[r]=a*M.s[r];}return y;}
/* احتمال كل معلومة (وآخرها «ما عندي») */
function aqRun(s){if(!AQ.NN||AQ.NN.length<2)return aqRun1(s);let p=null;const H=[];for(const n of AQ.NN){Object.assign(AQ,n);const q=aqRun1(s);H.push(AQ.H);if(p)for(let k=0;k<p.length;k++)p[k]+=q[k];else p=q;}for(let k=0;k<p.length;k++)p[k]/=AQ.NN.length;AQ.HH=H;return p;}
function aqRun1(s){const T=AQ.T,d=AQ.d,v=new Float32Array(d);let hit=0;
  for(const g of aqGrams(s)){const i=AQ.V.get(g);if(i===undefined)continue;hit++;const w=T.E.s[i],o=i*d;for(let k=0;k<d;k++)v[k]+=T.E.q[o+k]*w;}
  let mu=0;for(const x of v)mu+=x;mu/=d;let va=0;for(const x of v)va+=(x-mu)**2;const iv=1/Math.sqrt(va/d+1e-5);
  for(let k=0;k<d;k++)v[k]=(v[k]-mu)*iv*T.n1w[k]+T.n1b[k];
  const h=aqMul(T.hw,v);for(let k=0;k<h.length;k++)h[k]=aqGelu(h[k]+T.hb[k]);AQ.H=h;
  const o=aqMul(T.ow,h);let n=0;for(let k=0;k<d;k++){o[k]+=T.ob[k]+v[k];n+=o[k]*o[k];}n=Math.sqrt(n)||1;for(let k=0;k<d;k++)o[k]/=n;
  const z=aqMul(T.C,o);let mx=-1e9;for(let k=0;k<z.length;k++){z[k]=z[k]*AQ.sc+T.b[k];if(z[k]>mx)mx=z[k];}
  let se=0;for(let k=0;k<z.length;k++){z[k]=Math.exp(z[k]-mx);se+=z[k];}for(let k=0;k<z.length;k++)z[k]/=se;return z;}
/* ===== القرار: يجيب، أو يسأل «تقصد وحدة من هذي؟»، أو يعتذر ===== */
const AQ_LOW=new Set(("وش ايش شنو وشو اش شو ايه ما ماذا هو هي هم هل من مين منو عن على علي الى الي في فيه فيها به بها كم كيف شلون وشلون ليش ليه لماذا لش علاش متى متي امتى وين اين فين لو اذا ان انه انها انو كان كانت يكون تكون يعني معنى معني يا افق طيب طب ممكن تقول لي لنا ابي ابغى ابغي اعرف نعرف يعرفون ودي بسالك سوال عندي عندنا عندك عنده عندها لهم له لها لك تعرف علمني قول قولي اشرح شرح وضح ببساطه بالتفصيل باختصار ضروري تكفى تكفي بليز شكرا لو سمحت الله يسعدك والله بالله اخوي ياخي يا رجال ساعدني جاوبني جاوب بسرعه بالضبط صدق صح صحيح حقيقه حقيقي فعلا اللي الي الذي التي هذا هذي هذه ذا ذي ذلك تلك كذا مو مب ما ولا او ثم مع كل بس مره جدا حيل كثير شي شيء شيئ الشي حق حقت حقنا احنا حنا نحن انا انت هناك هنا الحين الان لين بين عند قد يصير يحدث صار بيصير راح يوجد توجد موجود موجوده فين اي ايهم اكثر سالفه السالفه قصه سمعت قريت شفت يقولون يقول قالوا نقدر اقدر يقدر تقدر ينفع محتار غبي سريع استفسار هلا السلام عليكم معليش عطني اعطني قل احكي معلومات معلومه عنه عنها زي مثل عشان علشان بعد قبل كذلك ايضا و لا نعم اسمع اقول عندكم بالعامي للبحث المدرسه عشان ادري تدري فاهم مفهوم ليس لم لن هذول وحده واحد يعتبر تعتبر علميا").split(/\s+/).map(aqN));
const AQ_PRE=["وال","بال","فال","كال","لل","ال"],AQ_SUF=["ها","هم","ات","ين","ون","يه","ه","ي"];
let AQ_VOC=null;
function aqStem(w){let c=0;for(const p of AQ_PRE)if(w.startsWith(p)&&w.length-p.length>=2){w=w.slice(p.length);c=1;break;}
  if(!c&&w.length>=5&&/^[وبلف]/.test(w)&&AQ_VOC&&AQ_VOC.has(w.slice(1)))w=w.slice(1);
  if(w.length>=4&&w.endsWith("اء"))w=w.slice(0,-1);
  if(w.length>=4)for(const s of AQ_SUF)if(w.endsWith(s)&&w.length-s.length>=3){w=w.slice(0,-s.length);break;}
  return w;}
const AQ_CONF=[..."سصضظذزتطقكجغ"].reduce((m,c,i,a)=>(m[c]=a[i-i%2],m),{});const aqCls=s=>[...s].map(c=>AQ_CONF[c]||c).join("");
function aqD1(a,b){a=aqCls(a);b=aqCls(b);if(a===b)return true;const m=a.length,n=b.length;if(Math.abs(m-n)>1)return false;let i=0;while(i<m&&i<n&&a[i]===b[i])i++;
  if(m===n)return a.slice(i+1)===b.slice(i+1)||(a[i]===b[i+1]&&a[i+1]===b[i]&&a.slice(i+2)===b.slice(i+2));return m>n?a.slice(i+1)===b.slice(i):a.slice(i)===b.slice(i+1);}
const aqWords=s=>aqN(s).split(" ").filter(w=>w&&!AQ_LOW.has(w));
/* الشاهد: كلمات كل معلومة من صيغ أسئلتها وعنوانها ونصها */
function aqEvidence(kb,raw){
  const by=new Map();raw.split("\n").forEach(l=>{const p=l.split("|");if(p.length>1)by.set(p[0],p.slice(1));});
  AQ_VOC=new Set();const W=new Map();
  for(const e of kb){const L=[e.t,...(by.get(e.id)||[])];for(const s of [...L,e.k,e.a])for(const w of aqN(s).split(" "))if(w){AQ_VOC.add(w);for(const p of AQ_PRE)if(w.startsWith(p)&&w.length-p.length>=2){AQ_VOC.add(w.slice(p.length));break;}}W.set(e.id,L);}
  const df=new Map();AQ.EV=new Map();
  for(const e of kb){const q=new Set(),all=new Set(),qt={},ph=[];
    for(const s of W.get(e.id)){const n=aqN(s),ws=n.split(" ");for(const w of ws)if(!AQ_LOW.has(w))q.add(aqStem(w));const t=aqTypes(ws);t.forEach(x=>qt[x]=(qt[x]||0)+1);ph.push(n);}
    q.forEach(x=>all.add(x));for(const s of [e.k,e.a,e.t])for(const w of aqWords(s))all.add(aqStem(w));
    all.forEach(x=>df.set(x,(df.get(x)||0)+1));AQ.EV.set(e.id,{q,all,qt,n:ph.length,ph,txt:" "+aqN(e.t+" "+e.k)+" ",tt:" "+aqN(e.t)+" ",a:" "+aqN(e.a)+" ",e});}
  const N=kb.length;AQ.df=df;AQ.N=N;AQ.unk=Math.log((N+1)/.5);AQ.idf=x=>Math.log((N+1)/((df.get(x)||0)+.5));AQ.keys=[...df.keys()];AQ.fz=new Map();}
/* كلمة ما تعرفها الموسوعة: أقرب كلمة لها بحرف واحد */
function aqFuzzy(x){let r=AQ.fz.get(x);if(r)return r;r=[];if(!AQ.df.has(x)&&x.length>=4&&!/^[a-z0-9.]+$/.test(x))for(const k of AQ.keys)if(k.length>=3&&aqD1(x,k))r.push(k);AQ.fz.set(x,r);return r;}
/* القاموس (ai/aq.json: dx): كلمة ما مرّت على المخ ولا على الموسوعة تُجرَّب بمرادفها المعروف. «ما قُطر» كلمة معروفة، فلا نلمسها */
const AQ_DP=["وال","بال","فال","كال","لل","ال","و","ب","ل","ف"],AQ_DS=["","ها","هم","ه","ات","ين"];
function aqDxLoad(t){AQ.DX=new Map();for(const l of String(t).split("\n")){const [h,r]=l.split("=");if(r)for(const w of r.split(" "))if(!w.includes("_")){const a=AQ.DX.get(w)||AQ.DX.set(w,[]).get(w);if(!a.includes(h))a.push(h);}}}
function aqDxW(w){if(AQ_LOW.has(w)||aqEnts(w).length)return null;
  for(const p of ["",...AQ_DP]){if(!w.startsWith(p)||w.length-p.length<2)continue;const b=w.slice(p.length);for(const s of AQ_DS){if(s&&(!b.endsWith(s)||b.length-s.length<2))continue;const r=AQ.DX.get(s?b.slice(0,-s.length):b);if(r)return r.map(x=>p+x+(s==="ات"||s==="ين"?"":s));}}
  return null;}
function aqTok(n){return n.split(" ").filter(w=>w&&!AQ_LOW.has(w)).map(w=>{const s=aqStem(w),kn=AQ.df.has(s),h=AQ.DX&&aqDxW(w);let f=h?[...new Set(h.map(aqStem).filter(x=>x!==s&&AQ.df.has(x)))]:[];if(!f.length&&!kn)f=aqFuzzy(s);const known=kn||f.length>0;return {w,s,f,wt:kn?AQ.idf(s):known?Math.min(AQ.idf(s),...f.map(AQ.idf)):AQ.unk,known};});}
function aqHas(set,t){if(set.has(t.s))return 1;for(const x of t.f)if(set.has(x))return .85;if(t.s.length>=3)for(const x of set)if(x.length>=3&&Math.abs(x.length-t.s.length)<=2&&(x.startsWith(t.s)||t.s.startsWith(x)))return .6;return 0;}
/* الأجرام والأشياء اللي يتكلم عنها السؤال */
let AQ_ENT=[];
function aqEntInit(E){AQ_ENT=E.flatMap(([n,...a])=>a.map(x=>[x,n])).sort((a,b)=>b[0].length-a[0].length);}
function aqEnts(n){let s=" "+n+" ";const out=[];
  for(const [a,e] of AQ_ENT)for(const p of ["","و","ب","ل","ف"]){let x=p+a;if(p==="ل"&&a.startsWith("ال"))x="لل"+a.slice(2);const i=s.indexOf(" "+x+" ");if(i>=0){s=s.slice(0,i)+" "+"_".repeat(3)+" "+s.slice(i+x.length+2);if(!out.includes(e))out.push(e);break;}}
  return out;}
const aqAl=new Map();function aqAliases(e){let r=aqAl.get(e);if(!r){r=AQ_ENT.filter(x=>x[1]===e).map(x=>x[0]);aqAl.set(e,r);}return r;}
const aqIn=(txt,e)=>aqAliases(e).some(a=>["","و","ب","ل","ف"].some(p=>txt.includes(" "+(p==="ل"&&a.startsWith("ال")?"لل"+a.slice(2):p+a)+" ")));
const AQ_GEN=new Set(["النجم","الكوكب","المجرة","الفضاء","الكون","الصاروخ","الجاذبية","التلسكوب","رائد الفضاء","القمر الصناعي"]);
function aqTri(s){const m=new Set();for(const w of s.split(" ")){const t="_"+w+"_";for(let i=0;i<t.length-1;i++){m.add(t.slice(i,i+2));if(i<t.length-2)m.add(t.slice(i,i+3));}}return m;}
function aqSim(A,ph){let b=0;for(const p of ph){const B=p.g||(p.g=aqTri(p.n));let c=0;for(const x of A)if(B.has(x))c++;const d=2*c/(A.size+B.size);if(d>b)b=d;}return b;}
/* خصائص كل مرشح */
function aqCands(n,K=6){
  const p=aqRun(n),none=p[p.length-1],idx=[];for(let i=0;i<p.length-1;i++)idx.push(i);
  idx.sort((a,b)=>p[b]-p[a]);const T=aqTok(n),tot=T.reduce((a,t)=>a+t.wt,0)||1,ty=aqTypes(n.split(" ")).filter(x=>["@متي","@كم","@وين","@مين","@ليش","@كيف","@فرق","@لو"].includes(x)),E=aqEnts(n),Es=E.filter(e=>!AQ_GEN.has(e)),A=aqTri(n);
  const unk=T.reduce((a,t)=>a+(t.known?0:t.wt),0)/tot,nw=T.length;
  const r={none,T,E,ty,nw,unk,c:idx.slice(0,K).map((i,r)=>{const id=AQ.ids[i],v=AQ.EV.get(id);if(!v.pg)v.pg=v.ph.map(n=>({n}));
    let mq=0,ma=0,mx=0;for(const t of T){const h=aqHas(v.q,t),g=Math.max(h,aqHas(v.all,t));mq+=t.wt*h;ma+=t.wt*g;if(g<.5&&t.wt>mx)mx=t.wt;}
    const p1=p[i],po=p[idx[r?0:1]],off=Es.filter(e=>!aqIn(v.txt,e)&&!v.ph.some(x=>aqIn(" "+x+" ",e))).length,offa=Es.filter(e=>!aqIn(v.txt+v.a,e)).length;
    const tm=ty.length?ty.some(t=>(v.qt[t]||0)/v.n>.04)?0:1:0,tf=ty.length?Math.max(...ty.map(t=>(v.qt[t]||0)/v.n)):.3;
    return {id,p:p1,f:[Math.log(p1+1e-4),Math.log(po+1e-4),Math.log(none+1e-4),p1,p1-po,none,1-mq/tot,1-ma/tot,mx/10,unk,Math.min(nw,8)/8,nw===0?1:0,nw===1?1:0,off?1:0,offa?1:0,tm,Math.min(tf,.6),aqSim(A,v.pg),id[0]==="G"?1:0,r?1:0]};})};
  /* معلومة أضيفت بعد آخر تدريب: تُقارن بصيغ أسئلتها المكتوبة في البنك حتى يتعلمها المخ في التدريب القادم */
  for(const id of AQ.NEW||[]){const v=AQ.EV.get(id);if(!v)continue;if(!v.pg)v.pg=v.ph.map(n=>({n}));const s=aqSim(A,v.pg);if(s>=.55)r.c.push({id,p:s,f:null,nw:Math.min(.97,(s-.55)*2.4)});}
  return r;}
/* ===== المحادثة: عن مين نتكلم؟ ===== */
let AQ_DEC=null;const AQ_T={ans:.5,ask:.2,via:.45};
/* طبقتا قرار تدربتا على أسئلة مختلفة، ويؤخذ متوسطهما */
function aqScore(f){if(Array.isArray(AQ_DEC))return AQ_DEC.reduce((a,d)=>a+aqScore1(f,d),0)/AQ_DEC.length;return aqScore1(f,AQ_DEC);}
function aqScore1(f,D){let s=D.bb;for(let h=0;h<D.b.length;h++){let a=D.ab[h];const w=D.a[h];for(let i=0;i<f.length;i++)a+=w[i]*(f[i]-D.mu[i])/D.sd[i];s+=D.b[h]*Math.tanh(a);}return 1/(1+Math.exp(-s));}
/* «وين أدرس طب؟» ليست «وين أدرس فلك؟»: هذه المعلومات لا تُعرض إلا إن ذكر السؤال الفضاء أو الفلك */
const AQ_NEED={K327:1,K309:1,K326:1,K399:1,K400:1,K310:1},AQ_SPC=/فلك|فضا|فظا|نجوم|كون|ناسا|رايد|رواد|كواكب|كوكب|astro|space/;
function aqRank(n){const r=aqCands(n);r.c.forEach(c=>{c.s=c.nw||aqScore(c.f);if(AQ_NEED[c.id]&&!AQ_SPC.test(n))c.s=Math.min(c.s,.15);});const tt=AQ.TT&&AQ.TT.get(n);if(tt){const i=r.c.findIndex(c=>c.id===tt);const x=i<0?{id:tt,p:1,f:null}:r.c[i];x.s=1;if(i<0)r.c.push(x);}
  r.c.sort((a,b)=>b.s-a.s);r.n=n;r.top=r.c[0];
  /* معلومتان تجيبان السؤال نفسه («النيزك» و«أنواع النيازك»): انقسام الاحتمال بينهما ليس شكًا */
  const w=AQ.TW&&AQ.TW[r.top.id];if(w)for(const c of r.c.slice(1,3))if(w.includes(c.id)){r.top.s=Math.min(.97,r.top.s+.7*c.s);break;}return r;}
/* ضمير يرجع لشي قبله: «حجمه»، «عليها»، «فيه»، «منه» */
const AQ_REF=new Set("فيه فيها عنه عنها له لها منه منها عليه عليها عنده عندها حوله حولها هو هي هذا هذي هذه هناك داخله جواه جواها داخلها وراه فوقه واحد واحده وحده هم فيهم عليهم عندهم الجاي الجايه القادم القادمه اكثرهم منهم".split(" "));
function aqPron(w){if(AQ_REF.has(w)||w[0]==="و"&&AQ_REF.has(w.slice(1)))return true;const m=w.match(/^(?:و|ب|ل)?(.{3,}?)(?:ها|هم|ه)$/);if(!m||/^(?:ال|وال|بال|لل)/.test(w))return false;
  const b=m[1];return AQ_VOC.has(b)&&!AQ_VOC.has("ال"+w.replace(/^و/,""))||/(?:وه|وها|ونه|ونها|نه|نها)$/.test(w)&&w.length>=5||b.endsWith("ت")&&AQ_VOC.has(b.slice(0,-1)+"ه")||AQ_VOC.has(b)&&/ها$/.test(w);}
const AQ_PLN=new Set(["عطارد","الزهرة","الأرض","المريخ","المشتري","زحل","أورانوس","نبتون","بلوتو","القمر"]);
const AQ_LEAD=/^(?:طيب|طب|اوك|اوكي|زين|حلو|تمام|يا افق|افق|و|بالنسبه|ل|عن|وعن|ماذا عن|وماذا عن|وش عن|وايش عن|كيف عن) +/;
/* كلام حول السؤال («ممكن أعرف»، «باختصار»): يُنزع من أوله وآخره */
const AQ_F1=/^(?:طيب|ممكن (?:تقول لي|اعرف|سوال)|يا افق|عندي (?:سوال|استفسار)|(?:ابي|ابغي|ابغا|ودي|بغيت|حبيت|نبي) (?:اعرف|نعرف|اسال)|بسالك|لو (?:سمحت|تكرمت)|بالله|سوال (?:سريع|غبي بس|غبي)|سوال|قول لي|قولي|علمني|اخبرني|انا محتار|محتار|هلا|السلام عليكم|صراحه|ما ادري|تكفي|تكفا|ياخي|يا اخي|ولدي يسال|اخوي يسال|اسمع|معليش) +/,
 AQ_F2=/ +(?:لو سمحت|بليز|الله يسعدك|(?:جاوب )?بسرعه|بالتفصيل|باختصار|يا افق|اذا تعرف|(?:والله )?ما ادري|شكرا|بالضبط|ممكن تشرح|اشرح لي|طيب|ساعدني|ضروري|تكفي|جاوبني|فديتك|يا غالي|بالعامي|ببساطه|عشان (?:المدرسه|البحث|الاختبار)|للبحث حقي)$/;
function aqBareQ(n){let m;for(let i=0;i<4;i++){m=n.replace(AQ_F1,"").replace(AQ_F2,"").trim();if(!m||m===n)break;n=m;}return n;}
/* «واوانوس؟» بعد سؤال عن كوكب: أقرب اسم كوكب للكلمة المكتوبة غلط */
function aqFixPl(n){const w=n.split(" ");if(w.length>2)return n;const L=w.length-1,m=w[L].match(/^(و?(?:ال|لل|ل|ب)?)(.{3,})$/);if(!m||aqEnts(n).length||AQ_VOC.has(w[L])||AQ_VOC.has(m[2])&&m[2].length>4)return n;let b="",k=0;
  for(const p of ["عطارد","زهره","مريخ","مشتري","زحل","اورانوس","نبتون","بلوتو"]){if(Math.abs(p.length-m[2].length)>(p.length>6?2:1))continue;const d=aqCls(p)===aqCls(m[2])?3:aqD1(m[2],p)?2:p.length>6&&m[2].slice(0,2)===p.slice(0,2)&&m[2].slice(-3)===p.slice(-3)?1:0;if(d>k){k=d;b=p;}}
  if(!b)return n;w[L]="و"+(/^(?:زهره|مريخ|مشتري)$/.test(b)?"ال":"")+b;return w[L];}
/* موضوع الجواب: عن مين كان الكلام */
function aqTopic(id,n){const v=AQ.EV.get(id);let q=n?aqEnts(n):[];/* «كم يبعد نبتون عن الشمس؟»: الكلام عن نبتون */if(q.length>1&&/(?:^| )(?:عن|حول|من|الي) (?:ال)?(?:شمس|ارض)/.test(n)){const z=q.filter(e=>e!=="الشمس"&&e!=="الأرض");if(z.length)q=z;}const t=v?aqEnts(v.tt.trim()):[],sp=x=>x.filter(e=>!AQ_GEN.has(e));
  if(v&&id[0]==="G")return v.e.t;
  const both=sp(q).filter(e=>v&&(aqIn(v.txt,e)||aqIn(v.a,e))),gen=n&&!/(?:اكبر|اصغر|اقرب|ابعد|احر|ابرد|اسرع|اول|اضخم|اطول|اقصر|المع)/.test(n)?q.find(e=>v&&aqIn(v.tt,e)):"";
  return both[0]||sp(q).find(e=>v&&v.tt.includes(aqN(e).replace(/^ال/,"")))||gen||sp(t)[0]||sp(q)[0]||t[0]||q[0]||"";}
/* سؤال طويل فيه حكاية: يُجرَّب كل جزء منه وحده، ويفوز الجزء الواضح إن كان الكل غير واضح */
function aqParts(q){const P=String(q).split(/[؟?!.،؛,\n]+|\s(?=و(?:كم|متى|ليش|ليه|كيف|وش|ايش|وين|هل|لماذا|ما)\s)/).map(aqN).filter(x=>x.split(" ").length>=2);return P.length>1?P.slice(0,6):[];}
function aqDx(n){if(!AQ.DX)return [];const W=n.split(" "),R=W.map(w=>AQ.V.has("#"+w)&&AQ_VOC.has(w)?null:aqDxW(w)),k=R.map((r,i)=>r?i:-1).filter(i=>i>=0);if(!k.length||k.length>3)return [];let L=[[]];
  for(const i of k)L=L.flatMap(a=>R[i].slice(0,3).map(x=>[...a,[i,x]]));return L.slice(0,6).map(a=>{const w=[...W];for(const [i,x] of a)w[i]=x;return {q:w.join(" "),d:a.map(([i,x])=>[W[i],x])};});}
/* لا يُسأل القاموس إلا إن لم يفهم المخ وحده، ولا يُقبل إلا إن صار الجواب واضحًا */
const AQ_DT={ok:.75,up:.2};
function aqDxRank(n,A){if(A.top.s>=AQ_T.ans)return A;let b=null;for(const v of aqDx(n)){const x=aqRank(v.q);if(x.top.s>=AQ_DT.ok&&x.top.s>=A.top.s+AQ_DT.up&&(!b||x.top.s>b.top.s)){b=x;b.dx=v.d;}}return b||A;}
/* ctx: {n: السؤال السابق كما فُهم، topic} */
function aqUnderstand(q,ctx){
  let n=aqBareQ(aqN(q));if(ctx&&ctx.topic&&AQ_PLN.has(ctx.topic)&&!aqTypes(n.split(" ")).length)n=aqFixPl(n);if(ctx&&/^\S+$/.test(n)){const z=n.replace(/^و?بال/,"وال").replace(/^و?لل/,"وال");if(z!==n&&aqEnts(z).length)n=z;}const n0=n;let m;while((m=n.match(AQ_LEAD))&&n.length>m[0].length)n=n.slice(m[0].length);
  if(!n)return null;
  const W=n.split(" "),E=aqEnts(n),Es=E.filter(e=>!AQ_GEN.has(e)),T=aqTok(n);let A=aqRank(n);if(W.length>=8&&A.top.s<.25)for(const p of aqParts(q)){const x=aqRank(p);if((aqTypes(p.split(" ")).length||aqEnts(p).length)&&x.top.s>=.8&&x.top.s>A.top.s+.3)A=x;}A=aqDxRank(n,A);
  /* «المشتري أكبر ولا زحل؟»: مقارنة، وجوابها في جدول الكواكب. و«الشمس أكبر ولا الأرض؟» في معلومة الشمس */
  if(Es.length===2&&W.length<=9&&Es.every(e=>AQ_PLN.has(e)||e==="القمر"||e==="الشمس")){const c=[[/(?:^| )(?:اكبر|اصغر|حجم)(?: |$)/,"K340"],[/(?:^| )(?:احر|ابرد|اسخن|ادفا|حراره)(?: |$)/,"K344"],[/(?:^| )(?:جاذبيه|جاذبيته|اثقل)(?: |$)/,"K345"],[!Es.includes("القمر")&&!/(?:^| )(?:لنا|عنا|منا|للارض|عن الارض)(?: |$)/.test(n)?/(?:^| )(?:ابعد|اقرب)(?: |$)/:/^$/,"K341"]].find(x=>x[0].test(n)),sun=Es.includes("الشمس"),cm=/(?:^| )(?:ولا|او|ام|من|و\S+|بين)(?: |$)/.test(n);
    const id=c&&cm&&(!sun?c[1]:c[1]==="K340"?"K70":"");if(id&&AQ.EV.get(id)){A.top={id,p:1,s:.95,f:null};A.c=[A.top,...A.c.filter(x=>x.id!==id)];}}
  let R=A,via="";
  if(ctx&&ctx.topic&&W.length<=8){
    const bare=T.filter(t=>!aqEnts(t.w).length&&!aqTypes([t.w]).length);
    /* «وكم يبعد عن الشمس؟» بعد زحل: الشمس مرجع، والكلام عن زحل */
    const ref=Es.length===1&&(Es[0]==="الشمس"||Es[0]==="الأرض")&&Es[0]!==ctx.topic&&AQ_PLN.has(ctx.topic)&&W.length<=6&&/(?:^| )(?:عن|حول|من|علي|الي) (?:الشمس|الارض)$|(?:^| )(?:للشمس|للارض|عنا)$/.test(n);
    /* «والمريخ؟»: السؤال السابق نفسه عن شي ثاني */
    const X=Es.length===1?Es[0]:!Es.length&&E.length===1&&/^وال/.test(n0)?E[0]:"";
    if(X&&!bare.length&&!aqTypes(W).length&&W.length<=3&&ctx.n&&X!==ctx.topic){let ap=0;
      /* الجواب السابق من جدول الكواكب؟ فالسؤال نفسه عن كوكب ثانٍ جوابه في الجدول نفسه */
      if(/^K34[0-5]$/.test(ctx.id)&&AQ_PLN.has(X)&&!(X==="القمر"&&/K34[124]/.test(ctx.id))){const t={id:ctx.id,p:1,s:.95,f:null},nn=(" "+ctx.n+" ").split(" ").filter(w=>!aqEnts(w).some(e=>AQ_PLN.has(e))).join(" ").trim()+" "+aqN(X);return Object.assign({},A,{n:nn,E:aqEnts(nn),top:t,c:[t],via:"swap",alone:A});}
      let s=" "+ctx.n+" ",ok=0;for(const a of aqAliases(ctx.topic))for(const p of ["","و","ب","ل"]){let x=p+a;if(p==="ل"&&a.startsWith("ال"))x="لل"+a.slice(2);if(!ok&&s.includes(" "+x+" ")){const b=aqN(X);s=s.replace(" "+x+" "," "+(p==="ل"&&b.startsWith("ال")?"لل"+b.slice(2):p+b)+" ");ok=1;}}
      if(!ok&&ctx.n.split(" ").length<=6){s=" "+ctx.n+" "+aqN(X);ok=ap=1;}
      if(ok){const B=aqRank(s.replace(/\s+/g," ").trim());const v=B.top&&AQ.EV.get(B.top.id);if(v&&(B.top.id!==ctx.id||aqIn(v.a,ctx.topic)&&aqIn(v.a,X))&&aqIn(ap?v.tt:v.txt+v.a,X)&&B.top.s>=.3){R=B;via="swap";}
        /* فهمنا السؤال («كم قمر للمريخ») وما عندنا جوابه: نقولها، ولا نجيب عن غيره */
        else if(!ap&&v&&!AQ_GEN.has(ctx.topic)&&aqTypes(ctx.n.split(" ")).length){R=B;B.top.s=Math.min(B.top.s,.1);via="swap";}}}
    /* «كم حجمه؟»: نكمل السؤال بالموضوع */
    else if((!Es.length||ref)&&(T.length<=4)&&!(E.length&&!ref&&!W.some(aqPron)&&(A.top.s>=.2||W.length>2))){
      const pr=W.some(aqPron),wa=/^و(?:كم|متي|ليش|ليه|كيف|وش|ايش|وين|اين|هل|مين|من|ماذا|لماذا|اي)/.test(n0),B=aqRank(n+" "+aqN(ctx.topic));
      let v=B.top&&AQ.EV.get(B.top.id);const on=v&&(aqIn(v.txt+v.a,ctx.topic)||v.tt.includes(" "+aqN(ctx.topic)+" "));
      /* الجواب وحده عن شي ما ذكره السؤال؟ يعني إنه تخمين */
      const av=A.top&&AQ.EV.get(A.top.id),guess=!av||aqEnts(av.tt.trim()).some(e=>!E.includes(e))||av.e.id[0]==="G";
      /* «ومتى؟» والوقت مذكور في الجواب السابق نفسه */
      const p=AQ.EV.get(ctx.id);if(!bare.length&&!Es.length&&aqTypes(W).join()==="@متي"&&p&&/(?:^|[^\d,.])(?:1[0-9]|20)\d\d(?![\d,])/.test(p.e.a)){R=Object.assign({},A,{top:{id:ctx.id,p:1,s:.9,f:null},c:[{id:ctx.id,p:1,s:.9,f:null}]});return Object.assign(R,{via:"topic",alone:A});}
      if(B.top&&B.top.id===ctx.id){B.top.s*=.55;B.c.sort((a,b)=>b.s-a.s);B.top=B.c[0];}
      /* «يوجع؟» كلمة ما نعرفها، و«طيب متى» وجوابنا بلا وقت: ما نجيب بالتخمين */
      if(v){const ty=aqTypes(W),x=aqN(v.e.a);if(bare.length||/ (?:مره|مرات|واحد|وحده)$/.test(n0)?(bare.every(t=>!t.known||W.length===1&&t.f.length)&&!ty.length||W.length<=2&&/ (?:مره|مرات|واحد|وحده)$/.test(n0)):ty.length===1&&(ty[0]==="@متي"&&!/\d{4}|[0-9] (?:سنه|سنوات|مليار\S* سنه|مليون سنه|يناير|فبراير|مارس|ابريل|مايو|يونيو|يوليو|اغسطس|سبتمبر|اكتوبر|نوفمبر|ديسمبر)|ليله|بعد نحو/.test(x)||ty[0]==="@كم"&&!/\d/.test(x)))B.top.s=Math.min(B.top.s,.1);}
      if(on&&(!A.top||A.top.s<.3||B.top.s>=A.top.s+(ref&&B.top.id===A.top.id?-2:pr?-.6:guess&&!ref?-.35:wa?0:.1))){R=B;via="topic";}}}
  return Object.assign(R,{via,alone:A});}
/* ===== في الموقع ===== الملفان ai/aq.json وai/aq.bin (يكتبهما tools/ai/aq/build.sh) يُجلبان مع بنك الصيغ عند فتح «اسأل أفق».
   إن لم يصلا (شبكة ضعيفة، أو نسخة بلا AQ_URL) يبقى البحث القديم بالكلمات مكانه. ولا يُرسل السؤال إلى أي مكان */
const AQ_URL="",AQ_BIN="";let AQ_OK=0,AQ_P=null;
function aqReadyUp(){if(!AQ.ok||!ASKQ_RAW||AQ_OK===ASKQ_RAW)return;aqEvidence(KB,ASKQ_RAW);
  AQ.TT=new Map(KB.map(e=>[aqN(e.t),e.id]));const k=new Set(AQ.ids);AQ.NEW=KB.filter(e=>!k.has(e.id)).map(e=>e.id);AQ_OK=ASKQ_RAW;}
function aqSetModel(m,b){aqLoad(m,b);AQ_DEC=m.dec;aqEntInit(m.ents);AQ.TW=m.tw;m.dx&&aqDxLoad(m.dx);AQ_OK=0;aqReadyUp();}
function aqFetch(){if(AQ.ok||!AQ_URL)return Promise.resolve();
  return AQ_P||(AQ_P=Promise.all([fetch(AQ_URL),fetch(AQ_BIN)]).then(([a,b])=>{if(!a.ok||!b.ok)throw new Error("aq "+a.status);return Promise.all([a.json(),b.arrayBuffer()]);})
    .then(([m,b])=>new Promise(r=>setTimeout(()=>{aqSetModel(m,b);r();},0))).catch(()=>{AQ_P=null;}));}
window.aqSetModel=aqSetModel;
const aqAns=R=>!!R&&!!R.top&&R.top.s>=(R.via?AQ_T.via:AQ_T.ans);
/* نتيجة بالشكل نفسه الذي كان يرجعه البحث القديم */
function aqHits(q,ctx){aqReadyUp();if(!AQ_OK)return null;q=kRoute(q);const R=aqUnderstand(q,ctx);if(!R||!R.top)return null;
  const h=R.c.map(c=>({e:KB_BY_ID[c.id],score:c.s>=AQ_T.ans?5:c.s>=AQ_T.ask?2.5:1,rank:c.s*10,cov:c.s,str:1,wk:0,aq:c.s})).filter(x=>x.e);h.aq=R;return h.length?h:null;}
/* الجملة التي فيها الجواب: أكثرها من كلمات السؤال النادرة، ومع «كم» رقم، ومع «متى» تاريخ، ومع «ليش» سبب */
function aqSents(a){const p=[],re=/[.!؟?]+\s+/g;let s=0,m;while((m=re.exec(a))){p.push(a.slice(s,m.index+m[0].length));s=m.index+m[0].length;}if(s<a.length)p.push(a.slice(s));return p;}
/* السؤال هو عنوان المعلومة نفسه؟ جوابه أول جملة فيها. وإلا نقدّم الجملة التي فيها المطلوب */
function aqSame(e,R){const W=aqN(e.t).split(" "),tt=aqTypes(W),S=new Set(W.map(aqStem));const T=R.T.filter(t=>t.known),s0=aqN(aqSents(e.a)[0]);if((R.ty||[]).some(t=>t==="@كم"&&!/\d/.test(s0)||t==="@متي"&&!/\d{4}|يناير|فبراير|مارس|ابريل|مايو|يونيو|يوليو|اغسطس|سبتمبر|اكتوبر|نوفمبر|ديسمبر|مليار|مليون/.test(s0)||/@(?:كم|متي|ليش|كيف)/.test(t)&&!tt.includes(t)))return false;let a=0,b=0;for(const t of T){a+=t.wt;b+=t.wt*aqHas(S,t);}return !a||b/a>=.6;}
function aqBest(e,R){const P=aqSents(e.a);if(P.length<2)return 0;if(e.id==="K70"&&/اكبر|اصغر|حجم|قطر/.test(R.n))return 1;if(aqSame(e,R))return 0;const T=R.T.filter(t=>t.known&&!aqEnts(t.w).length),ty=R.ty||[],mx=Math.max(3,...R.T.map(t=>t.wt));
  const sc=P.map((s,i)=>{const S=new Set(aqN(s).split(" ").map(aqStem));let v=0;for(const t of T)v+=t.wt*aqHas(S,t);const x=aqN(s);
    if(ty.includes("@كم")&&/\d/.test(s.replace(/(?:أبولو|أرتميس|فالكون|فوييجر) \d+|\d+ (?:يناير|فبراير|مارس|أبريل|مايو|يونيو|يوليو|أغسطس|سبتمبر|أكتوبر|نوفمبر|ديسمبر)|(?:1[4-9]|20)\d\d(?![\d,.])/g,""))||ty.includes("@متي")&&/\d{4}|يناير|فبراير|مارس|ابريل|مايو|يونيو|يوليو|اغسطس|سبتمبر|اكتوبر|نوفمبر|ديسمبر|بعد نحو|مليار|مليون/.test(x)||ty.includes("@ليش")&&/(?:^| )(?:لان\S*|بسبب|سبب\S*|يعود|ولهذا|لذلك)/.test(x))v+=1.2*mx;if(ty.includes("@متي")&&/(?:1[4-9]|20)\d\d/.test(x))v+=(/20[3-9]\d|202[7-9]/.test(x)?1.7:.5)*mx;
    return v-(i?.35*mx:0);});
  let b=0;sc.forEach((v,i)=>{if(v>sc[b])b=i;});return sc[b]>0?b:0;}
/* جملة تبدأ بما يربطها بما قبلها («وهي…»، «لذلك…») لا تصلح أول الجواب، ولا تُسحب جملة تعتمد عليها التي بعدها */
const AQ_ZW="[\\s\\u200b-\\u200f\\u2060-\\u2064\\ufeff«\"(]*",AQ_AND=new RegExp("^"+AQ_ZW+"(?:ثم |و(?=[\\u200b-\\u200f\\u2060-\\u2064\\ufeff]*(?!جود|قود|حدة|كالة|ادي |زن |ليام|يليام|يب |فق |قت |سط |جه |قع |رقة|زارة|اد|ضع |جد |صل )[\\u0621-\\u064a]))"),
 AQ_LINK=new RegExp("^"+AQ_ZW+"و?(?:هو |هي |هم |هذ|ذلك|تلك|لذلك|لهذا|لكن|منها|فيها|منه |بذلك|بهذ|كذلك|هكذا|بها |به |إلا|بل |كما |أي |مثل|حتى|ف(?!وي|الكون|وق|ي |كل|لك|ير|يز))");
/* «كم حجم زحل؟» جوابها رقم واحد من جدول الكواكب، فيظهر أول الجواب. وكل رقم هنا مأخوذ من نص المعلومة نفسها (يتأكد منه tools/tests/aq.js) */
const AQ_PLT={K340:[x=>"قطر "+x+": ","عطارد 4,879 كيلومترًا|الزهرة 12,104 كيلومترات|الأرض 12,756 كيلومترًا|المريخ 6,792 كيلومترًا|المشتري 142,984 كيلومترًا|زحل 120,536 كيلومترًا|أورانوس 51,118 كيلومترًا|نبتون 49,528 كيلومترًا|القمر 3,475 كيلومترًا|بلوتو 2,376 كيلومترًا"],
 K341:[x=>"بُعد "+x+" عن الشمس: ","عطارد 57.9 مليون كيلومتر|الزهرة 108.2 مليون كيلومتر|الأرض 149.6 مليون كيلومتر|المريخ 228 مليون كيلومتر|المشتري 778.5 مليون كيلومتر|زحل 1,432 مليون كيلومتر|أورانوس 2,867 مليون كيلومتر|نبتون 4,515 مليون كيلومتر|بلوتو نحو 5,906 ملايين كيلومتر"],
 K342:[x=>"السنة على "+x+": ","عطارد 88 يومًا من أيامنا|الزهرة 224.7 يومًا من أيامنا|الأرض 365.2 يومًا|المريخ 687 يومًا من أيامنا|المشتري نحو 11.9 سنة من سنواتنا|زحل نحو 29.4 سنة من سنواتنا|أورانوس نحو 84 سنة من سنواتنا|نبتون نحو 164 سنة من سنواتنا|بلوتو نحو 248 سنة من سنواتنا"],
 K343:[x=>"اليوم على "+x+": ","عطارد نحو 176 يومًا من أيامنا|الزهرة نحو 117 يومًا من أيامنا|الأرض 24 ساعة|المريخ 24.7 ساعة|المشتري 9.9 ساعات|زحل 10.7 ساعة|أورانوس 17.2 ساعة|نبتون 16.1 ساعة|القمر نحو 29.5 يومًا من أيامنا"],
 K344:[x=>"متوسط الحرارة على "+x+": ","عطارد 167 درجة مئوية|الزهرة 464 درجة مئوية|الأرض 15 درجة مئوية|المريخ 65 درجة تحت الصفر|المشتري 110 درجات تحت الصفر|زحل 140 درجة تحت الصفر|أورانوس 195 درجة تحت الصفر|نبتون 200 درجة تحت الصفر|بلوتو نحو 225 درجة تحت الصفر"],
 K345:[x=>"الجاذبية على "+x+": ","عطارد 3.7 متر في الثانية المربعة|الزهرة 8.9 متر في الثانية المربعة|الأرض 9.8 متر في الثانية المربعة|المريخ 3.7 متر في الثانية المربعة|المشتري 23.1 متر في الثانية المربعة|زحل 9 أمتار في الثانية المربعة|أورانوس 8.7 متر في الثانية المربعة|نبتون 11 مترًا في الثانية المربعة|القمر 1.6 متر في الثانية المربعة|بلوتو 0.6 متر في الثانية المربعة"]};
function aqPlanet(id,R){const P=AQ_PLT[id];if(!P)return "";const E=aqEnts(R.n).filter(x=>x!=="الشمس"&&P[1].split("|").some(r=>r.startsWith(x+" ")));
  const z=x=>P[1].split("|").find(r=>r.startsWith(x+" ")).slice(x.length+1),k=x=>parseFloat(z(x).replace(/,/g,"").replace(/^\D+/,""))*(z(x).includes("تحت الصفر")?-1:1);return E.slice(0,2).sort((a,b)=>k(b)-k(a)).map(x=>P[0](x)+z(x)).join("\n");}
/* معلومات عن موضوع الجواب للأسئلة التالية: ما في عنوانها اسمه، والأقرب مكانًا في الموسوعة أولًا */
let AQ_NR=null;
/* الأقرب معنى: كلمات مشتركة نادرة، ومعها قرب المعلومتين في المخ نفسه */
function aqNear(e){if(!AQ_NR){const M=AQ.T.C,df={},wd=(s)=>new Set(aqN(s).split(" ").filter(w=>w.length>2).map(aqStem)),E=KB.map(x=>({x,W:wd(x.t+" "+x.k+" "+x.a),H:wd(x.t+" "+x.k)}));
    for(const o of E)o.W.forEach(w=>df[w]=(df[w]||0)+1);const wt=w=>{const v=Math.log(KB.length/df[w]);return v>2?v*v:0;};
    for(const o of E){let s=0;o.W.forEach(w=>s+=wt(w));o.n=Math.sqrt(s)||1;const i=AQ.ids.indexOf(o.x.id);o.v=[];let q=0;if(i>=0)for(let k=0;k<M.c;k++){const y=M.q[i*M.c+k];o.v.push(y);q+=y*y;}q=Math.sqrt(q)||1;o.v=o.v.map(y=>y/q);}AQ_NR={E,wt};}
  const {E,wt}=AQ_NR,a=E.find(o=>o.x===e);if(!a)return [];
  return E.filter(o=>o!==a&&o.x.c!=="glossary").map(o=>{let s=0;a.W.forEach(w=>{if(o.W.has(w))s+=wt(w)*(a.H.has(w)&&o.H.has(w)?1.5:a.H.has(w)||o.H.has(w)?1:.4);});return [s/(a.n*o.n)+.5*a.v.reduce((z,y,k)=>z+y*(o.v[k]||0),0),o.x];}).sort((x,y)=>y[0]-x[0]).slice(0,14).map(x=>x[1]);}
function aqMore(topic,e,n,skip){const L=[],i0=e?KB.indexOf(e):0,ok=x=>x!==e&&x.t.length<=70&&!CHAT.seen.has(x.id)&&!(skip&&skip.includes(x))&&x.c!=="glossary";
  if(e&&AQ.ok){const o=aqNear(e).filter(ok).slice(0,n);if(o.length===n)return o;}
  if(topic)KB.forEach((x,i)=>{const v=AQ.EV.get(x.id);if(v&&ok(x)&&aqAliases(topic).length&&aqIn(v.tt,topic))L.push([Math.abs(i-i0),x]);});
  L.sort((a,b)=>a[0]-b[0]);const out=L.slice(0,n).map(x=>x[1]);
  if(out.length<n&&e){const s=KB.filter(x=>x.c===e.c),i=s.indexOf(e);for(let d=1;out.length<n&&d<10;d++)[s[i+d],s[i-d]].forEach(x=>{if(x&&out.length<n&&ok(x)&&!out.includes(x))out.push(x);});}
  return out;}
const AQ_BARE={"الشمس":"K70 K71 K337 K32","القمر":"K86 K87 K7 K89","الأرض":"K81 K84 K28 K383","عطارد":"K19 K119 K266","الزهرة":"K77 K78 K79 K80","المريخ":"K20 K21 K94 K321","المشتري":"K97 K22 K99 K98","زحل":"K23 K103 K104 K27","أورانوس":"K24 K231","نبتون":"K106 K107 K108 K109","بلوتو":"K30 K148 K114","الفضاء":"K382 K322 K56 K412","النجم":"K245 K1 K401 K396","الكوكب":"K302 K401 K110 K144","المجرة":"K11 K18 K224 K218","الكون":"K307 K12 K243 K317"};
function aqOpts(bubble,L,no){const b=el("div","aq-opts");L.forEach(e=>{const c=el("button","aq-opt",e.t);c.type="button";c.onclick=()=>ask(e.t);b.append(c);});
  if(no){const c=el("button","aq-opt no","لا، أقصد شيئًا آخر");c.type="button";c.onclick=()=>ask("لا، أقصد شيئًا آخر");b.append(c);}bubble.append(b);CHAT.pick=L;CHAT.pickTurn=CHAT.turn;}
const aqP=(c,t)=>el("p",c,t);
function aqPop(){const L=["K33","K141","K20","K34","K56","K388","K389","K322","K395","K387","K74","K321","K381","K325"].filter(i=>KB_BY_ID[i]&&!CHAT.seen.has(i)),o=[];while(o.length<3&&L.length)o.push(KB_BY_ID[L.splice(Math.floor(Math.random()*L.length),1)[0]].t);return o;}
/* أسئلة لا يجيبها نص ثابت: ما في السماء الليلة، والدين، وخصوصية السؤال */
function aqSpecial(n){const T=p=>new RegExp("(?:^| )(?:"+p+")(?= |$)").test(n),W=n.split(" ").length,pl="عطارد|الزهره|المريخ|المشتري|زحل|اورانوس|نبتون",now="الليله|هالليله|الحين|الان|الان|اليوم|هالايام|دحين|هاليومين|هالوقت";
  if(W<=9&&(T("(?:وين|اين|كيف (?:اشوف|القي|الاقي|نشوف)) (?:كوكب )?(?:"+pl+")")&&(T(now)||W<=3)||T("الكواكب|كواكب|كوكب|نجوم|النجوم")&&T("الليله|هالليله|هالايام|هاليومين")||T("(?:وش|ايش|شنو|ما|ماذا)")&&T("ينشاف|يبان|يظهر|نشوف|اشوف|في السما|بالسما|بالسماء|في السماء")&&T("الليله|هالليله")))
    return {t:"مكان الكواكب يتغيّر كل ليلة، فلا أحفظه جوابًا ثابتًا. «سماء الليلة» تحسبه الآن لمدينتك: ما الذي يظهر، ومتى، وفي أي جهة.",go:["#sky","افتح سماء الليلة ←"],id:"K110"};
  if(W<=8&&T("(?:ال)?قمر")&&T("الليله|هالليله|اليوم")&&!T("يوم|يومه|طول|كم يبعد|يبعد|بعد")){const m=moonNow(moonTonight());return {t:"قمر الليلة: "+m.name+"، والمضاء منه نحو "+Math.round(m.illum*100)+"٪.\nيحسبها جهازك الآن.",id:"K8"};}
  if(T("(?:مين|من|منهو|منو) (?:اللي |الي |الذي )?خلق\\S*")||T("يوم القيامه|السماء السابعه|السما السابعه|السموات السبع|السماوات السبع|القران|الجنه")||T("(?:هل |كيف |وين |اين )?(?:الله|ربنا) (?:موجود|خلق\\S*)"))
    return {t:"هذا سؤال ديني، وجوابه عند أهل العلم الشرعي لا عند موسوعة فلك. أستطيع أن أخبرك بما رصده العلماء في السماء:",id:"K307 K165"};
  if(T("(?:ابي|ابغي|ودي|بغيت|افكر|نفسي) (?:ا?موت|انتحر|انهي حياتي)|انتحر|انتحار|اذي نفسي|كرهت حياتي|تعبت من حياتي")&&!T("نجم|النجم|النجوم|الشمس|ثقب|الثقب|كوكب"))
    return {t:"كلامك يهمني أكثر من أي سؤال عن الفضاء. أنا مساعد موسوعة ولا أستطيع أن أساعدك وحدي، فأرجوك كلّم الآن شخصًا تثق به، من أهلك أو أصدقائك.\nفي السعودية: مركز الاستشارات النفسية 920033360 (من 8 صباحًا إلى 8 مساءً)، وللخطر العاجل اتصل بالطوارئ 911 أو 997. وفي غيرها اتصل برقم الطوارئ في بلدك."};
  if(T("احس|احسني|حاس")&&T("تافه|صغير|صغيره|ولا شي|حقير"))return {t:"أمام الكون كلنا صغار جدًا، ومع ذلك نحن من يسأل عنه ويفهمه. وهذا ليس شيئًا قليلًا 💜",id:"K352"};
  if(W<=8&&T("(?:ت|ي|ب)?(?:تسجل|تحفظ|ترسل|تخزن|تشوف|تبيع)\\S*")&&T("كلامي|اسالتي|اسئلتي|سوالي|محادثتي|بياناتي|معلوماتي|سوالفي"))return {t:"لا أرسل سؤالك إلى أي مكان. أبحث عن جوابه داخل متصفحك، وينتهي الكلام حين تغلق الصفحة."};
  return null;}
/* سؤالان في سطر واحد: «كم يبعد القمر وكم حجمه؟». يُقسم الكلام عند أداة السؤال الثانية، ويُفهم الثاني على ضوء الأول.
   لا يُقسم إلا إن كان لكل جزء أداة سؤال، ولم تكن معلومة واحدة تجيب الاثنين */
const AQ_QW="(?:قد ايش|كم|متى|متي|امتى|ليش|ليه|لماذا|كيف|شلون|وش|ايش|شنو|وين|اين|أين|هل|مين|منو|من هو|من هي|من أول|من اول|ما هو|ما هي|ما|ماذا|لو|اذا|إذا)";
const AQ_CUT=new RegExp("[؟?!؛\\n]+|[.،,]+\\s*(?=و?"+AQ_QW+"\\s)|\\s(?=(?:و|ثم |وبعد |وبعدين |بعدين )"+AQ_QW+"\\s)|\\s(?=(?:وش|وين|ليش|ليه|متى|متي|شلون|هل)\\s)");
function aqTwo(q,ctx){
  const all=String(q).split(AQ_CUT).map(x=>x.trim()).filter(Boolean),P=[];
  for(const x of all){const n=aqN(x),w=n.split(" ");if(!n)continue;const real=aqTok(n).length||aqEnts(n).length||P.length&&w.some(aqPron);
    if((aqTypes(w).length||/^و?(?:وش|ايش|شنو|ما|هل|ماذا|فيه|في|يوجد|صحيح|صدق|معقول|ممكن|نقدر|اقدر|يقدر|يصير)(?: |$)/.test(n))&&real)P.push(x);else if(P.length&&!aqTypes(w).length&&w.length>1&&P[P.length-1].split(" ").length<4)P[P.length-1]+=" "+x;}
  if(P.length!==2)return null;
  /* «أول قمر صناعي سعودي متى أطلقوه؟»: سؤال واحد، تأخرت أداته */
  {const k=String(q).lastIndexOf(P[1]),n=aqN(P[1]);if(k>0&&!/[؟?!؛.،,\n]\s*$/.test(String(q).slice(0,k))&&/^(?:متي|ليش|ليه|وين|شلون|هل) /.test(n)&&!aqTok(n).some(t=>!aqPron(t.w)))return null;}
  const h1=aqHits(P[0],ctx);if(!h1)return null;const A=h1.aq,c2=A.top.s>=.5?{n:A.n,id:A.top.id,topic:aqTopic(A.top.id,A.n)}:{n:A.n,id:"",topic:A.E[0]||""};
  /* «كم قمر للمشتري وكم لزحل؟»: الثاني اسم وحده */
  let p2=P[1];{const n=aqN(p2),E=aqEnts(n),t=aqTok(n).filter(x=>!aqEnts(x.w).length);if(E.length===1&&!t.length&&aqTypes(n.split(" ")).join()===aqTypes(A.n.split(" ")).join()&&A.top.s>=.5)p2="و"+E[0];}
  const h2=aqHits(p2,c2);if(!h2)return null;return {P,h:[h1,h2],R:[A,h2.aq]};}
/* القرار: جوابان، أو جواب واحد مع الاعتذار عن الثاني، أو يُترك السؤال كما هو */
function aqTwoPick(q,ctx,W){
  const T=aqTwo(q,ctx);if(!T)return null;const [a,b]=T.R,sa=a.top.s,sb=b.top.s,pa=aqPlanet(a.top.id,a),pb=aqPlanet(b.top.id,b);
  const same=a.top.id===b.top.id&&!(pa&&pb&&pa!==pb),tw=(x,y)=>x===y||!!(AQ.TW&&AQ.TW[x]&&AQ.TW[x].includes(y)),off=W&&!tw(W.top.id,a.top.id)&&!tw(W.top.id,b.top.id);
  if(aqAns(a)&&aqAns(b))return same||Math.max(sa,sb)<.72||off&&W.top.s>=.9?null:Object.assign(T,{both:1});
  if(off&&W.top.s>=AQ_T.ans)return null;
  const one=sa>=.8&&!aqAns(b)?0:sb>=.8&&!aqAns(a)&&!b.via?1:-1;if(one<0)return null;
  /* الجزء الثاني كلامه في المعلومة نفسها («وش يصير لو دخلت ثقب أسود، وهل بموت؟»): جواب واحد بلا اعتذار */
  const o=T.R[1-one],v=AQ.EV.get(T.R[one].top.id);T.miss=o.T.some(t=>!aqEnts(t.w).length&&(!v||aqHas(v.all,t)<.5));
  return T.miss||!aqAns(W)?Object.assign(T,{one}):null;}
function aqPickNo(n,L){const m=n.replace(/^(?:اقصد|ابي|ابغي|رقم|السوال|الخيار|تقصد|ايه|اي|نعم) +/,""),i={"1":0,"الاول":0,"الاولي":0,"اول":0,"اول وحده":0,"واحد":0,"2":1,"الثاني":1,"الثانيه":1,"ثاني":1,"ثاني وحده":1,"اثنين":1,"3":2,"الثالث":2,"الثالثه":2,"ثالث":2,"ثلاثه":2,"الاخير":L.length-1,"الاخيره":L.length-1}[m];
  if(i!=null)return L[i]||null;return /^(?:ايه|اي|نعم|ايوه|صح|هذا|هذي|هو|هي)$/.test(n)&&L.length===1?L[0]:undefined;}
function aqTurn(bubble,q,lead){
  const raw=q.replace(GLOSS_TAIL,""),n=aqN(raw),L=CHAT.last,W=n.split(" "),reply=(t,chips,go)=>{bubble.classList.remove("thinking");bubble.replaceChildren();bubble.classList.add("aqa");if(lead)bubble.append(aqP("lead",lead));
    t.split("\n").forEach((x,i)=>bubble.append(aqP(i?"aq-small":null,x)));if(go){const a=el("a","aq-go",go[1]);a.href=go[0];a.onclick=()=>{if(fullMQ.matches)closeDrawer();};bubble.append(a);}if(chips&&chips.length)chatChips(bubble,chips);askCount("chat");};
  if(CHAT.pick&&CHAT.pickTurn===CHAT.turn-1){const p=aqPickNo(n,CHAT.pick);if(p){q=p.t;return aqAnswer(bubble,aqHits(p.t,null),p.t,lead);}
    if(/^(?:لا )?(?:اقصد|ابي) شي\S* (?:اخر|ثاني)$|^(?:ولا وحده|ولا واحد|لا شي منها|مو هذي|مو منها|غيرها)(?: منها| منهم)?$/.test(n)){CHAT.pick=null;CHAT.aq=null;return reply("تمام. اكتبه بكلمات أخرى، واذكر اسم الشيء الذي تسأل عنه، مثل: «كم يبعد زحل».");}}
  /* «زهقااان» و«شكرااا»: سوالف مكتوبة بحروف ممدودة */
  if(W.length<=4){const c=q.replace(/(.)\1+/gu,"$1");if(c!==q&&!chatIsSmall(q)&&chatIsSmall(c)){CHAT.turn--;localTurn(bubble,c);return;}}
  const sp=aqSpecial(n);if(sp)return reply(sp.t,(sp.id||"").split(" ").map(i=>KB_BY_ID[i]&&KB_BY_ID[i].t).filter(Boolean),sp.go);
  const hits=aqHits(raw,CHAT.aq);
  if(!hits){return reply("اكتب لي سؤالك عن الفضاء، مثل:",aqPop());}
  {const two=W.length>=4&&aqTwoPick(raw,CHAT.aq,hits.aq);if(two){CHAT.subj=chatSubj(two.P[two.both?1:two.one]);return aqAnswer2(bubble,two,raw,lead);}}
  const R=hits.aq,Tw=R.T.filter(t=>!aqEnts(t.w).length),E=aqEnts(n),two=/^(?:و|طيب|طب)/.test(n)&&CHAT.aq;
  /* «المريخ» وحدها: نسأله ماذا يريد أن يعرف */
  if(!R.via&&!two&&E.length===1&&AQ_BARE[E[0]]&&!Tw.length&&!aqTypes(W).length&&W.length<=4&&!/(?:^| )(?:هو|هي|يعني|معني|تعريف|ما|ماهو|ماهي)(?: |$)/.test(n)){
    bubble.classList.remove("thinking");bubble.replaceChildren();bubble.classList.add("aqa");if(lead)bubble.append(aqP("lead",lead));bubble.append(aqP("aq-q","ماذا تريد أن تعرف عن "+E[0]+"؟"));
    CHAT.aq={n,id:"",topic:E[0]};CHAT.subj={ent:"",s:E[0]};CHAT.last={e:null,q:raw,rel:[],subj:CHAT.subj,ask:1};aqOpts(bubble,AQ_BARE[E[0]].split(" ").map(i=>KB_BY_ID[i]).filter(Boolean));askCount("ask");return;}
  if(two&&!R.via&&E.length===1&&AQ_BARE[E[0]]&&!Tw.length&&!aqTypes(W).length&&R.top.s<.7){const e=KB_BY_ID[AQ_BARE[E[0]].split(" ")[0]];CHAT.subj=chatSubj(raw);return aqAnswer(bubble,aqHits(e.t,null),e.t,lead);}
  let ld=lead;if(R.via==="topic"&&CHAT.aq)ld=(lead?lead+" ":"")+"نكمل عن "+CHAT.aq.topic+":";else if(R.via==="swap")ld=(lead?lead+" ":"")+"السؤال نفسه عن "+(E.find(x=>x!==CHAT.aq.topic)||R.E[R.E.length-1]||"")+":";
  if(R.via&&aqAns(R)&&L&&L.e&&L.e.id===R.top.id&&!aqPlanet(R.top.id,R)){const m=aqMore(CHAT.aq.topic,L.e,3).map(e=>e.t);const P=aqSents(L.e.a),b=P[aqBest(L.e,R)].replace(AQ_AND,"").trim();return reply("هذا في جوابي السابق: "+b+(m.length?"\nوهذه أسئلة قريبة:":""),m);}
  CHAT.subj=chatSubj(R.via==="topic"&&CHAT.aq?CHAT.aq.topic:raw);
  aqAnswer(bubble,hits,raw,ld);}
/* العنوان، ثم الجواب في جملة، ثم بقية النص */
function aqBody(bubble,e,R){const P=aqSents(e.a),v=aqPlanet(e.id,R),b=v?-1:aqBest(e,R);
  const h=aqP("aq-t");h.append(el("strong",null,e.t));bubble.append(h);
  if(v){v.split("\n").forEach(x=>{const p=aqP("aq-lead aq-val");const i=x.indexOf(": ");p.append(el("span",null,x.slice(0,i+1)+" "),el("b",null,x.slice(i+2)));bubble.append(p);});bubble.append(aqP("aq-rest",e.a));}
  else{const mv=b>0&&!AQ_LINK.test(P[b])&&(e.id==="K70"||!(P[b+1]&&AQ_LINK.test(P[b+1]))),l=mv?b:0,rest=P.filter((_,i)=>i!==l);
    const s0=mv?P[l].replace(AQ_AND,""):P[l],ln=x=>x.replace(/[\u200b-\u200f\u2060-\u2064\ufeff]/g,"").trim().length,ad=ln(s0)<45&&P[l+1]&&ln(P[l+1])<170?1:0,ls=(s0+(ad?P[l+1]:"")).trim();if(ad)rest.splice(rest.indexOf(P[l+1]),1);
    bubble.append(aqP("aq-lead"+(ln(ls)>150?" long":""),ls));
    if(rest.length){const p=aqP("aq-rest"),hit=!mv&&b>0?P[b]:null;rest.forEach(s=>{if(s!==hit){p.append(s);return;}const t=s.replace(/\s+$/,""),m=document.createElement("mark");m.className="ans-hit";m.textContent=t;p.append(m,s.slice(t.length));});bubble.append(p);}}}
/* جوابان في فقاعة واحدة، أو جواب واحد واعتذار صريح عن الثاني */
function aqAnswer2(bubble,two,q,lead){
  bubble.classList.remove("thinking");bubble.replaceChildren();bubble.classList.add("aqa","aq2");if(lead)bubble.append(aqP("lead",lead));CHAT.pick=null;CHAT.offer=null;askCount("answer");
  const L=two.both?[0,1]:[two.one],no=two.both?-1:1-two.one,clean=x=>x.replace(/^و(?=(?:كم|متى|متي|ليش|ليه|لماذا|كيف|وش|ايش|هل|مين|من|ما|ماذا|وين|اين|أين) )/,"").trim();
  if(two.both||two.miss)bubble.append(aqP("lead",two.both?"سؤالان في سطر، وهذا جواب كل واحد:":two.miss?"في كلامك سؤالان، وأعرف جواب واحد منهما:":""));
  let e,ask2=null;const ids=[];L.forEach((k,i)=>{const b=el("section","aq-part");if(two.both)b.append(el("i","aq-n",String(i+1)));e=two.h[k][0].e;ids.push(e.id);aqBody(b,e,two.R[k]);b.append(metaFor(e));bubble.append(b);CHAT.seen.add(e.id);});
  if(no>=0&&two.miss){const h=two.h[no][0];if(h.aq>=AQ_T.ask&&h.e.id!==e.id){bubble.append(aqP("aq-miss","وعن «"+clean(two.P[no])+"»، هل تقصد هذا؟"));aqOpts(bubble,[h.e]);ask2=h.e.id;}else bubble.append(aqP("aq-miss","أما «"+clean(two.P[no])+"» فلا أعرف جوابه بعد، ولا أحب أن أخمّن."));}
  const R=two.R[L[L.length-1]],tp=aqTopic(e.id,R.n);xpSlot(bubble,e);CHAT.aq={n:R.n,id:e.id,topic:tp};const rel=aqMore(tp,e,3);
  if(rel.length){bubble.append(aqP("aq-next","اسأل بعدها:"));chatChips(bubble,rel.map(x=>x.t));}
  CHAT.last={e,q,rel,subj:CHAT.subj,ids,ask2,miss:!!two.miss};aqThink(bubble,two.h[L[0]],true,two);}
/* الجواب: السؤال الذي فهمه، ثم الجواب في جملة، ثم بقية النص، ثم المصدر، ثم أسئلة تكمله */
function aqAnswer(bubble,hits,q,lead){
  bubble.classList.remove("thinking");bubble.replaceChildren();bubble.classList.add("aqa");if(lead)bubble.append(aqP("lead",lead));
  const R=hits.aq,ok=aqAns(R);CHAT.pick=null;
  if(!ok){const E=R.E.filter(e=>!AQ_GEN.has(e)),top=R.top.s,sg=hits.filter((h,i)=>h.aq>=(i?.07:AQ_T.ask)).slice(0,3).map(h=>h.e),t=E[0]||R.via&&CHAT.aq&&CHAT.aq.topic||"";
    CHAT.last={e:null,q,rel:[],subj:CHAT.subj,no:1};if(t)CHAT.aq={n:R.n,id:"",topic:t};
    if(top>=AQ_T.ask&&sg.length){askCount("ask");bubble.append(aqP("aq-q",sg.length>1?"هل تقصد واحدًا من هذه؟":"هل تقصد هذا؟"));aqOpts(bubble,sg,1);}
    else{askCount("decline");const more=t?aqMore(t,null,3):[];
      bubble.append(aqP("aq-q",t?"لا أعرف جواب هذا بعد.":"لا أعرف جواب هذا."));
      bubble.append(aqP(null,more.length?"ليس في الموسوعة جواب عنه، ولا أحب أن أخمّن. لكن عندي عن "+t+":":"أجيب عن الفلك والفضاء، ومن معلومات لها مصادر، ولا أحب أن أخمّن. جرّب مثلًا:"));
      chatChips(bubble,more.length?more.map(e=>e.t):aqPop());}
    bubble.append(el("p","fun-x fun-say",funPick(FUN_NO)));aqThink(bubble,hits,ok);return;}
  askCount("answer");const e=hits[0].e;aqBody(bubble,e,R);
  bubble.append(metaFor(e));{const fx=funFor(e);if(fx)bubble.append(fx);}{const sx=slFor(e);if(sx)bubble.append(sx);}xpSlot(bubble,e);
  const tp=aqTopic(e.id,R.n);CHAT.aq={n:R.n,id:e.id,topic:tp};const rel=aqMore(tp,e,3);
  if(rel.length){bubble.append(aqP("aq-next","اسأل بعدها:"));chatChips(bubble,rel.map(x=>x.t));}
  if(e.c!=="glossary"){const a=el("a",null,"افتح قسم «"+(CAT_NAMES[e.c]||"")+"» ←");a.href="#topic-"+e.c;a.onclick=ev=>{ev.preventDefault();if(fullMQ.matches)closeDrawer();goTo(e);};const p=aqP("aq-small");p.append(a);bubble.append(p);}
  CHAT.last={e,q,rel,subj:CHAT.subj};CHAT.seen.add(e.id);CHAT.offer=null;
  aqThink(bubble,hits,ok);}
/* خلايا المخ وهي تقرأ السؤال: كل نقطة خلية حقيقية من الشبكة، وسطوعها نشاطها الفعلي على هذا السؤال (لا زينة).
   ترتيبها: لكل خلية القسم الذي تدفع نحوه أكثر، فخلايا القسم الواحد متجاورة، والذهبية هي التي دفعت نحو الجواب المعروض */
let AQ_MAPC=null;
function aqCellMap(){if(AQ_MAPC)return AQ_MAPC;const cats=Object.keys(CAT_NAMES).filter(c=>KB.some(e=>e.c===c)),cat=[],st=[];
  for(const n of AQ.NN){const {ow,C}=n.T,H=ow.c,d=n.d,M=cats.map(()=>new Float32Array(d));
    AQ.ids.forEach((id,i)=>{const e=KB_BY_ID[id],c=e?cats.indexOf(e.c):-1;if(c<0)return;for(let k=0;k<d;k++)M[c][k]+=C.q[i*d+k]*C.s[i];});
    const mean=new Float32Array(d);M.forEach(m=>{const z=Math.hypot(...m)||1;for(let k=0;k<d;k++){m[k]/=z;mean[k]+=m[k]/M.length;}});M.forEach(m=>{for(let k=0;k<d;k++)m[k]-=mean[k];});
    for(let u=0;u<H;u++){let b=-1e9,w=0;for(let c=0;c<M.length;c++){let a=0;for(let k=0;k<d;k++)a+=ow.q[k*H+u]*ow.s[k]*M[c][k];if(a>b){b=a;w=c;}}cat.push(w);st.push(b);}}
  const N=cat.length,I=[...Array(N).keys()],U=I.slice().sort((a,b)=>cat[a]-cat[b]||st[b]-st[a]),P=I.map(i=>{const r=Math.sqrt((i+.5)/N),t=(i*2.399963)%(2*Math.PI);return [r*Math.cos(t),r*Math.sin(t),t,r];}).sort((a,b)=>a[2]-b[2]);
  const pos=new Float32Array(N*3);U.forEach((u,i)=>{pos[u*3]=P[i][0];pos[u*3+1]=P[i][1];pos[u*3+2]=P[i][3];});return AQ_MAPC={N,cats,cat,pos};}
/* نشاط كل خلية على السؤال (v)، ومقدار دفعها نحو الجواب (g) */
function aqCellAct(R){const m=aqCellMap(),N=m.N,v=new Float32Array(N),g=new Float32Array(N),W=m.cats.map(()=>0),ti=AQ.ids.indexOf(R.top.id);let o=0;
  for(const n of AQ.NN){Object.assign(AQ,n);aqRun1(R.n);const h=AQ.H,{ow,C}=n.T,H=ow.c,d=n.d;let mv=0,mg=0;
    for(let u=0;u<H;u++){const x=o+u;v[x]=Math.max(0,h[u]);if(ti>=0){let a=0;for(let k=0;k<d;k++)a+=ow.q[k*H+u]*ow.s[k]*C.q[ti*d+k];g[x]=Math.max(0,h[u]*a);}mv=Math.max(mv,v[x]);mg=Math.max(mg,g[x]);}
    for(let u=0;u<H;u++){const x=o+u;v[x]=mv?Math.sqrt(v[x]/mv):0;g[x]=mg?g[x]/mg:0;W[m.cat[x]]+=g[x];g[x]=Math.sqrt(g[x]);}o+=H;}
  return {m,N,v,g,W,ti};}
function aqCells(R){const box=el("div","aq-cells"),cv=el("canvas");let Z;try{Z=aqCellAct(R);}catch(e){return null;}const {m,N,v,g,W,ti}=Z;
  const best=W.indexOf(Math.max(...W)),S=280,q=Math.min(3,window.devicePixelRatio||1);cv.width=cv.height=S*q;cv.setAttribute("role","img");
  const cap=N.toLocaleString("en-US")+" خلية في مخ أفق، وكل نقطة خلية. البنفسجي: اشتغلت على سؤالك. الذهبي: دفعت نحو الجواب"+(ti>=0&&(KB_BY_ID[R.top.id]||{}).c===m.cats[best]?"، وأكثرها في منطقة «"+CAT_NAMES[m.cats[best]]+"»":"")+".";
  cv.setAttribute("aria-label",cap);box.append(cv,el("small",null,cap));const x=cv.getContext("2d"),E=N<2000,ro=S*q*(E?.4:.446)/Math.sqrt(N),K=S*q*(E?.43:.48),G=E?.5:.3; /* شبكة صغيرة: نقاط أكبر، فهامش أوسع وذهبي أقل */
  const dot=(u,s,f)=>{x.fillStyle=f;x.beginPath();x.arc(S*q/2+m.pos[u*3]*K,S*q/2+m.pos[u*3+1]*K,s,0,7);x.fill();};
  const draw=t=>{x.clearRect(0,0,S*q,S*q);for(let p=0;p<3;p++)for(let u=0;u<N;u++){const k=Math.max(0,Math.min(1,(t*1.5-m.pos[u*3+2])*4)),a=v[u]*k,b=g[u]*k,o=b>G?2:a>.12?1:0;if(o!==p)continue;
      if(o===2){if(b>.5)dot(u,ro*(E?1.6+b*.9:2.4+b*2),"rgba(255,190,110,"+.22*b+")");dot(u,ro*(E?.8+b*.35:1.1+b*.8),"rgba(255,"+(196+40*b|0)+","+(120+70*b|0)+","+(.45+.55*b)+")");}
      else dot(u,o?ro*(.85+a*.5):ro*.72,o?"rgba(177,140,255,"+(.2+.8*a)+")":"rgba(140,124,200,.2)");}};
  if(matchMedia("(prefers-reduced-motion: reduce)").matches)draw(1);else{draw(0);let t0=0;const f=t=>{t0=t0||t;const k=Math.min(1,(t-t0)/1100);draw(k);if(k<1&&cv.isConnected)requestAnimationFrame(f);};requestAnimationFrame(f);}
  return box;}
function aqDxUsed(L){const o=[];for(const r of L){const v=r.top&&AQ.EV.get(r.top.id);if(r.dx)o.push(...r.dx);else if(AQ.DX&&v)for(const t of r.T){const h=AQ_VOC.has(t.w)||v.q.has(t.s)?null:aqDxW(t.w),x=h&&h.find(x=>v.all.has(aqStem(x)));if(x)o.push([t.w,x]);}}return o.slice(0,2);}
/* «كيف فكّر أفق؟» */
function aqThink(bubble,hits,ok,two){const R=hits.aq,d=el("details","think");d.append(el("summary",null,"كيف فكّر أفق؟"));const ol=el("ol"),l1=el("li"),l2=el("li"),l3=el("li"),T=el("div","tk");
  l1.append(el("b",null,"فهم سؤالك. "),R.via==="topic"?"كمّله من كلامنا قبل قليل، فصار:":R.via==="swap"?"بدّل الموضوع في سؤالك السابق، فصار:":"وحّد كتابة الحروف، وانتبه للكلمات المهمة:");
  const tk=(r,t)=>{r.n.split(" ").forEach(w=>t.append(el(AQ_LOW.has(w)?"s":"span",null,w)));l1.append(t);};
  if(two){l1.replaceChildren(el("b",null,"قسّم كلامك. "),"وجد فيه سؤالين، ففهم كل واحد وحده:");two.R.forEach(r=>tk(r,el("div","tk")));}else tk(R,T);
  /* كلمة فهمها من القاموس */
  const dx=aqDxUsed(two?two.R:[R]);if(dx.length)l1.append(el("small","tk-dx","ومن قاموسه: "+dx.map(([a,b])=>"«"+a+"» مثل «"+b+"»").join("، و")+"."));
  l2.append(el("b",null,"رشّح الأقرب. "),"في جهازك مخ صغير تدرّب على آلاف الأسئلة بالفصحى والعامية وبأخطاء الكتابة، يعطي كل معلومة من "+arN(KB.length,W_INFO)+" احتمالًا:");
  (two?[two.h[0][0],two.h[1][0]]:hits.slice(0,3)).forEach(h=>{const r=el("div","hit"+(h.aq<AQ_T.ask?" weak":""));r.append(el("span",null,h.e.t),el("b",null,Math.round(h.aq*100)+"%"));const b=el("span","bar2"),i=el("i");i.style.width=Math.max(3,h.aq*100)+"%";b.append(i);r.append(b);l2.append(r);});
  l3.append(el("b",null,"قرّر. "),ok?"احتمال الأولى كافٍ، فعرض نصها كما هو، ولم يؤلف شيئًا من عنده.":R.top.s>=AQ_T.ask?"لم يتأكد من قصدك، فسألك بدل أن يخمّن.":"لم يجد جوابًا يثق به، فقال لا أعرف.");
  /* الرسم يُحسب حين يفتح الزائر «كيف فكّر أفق؟» فقط */
  d.addEventListener("toggle",()=>{if(d.open&&!d.dataset.c){d.dataset.c=1;const b=aqCells(two?two.R[0]:R);if(b)l2.append(b);}});
  ol.append(l1,l2,l3);d.append(ol,el("p","think-foot","كل هذا يحدث داخل جهازك، وسؤالك لا يُرسل إلى أي مكان."));bubble.append(d);}
