# 2.9 «الكوكب الثامن» (16 ديسمبر 2026): بطلب خالد («روح للأشياء القديمة... وخلها نفس جمال وقوة» إشارة واو، «سوها حبه حبه»).
# أول ترقية: «اصطد كوكبًا» في المختبر صار لها مهمة كاملة في #kepler90: أعد اكتشاف Kepler-90i (2017).
# 1) العمالقة بالعين (h وg)، 2) المتوسطة بالعين بعد إزالة العمالقة (d وe)، 3) خوارزمية BLS مرسومة وهي تبحث: b ثم c ثم إشارة ضعيفة،
# 4) «كن الشبكة العصبية»: ثلاثة مرشحين (نجم ثنائي، Kepler-90i، انخفاض واحد) والزائر يختار، 5) الكشف وملف الكوكب بمصادره.
# البيانات محاكاة بأرقام حقيقية: Cabrera et al. 2014 (arXiv 1310.6248) وShallue & Vanderburg 2018 (arXiv 1712.05044)، وإعلان ناسا/JPL.
# بطاقة في تبويب «اصطد كوكبًا» تفتح المهمة. الحالة في ufuq-k90 (s من 0 إلى 4). صفحة عربية فقط: #kepler90 في الإنجليزية يفتح الرئيسية.
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

CSS_OLD='.lab-cta{display:grid;'
CSS_NEW=r'''/* 2.9: مهمة «الكوكب الثامن» (#kepler90) */
.k90-cta{margin-bottom:16px}
.k90{padding-block:22px 44px;display:flex;flex-direction:column;gap:16px}
.k90-card{color:var(--sky-fg);border:1px solid var(--sky-line);border-radius:18px;padding:18px;background:radial-gradient(80% 120% at 0% 0%,rgba(79,216,255,.10),transparent 60%),radial-gradient(80% 120% at 100% 100%,rgba(140,80,255,.30),transparent 62%),var(--sky-2)}
.k90 h2{font-family:var(--f-display);font-size:1.2rem;margin:0 0 6px;color:var(--sky-fg)}
.k90 h3{font-size:.98rem;margin:0;color:var(--sky-fg)}
.k90-card p{line-height:1.85;margin:0 0 8px}
.k90 .muted,.k90 small{color:var(--sky-muted)}
.k90-target{display:grid;grid-template-columns:auto minmax(0,1fr);gap:16px;align-items:start}
.k90-star{width:58px;height:58px;margin-top:4px;border-radius:50%;background:radial-gradient(circle at 40% 38%,#fffaf0,#ffe09a 40%,#ffad4a 78%);box-shadow:0 0 28px rgba(255,190,90,.55)}
.k90-target .wow-snd{margin-top:10px}
.k90-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;margin:0;padding:0;list-style:none;counter-reset:k}
.k90-steps li{counter-increment:k;font-size:.8rem;text-align:center;padding:7px 2px;border-radius:10px;border:1px solid var(--sky-line);background:var(--sky-2);color:var(--sky-muted)}
.k90-steps li::before{content:counter(k) " · "}
.k90-steps li.on{border-color:#ffd796;color:#ffd796}
.k90-steps li.ok{border-color:#4fe3a1;color:#4fe3a1}
.k90-steps li.ok::before{content:"✓ "}
.k90-roster{display:flex;justify-content:space-between;align-items:flex-end;gap:4px;direction:ltr;padding:10px 0 4px}
.k90-pl{display:flex;flex-direction:column;align-items:center;gap:6px;flex:1;min-width:0}
.k90-pl i{display:block;border-radius:50%;border:1.5px dashed rgba(200,175,255,.45);transition:background .6s,box-shadow .6s,border-color .6s}
.k90-pl b{font:600 .8rem ui-monospace,Menlo,Consolas,monospace;color:var(--sky-muted)}
.k90-pl.got i{border:0;background:radial-gradient(circle at 35% 35%,#efeaff,#9b86e8 72%)}
.k90-pl.got b{color:var(--sky-fg)}
.k90-pl.off i{border-style:dotted;opacity:.45}
.k90-pl.q i{border-color:#ffd796;animation:k90q 1.6s ease-in-out infinite}
.k90-pl.q b{color:#ffd796}
.k90-pl.star8 i{background:radial-gradient(circle at 35% 35%,#fff,#7dffb0 72%);box-shadow:0 0 16px #7dffb0}
.k90-pl.star8 b{color:#7dffb0}
@keyframes k90q{50%{box-shadow:0 0 14px rgba(255,215,150,.75)}}
.k90-cv{display:block;width:100%;direction:ltr;border-radius:12px;background:#07060f;border:1px solid var(--sky-line)}
.k90-cv.tap{cursor:crosshair;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.k90-lbl{font-size:.82rem;color:var(--sky-muted);margin:12px 0 6px}
.k90-say{min-height:1.85em;margin:10px 0 0!important;font-size:.95rem}
.k90-say.hit{color:#4fe3a1}
.k90-say.miss{color:#ff8a94}
.k90-row{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.k90-res{margin-top:12px;padding:12px 14px;border-radius:12px;background:rgba(79,216,255,.07);border:1px solid rgba(79,216,255,.3)}
.k90-cands{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:6px}
.k90-cand{border:1px solid var(--sky-line);border-radius:14px;padding:10px;background:rgba(255,255,255,.03);display:flex;flex-direction:column;gap:6px;transition:border-color .3s,box-shadow .3s,opacity .3s}
.k90-cand .btn{margin-top:4px}
.k90-cand.no{border-color:rgba(255,138,148,.45)}
.k90-cand.no canvas{opacity:.55}
.k90-cand.yes{border-color:#7dffb0;box-shadow:0 0 18px rgba(125,255,176,.35)}
.k90-stamp{font-size:.86rem;color:#ffb3ba;line-height:1.75!important;margin:2px 0 0!important}
.k90-shake{animation:k90sh .4s}
@keyframes k90sh{25%{transform:translateX(-6px)}75%{transform:translateX(6px)}}
.k90-win{text-align:center;background:radial-gradient(70% 90% at 50% 0%,rgba(125,255,176,.16),transparent 65%),radial-gradient(80% 120% at 100% 100%,rgba(140,80,255,.30),transparent 62%),var(--sky-2)}
.k90-win .kick{margin:0;color:#ffd796}
.k90-big{font-family:var(--f-display);font-size:2.2rem!important;font-weight:700;color:#7dffb0;text-shadow:0 0 20px rgba(125,255,176,.5);margin:2px 0 8px!important;direction:ltr;animation:k90in .9s ease both}
@keyframes k90in{from{opacity:0;transform:scale(.85);letter-spacing:.2em}to{opacity:1;transform:none}}
.k90-cmp{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 12px;align-items:center;margin:6px 0 10px;text-align:start}
.k90-cmp svg{width:100%;height:auto;max-height:3.2rem;direction:ltr}
.k90-file ul{margin:8px 0 12px;padding-inline-start:20px;display:flex;flex-direction:column;gap:6px;line-height:1.8}
.k90-src{font-size:.85rem}
.k90-src a{color:var(--sky-accent)}
.k90-file .wow-again{margin-top:12px}
@media (max-width:640px){.k90-cands{grid-template-columns:minmax(0,1fr)}}
@media (max-width:480px){.k90-card{padding:14px}.k90-steps li{font-size:.72rem;padding:6px 1px}.k90-star{width:44px;height:44px}.k90-big{font-size:1.8rem!important}}
@media (prefers-reduced-motion:reduce){.k90-pl.q i,.k90-shake,.k90-big{animation:none}}
'''+CSS_OLD

JS_OLD='function renderLab(){\n'
JS_NEW=r'''/* ---------- 2.9: مهمة «الكوكب الثامن» (#kepler90) ----------
   أعد اكتشاف Kepler-90i كما اكتشفه شالو وفاندربيرغ في 2017. منحنى ضوء محاكى لـ90 يومًا، بأرقام الكواكب الحقيقية:
   الدورات وأوقات العبور ونسب الأقطار من Cabrera et al. 2014 (arXiv 1310.6248، الجدول 3)، وKepler-90i من Shallue & Vanderburg 2018
   (arXiv 1712.05044، الجدول 5). الضجيج 77 جزءًا من المليون (أقل من الحقيقي لأن الأيام 90 لا 4 سنوات)، وأضفنا إنذارين كاذبين للتدريب:
   نجم ثنائي في الخلفية (دورته 11.3 يومًا، كسوف عميق وخفيف بالتناوب) وانخفاض واحد في اليوم 193.3.
   البذرة 20 ثابتة: البحث يجد b ثم c ثم i (قوتها 8.5، وفي البحث الحقيقي 8.7). المراحل في ufuq-k90.s: 0 العمالقة، 1 الصغار، 2 الخوارزمية، 3 المرشحون، 4 وجدته. */
const K90_PL=[ // الاسم، الدورة بالأيام، وقت العبور (BKJD)، مدة العبور بالساعات، نسبة القطرين، القطر بالنسبة للأرض
 ["b",7.008151,137.6906,3.99,.0100,1.31],["c",8.719375,139.5687,4.41,.0091,1.19],["i",14.44912,811.3488,2.80,.00935,1.32],
 ["d",59.73667,158.9656,8.40,.0219,2.87],["e",91.93913,134.3127,9.71,.0203,2.66],["f",124.9144,254.704,10.94,.0220,2.88],
 ["g",210.60697,147.0364,12.593,.0615,8.1],["h",331.60059,140.49631,14.737,.0866,11.3]];
const K90_T0=131.5,K90_DAYS=90,K90_DT=29.4244/1440,K90_N=Math.round(K90_DAYS/K90_DT),K90_SIG=77e-6;
const K90_TXT={
 h:"Kepler-90h، أكبرها: قطره نحو 11 ضعف الأرض، بحجم المشتري تقريبًا. يحجب 0.75% من ضوء النجم، ويدور حوله كل 332 يومًا، على بعد يشبه بعد الأرض عن الشمس.",
 g:"Kepler-90g: عملاق غازي ثانٍ، قطره نحو 8 أضعاف الأرض، ويدور كل 211 يومًا.",
 d:"Kepler-90d: عبر مرتين، وبين العبورين 59.7 يومًا، وهذه سنته. قطره قرابة 3 أضعاف الأرض.",
 e:"Kepler-90e: سنته 92 يومًا، فلم يعبر إلا مرة واحدة في هذه الأيام. قطره قرابة 2.7 ضعف الأرض.",
 b:"Kepler-90b: كوكب صخري تقريبًا بحجم الأرض (1.3 ضعفها)، يدور حول نجمه كل 7 أيام فقط.",
 c:"Kepler-90c: أصغر من b بقليل (1.2 ضعف الأرض)، وسنته 8.7 أيام."};
const K90_ROW=["b","c","i","d","e","f","g","h"],K90_BIG=["h","g"],K90_MID=["d","e"];
const K90_ODD={dip:193.3,txt:"غريب 👀 انخفاض قصير حدث مرة واحدة ولم يتكرر، ولا نعرف كوكبًا يفسّره. احفظه في ذاكرتك."};
function k90Get(){const v=store.get("ufuq-k90",{});return v&&typeof v==="object"?v:{};}
function k90Set(o){store.set("ufuq-k90",Object.assign(k90Get(),o));}
function k90Stage(){return Math.max(0,Math.min(4,+k90Get().s||0));}
/* مثل fitCanvas، لكن بعرض المحتوى داخل البطاقة (بلا الحشو) */
function k90W(cv){const p=cv.parentElement,cs=getComputedStyle(p);return Math.max(240,Math.floor(p.clientWidth-(parseFloat(cs.paddingLeft)||0)-(parseFloat(cs.paddingRight)||0)));}
function k90Fit(cv,h){const w=k90W(cv),d=Math.min(devicePixelRatio||1,2);cv.width=Math.round(w*d);cv.height=Math.round(h*d);cv.style.width=w+"px";cv.style.height=h+"px";const g=cv.getContext("2d");g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,w,h);g.font="11px 'IBM Plex Mono',ui-monospace,monospace";return {g,w,h};}
let k90Mem=null;
function k90Data(){
  if(k90Mem)return k90Mem;
  const R=myRng(20),gs=()=>{let u=0,v=0;while(!u)u=R();while(!v)v=R();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);};
  const N=K90_N,t=new Float64Array(N),n=new Float64Array(N),m={};K90_PL.forEach(p=>m[p[0]]=new Float64Array(N));m.fp=new Float64Array(N);
  for(let i=0;i<N;i++){t[i]=K90_T0+i*K90_DT;n[i]=K90_SIG*gs();}
  for(const [id,P,e,dh,k] of K90_PL){const D=dh/24,dep=k*k;let c=e-Math.ceil((e-K90_T0)/P)*P;
    for(;c<K90_T0+K90_DAYS+1;c+=P){if(c<K90_T0-1)continue;
      for(let i=0;i<N;i++){const x=Math.abs(t[i]-c)/(D/2);if(x<1)m[id][i]+=dep*Math.min(1,(1-x)/Math.max(.08,k*4))*(1.12-.2*x*x)/1.02;}}}
  const box=(c,D,a)=>{for(let i=0;i<N;i++){const x=Math.abs(t[i]-c)/(D/2);if(x<1)m.fp[i]+=a*Math.min(1,(1-x)/.25);}};
  for(let c=136.2;c<K90_T0+91;c+=11.3){box(c,3/24,100e-6);box(c+5.65,3/24,20e-6);}
  box(K90_ODD.dip,3.5/24,380e-6);
  return k90Mem={t,n,m};}
function k90Flux(off){const G=k90Data(),f=Float64Array.from(G.n,v=>1+v);
  for(const id in G.m)if(!off.includes(id)){const a=G.m[id];for(let i=0;i<K90_N;i++)f[i]-=a[i];}return f;}
function k90Centers(id){const p=K90_PL.find(q=>q[0]===id),out=[];let c=p[2]-Math.ceil((p[2]-K90_T0)/p[1])*p[1];
  for(;c<K90_T0+K90_DAYS;c+=p[1])if(c>K90_T0)out.push(c);return out;}
/* BLS عند دورة واحدة: أفضل طور وعرض، وعمق كل عبور على حدة */
function k90At(f,P){const t=k90Data().t,N=t.length,bw=K90_DT;let S=0;for(let i=0;i<N;i++)S+=f[i];
  const srt=Float64Array.from(f).sort(),med=srt[N>>1],dv=Float64Array.from(f,x=>Math.abs(x-med)).sort(),sig=1.4826*dv[N>>1]||1e-9;
  const nb=Math.ceil(P/bw),sum=new Float64Array(nb),cnt=new Int32Array(nb);let ph=0;
  for(let k=0;k<N;k++){let b=(ph/bw)|0;if(b>=nb)b=nb-1;sum[b]+=f[k];cnt[b]++;ph+=bw;if(ph>=P)ph-=P;}
  let B={snr:0,dep:0,D:3*bw,c0:t[0]};
  for(let w=3;w<=8;w++)for(let j=0;j<nb;j++){let s=0,n=0;for(let q=0;q<w;q++){s+=sum[(j+q)%nb];n+=cnt[(j+q)%nb];}
    if(n<2*w||n>=N)continue;const dep=(S-s)/(N-n)-s/n,snr=dep/sig*Math.sqrt(n);if(snr>B.snr)B={snr,dep,D:w*bw,c0:t[0]+(j+w/2)*bw};}
  const deps=[];for(let c=B.c0;c<t[N-1];c+=P){let s=0,n=0;for(let i=0;i<N;i++)if(Math.abs(t[i]-c)<B.D/2){s+=1-f[i];n++;}if(n>=2)deps.push(s/n);}
  return Object.assign(B,{P,deps});}
function k90Who(P){const p=K90_PL.find(q=>Math.abs(q[1]-P)/q[1]<.02);return p?p[0]:"";}
/* منحنى الضوء: صفوف (3 على الجوال)، نقاط باهتة ومتوسط كل 4 ساعات خط */
function k90Curve(cv,f,o){
  const W=k90W(cv),rows=W<520?3:W<900?2:1,rh=rows>1?104:150,{g,w}=k90Fit(cv,rows*rh),span=K90_DAYS/rows,L=8,R=w-8,t=k90Data().t;
  const X=d=>L+(d-K90_T0-o.r*span)/span*(R-L),Y=v=>6+(o.hi-v)/(o.hi-o.lo)*(rh-24);
  for(let r=0;r<rows;r++){o.r=r;g.save();g.translate(0,r*rh);
    if(r){g.strokeStyle=LC.grid;g.beginPath();g.moveTo(0,.5);g.lineTo(w,.5);g.stroke();}
    (o.hl||[]).forEach(z=>{z.c.forEach(c=>{const x=X(c);if(x<L-20||x>R+20)return;g.fillStyle=z.col;g.globalAlpha=.18;g.fillRect(x-Math.max(5,z.D/span*(R-L)/2),2,Math.max(10,z.D/span*(R-L)),rh-20);
      g.globalAlpha=1;g.fillStyle=z.col;g.font="600 12px ui-monospace,Menlo,Consolas,monospace";g.textAlign="center";g.fillText(z.lab,Math.min(R-8,Math.max(L+8,x)),14);});});
    g.fillStyle=LC.pt;g.globalAlpha=.55;
    for(let i=0;i<t.length;i++){const x=X(t[i]);if(x<L||x>R)continue;const v=Math.max(o.lo,Math.min(o.hi,(f[i]-1)*1e6));g.fillRect(x-.6,Y(v)-.6,1.3,1.3);}
    g.globalAlpha=1;g.strokeStyle=LC.line;g.lineWidth=1.4;g.beginPath();let on=false;
    for(let i=0;i+8<=t.length;i+=4){let s=0;for(let q=0;q<8;q++)s+=f[i+q];const x=X(t[i+4]);if(x<L||x>R){on=false;continue;}
      const y=Y(Math.max(o.lo,Math.min(o.hi,(s/8-1)*1e6)));if(on)g.lineTo(x,y);else{g.moveTo(x,y);on=true;}}
    g.stroke();
    g.fillStyle=LC.txt;g.font="10px ui-monospace,Menlo,Consolas,monospace";g.textAlign="center";
    for(let d=0;d<=K90_DAYS;d+=10){const x=X(K90_T0+d);if(x>=L-1&&x<=R+1&&!(r&&d===r*span))g.fillText(String(d),Math.min(R-6,Math.max(L+6,x)),rh-5);}
    g.restore();}
  o.rows=rows;o.rh=rh;o.span=span;o.W=w;return o;}
function k90Tap(cv,o,e){const b=cv.getBoundingClientRect(),x=e.clientX-b.left,y=e.clientY-b.top,r=Math.max(0,Math.min(o.rows-1,Math.floor(y/o.rh)));
  return {T:K90_T0+r*o.span+(x-8)/(o.W-16)*o.span,tol:Math.max(1.2,18/(o.W-16)*o.span)};}
/* رسم الطي: كل العبورات فوق بعض، بالساعات حول منتصف العبور */
function k90Fold(cv,f,B,h,col){const {g,w}=k90Fit(cv,h),t=k90Data().t,H=Math.max(8,B.D*24*3),lo=-Math.max(160,B.dep*1e6*1.9),hi=Math.max(110,B.dep*1e6*.9);
  const X=x=>8+(x+H)/(2*H)*(w-16),Y=v=>6+(hi-v)/(hi-lo)*(h-22),bins=new Float64Array(30),bc=new Int32Array(30);
  g.fillStyle=LC.band;g.fillRect(X(-B.D*12),4,X(B.D*12)-X(-B.D*12),h-18);
  g.strokeStyle=LC.grid;g.beginPath();g.moveTo(8,Y(0));g.lineTo(w-8,Y(0));g.stroke();
  g.fillStyle=LC.pt;g.globalAlpha=.5;
  for(let i=0;i<t.length;i++){let x=((t[i]-B.c0)%B.P+B.P)%B.P;if(x>B.P/2)x-=B.P;x*=24;if(Math.abs(x)>H)continue;
    const v=(f[i]-1)*1e6;g.fillRect(X(x)-.7,Y(Math.max(lo,Math.min(hi,v)))-.7,1.4,1.4);const k=Math.min(29,Math.floor((x+H)/(2*H)*30));bins[k]+=v;bc[k]++;}
  g.globalAlpha=1;g.strokeStyle=col||LC.mark;g.lineWidth=2;g.beginPath();
  for(let k=0;k<30;k++){if(!bc[k])continue;const x=X(-H+(k+.5)*2*H/30),y=Y(Math.max(lo,Math.min(hi,bins[k]/bc[k])));if(k)g.lineTo(x,y);else g.moveTo(x,y);}
  g.stroke();g.fillStyle=LC.txt;g.textAlign="center";g.font="10px ui-monospace,Menlo,Consolas,monospace";
  g.fillText("−"+Math.round(H)+" س",22,h-4);g.fillText("العبور",w/2,h-4);g.fillText("+"+Math.round(H)+" س",w-24,h-4);}
/* أعمدة: عمق كل عبور على حدة */
function k90Bars(cv,B,h){const {g,w}=k90Fit(cv,h),n=B.deps.length,mx=Math.max(200e-6,...B.deps.map(Math.abs)),z=h*.72,bw=(w-16)/n;
  g.strokeStyle=LC.grid;g.beginPath();g.moveTo(8,z);g.lineTo(w-8,z);g.stroke();
  B.deps.forEach((d,i)=>{const bh=d/mx*(z-6);g.fillStyle=d<0?LC.miss:LC.line;g.fillRect(8+i*bw+bw*.18,bh>=0?z-bh:z,bw*.64,Math.max(1.5,Math.abs(bh)));});}
/* مخطط القوة: كل دورة جربتها الخوارزمية وكم قوة إشارتها */
function k90Pgram(cv,st,o){const {g,w,h}=k90Fit(cv,150),P0=1.5,P1=15,mx=14,X=p=>10+(p-P0)/(P1-P0)*(w-20),Y=s=>8+(1-Math.min(s,mx)/mx)*(h-30);
  g.strokeStyle=LC.grid;g.beginPath();g.moveTo(10,Y(0));g.lineTo(w-10,Y(0));g.stroke();
  const line=(s,t,c)=>{g.strokeStyle=c;g.setLineDash([5,4]);g.beginPath();g.moveTo(10,Y(s));g.lineTo(w-10,Y(s));g.stroke();g.setLineDash([]);g.fillStyle=c;g.textAlign="left";g.fillText(t,12,Y(s)-4);};
  line(7.1,"عتبة كبلر 7.1",LC.mark);if(o.five)line(5,"العتبة الجديدة 5",LC.edge);
  g.strokeStyle=LC.line;g.lineWidth=1.3;g.beginPath();for(let i=0;i<st.i;i++){const x=X(st.periods[i]),y=Y(st.power[i]);if(i)g.lineTo(x,y);else g.moveTo(x,y);}g.stroke();
  if(st.i<st.periods.length){g.fillStyle=LC.edge;g.fillRect(X(st.periods[st.i-1]||P0)-1,8,2,h-30);}
  (o.pk||[]).forEach(([p,s,lab,c])=>{g.strokeStyle=c;g.lineWidth=2;g.beginPath();g.arc(X(p),Y(s),7,0,7);g.stroke();g.fillStyle=c;g.textAlign="center";g.font="600 11px ui-monospace,Menlo,Consolas,monospace";g.fillText(lab,X(p),Math.max(10,Y(s)-11));});
  g.fillStyle=LC.txt;g.font="10px ui-monospace,Menlo,Consolas,monospace";g.textAlign="center";
  for(let p=4;p<=14;p+=2)g.fillText(String(p),X(p),h-8);g.textAlign="left";g.fillText("الدورة (يوم) →",10,h-8);}
let k90Au=null;
function k90Ping(up){if(!k90Au)return;try{const c=k90Au,o=c.createOscillator(),v=c.createGain(),n=c.currentTime;o.type="sine";
  o.frequency.setValueAtTime(up?660:300,n);o.frequency.exponentialRampToValueAtTime(up?1320:200,n+.18);v.gain.setValueAtTime(.0001,n);v.gain.exponentialRampToValueAtTime(.12,n+.02);v.gain.exponentialRampToValueAtTime(.0001,n+.35);
  o.connect(v);v.connect(c.destination);o.start(n);o.stop(n+.4);}catch(_){}}
function renderK90(){
  setNav("lab");const still=eggStill();
  view.innerHTML=`<section class="page-head" style="--h:${HUE.ai}"><div class="wrap"><div class="crumb"><a href="#lab">المختبر</a> / الكوكب الثامن</div><span class="kick">مهمة حقيقية · من بيانات تلسكوب كبلر</span><h1>الكوكب الثامن</h1><p class="muted">في 2017 فحص ذكاء اصطناعي بيانات قديمة لتلسكوب كبلر، فوجد كوكبًا ظل مختبئًا فيها سنوات: Kepler-90i. هنا تعيد الاكتشاف بنفسك، خطوة بعد خطوة، كما فعل الباحثون.</p></div></section><section class="wrap narrow k90" id="k90"></section>`;
  const box=$("#k90"),S=()=>k90Stage();let raf=0,timers=[];
  stopStars=()=>{cancelAnimationFrame(raf);timers.forEach(clearTimeout);if(k90Au){try{k90Au.close();}catch(_){}k90Au=null;}};
  /* النجم والمراحل والكواكب */
  const tg=el("div","k90-card k90-target"),star=el("div","k90-star"),ti=el("div");star.setAttribute("aria-hidden","true");
  ti.innerHTML='<h2>الهدف: النجم Kepler-90</h2><p class="muted" style="margin:0">نجم شبيه بالشمس في كوكبة التنين، على بعد 2,545 سنة ضوئية. راقب كبلر ضوءه أربع سنوات، وكلما مرّ كوكب أمامه خفت ضوؤه قليلًا. لديك هنا 90 يومًا من ضوئه.</p>';
  const snd=el("button","wow-snd","🔈 الصوت");snd.type="button";snd.setAttribute("aria-pressed","false");
  snd.onclick=()=>{const on=!k90Au;if(on){const C=window.AudioContext||window.webkitAudioContext;if(!C){toast("الصوت غير متاح في هذا المتصفح.");return;}try{k90Au=new C();}catch(_){toast("الصوت غير متاح في هذا المتصفح.");return;}k90Ping(true);}
    else{try{k90Au.close();}catch(_){}k90Au=null;}snd.setAttribute("aria-pressed",String(on));snd.textContent=on?"🔊 الصوت":"🔈 الصوت";};
  ti.append(snd);tg.append(star,ti);
  const steps=el("ol","k90-steps");["العمالقة","الصغار","الخوارزمية","المرشحون"].forEach(x=>steps.append(el("li",null,x)));
  const ros=el("div","k90-roster");ros.setAttribute("aria-label","كواكب Kepler-90");
  K90_ROW.forEach(id=>{const p=K90_PL.find(q=>q[0]===id),d=el("div","k90-pl"),c=el("i"),sz=Math.round(10+Math.sqrt(p[5])*9);c.style.width=c.style.height=sz+"px";d.dataset.id=id;d.append(c,el("b",null,id));ros.append(d);});
  const rosCard=el("div","k90-card");rosCard.append(el("h2",null,"الكواكب التي وجدتها"),ros,el("p","muted k90-rnote"));
  box.append(tg,steps,rosCard);
  const found=new Set();
  function paintRos(){const s=S();
    steps.querySelectorAll("li").forEach((li,i)=>{li.className=i<s?"ok":i===s?"on":"";});
    ros.querySelectorAll(".k90-pl").forEach(d=>{const id=d.dataset.id;d.className="k90-pl"+(found.has(id)?(id==="i"?" got star8":" got"):"")+(id==="f"&&s>=2?" off":"")+(id==="i"&&!found.has(id)&&s>=3?" q":"");
      d.querySelector("b").textContent=id==="i"&&!found.has(id)?(s>=3?"؟":"·"):id;d.title=id==="i"&&!found.has(id)?"":"Kepler-90"+id;});
    rosCard.querySelector(".k90-rnote").textContent=found.size>=8||s>=4?"ثمانية كواكب، مثل مجموعتنا الشمسية بالضبط.":
      s>=2?`وجدت ${found.size} من 7 كواكب كانت معروفة قبل 2017. أما f فسنته 125 يومًا، ولم يمر أمام النجم في هذه الأيام.`:
      "عُرفت سبعة كواكب قبل 2017. ابدأ بالأكبر.";}
  const stageBox=el("div");box.append(stageBox);
  function seed(){found.clear();const s=S();if(s>=1)K90_BIG.forEach(x=>found.add(x));if(s>=2)K90_MID.forEach(x=>found.add(x));if(s>=3){found.add("b");found.add("c");}if(s>=4)found.add("i");}
  function go(s){k90Set({s});cancelAnimationFrame(raf);seed();paintRos();draw();
    if(s>0)timers.push(setTimeout(()=>{const h=stageBox.querySelector("h2");if(h&&h.scrollIntoView)h.scrollIntoView({behavior:still?"auto":"smooth",block:"start"});},60));}
  function draw(){stageBox.innerHTML="";const s=S();
    if(s<=1)stageEye(s);else if(s===2)stageAlgo();else if(s===3)stageCands();else stageWin();}
  /* المرحلتان 1 و2: بعينك */
  function stageEye(s){
    const big=s===0,want=big?K90_BIG:K90_MID,off=big?[]:K90_BIG,f=k90Flux(off),c=el("div","k90-card");
    c.append(el("h2",null,big?"المرحلة 1: العمالقة":"المرحلة 2: الكواكب المتوسطة"),
      el("p",null,big?"هذا ضوء النجم يومًا بعد يوم. حين يمر كوكب أمامه يحجب جزءًا من الضوء، فينخفض الخط. أين أكبر انخفاضين؟ انقر على كل منهما.":
        "أزلنا العملاقين من البيانات وكبّرنا الصورة، فظهر ما هو أصغر. هنا كوكبان: أحدهما عبر مرتين، والآخر مرة واحدة. انقر عليهما."));
    const cv=el("canvas","k90-cv tap");cv.setAttribute("role","img");cv.setAttribute("aria-label","منحنى ضوء النجم Kepler-90 على مدى 90 يومًا");
    const say=el("p","k90-say");say.setAttribute("role","status");const hint=el("button","btn btn-ghost","أين أبحث؟");hint.type="button";
    const row=el("div","k90-row");row.append(hint);c.append(cv,say,row);stageBox.append(c);
    const got=new Set(want.filter(x=>found.has(x)));let o,miss=0;
    const hl=()=>[...got].map(id=>({c:k90Centers(id),D:K90_PL.find(q=>q[0]===id)[3]/24,col:LC.hit,lab:id}));
    const paint=()=>{o=k90Curve(cv,f,big?{lo:-8600,hi:900,hl:hl()}:{lo:-720,hi:330,hl:hl()});};paint();
    const ro=new ResizeObserver(()=>paint());ro.observe(c);const prev=stopStars;stopStars=()=>{ro.disconnect();prev();};
    cv.addEventListener("click",e=>{const {T,tol}=k90Tap(cv,o,e);let best=null;
      for(const id of K90_ROW)for(const cc of k90Centers(id)){const d=Math.abs(cc-T);if(d<tol&&(!best||d<best.d))best={id,d};}
      if(!big&&Math.abs(K90_ODD.dip-T)<tol&&(!best||Math.abs(K90_ODD.dip-T)<best.d)){say.className="k90-say";say.textContent=K90_ODD.txt;return;}
      if(best&&want.includes(best.id)){if(got.has(best.id)){say.className="k90-say";say.textContent="وجدت هذا من قبل ✓";return;}
        got.add(best.id);found.add(best.id);paint();paintRos();say.className="k90-say hit";say.textContent="✓ "+K90_TXT[best.id];k90Ping(true);
        if(got.size===want.length){const nx=el("button","btn btn-accent",big?"التالي: الكواكب الأصغر ←":"التالي: ما لا تراه العين ←");nx.type="button";nx.onclick=()=>go(s+1);row.prepend(nx);hint.remove();}
        return;}
      if(best&&big&&K90_MID.includes(best.id)){say.className="k90-say";say.textContent="عيناك حادتان 👀 هنا انخفاض صغير فعلًا، وسنعود إليه بعد قليل. ابحث عن الأكبر.";return;}
      miss++;say.className="k90-say miss";say.textContent=miss>2?"هذا ضجيج: ضوء النجم يرتجف قليلًا من تلقاء نفسه. اضغط «أين أبحث؟» إن أردت تلميحًا.":"هذا ضجيج، لا كوكب. ابحث عن انخفاض واضح.";k90Ping(false);});
    hint.onclick=()=>{const id=want.find(x=>!got.has(x));if(!id)return;const d=k90Centers(id)[0]-K90_T0;
      say.className="k90-say";say.textContent=`جرّب قرب اليوم ${Math.round(d/5)*5}. ${big?"انخفاض عميق وطويل.":"انخفاض صغير يدوم ساعات."}`;};}
  /* المرحلة 3: الخوارزمية */
  function stageAlgo(){
    const c=el("div","k90-card");
    c.append(el("h2",null,"المرحلة 3: ما لا تراه العين"),
      el("p",null,"أزلنا الأربعة التي وجدتها. الباقي كواكب صغيرة بحجم الأرض، انخفاضها أصغر من ارتجاف النجم نفسه، فلا تراها العين. هنا يعمل البرنامج: يجرّب آلاف الدورات، ولكل دورة يطوي الأيام فوق بعضها ويرى هل يتكرر انخفاض بانتظام. (اسم الطريقة BLS)"));
    const pc=el("canvas","k90-cv");pc.setAttribute("role","img");pc.setAttribute("aria-label","قوة الإشارة لكل دورة جربتها الخوارزمية");
    const fl=el("div","k90-lbl","الأيام مطوية فوق بعضها على أقوى دورة:"),fc=el("canvas","k90-cv");fc.setAttribute("aria-hidden","true");
    const res=el("div","k90-res");res.setAttribute("role","status");res.hidden=true;const row=el("div","k90-row"),runB=el("button","btn btn-accent","شغّل البحث");runB.type="button";
    row.append(runB);c.append(el("div","k90-lbl","كل دورة جرّبتها الخوارزمية، وقوة إشارتها:"),pc,fl,fc,res,row);stageBox.append(c);
    fl.hidden=fc.hidden=true;
    let removed=[...K90_BIG,...K90_MID],round=0,st=null,f=null;
    const empty={i:0,periods:[1.5],power:[0]};k90Pgram(pc,empty,{});
    function finish(){const b=st.best,id=k90Who(b.P),B=k90At(f,b.P);fl.hidden=fc.hidden=false;k90Fold(fc,f,B,130,id==="i"?"#7dffb0":LC.mark);
      if(round<2){found.add(id);paintRos();k90Ping(true);
        res.innerHTML=`<p style="margin:0">أقوى إشارة: <b>كل ${b.P.toFixed(2)} أيام</b> يخفت النجم ${Math.round(b.depth*1e6)} جزءًا من المليون، وقوتها <b>${b.snr.toFixed(1)}</b> (أي أنها أقوى من الضجيج ${b.snr.toFixed(1)} مرة).</p><p style="margin:6px 0 0;color:#4fe3a1">✓ ${K90_TXT[id]}</p>`;
        res.hidden=false;runB.textContent=round===0?"احذفه وابحث عن غيره ←":"احذفه أيضًا وابحث ←";runB.disabled=false;
        runB.onclick=()=>{removed.push(id);round++;run();};}
      else{const pk=[[5.647,"أ"],[b.P,"ب"],[12.001,"ج"]].map(([p,l])=>{let k=0;st.periods.forEach((q,j)=>{if(Math.abs(q-p)<Math.abs(st.periods[k]-p))k=j;});return [st.periods[k],st.power[k],l,LC.edge];});
        k90Pgram(pc,st,{five:true,pk});
        res.innerHTML=`<p style="margin:0">بقي شيء: كل <b>${b.P.toFixed(2)} يومًا</b> انخفاض صغير، قوته <b>${b.snr.toFixed(1)}</b> فقط. هو فوق خط كبلر، لكن بالكاد، والإشارات بهذا الضعف أكثرها كاذب.</p><p style="margin:6px 0 0">وفي 2017 خفّض الباحثون العتبة إلى <b>5</b> حتى لا يفوتهم شيء، فظهرت لهم مئات الإشارات الضعيفة. وهنا فوق الخط الجديد ثلاثة مرشحين: أ وب وج، وواحد منهم فقط كوكب.</p>`;
        res.hidden=false;runB.textContent="افحص المرشحين الثلاثة ←";runB.disabled=false;runB.onclick=()=>go(3);}}
    function run(){runB.disabled=true;res.hidden=true;f=k90Flux(removed);const star={t:k90Data().t,f};st=blsInit(star);
      if(still){while(!blsStep(star,st,400));k90Pgram(pc,st,{});finish();return;}
      const step=()=>{if(!pc.isConnected)return;const done=blsStep(star,st,90);k90Pgram(pc,st,{});if(done)finish();else raf=requestAnimationFrame(step);};raf=requestAnimationFrame(step);}
    runB.onclick=run;}
  /* المرحلة 4: كن الشبكة العصبية */
  function stageCands(){
    const c=el("div","k90-card"),f=k90Flux([...K90_BIG,...K90_MID,"b","c"]);
    c.append(el("h2",null,"المرحلة 4: كن أنت الشبكة العصبية"),
      el("p",null,"لا يستطيع إنسان أن يفحص مئات الإشارات بيده، فدرّب الباحثون شبكة عصبية على 15,000 إشارة فحصها الفلكيون قبلهم، فصارت تميّز الكوكب الحقيقي من الإنذار الكاذب بدقة 96%. والآن دورك: أي المرشحين كوكب؟"),
      el("p","muted","تحت كل مرشح: الأيام مطوية على دورته، وتحتها عمود لكل عبور على حدة. الكوكب يحجب القدر نفسه من الضوء تقريبًا في كل مرة."));
    const grid=el("div","k90-cands"),say=el("p","k90-say");say.setAttribute("role","status");c.append(grid,say);stageBox.append(c);
    const cands=[["أ",5.647,"eb"],["ب",14.4445,"i"],["ج",12.001,"one"]].map(([l,P,k])=>{const B=k90At(f,P);return {l,k,B};});
    const why={eb:"ليس كوكبًا ✗ انظر إلى الأعمدة: عميق ثم خفيف ثم عميق، بالتناوب. هذان نجمان يدوران حول بعضهما ويكسف كل منهما الآخر (نجم ثنائي بعيد خلف Kepler-90). الكوكب لا يفعل ذلك.",
      one:"ليس كوكبًا ✗ قوة الإشارة كلها آتية من عمود واحد عميق، والباقي قريب من الصفر. هذا شيء حدث مرة واحدة (كخلل في الجهاز)، أما الكوكب فيعود في كل دورة."};
    const paints=[];
    cands.forEach(o=>{const d=el("div","k90-cand"),fc=el("canvas","k90-cv"),bc=el("canvas","k90-cv"),pick=el("button","btn btn-line","هذا كوكب");
      fc.setAttribute("aria-hidden","true");bc.setAttribute("aria-hidden","true");pick.type="button";
      d.append(el("h3",null,`المرشح ${o.l} · كل ${o.B.P.toFixed(2)} يوم`),fc,el("small",null,`كل عبور على حدة (${o.B.deps.length}):`),bc,pick);grid.append(d);
      paints.push(()=>{k90Fold(fc,f,o.B,96,LC.mark);k90Bars(bc,o.B,54);});
      pick.onclick=()=>{if(o.k==="i"){d.classList.add("yes");k90Ping(true);found.add("i");go(4);return;}
        k90Ping(false);d.classList.add("no");if(!still){d.classList.remove("k90-shake");void d.offsetWidth;d.classList.add("k90-shake");}
        pick.remove();if(!d.querySelector(".k90-stamp"))d.append(el("p","k90-stamp",why[o.k]));say.className="k90-say";say.textContent="ليس هذا. جرّب مرشحًا آخر.";};});
    const pa=()=>paints.forEach(p=>p());pa();const ro=new ResizeObserver(pa);ro.observe(grid);const prev=stopStars;stopStars=()=>{ro.disconnect();prev();};}
  /* وجدته */
  function stageWin(){
    const c=el("div","k90-card k90-win"),f=k90Flux([...K90_BIG,...K90_MID,"b","c"]),B=k90At(f,14.4445),sr={t:k90Data().t,f},st=blsInit(sr);while(!blsStep(sr,st,500));
    c.append(el("p","kick","المرشح ب · كل 14.4 يومًا"),el("p","k90-big","Kepler-90i"),
      el("p",null,"وجدته! هذا هو الكوكب الثامن. في 14 ديسمبر 2017 أعلنت ناسا اكتشافه، فصار Kepler-90 أول نظام نعرفه فيه ثمانية كواكب، مثل مجموعتنا الشمسية. وقد وجدته بالطريقة نفسها: عينك للكبار، والخوارزمية للصغار، ثم عقل يميّز الحقيقي من الكاذب."));
    const fc=el("canvas","k90-cv");fc.setAttribute("aria-hidden","true");c.append(fc);
    /* المقارنة بالمجموعة الشمسية، بنفس المقياس */
    const sun=[["عطارد",.38],["الزهرة",.95],["الأرض",1],["المريخ",.53],["المشتري",11.2],["زحل",9.45],["أورانوس",4],["نبتون",3.88]];
    const k=K90_ROW.map(id=>[id,K90_PL.find(q=>q[0]===id)[5]]);
    const svgRow=(a,col)=>{let x=10,out="";a.forEach(([n,r])=>{const R=Math.max(1.6,r*2.2);out+=`<circle cx="${x+R}" cy="28" r="${R}" fill="${col}"/>`;x+=2*R+8;});return `<svg viewBox="0 0 ${x+4} 56" aria-hidden="true">${out}</svg>`;};
    const cmp=el("div","k90-cmp");cmp.innerHTML=`<small>Kepler-90</small>${svgRow(k,"#9b86e8")}<small>شمسنا</small>${svgRow(sun,"#ffd796")}`;
    c.append(el("div","k90-lbl","ثمانية مقابل ثمانية، بالمقياس نفسه (الأحجام فقط، لا المسافات):"),cmp,
      el("p","muted","والفرق أن كواكب Kepler-90 الثمانية محشورة كلها قرب نجمها، وأبعدها (h) يدور على بعد يشبه بعد الأرض عن الشمس."));
    const file=el("div","k90-card k90-file");file.innerHTML=`<h2>ملف Kepler-90i</h2><ul>
<li>يدور حول نجمه كل <b>14.4</b> يومًا.</li>
<li>أكبر من الأرض بنحو <b>30%</b>، وصخري غالبًا.</li>
<li>حار جدًا: حرارة سطحه يُعتقد أنها فوق <b>420°م</b> (800°ف)، مثل عطارد.</li>
<li>على بعد <b>2,545</b> سنة ضوئية، في كوكبة التنين.</li>
<li>اكتشفه كريستوفر شالو (مهندس في قوقل) وأندرو فاندربيرغ (فلكي في جامعة تكساس) بشبكة عصبية فحصت <b>670</b> نظامًا.</li>
<li>قوة إشارته في بحثهما <b>8.7</b>، وعندك <b>${st.best.snr.toFixed(1)}</b>.</li></ul>
<p class="muted k90-src">البيانات هنا محاكاة: الكواكب الثمانية بدوراتها وأحجامها وأوقات عبورها الحقيقية، والضجيج أقل من الحقيقي لأن لديك 90 يومًا لا 4 سنوات، والمرشحان أ وج إنذاران كاذبان من النوع الذي تعلّمت الشبكة رفضه، أضفناهما للتدريب.</p>
<p class="k90-src">المصادر: <a href="https://www.jpl.nasa.gov/news/artificial-intelligence-nasa-data-used-to-discover-eighth-planet-circling-distant-star/" target="_blank" rel="noopener">إعلان ناسا (JPL)</a> · <a href="https://science.nasa.gov/universe/exoplanets/discovery-of-eight-planets-makes-alien-system-the-first-to-tie-with-our-solar-system/" target="_blank" rel="noopener">ناسا للعلوم</a> · <a href="https://arxiv.org/abs/1712.05044" target="_blank" rel="noopener">بحث شالو وفاندربيرغ</a> · <a href="https://arxiv.org/abs/1310.6248" target="_blank" rel="noopener">أرقام الكواكب (Cabrera وزملاؤه)</a></p>`;
    const acts=el("div","k90-row"),sh=el("button","btn btn-accent","تحدَّ أصحابك");sh.type="button";
    sh.onclick=async()=>{const text="وجدت كوكبًا مخفيًا في بيانات تلسكوب كبلر، كما وجده الذكاء الاصطناعي في 2017 🪐 هل تستطيع أنت؟",url=SITE+"#kepler90";
      if(navigator.share){try{await navigator.share({title:"الكوكب الثامن · أفق الذكاء",text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
      try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا التحدي، الصقه لأصحابك.");}catch(_){toast("تعذّر النسخ.");}};
    acts.append(sh);const e=KB_BY_ID.K172;if(e){const b=el("button","btn btn-ghost","قصة الاكتشاف في الموسوعة ←");b.type="button";b.onclick=()=>goTo(e);acts.append(b);}
    const lab=el("a","btn btn-ghost","ارجع للمختبر");lab.href="#lab";acts.append(lab);
    const again=el("button","wow-again","العبها من البداية");again.type="button";again.onclick=()=>{go(0);window.scrollTo(0,0);};
    file.append(acts,again);stageBox.append(c,file);
    const pa=()=>k90Fold(fc,f,B,120,"#7dffb0");pa();const ro=new ResizeObserver(pa);ro.observe(c);const prev=stopStars;stopStars=()=>{ro.disconnect();prev();};}
  seed();paintRos();draw();}
function k90Cta(){const s=k90Stage(),a=el("a","lab-cta k90-cta");a.href="#kepler90";
  a.innerHTML=`<div><span class="kick">${s>=4?"✦ أنجزت المهمة":"مهمة حقيقية · جديد"}</span><h3>الكوكب الثامن</h3><p>في 2017 وجد ذكاء اصطناعي كوكبًا مختبئًا في بيانات تلسكوب كبلر. أعد الاكتشاف بنفسك، من أكبر الكواكب إلى أصغرها.</p><span class="link-btn">${s>=4?"العبها مرة ثانية ←":s>0?"أكمل المهمة ←":"ابدأ المهمة ←"}</span></div><svg class="mini-lc" viewBox="0 0 240 60" aria-hidden="true"><circle cx="22" cy="30" r="13" fill="#ffd27a"/>${K90_ROW.map((id,i)=>{const r=Math.max(2,Math.sqrt(K90_PL.find(q=>q[0]===id)[5])*2.6);return `<circle cx="${48+i*24}" cy="30" r="${r}" fill="${id==="i"?"#7dffb0":"#9b86e8"}"${id==="i"?' stroke="#7dffb0" stroke-dasharray="2 2"':""}/>`;}).join("")}</svg>`;
  return a;}
'''+JS_OLD

CTA_OLD='h-story").onclick=()=>goTo(KB_BY_ID.K172);\n'
CTA_NEW=CTA_OLD+'  $("#x-hunt").prepend(k90Cta()); /* 2.9: باب مهمة «الكوكب الثامن» */\n'

ROUTE_OLD='  else if(h==="wow") renderWow();'
ROUTE_NEW='  else if(h==="kepler90") renderK90(); /* 2.9: مهمة «الكوكب الثامن» */\n'+ROUTE_OLD

VER_OLD='الإصدار 2.8 · آخر تحديث 15 ديسمبر 2026'
VER_NEW='الإصدار 2.9 · آخر تحديث 16 ديسمبر 2026'

CL_OLD=' {v:"2.8",date:"2026-12-15",title:"من يسمعنا؟",items:['
CL_NEW=(' {v:"2.9",date:"2026-12-16",title:"الكوكب الثامن",items:[\n'
        '   "في المختبر مهمة حقيقية جديدة: أعد بنفسك اكتشاف كوكب وجده الذكاء الاصطناعي في 2017 مختبئًا في بيانات تلسكوب كبلر. بعينك تجد الكواكب العملاقة، وبالخوارزمية تجد الصغيرة، ثم تصير أنت الشبكة العصبية وتميّز الكوكب الحقيقي من الإنذار الكاذب."]},\n'
        +CL_OLD)

edit('src/ai-horizon.html',[(CSS_OLD,CSS_NEW),(JS_OLD,JS_NEW),(CTA_OLD,CTA_NEW),(ROUTE_OLD,ROUTE_NEW),(VER_OLD,VER_NEW),(CL_OLD,CL_NEW)])
print('patch143 ok')
