# 2.6 «أفق الذكي» (2 من 3): صفحة «اصنع ذكاءك بنفسك» (#myai). خالد، 12 ديسمبر 2026: «سو الثلاث مع بعض و فكرة الصفحه حلوه ضيفها بعد ابي شي حلو».
#
# نموذج لغوي صغير جدًا يتعلم من الصفر داخل متصفح الزائر، ولا تُحمَّل له أي ملفات:
#   - شبكة عصبية بطبقة مخفية واحدة، على فكرة بنجيو وزملائه (JMLR 2003)، لكن على الحروف: ترى 8 حروف وتخمّن التاسع.
#     كل حرف 16 رقمًا، والطبقة المخفية 160 خلية (tanh)، فيها نحو 27,500 رقم (يتغير قليلًا إن تغيرت حروف الأسئلة).
#   - تتعلم من عناوين معلومات الموسوعة نفسها (KQ، بلا معلومات لوحة الفريق)، بعد حذف التشكيل و«» () ،
#     وترك العناوين التي فيها أرقام أو حروف لاتينية (300 سؤال اليوم).
#   - Adam، 32 مثالًا في كل خطوة، 3,000 خطوة: معدل التعلم 0.01 ثم 0.003 بعد 2,000 ثم 0.001 بعد 2,600.
#     قسناها في Node: تصيب الحرف التالي في نحو 85% من المرات، ونصف كلمات ما تكتبه كلمات حقيقية، في 9 ثوانٍ على حاسوب.
#   - التدريب على دفعات في كل إطار (12 جزءًا من الثانية)، فتبقى الصفحة سريعة الاستجابة، ويتوقف وحده إذا اختفت الصفحة أو تركها الزائر.
#   - الأرقام العشوائية من مولّد ببذرة (mulberry32): المخ رقم 1 يتعلم بالطريقة نفسها في كل جهاز، و«مخ جديد» يغيّر البذرة.
#   - حدثان في GoatCounter، مرة واحدة في كل فتح للموقع: بدأ التدريب، واكتمل (وسطر الخصوصية يذكرهما).
#   - المصادر في MYSRC (ويقرؤها tools/linkcheck.py): ورقة بنجيو، وورقة GPT-3 (175 مليار رقم)، وورقة ريمرز وغورفيتش (أصل «مخ أفق الصغير»،
#     وعدد أرقامه 30,562,589 من ai/mini.json بعد تصغيره). ولا تظهر خانة «مخ أفق الصغير» إن لم يكن موجودًا (MINI_URL فارغ).
#   - بطاقة في الرئيسية تحت «طريقك إلى الفضاء»، ورابط من تجربة «نموذج لغوي صغير» في المختبر. والنسخة الإنجليزية لا تفتحها (enRouteOk).
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)

# ---------- CSS ----------
rep("/* solar system now */\n","""/* 2.6 اصنع ذكاءك بنفسك (#myai): بطاقات المختبر نفسها */
.my-head a{color:var(--accent);text-underline-offset:3px}
.my .lab-note a,.my .lab-res a{color:#ffd796;text-underline-offset:3px}
.my .btn{min-height:44px}
.my-out{display:flex;flex-direction:column;gap:4px;background:rgba(5,3,22,.5);border:1px solid var(--sky-line);border-radius:14px;padding:12px 16px;font-family:var(--f-display);font-size:1.12rem;line-height:1.9;min-height:3.4em;overflow-wrap:anywhere}
.my-out span{display:block}
.my-sub{font-family:var(--f-display);font-size:1rem;margin-top:4px}
.my-tl{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
.my-tl li{display:grid;grid-template-columns:minmax(0,7.5em) minmax(0,1fr);gap:4px 12px;align-items:baseline;border-inline-start:2px solid #7b45ff;padding-inline-start:12px}
.my-tl small{color:var(--sky-muted);font-size:.8rem;line-height:1.6}
.my-tl small b{display:block;color:var(--sky-fg);font-weight:600}
.my-tl span{font-family:var(--f-display);font-size:1.05rem;line-height:1.8;overflow-wrap:anywhere}
.my .m-opt span:first-child{font-family:var(--f-display);font-size:1.15rem}
.my .m-opt span.my-w{font-family:var(--f-body);font-size:.9rem}
.my-five{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.my-five li{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;background:rgba(255,255,255,.05);border:1px solid var(--sky-line);border-radius:12px;padding:10px 14px}
.my-five .my-q{flex:1 1 14em;font-family:var(--f-display);font-size:1.08rem;line-height:1.8;overflow-wrap:anywhere}
.my-tag{font-size:.8rem;line-height:1.6;border-radius:999px;padding:3px 10px;border:1px solid;white-space:nowrap}
.my-tag.new{color:#ffd796;border-color:rgba(255,215,150,.5)}
button.my-tag{color:#4fe3a1;border-color:rgba(79,227,161,.55);background:none;font:inherit;font-size:.8rem;cursor:pointer;min-height:36px}
button.my-tag:hover,button.my-tag:focus-visible{background:rgba(79,227,161,.12)}
.my-scale{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.my-scale div{text-align:center;padding:12px 6px;border-radius:14px;background:var(--surface-2);border:1px solid var(--line)}
.my-scale b{display:block;font-family:var(--f-display);font-size:1.35rem;line-height:1.4;color:var(--fg);white-space:nowrap}
.my bdi{white-space:nowrap}
.my-scale span{display:block;font-size:.8rem;color:var(--muted);line-height:1.6}
.my-src{font-size:.85rem;color:var(--muted);line-height:1.9}
@media (max-width:560px){.my-tl li{grid-template-columns:minmax(0,1fr)}.my-scale div{padding:12px 4px}.my-scale b{font-size:1rem}}

/* solar system now */
""")

# ---------- الصفحة ----------
rep("/* 2.4 هل يكمل الزوار؟","""/* ===== 2.6 اصنع ذكاءك بنفسك (#myai): نموذج لغوي صغير جدًا يتعلم من الصفر داخل المتصفح (التفاصيل في tools/patches/patch130.py) =====
   شبكة بطبقة مخفية على فكرة بنجيو وزملائه (2003)، على الحروف: ترى 8 حروف وتخمّن التاسع. تتعلم من أسئلة الموسوعة نفسها، ولا تُحمَّل أي ملفات.
   ونعدّ حدثين فقط في GoatCounter، مرة في كل فتح للموقع: بدأ التدريب، واكتمل */
const MYSRC={"bg":["https://www.jmlr.org/papers/v3/bengio03a.html","مجلة أبحاث تعلّم الآلة (JMLR): بنجيو وزملاؤه، 2003"],
  "g3":["https://arxiv.org/abs/2005.14165","ورقة GPT-3 من OpenAI، 2020 (arXiv)"],
  "rg":["https://arxiv.org/abs/2004.09813","ريمرز وغورفيتش، 2020: أصل «مخ أفق الصغير» (arXiv)"]};
const MY={C:8,E:16,H:160,B:32,N:3000,LR:[[0,.01],[2000,.003],[2600,.001]],SNAP:[0,100,300,1000,3000],TEMP:[.5,.8,1.2],MINI:30562589,G3:175e9};
const MY_EV={start:"اصنع ذكاءك: بدأ التدريب",done:"اصنع ذكاءك: اكتمل التدريب"},mySent={};
function myCount(k){if(mySent[k]||document.documentElement.lang==="en")return;mySent[k]=1;try{const g=window.goatcounter;if(g&&typeof g.count==="function")g.count({path:"myai-"+k,title:MY_EV[k],event:true});}catch(_){}}
function myRng(a){return ()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296;};}
function myClean(t){return String(t).replace(/[\\u064B-\\u0652\\u0670\\u0640«»()،]/g,"").replace(/\\s+/g," ").trim();}
/* الأسئلة التي يتعلم منها: كل مثال 8 حروف (الرقم 0 في البداية يعني «قبل أول حرف») والحرف الذي بعدها، والرقم 0 بعد آخر حرف يعني «انتهى السؤال» */
function myData(){
  const by=new Map();KQ.forEach(e=>{if(e.custom)return;const t=myClean(e.t);if(/^[\\u0621-\\u064A ؟]+$/.test(t)&&!by.has(t))by.set(t,e);});
  const L=[...by.keys()],chars=["\\n",...[...new Set(L.join(""))].sort()],ix=new Map(chars.map((c,i)=>[c,i])),X=[],Y=[];
  for(const t of L){const ctx=new Array(MY.C).fill(0);for(const ch of t+"\\n"){const y=ix.get(ch);X.push(...ctx);Y.push(y);ctx.shift();ctx.push(y);}}
  return {L,by,chars,ix,X:Int32Array.from(X),Y:Int32Array.from(Y),n:Y.length};}
function myNet(V,seed){
  const {C,E,H}=MY,r=myRng(seed),g=()=>{let u=0;while(!u)u=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*r());};
  const P={emb:new Float32Array(V*E),W1:new Float32Array(C*E*H),b1:new Float32Array(H),W2:new Float32Array(H*V),b2:new Float32Array(V)},s1=(5/3)/Math.sqrt(C*E)*.6;
  for(let i=0;i<P.emb.length;i++)P.emb[i]=g();for(let i=0;i<P.W1.length;i++)P.W1[i]=g()*s1;for(let i=0;i<P.W2.length;i++)P.W2[i]=g()*.01;
  const z=()=>{const o={};for(const k in P)o[k]=new Float32Array(P[k].length);return o;};
  return {V,P,G:z(),M:z(),S:z(),t:0,r,seed,n:Object.values(P).reduce((a,p)=>a+p.length,0),
    x:new Float32Array(C*E),h:new Float32Array(H),p:new Float32Array(V),dh:new Float32Array(H),ctx:new Int32Array(C)};}
/* حساب احتمال كل حرف بعد السياق X[o..o+7]، والنتيجة في net.p */
function myFwd(net,X,o,T){
  const {C,E,H}=MY,{V,P,x,h,p}=net,CE=C*E;
  for(let c=0;c<C;c++){const e=X[o+c]*E;for(let k=0;k<E;k++)x[c*E+k]=P.emb[e+k];}
  h.set(P.b1);for(let a=0;a<CE;a++){const xa=x[a],w=a*H;for(let j=0;j<H;j++)h[j]+=xa*P.W1[w+j];}
  for(let j=0;j<H;j++)h[j]=Math.tanh(h[j]);
  p.set(P.b2);for(let j=0;j<H;j++){const hj=h[j],w=j*V;for(let v=0;v<V;v++)p[v]+=hj*P.W2[w+v];}
  let mx=-1e30;for(let v=0;v<V;v++){p[v]/=T;if(p[v]>mx)mx=p[v];}let s=0;for(let v=0;v<V;v++){p[v]=Math.exp(p[v]-mx);s+=p[v];}for(let v=0;v<V;v++)p[v]/=s;}
/* خطوة تدريب واحدة: 32 مثالًا، ثم تعديل كل الأرقام قليلًا (Adam). ترجع عدد المرات التي أصاب فيها الحرف التالي */
function myStep(net,D,lr){
  const {C,E,H,B}=MY,{V,P,G,x,h,p,dh}=net,CE=C*E;let ok=0;
  for(const k in G)G[k].fill(0);
  for(let b=0;b<B;b++){
    const i=Math.floor(net.r()*D.n),o=i*C,y=D.Y[i];myFwd(net,D.X,o,1);
    let best=0;for(let v=1;v<V;v++)if(p[v]>p[best])best=v;if(best===y)ok++;
    p[y]-=1;for(let v=0;v<V;v++){p[v]/=B;G.b2[v]+=p[v];}
    for(let j=0;j<H;j++){const hj=h[j],w=j*V;let d=0;for(let v=0;v<V;v++){G.W2[w+v]+=hj*p[v];d+=P.W2[w+v]*p[v];}dh[j]=d*(1-hj*hj);G.b1[j]+=dh[j];}
    for(let a=0;a<CE;a++){const xa=x[a],w=a*H;let d=0;for(let j=0;j<H;j++){G.W1[w+j]+=xa*dh[j];d+=P.W1[w+j]*dh[j];}G.emb[D.X[o+(a/E|0)]*E+a%E]+=d;}
  }
  net.t++;const c1=1-Math.pow(.9,net.t),c2=1-Math.pow(.999,net.t);
  for(const k in P){const q=P[k],g=G[k],m=net.M[k],s=net.S[k];for(let i=0;i<q.length;i++){const gi=g[i];m[i]=.9*m[i]+.1*gi;s[i]=.999*s[i]+.001*gi*gi;q[i]-=lr*(m[i]/c1)/(Math.sqrt(s[i]/c2)+1e-8);}}
  return ok;}
/* السياق: آخر 8 حروف من النص (وأصفار قبلها إن كان أقصر) */
function myCtx(net,D,text){const c=net.ctx;c.fill(0);for(const ch of text){c.copyWithin(0,1);c[c.length-1]=D.ix.get(ch);}return c;}
function myProbs(net,D,text,T){myFwd(net,myCtx(net,D,text),0,T);return Array.from(net.p,(p,i)=>({c:D.chars[i],i,p})).sort((a,b)=>b.p-a.p);}
/* يكتب حرفًا بعد حرف حتى يختار «انتهى السؤال» أو يبلغ max حرفًا */
function myWrite(net,D,T,r,pre,max){
  let out=pre||"";const ctx=myCtx(net,D,out);
  for(let i=0;i<(max||70);i++){myFwd(net,ctx,0,T);let u=r(),y=0;for(;y<net.V-1;y++){u-=net.p[y];if(u<=0)break;}
    if(y===0)return {s:out,end:true};out+=D.chars[y];ctx.copyWithin(0,1);ctx[ctx.length-1]=y;}
  return {s:out,end:false};}
function renderMyAI(){
  setNav("lab");
  const D=myData(),still=matchMedia("(prefers-reduced-motion: reduce)").matches,fmt=n=>n.toLocaleString("en-US");
  const letters=D.chars.filter(c=>/[\\u0621-\\u064A]/.test(c)).length,qW=n=>n%100===0?"سؤال":n%100<=10&&n%100>=3?"أسئلة":"سؤالًا";
  let seed=1,net=myNet(D.chars.length,seed),alive=true,raf=0,run=false,acc=null,pts=[],shot=new Map(),act=0,typer=0;
  const ur=myRng(97);
  const src=Object.keys(MYSRC).filter(k=>k!=="rg"||MINI_URL).map(k=>`<a class="src-link" href="${MYSRC[k][0]}" target="_blank" rel="noopener noreferrer">${MYSRC[k][1]}</a>`).join("، ");
  view.innerHTML=`
  <section class="page-head my-head" style="--h:${HUE.ai}"><div class="wrap">
    <span class="kick">تجربة جديدة</span>
    <h1>اصنع ذكاءك بنفسك</h1>
    <p class="muted">درّب <a href="#k-G19">شبكة عصبية</a> صغيرة من الصفر على أسئلة هذه الموسوعة، وشاهدها تتعلم الكتابة حرفًا حرفًا. كل شيء يجري داخل جهازك، ولا يُرسل شيء إلى أي مكان.</p>
  </div></section>
  <section class="wrap lab my">
    <div class="lab-card" id="my-1">
      <div class="step-h"><span class="step-n">1</span><h3>نموذج لا يعرف شيئًا</h3></div>
      <p class="lab-note" id="my-born"></p>
      <div class="hero-stats m-stats" id="my-st0"></div>
      <div class="my-out" id="my-zero"></div>
      <p class="lab-note">حروف عشوائية، لأن كل الحروف عنده متساوية تقريبًا. هيا نعلّمه!</p>
    </div>
    <div class="lab-card" id="my-2">
      <div class="step-h"><span class="step-n">2</span><h3>علّمه من أسئلة الموسوعة</h3></div>
      <p class="lab-note">سيتعلم نموذجك من ${fmt(D.L.length)} ${qW(D.L.length)} من أسئلة هذه الموسوعة، وهي <a href="#k-G93">بيانات تدريبه</a>. في كل خطوة يأخذ ${MY.B} مثالًا: في كل مثال ${MY.C} حروف متتالية من سؤال، فيخمّن الحرف الذي بعدها. ثم يعدّل أرقامه كلها قليلًا ليقترب تخمينه من الحرف الصحيح. هذا هو التعلّم كله: تخمين ثم تصحيح، آلاف المرات.</p>
      <div class="lab-row"><button class="btn btn-accent" id="my-go" type="button"></button><span class="sp"></span><button class="btn btn-ghost" id="my-new" type="button" hidden>نموذج جديد من الصفر</button></div>
      <div class="hero-stats m-stats" id="my-st"></div>
      <div class="lc"><canvas id="my-lc" role="img"></canvas></div>
      <div class="lab-key"><span><i style="background:${LC.line}"></i>نسبة إصابة الحرف التالي</span><span>الخط المتقطع: التخمين العشوائي</span><span>المحور الأفقي: خطوات التدريب</span></div>
      <p class="my-sub">ماذا يكتب الآن؟</p>
      <div class="my-out" id="my-now"></div>
      <p class="my-sub" id="my-tl-h" hidden>كيف تطوّرت كتابته</p>
      <ol class="my-tl" id="my-tl"></ol>
      <div class="lab-res" id="my-fin" hidden aria-live="polite"></div>
    </div>
    <div class="lab-card" id="my-3">
      <div class="step-h"><span class="step-n">3</span><h3>اكتب معه حرفًا حرفًا</h3></div>
      <p class="lab-note">نموذجك لا يكتب السؤال دفعة واحدة: يخمّن الحرف التالي فقط، ثم الذي بعده، وهكذا. ابدأ سؤالًا وانظر أي الحروف يتوقعها، ثم اضغط حرفًا لتضيفه، أو دعه يكمل وحده. و«الجرأة» تغيّر اختياره: الحذر يقوّي الحرف الأرجح، والجرأة تعطي الحروف الأخرى فرصة أكبر.</p>
      <div class="m-ctl">
        <div class="quick m-starts" id="my-starts"></div>
        <form class="m-form" id="my-form"><input id="my-in" type="text" maxlength="40" autocomplete="off" placeholder="أو اكتب بداية من عندك" aria-label="بداية السؤال"><button class="btn btn-ghost" type="submit">ابدأ بها</button></form>
      </div>
      <div class="m-opts"><label>الجرأة <input type="range" id="my-temp" min="0" max="2" step="1" value="1" aria-label="الجرأة"> <b id="my-temp-l">متوازن</b></label></div>
      <p class="m-sent" id="my-sent" aria-live="polite"></p>
      <p class="lab-note m-note" id="my-note"></p>
      <div class="m-pred" id="my-pred"></div>
      <div class="lab-row"><button class="btn btn-ghost" id="my-undo" type="button">تراجع</button><span class="sp"></span><button class="btn btn-ghost" id="my-one" type="button">حرف واحد بالاحتمال</button><button class="btn btn-accent" id="my-auto" type="button">أكمل السؤال</button></div>
    </div>
    <div class="lab-card" id="my-4">
      <div class="step-h"><span class="step-n">4</span><h3>هل يعرف ما يكتب؟</h3></div>
      <p class="lab-note">اطلب منه خمسة أسئلة، وسنبحث عن كل سؤال منها في الموسوعة: هل نسخه كما هو، أم ألّفه من عنده؟</p>
      <div class="lab-row"><button class="btn btn-accent" id="my-five-b" type="button">اكتب خمسة أسئلة</button></div>
      <ul class="my-five" id="my-five"></ul>
      <div class="lab-res" id="my-why" hidden aria-live="polite"></div>
    </div>
    <div class="card" id="my-big">
      <span class="kick">من هنا بدأت النماذج الكبيرة</span>
      <p>عام 2003 نشر الباحث يوشوا بنجيو وزملاؤه فكرة نموذجك هذا: <a class="src-link" href="#k-G96">نموذج لغوي</a> من شبكة عصبية، يحوّل كل كلمة إلى أرقام، ويتعلم أن يخمّن الكلمة التالية. ونموذجك يفعل الشيء نفسه بالحروف. و<bdi>GPT-3</bdi> مثلًا يتعلم المهمة نفسها، تخمين القطعة التالية من النص، لكن بشبكة أكبر بكثير ونصوص أكثر بكثير.</p>
      <div class="my-scale" id="my-scale"></div>
      <p id="my-times"></p>
      ${MINI_URL?`<p>أما «مخ أفق الصغير» في «اسأل أفق» فنوع آخر: لا يكتب شيئًا أبدًا. يحوّل سؤالك إلى أرقام تمثّل معناه، ليختار أفق جوابه من معلومات الموسوعة الموثقة، بنصها ومصدرها.</p>`:""}
      <p class="my-src">المصادر: ${src}</p>
      <div class="row"><button class="btn btn-soft" type="button" id="my-ask">اسأل أفق</button><a class="btn btn-line" href="#lab">جرّب مختبر الذكاء</a></div>
    </div>
  </section>`;
  const LBL="رسم نسبة إصابة نموذجك للحرف التالي في أثناء التدريب",T=()=>MY.TEMP[+$("#my-temp").value],goB=$("#my-go"),newB=$("#my-new"),cv=$("#my-lc");
  const tile=(box,rows)=>{box.replaceChildren();rows.forEach(([b,s])=>{const d=el("div"),sp=el("span");sp.innerHTML=s;d.append(el("b",null,b),sp);box.append(d);});};
  const line=(box,txt,end)=>{const sp=el("span",null,txt+(end?"":"…"));box.append(sp);};
  const lr=()=>{let v=MY.LR[0][1];for(const [at,x] of MY.LR)if(net.t>=at)v=x;return v;};
  const accTxt=()=>acc==null?"—":Math.round(acc*100)+"%";
  function fresh(){
    net=myNet(D.chars.length,seed);acc=null;pts=[];shot=new Map();act=0;run=false;
    $("#my-born").textContent=`هذا نموذجك: ${fmt(net.n)} رقمًا اختيرت عشوائيًا، ولم يقرأ شيئًا بعد. يكتب حرفًا بعد حرف، ويختار كل حرف حسب أرقامه. فماذا يكتب الآن؟`;
    tile($("#my-st0"),[[fmt(net.n),"رقمًا عشوائيًا في نموذجك"],[String(letters),"حرفًا يستطيع كتابتها"],[fmt(D.L.length),qW(D.L.length)+" سيتعلم منها"]]);
    const z=$("#my-zero");z.replaceChildren();const r=myRng(seed*1000);for(let i=0;i<2;i++){const w=myWrite(net,D,1,r,"",44);line(z,w.s,w.end);}
    cv.setAttribute("aria-label",LBL);snap();$("#my-tl").replaceChildren();$("#my-tl-h").hidden=true;$("#my-fin").hidden=true;
    $("#my-now").replaceChildren(...$("#my-zero").cloneNode(true).childNodes);
    tile($("#my-scale"),[[fmt(net.n),"رقمًا في نموذجك"],...(MINI_URL?[[(MY.MINI/1e6).toFixed(1)+" مليون","رقم في «مخ أفق الصغير»"]]:[]),["175 مليار","رقم في <bdi>GPT-3</bdi> عام 2020"]]);
    const k=Math.floor(MY.G3/net.n/1e6);$("#my-times").innerHTML=`أي أن في <bdi>GPT-3</bdi> أرقامًا أكثر مما في نموذجك بأكثر من ${arN(k,["مليون","مليونين","ملايين","مليون"])} مرة.`;
    buttons();stats();draw();paint();$("#my-five").replaceChildren();$("#my-why").hidden=true;
  }
  function buttons(){
    const done=net.t>=MY.N;goB.hidden=done;newB.hidden=!(done||(!run&&net.t>0));
    goB.textContent=run?"⏸ أوقف مؤقتًا":net.t?"▶ أكمل التدريب":"▶ ابدأ التدريب";
  }
  function stats(){const ep=Math.floor(net.t*MY.B/D.n);tile($("#my-st"),[[fmt(net.t),"خطوة من "+fmt(MY.N)],[ep?arN(ep,W_TIME):"0","قرأ كل الأسئلة"],[accTxt(),"يصيب الحرف التالي"]]);}
  /* لقطة من كتابته عند الخطوات 0 و100 و300 و1,000 و3,000 (بذرة ثابتة لكل خطوة) */
  function snap(){if(!MY.SNAP.includes(net.t)||shot.has(net.t))return;const w=myWrite(net,D,MY.TEMP[1],myRng(seed*1000+net.t),"",70);shot.set(net.t,{w,a:accTxt()});
    if(net.t===0)return;const tl=$("#my-tl");tl.replaceChildren();$("#my-tl-h").hidden=false;
    [...shot].forEach(([t,x])=>{const li=el("li"),sm=el("small");sm.append(el("b",null,t?"بعد "+fmt(t)+" خطوة":"قبل التدريب"),t?"يصيب "+x.a:"حروف عشوائية");const sp=el("span",null,x.w.s+(x.w.end?"":"…"));li.append(sm,sp);tl.append(li);});}
  function now(){const b=$("#my-now");b.replaceChildren();const r=myRng(seed*7919+net.t);for(let i=0;i<2;i++){const w=myWrite(net,D,MY.TEMP[1],r,"",70);line(b,w.s,w.end);}}
  function draw(){
    const {g,w,h}=fitCanvas(cv,170),L=34,R=10,Tp=10,Bt=24,pw=w-L-R,ph=h-Tp-Bt,X=t=>L+t/MY.N*pw,Y=a=>Tp+(1-a)*ph;
    g.strokeStyle=LC.grid;g.lineWidth=1;g.fillStyle=LC.txt;g.textAlign="right";g.textBaseline="middle";
    [0,.5,1].forEach(a=>{g.beginPath();g.moveTo(L,Y(a));g.lineTo(w-R,Y(a));g.stroke();g.fillText(Math.round(a*100)+"%",L-6,Y(a));});
    g.textAlign="center";g.textBaseline="top";g.fillText("0",X(0),h-Bt+6);g.fillText(fmt(MY.N),X(MY.N)-14,h-Bt+6);
    g.setLineDash([4,4]);g.strokeStyle=LC.truth;g.beginPath();g.moveTo(L,Y(1/net.V));g.lineTo(w-R,Y(1/net.V));g.stroke();g.setLineDash([]);
    if(pts.length){g.strokeStyle=LC.line;g.lineWidth=2;g.lineJoin="round";g.beginPath();pts.forEach(([t,a],i)=>{i?g.lineTo(X(t),Y(a)):g.moveTo(X(t),Y(a));});g.stroke();
      const [t,a]=pts[pts.length-1];g.fillStyle=LC.mark;g.beginPath();g.arc(X(t),Y(a),4.5,0,7);g.fill();}
  }
  function tick(){
    raf=0;if(!alive||!run)return;const t0=performance.now();
    while(performance.now()-t0<12&&net.t<MY.N){
      const ok=myStep(net,D,lr())/MY.B;acc=acc==null?ok:acc*.95+ok*.05;
      if(net.t%15===0||net.t===MY.N)pts.push([net.t,acc]);
      if(MY.SNAP.includes(net.t))snap();
      if(net.t%150===0){now();if(seq&&!fin&&!typer&&!pred.contains(document.activeElement))paint();}
    }
    act+=performance.now()-t0;stats();draw();
    if(net.t>=MY.N)finish();else raf=requestAnimationFrame(tick);
  }
  function finish(){
    run=false;buttons();now();paint();myCount("done");
    const sec=Math.max(1,Math.round(act/1000)),ep=Math.floor(net.t*MY.B/D.n),f=$("#my-fin");f.replaceChildren();f.hidden=false;
    f.append(el("h3","ok","انتهى التدريب!"),el("p",null,`قرأ نموذجك أسئلة الموسوعة ${arN(ep,W_TIME)} في ${arN(sec,["ثانية واحدة","ثانيتين","ثوانٍ","ثانية"])}، وصار يصيب الحرف التالي في ${accTxt()} من المرات. وكل ما تعلّمه محفوظ في أرقامه نفسها، ${fmt(net.n)} رقمًا تغيّرت قليلًا في كل خطوة. جرّبه الآن في الخطوتين 3 و4.`));
    cv.setAttribute("aria-label",`ارتفعت نسبة إصابة نموذجك للحرف التالي من نحو ${Math.round(100/net.V)}% إلى ${accTxt()} خلال ${fmt(MY.N)} خطوة.`);
  }
  goB.onclick=()=>{if(run){run=false;cancelAnimationFrame(raf);raf=0;buttons();return;}run=true;myCount("start");buttons();raf=requestAnimationFrame(tick);};
  newB.onclick=()=>{cancelAnimationFrame(raf);raf=0;stopType();seed++;seq="";fin=false;fresh();goB.focus();};
  addEventListener("resize",onR);function onR(){if(alive)draw();}
  /* 3: اكتب معه */
  let seq="",fin=false;
  const sent=$("#my-sent"),pred=$("#my-pred"),note=$("#my-note");
  ["ما ","كم ","لماذا ","هل ","كيف "].forEach(w=>{const b=el("button","chip",w.trim());b.type="button";b.onclick=()=>{stopType();seq=w;fin=false;note.textContent="";paint();};$("#my-starts").append(b);});
  $("#my-form").onsubmit=e=>{e.preventDefault();const v=myClean($("#my-in").value),bad=[...v].find(c=>!D.ix.has(c));stopType();
    if(!v)return;if(bad){note.textContent=`لم يرَ نموذجك «${bad}» في أسئلة الموسوعة أبدًا، فلا يعرف ما يأتي بعده. النموذج لا يعرف إلا ما تعلّمه.`;return;}
    seq=v;fin=false;note.textContent="";paint();};
  $("#my-temp").oninput=()=>{$("#my-temp-l").textContent=["حذر","متوازن","جريء"][+$("#my-temp").value];paint();};
  function lab(c){return c==="\\n"?"نهاية السؤال":c===" "?"مسافة":c==="؟"?"؟ علامة السؤال":c;}
  function add(c){if(c==="\\n"||seq.length>=90){fin=true;}else seq+=c;paint();}
  function stopType(){clearInterval(typer);typer=0;}
  function paint(){
    sent.replaceChildren();pred.replaceChildren();
    const btns=["#my-undo","#my-one","#my-auto"].map(q=>$(q));
    if(!seq){sent.append(el("span","m-ph","اختر بداية لتبدأ السؤال…"));btns.forEach(b=>b.disabled=true);return;}
    sent.append(el("span","m-w",seq));if(!fin&&!typer)sent.append(el("span","m-cur","▍"));
    btns[0].disabled=!!typer;btns[1].disabled=btns[2].disabled=fin||!!typer;
    if(fin){const e=D.by.get(seq);note.textContent=e?"هذا السؤال موجود في الموسوعة كما هو: نسخه نموذجك مما قرأ.":"هذا السؤال ليس في الموسوعة: ألّفه نموذجك من عنده، حرفًا حرفًا.";return;}
    if(typer)return;
    const list=myProbs(net,D,seq,T()).slice(0,5);
    const ctxT=seq.slice(-MY.C);pred.append(el("p","lab-note",(seq.length>MY.C?`لا يرى نموذجك إلا آخر ${MY.C} حروف: «${ctxT}».`:`يرى نموذجك ما كتبته: «${ctxT}».`)+" وهذه أرجح الحروف بعدها عنده:"));
    list.forEach(x=>{const b=el("button","m-opt");b.type="button";const s=el("span",x.c.length>1||x.c===" "||x.c==="\\n"?"my-w":null,lab(x.c));
      const bar=el("i");bar.style.width=Math.max(3,x.p*100)+"%";const tr=el("span","m-bar");tr.append(bar);
      b.append(s,tr,el("b",null,(x.p*100).toFixed(x.p<.1?1:0)+"%"));b.setAttribute("aria-label",lab(x.c)+"، "+Math.round(x.p*100)+"%");b.onclick=()=>add(x.c);pred.append(b);});
  }
  $("#my-undo").onclick=()=>{stopType();if(fin)fin=false;else seq=seq.slice(0,-1);note.textContent="";paint();};
  $("#my-one").onclick=()=>{const w=myWrite(net,D,T(),ur,seq,1);if(w.end)fin=true;else seq=w.s;paint();};
  $("#my-auto").onclick=()=>{
    const w=myWrite(net,D,T(),ur,seq,90-seq.length),rest=w.s.slice(seq.length);
    const end=()=>{stopType();seq=w.s;fin=true;paint();};
    if(still||!rest){end();return;}
    let i=0;typer=setInterval(()=>{if(!alive){stopType();return;}seq+=rest[i++];paint();if(i>=rest.length)end();},45);paint();
  };
  /* 4: هل يعرف ما يكتب؟ */
  $("#my-five-b").onclick=()=>{
    const ul=$("#my-five"),why=$("#my-why");ul.replaceChildren();let mine=0;
    for(let i=0;i<5;i++){const w=myWrite(net,D,MY.TEMP[1],ur,"",70),e=w.end&&D.by.get(w.s),li=el("li");li.append(el("span","my-q",w.s+(w.end?"":"…")));
      if(e){const b=el("button","my-tag","موجود في الموسوعة ←");b.type="button";b.onclick=()=>goTo(e);li.append(b);}else{mine++;li.append(el("span","my-tag new","من تأليفه"));}
      ul.append(li);}
    why.replaceChildren();why.hidden=false;
    if(net.t<300){why.append(el("h3","no","ما زال يكتب حروفًا عشوائية"),el("p",null,"درّبه أولًا في الخطوة 2، ثم اطلب منه الأسئلة مرة أخرى."));return;}
    const p1=el("p");p1.innerHTML="تعلّم نموذجك شكل الأسئلة: كيف تبدأ، وأين تأتي «ال»، وأن السؤال ينتهي بعلامة «؟». لكنه لم يتعلم معناها، ولا يعرف أهي صحيحة أم لا. فيكتب كلامًا يبدو مقنعًا وقد يكون بلا معنى. وحين تكتب النماذج الكبيرة كلامًا مقنعًا غير صحيح نسمّي ذلك <a href=\\"#k-G97\\">الهلوسة</a>.";
    why.append(el("h3",mine?"no":"ok",mine?`ألّف ${arN(mine,["سؤالًا واحدًا","سؤالين","أسئلة","سؤالًا"])} من عنده`:"نسخ الأسئلة الخمسة من الموسوعة"),p1,
      el("p",null,"ولهذا لا يكتب «أفق» أجوبته بنموذج يخمّن الكلام: يجيبك بنص المعلومة الموثقة كما هي في الموسوعة، ومعها مصدرها."));
  };
  $("#my-ask").onclick=()=>openDrawer();
  labOff=()=>{alive=false;run=false;cancelAnimationFrame(raf);stopType();removeEventListener("resize",onR);};
  fresh();
}

/* 2.4 هل يكمل الزوار؟""")

rep('  else if(h==="eclipse") renderEclipse();\n','  else if(h==="eclipse") renderEclipse();\n  else if(h==="myai") renderMyAI();\n')

# ---------- بطاقة في الرئيسية، ورابط من تجربة «نموذج لغوي صغير» في المختبر ----------
rep('<span class="link-btn">ابدأ الطريق ←</span></a>\n','<span class="link-btn">ابدأ الطريق ←</span></a>\n    <a class="feat pt-tease" href="#myai"><span class="ic" style="--h:${HUE.ai}">${icon("ai",24)}</span><h3>جديد: اصنع ذكاءك بنفسك</h3><p>درّب شبكة عصبية صغيرة من الصفر داخل متصفحك، وشاهدها تتعلم الكتابة حرفًا حرفًا، ثم اكتشف: هل تعرف ما تكتب؟</p><span class="link-btn">ابدأ التجربة ←</span></a>\n')
rep('<div class="row"><button class="btn btn-soft" type="button" id="m-ask">اسأل أفق</button></div>','<div class="row"><button class="btn btn-soft" type="button" id="m-ask">اسأل أفق</button><a class="btn btn-line" href="#myai">درّب نموذجك بنفسك</a></div>')

# ---------- سطر الخصوصية ----------
rep("وكم مرة ردّ أفق على تحية أو شكر، دون نص الكلام.","وكم مرة ردّ أفق على تحية أو شكر، دون نص الكلام. وفي «اصنع ذكاءك بنفسك» نعدّ كم مرة بدأ تدريب نموذج وكم مرة اكتمل، والتدريب كله يجري في جهازك.")

open(P,'w',encoding='utf-8').write(s)
print('patch130 ok')
