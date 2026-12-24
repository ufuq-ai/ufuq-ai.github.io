/* وجهك في أفق: صفحة الزائر وشخصيته (المصدر tools/me/app.js، ويبنيها tools/me/build.py). التفاصيل في tools/README.md */
{
const $=s=>document.querySelector(s), TAU=Math.PI*2, SC=Math.PI/4;
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)), lerp=(a,b,k)=>a+(b-a)*k, ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, out=x=>1-Math.pow(1-x,3);
const back=x=>1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2);
const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
const wait=ms=>new Promise(r=>setTimeout(r,(window.__FAST||1)*ms));
const store={get(k){try{return JSON.parse(localStorage.getItem(k));}catch(_){return null;}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(_){}},del(k){try{localStorage.removeItem(k);}catch(_){}}};

/* ================= بيانات ================= */
const HEADS=["نجم","قمر","كوكب بحلقات","ثقب أسود","مذنّب","مجرّة"];
const COLS=[["بنفسجي أفق",[.55,.36,1],[.85,.55,1],[.62,.42,1]],["ذهبي",[1,.66,.22],[1,.88,.5],[1,.62,.25]],["سماوي",[.22,.72,1],[.6,.95,1],[.25,.7,1]],["وردي",[1,.38,.66],[1,.7,.8],[1,.35,.65]],["شفق أخضر",[.25,.88,.6],[.7,1,.75],[.2,.95,.6]],["جمر",[1,.27,.2],[1,.6,.35],[1,.25,.15]],["فضي",[.78,.8,.92],[1,1,1],[.7,.75,1]]];
const EYES=["واسعة","واثقة","نعسانة","باسمة","لامعة","قطّة"];
const SUITS=[["رائد فضاء"],["ثوب وبشت"],["رداء السديم"],["هودي أفق"],["معطف المختبر",()=>count().lab>=2,"اكتشف شيئين في قاعة التجارب"],["درع المدار",()=>count().play>=2,"اجمع نجمتين في صالة الألعاب"],["بدلة الظل",()=>count().dark>=2,"جد سرّين"]];
const ACCS=[["بلا"],["شماغ وعقال"],["سماعات"],["نظارة"],["طوق نجوم"],["خوذة زجاجية",s=>stageOf(light(s))>=2,"صِر نجمًا وليدًا"],["؟",s=>s.dark.includes("hat"),"سر على كوكبك"],["فيونكة"]];
const NAMES=["سهيل","الشعرى","العيوق","السماك","الدبران","الثريا","السها","الفرقد","النسر الطائر","فم الحوت","قلب العقرب","الجدي"];
const STAGES=["شرارة","وهج","نجم وليد","نجم ساطع","منارة"], NEED=[0,3,12,35,80];
const PATHS=["read","play","lab","dark"];
const TITLES={read:["ضيف أفق","قارئ النجوم","راوي السماء","أمين مكتبة الكون","ذاكرة المجرة"],play:["ضيف أفق","صائد الشهب","ملاح المدارات","قائد الأسطول","أسطورة المدار"],lab:["ضيف أفق","باحث فضولي","صانع النجوم","عالم أفق","مهندس المجرات"],dark:["ضيف أفق","متسلل ليلي","صائد الأسرار","حارس القبو","ظل أفق"]};
const WHY={read:"تكبر من القراءة، فتدور حولك حروف أفق",play:"تكبر من اللعب، فتدور حولك الشهب",lab:"تكبر من التجارب، فتدور حولك مدارات الذرّة",dark:"تكبر من الأسرار، فصار في ظلك من يراقب"};
const PLACES={0:["المكتبة","اقرأ معلومة، وخذ نورها"],2:["صالة الألعاب","صِد الشهب قبل أن تنطفئ"],3:["قاعة التجارب","اقفز على خمسة عوالم"],5:["المرصد","شاهد كوكبتك"],7:["القبو","لا يُفتح إلا لمن يفتّش"]}, STOPS=[0,2,3,5,7];
let FACTS=/*FACTS*/[];const FACTS_URL="/*FACTS_URL*/";
const WORLDS=[["earth","الأرض",9.8],["moon","القمر",1.6],["mars","المريخ",3.7],["jup","المشتري",23.1],["pluto","بلوتو",.6]];
const SECRETS={dizzy:["دوخة","أزعج نفسك كثيرًا، وبسرعة."],cat:["الوجه الثالث","ضع إصبعك على وجهك، ولا ترفعه."],hat:["هيوستن، عندنا قبعة","على كوكبك صاروخ لم يرد على ثلاث نقرات بعد."],lap:["دورة كاملة","الكوكب كروي. تأكد بنفسك، في اتجاه واحد."]};

/* ================= الحالة: كل ما تصير إليه الشخصية محسوب مما فعله الزائر ================= */
const KEY="ufuq-me",AVK="ufuq-me-av";
const rnd=n=>Math.floor(Math.random()*n);
const fresh=r=>({v:1,born:0,head:r?rnd(6):3,col:r?rnd(7):0,eye:0,suit:r?rnd(4):3,acc:0,nm:[Math.floor(Math.random()*NAMES.length),10+Math.floor(Math.random()*89)],read:[],play:0,lab:[],obs:0,dark:[],stars:[],seen:0,snd:true,got:0,base:{read:0,play:0,lab:0,dark:0}});
let S=Object.assign(fresh(),store.get(KEY)||{});
const save=()=>{S.call=callsign();S.ttl=TITLES[pathOf()][stageOf(light(S))];store.set(KEY,S);};
/* النور يُحسب من كل ما فعله الزائر في أفق، من المفاتيح نفسها التي يحفظها الموقع في جهازه: ما قرأه، ونجوم الصالة، واكتشافات القاعة، والأسرار.
   ويُضاف إليه ما فعله على كوكبه (S)، وما حمله معه برمز شخصيته من جهاز آخر (S.base). الحساب نفسه في meCount داخل الموقع (tools/patches/patch197.py)، فغيّرهما معًا. */
let SITE=null;
function site(){if(SITE)return SITE;const g=(k,d)=>{const v=store.get(k);return v==null?d:v;},ar=k=>{const v=g(k,[]);return Array.isArray(v)?v:[];},sum=a=>Array.isArray(a)?a.reduce((x,y)=>x+(+y||0),0):0,gm=g("ufuq-gm",{}),xp=g("ufuq-xp",{}).d||{},at=(v,...n)=>n.filter(x=>(+v||0)>=x).length,b=o=>(o||{}).best;
  return SITE={read:new Set([...ar("ufuq-read"),...S.read]).size+Math.floor(new Set(ar("ufuq-gloss-known")).size/3),
    play:["catch","sling","throw","sky","seasons"].reduce((a,k)=>a+sum((gm[k]||{}).stars),0)+at(b(gm.scale),8,15,25)+at(b(gm.guard),3,5,8),
    lab:Object.values(xp).reduce((a,x)=>a+sum(x),0),dark:new Set(ar("ufuq-eggs")).size+new Set(ar("ufuq-secrets")).size+new Set(ar("ufuq-eggx")).size+((g("ufuq-wow",{}).s||0)>=3?1:0)};}
const count=()=>{const q=site(),b=S.base||{};return {read:q.read+(b.read||0),play:q.play+S.play+(b.play||0),lab:q.lab+S.lab.length+(b.lab||0),dark:q.dark+S.dark.length+(b.dark||0)};};
const total=()=>{const c=count();return c.read+c.play+c.lab*2+c.dark*2+(S.obs?1:0);};
const light=s=>s.got||0; /* ما وصل الشخصية فعلًا. الباقي ينتظرها على كوكبها (news) */
const stageOf=n=>{let i=0;while(i<4&&n>=NEED[i+1])i++;return i;};
const pathOf=()=>{const c=count(),w={read:c.read,play:c.play*1.1,lab:c.lab*2,dark:c.dark*2};let b="read";for(const k of PATHS)if(w[k]>w[b])b=k;return b;};
const callsign=()=>NAMES[S.nm[0]]+" "+S.nm[1];
let preview=null; /* معاينة المستقبل */
const curStage=()=>preview?preview.stage:stageOf(light(S)), curPath=()=>preview?preview.path:pathOf(S);

/* ================= الصوت: كله مصنوع بالكود ================= */
const A={c:null};
function audio(){if(A.c||!S.snd)return A.c;const C=window.AudioContext||window.webkitAudioContext;if(!C)return null;
  try{const c=A.c=new C(),cp=c.createDynamicsCompressor();A.out=c.createGain();A.out.gain.value=.8;A.out.connect(cp);cp.connect(c.destination);
    const n=c.sampleRate*2.8,b=c.createBuffer(2,n,c.sampleRate);for(let k=0;k<2;k++){const d=b.getChannelData(k);let l=0;for(let i=0;i<n;i++){l+=((Math.random()*2-1)-l)*.45;d[i]=l*Math.pow(1-i/n,2.6);}}
    const rv=c.createConvolver();rv.buffer=b;A.rv=c.createGain();A.rv.gain.value=.55;A.rv.connect(rv);rv.connect(A.out);
    const nb=c.createBuffer(1,c.sampleRate*2,c.sampleRate),q=nb.getChannelData(0);for(let i=0;i<q.length;i++)q[i]=Math.random()*2-1;A.nb=nb;}catch(_){A.c=null;}return A.c;}
function tone(f,d,o={}){const c=audio();if(!c||!S.snd)return;const t=c.currentTime+(o.at||0),x=c.createOscillator(),g=c.createGain();x.type=o.type||"sine";x.frequency.setValueAtTime(f,t);if(o.to)x.frequency.exponentialRampToValueAtTime(o.to,t+d*(o.tk||1));
  g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(o.v||.2,t+(o.a||.008));g.gain.exponentialRampToValueAtTime(.0001,t+d);x.connect(g);let n=g;if(o.lp){const l=c.createBiquadFilter();l.type="lowpass";l.frequency.value=o.lp;g.connect(l);n=l;}n.connect(A.out);if(o.rv!==0)n.connect(A.rv);x.start(t);x.stop(t+d+.05);return {x,g};}
function noise(d,f0,f1,v,o={}){const c=audio();if(!c||!S.snd)return;const t=c.currentTime+(o.at||0),s=c.createBufferSource(),b=c.createBiquadFilter(),g=c.createGain();s.buffer=A.nb;s.loop=true;b.type=o.t||"bandpass";b.Q.value=o.q||.8;b.frequency.setValueAtTime(f0,t);b.frequency.exponentialRampToValueAtTime(f1,t+d);
  if(o.in){g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+d*.94);g.gain.linearRampToValueAtTime(.0001,t+d);}else{g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);}s.connect(b);b.connect(g);g.connect(A.out);g.connect(A.rv);s.start(t,Math.random());s.stop(t+d+.05);}
const mid=m=>440*Math.pow(2,(m-69)/12), PEN=[62,65,67,69,72,74,77,79,81,84,86];
const bell=(m,at,v)=>{tone(mid(m),1.6,{v:v||.12,at});tone(mid(m)*2.76,.7,{v:(v||.12)*.35,at});tone(mid(m)*5.4,.25,{v:(v||.12)*.18,at});};
const sfx={
  boom(){tone(150,2.6,{to:34,tk:.25,v:.95});tone(62,1.8,{to:28,v:.6,type:"triangle"});noise(1.6,5200,180,.5);noise(.12,2400,900,.5);[74,79,81,86,91].forEach((m,i)=>bell(m,.05+i*.05,.09));},
  pick(i){bell(PEN[i%PEN.length],0,.13);noise(.07,3000,5000,.05);},
  step(k){tone(k?150:128,.09,{to:62,v:.16,rv:0});noise(.05,900,400,.05);},
  jump(g){const d=clamp(1.4/Math.sqrt(g),.18,1.4);tone(220,d,{to:560+240/g,v:.16,type:"triangle"});noise(d*.7,500,2600,.06);},
  land(h){tone(130,.35,{to:42,v:clamp(.25+h*.12,.25,.8)});noise(.22,900,160,clamp(.1+h*.05,.1,.4));},
  star(i){[0,4,7,12].forEach((k,j)=>bell(74+k+(i%3)*2,j*.055,.10));},
  good(){[69,74,78,81].forEach((m,i)=>bell(m,i*.07,.12));},
  whoosh(){noise(.7,300,3400,.16,{in:true});},
  secret(){[74,73,69,66,62].forEach((m,i)=>bell(m,i*.16,.12));tone(49,2.4,{v:.4});},
  dizzy(){for(let i=0;i<6;i++)tone(700-i*70,.16,{to:380-i*30,at:i*.09,v:.1,type:"triangle"});},
  evolve(){tone(55,3.4,{to:220,tk:.8,v:.3,type:"sawtooth",lp:700,a:1.6});noise(2.2,200,7000,.34,{in:true});[50,57,62,65,69,74].forEach((m,i)=>tone(mid(m),2.2,{at:.2+i*.27,v:.09,type:"triangle",a:.05}));},
  chord(){[38,50,57,62,66,69,74,78].forEach(m=>{tone(mid(m),4.2,{v:.11,type:m<55?"triangle":"sine",a:.02});tone(mid(m)*1.004,4.2,{v:.06,a:.02});});},
  hit(i){bell(PEN[(i*2)%PEN.length]+12,0,.15);noise(.16,4200,900,.14);}
};
/* خلفية هادية: وتران يتبدلان ببطء، وجرس بعيد */
const PADS=[[50,57,64,65],[46,53,60,65],[43,55,62,65],[45,52,60,64]];let padI=0,padT=0;
function music(now){if(!A.c||!S.snd||now<padT||document.hidden)return;padT=now+7.6;PADS[padI++%4].forEach(m=>{tone(mid(m),10,{v:.030,a:3.4,type:"sawtooth",lp:520});tone(mid(m)*1.005,10,{v:.026,a:3.8,type:"triangle"});});
  for(let i=0;i<3;i++)if(Math.random()<.7)bell(PEN[Math.floor(Math.random()*PEN.length)],1+Math.random()*6,.022);}
const vib=p=>{try{navigator.vibrate&&navigator.vibrate(p);}catch(_){}};

/* ================= المحرّك ================= */
const cv=$("#gl"), gl=cv.getContext("webgl2",{antialias:false,alpha:false,powerPreference:"high-performance"});
const VS=`#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0,1);}`;
const FRAG=$("#frag").textContent.trim(),DEF=k=>FRAG.replace("precision highp float;","#define "+k+"\nprecision highp float;");
const VERS="#version 300 es\nprecision highp float;precision highp int;precision highp sampler2D;out vec4 O;\n";
/* الدمج الأخير: العالم + الشخصية + التوهج + الألوان */
const POST=VERS+`uniform sampler2D uA,uB,uC,uE;uniform vec2 uR,uD,uShk;uniform float uT,uM,uFl,uBl;
vec3 dec(vec4 c){return c.rgb*c.rgb*8.;}vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec4 cp(vec2 u){vec4 c=texture(uB,u);return vec4(dec(texture(uA,u))*(1.-c.a)+dec(c),c.a);}
vec3 grade(vec3 x){x*=.80;float l=dot(x,vec3(.25,.6,.15));x=max(mix(vec3(l),x,1.18),0.);x=pow(aces(x),vec3(1./2.2));return mix(x,x*x*(3.-2.*x),.34);}
void main(){vec2 u=gl_FragCoord.xy/uR;
 if(uM<.5){vec3 s=vec3(0);for(int i=0;i<16;i++){vec2 q=u+(vec2(float(i&3),float(i>>2))-1.5)*.25*uD;vec4 c=texture(uB,q);s+=max(dec(texture(uA,q))-1.05,0.)*(1.-c.a)+max(dec(c)-.75*max(c.a,.6),0.);}O=vec4(sqrt(min(s/16.,8.)/8.),1.);return;}
 if(uM<1.5){float w[5]=float[](.227,.194,.121,.054,.016);vec3 s=dec(texture(uA,u))*w[0];for(int i=1;i<5;i++){vec2 o=uD*float(i)*1.35;s+=(dec(texture(uA,u+o))+dec(texture(uA,u-o)))*w[i];}O=vec4(sqrt(min(s,8.)/8.),1.);return;}
 vec2 q=u+uShk;vec4 a=cp(q);vec3 c=sqrt(a.rgb),n=.25*(sqrt(cp(q+vec2(uD.x,0.)).rgb)+sqrt(cp(q-vec2(uD.x,0.)).rgb)+sqrt(cp(q+vec2(0.,uD.y)).rgb)+sqrt(cp(q-vec2(0.,uD.y)).rgb));c=max(c+clamp((c-n)*.55,-.07,.07),0.);c*=c;
 vec3 b=dec(texture(uC,q)),w=dec(texture(uE,q)),x=c+(b*.42+w*.34)*uBl;
 if(uM>2.5){float al=clamp(a.a+max(b.r+w.r,max(b.g+w.g,b.b+w.b))*.6,0.,1.);x=grade(x);O=vec4(x*al,al);return;}
 vec2 v=u-.5;x*=1.-dot(v,v)*.62;x=mix(grade(x),vec3(1.,.985,1.),uFl);x+=(fract(sin(dot(floor(gl_FragCoord.xy)+uT,vec2(12.9898,78.233)))*43758.5453)-.5)*.014;O=vec4(x,1.);}`;
/* تجميع العالم عبر الإطارات: كل إطار يضيف عيّنات جديدة، فتصل الصورة إلى دقة الشاشة كاملة */
const TAA=VERS+`uniform sampler2D uA,uB;uniform vec2 uR,uS,uJit;uniform vec3 uCam,uTgt,uPC,uPT;uniform float uFov,uPF,uDT,uStill,uW;const float RP=7.;
mat2 rt(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
vec4 hist(vec2 u){vec2 p=u*uR-.5,f=fract(p),i=floor(p)+.5;if(max(abs(f.x-round(f.x)),abs(f.y-round(f.y)))<.004)return texture(uB,u);
 vec2 w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w12=w1+w2,t0=(i-1.)/uR,t3=(i+2.)/uR,t12=(i+w2/w12)/uR;
 vec4 r=texture(uB,vec2(t12.x,t0.y))*w12.x*w0.y+texture(uB,vec2(t0.x,t12.y))*w0.x*w12.y+texture(uB,t12)*w12.x*w12.y+texture(uB,vec2(t3.x,t12.y))*w3.x*w12.y+texture(uB,vec2(t12.x,t3.y))*w12.x*w3.y;
 return max(r/(w12.x*w0.y+w0.x*w12.y+w12.x*w12.y+w3.x*w12.y+w12.x*w3.y),0.);}
void main(){vec2 u=gl_FragCoord.xy/uR,cp=u*uS-uJit;ivec2 k=ivec2(floor(cp)),mx=ivec2(uS)-1;vec4 lo=vec4(9),hi=vec4(-9),m1=vec4(0),m2=vec4(0),c=vec4(0);float sw=0.,best=0.,dn=1.;float sh=2.3*clamp(uR.x/uS.x*uR.x/uS.x*.40,1.,2.2);
 for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec4 s=texelFetch(uA,clamp(k+ivec2(x,y),ivec2(0),mx),0);dn=min(dn,s.a);s=s.a>.98?vec4(0):vec4(s.rgb,1.);vec2 o=vec2(k+ivec2(x,y))+.5-cp;float w=exp(-dot(o,o)*sh);c+=s*w;sw+=w;best=max(best,w);lo=min(lo,s);hi=max(hi,s);m1+=s;m2+=s*s;}
 c/=max(sw,1e-5);if(uW<.01){O=c;return;}m1/=9.;vec4 sd=sqrt(max(m2/9.-m1*m1,0.));
 vec3 f=normalize(uTgt-uCam),r=normalize(cross(f,vec3(0,1,0))),up=cross(r,f);vec2 v=(gl_FragCoord.xy-.5*uR)/uR.y;vec3 rd=normalize(f*uFov+v.x*r+v.y*up),d;
 if(dn>.98){d=rd;d.xy=rt(uDT*.25)*d.xy;}else{vec3 p=uCam+rd*dn*40.+vec3(0,RP,0);p.xy=rt(uDT)*p.xy;d=p-vec3(0,RP,0)-uPC;}
 vec3 pf=normalize(uPT-uPC),pr=normalize(cross(pf,vec3(0,1,0))),pu=cross(pr,pf);float z=dot(d,pf);vec2 h=vec2(dot(d,pr),dot(d,pu))*uPF/max(z,1e-3);h=h*vec2(uR.y/uR.x,1.)+.5;if(uStill>.5)h=u;
 vec4 H=hist(h);float W=uW;if(z<=0.||h.x<0.||h.y<0.||h.x>1.||h.y>1.)W=0.;
 vec4 e=(hi-lo)*.55+.012,a=uStill>.5?lo-e:max(lo,m1-sd*1.3),b=uStill>.5?hi+e:min(hi,m1+sd*1.3),hc=clamp(H,a,b);W*=1.-.55*smoothstep(.03,.3,length(hc.rgb-H.rgb));
 float w=max(best,.03);O=clamp((hc*W+c*w)/(W+w),vec4(0),vec4(1));O.rgb+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)*.0006*O.a;}`;
let PG={},ext=null,postP=null,vbo=null;
function prog(fs){const p=gl.createProgram();for(const [t,s] of [[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,fs]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(p,h);p["s"+t]=h;}gl.bindAttribLocation(p,0,"a");gl.linkProgram(p);return {p,u:{},ok:false};}
function ready(P){if(P.ok)return true;if(ext&&!gl.getProgramParameter(P.p,ext.COMPLETION_STATUS_KHR))return false;if(!gl.getProgramParameter(P.p,gl.LINK_STATUS)){console.error("GLSL",gl.getShaderInfoLog(P.p["s"+gl.FRAGMENT_SHADER])||gl.getProgramInfoLog(P.p));P.bad=true;return false;}return P.ok=true;}
const loc=(P,n)=>n in P.u?P.u[n]:(P.u[n]=gl.getUniformLocation(P.p,n));
const INT={uHead:1,uEye:1,uSuit:1,uAcc:1,uPath:1,uLet:1,uA:1,uB:1,uC:1,uE:1,uHst:1};let HDR=false;
function put(P,o){for(const k in o){const l=loc(P,k),v=o[k];if(!l)continue;if(INT[k])gl.uniform1i(l,v);else if(typeof v==="number")gl.uniform1f(l,v);else if(v.length===2)gl.uniform2fv(l,v);else gl.uniform3fv(l,v);}}
function target(w,h,f16=HDR){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,f16?gl.RGBA16F:gl.RGBA8,w,h,0,gl.RGBA,f16?gl.HALF_FLOAT:gl.UNSIGNED_BYTE,null);for(const [a,b] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);
  const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);return {t,f,w,h};}
const freeT=t=>{if(t){gl.deleteTexture(t.t);gl.deleteFramebuffer(t.f);}};
const fitT=(o,k,w,h)=>{w=Math.max(2,Math.round(w));h=Math.max(2,Math.round(h));if(o[k]&&o[k].w===w&&o[k].h===h)return false;freeT(o[k]);o[k]=target(w,h);return true;};
const glowT=(o,w,h)=>{fitT(o,"b1",w*.34,h*.34);fitT(o,"b2",w*.34,h*.34);fitT(o,"c1",w*.1,h*.1);fitT(o,"c2",w*.1,h*.1);};
const tex=(i,t)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);};
function draw(P,dst,o){gl.useProgram(P.p);gl.bindFramebuffer(gl.FRAMEBUFFER,dst?dst.f:null);const w=dst?dst.w:cv.width,h=dst?dst.h:cv.height;gl.viewport(0,0,w,h);put(P,Object.assign({uR:[w,h]},o));gl.drawArrays(gl.TRIANGLES,0,3);}
function clear(t){gl.bindFramebuffer(gl.FRAMEBUFFER,t.f);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);}
function glow(o,A,B){const P=postP;tex(1,A.t);tex(2,B.t);draw(P,o.b1,{uM:0,uA:1,uB:2,uC:1,uE:1,uD:[1/o.b1.w,1/o.b1.h]});const bl=(a,b,x,y)=>{tex(1,a.t);draw(P,b,{uM:1,uA:1,uB:1,uC:1,uE:1,uD:[x,y]});};
  bl(o.b1,o.b2,1/o.b1.w,0);bl(o.b2,o.b1,0,1/o.b1.h);bl(o.b1,o.c1,1/o.b1.w,0);bl(o.c1,o.c2,1/o.c1.w,0);bl(o.c2,o.c1,0,1/o.c1.h);bl(o.c1,o.c2,2/o.c1.w,0);bl(o.c2,o.c1,0,2/o.c1.h);}
function final(dst,o,A,B,x){tex(1,A.t);tex(2,B.t);tex(3,o.b1.t);tex(4,o.c1.t);const w=dst?dst.w:cv.width,h=dst?dst.h:cv.height;draw(postP,dst,Object.assign({uM:2,uA:1,uB:2,uC:3,uE:4,uD:[1/w,1/h],uShk:[0,0],uFl:0,uBl:1,uT:0},x));}
let letT=null;
function letters(){const c=document.createElement("canvas");c.width=768;c.height=128;const x=c.getContext("2d");x.fillStyle="#000";x.fillRect(0,0,768,128);x.textAlign="center";x.textBaseline="middle";x.font='700 78px Cairo,Tahoma,sans-serif';
  const L="أفقنجم";for(let p=0;p<2;p++){x.filter="none";x.shadowColor=p?"transparent":"#0f0";x.shadowBlur=p?0:26;x.globalCompositeOperation=p?"lighter":"source-over";x.fillStyle=p?"#f00":"#0f0";for(let i=0;i<6;i++)x.fillText(L[i],i*128+64,62);}
  letT=letT||gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,letT);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,c);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);for(const [a,b] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);}
const look=(o={})=>{const c=COLS[o.col??S.col];return {uHead:o.head??S.head,uEye:o.eye??S.eye,uSuit:o.suit??S.suit,uAcc:o.acc??S.acc,uC1:c[1],uC2:c[2],uC3:c[3]};};
const REST={uT:2.2,uFov:1.75,uStage:0,uPath:0,uFace:0,uJump:0,uWalk:0,uWalkA:0,uBlink:0,uWave:0,uSq:1,uShow:1,uHappy:0,uLook:[0,0],uTh:0,uDawn:.8,uSkyY:.25,uEvo:0,uOpen:0,uMode:0,uOrb:0,uCut:0,uGnd:0,uJit:[0,0],uMn:[0,0,.042]};
/* لقطة ثابتة: للمصغّرات، وللصورة التي ترافق الزائر في رأس الموقع، وللبطاقة */
function snap(w,h,u,world,cut){if(!ready(PG.c)||!ready(PG.s)||!ready(postP))return null;const o={},t=target(w,h,false);o.c=target(w,h);o.s=target(cut?2:w,cut?2:h);glowT(o,Math.min(w,460),Math.min(w,460)*h/w);gl.disable(gl.BLEND);const U=Object.assign({uLet:0},REST,hourSky(),look(),{uCut:cut?1:0},u);tex(0,letT);
  if(cut)clear(o.s);else{tex(1,letT);draw(PG.s,o.s,Object.assign(U,{uHst:1,uUse:0}));}draw(PG.c,o.c,U);glow(o,o.s,o.c);final(t,o,o.s,o.c,{uM:cut?3:2});
  const px=new Uint8ClampedArray(w*h*4);gl.bindFramebuffer(gl.FRAMEBUFFER,t.f);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,px);for(const k in o)freeT(o[k]);freeT(t);
  const c=document.createElement("canvas");c.width=w;c.height=h;const x=c.getContext("2d"),im=x.createImageData(w,h);for(let y=0;y<h;y++){const s=(h-1-y)*w*4,d=y*w*4;for(let i=0;i<w*4;i+=4){const a=px[s+i+3]||1;for(let k=0;k<3;k++)im.data[d+i+k]=cut?px[s+i+k]*255/a:px[s+i+k];im.data[d+i+3]=cut?px[s+i+3]:255;}}x.putImageData(im,0,0);return c;}

/* ================= المشهد الحي ================= */
const V={cam:[0,1.55,5.2],tgt:[0,1.25,0],fov:1.75,show:0,orb:0,dawn:0,flash:0,moon:0,shake:0,face:0,jump:0,sq:1,walk:0,walkA:0,wave:0,blink:1,happy:0,lx:0,ly:0,evo:0,open:0,stage:0,skyY:.25,pos:1,eye:null};
let world=false, W=0,H=0;
const tw=[];
function to(key,v,ms,e=ease,d=0){return new Promise(r=>{for(let i=tw.length;i--;)if(tw[i].key===key){tw[i].r();tw.splice(i,1);}tw.push({key,a:null,b:v,t0:performance.now()+d*(window.__FAST||1),ms:Math.max(1,ms*(window.__FAST||1)),e,r});});}
function tweens(now){for(let i=tw.length;i--;){const w=tw[i];if(now<w.t0)continue;if(w.a===null)w.a=Array.isArray(V[w.key])?V[w.key].slice():V[w.key];const k=clamp((now-w.t0)/w.ms,0,1),q=w.e(k);V[w.key]=Array.isArray(w.b)?w.b.map((b,j)=>lerp(w.a[j],b,q)):lerp(w.a,w.b,q);if(k>=1){tw.splice(i,1);w.r();}}}
function resize(){W=innerWidth;H=innerHeight;fx.width=W*FD;fx.height=H*FD;fx.style.width=W+"px";fx.style.height=H+"px";}
/* الدقة: تُقاس كلفة الرسم الفعلية وتُرفع إلى أوضح ما يقدر عليه الجهاز، دون أن تتقطع الحركة */
const DPR=()=>window.devicePixelRatio||1, Q={w:window.__Q||1.15,c:window.__Q||Math.min(DPR(),2.1),topW:9,topC:9,base:0,med:16.7,cost:0,ls:[],iv:[],n:0,cool:0}, G={}, Prev={};
let histOK=0,cur=0,jit=0,interacted=0;
function sized(){const d=DPR(),out=Math.min(d,Math.sqrt(3.1e6/(W*H)),window.__Q?9:world?(Q.w<.55?1.5:Q.w<.75?2:9):(Q.c<.95?1.5:Q.c<1.25?2:9)),ow=Math.round(W*out),oh=Math.round(H*out);if(cv.width!==ow||cv.height!==oh){cv.width=ow;cv.height=oh;}
  fitT(G,"a",ow,oh);if(world){const a=fitT(G,"h0",ow,oh),b=fitT(G,"h1",ow,oh);if(a||b)histOK=0;}const ws=Math.min(Q.w,out),cs=world?Math.min(Math.max(Q.w*1.7,.9),out):Math.min(Q.c,out);if(world)fitT(G,"w",W*ws,H*ws);fitT(G,"c",W*cs,H*cs);glowT(G,W,H);}
const px1=new Uint8Array(4),syncGL=()=>{gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px1);};
function adapt(raw){if(window.__Q)return;Q.iv.push(raw*1000);if(Q.iv.length>40)Q.iv.shift();Q.med=Q.iv.slice().sort((a,b)=>a-b)[Q.iv.length>>1];}
function judge(ms){Q.ls.push(ms);if(Q.ls.length>3)Q.ls.shift();if(Q.cool>0){Q.cool--;return;}if(Q.ls.length<3)return;const c=Q.cost=Math.min(...Q.ls);
  /* وضع توفير الطاقة يثبّت الشاشة على ٣٠ إطارًا: عندها الوقت المتاح لكل إطار أطول، فلا نخفض الدقة بلا سبب */
  if(!Q.base&&interacted&&performance.now()-interacted>1500&&c<14&&Q.iv.length>=40){if(Q.med>28)Q.base=33;}if(Q.base&&Q.med<22)Q.base=0;
  const B=Q.base?22:11.5,k=world?"w":"c",top=world?"topW":"topC",mx=Math.min(world?DPR()*.85:DPR(),Q[top]);let f=1;
  if(c>B*1.12||(Q.med>42&&c>8))f=clamp(Math.sqrt(B*.9/c),.68,.93);else if(c<B*.62&&Q[k]<mx-.02)f=clamp(Math.sqrt(B*.82/Math.max(c,1)),1.04,1.22);
  if(f===1)return;if(f<1&&Q.up===k)Q[top]=Q[k]*.96;Q.up=f>1?k:"";Q[k]=clamp(Q[k]*f,world?.42:.8,mx);Q.ls=[];Q.cool=1;}
const halton=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b);}return r;};
function render(U){const probe=!window.__Q&&++Q.n%(Q.ls.length<3?9:26)===0;let t0=0;if(probe){syncGL();t0=performance.now();}
  sized();tex(0,letT);const A=G.a;
  if(world){const wt=G.w,c=U.uCam,t=U.uTgt,p=Prev,still=!!p.c&&p.f===U.uFov&&p.th===U.uTh&&c.every((v,i)=>v===p.c[i])&&t.every((v,i)=>v===p.t[i]);jit=(jit+1)%48;const j=[halton(jit+1,2)-.5,halton(jit+1,3)-.5];draw(PG.w,wt,Object.assign(U,{uJit:j}));
    const src=cur?G.h1:G.h0,dst=cur?G.h0:G.h1,ok=histOK&&p.c;tex(1,wt.t);tex(2,src.t);draw(PG.t,dst,{uA:1,uB:2,uS:[wt.w,wt.h],uJit:j,uCam:c,uTgt:t,uFov:U.uFov,uPC:ok?p.c:c,uPT:ok?p.t:t,uPF:ok?p.f:U.uFov,uDT:ok?p.th-U.uTh:0,uStill:still?1:0,uW:ok?Math.min(histOK*.45,HDR?(still?10:3.4):3):0});cur^=1;histOK++;if(!still)histOK=Math.min(histOK,9);p.c=c.slice();p.t=t.slice();p.f=U.uFov;p.th=U.uTh;
    tex(1,dst.t);draw(PG.s,A,Object.assign(U,{uJit:[0,0],uHst:1,uUse:1}));
  }else{tex(1,letT);draw(PG.s,A,Object.assign(U,{uJit:[0,0],uHst:1,uUse:0}));histOK=0;cur=0;Prev.c=null;}
  if(ready(PG.c))draw(PG.c,G.c,Object.assign(U,{uJit:[0,0]}));else clear(G.c);
  glow(G,A,G.c);const sh=V.shake;final(null,G,A,G.c,{uT:U.uT%97,uFl:V.flash,uBl:world?.86:1,uShk:sh>.001?[(Math.random()-.5)*sh*.11,(Math.random()-.5)*sh*.06]:[0,0]});
  G.n=(G.n||0)+1;if(probe){syncGL();judge(performance.now()-t0);}}
/* لون الأفق يتبع ساعة الزائر: وردي فجرًا، أزرق نهارًا، ذهبي غروبًا، ودافئ ليلًا */
const SKYH=[[0,[.62,.20,.26],[1.3,.55,.28]],[4.4,[.62,.20,.26],[1.3,.55,.28]],[5.6,[.95,.30,.46],[1.45,.62,.58]],[7.4,[.70,.36,.62],[1.2,.72,.80]],[9,[.18,.34,.78],[.42,.80,1.30]],[15.4,[.18,.34,.78],[.42,.80,1.30]],[17,[1.05,.36,.12],[1.95,.74,.18]],[18.6,[.72,.22,.24],[1.4,.55,.28]],[24,[.62,.20,.26],[1.3,.55,.28]]];
function hourSky(){const d=new Date(),h=window.__H??d.getHours()+d.getMinutes()/60;let i=0;while(i<SKYH.length-2&&h>=SKYH[i+1][0])i++;const a=SKYH[i],b=SKYH[i+1],k=clamp((h-a[0])/(b[0]-a[0]),0,1);return {uH1:a[1].map((v,j)=>lerp(v,b[1][j],k)),uH2:a[2].map((v,j)=>lerp(v,b[2][j],k))};}
/* قمر الليلة: نفس حساب صفحة السماء في أفق */
const SYN=29.530588853,NEW_REF=Date.UTC(2027,7,2,10,5);
function moon(){const d=new Date();if(d.getHours()<6)d.setDate(d.getDate()-1);d.setHours(24,0,0,0);let a=((+d-NEW_REF)/864e5)%SYN;if(a<0)a+=SYN;const f=a/SYN;return {f,il:(1-Math.cos(TAU*f))/2,name:(f<.03||f>.97)?"محاق":f<.22?"هلال متزايد":f<.28?"تربيع أول":f<.47?"أحدب متزايد":f<.53?"بدر":f<.72?"أحدب متناقص":f<.78?"تربيع أخير":"هلال متناقص"};}
let MOON=moon();
function moonXY(){const M=nrm3([-.125,.372,-1]),f=nrm3(sub(V.tgt,V.cam)),r=nrm3(cross(f,[0,1,0])),u=cross(r,f),z=dot(M,f),F=worldFov()*V.fov;return [W/2+dot(M,r)/z*F*H,H/2-dot(M,u)/z*F*H,.042*F*H];}
/* وحده: يرقص إذا تركته، ثم ينام */
const I={k:"",t:0,j:0,f:0,w:0,s:1,b:0,ly:0,h:0,z:0,e:0};
function alive(){idleT=performance.now();parts=parts.filter(p=>!p.zz);if(I.k==="sleep"){I.k="";squash();sfx.pick(4);to("jump",.35,160,out).then(()=>to("jump",0,200,x=>x*x));}else I.k="";}
function idle(dt,now){const q=(now-idleT)/1000,ok=mode==="world"&&!busy&&goal===null&&!hold&&!down&&!RM;if(!ok){I.k="";idleT=now;}
  else if(!I.k&&q>13&&q<21){I.k="dance";I.t=now;I.e=0;}else if(I.k==="dance"&&q>21){I.k="";}else if(!I.k&&q>34){I.k="sleep";I.t=now;I.z=.9;}
  const t=(now-I.t)/1000,k=1-Math.exp(-dt*9);let T={j:0,f:0,w:0,s:1,b:0,ly:0,h:0};
  if(I.k==="dance"){const b=t*2.1,s=Math.abs(Math.sin(b*Math.PI));T={j:.20*s,f:.55*Math.sin(b*Math.PI*.5),w:Math.sin(b*Math.PI*.25)>0?1:0,s:1+.07*(s-.5),b:0,ly:-.08,h:1};if(Math.floor(b)!==I.e){I.e=Math.floor(b);bell(PEN[(I.e*3)%7]+(I.e%4===3?12:0),0,.028);if(I.e%2)dust(.7);}}
  if(I.k==="sleep"){T={j:0,f:.22,w:0,s:.955+.022*Math.sin(t*1.7),b:1,ly:.34,h:0};I.z-=dt;if(I.z<0){I.z=1.5;const h=headXY();parts.push({zz:1,x:h[0]+h[2]*.7,y:h[1]-h[2]*.6,l:0,d:2.6,r:19+Math.random()*10});}}
  for(const n of ["j","f","w","s","ly"])I[n]=lerp(I[n],T[n],n==="j"?1-Math.exp(-dt*30):k);I.b=T.b;I.h=T.h;}
const asp=()=>W/Math.max(1,H);
const worldFov=()=>clamp(asp()*2.25,.86,1.25), charFov=()=>clamp(asp()*3.3,1.15,1.8);
/* ---- الرمش والنظرة ---- */
let nextBlink=0,blinkT=-1,gazeT=0,gz=[0,0],ptr=null,dragYaw=0,idleT=performance.now(),nightTold=false;
const isNight=()=>{const h=new Date().getHours();return h<4;};
/* ---- المشي ---- */
let vel=0,goal=null,lap=0,lastPos=1,stepK=0;
function walk(dt){if(!world||busy)return;
  if(goal!==null){const d=goal-V.pos,s=Math.sign(d);if(Math.abs(d)<.012){V.pos=goal;goal=null;vel=0;arrive();}else vel=lerp(vel,s*clamp(Math.abs(d)*3.2,.22,.95),1-Math.exp(-dt*7));}
  else if(hold){vel=lerp(vel,hold*.72,1-Math.exp(-dt*6));}
  else vel*=Math.exp(-dt*5);
  if(Math.abs(vel)<.01)vel=0;const dp=vel*dt;V.pos+=dp;V.walkA=clamp(Math.abs(vel)/.45,0,1);V.walk+=Math.abs(dp)*15.5;
  const k=Math.floor(V.walk/Math.PI);if(k!==stepK&&V.walkA>.3){stepK=k;sfx.step(k&1);dust(V.walkA);}
  const fT=V.walkA>.12?-Math.sign(vel)*.95:0;V.face=lerp(V.face,fT+dragYaw,1-Math.exp(-dt*8));
  if(dp){lap=Math.sign(lap)===Math.sign(dp)||!lap?lap+dp:dp;if(Math.abs(lap)>=8&&!S.dark.includes("lap"))secret("lap");}
  near();}
let last=performance.now(),dead=false;
function loop(now){if(dead)return;requestAnimationFrame(loop);const raw=(now-last)/1000;last=now;const dt=Math.min(raw,.06);
  tweens(now);music(now/1000);
  if(ready(PG.c)&&!PG.w)PG.w=prog(DEF("WORLDP"));if(PG.c.bad||PG.s.bad||PG.t.bad||(PG.w&&PG.w.bad)){fail();return;}
  walk(dt);idle(dt,now);adapt(raw);V.moon=lerp(V.moon,world&&(mode==="world"||mode==="lab"||mode==="fall")?1:0,1-Math.exp(-dt*2.2));
  /* رمش */
  let bl=V.blink;if(!bl&&V.show>.5){if(now>nextBlink){blinkT=now;nextBlink=now+2200+Math.random()*3400;}const q=(now-blinkT)/150;if(q<1)bl=Math.sin(q*Math.PI);}
  if(now>gazeT){gazeT=now+1800+Math.random()*2600;gz=Math.random()<.45?[0,0]:[(Math.random()-.5)*.8,(Math.random()-.5)*.35];}
  const g=ptr||gz,kk=1-Math.exp(-dt*7);V.lx=lerp(V.lx,g[0]+(V.lookX||0),kk);V.ly=lerp(V.ly,g[1]+(V.lookY||0),kk);
  if(!world){V.face=lerp(V.face,dragYaw+(V.faceTo||0),1-Math.exp(-dt*9));if(!down)dragYaw*=Math.exp(-dt*1.1);}else if(!down)dragYaw*=Math.exp(-dt*2.5);
  if(ready(PG.s)&&ready(postP)&&(!world||ready(PG.w)&&ready(PG.t))&&!document.hidden){const cam=V.cam.slice(),tg=V.tgt.slice();
    if(!RM&&!world){cam[0]+=Math.sin(now*.00031)*.10;cam[1]+=Math.sin(now*.00043)*.05;}
    const U=Object.assign({uLet:0},look(),hourSky(),{uT:(now/1000)%600,uCam:cam,uTgt:tg,uFov:world?worldFov()*V.fov:charFov()*V.fov,uStage:V.stage,uPath:PATHS.indexOf(curPath()),uFace:V.face+I.f,uJump:V.jump+I.j,uWalk:V.walk,uWalkA:V.walkA,uBlink:Math.max(bl,I.b),uWave:Math.max(V.wave,I.w),uSq:V.sq*I.s,uShow:V.show,uHappy:V.happy>.5||I.h?1:0,uLook:[V.lx,V.ly+I.ly],uTh:-V.pos*SC,uDawn:V.dawn,uSkyY:V.skyY,uEvo:V.evo,uOpen:V.open,uMode:S.dark.length,uOrb:V.orb,uCut:0,uGnd:world?1:0,uMn:[MOON.f,V.moon,.042]});
    if(V.eye!==null)U.uEye=V.eye;render(U);}
  kfSky(now);fxDraw(dt,now);if(tick)tick(dt,now);}
/* 3.21: أيام «ليلة الألف» تنطلق الألعاب النارية فوق كوكبه (tools/fest/when.json) */
const KF_END=/*KEND*/0;let kfT=4200,kfS=0;
function kfSky(now){if(now<kfT||RM||document.hidden||!world||mode!=="world"||Date.now()>=KF_END)return;kfT=now+3200+Math.random()*3800;const x=W*(.14+.72*Math.random()),y=H*(.13+.16*Math.random());burst(x,y,90,360,["#ffd37a","#c9a2ff","#ff93c6","#86dcff"][Math.floor(Math.random()*4)],{g:52,d:1.6,r:2.2,t:.075});burst(x,y,22,130,"#fff",{d:1.1});if(!kfS++)say("أفق يحتفل: وصلنا /*KN*/ زيارة");}

/* ================= الشرر ================= */
const fx=$("#fx"),FD=Math.min(devicePixelRatio||1,2),X=fx.getContext("2d");let parts=[];
const rgb=(i=S.col,k=3)=>"rgb("+COLS[i][k].map(v=>Math.round(v*255)).join(",")+")";
function headXY(){/* مكان الرأس على الشاشة */const s=.80+.062*V.stage,p=[0,V.jump+1.62*s,0],c=V.cam,t=V.tgt;const f=nrm3(sub(t,c)),r=nrm3(cross(f,[0,1,0])),u=cross(r,f),d=sub(p,c),z=dot(d,f),F=(world?worldFov():charFov())*V.fov;return [W/2+dot(d,r)/z*F*H,H/2-dot(d,u)/z*F*H,.58*s/z*F*H];}
const sub=(a,b)=>a.map((v,i)=>v-b[i]),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nrm3=a=>{const l=Math.hypot(...a)||1;return a.map(v=>v/l);};
function burst(x,y,n,sp,col,o={}){if(RM)n=Math.min(n,14);for(let i=0;i<n;i++){const a=o.up?-Math.PI/2+(Math.random()-.5)*o.up:Math.random()*TAU,v=sp*(.25+Math.random());parts.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,g:o.g||0,l:0,d:(o.d||.9)*(.5+Math.random()*.8),r:(o.r||2)*(.5+Math.random()),c:Math.random()<.3?"#fff":col,t:o.t||.04,dr:o.dr??1.8});}}
function converge(x,y,n,col){for(let i=0;i<n;i++){const a=Math.random()*TAU,R=Math.max(W,H)*(.35+Math.random()*.4);parts.push({x:x+Math.cos(a)*R,y:y+Math.sin(a)*R,hx:x,hy:y,l:0,d:.35+Math.random()*.4,r:1.6,c:Math.random()<.4?"#fff":col,in:1,sx:x+Math.cos(a)*R,sy:y+Math.sin(a)*R});}}
function dust(k){const h=headXY(),y=h[1]+h[2]*2.65;burst(W/2,y,3,26*k,"rgba(190,150,255,.8)",{up:2.6,d:.4,r:1.6,g:60});}
function flyLight(x,y,done){const t0=performance.now();parts.push({fly:1,x0:x,y0:y,t0,d:.85*(window.__FAST||1)*1000,done,l:0,c:rgb()});}
function fxDraw(dt,now){X.setTransform(FD,0,0,FD,0,0);X.clearRect(0,0,W,H);X.globalCompositeOperation="lighter";X.lineCap="round";
  parts=parts.filter(p=>{
    if(p.fly){const k=(now-p.t0)/p.d;if(k>=1){const h=headXY();burst(h[0],h[1],40,260,p.c);p.done&&p.done();return false;}const h=headXY(),q=ease(k),cx=(p.x0+h[0])/2+90,cy=Math.min(p.y0,h[1])-90;for(let j=0;j<16;j++){const s=clamp(q-j*.014,0,1),ax=lerp(lerp(p.x0,cx,s),lerp(cx,h[0],s),s),ay=lerp(lerp(p.y0,cy,s),lerp(cy,h[1],s),s);X.globalAlpha=(1-j/16)*.9;X.fillStyle=j<3?"#fff":p.c;X.beginPath();X.arc(ax,ay,7*(1-j/18),0,TAU);X.fill();}return true;}
    p.l+=dt;const k=p.l/p.d;if(k>=1)return false;
    if(p.zz){X.globalAlpha=Math.sin(k*Math.PI)*.9;X.fillStyle="#fff";X.shadowColor=rgb();X.shadowBlur=8;X.font="900 "+(p.r*(1+k*.9))+"px Cairo,Tahoma,sans-serif";X.fillText("z",p.x+Math.sin(k*7)*9+k*26,p.y-k*74);X.shadowBlur=0;return true;}
    if(p.in){const q=k*k*k,x=lerp(p.sx,p.hx,q),y=lerp(p.sy,p.hy,q),q2=Math.max(0,k-.09)**3;X.globalAlpha=k;X.strokeStyle=p.c;X.lineWidth=p.r;X.beginPath();X.moveTo(lerp(p.sx,p.hx,q2),lerp(p.sy,p.hy,q2));X.lineTo(x,y);X.stroke();return true;}
    const f=Math.exp(-dt*p.dr);p.vx*=f;p.vy=p.vy*f+p.g*dt;const ox=p.x,oy=p.y;p.x+=p.vx*dt;p.y+=p.vy*dt;X.globalAlpha=(1-k)*(1-k);X.strokeStyle=p.c;X.lineWidth=p.r*(1-k*.5);X.beginPath();X.moveTo(ox-p.vx*p.t,oy-p.vy*p.t);X.lineTo(p.x+.01,p.y);X.stroke();return true;});
  X.globalAlpha=1;}

/* ================= واجهة: شي واحد في كل لحظة ================= */
const ui=$("#ui");let busy=true,hold=0,tick=null,down=false,mode="intro";
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;};
function fit(ms=700,o={}){const p=$("#panel"),ph=p.classList.contains("on")&&!p.classList.contains("flat")?p.offsetHeight-22:0,F=(world?worldFov():charFov()),fh=Math.max(120,H-ph-(o.top||0)),s=.80+.062*V.stage,h=(o.h||3.0)*s,z=clamp(h*F*H/fh,o.min||3.6,11),dy=(ph-(o.top||0))/2/H*z/F;to("cam",[0,1.25+.05*z,z],ms);to("tgt",[0,(o.y||1.22)*s-dy,0],ms);to("fov",1,ms);}
const door=(h,t)=>{const a=el("a","link door",t);a.href="../"+h;return a;};
const btn=(x,c,f)=>{const b=el("button",c,x);b.type="button";b.onclick=f;return b;};
function big(t,sub,ms=2600,cls=""){const d=$("#big");d.className="big "+cls;d.replaceChildren(el("strong",null,t));if(sub)d.append(el("span",null,sub));void d.offsetWidth;d.classList.add("on");clearTimeout(big.t);if(ms)big.t=setTimeout(()=>d.classList.remove("on"),ms*(window.__FAST||1));}
const bigOff=()=>{clearTimeout(big.t);$("#big").classList.remove("on");};
function say(t,ms=3600){const d=$("#say");d.textContent=t;d.classList.add("on");clearTimeout(say.t);say.t=setTimeout(()=>d.classList.remove("on"),ms);}
function panel(...n){const p=$("#panel");p.replaceChildren(...n);p.classList.remove("flat");p.classList.toggle("on",n.length>0);p.scrollTop=0;}
function hud(){const on=mode==="world"&&!busy;$("#hud").hidden=!on;if(!on)return;const n=light(S),st=stageOf(n),a=NEED[st],b=NEED[st+1];$("#h-t").textContent=TITLES[pathOf(S)][st];$("#h-n").textContent=b?"باقي "+lightWord(b-n)+" لتكبر":"نورك اكتمل";$("#h-r").style.strokeDashoffset=String(132*(1-(b?(n-a)/(b-a):1)));}
const lightWord=n=>n===1?"نور واحد":n===2?"نوران":n<=10?n+" أنوار":n+" نورًا";
let avT=0;function avatar(){clearTimeout(avT);avT=setTimeout(()=>{const c=snap(192,192,{uCam:[0,1.5,4.2],uTgt:[0,1.62*(.80+.062*Math.min(1,curStage())),0],uFov:2.35,uStage:Math.min(1,curStage())},false,true);if(c){const u=c.toDataURL();store.set(AVK,u);document.querySelectorAll(".me-av").forEach(i=>i.src=u);save();}},60);}
const squash=()=>{V.sq=.72;to("sq",1,620,back);};
const cheer=async()=>{V.happy=1;to("jump",.45,190,out).then(()=>to("jump",0,230,x=>x*x)).then(squash);await wait(1300);V.happy=0;};

/* ---------- ١. الولادة ---------- */
async function intro(){mode="intro";busy=true;world=false;V.show=0;V.orb=0;V.dawn=0;V.cam=[0,1.5,5.4];V.tgt=[0,1.3,0];V.stage=0;V.blink=1;hud();panel();
  await wait(500);big("أفق يراك منذ أول زيارة",null,0,"mid");to("orb",.16,3600);await wait(2500);bigOff();await wait(650);big("لكنه لم يرَ وجهك بعد",null,0,"mid");await wait(2300);while(!ready(PG.c)){if(PG.c.bad)return;await wait(60);}bigOff();to("orb",.42,900);await wait(700);
  const hint=$("#hint");hint.textContent="المس النور";hint.classList.add("on");
  await new Promise(done=>{const z=$("#touch");z.hidden=false;let going=false;const go=e=>{if(going)return;going=true;e&&e.preventDefault&&e.preventDefault();audio();if(A.c&&A.c.state==="suspended")A.c.resume();hint.classList.remove("on");z.hidden=true;done();};z.onpointerdown=go;z.onclick=go;});
  /* شحن */
  const h=headXY();tone(70,1.7,{to:520,v:.32,type:"sawtooth",lp:900,a:.9});noise(1.65,180,8000,.42,{in:true});[50,57,62,69].forEach((m,i)=>tone(mid(m),1.7-i*.3,{at:i*.3,v:.09,type:"triangle",a:.2}));vib([20,60,20,50,30,40,40,30,60]);
  to("orb",1.7,1600,x=>x*x);to("shake",.10,1600,x=>x*x*x);to("fov",1.22,1600,x=>x*x*x);for(let i=0;i<9;i++)setTimeout(()=>converge(h[0],h[1],22,rgb()),i*160*(window.__FAST||1));
  await wait(1650);
  /* انفجار */
  sfx.boom();vib(180);V.flash=1;V.orb=0;V.show=1;V.sq=.6;V.stage=0;V.dawn=1.5;V.shake=.3;V.fov=.86;V.jump=.0;
  burst(h[0],h[1],230,900,rgb(),{r:2.6,d:1.5,t:.05});burst(h[0],h[1],90,340,"#ffd9a0",{r:2.2,d:2.2,dr:1.1});
  to("flash",0,900,out);to("shake",0,900,out);to("fov",1,1500,back);to("dawn",.85,2600);to("sq",1,1100,back);
  await wait(1500);
  /* أول رمشة */
  V.lookX=0;V.blink=.55;await wait(260);V.blink=1;await wait(320);V.blink=0;bell(81,0,.12);await wait(500);V.lookX=.75;await wait(650);V.lookX=-.75;await wait(700);V.lookX=0;V.lookY=0;await wait(500);
  big("هذا أنت","نور جديد وصل إلى أفق",0);sfx.good();V.happy=1;to("wave",1,300);await wait(1700);to("wave",0,400);V.happy=0;
  S.born=1;save();
  const w=()=>{const c=el("div","ed");c.append(btn("شكّل ملامحك","go",()=>{bigOff();sfx.pick(3);editor(0,true);}),btn("عندي رمز شخصية","link",()=>{bigOff();code(w,1);}));panel(c);};w();}

/* ---------- ٢. الملامح: سؤال واحد في كل مرة ---------- */
const STEPS=[["head","من أي شيء صُنعت؟"],["col","ما لون نورك؟"],["eye","كيف تنظر إلى الكون؟"],["suit","ماذا ترتدي؟"],["acc","ولمستك الأخيرة؟"],["nm","ما نداؤك في الفضاء؟"]];
let thumbs={};
function thumb(k,i){const id=[k,i,S.col,k==="eye"||k==="suit"||k==="acc"?S.head:"",k==="acc"?S.eye:""].join();if(thumbs[id])return thumbs[id];const o={head:{},eye:{},suit:{},acc:{}}[k],u=look({[k]:i,...(k==="head"?{acc:0}:{})});
  const c=snap(192,192,Object.assign(u,k==="suit"?{uCam:[0,.8,4.6],uTgt:[0,.68,0],uFov:2.3}:k==="eye"?{uCam:[0,1.35,3.4],uTgt:[0,1.29,0],uFov:3.0}:{uCam:[0,1.5,4.6],uTgt:[0,1.36,0],uFov:k==="acc"?2.35:2.45}),false,true);return thumbs[id]=c?c.toDataURL():"";}
function editor(i,first){mode="edit";busy=true;hud();world=false;V.show=1;V.jump=0;V.walkA=0;V.dawn=.85;V.stage=Math.min(curStage(),preview?4:curStage());V.faceTo=0;
  const [k,q]=STEPS[i],close=k==="eye"||k==="head"||k==="acc";
  const box=el("div","ed"),h=el("h2",null,q),row=el("div","opts "+k);box.append(h);
  const setO=(n,b)=>{const L=k==="suit"?SUITS[n]:k==="acc"?ACCS[n]:null;if(L&&L[1]&&!L[1](S)){say("مقفل: "+L[2]);tone(180,.2,{to:120,v:.12,type:"triangle"});return;}
    S[k]=n;save();row.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b));sfx.pick(n+2);squash();const p=headXY();burst(p[0],p[1],34,300,rgb());if(k==="col")thumbs={};if(k==="suit"){V.faceTo=.0;dragYaw=.9;}avatar();};
  if(k==="nm"){const nm=el("p","nm",callsign()),re=btn("نداء آخر","soft",()=>{S.nm=[(S.nm[0]+1+Math.floor(Math.random()*(NAMES.length-1)))%NAMES.length,10+Math.floor(Math.random()*89)];nm.textContent=callsign();save();sfx.pick(S.nm[0]);squash();});
    box.append(nm,el("p","note","من أسماء النجوم العربية. لا نطلب اسمك الحقيقي، ولا نرسل شيئًا إلى أي مكان."),re);}
  else{const L={head:HEADS,col:COLS.map(c=>c[0]),eye:EYES,suit:SUITS.map(s=>s[0]),acc:ACCS.map(s=>s[0])}[k];
    L.forEach((t,n)=>{const lk=k==="suit"?SUITS[n][1]:k==="acc"?ACCS[n][1]:null,locked=lk&&!lk(S),hat=k==="acc"&&n===6;const b=el("button","op"+(locked?" lock":""));b.type="button";b.setAttribute("aria-pressed",S[k]===n);
      if(k==="col"){const i_=el("i","sw");i_.style.background=`radial-gradient(circle at 34% 30%,${rgb(n,2)},${rgb(n,1)} 62%)`;b.append(i_);}else{const im=el("img");im.alt="";im.width=60;im.height=60;b.append(im);if(!(hat&&locked))setTimeout(()=>{const s=thumb(k,n);if(s)im.src=s;},30+n*40);else im.remove();}
      b.append(el("small",null,hat?(locked?"؟؟؟":"قبعة هيوستن"):t));if(locked)b.append(el("span","sr","مقفل: "+(SUITS[n]&&k==="suit"?SUITS[n][2]:ACCS[n][2])));b.onclick=()=>setO(n,b);row.append(b);});
    box.append(row);}
  const nav=el("div","nav");if(i>0)nav.append(btn("السابق","soft",()=>editor(i-1,first)));
  const lastS=i===STEPS.length-1;nav.append(btn(lastS?(first?"انزل إلى كوكبك":"تم"):"التالي","go",()=>{sfx.pick(i+4);if(!lastS)editor(i+1,first);else descend(first);}));
  const dots=el("div","dots");STEPS.forEach((_,j)=>dots.append(el("i",j===i?"on":"")));dots.setAttribute("aria-label","الخطوة "+(i+1)+" من "+STEPS.length);
  box.append(nav,dots);panel(box);fit(700,close?{h:2.35,y:1.55}:{});
  const pr=row.querySelector('[aria-pressed="true"]');if(pr)setTimeout(()=>{row.scrollLeft+=pr.getBoundingClientRect().left+pr.offsetWidth/2-(row.getBoundingClientRect().left+row.offsetWidth/2);},30);}

/* ---------- ٣. النزول إلى الكوكب ---------- */
const CAMW=[0,1.55,7.6],worldTgt=()=>{const p=$("#panel"),d=(p.classList.contains("flat")&&p.offsetHeight||170)+14;return [0,clamp((H/2-d)*7.6/(worldFov()*H),1.25,2.25),0];};
async function descend(first){panel();bigOff();mode="fall";busy=true;V.stage=curStage();avatar();
  if(!world){if(!(PG.w&&ready(PG.w))){say("نجهّز كوكبك…",60000);while(!(PG.w&&ready(PG.w))){if(PG.w&&PG.w.bad)return;await wait(80);}$("#say").classList.remove("on");}
    sfx.whoosh();to("jump",7,650,x=>x*x*x);await wait(620);V.flash=.9;world=true;to("flash",0,700,out);V.cam=[0,4.4,13];V.tgt=[0,3.4,0];V.jump=11;V.pos=first?1:V.pos;V.fov=1;V.dawn=1;V.skyY=.25;V.face=0;dragYaw=0;
    if(first)big("هذا كوكبك",null,2600);await wait(first?1500:400);
    to("cam",CAMW,1500);to("tgt",worldTgt(),1500);noise(1.0,2600,300,.18,{in:true});await to("jump",0,1050,x=>x*x*x);
    sfx.land(3);vib(90);V.shake=.22;to("shake",0,600,out);V.open=.02;to("open",1,1300,out).then(()=>V.open=0);squash();const h=headXY();burst(W/2,h[1]+h[2]*2.6,70,420,rgb(),{up:3,g:240,d:.9});await wait(700);}
  mode="world";busy=false;goal=null;vel=0;lastNear=undefined;hud();avatar();
  await news(first&&!S.seen);if(mode!=="world"){mode="world";}busy=false;hud();
  if(first&&!S.seen){S.seen=1;save();$("#hint").textContent="اسحب لتمشي";$("#hint").classList.add("on","low");setTimeout(()=>$("#hint").classList.remove("on","low"),4200);}
  if(isNight()&&!nightTold){nightTold=true;V.eye=2;setTimeout(()=>say("ليش صاحي؟ :)",4200),1600);}
  near(true);to("tgt",worldTgt(),500);}
let lastNear;
function near(force){if(mode!=="world"||busy)return;const p=((V.pos%8)+8)%8;let n=null;for(const k of STOPS){const d=Math.abs(((p-k+12)%8)-4);if(d<.17&&Math.abs(vel)<.5)n=k;}
  if(n===lastNear&&!force)return;lastNear=n;const box=el("div","dock");
  const step=dir=>{const q=((V.pos%8)+8)%8;let best=9;for(const k of STOPS){let d=((k-q)*dir+16)%8;if(d<.2)d+=8;best=Math.min(best,d);}goal=Math.round(V.pos+dir*best);audio();tone(440,.08,{v:.05});near(true);};
  const ar=(dir,l)=>{const b=btn("","ar",()=>step(dir));b.setAttribute("aria-label",l);b.innerHTML=`<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${dir>0?"M9 5l7 7-7 7":"M15 5l-7 7 7 7"}"/></svg>`;return b;};
  const midl=el("div","mid");if(n!==null){midl.append(el("b",null,PLACES[n][0]),el("small",null,PLACES[n][1]));const e=btn("ادخل","go",()=>enter(n));midl.append(e);}
  box.append(ar(1,"المكان التالي يمينًا"),midl,ar(-1,"المكان التالي يسارًا"));panel(box);$("#panel").classList.add("flat");}
function arrive(){bell(74,0,.05);near(true);}
function leave(){tick=null;$("#game").hidden=true;V.lookY=0;V.lookX=0;V.faceTo=0;$("#panel").classList.remove("flat");to("cam",CAMW,800);to("tgt",worldTgt(),800);to("jump",0,300);mode="world";busy=false;hud();near(true);to("tgt",worldTgt(),700);}
function enter(n){if(busy)return;busy=true;hold=0;goal=null;vel=0;V.walkA=0;hud();sfx.whoosh();const h=headXY();burst(h[0],h[1],24,200,rgb());({0:library,2:game,3:lab,5:sky,7:vault})[n]();$("#panel").classList.remove("flat");}

/* ---------- نور جديد، ولحظة الكبر ---------- */
function starsSync(){const c=count();for(const k of PATHS){let h=S.stars.filter(q=>q.k===k).length;for(const m=Math.min(c[k],16);h<m;h++)S.stars.push({k,a:Math.random(),r:Math.random(),m:1});}}
async function gain(kind,n,xy){SITE=null;starsSync();if(S.stars.length<80&&count()[kind]>16)S.stars.push({k:kind,a:Math.random(),r:Math.random(),m:n||1});const before=gain.st??stageOf(light(S));S.got=total();const b=stageOf(light(S));save();
  await new Promise(r=>flyLight(xy?xy[0]:W/2,xy?xy[1]:H*.75,r));sfx.star(S.stars.length);vib(25);squash();avatar();if(b>before){gain.st=b;await wait(500);await evolve(b);return true;}gain.st=b;return false;}
async function evolve(st){const keep=[...$("#panel").childNodes],was=mode,g=$("#game").hidden;panel();$("#game").hidden=true;mode="evo";busy=true;hud();dragYaw=0;V.lookX=V.lookY=0;
  sfx.evolve();to("cam",[0,1.7,5.6],1900);to("tgt",[0,1.75,0],1900);to("jump",.9,2100);to("evo",1.3,2100,x=>x*x);to("shake",.07,2100,x=>x*x*x);V.blink=1;const h=()=>headXY();for(let i=0;i<12;i++)setTimeout(()=>{const p=h();converge(p[0],p[1],16,rgb());},i*170*(window.__FAST||1));
  await wait(2200);sfx.boom();sfx.chord();vib([60,40,160]);V.flash=1;V.shake=.25;V.evo=.5;V.blink=0;V.happy=1;to("stage",st,900,back);to("flash",0,1000,out);to("shake",0,800,out);to("evo",0,2400,out);const p=h();burst(p[0],p[1],220,820,rgb(),{r:2.5,d:1.6});burst(p[0],p[1],70,300,"#ffd9a0",{r:2,d:2.2,dr:1});
  big(STAGES[st],"لقبك الآن: "+TITLES[pathOf(S)][st],0);to("wave",1,300,ease,500);await wait(2300);to("wave",0,400);V.happy=0;
  await new Promise(r=>{const w=el("div","ed evo");w.append(el("p","note",st>=2||pathOf(S)?WHY[pathOf(S)]:""),btn("كمّل","go",r));panel(w);});
  bigOff();to("jump",0,500,x=>x*x).then(()=>{sfx.land(.6);squash();});mode=was;panel(...keep);$("#game").hidden=g;if(mode==="world"){to("cam",CAMW,900);to("tgt",worldTgt(),900);}else if(keep.length&&mode!=="sky")fit(600);avatar();}
gain.st=undefined;
/* ما جمعه في الموقع منذ آخر مرة يصل إليه وهو على كوكبه */
async function news(first){SITE=null;const n=total(),d=n-light(S);if(d<=0)return;busy=true;hud();const was=stageOf(light(S)),now=stageOf(n);await wait(first?500:700);
  big(first?"أفق يتذكرك":"وصلك "+lightWord(d),first?"كل ما فعلته هنا من قبل صار نورًا لك":"مما فعلته في أفق منذ آخر زيارة",0);const m=Math.min(d,9);for(let i=0;i<m;i++){const x=W*(.12+.76*Math.random()),y=H*(.62+.3*Math.random());setTimeout(()=>flyLight(x,y,()=>{sfx.star(i);vib(12);}),i*210*(window.__FAST||1));}
  await wait(m*210+1500);S.got=n;starsSync();save();bigOff();avatar();if(now>was){gain.st=now;await evolve(now);}gain.st=now;busy=false;hud();}

/* ---------- المكتبة ---------- */
function library(){mode="lib";V.lookY=.42;
  const had=new Set([...(store.get("ufuq-read")||[]),...S.read]),left=FACTS.filter(f=>!had.has(f[0])),f=left[0]||FACTS[Math.floor(Math.random()*FACTS.length)],done=!left.length;
  const c=el("article","card");c.append(el("h2",null,f[1]),el("p",null,f[2]));const src=el("a","src","المصدر: "+f[3]+" · افتحها في أفق");src.href="../#k-"+f[0];c.append(src);
  const nav=el("div","nav");nav.append(btn("رجوع","soft",leave));
  nav.append(btn(done?"معلومة أخرى":"خذ نورها","go",async e=>{const r=e.currentTarget.getBoundingClientRect();e.currentTarget.disabled=true;if(!done){S.read.push(f[0]);{const a=store.get("ufuq-read");store.set("ufuq-read",[...new Set([...(Array.isArray(a)?a:[]),f[0]])]);}await gain("read",1,[r.left+r.width/2,r.top]);V.lookY=0;await cheer();}library();}));c.append(nav);panel(c);fit(800,{top:20});}

/* ---------- صالة الألعاب: صيد الشهب ---------- */
function game(){mode="game";to("cam",[0,1.5,8.4],800);to("tgt",[0,3.0,0],800);const c=el("div","ed");c.append(el("h2",null,"صيد الشهب"),el("p","note","المس كل شهاب قبل أن ينطفئ. عندك 15 ثانية."));const nav=el("div","nav");nav.append(btn("رجوع","soft",leave),btn("ابدأ","go",play));c.append(nav,door("#games","سبع ألعاب أخرى في صالة أفق"));panel(c);}
function play(){panel();const g=$("#game");g.hidden=false;g.replaceChildren();const sc=el("b","gs","0"),bar=el("i","gb");g.append(sc,bar);let n=0,t=0,sp=0,ms=[],over=false;
  g.onpointerdown=e=>{if(over)return;let b=null,bd=54;for(const m of ms){const d=Math.hypot(m.x-e.clientX,m.y-e.clientY);if(d<bd){bd=d;b=m;}}if(b){ms.splice(ms.indexOf(b),1);n+=b.gold?3:1;sc.textContent=n;sfx.hit(n);vib(12);burst(b.x,b.y,b.gold?60:30,340,b.gold?"#ffd36a":rgb());to("jump",.35,130,out).then(()=>to("jump",0,170,x=>x*x));}};
  let g0=0;tick=async(dt,now)=>{if(over)return;g0=g0||now;t=(now-g0)/1000;sp-=dt;bar.style.width=clamp(100-t/15*100,0,100)+"%";if(sp<=0&&t<14.4){sp=lerp(.62,.30,t/15);const L=Math.random()<.5,gold=Math.random()<.10,v=lerp(210,380,t/15)*(gold?1.35:1);ms.push({x:L?-20:W+20,y:H*(.10+Math.random()*.30),vx:(L?1:-1)*v,vy:v*(.18+Math.random()*.42),gold});}
    X.globalCompositeOperation="lighter";ms=ms.filter(m=>{m.x+=m.vx*dt;m.y+=m.vy*dt;const c=m.gold?"#ffd36a":rgb(),q=X.createLinearGradient(m.x,m.y,m.x-m.vx*.42,m.y-m.vy*.42);q.addColorStop(0,"#fff");q.addColorStop(.15,c);q.addColorStop(1,"transparent");X.strokeStyle=q;X.lineWidth=m.gold?7:5;X.lineCap="round";X.beginPath();X.moveTo(m.x,m.y);X.lineTo(m.x-m.vx*.42,m.y-m.vy*.42);X.stroke();X.fillStyle="#fff";X.beginPath();X.arc(m.x,m.y,m.gold?8:6,0,TAU);X.fill();const a=X.createRadialGradient(m.x,m.y,0,m.x,m.y,30);a.addColorStop(0,c);a.addColorStop(1,"transparent");X.globalAlpha=.5;X.fillStyle=a;X.beginPath();X.arc(m.x,m.y,30,0,TAU);X.fill();X.globalAlpha=1;return m.x>-60&&m.x<W+60&&m.y<H*.8;});
    if(ms.length)V.lookX=clamp((ms[0].x/W-.5)*1.6,-.8,.8),V.lookY=-.3;
    if(t>=15){over=true;tick=null;g.hidden=true;const st=n>=26?3:n>=16?2:n>=7?1:0,add=Math.max(0,st-S.play);V.lookX=V.lookY=0;
      const c=el("div","ed");c.append(el("h2",null,"صدت "+n),el("p","stars","★".repeat(st)+"☆".repeat(3-st)),el("p","note",st===3?"ثلاث نجوم. الشهب تعرف اسمك الآن.":st?"اجمع "+(st===1?16:26)+" لنجمة أخرى.":"اجمع 7 لأول نجمة. الذهبي بثلاثة."));const nav=el("div","nav");nav.append(btn("رجوع","soft",leave),btn("مرة أخرى","go",play));c.append(nav);panel(c);fit(800);
      if(add){busy=true;for(let i=0;i<add;i++){S.play++;if(await gain("play",1,[W/2,H*.7]))break;}while(S.play<st)S.play++;save();}cheer();}};}

/* ---------- قاعة التجارب: اقفز بنفسك ---------- */
function lab(){mode="lab";let C0,T0;const c=el("div","ed"),h=el("h2",null,"في أي عالم تقفز أعلى؟"),out_=el("p","note","القفزة نفسها، والدفعة نفسها. الجاذبية وحدها تتغير."),row=el("div","ws");let on=false;
  WORLDS.forEach(([k,t,g])=>{const b=btn("","w"+(S.lab.includes(k)?" ok":""),async()=>{if(on)return;on=true;row.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b));const v=3.13,Hm=v*v/2/g,T=2*v/g;h.textContent=t;out_.textContent="…";
      /* المسافة على الشاشة بمقياس واحد لكل العوالم، والزمن حقيقي (بلوتو نسرّعه لأنه يطول) */
      if(!C0){C0=V.cam.slice();T0=V.tgt.slice();}V.sq=.62;await wait(190);V.sq=1.22;to("sq",1,500);sfx.jump(g);const sp=T>5?2.2:1,t0=performance.now();const p=headXY();burst(W/2,p[1]+p[2]*2.6,20,180,rgb(),{up:2.6,g:200,d:.5});V.lookY=-.35;
      await new Promise(r=>{tick=()=>{const s=(performance.now()-t0)/1000*sp/(window.__FAST||1);if(s>=T){V.jump=0;tick=null;r();return;}const y=Math.max(0,v*s-g*s*s/2);V.jump=y*1.05;const c0=clamp(y*1.05-.6,0,9);V.cam=[0,C0[1]+c0*.72,C0[2]+c0*.62];V.tgt=[0,T0[1]+c0*.86,0];out_.textContent="الارتفاع: "+y.toFixed(1)+" م";};});
      V.lookY=0;V.cam=C0.slice();V.tgt=T0.slice();sfx.land(Hm);V.shake=clamp(.04+g*.006,.04,.2);to("shake",0,400,out);squash();
      h.textContent=t+": "+(Hm<1?Math.round(Hm*100)+" سم":Hm.toFixed(1)+" م");out_.textContent="بقيت في الهواء "+T.toFixed(1)+" ثانية"+(sp>1?"، وسرّعنا العرض":"")+". الجاذبية "+g+" متر في الثانية المربعة.";
      if(!S.lab.includes(k)){S.lab.push(k);b.classList.add("ok");const r=b.getBoundingClientRect();await gain("lab",1,[r.left+r.width/2,r.top]);}on=false;});b.append(el("i","pl "+k),el("small",null,t));row.append(b);});
  const nav=el("div","nav");nav.append(btn("رجوع","soft",()=>{if(!on)leave();}));c.append(h,out_,row,nav,door("#exp","بقية التجارب في قاعة أفق"));panel(c);fit(700);}

/* ---------- المرصد: كوكبتك ---------- */
function constel(x,w,h,k,o={}){const s=S.stars,n=s.length;x.save();x.globalCompositeOperation="lighter";const pts=s.map((q,i)=>{const a=i*2.39996+q.a*1.1,r=(.16+.84*Math.sqrt((i+.6)/Math.max(6,n)))*(.82+.18*q.r);return [w/2+Math.cos(a)*r*w*.40,h/2+Math.sin(a)*r*h*.40,q];});
  /* كل نجم يتصل بأقرب نجم قبله، فيختلف الشكل من زائر إلى آخر */
  const L=[];pts.forEach((p,i)=>{if(!i)return;let b=0,bd=1e9;for(let j=0;j<i;j++){const d=Math.hypot(p[0]-pts[j][0],p[1]-pts[j][1]);if(d<bd){bd=d;b=j;}}L.push([b,i]);});
  const C={read:"#ffd796",play:"#ff8ad0",lab:"#7ef0c8",obs:"#ffffff",dark:"#ff5d78"};
  x.lineWidth=o.lw||1.4;L.forEach(([a,b],i)=>{const q=clamp(k*(L.length+3)-i,0,1);if(!q)return;const A_=pts[a],B=pts[b];x.strokeStyle=rgb();x.globalAlpha=.55;x.beginPath();x.moveTo(A_[0],A_[1]);x.lineTo(lerp(A_[0],B[0],q),lerp(A_[1],B[1],q));x.stroke();});
  pts.forEach(([px,py,q],i)=>{const z=clamp(k*(n+3)-i+.6,0,1);if(!z)return;const R=(o.r||1)*(3+q.r*2.4)*z,c=C[q.k]||"#fff",g=x.createRadialGradient(px,py,0,px,py,R*6);g.addColorStop(0,c);g.addColorStop(1,"transparent");x.globalAlpha=.6;x.fillStyle=g;x.beginPath();x.arc(px,py,R*6,0,TAU);x.fill();x.globalAlpha=1;x.fillStyle="#fff";x.beginPath();x.arc(px,py,R*.8,0,TAU);x.fill();});x.restore();}
async function sky(){mode="sky";to("cam",[0,1.5,9.4],1100);to("tgt",[0,5.2,0],1100);V.lookY=-.4;
  if(!S.obs){S.obs=1;S.stars.push({k:"obs",a:Math.random(),r:.9,m:1});S.got=total();save();}
  let k=0;sfx.whoosh();tick=(dt)=>{k=Math.min(1,k+dt/(2.2*(window.__FAST||1)));const d=Math.min(W*.96,H*.52);X.save();X.translate(W/2-d/2,H*.04);constel(X,d,d*.92,k);X.restore();};S.stars.forEach((_,i)=>i<14&&bell(PEN[i%PEN.length],.2+i*.12,.06));
  const c=el("div","ed");c.append(el("h2",null,"كوكبة "+callsign()),el("p","note",S.stars.length<2?"نجمها الأول أنت. كل اكتشاف يضيف نجمًا.":"كل نجم فيها شيء اكتشفته في أفق، ولونه يقول من أين جاء."));const nav=el("div","nav");nav.append(btn("رجوع","go",leave));c.append(nav,door("#sky","سماء مدينتك الليلة"));panel(c);
  const b=stageOf(light(S));if(gain.st!==undefined&&b>gain.st){gain.st=b;await wait(2600);if(mode==="sky"){const t=tick;tick=null;await evolve(b);tick=t;}}}

/* ---------- القبو والأسرار ---------- */
function vault(){mode="vault";V.lookX=.4;const n=S.dark.length,c=el("div","ed");c.append(el("h2",null,n>=4?"انفتح لك القبو":"وجدت "+n+" من 4"));const ul=el("ul","sec");Object.entries(SECRETS).forEach(([k,[t,hint]])=>{const g=S.dark.includes(k),li=el("li",g?"got":"");li.append(el("b",null,g?t:"سر"),el("span",null,g?"وجدته":hint));ul.append(li);});c.append(ul);const nav=el("div","nav");nav.append(btn("رجوع","go",leave));c.append(nav);panel(c);fit(800);}
async function secret(k){if(S.dark.includes(k))return;S.dark.push(k);save();sfx.secret();vib([30,60,30,60,90]);big(SECRETS[k][0],"سر من أربعة",3000,"red");const was=busy;busy=true;hud();const h=headXY();const up=await gain("dark",2,[h[0]+120,h[1]-160]);if(!up){await wait(900);}busy=was;if(mode==="world"){hud();near(true);}}

/* ================= الملف، والمعاينة، والبطاقة ================= */
function menu(){if(busy)return;busy=true;goal=null;hold=0;vel=0;V.walkA=0;mode="menu";hud();const st=stageOf(light(S)),p=pathOf(S),c=el("div","ed me");c.append(el("h2",null,callsign()),el("p","note",TITLES[p][st]+" · "+STAGES[st]));
  const g=el("div","mn");g.append(btn("بطاقتي","soft",card),btn("ملامحي","soft",()=>{sfx.pick(2);V.flash=.8;to("flash",0,500,out);world=false;V.cam=[0,1.5,6];V.tgt=[0,1,0];editor(0,false);}),btn("انقلها لجهاز آخر","soft",()=>code()),btn("كيف سأكبر؟","soft",future));c.append(g);
  const nav=el("div","nav");const sn=btn(S.snd?"الصوت: شغّال":"الصوت: مطفأ","soft",()=>{S.snd=!S.snd;save();sn.textContent=S.snd?"الصوت: شغّال":"الصوت: مطفأ";if(A.out)A.out.gain.value=S.snd?.8:0;if(S.snd){audio();padT=0;sfx.pick(3);}});nav.append(sn,btn("رجوع","go",leave));c.append(nav);
  const rs=btn("ابدأ من جديد","link",()=>{if(rs.dataset.ok){store.del(KEY);store.del(AVK);S=fresh(1);SITE=null;thumbs={};gain.st=0;preview=null;V.eye=null;intro();}else{rs.dataset.ok=1;rs.textContent="تأكيد: امسح هذه الشخصية";}});c.append(rs);panel(c);fit();}
/* معاينة: للتجربة فقط */
function future(){mode="future";let st=Math.max(2,stageOf(light(S))),p=pathOf(S);const draw=()=>{preview={stage:st,path:p};to("stage",st,700,back);squash();sfx.pick(st*2);const h=headXY();burst(h[0],h[1],50,380,rgb());ttl.textContent=TITLES[p][st];a.querySelectorAll("button").forEach((b,i)=>b.setAttribute("aria-pressed",i===st));q.querySelectorAll("button").forEach((b,i)=>b.setAttribute("aria-pressed",PATHS[i]===p));};
  const c=el("div","ed"),ttl=el("h2",null,""),a=el("div","seg"),q=el("div","seg");STAGES.forEach((t,i)=>a.append(btn(t,"",()=>{st=i;draw();})));["قراءة","لعب","تجارب","أسرار"].forEach((t,i)=>q.append(btn(t,"",()=>{p=PATHS[i];if(st<2)st=2;draw();})));
  c.append(ttl,el("p","note","ما تفعله في أفق هو الذي يشكّلك. جرّب:"),q,a);const nav=el("div","nav");nav.append(btn("رجوع","go",()=>{preview=null;to("stage",stageOf(light(S)),500);leave();}));c.append(nav);panel(c);draw();fit(700,{h:3.2});}
/* البطاقة 1080×1350 */
async function card(){mode="card";const c=el("div","ed cardv");c.append(el("p","note","نرسم بطاقتك…"));panel(c);await wait(60);const w=1080,h=1350,st=stageOf(light(S)),p=pathOf(S),cv2=document.createElement("canvas");cv2.width=w;cv2.height=h;const x=cv2.getContext("2d");
  const sc=snap(1080,1350,{uCam:[0,1.45,7.4],uTgt:[0,1.42,0],uFov:1.95,uStage:st,uPath:PATHS.indexOf(p),uT:3.1,uDawn:1,uFace:-.18,uWave:1},false,false);if(sc){x.imageSmoothingQuality="high";x.drawImage(sc,0,0,w,h);}
  x.save();x.translate(0,16);constel(x,w,330,1,{lw:2.6,r:1.6});x.restore();
  const g=x.createLinearGradient(0,h-400,0,h);g.addColorStop(0,"rgba(11,8,34,0)");g.addColorStop(.5,"rgba(11,8,34,.80)");g.addColorStop(1,"rgba(11,8,34,.97)");x.fillStyle=g;x.fillRect(0,h-470,w,470);x.direction="rtl";x.textAlign="center";const F='Cairo,Tahoma,sans-serif';
  x.shadowColor=rgb();x.shadowBlur=44;x.fillStyle="#fff";x.font="900 104px "+F;x.fillText(callsign(),w/2,h-218);x.shadowBlur=0;x.fillStyle="#ffd796";x.font="700 52px "+F;x.fillText(TITLES[p][st],w/2,h-138);x.fillStyle="#bdb3e6";x.font="700 34px "+F;x.fillText("شخصيتي في أفق الذكاء",w/2,h-62);
  let url="";try{url=cv2.toDataURL("image/jpeg",.92);}catch(_){}const im=el("img");im.src=url;im.alt="بطاقة "+callsign()+"، "+TITLES[p][st];const nav=el("div","nav");nav.append(btn("رجوع","go",leave));
  c.replaceChildren(im,el("p","note","اضغط على الصورة ضغطة طويلة لتحفظها. ليس فيها اسمك ولا مدرستك ولا مدينتك."),nav);sfx.good();
  const d=await(window.claude&&claude.use?claude.use("downloads").catch(()=>null):null);if(d&&mode==="card")nav.prepend(btn("احفظ","soft",()=>cv2.toBlob(async b=>{try{await d.save({filename:"ufuq-card.jpg",data:b});}catch(_){}},"image/jpeg",.92)));}
/* رمز الشخصية: ينقل ملامحها ونورها إلى جهاز آخر (أو يرجعها إن مسحها المتصفح) بلا حساب ولا إرسال. 14 خانة: 61 بتًا وفحص من 9 */
const AB="ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
const codeF=()=>{const c=count();return [[1,3],[S.head,3],[S.col,3],[S.eye,3],[S.suit,3],[S.acc,3],[S.nm[0],4],[S.nm[1],7],[Math.min(c.read,2047),11],[Math.min(c.play,255),8],[Math.min(c.lab,31),5],[Math.min(c.dark,63),6],[S.obs?1:0,1],[S.dark.includes("hat")?1:0,1]];};
const codeSum=b=>{let h=7;for(const x of b)h=(h*33+x+5)%509;return h;};
const bits=(v,n)=>Array.from({length:n},(_,i)=>v>>(n-1-i)&1);
function codeMake(){const b=codeF().flatMap(([v,n])=>bits(v,n));b.push(...bits(codeSum(b),9));let o="";for(let i=0;i<70;i+=5)o+=AB[b.slice(i,i+5).reduce((a,x)=>a*2+x,0)];return "UFQ-"+o.slice(0,5)+"-"+o.slice(5,10)+"-"+o.slice(10);}
function codeRead(t){t=String(t).toUpperCase().replace(/^\s*UFQ/,"").replace(/[^A-Z0-9]/g,"");if(t.length!==14||[...t].some(c=>!AB.includes(c)))return null;const b=[...t].flatMap(c=>bits(AB.indexOf(c),5)),num=a=>a.reduce((x,y)=>x*2+y,0);if(num(b.slice(61))!==codeSum(b.slice(0,61)))return null;let i=0;const r=[3,3,3,3,3,3,4,7,11,8,5,6,1,1].map(n=>{const v=num(b.slice(i,i+n));i+=n;return v;});
  if(r[0]!==1||r[1]>5||r[2]>6||r[3]>5||r[4]>6||r[6]>=NAMES.length||r[7]<10||r[7]>98)return null;return r;}
function codeUse(r){[,S.head,S.col,S.eye,S.suit,S.acc]=r;S.nm=[r[6],r[7]];S.base={read:0,play:0,lab:0,dark:0};const c=count();S.base={read:Math.max(0,r[8]-c.read),play:Math.max(0,r[9]-c.play),lab:Math.max(0,r[10]-c.lab),dark:Math.max(0,r[11]-c.dark)};if(r[12])S.obs=1;if(r[13]&&!S.dark.includes("hat")){S.dark.push("hat");if(S.base.dark)S.base.dark--;}
  S.born=1;S.seen=1;S.got=total();starsSync();gain.st=stageOf(light(S));thumbs={};save();}
function code(back=leave,only){if(!only)mode="code";const c=el("div","ed"),h=el("h2",null,only?"اكتب رمز شخصيتك":"رمز شخصيتك"),note=el("p","note",only?"تجده في جهازك الآخر: صورتك، ثم «انقلها لجهاز آخر».":"احفظه في ملاحظاتك. يرجع لك شخصيتك ونورها في أي جهاز، حتى لو مسحها المتصفح. لا يحمل اسمك ولا أي شيء عنك."),nav=el("div","nav");c.append(h);
  if(only){const i=el("input","code");i.dir="ltr";i.placeholder="UFQ-";i.autocomplete="off";i.spellcheck=false;i.setAttribute("autocapitalize","characters");i.setAttribute("aria-label","رمز الشخصية");const go=btn("أرجعها","go",()=>{const r=codeRead(i.value);if(!r){note.textContent="هذا الرمز ناقص أو فيه حرف خطأ. راجعه حرفًا حرفًا.";tone(180,.2,{to:120,v:.12,type:"triangle"});return;}codeUse(r);sfx.chord();V.stage=curStage();avatar();panel();big("رجعت شخصيتك",callsign(),2400);setTimeout(()=>descend(false),2300*(window.__FAST||1));});i.onkeydown=e=>{e.stopPropagation();if(e.key==="Enter")go.click();};c.append(i,note);nav.append(btn("رجوع","soft",back),go);}
  else{const t=codeMake(),b=el("b","code",t);b.dir="ltr";c.append(b,note);const cp=btn("انسخ الرمز","go",async()=>{try{await navigator.clipboard.writeText(t);cp.textContent="انتسخ";sfx.pick(5);}catch(_){const r=document.createRange();r.selectNodeContents(b);const s=getSelection();s.removeAllRanges();s.addRange(r);}});nav.append(btn("رجوع","soft",back),cp);}
  c.append(nav);if(!only)c.append(btn("عندي رمز من جهاز آخر","link",()=>code(back,1)));panel(c);fit();}

/* ================= اللمس ================= */
let pd=null,taps=[],longT=0;
const over=e=>{const h=headXY();return Math.hypot(e.clientX-h[0],e.clientY-(h[1]+h[2]*.8))<h[2]*2.1;};
const st_=$("#stage");
for(const n of ["pointerdown","keydown"])addEventListener(n,()=>{interacted=interacted||performance.now();alive();},true);
st_.addEventListener("pointerdown",e=>{audio();if(A.c&&A.c.state==="suspended")A.c.resume();if(mode==="intro")return;down=true;pd={x:e.clientX,y:e.clientY,t:performance.now(),yaw:dragYaw,pos:V.pos,on:over(e),m:0};try{st_.setPointerCapture(e.pointerId);}catch(_){}
  ptr=[clamp((e.clientX/W-.5)*1.5,-.8,.8),clamp((e.clientY/H-.35)*1.2,-.5,.6)];
  if(pd.on)longT=setTimeout(()=>{if(pd&&pd.m<14){pd.long=1;V.eye=5;V.happy=0;sfx.pick(8);if(!S.dark.includes("cat")&&mode==="world")secret("cat");setTimeout(()=>V.eye=null,2600);}},1100);});
st_.addEventListener("pointermove",e=>{if(!pd)return;const dx=e.clientX-pd.x;pd.m=Math.max(pd.m,Math.abs(dx),Math.abs(e.clientY-pd.y));ptr=[clamp((e.clientX/W-.5)*1.5,-.8,.8),clamp((e.clientY/H-.35)*1.2,-.5,.6)];if(pd.m>14)clearTimeout(longT);
  if(mode==="world"&&!busy){if(pd.m>14){goal=null;hold=clamp(-dx/70,-1,1);if(Math.abs(hold)<.15)hold=0;}}else if(mode==="edit"||mode==="future")dragYaw=pd.yaw+dx*.012;});
const up=e=>{if(!pd)return;clearTimeout(longT);down=false;hold=0;ptr=null;const q=pd;pd=null;if(q.m>14||q.long)return;
  if(q.on&&(mode==="world"||mode==="edit"||mode==="future")){const n=performance.now();taps=taps.filter(t=>n-t<1500);taps.push(n);if(taps.length>=5){taps=[];sfx.dizzy();V.eye=3;const t0=performance.now();const spin=()=>{const k=(performance.now()-t0)/1100;if(k<1){V.face=k*TAU*2;requestAnimationFrame(spin);}else{V.face=0;V.eye=null;}};spin();if(mode==="world"&&!S.dark.includes("dizzy"))secret("dizzy");}else{squash();sfx.pick(taps.length);burst(e.clientX,e.clientY,16,190,rgb());V.happy=1;clearTimeout(up.h);up.h=setTimeout(()=>V.happy=0,900);}return;}
  if(mode==="world"&&!busy){const mn=moonXY();if(Math.hypot(e.clientX-mn[0],e.clientY-mn[1])<Math.max(44,mn[2]*1.25)){MOON=moon();bell(86,0,.10);bell(79,.12,.08);burst(mn[0],mn[1],26,120,"#fff6dc",{d:1.3,dr:1.2});say("قمر الليلة: "+MOON.name+"، والمضاء منه "+Math.round(MOON.il*100)+"٪",4200);V.lookY=-.35;V.lookX=-.3;setTimeout(()=>{if(mode==="world"){V.lookX=V.lookY=0;}},2600);return;}
    const p=((V.pos%8)+8)%8;if(Math.abs(p-4)<.35&&e.clientY<H*.75){up.r=(up.r||0)+1;V.shake=.05*up.r;to("shake",0,400,out);sfx.land(up.r*.5);if(up.r>=3){up.r=0;sfx.boom();burst(W/2,H*.5,120,600,"#ffb35a",{up:1.4,d:1.2});if(!S.dark.includes("hat"))secret("hat").then(()=>say("قبعة جديدة في ملامحك",4000));}return;}
    if(e.clientY<H*.72){goal=V.pos+(e.clientX>W/2?1:-1)*.8;}}};
st_.addEventListener("pointerup",up);st_.addEventListener("pointercancel",()=>{pd=null;down=false;hold=0;ptr=null;clearTimeout(longT);});
addEventListener("keydown",e=>{if(mode==="world"&&!busy){if(e.key==="ArrowRight")hold=1;if(e.key==="ArrowLeft")hold=-1;if(e.key==="Enter"&&lastNear!=null&&document.activeElement===document.body)enter(lastNear);}});addEventListener("keyup",e=>{if(e.key.startsWith("Arrow"))hold=0;});
$("#h-b").onclick=()=>{sfx.pick(4);menu();};

/* ================= بداية ================= */
let failed=false;
/* بلا رسم ثلاثي الأبعاد (جهاز قديم): الوجوه نفسها مرسومة مسبقًا (stills/)، والاختيار واللقب والرمز يعملون */
function fail(){if(failed)return;failed=dead=true;for(const q of ["#stage","#panel","#hud","#big","#hint","#touch","#game","#say"])$(q).hidden=true;const f=$("#fail");f.hidden=false;const im=$("#f-i"),nm=$("#f-n"),t=$("#f-t"),hs=$("#f-h"),cs=$("#f-c");SITE=null;S.got=total();
  const url=()=>"stills/"+S.head+"-"+S.col+".webp",draw=()=>{S.born=1;save();im.src=url();nm.textContent=callsign();t.textContent=TITLES[pathOf()][stageOf(light(S))];hs.querySelectorAll("button").forEach((b,i)=>b.setAttribute("aria-pressed",i===S.head));cs.querySelectorAll("button").forEach((b,i)=>b.setAttribute("aria-pressed",i===S.col));};
  im.onload=()=>{try{const c=document.createElement("canvas");c.width=c.height=192;c.getContext("2d").drawImage(im,0,0,192,192);store.set(AVK,c.toDataURL());}catch(_){}};
  hs.replaceChildren(...HEADS.map((x,i)=>btn(x,"soft",()=>{S.head=i;draw();})));cs.replaceChildren(...COLS.map((x,i)=>{const b=btn("","sw2",()=>{S.col=i;draw();});b.style.background=rgb(i,1);b.setAttribute("aria-label",x[0]);return b;}));$("#f-r").onclick=()=>{S.nm=[rnd(NAMES.length),10+rnd(89)];draw();};draw();}
async function start(){
  if(!gl){fail();return;}
  ext=gl.getExtension("KHR_parallel_shader_compile");vbo=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vbo);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
  if(gl.getExtension("EXT_color_buffer_float")||gl.getExtension("EXT_color_buffer_half_float")){const t=target(4,4,true);HDR=gl.checkFramebufferStatus(gl.FRAMEBUFFER)===gl.FRAMEBUFFER_COMPLETE;freeT(t);while(gl.getError());}
  postP=prog(POST);PG.s=prog(DEF("SKYP"));PG.t=prog(TAA);PG.c=prog(DEF("CHARP"));letters();resize();addEventListener("resize",()=>{resize();if(mode==="world"&&!busy)to("tgt",worldTgt(),200);});cv.addEventListener("webglcontextlost",e=>{e.preventDefault();{let n=0;try{n=+sessionStorage.getItem("ufuq-me-lost")||0;sessionStorage.setItem("ufuq-me-lost",n+1);}catch(_){n=9;}n?fail():location.reload();};});
  document.fonts&&document.fonts.load("700 78px Cairo","أفق").then(letters).catch(()=>{});
  gain.st=stageOf(light(S));requestAnimationFrame(loop);if(FACTS_URL)fetch(FACTS_URL).then(r=>r.json()).then(a=>{if(Array.isArray(a)&&a.length)FACTS=a;}).catch(()=>{});
  if(!S.born)intro();else{V.show=1;V.blink=0;V.dawn=.85;V.stage=curStage();V.cam=[0,1.5,7.4];V.tgt=[0,1.0,0];panel();big("أهلا بعودتك",callsign(),0,"sm");while(!ready(PG.c)){if(PG.c.bad)return;await wait(60);}avatar();V.happy=1;to("wave",1,400);
    const c=el("div","ed");c.append(btn("إلى كوكبي","go",()=>{V.happy=0;to("wave",0,300);descend(false);}));panel(c);fit(1,{top:Math.min(170,H*.2)});}}
window.__p={codeMake,codeRead,count,total,site,Q,G,I,get HDR(){return HDR;},moonXY,alive,get S(){return S;},V,enter,secret,evolve,leave,menu,descend,future,card,code,get mode(){return mode;},get busy(){return busy;},PG,ready,snap};
addEventListener("pageshow",e=>{if(!e.persisted)return;SITE=null;if(mode==="world"&&!busy)news();});
document.addEventListener("click",e=>{const a=e.target.closest&&e.target.closest("#home");if(a&&!busy)sfx.whoosh();});
start();
}
