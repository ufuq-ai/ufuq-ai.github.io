const $=s=>document.querySelector(s), TAU=Math.PI*2;
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)), lerp=(a,b,k)=>a+(b-a)*k, ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, out=x=>1-Math.pow(1-x,3), back=x=>1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2), io=x=>x*x*(3-2*x);
const RM=matchMedia("(prefers-reduced-motion: reduce)").matches, FAST=window.__FAST||1;
const wait=ms=>new Promise(r=>setTimeout(r,FAST*ms));
const store={get(k){try{return JSON.parse(localStorage.getItem(k));}catch(_){return null;}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(_){}},del(k){try{localStorage.removeItem(k);}catch(_){}}};
const num=n=>n.toLocaleString("en-US");

/* ================= بيانات الشخصيات: نفسها في صفحة «وجهك في أفق» ================= */
const HEADS=["نجم","قمر","كوكب بحلقات","ثقب أسود","مذنّب","مجرّة"];
const COLS=[["بنفسجي أفق",[.55,.36,1],[.85,.55,1],[.62,.42,1]],["ذهبي",[1,.66,.22],[1,.88,.5],[1,.62,.25]],["سماوي",[.22,.72,1],[.6,.95,1],[.25,.7,1]],["وردي",[1,.38,.66],[1,.7,.8],[1,.35,.65]],["شفق أخضر",[.25,.88,.6],[.7,1,.75],[.2,.95,.6]],["جمر",[1,.27,.2],[1,.6,.35],[1,.25,.15]],["فضي",[.78,.8,.92],[1,1,1],[.7,.75,1]]];
const NAMES=["سهيل","الشعرى","العيوق","السماك","الدبران","الثريا","السها","الفرقد","النسر الطائر","فم الحوت","قلب العقرب","الجدي"];
const STAGES=["شرارة","وهج","نجم وليد","نجم ساطع","منارة"], NEED=[0,3,12,35,80];
const TITLES=[["ضيف أفق","قارئ النجوم","راوي السماء","أمين مكتبة الكون","ذاكرة المجرة"],["ضيف أفق","صائد الشهب","ملاح المدارات","قائد الأسطول","أسطورة المدار"],["ضيف أفق","باحث فضولي","صانع النجوم","عالم أفق","مهندس المجرات"],["ضيف أفق","متسلل ليلي","صائد الأسرار","حارس القبو","ظل أفق"]];
const MONTHS=["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"];

const KEY="ufuq-sky", R0=Math.random;
const fresh=()=>({v:1,lit:0,head:Math.floor(R0()*5)%6,col:0,eye:0,suit:3,acc:0,nm:[Math.floor(R0()*NAMES.length),10+Math.floor(R0()*89)],stage:0,path:0,snd:true,sec:[],took:{},seen:{}});
let S=Object.assign(fresh(),store.get(KEY)||{});
const save=()=>store.set(KEY,S), sign=s=>NAMES[s.nm[0]]+" "+s.nm[1];

/*DATA*/
/* ================= ترتيب النجوم: المجرّة، والكوكبات، والعدد ================= */
let sd=1;const rnd=()=>{sd|=0;sd=sd+0x6D2B79F5|0;let t=Math.imul(sd^sd>>>15,1|sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};
const KAP=2.35, RA=1.7, DR=.66;
const DAYS=[];
const REXT=k=>RA+Math.floor(k/2)*DR+.95;
const inDay=(D,i,s)=>{/* تملأ الكوكبة من وسطها إلى أطرافها، ممدودة مع ذراع المجرّة */const a=i*2.39996+s[0]*1.15+D.k,q=.150*Math.sqrt(i+.35)*(.80+.42*s[1]),u=Math.cos(a)*q*1.28,v=Math.sin(a)*q*.86,g=D.t+Math.atan2(KAP,1);return [D.x+Math.cos(g)*u-Math.sin(g)*v,(s[2]-.5)*.42,D.z+Math.sin(g)*u+Math.cos(g)*v];};
const arc=(cx,cy,rx,ry,a,b,n,rot=0)=>Array.from({length:n+1},(_,i)=>{const t=lerp(a,b,i/n),x=Math.cos(t)*rx,y=Math.sin(t)*ry,c=Math.cos(rot),s=Math.sin(rot);return [cx+x*c-y*s,cy+x*s+y*c];});
const leaf=(x0,y0,x1,y1,w,sag=0,n=9)=>{const dx=x1-x0,dy=y1-y0,l=Math.hypot(dx,dy),nx=-dy/l,ny=dx/l,P=(t,k)=>[x0+dx*t+nx*k*w*Math.sin(Math.PI*Math.pow(t,.8)),y0+dy*t+ny*k*w*Math.sin(Math.PI*Math.pow(t,.8))+sag*4*t*(1-t)],a=[];for(let i=0;i<=n;i++)a.push(P(i/n,1));for(let i=n;i>=0;i--)a.push(P(i/n,-1));return a;};
/* كوكبة لكل دولة، برسمة تُعرف من نظرة. عدد نجومها عدد زياراتها كما سجّلها العدّاد. مكان النجمة داخلها للرسم فقط، فلا نعرف أي زيارة جاءت من أين */
const LANDS=[
 {k:"السعودية",of:"السعودية",sym:"نخلة",day:[9,23],t:"اليوم الوطني السعودي",cl:["#2fe07f","#ffffff","#9dffc8"],at:[0,-3.55],sz:3.3,sh:[[[-.085,-1],[-.05,-.4],[-.045,.2]],[[.085,-1],[.05,-.4],[.045,.2]],[[-.08,-.86],[0,-.94],[.08,-.86]],[[-.07,-.66],[0,-.74],[.07,-.66]],[[-.06,-.46],[0,-.54],[.06,-.46]],[[-.055,-.26],[0,-.34],[.055,-.26]],[[-.05,-.06],[0,-.14],[.05,-.06]],
  leaf(0,.24,.98,-.06,.085,.17),leaf(0,.24,-.98,-.06,.085,.17),leaf(0,.24,.99,.44,.09,.13),leaf(0,.24,-.99,.44,.09,.13),leaf(0,.24,.70,.84,.085,.06),leaf(0,.24,-.70,.84,.085,.06),leaf(0,.24,.26,1.04,.075),leaf(0,.24,-.26,1.04,.075),leaf(0,.24,.56,-.40,.07,.10),leaf(0,.24,-.56,-.40,.07,.10),arc(.15,.08,.075,.10,0,TAU,10),arc(-.15,.08,.075,.10,0,TAU,10)]},
 {k:"مصر",of:"مصر",sym:"الأهرام",day:[7,23],t:"ذكرى ثورة 23 يوليو",cl:["#ff5a5a","#ffffff","#ffd27a"],at:[4.15,2.5],sz:1.5,sh:[[[-.30,-.66],[.36,.62],[1,-.66],[-.30,-.66]],[[.36,.62],[.56,-.66]],[[-1,-.66],[-.52,.22],[-.21,-.48]],[[-1,-.66],[-.30,-.66]],[[-.52,.22],[-.42,-.66]],arc(-.62,.74,.19,.19,0,TAU,12)]},
 {k:"فلسطين",of:"فلسطين",sym:"غصن زيتون",day:[11,15],t:"ذكرى إعلان استقلال فلسطين",cl:["#ff5a5a","#ffffff","#3fe08a"],at:[0,2.6],sz:1.5,sh:[[[-.86,-.72],[-.42,-.40],[0,-.02],[.38,.34],[.62,.62]],leaf(.62,.62,.98,1.0,.10,0,4),leaf(.38,.34,.98,.42,.12,0,4),leaf(.38,.34,.28,.94,.12,0,4),leaf(0,-.02,.66,-.10,.12,0,4),leaf(0,-.02,-.16,.60,.12,0,4),leaf(-.42,-.40,.24,-.56,.12,0,4),leaf(-.42,-.40,-.62,.22,.12,0,4),arc(-.26,.02,.09,.12,0,TAU,6)]},
 {k:"الجزائر",of:"الجزائر",sym:"ثعلب الفنك",day:[11,1],t:"ذكرى ثورة نوفمبر الجزائرية",cl:["#3fe08a","#ffffff","#ff5a5a"],at:[-4.15,2.5],sz:1.5,sh:[[[0,-.84],[.26,-.64],[.66,-.30],[.50,.04],[.96,.98],[.36,.50],[.17,.28],[-.17,.28],[-.36,.50],[-.96,.98],[-.50,.04],[-.66,-.30],[-.26,-.64],[0,-.84]],[[.54,.24],[.80,.78],[.38,.40]],[[-.54,.24],[-.80,.78],[-.38,.40]],[[.27,-.03],[.36,-.13],[.27,-.23],[.18,-.13],[.27,-.03]],[[-.27,-.03],[-.36,-.13],[-.27,-.23],[-.18,-.13],[-.27,-.03]],[[-.09,-.54],[.09,-.54],[0,-.66],[-.09,-.54]]]},
 {k:"العراق",of:"العراق",sym:"ملوية سامراء",day:[10,3],t:"اليوم الوطني العراقي",cl:["#ff5a5a","#ffffff","#3fe08a"],at:[4.15,6.45],sz:1.5,sh:[[[-.92,-.92],[.92,-.92],[.84,-.66],[-.84,-.66],[-.92,-.92]],[[-.66,-.66],[-.17,.80]],[[.66,-.66],[.17,.80]],[[-.60,-.48],[.54,-.28]],[[-.47,-.08],[.40,.10]],[[-.34,.30],[.27,.46]],[[-.17,.80],[.17,.80],[.13,1.0],[-.13,1.0],[-.17,.80]]]},
 {k:"ليبيا",of:"ليبيا",sym:"قوس طرابلس",day:[12,24],t:"عيد استقلال ليبيا",cl:["#ff5a5a","#3fe08a","#ffffff"],at:[0,6.45],sz:1.5,sh:[[[-.86,-.86],[-.86,.62],[.86,.62],[.86,-.86],[.44,-.86],...arc(0,-.06,.44,.44,0,Math.PI,6),[-.44,-.86],[-.86,-.86]],[[-.98,.62],[-.98,.84],[.98,.84],[.98,.62]]]},
 {k:"دول ثانية",rest:1,sym:"كوكب واحد يجمعنا",at:[-4.15,6.45],sz:1.5,sh:[arc(0,0,.95,.95,0,TAU,36),arc(0,0,.95,.26,0,TAU,26),arc(0,0,.42,.95,0,TAU,26),arc(0,.56,.76,.13,Math.PI,TAU,12),arc(0,-.56,.76,.13,Math.PI,TAU,12)]}
];
{let q=0;LANDS.forEach((L,i)=>{const p=L.rest?null:VISITS.places.find(x=>x[0]===L.k);L.n=L.rest?VISITS.n-q:p?p[1]:0;q+=L.n;L.s=Math.round(L.n/per);});}
const SHAPES=LANDS.map(L=>L.sh), LO=Object.fromEntries(LANDS.map((L,i)=>[L.k,i]));
const mkP=(sh,f)=>{const seg=[];let L=0;sh.forEach((pl,pi)=>{for(let i=1;i<pl.length;i++){const a=pl[i-1],b=pl[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]);seg.push([L,l,a,b,pi]);L+=l;}});return {seg,L};};
const PLEN=SHAPES.map(mkP);
const vdc=i=>{let r=0,f=.5;i++;while(i){r+=f*(i&1);i>>=1;f/=2;}return r;};
const on=(P,i)=>{const t=vdc(i)*P.L,q=P.seg.find(e=>t<=e[0]+e[1])||P.seg[P.seg.length-1],k=clamp((t-q[0])/q[1],0,1);return {x:lerp(q[2][0],q[3][0],k),y:lerp(q[2][1],q[3][1],k),t,pl:q[4]};};
/* الزوايا أولًا، ثم ما بينها: فتبقى الرسمة واضحة ولو كانت نجومها قليلة */
const CORN=PLEN.map((P,g)=>{const L=[];let t=0;SHAPES[g].forEach((pl,pi)=>{const n=pl.length,cl=Math.hypot(pl[0][0]-pl[n-1][0],pl[0][1]-pl[n-1][1])<.01;pl.forEach((v,i)=>{if(i)t+=Math.hypot(v[0]-pl[i-1][0],v[1]-pl[i-1][1]);const a=i?pl[i-1]:cl?pl[n-2]:null,b=i<n-1?pl[i+1]:cl?pl[1]:null;if(i===n-1&&cl)return;const c=a&&b?Math.cos(Math.atan2(v[1]-a[1],v[0]-a[0])-Math.atan2(b[1]-v[1],b[0]-v[0])):-1;if(c<.90)L.push({x:v[0],y:v[1],t,pl:pi});});});return L;});
const inShape=(g,i,s)=>{const L=LANDS[g],C=CORN[g],k=C.length<=L.s*.7?C.length:0,o=i<k?C[i]:on(PLEN[g],i-k),w=i<k?0:.022;return {p:[L.at[0]+(o.x+(s[0]-.5)*w)*L.sz,(s[2]-.5)*.25,L.at[1]-(o.y+(s[1]-.5)*w)*L.sz],t:o.t,pl:o.pl};};
/* الأرقام: خطوط تقف عليها النجوم فتكتب العدد */
const DG=Math.PI/180, DIG=[[arc(0,0,.42,.80,0,TAU,30)],[[[-.24,.48],[.06,.80],[.06,-.80]]],[[...arc(0,.38,.42,.42,165*DG,-38*DG,16),[-.44,-.80],[.46,-.80]]],[arc(0,.40,.38,.40,150*DG,-84*DG,14),arc(0,-.38,.44,.42,84*DG,-150*DG,16)],[[[.20,-.80],[.20,.80],[-.46,-.26],[.50,-.26]]],[[[.40,.80],[-.32,.80],[-.37,.10],...arc(0,-.28,.44,.50,128*DG,-145*DG,16)]],[arc(0,-.36,.42,.44,0,TAU,22),arc(.44,-.36,.86,1.18,102*DG,180*DG,12)],[[[-.42,.80],[.45,.80],[-.12,-.80]]],[arc(0,.41,.34,.38,0,TAU,20),arc(0,-.38,.43,.42,0,TAU,22)],[arc(0,.36,.42,.44,0,TAU,22),arc(-.44,.36,.86,1.18,-78*DG,0,12)]];
let NUM;const numP=t=>{const T=String(t),k=Math.min(3.5,11.2/(T.length*1.24-.24)),L=[];[...T].forEach((c,i)=>DIG[+c].forEach(pl=>L.push(pl.map(([x,y])=>[(x+i*1.24-(T.length-1)*.62)*k,y*k]))));NUM={P:mkP(L),k,h:.8*k,t:T};};numP(VISITS.n);
/* ليلة الألف: الأرقام نفسها تكتب عددًا آخر */
const setNum=t=>{if(NUM.t===String(t))return;numP(t);for(const s of STARS){const u=inNum(s.i,s.s);s.P[2]=u.p;s.ct=u.t;s.cp=u.pl;}me.P[2]=[0,.1,NUM.h+1.5];};
const inNum=(i,s)=>{const o=on(NUM.P,i),w=.05*NUM.k;return {p:[o.x+(s[0]-.5)*w,(s[2]-.5)*.3,-o.y+(s[1]-.5)*w],t:o.t,pl:o.pl};};
const STARS=[], me={i:99999,s:[.37,.62,.55,.21],g:0,day:0,A:[0,0,0],B:[0,0,0],P:null};
const taken=s=>S.took[s.i]!==undefined;
/* النجوم بترتيب الزيارات: الأولى عند القلب، والأحدث على طرف الذراع، ونجمة الزائر بعدها */
function build(){STARS.length=DAYS.length=0;sd=20261224;const G=NS<=2000?39:clamp(Math.ceil(NS/52),39,150)/* ثابت: فلا تنتقل نجمة من مكانها حين يزيد العدد، وتبقى كوكبة الزائر كما رسمها */,gc=LANDS.map(()=>0);let D=null;
  for(let i=0;i<=NS;i++){if(!D||(D.c>=G&&NS-i>=G*.5&&i<NS)){const k=DAYS.length,j=Math.floor(k/2),R=RA+j*DR,t=(k%2)*Math.PI+KAP*Math.log(R/RA);D={k,n:0,c:0,r:R,t,x:Math.cos(t)*R,z:Math.sin(t)*R,first:i};DAYS.push(D);}
    const j=D.c++;if(i===NS){me.day=D.k;me.g=-3;me.P=[inDay(D,j+2,me.s),[2.5,.1,-.75],[0,.1,NUM.h+1.5]];break;}
    const s=[rnd(),rnd(),rnd(),rnd()],c=[rnd(),rnd()];let g=LANDS.length-1,gb=9;for(let q=0;q<LANDS.length;q++){const L=LANDS[q],f=L.s?gc[q]/L.s:9;if(gc[q]<L.s&&f<gb){gb=f;g=q;}}const b=inShape(g,gc[g]++,s),u=inNum(i,s);D.n++;
    STARS.push({i,day:D.k,g,s,P:[inDay(D,j,s),b.p,u.p],bt:b.t,bp:b.pl,ct:u.t,cp:u.pl,stage:c[0]<.42?0:c[0]<.70?1:c[0]<.88?2:c[0]<.975?3:4,col:[0,0,0,2,2,2,1,1,3,4,6,6,5][Math.floor(c[1]*13)]});}}
/* الترتيب الحالي والسابق. الانتقال يبدأ من مكان كل نجمة الآن، فلا تقفز */
const arr={p:0,c:0};
function pose(c,jump){const from=jump?null:[...STARS,me].map(s=>pos(s));arr.p=jump?c:arr.c;arr.c=c;[...STARS,me].forEach((s,k)=>{s.A=jump?s.P[c]:from[k];s.B=s.P[c];});V.mo=0;fill();}
const extent=()=>REXT(DAYS.length-1), nights=()=>DAYS.length;
const dmy=t=>{const [y,m,d]=t.split("-");return +d+" "+MONTHS[m-1];}, since=dmy(VISITS.from), upto=dmy(VISITS.to);
const visName=i=>per===1?"الزيارة "+num(i+1):"الزيارات "+num(i*per+1)+" إلى "+num(Math.min(VISITS.n,(i+1)*per));
const spanName=k=>{const D=DAYS[k];return D.n?"الزيارات "+num(D.first*per+1)+" إلى "+num(Math.min(VISITS.n,(D.first+D.n)*per)):"نجمتك";};
const visWord=n=>n===1?"زيارة واحدة":n===2?"زيارتان":n%100>=3&&n%100<=10?num(n)+" زيارات":num(n)+" زيارة";
const starsWord=n=>n===1?"نجمة واحدة":n===2?"نجمتان":n%100>=3&&n%100<=10?num(n)+" نجوم":num(n)+" نجمة";

/* ================= الصوت: كله مصنوع بالكود ================= */
const A={c:null};
function audio(){if(A.c){if(A.c.state==="suspended")A.c.resume();return A.c;}if(!S.snd)return null;const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;
  try{const c=A.c=new C(),cp=c.createDynamicsCompressor();A.out=c.createGain();A.out.gain.value=.8;A.out.connect(cp);cp.connect(c.destination);
    const n=Math.floor(c.sampleRate*3.4),b=c.createBuffer(2,n,c.sampleRate);for(let k=0;k<2;k++){const d=b.getChannelData(k);let l=0;for(let i=0;i<n;i++){l+=((R0()*2-1)-l)*.42;d[i]=l*Math.pow(1-i/n,2.4);}}
    const rv=c.createConvolver();rv.buffer=b;A.rv=c.createGain();A.rv.gain.value=.62;A.rv.connect(rv);rv.connect(A.out);
    const nb=c.createBuffer(1,c.sampleRate*2,c.sampleRate),q=nb.getChannelData(0);for(let i=0;i<q.length;i++)q[i]=R0()*2-1;A.nb=nb;if(c.state==="suspended")c.resume();}catch(_){A.c=null;}return A.c;}
function tone(f,d,o={}){const c=A.c;if(!c||!S.snd)return;const t=c.currentTime+(o.at||0),x=c.createOscillator(),g=c.createGain();x.type=o.type||"sine";x.frequency.setValueAtTime(f,t);if(o.to)x.frequency.exponentialRampToValueAtTime(o.to,t+d*(o.tk||1));
  g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(o.v||.2,t+(o.a||.008));g.gain.exponentialRampToValueAtTime(.0001,t+d);x.connect(g);let n=g;if(o.lp){const l=c.createBiquadFilter();l.type="lowpass";l.frequency.value=o.lp;g.connect(l);n=l;}n.connect(A.out);if(o.rv!==0)n.connect(A.rv);x.start(t);x.stop(t+d+.05);return {x,g};}
function noise(d,f0,f1,v,o={}){const c=A.c;if(!c||!S.snd)return;const t=c.currentTime+(o.at||0),s=c.createBufferSource(),b=c.createBiquadFilter(),g=c.createGain();s.buffer=A.nb;s.loop=true;b.type=o.t||"bandpass";b.Q.value=o.q||.8;b.frequency.setValueAtTime(f0,t);b.frequency.exponentialRampToValueAtTime(f1,t+d);
  if(o.in){g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+d*.94);g.gain.linearRampToValueAtTime(.0001,t+d);}else{g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);}s.connect(b);b.connect(g);g.connect(A.out);g.connect(A.rv);s.start(t,R0());s.stop(t+d+.05);}
const mid=m=>440*Math.pow(2,(m-69)/12), PEN=[62,65,67,69,72,74,77,79,81,84,86,89];
const bell=(m,at,v)=>{tone(mid(m),1.8,{v:v||.12,at});tone(mid(m)*2.76,.7,{v:(v||.12)*.32,at});tone(mid(m)*5.4,.25,{v:(v||.12)*.16,at});};
const sfx={
  tap(){bell(74,0,.10);bell(81,.09,.07);},pick(i){bell(PEN[i%PEN.length],0,.11);},
  boom(){tone(150,2.8,{to:32,tk:.25,v:.95});tone(62,2.2,{to:27,v:.6,type:"triangle"});noise(1.9,5200,150,.5);noise(.12,2400,900,.5);[62,69,74,81,86,93].forEach((m,i)=>bell(m,.05+i*.06,.09));},
  chord(at=0){[38,50,57,62,66,69,74,78].forEach(m=>{tone(mid(m),6,{v:.10,type:m<55?"triangle":"sine",a:.35,at});tone(mid(m)*1.004,6,{v:.055,a:.4,at});});},
  star(s){const b=[62,65,69,74,77,81,86][s.col]||69;[0,7,12].forEach((k,i)=>bell(b+k+s.stage*0,i*.07,.10-.02*i));},
  whoosh(d=.9,v=.14){noise(d,260,2600,v,{in:true});},fall(){noise(1.1,2600,220,.14);},
  shapes(){[50,57,62,66,69,74,78,81].forEach((m,i)=>bell(m,i*.10,.07));noise(1.6,300,3200,.10,{in:true});},
  secret(){[74,73,69,66,62].forEach((m,i)=>bell(m,i*.17,.12));tone(49,2.8,{v:.4});},
  off(){[81,77,74,69,62].forEach((m,i)=>bell(m,i*.16,.09));tone(220,1.6,{to:40,v:.3,type:"triangle"});}
};
/* همهمة الشحن: ترتفع ما دام إصبعك على المكان */
const hum={n:[],on(){if(!A.c||!S.snd)return;const c=A.c,t=c.currentTime;[38,45,50,57.05,62].forEach((m,i)=>{const o=c.createOscillator(),g=c.createGain(),l=c.createBiquadFilter();o.type=i<3?"sawtooth":"triangle";o.frequency.value=mid(m);l.type="lowpass";l.frequency.value=180;g.gain.value=.0001;o.connect(l);l.connect(g);g.connect(A.out);g.connect(A.rv);o.start(t);this.n.push([o,g,l,mid(m),i]);});},
  set(k){if(!A.c)return;const t=A.c.currentTime;this.n.forEach(([o,g,l,f,i])=>{g.gain.setTargetAtTime(Math.max(.0001,.085*Math.pow(k,1.1)*(i<3?.8:1)),t,.08);l.frequency.setTargetAtTime(180+3400*k*k,t,.08);o.frequency.setTargetAtTime(f*Math.pow(2,k*k*1),t,.1);});},
  off(){if(!A.c)return;const t=A.c.currentTime;this.n.forEach(([o,g])=>{g.gain.setTargetAtTime(.0001,t,.09);o.stop(t+.7);});this.n=[];}};
const PADS=[[50,57,64,65],[46,53,60,65],[43,55,62,65],[45,52,60,64]];let padI=0,padT=0,padV=.6;
function music(now){if(!A.c||!S.snd||now<padT||document.hidden)return;padT=now+7.6;PADS[padI++%4].forEach(m=>{tone(mid(m),10.5,{v:.030*padV,a:3.4,type:"sawtooth",lp:520});tone(mid(m)*1.005,10.5,{v:.028*padV,a:3.8,type:"triangle"});tone(mid(m+12)*.998,9,{v:.010*padV,a:4});});
  if(padV>.8)for(let i=0;i<3;i++)if(R0()<.7)bell(PEN[Math.floor(R0()*PEN.length)],1+R0()*6,.020);}
const vib=p=>{try{navigator.vibrate&&navigator.vibrate(p);}catch(_){}};

/* ================= المحرّك ================= */
const cv=$("#gl"), gl=cv.getContext("webgl2",{antialias:false,alpha:false,powerPreference:"high-performance"});
let dead=false;const fail=t=>{dead=true;$("#fail").hidden=false;$("#fail p").textContent=t;};
/*GL*/
const PG={},INT={uKm:1,uHead:1,uEye:1,uSuit:1,uAcc:1,uPath:1,uLet:1,uA:1,uB:1,uC:1,uE:1,uN:1,uG:1};let HDR=false,ext=null,quad=null;
const ATT=["a","iA","iB","iC","iD","iE","iP","iQ","iG","iH"];
function prog(vs,fs){const p=gl.createProgram();for(const [t,s] of [[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(p,h);p["s"+t]=h;}ATT.forEach((n,i)=>gl.bindAttribLocation(p,i,n));gl.linkProgram(p);return {p,u:{},ok:false};}
function ready(P){if(!P)return false;if(P.ok)return true;if(P.bad)return false;if(ext&&!gl.getProgramParameter(P.p,ext.COMPLETION_STATUS_KHR))return false;if(!gl.getProgramParameter(P.p,gl.LINK_STATUS)){console.error("GLSL",gl.getShaderInfoLog(P.p["s"+gl.FRAGMENT_SHADER]),gl.getShaderInfoLog(P.p["s"+gl.VERTEX_SHADER]),gl.getProgramInfoLog(P.p));P.bad=true;return false;}return P.ok=true;}
const loc=(P,n)=>n in P.u?P.u[n]:(P.u[n]=gl.getUniformLocation(P.p,n));
function put(P,o){for(const k in o){const l=loc(P,k),v=o[k];if(!l)continue;if(INT[k])gl.uniform1i(l,v);else if(typeof v==="number")gl.uniform1f(l,v);else gl["uniform"+v.length+"fv"](l,v);}}
function target(w,h,f16=HDR){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,f16?gl.RGBA16F:gl.RGBA8,w,h,0,gl.RGBA,f16?gl.HALF_FLOAT:gl.UNSIGNED_BYTE,null);par(gl.LINEAR,gl.CLAMP_TO_EDGE);const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);return {t,f,w,h};}
function par(m,w,mag=gl.LINEAR){gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,m);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,mag);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,w);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,w);}
const freeT=t=>{if(t){gl.deleteTexture(t.t);gl.deleteFramebuffer(t.f);}};
const fitT=(o,k,w,h,f)=>{w=Math.max(2,Math.round(w));h=Math.max(2,Math.round(h));if(o[k]&&o[k].w===w&&o[k].h===h)return;freeT(o[k]);o[k]=target(w,h,f);};
const tex=(i,t)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);};
const into=t=>{gl.bindFramebuffer(gl.FRAMEBUFFER,t?t.f:null);const w=t?t.w:cv.width,h=t?t.h:cv.height;gl.viewport(0,0,w,h);return [w,h];};
function full(P,dst,o){gl.useProgram(P.p);const r=into(dst);gl.bindVertexArray(quad);put(P,Object.assign({uR:r},o));gl.drawArrays(gl.TRIANGLE_STRIP,0,4);}
/* مجموعات النسخ: كل نجمة مربع صغير يرسمه المعالج مرة واحدة */
let qb;function vao(defs,data){const v=gl.createVertexArray(),b=gl.createBuffer();gl.bindVertexArray(v);gl.bindBuffer(gl.ARRAY_BUFFER,qb);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ARRAY_BUFFER,b);const st=defs.reduce((a,d)=>a+d[1],0);let o=0;for(const [n,s] of defs){const l=ATT.indexOf(n);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,s,gl.FLOAT,false,st*4,o*4);gl.vertexAttribDivisor(l,1);o+=s;}gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.DYNAMIC_DRAW);gl.bindVertexArray(null);return {v,b,n:data.length/st};}
const setB=(m,data,st)=>{gl.bindBuffer(gl.ARRAY_BUFFER,m.b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.DYNAMIC_DRAW);m.n=data.length/st;};
const M={},SD=[["iA",3],["iB",3],["iC",3],["iD",4],["iE",2]],LD=[["iA",3],["iB",3],["iG",3],["iH",3],["iD",4]];
const srow=s=>[...s.A,...s.B,...COLS[s.t?S.col:s.col][3].map((v,i)=>lerp(v,COLS[s.t?S.col:s.col][2][i],.35)),s.i,s.t?4:s.stage,s.day,s.s[3],s.day,s.g];
const meRow=()=>srow({...me,stage:S.stage,col:S.col,i:-1});
const lrow=(a,b,g)=>[...a.A,...a.B,...b.A,...b.B,Math.max(a.i===99999?0:a.i,b.i===99999?0:b.i),a.s[3],b.s[3],g];
function lines(a){const L=[],Q=S.lit?[...STARS,me]:STARS;if(a===0){const by=DAYS.map(()=>[]);for(const s of Q){const b=near0(s,by[s.day]);if(b)L.push(...lrow(b,s,s.day));by[s.day].push(s);}return L;}
  const B={},n=a===2;for(const s of STARS)(B[n?s.cp:s.g+"_"+s.bp]??=[]).push(s);const T=n?"ct":"bt";for(const k in B){const g=n?0:+k[0],q=B[k].sort((x,y)=>x[T]-y[T]);for(let i=1;i<q.length;i++)L.push(...lrow(q[i-1],q[i],g));if(n)continue;const pl=SHAPES[g][+k.split("_")[1]],c=Math.hypot(pl[0][0]-pl[pl.length-1][0],pl[0][1]-pl[pl.length-1][1])<.01;if(c&&q.length>3)L.push(...lrow(q[q.length-1],q[0],g));}return L;}
const near0=(s,L)=>{let b=null,bd=1e9;for(const q of L){const d=(q.P[0][0]-s.P[0][0])**2+(q.P[0][2]-s.P[0][2])**2;if(d<bd){bd=d;b=q;}}return b;};
function fill(){for(const s of STARS)s.t=taken(s);setB(M.stars,STARS.flatMap(srow),15);setB(M.me,meRow(),15);setB(M.from,lines(arr.p),16);setB(M.to,arr.p===arr.c?[]:lines(arr.c),16);const y=shyPos();const T=STARS[tonight()];setB(M.ton,srow({...T,t:false,col:1,stage:4,i:-1,day:-7,g:-7}),15);setB(M.own,S.own&&!arr.c&&!arr.p?S.own.seg.flatMap(([a,b])=>lrow(sOf(a),sOf(b),777)):[],16);setB(M.shy,srow({i:-1,A:y,B:y,s:[0,0,0,.4],col:6,stage:0,day:-5,g:-5}),15);}
function sync(){fill();}
const sOf=i=>i<0?me:STARS[Math.min(i,NS-1)];
/* نجمة الليلة: واحدة كل ليلة، بتاريخ جهاز الزائر. الليلة تبدأ من الظهر حتى لا تتبدّل نجمتها بعد منتصف الليل */
const dayKey=(d=new Date())=>{const t=new Date(d-12*36e5);return t.getFullYear()*372+t.getMonth()*31+t.getDate();}, tonight=()=>Math.floor(Math.imul(dayKey(),2654435761)>>>0)%NS;
/* النجمة الخجولة */
const SHY=[[2.2,.5,3.4],[-3.6,.3,1.9],[1.1,.6,-3.2],[-1.4,.4,-2.6]];let shyI=0;const shyPos=()=>{const k=Math.min(1,extent()/6);return SHY[shyI%4].map((v,i)=>i===1?v:v*k);};
let letT=null;function letters(){const c=document.createElement("canvas");c.width=768;c.height=128;const x=c.getContext("2d");x.fillStyle="#000";x.fillRect(0,0,768,128);x.textAlign="center";x.textBaseline="middle";x.font='700 78px Cairo,Tahoma,sans-serif';const L="أفقنجم";for(let p=0;p<2;p++){x.shadowColor=p?"transparent":"#0f0";x.shadowBlur=p?0:26;x.globalCompositeOperation=p?"lighter":"source-over";x.fillStyle=p?"#f00":"#0f0";for(let i=0;i<6;i++)x.fillText(L[i],i*128+64,62);}
  letT=letT||gl.createTexture();tex(0,letT);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);par(gl.LINEAR,gl.CLAMP_TO_EDGE);}
let NT=null,GT=null;
function bake(){NT=target(512,512,false);full(PG.noise,NT,{});tex(0,NT.t);gl.generateMipmap(gl.TEXTURE_2D);par(gl.LINEAR_MIPMAP_LINEAR,gl.REPEAT);GT=target(1024,1024,false);tex(6,NT.t);full(PG.gal,GT,{uN:6,uK:KAP});tex(0,GT.t);gl.generateMipmap(gl.TEXTURE_2D);par(gl.LINEAR_MIPMAP_LINEAR,gl.CLAMP_TO_EDGE);}
const look=(s,o={})=>{const c=COLS[o.col??s.col];return {uHead:o.head??s.head,uEye:o.eye??s.eye,uSuit:o.suit??s.suit,uAcc:o.acc??s.acc,uC1:c[1],uC2:c[2],uC3:c[3],uStage:s.stage,uPath:s.path};};
const REST={uT:2.2,uFov:1.75,uStage:0,uPath:0,uFace:0,uJump:0,uWalk:0,uWalkA:0,uBlink:0,uWave:0,uSq:1,uShow:1,uHappy:0,uLook:[0,0],uTh:0,uDawn:.55,uSkyY:.25,uEvo:0,uOpen:0,uMode:0,uOrb:0,uCut:0,uGnd:0,uUse:0,uJit:[0,0],uMn:[0,0,.042],uH1:[.6,.2,.3],uH2:[1.3,.5,.3],uLet:5};
/* لقطة ثابتة بخلفية شفافة: لأزرار الاختيار وزر «نجمتي» */
function snap(w,h,u){if(!ready(PG.chr)||!ready(PG.cmp))return "";const a=target(w,h),t=target(w,h,false);gl.disable(gl.BLEND);tex(5,letT);full(PG.chr,a,Object.assign({},REST,u,{uCut:1}));tex(1,a.t);full(PG.cmp,t,{uM:3,uB:1,uA:1,uC:1,uE:1,uN:6});const px=new Uint8ClampedArray(w*h*4);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,px);freeT(a);freeT(t);
  const c=document.createElement("canvas");c.width=w;c.height=h;const x=c.getContext("2d"),im=x.createImageData(w,h);for(let y=0;y<h;y++){const s=(h-1-y)*w*4,d=y*w*4;for(let i=0;i<w*4;i+=4){const q=px[s+i+3]||1;for(let k=0;k<3;k++)im.data[d+i+k]=px[s+i+k]*255/q;im.data[d+i+3]=px[s+i+3];}}x.putImageData(im,0,0);return c.toDataURL();}

/* ================= المشهد الحي ================= */
const V={roll:0,tgt:[0,0,0],dist:3,yaw:0,pitch:.2,ox:0,oy:.15,gal:0,wave:0,mo:0,cnt:1000,al:1,dim:1,day:-1,rg:10, bir:0,birA:0,hero:0,hrad:.075,bh:0, gr:1,lit:0,ck:1,cl:0,cx:0,cy:-.13,ch:.34,face:Math.PI,jump:0,sq:1,wv:0,happy:0,blink:0,stage:0,lx:0,ly:0, flash:0,shake:0,shR:0,shA:0,sp:0,hb:0,eye:0,ez:0,meA:0,ln:1,drw:1, dg:-9,da:0,px:0,pz:0,pr:0,pa:0, camp:0,pour:0,fill:0,cup:0,fire:1,sit:0,lx0:0};
let W=0,H=0,mode="boot",busy=true,foc=null,who=null,tint=null,FO=1.25;
const tw=[];
function to(key,v,ms,e=ease,d=0){return new Promise(r=>{for(let i=tw.length;i--;)if(tw[i].key===key){tw[i].r();tw.splice(i,1);}tw.push({key,a:null,b:v,t0:performance.now()+d*FAST,ms:Math.max(1,ms*FAST),e,r});});}
function tweens(now){for(let i=tw.length;i--;){const w=tw[i];if(!w||now<w.t0)continue;if(w.a===null)w.a=Array.isArray(V[w.key])?V[w.key].slice():V[w.key];const k=clamp((now-w.t0)/w.ms,0,1),q=w.e(k);V[w.key]=Array.isArray(w.b)?w.b.map((b,j)=>lerp(w.a[j],b,q)):lerp(w.a,w.b,q);if(k>=1){tw.splice(i,1);w.r();}}}
const halt=(...k)=>{for(let i=tw.length;i--;)if(k.includes(tw[i].key)){tw[i].r();tw.splice(i,1);}};
const asp=()=>W/Math.max(1,H);
const nrm3=a=>{const l=Math.hypot(...a)||1;return a.map(v=>v/l);},dot3=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const C={cam:[0,0,3],f:[0,0,-1],x:[1,0,0],u:[0,1,0]};
function camera(){const p=clamp(V.pitch,-.2,1.52),cp=Math.cos(p),o=[cp*Math.sin(V.yaw),Math.sin(p),cp*Math.cos(V.yaw)];C.cam=V.tgt.map((v,i)=>v+o[i]*V.dist);C.f=o.map(v=>-v);const x=nrm3(cross(C.f,[0,1,0])),u=cross(x,C.f),c=Math.cos(V.roll),s=Math.sin(V.roll);C.x=x.map((v,i)=>v*c+u[i]*s);C.u=u.map((v,i)=>v*c-x[i]*s);}
const scr=p=>{const c=p.map((v,i)=>v-C.cam[i]),z=dot3(c,C.f);return [W/2+(dot3(c,C.x)/Math.max(z,1e-3)*FO+V.ox)*H,H/2-(dot3(c,C.u)/Math.max(z,1e-3)*FO+V.oy)*H,z];};
const pos=s=>{if(!s)return [0,0,0];const m0=clamp(V.mo*1.7-(s.s?s.s[3]:0)*.7,0,1),m=m0*m0*(3-2*m0),p=s.A.map((v,i)=>lerp(v,s.B[i],m));p[1]+=Math.sin(m*3.14159)*(.9+2.2*(s.s?s.s[3]:0));return p;};
const fitD=(r=extent())=>Math.max(r*FO/(asp()/2),r*FO/.42);
function resize(){W=innerWidth;H=innerHeight;fx.width=W*FD;fx.height=H*FD;fx.style.width=W+"px";fx.style.height=H+"px";}
/* الدقة: دقة الشاشة كاملة، ولا تنزل إلا إذا ثبت بالقياس أن الجهاز لا يلحق. توفير الطاقة (30 إطارًا) لا ينزلها */
const DPR=()=>window.devicePixelRatio||1, Q={s:window.__Q||1,c:window.__Q||1,ls:[],n:0,cool:0,cost:0,iv:[]}, G={};
function sized(){const d=DPR(),o=Math.min(d,Math.sqrt(3.4e6/(W*H))),ow=Math.round(W*o),oh=Math.round(H*o);if(cv.width!==ow||cv.height!==oh){cv.width=ow;cv.height=oh;}const s=Q.s;fitT(G,"a",ow*s,oh*s);const b=Math.min(.5,620/oh*1.0+.0,.5);fitT(G,"b",ow*Math.min(b,s),oh*Math.min(b,s));
  const ch=V.eye>.01?oh*.62:V.ch*oh*Math.min(1,Q.c);fitT(G,"c",Math.ceil(ch*boxA()/16)*16,Math.ceil(ch/16)*16);if(V.camp>.01){const kh=CBX[3]*2*oh*Math.min(1,Q.c);fitT(G,"k",Math.ceil(kh*CBX[2]/CBX[3]/16)*16,Math.ceil(kh/16)*16);}fitT(G,"b1",W*.40,H*.40);fitT(G,"b2",W*.40,H*.40);fitT(G,"c1",W*.11,H*.11);fitT(G,"c2",W*.11,H*.11);}
const CBX=[.022,-.1385,.2125,.1275];/* مكان الشبّة على الشاشة: المركز ونصف العرض ونصف الارتفاع */
const boxA=()=>V.eye>.01?asp():1.12;
const px1=new Uint8Array(4),syncGL=()=>{gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px1);};
function judge(ms){Q.ls.push(ms);if(Q.ls.length>3)Q.ls.shift();if(Q.cool>0){Q.cool--;return;}if(Q.ls.length<3)return;const c=Q.cost=Math.min(...Q.ls),iv=Q.iv.slice().sort((a,b)=>a-b)[Q.iv.length>>1]||16,B=iv>28&&c<22?24:13;let f=1;const hasC=V.ck>.01;
  if(c>B)f=clamp(Math.sqrt(B*.9/c),.7,.94);else if(c<B*.55)f=1.1;if(f===1)return;if(hasC&&(f<1||Q.c<1)){Q.c=clamp(Q.c*f,.45,1);if(f<1&&Q.c<=.5)Q.s=clamp(Q.s*f,.5,1);}else Q.s=clamp(Q.s*f,.5,1);Q.ls=[];Q.cool=1;}
const cu=()=>({uOff:[V.ox,V.oy],uCam:C.cam,uF:C.f,uX:C.x,uU:C.u,uFo:FO,uT:clock});
let clock=0;
function inst(P,m,o){if(!m.n)return;gl.useProgram(P.p);gl.bindVertexArray(m.v);put(P,Object.assign({uR:[G.a.w,G.a.h]},o));gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,m.n);}
function render(){const probe=!window.__Q&&++Q.n%(Q.ls.length<3?9:30)===0;let t0=0;if(probe){syncGL();t0=performance.now();}
  sized();const cam=cu(),mp=pos(me),grot=KAP*Math.log(V.rg/RA),big=V.eye>.01;gl.disable(gl.BLEND);tex(6,NT.t);tex(7,GT.t);
  const gc={uGrot:grot,uRg:V.rg,uGal:V.gal*(foc||mode==="heart"?1:.5+.5*io(clamp((V.dist-3)/16,0,1))),uWave:V.wave,uMe:mp};
  full(PG.bg,G.b,Object.assign({uN:6,uG:7,uDim:V.dim},cam,gc));
  tex(1,G.b.t);full(PG.copy,G.a,{uA:1});
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);const upx=1/H;
  inst(PG.dust,M.dust,Object.assign({uPx:upx,uDim:V.dim},cam,gc));
  const hole=()=>{if(V.wave>.1&&V.bh*V.gal>.01)hero([0,0,0],V.rg*.020+.06,6,{uKind:1,uHa:V.gal*V.bh*clamp(V.wave-mp.reduce((a,v)=>a+Math.abs(v),0)*.7,0,1)});};
  const li=Object.assign({uCnt:V.cnt,uWave:V.wave,uPx:upx,uMe:mp,uMo:V.mo,uDay:V.day,uDrw:V.drw,uDn:[V.dg,V.da],uGrp:arr.c===1?V.day:-1,uPu:[V.px,V.pz,V.pr,V.pa]},cam),a0=V.al*V.ln;
  if(V.wave>.1){const mu=[1,V.day<0?5.5:2.6,2.6];if(V.mo<.99)inst(PG.line,M.from,Object.assign(li,{uAl:a0*Math.max(0,1-V.mo*2)*mu[arr.p]}));if(V.mo>.01)inst(PG.line,M.to,Object.assign(li,{uAl:a0*clamp(V.mo*3-2,0,1)*mu[arr.c]}));}
  const sg=arr.c?-1:V.day,ss=Object.assign({},li,{uAl:V.al,uFoc:foc&&foc!==me?foc.i:-9,uDay:sg});if(V.wave>.1){inst(PG.star,M.stars,ss);if(V.gal>.5&&!arr.c)inst(PG.line,M.own,Object.assign({},li,{uAl:V.al*V.ln*1.5,uDay:777}));if(V.gal>.3&&(!foc||foc.i!==tonight()))inst(PG.star,M.ton,Object.assign({},ss,{uDay:-1,uFoc:-9,uAl:V.al*(2.0+.9*Math.sin(clock*2.6))}));if(V.gal>.5)inst(PG.star,M.shy,Object.assign({},ss,{uDay:-1,uAl:V.al*.55}));}
  hole();if(S.lit&&V.meA>.01&&foc!==me)inst(PG.star,M.me,Object.assign({},ss,{uWave:99,uDay:-1,uFoc:-9,uAl:V.meA*(1.5+.25*Math.sin(clock*2.2))}));
  if(V.bir>.001&&V.birA>.01)hero(mp,.085,9,Object.assign({uKind:0,uBir:Math.min(V.bir,.999),uHa:V.birA,uStg:0},cols(S)));
  if(V.hero>.01&&foc)hero(foc===shy?shyPos():pos(foc),V.hrad*(.72+.07*Math.max(V.stage,V.hb)),V.stage>2.5?26:11,Object.assign({uKind:0,uBir:2,uHa:V.hero,uStg:Math.max(V.stage,V.hb)},cols(who||tint)));
  gl.disable(gl.BLEND);let ck=V.ck,E=[0,0,0,0],ea=1,es=.4;
  if(ck>.01&&who){const g=.80+.062*V.stage,u=Object.assign({},REST,look(who),{uT:clock%600,uFace:V.face,uJump:V.jump+(V.gr>.5?0:.05*Math.sin(clock*1.3)),uWave:V.wv,uHappy:V.happy>.5?1:0,uBlink:V.blink,uSq:V.sq,uLook:[V.lx,V.ly],uStage:V.stage,uSit:V.sit,uFire:V.camp});if(V.sit)u.uJump=-.34*(.80+.062*V.stage)*V.sit;tex(5,letT);
    if(big){const dk=who.head===3||who.head===5,e=dk?[0,1.63*g,.50*g]:[.205*g,1.62*g,.50*g],k=V.ez,z=lerp(e[2]+(dk?2.1:.50),7.6,k),F=1.75,cx=lerp(e[0],0,k),cy=lerp(e[1],.72,k);Object.assign(u,{uCam:[cx,cy+.02*k,z],uTgt:[cx,cy,0],uFov:F,uLook:[0,0],uEye:0,uBlink:0,uJump:0,uAcc:who.acc===3?0:who.acc,uFace:0,uHappy:0});E=[(e[0]-cx)/(z-e[2])*F,(e[1]-cy)/(z-e[2])*F,(dk?.50:.092)*g/(z-e[2])*F,V.eye];ea=dk?1:.68;es=dk?.27:.34;}
    else Object.assign(u,{uCam:[0,1.2,6.6],uTgt:[0,1.12,0],uFov:6.6/3.35});
    full(PG.chr,G.c,u);}
  if(V.camp>.01)full(PG.camp,G.k,{uN:6,uT:clock%300,uPour:V.pour,uFill:V.fill,uCup:V.cup,uFl:V.fire});
  tex(1,G.a.t);tex(2,G.c.t);tex(5,(V.camp>.01?G.k:G.c).t);const sh=V.shake,sp=scr(foc?pos(foc):mp),sx=(sp[0]-W/2)/H,sy=(H/2-sp[1])/H,cb={uA:1,uB:2,uC:3,uE:4,uN:6,uT:clock%97,uGr:V.gr,uLit:V.lit,uCk:who?ck:0,uCl:V.cl,uKm:5,uKk:V.camp,uKb:CBX,uFt:V.camp,uLx:V.camp>.01?CBX[0]:0,uLc:V.camp>.01?[1.0,.42,.13].map(v=>v*V.fire*(1+.10*Math.sin(clock*9.1)+.07*Math.sin(clock*23.7))):COLS[(V.gr>.02?S:who||S).col][3],uBox:big?[0,0,asp()/2,.5]:[V.cx,V.cy,V.ch*boxA()/2,V.ch/2],uSh:[sx,sy,V.shR,V.shA],uEy:E,uEa:ea,uEs:es,uSp:COLS[S.col][3].map(v=>v*V.sp),uFl:V.flash,uBl:1,uVg:.62,uShk:sh>.001?[(R0()-.5)*sh*.10,(R0()-.5)*sh*.06]:[0,0]};
  tex(3,letT);tex(4,letT);full(PG.cmp,G.b1,Object.assign({},cb,{uM:0,uC:1,uE:1,uD:[1/G.b1.w,1/G.b1.h]}));
  const bl=(a,b,x,y)=>{tex(3,a.t);full(PG.cmp,b,{uM:1,uA:3,uB:2,uC:2,uE:2,uN:6,uD:[x,y]});};bl(G.b1,G.b2,1/G.b1.w,0);bl(G.b2,G.b1,0,1/G.b1.h);bl(G.b1,G.c1,1/G.b1.w,0);bl(G.c1,G.c2,1/G.c1.w,0);bl(G.c2,G.c1,0,1/G.c1.h);bl(G.c1,G.c2,2/G.c1.w,0);bl(G.c2,G.c1,0,2/G.c1.h);
  tex(1,G.a.t);tex(2,G.c.t);tex(3,G.b1.t);tex(4,G.c1.t);full(PG.cmp,null,Object.assign(cb,{uM:2,uD:[1/cv.width,1/cv.height]}));
  if(grab)grabNow();if(probe){syncGL();judge(performance.now()-t0);}}
const cols=s=>({uC1:COLS[s.col][1],uC2:COLS[s.col][2],uC3:COLS[s.col][3]});
function hero(p,r,x,o){gl.useProgram(PG.hero.p);gl.bindVertexArray(quad);const z=Math.max(.05,dot3(p.map((v,i)=>v-C.cam[i]),C.f));put(PG.hero,Object.assign({uR:[G.a.w,G.a.h],uP:p,uRad:r,uExt:x,uN:6,uAAp:1.2/(r/z*FO*G.a.h),uBir:2,uStg:0,uC1:[1,1,1],uC2:[1,1,1],uC3:[1,1,1]},cu(),o));gl.drawArrays(gl.TRIANGLE_STRIP,0,4);}

/* ================= الشرر والشهب فوق الرسم ================= */
const fx=$("#fx"),FD=Math.min(devicePixelRatio||1,2),X=fx.getContext("2d");let parts=[];
const rgb=(i=S.col,k=3)=>"rgb("+COLS[i][k].map(v=>Math.round(v*255)).join(",")+")";
function burst(x,y,n,v,c,o={}){for(let i=0;i<n;i++){const a=R0()*TAU,q=v*(.15+R0()*.85);parts.push({x,y,vx:Math.cos(a)*q,vy:Math.sin(a)*q,l:0,d:(o.d||.9)*(.5+R0()*.8),r:(o.r||1.7)*(.5+R0()),c,dr:o.dr||2.3,t:.035});}}
function converge(x,y,n,c,R=1){for(let i=0;i<n;i++){const a=R0()*TAU,q=(110+R0()*230)*R;parts.push({in:1,hx:x,hy:y,a,q,l:0,d:.7+R0()*.6,r:1+R0()*1.5,c:R0()<.3?"#fff":c});}}
function meteor(){const L=R0()<.5;parts.push({mt:1,x:W*(.1+.8*R0()),y:H*(.05+.35*R0()),vx:(L?1:-1)*(300+R0()*260),vy:130+R0()*160,l:0,d:.8+R0()*.5});}
function comet(x0,y0,x1,y1,c,ms){return new Promise(r=>parts.push({cm:1,x0,y0,x1,y1,c,l:0,d:ms/1000*FAST,r}));}
let nextM=9e9,over2=null;
function fxDraw(dt,now){X.setTransform(FD,0,0,FD,0,0);X.globalAlpha=1;X.globalCompositeOperation="source-over";X.clearRect(0,0,W,H);X.clearRect(-1,-1,W+2,H+2);/* مرتان: كروم يتجاهل أحيانًا مسحًا وحيدًا لا رسم بعده */if(over2)over2(dt,now);if(arr.c===1&&mode==="sky"&&V.mo>.85)names();if(now>nextM){nextM=now+7000+R0()*12000;if(!document.hidden&&!RM&&mode==="sky")meteor();}if(!parts.length)return;X.globalCompositeOperation="lighter";X.lineCap="round";
  parts=parts.filter(p=>{p.l+=dt;const k=p.l/p.d;if(k>=1){p.r&&p.cm&&p.r();return false;}
    if(p.in){const q=k*k,rr=p.q*(1-q),a=p.a+q*2.4,q2=Math.max(0,k-.07)**2,r2=p.q*(1-q2),a2=p.a+q2*2.4;X.globalAlpha=Math.min(1,k*2.2);X.strokeStyle=p.c;X.lineWidth=p.r;X.beginPath();X.moveTo(p.hx+Math.cos(a2)*r2,p.hy+Math.sin(a2)*r2*.72);X.lineTo(p.hx+Math.cos(a)*rr,p.hy+Math.sin(a)*rr*.72);X.stroke();return true;}
    if(p.mt){p.x+=p.vx*dt;p.y+=p.vy*dt;const g=X.createLinearGradient(p.x,p.y,p.x-p.vx*.24,p.y-p.vy*.24);g.addColorStop(0,"#fff");g.addColorStop(.3,"rgba(190,170,255,.7)");g.addColorStop(1,"rgba(120,90,255,0)");X.globalAlpha=Math.sin(k*Math.PI)*.9;X.strokeStyle=g;X.lineWidth=1.8;X.beginPath();X.moveTo(p.x,p.y);X.lineTo(p.x-p.vx*.24,p.y-p.vy*.24);X.stroke();return true;}
    if(p.fn){p.fn(p,k,dt);return true;}
    if(p.cm){const q=ease(k);for(let j=0;j<22;j++){const s=clamp(q-j*.013,0,1),cx=(p.x0+p.x1)/2+(p.y1-p.y0)*.22,cy=(p.y0+p.y1)/2-(p.x1-p.x0)*.22,x=lerp(lerp(p.x0,cx,s),lerp(cx,p.x1,s),s),y=lerp(lerp(p.y0,cy,s),lerp(cy,p.y1,s),s);X.globalAlpha=(1-j/22)*.85;X.fillStyle=j<3?"#fff":p.c;X.beginPath();X.arc(x,y,5*(1-j/25),0,TAU);X.fill();}return true;}
    const f=Math.exp(-dt*p.dr);p.vx*=f;p.vy=p.vy*f+(p.g||0)*dt;const ox=p.x,oy=p.y;p.x+=p.vx*dt;p.y+=p.vy*dt;X.globalAlpha=(1-k)*(1-k);X.strokeStyle=p.c;X.lineWidth=p.r*(1-k*.5);X.beginPath();X.moveTo(ox-p.vx*p.t,oy-p.vy*p.t);X.lineTo(p.x+.01,p.y);X.stroke();return true;});X.globalAlpha=1;}

/* ================= الواجهة: شيء واحد في كل لحظة ================= */
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;};
const btn=(x,c,f)=>{const b=el("button",c,x);b.type="button";b.onclick=f;return b;};
function big(t,sub,ms=2600,cls=""){const d=$("#big");d.className="big "+cls;d.replaceChildren(el("strong",null,t));if(sub)d.append(el("span",null,sub));void d.offsetWidth;d.classList.add("on");clearTimeout(big.t);if(ms)big.t=setTimeout(()=>d.classList.remove("on"),ms*FAST);}
const bigOff=()=>{clearTimeout(big.t);$("#big").classList.remove("on");};
function hint(t,cls=""){$("#ev").hidden=true;const h=$("#hint");clearTimeout(hint.t);if(!t){h.className="";return;}h.textContent=t;h.className="on "+cls;}
function say(t,ms=3600){const d=$("#say");d.textContent=t;d.classList.add("on");clearTimeout(say.t);say.t=setTimeout(()=>d.classList.remove("on"),ms);}
function panel(...n){const p=$("#panel");p.replaceChildren(...n);p.classList.toggle("on",n.length>0);p.scrollTop=0;}
function label(t,s){const d=$("#lab");if(!t){d.classList.remove("on");d.dataset.k="";return;}const k=t+s;if(d.dataset.k===k)return;d.dataset.k=k;d.replaceChildren(el("b",null,t),el("small",null,s));d.classList.add("on");}
const squash=()=>{V.sq=.74;to("sq",1,620,back);};
const hop=()=>{to("jump",.34,180,out).then(()=>to("jump",0,230,x=>x*x)).then(squash);};

/* ---------- ١. سماء فاضية، ومكان واحد ينتظر ---------- */
function openView(){V.tgt=me.A.slice();V.yaw=Math.atan2(me.A[0],me.A[2])+.15;V.pitch=.035;V.roll=-.62;V.dist=3.1;V.ox=0;V.oy=.17;}
async function intro(){mode="intro";busy=true;foc=null;who=S;S.lit=0;seg.a=0;seg.g=false;$("#dock").hidden=true;panel();label();hint();build();pose(0,true);openView();Object.assign(V,{gal:0,wave:0,mo:0,cnt:NS+40,al:1,dim:1,day:-1,rg:extent(),bir:0,birA:0,hero:0,bh:0,gr:1,lit:0,ck:1,cl:0,cx:0,ch:.31,face:Math.PI,jump:0,sq:1,wv:0,happy:0,stage:S.stage,flash:0,shake:0,shA:0,sp:0,hb:0,eye:0,meA:0,ln:1,lx:0,ly:-.5});V.cy=feet();padV=.6;
  await wait(900);$("#spot").classList.add("on");await wait(500);big("هنا مكان نجمتك",null,0,"low");await wait(900);hint("كل زيارة إلى أفق نجمة هنا. المس مكان نجمتك");
  await new Promise(r=>{const b=$("#spot");b.onclick=()=>{b.onclick=null;r();};});audio();padT=0;sfx.tap();vib(20);hint();bigOff();const p=scr(me.A);burst(p[0],p[1],26,220,rgb());$("#spot").classList.remove("on");
  to("face",0,900);to("ly",0,900);squash();await wait(250);choose();}
/* القدمان على الكثيب مهما كان مقاس الشاشة */
const feet=()=>-.262+.030*Math.cos(.35)+.010*Math.sin(1)+V.ch*(.5-(3.35/2-1.12)/3.35)-.004;
/* ---------- ٢. من يضيئه ---------- */
let thumbs={};const thumb=h=>{const k=h+"_"+S.col;return thumbs[k]??=snap(168,168,Object.assign(look({...S,stage:0},{head:h,acc:0}),{uCam:[0,1.5,4.6],uTgt:[0,1.32,0],uFov:2.35,uStage:0}));};
function choose(t){mode="pick";if(ME){known();return;}const c=el("div","ed");c.append(el("h2",null,typeof t==="string"?t:"من سيضيء هذا المكان؟"));to("cl",1,900);to("lit",.16,900);
  const fitP=()=>{const h=($("#panel").offsetHeight-22)/H,q=clamp((1-h-.07)*.80,.20,.40);to("ch",q,700,io);to("cy",-.5+h+q*.40,700,io);};
  const row=(L,k,f)=>{const r=el("div","opts "+k);L.forEach((t,n)=>{const b=btn("","op",()=>{S[k]=n;save();r.querySelectorAll("button").forEach((x,i)=>x.setAttribute("aria-pressed",i===n));sfx.pick(n+2);squash();const p=charXY();burst(p[0],p[1],26,260,rgb());$("#spot").style.setProperty("--c",rgb());if(k==="col"){thumbs={};paint();}sync();});b.setAttribute("aria-label",t);b.setAttribute("aria-pressed",S[k]===n);f(b,n);r.append(b);});c.append(r);return r;};
  const hr=row(HEADS,"head",(b,n)=>{const i=el("img");i.alt="";b.append(i);});const paint=()=>hr.querySelectorAll("img").forEach((i,n)=>setTimeout(()=>{const u=thumb(n);if(u)i.src=u;},20+n*30));
  const wt=setInterval(()=>{if(ready(PG.chr)){clearInterval(wt);paint();}},80);
  row(COLS.map(x=>x[0]),"col",(b,n)=>{const i=el("i","sw");i.style.background=`radial-gradient(circle at 34% 30%,${rgb(n,2)},${rgb(n,1)} 62%)`;b.append(i);});
  const nm=el("p","nm",sign(S)),re=btn("نداء آخر","soft sm",()=>{S.nm=[(S.nm[0]+1+Math.floor(R0()*11))%12,10+Math.floor(R0()*89)];nm.textContent=sign(S);save();sfx.pick(S.nm[0]);squash();}),nr=el("div","nrow");nr.append(nm,re);c.append(nr);
  c.append(el("p","note","نجمتك وشكلك يبقيان في جهازك فقط، ولا يراهما غيرك."));
  const nav=el("div","nav");nav.append(btn("هذا أنا","go",()=>{sfx.tap();panel();charge();}));c.append(nav,SITE?door("../me/","اصنع شخصيتك كاملة في صفحة وجهك"):btn("عندي رمز شخصيتي من أفق","link",code));panel(c);$("#spot").style.setProperty("--c",rgb());requestAnimationFrame(fitP);}
const door=(h,t)=>{const l=el("a","link",t);l.href=h;return l;};
/* له شخصية في أفق من قبل: لا نسأله من جديد */
function known(){const c=el("div","ed star");c.append(el("h2",null,sign(S)),el("p","sub",TITLES[S.path][S.stage]),el("p","note","أهلًا، عرفناك. نجمتك بلونك، وتبقى في جهازك فقط."));const nav=el("div","nav");nav.append(btn("هذا أنا","go",()=>{sfx.tap();panel();charge();}));c.append(nav,door("../me/","غيّر شكلك في صفحة وجهك"));to("cl",1,900);to("lit",.16,900);sit(c);}
function sit(c){panel(c);requestAnimationFrame(()=>{const h=($("#panel").offsetHeight-22)/H,q=clamp((1-h-.07)*.80,.16,.40);to("ch",q,700,io);to("cy",-.5+h+q*.40,700,io);});}
const charXY=()=>[W/2+V.cx*H,H/2-(V.cy+V.ch*.12)*H];
/* رمز الشخصية من صفحة «وجهك في أفق»: ملامحها ونورها، بلا حساب */
const AB="ABCDEFGHJKLMNPQRSTUVWXYZ23456789",bits=(v,n)=>Array.from({length:n},(_,i)=>v>>(n-1-i)&1),codeSum=b=>{let h=7;for(const x of b)h=(h*33+x+5)%509;return h;};
function codeRead(t){t=String(t).toUpperCase().replace(/^\s*UFQ/,"").replace(/[^A-Z0-9]/g,"");if(t.length!==14||[...t].some(c=>!AB.includes(c)))return null;const b=[...t].flatMap(c=>bits(AB.indexOf(c),5)),n=a=>a.reduce((x,y)=>x*2+y,0);if(n(b.slice(61))!==codeSum(b.slice(0,61)))return null;let i=0;const r=[3,3,3,3,3,3,4,7,11,8,5,6,1,1].map(k=>{const v=n(b.slice(i,i+k));i+=k;return v;});if(r[0]!==1||r[1]>5||r[2]>6||r[3]>5||r[4]>6||r[6]>11||r[7]<10||r[7]>98)return null;return r;}
function code(){const c=el("div","ed"),i=el("input","code"),n=el("p","note","في أفق: المس وجهك فوق، ثم صورتك على كوكبك، ثم «انقلها لجهاز آخر».");i.dir="ltr";i.id="code";i.placeholder="UFQ-";i.autocomplete="off";i.spellcheck=false;i.setAttribute("autocapitalize","characters");i.setAttribute("aria-label","رمز الشخصية");
  const go=()=>{const r=codeRead(i.value);if(!r){n.textContent="الرمز غير مكتمل أو فيه حرف خطأ. راجعه حرفًا حرفًا.";tone(180,.2,{to:120,v:.12,type:"triangle"});return;}[,S.head,S.col,S.eye,S.suit,S.acc]=r;S.nm=[r[6],r[7]];const k=[r[8],r[9],r[10],r[11]],w=0;S.base={read:k[0]+(r[12]?1:0),play:k[1],lab:k[2],dark:k[3]};grow();save();sync();to("stage",S.stage,700,back);sfx.star(S);hop();thumbs={};choose("أهلًا، عرفناك");};
  i.onkeydown=e=>{if(e.key==="Enter")go();};const nav=el("div","nav");nav.append(btn("رجوع","soft",choose),btn("أحضرها","go",go));c.append(el("h2",null,"ألصق رمز شخصيتك"),i,n,nav);panel(c);}
/* ---------- ٣. اضغط ولا ترفع ---------- */
async function charge(){mode="charge";foc=null;to("ch",.31,900);to("cy",-.262+.030*Math.cos(.35)+.010*Math.sin(1)+.31*(.5-(3.35/2-1.12)/3.35)-.004,900);to("cl",.55,900);to("face",Math.PI,900);to("ly",-.5,900);to("lit",.05,900);const b=$("#spot");b.classList.add("on","hold");await wait(600);big("أشعلها",null,0,"low");hint("اضغط على المكان، ولا ترفع");
  let hold=false,k=0,n=0,key=0;V.birA=1;const p=scr(pos(me));
  await new Promise(done=>{const dn=e=>{e.preventDefault();if(hold)return;audio();hold=true;hum.on();b.classList.add("press");bigOff();hint();vib(15);},upf=()=>{if(!hold||key)return;hold=false;hum.off();b.classList.remove("press");if(k<1)hint("لا ترفع إصبعك");};
    b.onpointerdown=e=>{try{b.setPointerCapture(e.pointerId);}catch(_){}dn(e);};b.onpointerup=b.onpointercancel=upf;b.onclick=e=>{if(e.detail===0&&!hold){key=1;dn(e);}};b.oncontextmenu=e=>e.preventDefault();
    tick=dt=>{const T=2.7*FAST;k=clamp(k+(hold?dt/T:-dt/1.1),0,1);V.bir=Math.max(.0011,k);b.style.setProperty("--k",k);hum.set(k);V.shake=k*k*k*.09;V.lit=.05+.30*k*k;V.sp=k*k*.22;n-=dt*(hold?1:0);if(n<0){n=.10;converge(p[0],p[1],Math.round(3+k*11),rgb(),1.15-.35*k);if(k>.5)vib(8);}if(k>=1){tick=null;b.onpointerdown=b.onpointerup=b.onpointercancel=b.onclick=null;hum.off();done();}};});
  b.classList.remove("on","press","hold");ignite();}
/* ---------- ٤. الولادة، ثم الحقيقة: لم تكن وحدك ---------- */
async function ignite(){mode="birth";const p=scr(pos(me));S.lit=1;if(replay){S.took=replay;replay=null;}save();sync();V.bir=0;V.birA=0;V.sp=0;V.stage=S.stage;foc=me;who=S;V.hero=1;V.hb=3.4;to("hb",2,2600);V.hrad=.02;to("hrad",.15,1500,back);V.meA=1;
  sfx.boom();vib([180]);if(!RM){V.flash=1;V.shake=.30;}V.shR=.02;V.shA=1.5;to("shR",1.9,1900,out);to("shA",0,1900,out);to("flash",0,1000,out);to("shake",0,1000,out);V.lit=2.6;to("lit",1.0,2200,out);to("cl",1,500);V.sp=1.3;to("sp",.16,2400,out);
  burst(p[0],p[1],RM?40:200,920,rgb(),{r:2.5,d:1.5});burst(p[0],p[1],80,340,"#ffd9a0",{r:2.1,d:2.2,dr:1.1});
  await wait(420);to("face",0,650,back);to("ly",0,650);await wait(500);big(sign(S),"وُلدت نجمتك الآن",0);sfx.chord();V.happy=1;hop();to("wv",1,260);await wait(900);hop();await wait(1700);to("wv",0,350);V.happy=0;bigOff();
  await wait(500);to("face",Math.PI,900);to("ly",-.55,900);big("ولم تكن وحدك",null,0,"low");
  /* ضوؤها يمشي، وكل نجمة يصلها تظهر */
  const reach=extent()*2+3;V.gal=0;to("gal",1,4200,io);V.wave=.2;to("wave",reach,6200,x=>x*x*(1.6-.6*x));to("sp",0,2600);to("lit",.55,3000);to("hero",.0,2600,io,700);to("bh",1,3000,io,2600);padV=1;
  for(let i=0;i<46;i++)setTimeout(()=>bell(PEN[Math.floor(R0()*PEN.length)]+(i>26?12:0),0,.020+.035*R0()),(500+4700*Math.sqrt(i/46))*FAST);noise(5*FAST,200,2600,.12,{in:true});
  await wait(2500);bigOff();foc=null;V.hero=0;await rise(5200);await wait(200);big(starsWord(NS),per===1?"نجمة لكل زيارة سجّلها عدّاد أفق، وواحدة لك":"كل نجمة "+visWord(per)+"، وواحدة لك",3200,"mid");V.wave=1e3;await wait(3700);explore(true);}
async function rise(ms){const e=extent();to("roll",0,ms*.8,io);to("gr",0,ms*.55,x=>x*x);to("ck",0,ms*.35,io,ms*.12);to("cy",V.cy-.75,ms*.55,x=>x*x);to("oy",.02,ms,io);to("tgt",[me.A[0]*.14,0,me.A[2]*.14],ms,io);to("yaw",V.yaw-1.15,ms,io);to("pitch",1.02,ms,io);to("rg",e,ms*.5);sfx.whoosh(ms/1000*.7*FAST,.10);await to("dist",fitD()*.72,ms,x=>ease(x));}

/* ---------- ٥. التجوّل ---------- */
let tick=null,vel=[0,0],over=0,idleT=0,auto=0;
function explore(first){mode="sky";busy=false;foc=null;who=null;V.ck=0;V.hero=0;V.wave=1e3;V.gr=0;V.lit=0;V.bh=1;to("oy",.02,600);to("ox",0,600);to("al",1,500);to("dim",1,500);to("ln",1,500);panel();$("#dock").hidden=false;$("#d-me img").src=snap(120,120,Object.assign(look(S),{uCam:[0,1.5,4.2],uTgt:[0,1.62*(.80+.062*Math.min(1,S.stage)),0],uFov:2.35,uStage:Math.min(1,S.stage)}));$("#d-me").hidden=!S.lit;seg();nextM=performance.now()+5000;auto=first?1:0;pad=null;over2=null;
  if(first&&!S.seen.tip){S.seen.tip=1;save();hint("اسحب، وقرّب، والمس نجمة","dock");hint.t=setTimeout(()=>{hint();if(!autoK(0))offer();},5200);}else if(!(first&&autoK(900)))offer();}
function seg(){["#s-n","#s-g","#s-c"].forEach((q,i)=>$(q).setAttribute("aria-pressed",(seg.a||0)===i));}
async function arrange(a){if(busy||(seg.a||0)===a)return;const g=a>0;seg.a=a;seg.g=g;seg();hint();sfx.shapes();vib(20);auto=0;over=0;halt("tgt","dist","pitch","yaw","mo");pose(a);to("mo",1,2600,x=>x).then(()=>{if(arr.c===0&&seg.a===0&&V.mo>.99){pose(0,true);if(mode==="sky"&&!busy)offer();}});to("bh",g?0:1,900);to("gal",g?.07:1,1800);const y=Math.round(V.yaw/TAU)*TAU;if(g){to("yaw",y,2200,io);to("pitch",1.50,2200,io);to("tgt",[0,0,a===2?.55:.65],2000,io);to("dist",fitG(),2200,io);}else{to("pitch",1.02,2200,io);to("tgt",[0,0,0],2000,io);to("dist",fitD()*.72,2200,io);}label();}
const fitG=()=>Math.max(6.1*FO/(asp()/2),7.9*FO/.36), maxD=()=>seg.g?fitG()*1.05:fitD()*1.08, minD=1.5;
const pitchFor=d=>{const k=clamp(Math.log(d/minD)/Math.log(maxD()/minD),0,1);return seg.g?lerp(1.0,1.50,Math.min(1,k*1.5)):lerp(.62,1.06,k);};
const landAt=(x,y,m)=>{let b=-1,bd=m;LANDS.forEach((L,i)=>{const p=scr([L.at[0],0,L.at[1]]),d=Math.hypot(p[0]-x,p[1]-y)/L.sz;if(d<bd){bd=d;b=i;}});return b;};
function drift(dt){const e=seg.g?9:extent()+.6;if(auto&&mode==="sky")V.yaw+=dt*.035*auto;
  if(mode==="sky"&&!ptrs.size){const s=Math.exp(-dt*3.6);if(Math.abs(vel[0])+Math.abs(vel[1])>2){pan(vel[0]*dt,vel[1]*dt);}vel=[vel[0]*s,vel[1]*s];if(over>0){over=Math.max(0,over-dt*2.4);}}
  const r=Math.hypot(V.tgt[0],V.tgt[2]);if(mode==="sky"&&r>e){const k=lerp(r,e,1-Math.exp(-dt*8))/r;V.tgt=[V.tgt[0]*k,V.tgt[1],V.tgt[2]*k];}
  /* العنوان فوق يتبع أقرب كوكبة إلى وسط الشاشة */
  if(mode==="sky"&&!busy){if(seg.a===2){V.day=-1;label(visWord(NUM.t===String(VISITS.n)?VISITS.n:+NUM.t),VISITS.n<1000&&VISITS.n>=900?"بقي "+num(1000-VISITS.n)+" على ليلة الألف":"من "+since+" إلى "+upto);}else if(seg.g){const b=landAt(W/2,H/2,1e9),z=V.dist<fitG()*.72,L=LANDS[b];V.day=z?b:-1;if(z)label(L.k,visWord(L.n)+(L.rest&&VISITS.located<VISITS.n?"، ومنها ما لم يُعرف بلده":" · "+L.sym));else label("سماء من "+VISITS.countries+" دولة","لكل زيارة نجمة. المس دولة");}
    else{let b=-1,bd=1e9;for(let k=0;k<nights();k++){const D=DAYS[k],p=scr([D.x,0,D.z]),d=Math.hypot(p[0]-W/2,p[1]-H*.48);if(d<bd){bd=d;b=k;}}const z=V.dist<Math.max(fitD()*.62,4.2)&&bd<H*.42;V.day=z?b:-1;if(z)label(spanName(b),b===me.day&&S.lit?"وبعدها نجمتك":b===0?"أول ما سجّله عدّاد أفق":"نجمة لكل "+(per===1?"زيارة":visWord(per)));else label("سماء أفق",visWord(VISITS.n)+" سجّلها عدّاد أفق");}}}
/* نقطة الأرض تحت إصبعك */
const ground=(x,y)=>{const a=((x-W/2)/H-V.ox)/FO,b=((H/2-y)/H-V.oy)/FO,d=C.f.map((v,i)=>v+C.x[i]*a+C.u[i]*b),k=-C.cam[1]/Math.min(d[1],-1e-3);return [C.cam[0]+d[0]*k,0,C.cam[2]+d[2]*k];};
function pan(dx,dy){const k=V.dist/(FO*H),s=Math.max(.35,Math.sin(V.pitch)),rx=C.x,fw=nrm3([C.f[0],0,C.f[2]]);V.tgt=[V.tgt[0]-rx[0]*dx*k+fw[0]*dy*k/s,V.tgt[1]*.9,V.tgt[2]-rx[2]*dx*k+fw[2]*dy*k/s];}
function zoom(f,x=W/2,y=H/2){auto=0;halt("dist","pitch","tgt","yaw","oy");const M_=maxD(),d=V.dist*f;if(f>1&&d>M_){over+=(f-1)*2.2;V.dist=Math.min(M_*(1+.16*(1-Math.exp(-over))),Math.max(V.dist,M_));if(over>1.5&&S.lit)eyeShot();}else{V.dist=clamp(d,minD,M_*1.17);if(f<1){over=0;const k=(1-f)*.9;pan(-(x-W/2)*k,-(y-H/2)*k);}}V.pitch=lerp(V.pitch,pitchFor(V.dist),.22);}
/* وضع يأخذ اللمس كله لنفسه: الشبّة، والشهب، والرسم، والاحتفال */
let pad=null;const ptrs=new Map();let moved=0,downT=0,pin=0,lastXY=[0,0],lastT=0,pang=0;
const stage=$("#stage");
stage.addEventListener("pointerdown",e=>{if(A.c||mode!=="intro")audio();if(mode==="eye"){eyeBack();return;}if(pad&&!busy){try{stage.setPointerCapture(e.pointerId);}catch(_){}pad("d",e.clientX,e.clientY,e.pointerId);return;}if(mode!=="sky"||busy)return;try{stage.setPointerCapture(e.pointerId);}catch(_){}ptrs.set(e.pointerId,[e.clientX,e.clientY]);auto=0;hint();halt("dist","tgt","yaw","pitch");if(ptrs.size===1){moved=0;downT=performance.now();vel=[0,0];}else{moved=99;const [a,b]=[...ptrs.values()];pin=Math.hypot(a[0]-b[0],a[1]-b[1]);pang=Math.atan2(a[1]-b[1],a[0]-b[0]);}});
stage.addEventListener("pointermove",e=>{if(pad){pad("m",e.clientX,e.clientY,e.pointerId);return;}if(!ptrs.has(e.pointerId)||mode!=="sky")return;const o=ptrs.get(e.pointerId),dx=e.clientX-o[0],dy=e.clientY-o[1];ptrs.set(e.pointerId,[e.clientX,e.clientY]);if(ptrs.size===1){moved+=Math.hypot(dx,dy);if(moved>7){pan(dx,dy);const t=performance.now(),q=Math.max(8,t-lastT);lastT=t;vel=[lerp(vel[0],dx/q*1000,.4),lerp(vel[1],dy/q*1000,.4)];}}
  else if(ptrs.size===2){const [a,b]=[...ptrs.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]),g=Math.atan2(a[1]-b[1],a[0]-b[0]);let dg=g-pang;if(dg>Math.PI)dg-=TAU;if(dg<-Math.PI)dg+=TAU;if(!seg.g)V.yaw-=dg;if(pin>0&&d>0)zoom(pin/d,(a[0]+b[0])/2,(a[1]+b[1])/2);pan(dx/2,dy/2);pin=d;pang=g;}});
const upP=e=>{if(pad){pad("u",e.clientX,e.clientY,e.pointerId);return;}if(!ptrs.delete(e.pointerId))return;if(ptrs.size)return;if(performance.now()-lastT>90)vel=[0,0];if(mode==="sky"&&!busy&&moved<=9&&performance.now()-downT<600)tap(e.clientX,e.clientY);};
stage.addEventListener("pointerup",upP);stage.addEventListener("pointercancel",e=>{ptrs.delete(e.pointerId);});
stage.addEventListener("wheel",e=>{e.preventDefault();if(mode==="sky"&&!busy)zoom(Math.exp(clamp(e.deltaY,-80,80)*.0028),e.clientX,e.clientY);},{passive:false});
addEventListener("keydown",e=>{if(e.target.closest&&e.target.closest("input,button"))return;if(mode!=="sky"||busy){if(e.key==="Escape"&&mode==="star")leave();return;}const k=e.key;if(k==="ArrowLeft")pan(60,0);else if(k==="ArrowRight")pan(-60,0);else if(k==="ArrowUp")pan(0,60);else if(k==="ArrowDown")pan(0,-60);else if(k==="+"||k==="=")zoom(.85);else if(k==="-")zoom(1.18);else if(k==="Enter")tap(W/2,H/2,1);else return;auto=0;e.preventDefault();});
/* لمس السماء: نجمة إن كنت قريبًا، وكوكبة إن كنت بعيدًا */
function tap(x,y,wide){if(catchM(x,y))return;let b=null,bd=wide?1e9:34;const see=s=>{const p=scr(pos(s));if(p[2]<.1)return;const d=Math.hypot(p[0]-x,p[1]-y)-s.stage*2;if(d<bd){bd=d;b=s;}};
  const farD=V.dist>(seg.g?fitG()*.5:Math.max(fitD()*.42,3.6));
  if(S.lit){const p=scr(pos(me));if(Math.hypot(p[0]-x,p[1]-y)<30){visit(me);return;}}
  if(!seg.g){const h=scr([0,0,0]);if(Math.hypot(h[0]-x,h[1]-y)<Math.max(26,(V.rg*.02+.06)/h[2]*FO*H*1.3)){heart();return;}}
  const q=scr(shyPos());if(!farD&&!arr.c&&Math.hypot(q[0]-x,q[1]-y)<30){shyTap();return;}
  if(!farD){for(const s of STARS)see(s);if(b){visit(b);return;}ping(x,y);return;}
  /* من بعيد: اذهب إلى الكوكبة أولًا */
  if(seg.a===2){const q=ground(x,y);if(Math.abs(q[0])>6.6||Math.abs(q[2])>NUM.h+1){ping(x,y);return;}sfx.whoosh(.6,.08);to("tgt",q,1300,io);to("dist",fitG()*.40,1300,io);to("pitch",1.42,1300,io);return;}if(seg.g){const z0=scr([0,0,0])[2],g=landAt(x,y,1.18/z0*FO*H);if(g<0){ping(x,y);return;}goLand(g);return;}
  let k=-1,kd=1e9;for(let i=0;i<nights();i++){const D=DAYS[i],p=scr([D.x,0,D.z]),d=Math.hypot(p[0]-x,p[1]-y);if(d<kd){kd=d;k=i;}}if(k<0||kd>110){ping(x,y);return;}sfx.whoosh(.6,.08);bell(PEN[k%12],0,.08);const D=DAYS[k];to("tgt",[D.x,0,D.z],1300,io);to("dist",3.3,1300,io);to("pitch",.80,1300,io);to("oy",.02,600);}
function ping(x,y){tone(mid(62),.5,{v:.03});const d=el("i","ping");d.style.left=x+"px";d.style.top=y+"px";document.body.append(d);setTimeout(()=>d.remove(),700);}

/* ---------- ٦. زيارة نجمة ---------- */
let from=null;const cap=()=>{from={tgt:V.tgt.slice(),dist:V.dist,yaw:V.yaw,pitch:V.pitch};};
function flyTo(p,o={}){const ms=o.ms||1500;to("tgt",p.slice(),ms,io);to("dist",o.d||.92,ms,io);to("pitch",o.p??.22,ms,io);to("oy",o.oy??.19,ms,io);to("ox",0,ms);}
let grew=null;
async function visit(s,again){busy=true;mode="star";if(!again)cap();hint();label();$("#dock").hidden=true;$("#say").classList.remove("on");foc=s;const mine=s===me;who=mine?S:null;tint=mine?S:{col:s.t?S.col:s.col,stage:s.t?4:s.stage};V.stage=grew?grew.a:tint.stage;V.hb=0;sfx.star(tint);sfx.whoosh(1,.10);{const q=pos(s);wake(q[0],q[2],3.6,1500);}vib(12);V.day=-1;V.hero=0;V.hrad=.085;to("hero",1,900,io,500);to("al",.26,900);to("dim",.34,900);to("ln",.12,900);to("bh",0,500);flyTo(pos(s));
  if(!mine){V.ck=0;await wait(1250);if(foc!==s)return;bell(81,0,.05);ask(s);busy=false;return;}
  Object.assign(V,{ck:0,cl:1,gr:0,lit:0,face:-1.1,wv:0,happy:0,lx:0,ly:0,jump:0,ch:.36,cx:0,cy:-.40});to("ck",1,600,io,900);to("cy",-.03,1000,out,850);to("face",0,900,back,1000);await wait(1250);if(foc!==s)return;bell(81,0,.05);card(s);await wait(500);if(foc===s){to("wv",1,260);await wait(1300);to("wv",0,400);}busy=false;}
function card(){const c=el("div","ed star"),L=lights().n,i=S.stage,nx=NEED[i+1];c.append(el("h2",null,sign(S)),el("p","sub",TITLES[S.path][i]+" · "+STAGES[i]));
  c.append(el("p","note",(nx?"نورك "+num(L)+"، وعند "+num(nx)+" تصير نجمتك "+STAGES[i+1]+".":"نورك "+num(L)+"، وهذا أعلى لمعان في السماء.")+" محفوظة في جهازك فقط."));
  const nav=el("div","nav");nav.append(btn("رجوع","soft",leave),btn("اجمع نورًا","go",()=>next(me)));c.append(nav);
  const o=btn("أطفئ نجمتي","link",()=>{if(!o.dataset.ok){o.dataset.ok=1;o.textContent="تأكيد: أطفئها وامسحها من جهازي";return;}extinguish();});c.append(o);panel(c);seat();
  if(grew){const g=grew;grew=null;setTimeout(()=>{if(foc!==me)return;to("stage",g.b,1100,back);sfx.chord();hop();const p=scr(pos(me));burst(p[0],p[1],90+g.b*22,420+g.b*90,rgb());V.shR=.03;V.shA=.6+.2*g.b;to("shR",1.1,1300,out);to("shA",0,1300,out);say("كبرت نجمتك: "+STAGES[g.b],3200);},500*FAST);}}
function seat(){/* النجمة وصاحبها فوق البطاقة مهما كان ارتفاعها */const h=($("#panel").offsetHeight-22)/H,room=1-h-.07,q=clamp(room*.66,.24,.46);to("ch",q,700,io);to("cy",-.5+h+q*.36,700,io);to("oy",.5-.07-room*.27,700,io);}
/* كل نجمة تحمل سؤالًا من الموسوعة. الجواب نورها، ويُحسب مقروءًا في أفق كله */
const readSet=()=>{const a=store.get("ufuq-read");return new Set(Array.isArray(a)?a:[]);};
const factId=id=>FACTS.find(f=>f[0]===id)||Object.values(RAINF).find(f=>f[0]===id);
function factOf(s){const id=S.took[s.i],had=id&&factId(id);if(had)return had;if(s.fact)return s.fact;if(s.i===tonight())return FACTS[dayKey()%FACTS.length];const r=readSet(),L=FACTS.filter(f=>!r.has(f[0])),Q=L.length?L:FACTS;return Q[s.i%Math.min(Q.length,12)];}
const nameOf=s=>(s.i===tonight()?"نجمة الليلة · ":s.t?"أخذت نور ":"")+(arr.c===1?"نجمة من كوكبة "+(LANDS[s.g].rest?"الدول الثانية":LANDS[s.g].k):visName(s.i));
const starUp=()=>{const h=($("#panel").offsetHeight-22)/H;to("oy",clamp(.5-(1-h)*.56,-.05,.32),600,io);};
function ask(s){const f=factOf(s),c=el("div","ed q"),nav=el("div","nav");c.append(el("p","sub",nameOf(s)),el("h2",null,f[1]));nav.append(btn("رجوع","soft",leave),btn("اكشف الجواب","go",()=>answer(s,f)));c.append(nav);panel(c);starUp();}
function answer(s,f){const r=readSet(),fresh=!r.has(f[0]),a=S.stage,c=el("div","ed q"),nav=el("div","nav");if(!s.t){S.took[s.i]=f[0];s.t=true;}if(fresh)store.set("ufuq-read",[...r,f[0]]);const n=grow();save();sync();tint={col:S.col,stage:4};to("stage",4,900,back);
  c.append(el("h2","sm",f[1]),el("p","ans",f[2]));if(SITE){const l=door("../#k-"+f[0],"المصدر: "+f[3]+" · افتحها في أفق");l.className="src";c.append(l);}else c.append(el("p","src","المصدر: "+f[3]));
  const up=S.stage>a;c.append(el("p","sub",fresh?"زاد نور نجمتك، وصار "+num(n):"قرأتها من قبل، ونورك "+num(n)));nav.append(btn("رجوع","soft",leave),up?btn("شاهد نجمتك تكبر","go",()=>{grew={a,b:S.stage};panel();visit(me,true);}):btn("نجمة ثانية","go",()=>next(s)));c.append(nav);panel(c);starUp();
  vib(20);sfx.star({col:S.col,stage:4});if(s.i===tonight())S.seen["t"+dayKey()]=1,save();const p=scr(pos(s)),q=scr(pos(me)),z=Math.hypot(q[0]-p[0],q[1]-p[1])||1,R=Math.max(W,H);burst(p[0],p[1],70,420,rgb());V.shR=.03;V.shA=.6;to("shR",.9,1100,out);to("shA",0,1100,out);if(fresh&&!RM)comet(p[0],p[1],p[0]+(q[0]-p[0])/z*R,p[1]+(q[1]-p[1])/z*R,rgb(),900);}
/* أقرب نجمة لم تأخذ نورها */
function next(s){const a=pos(s);let b=null,bd=1e9;for(const q of STARS){if(q.t||q===s)continue;const p=pos(q),d=(p[0]-a[0])**2+(p[2]-a[2])**2;if(d<bd){bd=d;b=q;}}if(!b){leave();return;}panel();to("ck",0,300);visit(b,true);}
async function leave(){if(mode!=="star"&&mode!=="heart")return;busy=true;panel();sfx.fall();to("ck",0,350);to("hero",0,700,io,200);to("cy",-.40,500,x=>x*x);const d=clamp(from.dist,2.6,maxD());to("al",1,900);to("dim",1,900);to("ln",1,900);to("oy",.02,1200,io);to("bh",seg.g?0:1,900);to("pitch",pitchFor(d),1200,io);await to("dist",d,1200,io);foc=null;grew=null;explore();}
async function extinguish(){busy=true;panel();mode="off";sfx.off();const p=scr(pos(me));converge(p[0],p[1],70,rgb(),1.1);V.wv=0;to("ly",.4,600);to("hrad",.012,1500,x=>x*x);await wait(1450);V.hero=0;burst(p[0],p[1],36,140,rgb(),{d:1.6});V.ck=1;to("ck",0,900);S.lit=0;S.took={};V.meA=0;foc=null;save();sync();await wait(500);big("انطفأت نجمتك","ومُسحت من جهازك",0,"mid");await wait(3000);bigOff();to("flash",.0,10);V.dim=1;to("gal",0,1200);to("wave",0,1300);await wait(1400);intro();}

/* ---------- ٧. الأسرار ---------- */
const found=k=>{if(!S.sec.includes(k)){S.sec.push(k);save();return true;}return false;};
const SECN=()=>"سر "+S.sec.length+" من 4";
async function heart(){busy=true;cap();mode="heart";hint();label();$("#dock").hidden=true;foc=null;who=null;sfx.secret();vib([30,60,90]);const r=V.rg*.020+.06;to("al",.55,900);to("dim",.10,1500);to("ln",0,900);flyTo([0,0,0],{d:r*9.5,p:.13,oy:.06,ms:2400});found("bh");await wait(2300);const c=el("div","ed star");c.append(el("h2",null,"قلب السماء"),el("p","sub",SECN()),el("p","note","ثقب أسود، وكل النجوم تدور حوله. لم يبتلع زائرًا، إلى الآن."));const nav=el("div","nav");nav.append(btn("ابتعد بهدوء","go",()=>{from.dist=Math.max(from.dist,fitD()*.6);from.tgt=[0,0,0];leave();}));c.append(nav);panel(c);busy=false;}
const shy={shy:1};let shyN=0;
function shyTap(){hint();shyN++;vib(10);const p=scr(shyPos());burst(p[0],p[1],14,160,"#fff");if(shyN<3){shyI++;sync();const q=scr(shyPos());bell(86+shyN*3,0,.07);bell(93,.08,.04);comet(p[0],p[1],clamp(q[0],20,W-20),clamp(q[1],90,H-150),"#dfe4ff",520);say(shyN===1?"هربت منك":"نظرك قوي… بقيت مرة");const t=shyPos();to("tgt",[lerp(V.tgt[0],t[0],.85),0,lerp(V.tgt[2],t[2],.85)],1100,io);return;}
  found("shy");shyN=0;sfx.secret();big("السها",SECN()+": نجم خافت، كان العرب يختبرون به حدّة النظر",5200,"mid long");burst(p[0],p[1],90,420,"#fff");}
async function eyeShot(){if(busy)return;busy=true;over=0;ptrs.clear();mode="eye";hint();label();$("#dock").hidden=true;found("eye");sfx.whoosh(1.6,.14);const d=V.dist;eyeShot.d=d;await to("dist",d*1.5,900,x=>x*x);who=S;V.stage=S.stage;V.ck=1;V.cl=1;V.gr=0;V.eye=1;V.ez=0;V.face=0;V.happy=0;V.ln=.3;sfx.secret();await to("ez",.10,1300,io);await to("ez",1,3000,ease);big(S.head===3||S.head===5?"السماء كلها داخلك":"السماء كلها في عينك",SECN(),0,"mid lo");to("wv",1,300);await wait(1500);to("wv",0,400);busy=false;eyeShot.t=setTimeout(eyeBack,6000);}
async function eyeBack(){if(busy||mode!=="eye")return;clearTimeout(eyeShot.t);busy=true;bigOff();sfx.whoosh(1.2,.14);await to("ez",0,1700,ease);V.eye=0;V.ck=0;V.dist=eyeShot.d*1.4;await to("dist",maxD()*.86,1100,out);explore();}

/*FEST*/
let replay=null;

/* ================= الحلقة ================= */
let last=performance.now(),nb=0,bt=-1,gz=[0,0],gt=0;
function loop(now){if(dead)return;requestAnimationFrame(loop);const raw=(now-last)/1000;last=now;const dt=Math.min(raw,.06);clock+=dt;Q.iv.push(raw*1000);if(Q.iv.length>40)Q.iv.shift();tweens(now);music(now/1000);if(tick)tick(dt);
  for(const k in PG)if(PG[k].bad){fail("لم يستطع هذا المتصفح رسم السماء.");return;}
  if(now>nb){bt=now;nb=now+2300+R0()*3300;}const q=(now-bt)/150;V.blink=q<1?Math.sin(q*Math.PI):0;if(mode==="star"||mode==="pick"){if(now>gt){gt=now+1700+R0()*2400;gz=R0()<.45?[0,0]:[(R0()-.5)*.7,(R0()-.5)*.3];}V.lx=lerp(V.lx,gz[0],1-Math.exp(-dt*6));V.ly=lerp(V.ly,gz[1],1-Math.exp(-dt*6));}
  camera();drift(dt);camera();if(!document.hidden&&loop.ok)render();
  if(mode==="intro"||mode==="pick"||mode==="charge"){const p=scr(pos(me)),s=$("#spot").style;s.left=p[0]+"px";s.top=p[1]+"px";}
  fxDraw(dt,now);}
/* شخصيته من صفحة «وجهك في أفق» على الجهاز نفسه: الشكل والنداء، وتتبعها النجمة كلما تغيّرت */
let ME=false;{const m=store.get("ufuq-me"),i=(v,a,b)=>Number.isInteger(v)&&v>=a&&v<=b,LIM=[[0,5],[0,6],[0,5],[0,6],[0,7],[0,11],[10,98]];if(m&&m.born&&Array.isArray(m.nm)&&[m.head,m.col,m.eye,m.suit,m.acc,m.nm[0],m.nm[1]].every((v,k)=>i(v,...LIM[k]))){ME=true;Object.assign(S,{head:m.head,col:m.col,eye:m.eye,suit:m.suit,acc:m.acc,nm:m.nm.slice(0,2)});}if(!S.took||typeof S.took!=="object")S.took={};if(!S.seen||typeof S.seen!=="object")S.seen={};if(S.own&&!(Array.isArray(S.own.seg)&&S.own.seg.every(q=>q.every(v=>Number.isInteger(v)&&v<NS))))delete S.own;grow();save();}
if(SITE)fetch("../me//*FACTS_URL*/").then(r=>r.json()).then(a=>{if(Array.isArray(a)&&a.length>FACTS.length)FACTS.splice(0,FACTS.length,...a);}).catch(()=>{});
addEventListener("pageshow",e=>{if(e.persisted)location.reload();});
async function boot(){if(!gl){fail("هذا المتصفح لا يدعم رسم السماء (WebGL 2).");return;}
  gl.getExtension("EXT_color_buffer_half_float");const cf=gl.getExtension("EXT_color_buffer_float");gl.getExtension("OES_texture_float_linear");ext=gl.getExtension("KHR_parallel_shader_compile");
  qb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,qb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);quad=gl.createVertexArray();gl.bindVertexArray(quad);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
  HDR=true;{const t=target(4,4);HDR=gl.checkFramebufferStatus(gl.FRAMEBUFFER)===gl.FRAMEBUFFER_COMPLETE;freeT(t);while(gl.getError());}
  resize();addEventListener("resize",()=>{resize();if(mode==="sky"&&V.dist>maxD())V.dist=maxD();});
  Object.assign(PG,{noise:prog(FSQ,NOISE),gal:prog(FSQ,GALX),bg:prog(FSQ,BG),copy:prog(FSQ,HD+"out vec4 O;uniform sampler2D uA;uniform vec2 uR;void main(){O=vec4(texture(uA,gl_FragCoord.xy/uR).rgb,1.);}"),star:prog(STV,STF),dust:prog(DUV,DUF),line:prog(LNV,LNF),hero:prog(HEV,HEF),cmp:prog(FSQ,CMP),camp:prog(FSQ,CAMPF),chr:prog(FSQ,$("#frag").textContent.trim().replace("precision highp float;","#define CHARP\nprecision highp float;"))});
  sync0();letters();if(document.fonts&&document.fonts.load)document.fonts.load("700 78px Cairo","أفق").then(letters).catch(()=>{});
  cv.addEventListener("webglcontextlost",e=>{e.preventDefault();fail("توقف الرسم. أعد فتح الصفحة.");});
  while(!Object.values(PG).every(ready)){if(Object.values(PG).some(p=>p.bad)){fail("لم يستطع هذا المتصفح رسم السماء.");return;}await new Promise(r=>setTimeout(r,40));}
  bake();loop.ok=true;$("#load").classList.add("off");
  if(S.lit){/* زائر راجع: نجمته مكانها */openView();Object.assign(V,{gal:1,wave:1e3,cnt:NS+40,gr:0,ck:0,rg:extent(),bh:1,meA:1,dist:1.4,pitch:.3,roll:0});requestAnimationFrame(loop);await wait(500);big("نجمتك ما زالت مضيئة",sign(S),2600);mode="back";await wait(1200);await rise(3600);explore(true);}else{requestAnimationFrame(loop);intro();}}
function sync0(){const D=[];sd=77;for(let i=0;i<4200;i++){const arm=rnd()<.78,r=Math.pow(rnd(),.62)*1.08+.02,t=arm?(rnd()<.5?0:Math.PI)+KAP*Math.log(r)+(rnd()+rnd()+rnd()-1.5)*.62:rnd()*TAU;D.push(Math.cos(t)*r,(rnd()+rnd()-1)*.05*(1.3-r*.6),Math.sin(t)*r,.10+.50*Math.pow(rnd(),5),0,rnd());}for(let i=0;i<700;i++){const z=rnd()*2-1,a=rnd()*TAU,q=Math.sqrt(1-z*z);D.push(q*Math.cos(a),z,q*Math.sin(a),.10+1.1*Math.pow(rnd(),7),1,rnd());}
  M.dust=vao([["iP",4],["iQ",2]],D);M.stars=vao(SD,[]);M.me=vao(SD,[]);M.ton=vao(SD,[]);M.own=vao(LD,[]);M.shy=vao(SD,[]);M.from=vao(LD,[]);M.to=vao(LD,[]);build();pose(0,true);}
$("#d-me").onclick=()=>{if(mode==="sky"&&!busy){audio();auto=0;visit(me);}};["#s-n","#s-g","#s-c"].forEach((q,i)=>$(q).onclick=()=>{audio();arrange(i);});$("#d-o").onclick=()=>{audio();sfx.pick(3);menu();};
window.__p={V,S,me,STARS,get mode(){return mode;},get busy(){return busy;},visit,heart,eyeShot,arrange,menu,about,events,camp,rain,fest,kNight,autoK,kDays,draw,offer,goLand,LANDS,RAINS,tonight,scr,pos,Q,campAt,get parts(){return parts;},get over2(){return over2;},shyTap,explore,tap,DAYS,next,ask,seg,arr,lights,FACTS,VISITS,NS};
boot();
