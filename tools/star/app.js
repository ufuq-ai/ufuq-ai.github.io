/* «نجمتك تعيش»: الاختيار، والولادة، والرجوع. المحفوظ في جهاز الزائر فقط: نوع النجمة ووقت ولادتها، وآخر ما رآه */
const TRY=/*TRY*/false, IMG=/*IMG*/{};
const $=s=>document.querySelector(s), el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;};
const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
const store={get(k){try{return JSON.parse(localStorage.getItem(k));}catch(_){return null;}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true;}catch(_){return false;}}};
const KEY_S="ufuq-life";
let OFF=TRY?+store.get("ufuq-life-off")||0:0;
const now=()=>Date.now()+OFF;
/* a: النجوم [{t: النوع، b: وقت الولادة، ack: آخر محطة رآها، seen: آخر عمر رآه}]، i: المعروضة الآن */
const okStar=s=>s&&TYPES[s.t]&&Number.isFinite(s.b)&&s.b>1.7e12&&s.b<now()+DAY;
let S=(()=>{const r=store.get(KEY_S)||{},a=(Array.isArray(r.a)?r.a:[]).filter(okStar).map(s=>({t:s.t,b:s.b,ack:+s.ack||0,seen:+s.seen||0}));return {v:1,a,i:clamp(r.i|0,0,Math.max(0,a.length-1)),snd:r.snd!==false,kept:!!r.kept};})();
const save=()=>store.set(KEY_S,S), me=()=>S.a[S.i], dayOf=(s,t=now())=>Math.max(0,(t-s.b)/DAY);
/* ما عنده من قبل في أفق: شخصيته، ونجمته في «سماء أفق». نقرؤهما ولا نغيّرهما */
const NAMES=["سهيل","الشعرى","العيوق","السماك","الدبران","الثريا","السها","الفرقد","النسر الطائر","فم الحوت","قلب العقرب","الجدي"];
const ME=(()=>{const m=store.get("ufuq-me"),k=store.get("ufuq-sky"),nm=o=>o&&Array.isArray(o.nm)&&NAMES[o.nm[0]]?NAMES[o.nm[0]]+" "+(o.nm[1]|0):"";const av=store.get("ufuq-me-av");return {name:nm(m&&m.born?m:null)||nm(k&&k.lit?k:null),sky:!!(k&&k.lit),col:k&&k.lit?[[.72,.5,1],[1,.8,.4],[.45,.85,1],[1,.5,.75],[.45,1,.75],[1,.45,.35],[.95,.95,1]][k.col|0]||[1,1,1]:null,av:m&&m.born&&typeof av==="string"&&av.startsWith("data:image/")?av:""};})();

/* ===== الرسم ===== */
const cv=$("#gl"),fx=$("#fx"),c2=fx.getContext("2d");let gl=null,U={},W=1,H=1,HZ=1,G=null,px=1,q=window.__Q||1;
const V={d:0,t:null,sky:1,R:1,amt:0,cloud:0,g:0,fl:[0,0,0,0],sh:[1,0,0,3],bh:0,wd:0,disc:1,ring:0,ringA:0,era:"bare",from:null,ek:1,rock:null,moon:0,seven:0,mg:0,sg:0,births:0,tint:null,hop:0,peek:0,veil:1,flare:0,cy:.335};
(()=>{try{gl=cv.getContext("webgl2",{antialias:false,alpha:false,powerPreference:"high-performance"});if(!gl)return;
  const mk=(t,s)=>{const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));return h;},p=gl.createProgram();
  gl.attachShader(p,mk(gl.VERTEX_SHADER,"#version 300 es\nin vec2 p;void main(){gl_Position=vec4(p,0.,1.);}"));gl.attachShader(p,mk(gl.FRAGMENT_SHADER,$("#frag").textContent.trim()));gl.bindAttribLocation(p,0,"p");gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error("link");gl.useProgram(p);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
  U=new Proxy({},{get:(o,k)=>k in o?o[k]:o[k]=gl.getUniformLocation(p,k)});}catch(e){gl=null;console.warn(e);}})();
/* إن أخذ الجهاز كرت الرسم منا: نفتح الصفحة من جديد، وإن تكرر بسرعة نكمل بالصورة الثابتة */
cv.addEventListener("webglcontextlost",e=>{e.preventDefault();if(performance.now()>12000)return location.reload();gl=null;cv.style.display="none";});
let GK="";function resize(){W=innerWidth;H=innerHeight;HZ=Math.round(H*(H<700?.55:.60));document.documentElement.style.setProperty("--hz",HZ+"px");const d=Math.min(devicePixelRatio||1,3);px=Math.min(d,2)*q;cv.width=Math.round(W*px);cv.height=Math.round(H*px);const p2=Math.min(d,W>800?1.5:2.5),gk=[W,H,p2].join();if(gk!==GK){GK=gk;fx.width=Math.round(W*p2);fx.height=Math.round(H*p2);c2.setTransform(p2,0,0,p2,0,0);G=Ground(c2,W,H,HZ,p2);}const h=$("#hold");h.style.left=W/2+"px";h.style.top=H*V.cy+"px";}
const AIR={bare:[[.40,.25,.95],.5],lava:[[1,.30,.14],.62],sea:[[.62,.34,.82],.5],rock:[[.62,.36,.80],.5],strom:[[.60,.42,.86],.5],air:[[.20,.52,1],.72],cell:[[.22,.50,1],.66],ice:[[.60,.74,1],.80],trilo:[[.20,.48,1],.66],wood:[[.26,.62,.95],.72],dawn:[[.26,.62,.95],.72],dino:[[.26,.62,.95],.72],ash:[[.85,.22,.12],.62],city:[[.42,.30,1],.62],dry:[[1,.52,.30],.62],burn:[[1,.24,.08],.9],dark:[[.22,.26,.70],.4],redrock:[[.92,.16,.24],.55]};
let NEW=null;const T0=performance.now();let last=0,n=0,cost=0,dirty=true;
function cur(){const s=V.t?starAt(V.t,V.d):null;if(!s){const P=NEW||[[.62,.5,1],[.9,.85,1],[.3,.2,.8]];return {R:0,glow:1,act:0,gr:3,disc:0,flare:0,A:P[0],B:P[1],D:P[2]};}if(V.wd>0){const k=V.wd,P=PAL.wd;s.R=lerp(s.R,7.5,k);s.A=mix3(s.A,P[0],k);s.B=mix3(s.B,P[1],k);s.D=mix3(s.D,P[2],k);s.act*=1-k;s.gr=lerp(s.gr,3,k);}return s;}
function frame(ts){requestAnimationFrame(frame);if(document.hidden)return;const t=(ts-T0)/1000,dt=Math.min(.05,(ts-last)/1000);last=ts;tick(ts);
  const s=cur(),z=Math.min(W,520)/390,sc=Math.min(z,H/760),R=s.R*sc*V.R,cy=H*V.cy,fl=s.flare*(RM?.3:1)*(.35+.65*Math.pow(Math.max(0,Math.sin(t*.9)*Math.sin(t*.37+1)),2))+V.flare;
  if(gl){gl.viewport(0,0,cv.width,cv.height);const a=AIR[V.era],b=AIR[V.from||V.era],k=V.ek,air=mix3(b[0],a[0],k),ak=lerp(b[1],a[1],k)*(.35+.65*V.amt);
    gl.uniform2f(U.uRes,W,H);gl.uniform1f(U.uPx,px);gl.uniform1f(U.uT,RM?8+t*.15:t+8);gl.uniform2f(U.uC,W/2,cy);gl.uniform1f(U.uHz,HZ);gl.uniform1f(U.uR,R);gl.uniform3fv(U.uA,s.A);gl.uniform3fv(U.uB,s.B);gl.uniform3fv(U.uD,s.D);gl.uniform1f(U.uAct,s.act);gl.uniform1f(U.uGr,s.gr);gl.uniform1f(U.uSpin,t*(V.t==="red"?.10:.05));gl.uniform1f(U.uGlow,s.glow);gl.uniform1f(U.uFlare,fl);gl.uniform1f(U.uDisc,s.disc*V.disc);gl.uniform1f(U.uCloud,V.cloud);gl.uniform1f(U.uG,V.g);gl.uniform4fv(U.uFl,V.fl);gl.uniform4fv(U.uSh,V.sh);gl.uniform1f(U.uBH,V.bh*sc);gl.uniform3fv(U.uAir,air);gl.uniform1f(U.uAirK,ak);gl.uniform1f(U.uSky,V.sky);gl.uniform1f(U.uBirths,V.births);
    const o=S.a.filter((x,i)=>i!==S.i||!V.t).slice(-2),P=[[.16,.17],[.31,.10]];for(let i=0;i<2;i++){const x=o[i];let w=[0,0,0,0],cl=[1,1,1];if(x){const e=died(x.t,dayOf(x));w=[W*P[i][0],H*P[i][1]+18,x.t==="blue"&&e?8:x.t==="blue"?5:x.t==="sun"?3.6:2.6,x.t==="blue"&&e?1:0];cl=e?PAL.wd[0]:PAL[x.t][0].map(v=>v*1.6);}else if(i===1&&ME.col){w=[W*P[1][0],H*P[1][1]+18,3,0];cl=ME.col;}gl.uniform4fv(U["uS"+i],w);gl.uniform3fv(U["uS"+i+"c"],cl);}
    gl.drawArrays(gl.TRIANGLES,0,3);
    /* قياس كلفة الرسم نفسها: نخفف الدقة على الجهاز البطيء، ووضع توفير الطاقة لا يخدعنا */
    if(++n%50===0&&n<700){const a0=performance.now();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));const c0=performance.now()-a0;cost=cost?cost*.5+c0*.5:c0;if(cost>19&&q>.42){q*=.80;cost=0;resize();}}}
  else fall(s,R,cy);
  G.draw({col:V.tint||(V.bh>4?[.62,.5,1]:s.A),amt:V.amt*(V.bh>4?.55:1),x:W/2,y:cy,t:RM?3:t,to:V.era,from:V.from,k:V.ek,moon:V.moon,d:V.d,ring:V.ringA>.02?V.ring*sc:0,ringA:V.ringA,rock:V.rock,seven:V.seven,hop:V.hop,peek:V.peek,veil:V.veil});}
let FB="";const NIL="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7";
function fall(s,R,cy){/* الصورة ثابتة المقاس وتُكبَّر بالتحويل وحده، فلا يعاد رسمها كل لقطة. والثقب والقزم دائرتان */const i=$("#fb"),e=V.bh>1?"bh":V.wd>.5?"wd":"",r=e==="bh"?V.bh*Math.min(Math.min(W,520)/390,H/760):R,h=!V.t||r<1;if(i.hidden!==h)i.hidden=h;if(!FB)document.body.style.background="linear-gradient(#0b0822,#2a1266 60%,#07051a)";const k=V.t?V.t+e:"-";if(FB!==k){FB=k;i.className=e;if(V.t)i.src=e?NIL:IMG[V.t];}if(!h)i.style.transform="translate("+W/2+"px,"+cy+"px) translate(-50%,-50%) scale("+(r/64).toFixed(3)+")";}
/* حركات */
const TW=new Set();function tick(ts){for(const w of [...TW]){w.s=w.s||ts;const k=clamp((ts-w.s)/w.ms,0,1);w.f(w.e(k));if(k>=1){TW.delete(w);w.r();}}}
const E={l:x=>x,io,o:x=>1-Math.pow(1-x,3),i:x=>x*x*x,b:x=>1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2)};
const FAST=window.__FAST||1, tw=(ms,f,e=E.io)=>new Promise(r=>TW.add({ms:Math.max(1,ms*FAST*(RM?.45:1)),f,e,r})), wait=ms=>tw(ms/(RM?.45:1),()=>{},E.l);
function era(n,ms=1400){if(n===V.era)return;V.from=V.era;V.era=n;V.ek=0;tw(ms,k=>{V.ek=k;}).then(()=>{if(V.era===n)V.from=null;});}
/* القمر وكواكب ترابيست: V.mg وV.sg هما الهدف، حتى يُستدعى هذا مع كل لقطة والعمر يجري */
const skyFor=(t,d)=>{const m=t==="sun"&&d>=.6&&d<121.6?1:0;if(m!==V.mg){V.mg=m;const a=V.moon;tw(900,k=>{if(V.mg===m)V.moon=lerp(a,m,k);});}const v=t==="red"&&d>=76&&d<80?1:0;if(v!==V.sg){V.sg=v;const a=V.seven;tw(900,k=>{if(V.sg===v)V.seven=lerp(a,v,k);});}};
const sceneFor=(t,d)=>{era(eraAt(t,d));skyFor(t,d);};
/* ما تمر به الأرض من عمر إلى عمر: [متى يبدأ من الجولة، المشهد]. ما كان أقصر من لمحة لا يظهر، فلا ترمش */
function eras(t,a,b){const N=400,L=[[0,eraAt(t,a)]];for(let i=1;i<=N;i++){const e=eraAt(t,Math.min(lerp(a,b,io(i/N)),b-1e-9));if(e!==L[L.length-1][1])L.push([i/N,e]);}
  return L.filter((x,i)=>!i||i===L.length-1||L[i+1][0]-x[0]>=.03).filter((x,i,A)=>!i||x[1]!==A[i-1][1]);}

/* ===== الصوت: مصنوع هنا، بلا ملفات ===== */
let AC=null,hum=null;const audio=()=>{if(!S.snd)return null;try{AC=AC||new (window.AudioContext||window.webkitAudioContext)();if(AC.state==="suspended")AC.resume();}catch(_){AC=null;}return AC;};
function noise(sec){const b=AC.createBuffer(1,AC.sampleRate*sec,AC.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;const s=AC.createBufferSource();s.buffer=b;return s;}
function out(g=1){if(!AC._m){const c=AC.createDynamicsCompressor(),d=AC.createDelay(1),f=AC.createGain(),l=AC.createBiquadFilter(),m=AC.createGain();m.gain.value=.55;d.delayTime.value=.31;f.gain.value=.42;l.type="lowpass";l.frequency.value=2200;m.connect(c);m.connect(d);d.connect(l);l.connect(f);f.connect(d);f.connect(c);c.connect(AC.destination);AC._m=m;}const x=AC.createGain();x.gain.value=g;x.connect(AC._m);return x;}
function tone(f,at,len,g,type="sine",to){const t=AC.currentTime+at,o=AC.createOscillator(),a=AC.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(to)o.frequency.exponentialRampToValueAtTime(to,t+len);a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(g,t+Math.min(.04,len*.2));a.gain.exponentialRampToValueAtTime(.0008,t+len);o.connect(a);a.connect(out());o.start(t);o.stop(t+len+.05);}
const snd={hum(on){if(on){if(hum||!audio())return;const o1=AC.createOscillator(),o2=AC.createOscillator(),n=noise(2),f=AC.createBiquadFilter(),g=AC.createGain();n.loop=true;o1.type="sawtooth";o1.frequency.value=55;o2.type="sine";o2.frequency.value=82.5;f.type="lowpass";f.frequency.value=160;f.Q.value=4;g.gain.value=0;const ng=AC.createGain();ng.gain.value=.5;n.connect(ng);ng.connect(f);o1.connect(f);o2.connect(f);f.connect(g);g.connect(out(.5));o1.start();o2.start();n.start();g.gain.linearRampToValueAtTime(.55,AC.currentTime+.5);hum={o1,o2,n,f,g};}else if(hum){const h=hum,t=AC.currentTime;hum=null;h.g.gain.cancelScheduledValues(t);h.g.gain.setTargetAtTime(0,t,.05);[h.o1,h.o2,h.n].forEach(x=>x.stop(t+.5));}},
  rise(k){if(hum){hum.f.frequency.value=160+k*k*2400;hum.o1.frequency.value=55*(1+k*.5);hum.o2.frequency.value=82.5*(1+k*.5);}},
  boom(big){if(!audio())return;const t=AC.currentTime,n=noise(3),f=AC.createBiquadFilter(),g=AC.createGain();f.type="lowpass";f.frequency.setValueAtTime(big?5200:3000,t);f.frequency.exponentialRampToValueAtTime(70,t+(big?2.8:1.6));g.gain.setValueAtTime(big?1.1:.6,t);g.gain.exponentialRampToValueAtTime(.001,t+(big?3:1.8));n.connect(f);f.connect(g);g.connect(out());n.start();tone(big?92:70,0,big?2.6:1.5,big?.95:.6,"sine",28);},
  chord(notes,g=.13){if(!audio())return;notes.forEach((f,i)=>{tone(f,.10+i*.11,3.6,g,"triangle");tone(f*2.003,.16+i*.11,2.8,g*.35,"sine");});},
  tick(){if(audio())tone(1175,0,.5,.07,"sine"),tone(1760,.06,.6,.05,"sine");}};
const CH={sun:[220,277.18,329.63,440,554.37],blue:[293.66,369.99,440,587.33,739.99],red:[146.83,174.61,220,293.66,349.23]};

/* ===== الكلام ===== */
const txt=$("#txt");let liveB=null;
async function say(o){liveB=null;if(!txt.classList.contains("off")&&txt.childNodes.length){txt.classList.add("off");await wait(RM?80:320);}txt.replaceChildren();if(!o)return;
  if(o.k)txt.append(el("p","k",o.k));if(o.h)txt.append(typeof o.h==="string"?el("h1",null,o.h):o.h);if(o.x)txt.append(el("p","x",o.x));
  if(o.s){const p=el("p","s");p.append("المصدر: ");o.s.forEach((id,i)=>{if(i)p.append(" · ");const a=el("a",null,SRC[id][1]);a.href=SRC[id][0];a.target="_blank";a.rel="noopener";p.append(a);});txt.append(p);}
  if(o.add)txt.append(o.add);
  if(o.b){const n=el("div","nav");o.b.forEach(([t,cls,f])=>{const b=el("button",cls,t);b.type="button";b.onclick=f;n.append(b);});txt.append(n);}
  void txt.offsetWidth;txt.classList.remove("off");}
let job=0; /* كل مشهد جديد يلغي الذي قبله */
const alive=j=>j===job;

/* ===== 1) الاختيار ===== */
async function intro(){++job;NEW=null;V.t=null;V.cloud=0;V.bh=0;V.births=0;V.wd=0;V.sh=[1,0,0,3];V.ringA=0;V.moon=V.mg=0;V.seven=V.sg=0;V.amt=0;era("bare",10);
  const p=$("#pick");p.replaceChildren();for(const t of ORDER){const b=el("button","st"),m=el("img");b.type="button";m.src=IMG[t];m.alt="";{const u=Math.min(W,520)/390;m.style.setProperty("--w",{red:84,sun:150,blue:262}[t]*u+"px");m.style.setProperty("--y",Math.round(HZ*{red:.60,sun:.55,blue:.44}[t])+"px");}b.append(m,el("b",null,TYPES[t].n),el("span",null,TYPES[t].life));b.setAttribute("aria-label",TYPES[t].n+"، تعيش "+TYPES[t].life);b.onclick=()=>gather(t);p.append(b);}
  p.hidden=false;requestAnimationFrame(()=>p.classList.remove("off"));
  const back=S.a.length?[["ارجع إلى نجمتك","soft",()=>{p.classList.add("off");setTimeout(()=>p.hidden=true,500);resume();}]]:null;
  await say({h:"اختر نجمتك",x:S.a.length?"تولد الآن بجانب الأولى. كل يوم عندك 100 مليون سنة من عمرها.":ME.sky?"نجمتك في سماء أفق باقية مكانها. هذه تعيش: كل يوم عندك 100 مليون سنة من عمرها.":"تولد الآن، وتعيش وأنت غائب. كل يوم عندك 100 مليون سنة من عمرها.",b:back});}

/* ===== 2) لمّ السحابة ===== */
let holding=false,auto=false;
async function gather(t){const j=++job,p=$("#pick"),h=$("#hold");p.classList.add("off");setTimeout(()=>p.hidden=true,500);audio();snd.tick();V.nt=t;V.g=0;V.fl=[0,0,0,0];holding=auto=false;
  const P=PAL[t];V.t=null;NEW=P;tw(1300,k=>{if(alive(j))V.cloud=k;});h.hidden=false;h.classList.remove("on");h.focus({preventScroll:true});
  await say({k:TYPES[t].n+" · "+TYPES[t].life,h:"اضغط مطوّلًا",x:"أنت الجاذبية الآن: اجمع الغاز حتى يشتعل. "+TYPES[t].one,b:[["اختر غيرها","soft",()=>{h.hidden=true;snd.hum(0);tw(600,k=>{V.cloud=1-k;}).then(()=>intro());}]]});
  let g=0,lastT=performance.now();const loop=()=>{if(!alive(j)){snd.hum(0);return;}const n=performance.now(),dt=(n-lastT)/1000;lastT=n;const on=holding||auto;g=clamp(g+(on?dt/2.7:-dt/3.4)/FAST,0,1);V.g=io(g);V.sky=1-.42*V.g;if(on){snd.hum(1);snd.rise(g);}else snd.hum(0);h.classList.toggle("on",on||g>.15);if(g>=1)return birth(t);requestAnimationFrame(loop);};loop();}
{const h=$("#hold"),dn=e=>{e.preventDefault();if(h.hidden)return;holding=true;audio();},up=()=>{holding=false;};h.addEventListener("pointerdown",dn);$("#stage").addEventListener("pointerdown",dn);addEventListener("pointerup",up);addEventListener("pointercancel",up);h.addEventListener("contextmenu",e=>e.preventDefault());h.addEventListener("keydown",e=>{if((e.key==="Enter"||e.key===" ")&&!h.hidden){e.preventDefault();auto=true;audio();}});h.addEventListener("touchstart",e=>e.preventDefault(),{passive:false});}

/* ===== 3) الولادة: ينهار كل شيء إلى نقطة، ظلام لحظة، ثم تشتعل ===== */
async function birth(t){const j=++job;$("#hold").hidden=true;holding=false;say(null);txt.classList.add("off");snd.hum(0);
  S.a.push({t,b:now(),ack:0,seen:0});S.i=S.a.length-1;save();
  await tw(420,k=>{V.g=1+k*.9;V.cloud=1-k*.86;V.sky=lerp(.58,.10,k);},E.i);await wait(RM?60:300);
  V.t=t;V.d=0;V.R=0;V.disc=0;snd.boom();snd.chord(CH[t]);const P=RM?.4:1;
  tw(1500,k=>{V.fl[0]=3.4*P*Math.pow(1-k,2.6);},E.l);tw(1900,k=>{V.fl[1]=k*H*.95;V.fl[2]=1.25*P*(1-k);},E.o);tw(5200,k=>{V.fl[3]=1.5*Math.pow(1-k,1.4)*Math.min(1,k*14);},E.l);
  tw(1000,k=>{V.R=k;},E.b);tw(900,k=>{V.cloud=.14*(1-k);V.sky=lerp(.10,1,k);});tw(2400,k=>{V.disc=k;},E.o);tw(1500,k=>{V.amt=k;},E.o);
  era(eraAt(t,0));await wait(2700);if(!alive(j))return;
  const f=new Intl.DateTimeFormat("ar-SA-u-ca-gregory-nu-latn",{weekday:"long",day:"numeric",month:"long",hour:"numeric",minute:"2-digit"}).format(new Date(me().b));
  const second=S.a.some((x,i)=>i!==S.i&&x.t==="blue"&&died("blue",dayOf(x)));
  await say({h:"ولدت نجمتك",x:f+(second?". وقد يكون فيها حديد من نجمتك الأولى.":"")});await wait(3300);if(alive(j))live(true);}

/* ===== 4) الآن ===== */
async function live(fresh){const j=++job,s=me();sceneFor(s.t,dayOf(s));warm(s.t,dayOf(s),dayOf(s));const end=died(s.t,dayOf(s));
  const h=el("h1"),n=el("span","n"),u=el("span","u");h.append(n,u);const x=el("p","x");
  let add=null;if(!S.kept&&!end){add=el("p","s");add.append("محفوظة في هذا الجهاز فقط. ");const b=el("button","lnk","كيف أحفظها؟");b.type="button";b.onclick=()=>sheet("keep");add.append(b);}
  const bh=end&&s.t==="blue",sun=end&&s.t==="sun";
  if(bh||sun){const D=dayOf(s);await say({k:ME.name?"نجمة "+ME.name:null,h:bh?(D>=1?"نجوم من رمادها":"ثقب أسود"):"قزم أبيض",x:bh?"عاشت نجمتك 7 ملايين سنة. وهذا الثقب باقٍ في سمائك.":"عاشت نجمتك 12.3 مليار سنة. وقلبها باقٍ في سمائك، يبرد ببطء.",b:[["ولّد نجمة جديدة","go",()=>intro()],["رحلتها","soft",()=>sheet()]]});V.ek=1;s.seen=D;save();return;}
  await say({k:(ME.name?"نجمة "+ME.name:"نجمتك")+" · عمرها الآن",h,add,b:[["رحلتها","soft",()=>sheet()]]});if(!alive(j))return;h.after(x);
  let lastX="",saveT=0;const loop=()=>{if(!alive(j))return;const d=dayOf(s);V.d=d;const [a,b]=ageLive(d);if(n.textContent!==a)n.textContent=a;if(u.textContent!==b)u.textContent=b;
    const w=nextSt(s.t,d),left=w?(w.d-d)*DAY:0;let y=w?(w.boom?"تنفجر بعد ":"القادم: "+w.t+"، بعد ")+(w.boom&&left<6e4?cnt(Math.max(1,Math.ceil(left/1000)),"ثانية","ثانيتين","ثوانٍ","ثانية"):span(left)):"";if(y!==lastX){x.textContent=lastX=y;}
    const p=ST[s.t].find(z=>z.d>s.ack&&z.d<=d);if(p&&!$("#sheet").classList.contains("on"))return void resume();if(!p)sceneFor(s.t,d);
    if(performance.now()-saveT>4000){saveT=performance.now();s.seen=d;save();}
    setTimeout(()=>requestAnimationFrame(loop),d<1?90:140);};loop();}

/* يرسم المشاهد القادمة قبل وقتها، قطعة كل مرة، فلا تتلعثم الصفحة */
let WQ=[],WT=0;function warm(t,a,b){const L=ERA[t],n=L.findIndex(x=>x[0]>b);WQ=[...new Set(L.filter((x,i)=>x[0]<=b&&(L[i+1]?L[i+1][0]:1e9)>=a).concat(n<0?[]:L.slice(n,n+2)).map(x=>x[1]))];if(!WT)WT=setTimeout(warmStep,60);}
/* قبل أن يجري العمر: ننتظر رسوم ما سيمر به، قطعة كل لقطة، ولا نطيل على جهاز بطيء */
async function ready(L,cap=1600){const t0=performance.now();for(const e of L)while(performance.now()-t0<cap&&G.warm(e))await wait(1);}
function warmStep(){WT=0;while(WQ.length){if(G.warm(WQ[0])){WT=setTimeout(warmStep,45);return;}WQ.shift();}}

/* ===== 5) الرجوع: الوقت يجري من آخر مرة رآها، ويقف عند كل محطة تنتظره ===== */
function pose(s,d){V.t=s.t;V.R=1;V.disc=1;V.cloud=0;V.sky=1;V.amt=1;V.tint=null;V.fl=[0,0,0,0];const e=died(s.t,d);V.bh=s.t==="blue"&&e?34:0;V.wd=s.t==="sun"&&e?1:0;V.births=s.t==="blue"&&d>=1?1:0;V.sh=[1,0,0,3];V.d=d;if(s.t==="blue"&&e)V.R=0;V.from=null;V.era=eraAt(s.t,d);V.ek=1;V.moon=V.mg=s.t==="sun"&&d>=.6&&d<121.6?1:0;V.seven=V.sg=s.t==="red"&&d>=76&&d<80?1:0;}
async function run(a,b,ms,j){/* العمر يجري أمامه، والأرض معه */const s=me(),Q=eras(s.t,a,b);ms=Math.max(ms,Math.min(5200,Q.length*420));let qi=1;const h=el("h1"),n=el("span","n"),u=el("span","u");h.append(n,u);const f=k=>{V.d=lerp(a,b,k);const z=ageLive(V.d);n.textContent=z[0];u.textContent=z[1];skyFor(s.t,V.d);while(qi<Q.length&&V.d>=lerp(a,b,io(Q[qi][0]))-1e-9){const nx=qi+1<Q.length?Q[qi+1][0]:1;era(Q[qi][1],clamp((nx-Q[qi][0])*ms,120,800));qi++;}};f(0);await say({k:"وأنت غائب",h});await ready(Q.map(x=>x[1]));if(!alive(j))return;await tw(ms,k=>{if(alive(j))f(k);},io);}
async function resume(){const j=++job,s=me();if(!s)return intro();const D=dayOf(s);let at=Math.min(s.seen,D);warm(s.t,at,D);
  if(V.t!==s.t||Math.abs(V.d-at)>1e-3||V.nt){V.nt=null;pose(s,at);}
  const q0=ST[s.t].filter(z=>z.d>s.ack&&z.d<=D),gap=(D-at)*DAY;const R0=starAt(s.t,at).R;
  if(!q0.length){if(gap<9e5)return live();
    await run(at,D,1900,j);if(!alive(j))return;const done=()=>live();
    if(s.t==="red"&&D<10&&D>1){V.ring=R0;tw(600,k=>{V.ringA=k;});await say({k:"وأنت غائب",h:"انكمشت",x:"الخط المنقّط حجمها حين تركتها. صارت أصغر بنحو "+redShrink(D)+"% من يومها الأول.",s:["cb"],b:[["تمام","go",()=>{tw(400,k=>{V.ringA=1-k;});done();}]]});}
    else if(s.t==="red"&&D>=10)await say({k:"وأنت غائب",h:"كأن شيئًا لم يكن",x:"تحرق وقودها ببطء شديد. لو كانت تعيش 80 سنة، فعمرها الآن "+life80(D)+".",s:["types"],b:[["تمام","go",done]]});
    else if(gap>DAY*.9)await say({k:"وأنت غائب",h:"كبرت "+ageTxt(D-at).join(" "),x:s.t==="sun"&&D<100?"وزاد نورها نحو "+Math.max(1,Math.round((D-at)/1.1))+"%. هكذا تفعل شمسنا أيضًا، ببطء.":"",s:s.t==="sun"?["sun"]:null,b:[["تمام","go",done]]});
    else live();return;}
  for(let i=0;i<q0.length;i++){const z=q0[i],ms=clamp(900+Math.abs(z.d-at)*90,1100,2600);
    if(i||gap>6e4)await run(at,z.d,ms,j);else V.d=z.d;if(!alive(j))return;at=z.d;
    const go=await stop(z,j,q0.length-i-1,R0);if(!alive(j))return;s.ack=z.d;s.seen=z.d;save();
    if(go==="skip"){s.ack=q0[q0.length-1].d;break;}}
  s.seen=D;save();if(D-at>.02&&!died(s.t,D))await run(at,D,1200,j);if(alive(j)){pose(s,D);live();}}
const life80=d=>{const h=d*1e8/14e12*80*365.25*24;return h<47?cnt(Math.round(h),"ساعة","ساعتين","ساعات","ساعة"):h<24*60?cnt(Math.round(h/24),"يوم","يومين","أيام","يومًا"):cnt(Math.round(h/24/30.44),"شهر","شهرين","أشهر","شهرًا");};
/* محطة واحدة: ما يحدث أمامه، ثم البطاقة */
async function stop(z,j,more,R0){const s=me();if(z.boom)await boom(j);else if(z.pn)await puff(j);else{
    if(z.id==="s12"&&V.era!=="ash"){await say(null);era("dino",500);await wait(700);await tw(1500,k=>{V.rock=k;},E.i);V.rock=null;snd.boom(true);V.fl[1]=0;tw(1500,k=>{V.fl[0]=1.7*(RM?.4:1)*Math.pow(1-k,2);},E.l);era("ash",300);await wait(1200);}
    else sceneFor(s.t,z.d);
    if(z.id==="r1")tw(2600,k=>{V.flare=1.5*Math.sin(k*Math.PI);});
    if(z.id==="b4")tw(2600,k=>{V.births=k;},E.l);
    if(z.id==="r2"||z.id==="r3"){V.ring=z.id==="r2"?20:31;tw(700,k=>{V.ringA=k;});}
    if(z.id==="s16")snd.boom();else snd.chord(CH[s.t].slice(0,3),.08);await wait(500);}
  if(!alive(j))return;const day=z.d<1/24?null:z.d<1?"بعد "+span(z.d*DAY):z.d>1e4?"بعد "+span(z.d*DAY):"اليوم "+Math.round(z.d);
  return new Promise(r=>{const end=v=>{if(V.ringA)tw(400,k=>{V.ringA=Math.min(V.ringA,1-k);});if(V.sh[1]>0){const a=V.sh[1],b=V.sh[0];tw(1600,k=>{V.sh=[b*(1+k*.5),a*(1-k),V.sh[2],V.sh[3]];});}r(v);};
    const b=[[more?"التالي":"تمام","go",()=>end()]];if(more>1)b.push(["إلى الآن","soft",()=>end("skip")]);
    say({k:day,h:z.t,x:z.x,s:z.s,b});});}
/* الانفجار: ترتجف، تنهار، سكون، ثم النور */
async function boom(j){await say(null);txt.classList.add("off");V.t="blue";V.d=.0699;V.R=1;V.bh=0;const P=RM?.35:1;
  if(audio())snd.hum(1);await tw(1500,k=>{V.R=1+.035*Math.sin(k*46)*k*(RM?0:1);V.sky=1-.35*k;snd.rise(k);},E.l);snd.hum(0);
  await tw(300,k=>{V.R=1-k;V.sky=lerp(.65,.06,k);V.amt=1-k;},E.i);await wait(RM?80:520);
  V.tint=[.86,.88,1];tw(4200,k=>{V.tint=mix3([.86,.88,1],[.70,.46,1],k);}).then(()=>{V.tint=null;});snd.boom(true);V.sh=[14,2.2,0,3+Math.random()*20];tw(2100,k=>{V.fl[0]=5.2*P*Math.pow(1-k,3);},E.l);tw(2300,k=>{V.fl[1]=k*H*1.1;V.fl[2]=1.8*P*(1-k);},E.o);
  tw(900,k=>{V.sky=lerp(.06,1,k);});tw(400,k=>{V.amt=k*1.5;}).then(()=>tw(3600,k=>{V.amt=1.5-.5*k;}));tw(5600,k=>{V.sh=[14+k*Math.min(W*.47,H*.27),2.2-1.25*k,0,V.sh[3]];},E.o);
  await wait(1500);tw(1600,k=>{V.bh=34*k;},E.o);snd.chord([110,164.81,220,329.63],.10);await wait(1900);V.d=.07;}
/* نهاية هادئة: ترمي غلافها ويبقى قلبها */
async function puff(j){await say(null);txt.classList.add("off");V.t="sun";V.d=122.99;V.wd=0;V.R=1;const R=starAt("sun",122.99).R*Math.min(W,520)/390;await tw(1600,k=>{V.R=1+.05*Math.sin(k*19)*(RM?0:1);},E.l);
  V.sh=[R*.8,0,1,5];snd.boom();snd.chord([174.61,220,261.63,349.23],.10);tw(1500,k=>{V.fl[0]=.9*(RM?.4:1)*Math.pow(1-k,2);},E.l);era("dark",2600);tw(4600,k=>{V.sh=[lerp(R*.55,Math.min(W*.40,H*.23),k),1.05*Math.min(1,k*3),1,5];},E.o);await tw(2600,k=>{V.wd=k;V.moon=Math.min(V.moon,1-k);},E.io);await wait(900);V.d=123;}

/* ===== رحلتها ===== */
const code=s=>"NJ-"+{red:"R",sun:"S",blue:"B"}[s.t]+Math.round(s.b/1000).toString(36).toUpperCase();
const uncode=x=>{const m=/^\s*NJ-?([RSB])([0-9A-Z]{5,8})\s*$/i.exec(x);if(!m)return null;const s={t:{R:"red",S:"sun",B:"blue"}[m[1].toUpperCase()],b:parseInt(m[2],36)*1000,ack:0,seen:0};return okStar(s)?s:null;};
function sheet(what){const c=$("#card"),sh=$("#sheet"),s=me(),D=dayOf(s);c.replaceChildren();const hd=el("div","hd"),x=el("button","cl","×");x.type="button";x.setAttribute("aria-label","إغلاق");x.onclick=shut;
  const keep=what==="keep";hd.append(el("h2",null,keep?"احفظ نجمتك":"رحلة نجمتك"),x);c.append(hd);
  const K=()=>{S.kept=true;save();c.append(el("p",null,"نجمتك في هذا الجهاز وحده، بلا حساب ولا اسم. وقد يمسح المتصفح ما فيه إذا طال غيابك. ثبّت أفق على شاشتك، فتبقى:"));const o=el("ol","steps");["افتح أفق في سفاري، واضغط زر المشاركة.","اختر «إضافة إلى الشاشة الرئيسية».","افتحه من أيقونته، والصق كود نجمتك مرة واحدة."].forEach(t=>o.append(el("li",null,t)));c.append(o);
    c.append(el("h3",null,"كود نجمتك"));const w=el("div","code"),i=el("input"),b=el("button","soft","انسخ");i.value=code(s);i.setAttribute("aria-label","كود نجمتك، ويمكنك لصق كود هنا");i.autocomplete="off";i.spellcheck=false;b.type="button";w.append(i,b);const n=el("p");n.id="note";n.setAttribute("role","status");
    i.oninput=()=>{b.textContent=i.value.trim().toUpperCase()===code(s)?"انسخ":"أرجعها";n.textContent="";};
    b.onclick=async()=>{if(b.textContent==="انسخ"){try{await navigator.clipboard.writeText(i.value);n.textContent="انتسخ.";}catch(_){i.select();n.textContent="حدّدته لك، فانسخه.";}return;}const z=uncode(i.value);if(!z){n.textContent="الكود ناقص أو فيه حرف زائد.";return;}const at=S.a.findIndex(y=>y.t===z.t&&Math.abs(y.b-z.b)<2000);if(at>=0)S.i=at;else{S.a.push(z);S.i=S.a.length-1;}save();shut();pose(me(),me().seen);resume();};c.append(w,n);};
  if(keep)K();else{c.append(el("p",null,TYPES[s.t].n+". ولدت قبل "+span(D*DAY)+"، وعمرها "+ageTxt(D).join(" ")+"."));
    const r=el("ul","road");let nx=false;for(const z of ST[s.t]){const li=el("li"),ok=z.d<=s.ack,w=z.d<1?span(z.d*DAY):z.d>1e4?span(z.d*DAY):"اليوم "+Math.round(z.d);let b;if(ok){li.className="ok";b=el("button");b.type="button";b.onclick=()=>{shut();again(z);};}else{b=el("div");if(!nx){li.className="nx";nx=true;}}b.append(el("span",null,z.t),el("small",null,w));li.append(b);r.append(li);}c.append(r);
    if(S.a.length>1){c.append(el("h3",null,"نجومك"));const w=el("div","row");S.a.forEach((y,i)=>{if(i===S.i)return;const b=el("button","soft",TYPES[y.t].n);b.type="button";b.onclick=()=>{shut();S.i=i;save();pose(y,y.seen);resume();};w.append(b);});c.append(w);}
    const w=el("div","row"),b=(t,f)=>{const e=el("button","soft",t);e.type="button";e.onclick=f;w.append(e);return e;};
    b("احفظها من الضياع",()=>sheet("keep"));if(S.a.length<6)b("ولّد نجمة ثانية",()=>{shut();intro();});const m=b(S.snd?"الصوت: يعمل":"الصوت: مغلق",()=>{S.snd=!S.snd;save();m.textContent=S.snd?"الصوت: يعمل":"الصوت: مغلق";});
    if(ME.sky){const a=el("a","soft","نجمتك في سماء أفق");a.href="../sky/";w.append(a);}else{const a=el("a","soft","كيف تعيش النجوم؟");a.href="../#starlife";w.append(a);}c.append(w);}
  sh.classList.add("on");sh.setAttribute("aria-hidden","false");x.focus({preventScroll:true});c.scrollTop=0;}
function shut(){const sh=$("#sheet");sh.classList.remove("on");sh.setAttribute("aria-hidden","true");}
$("#sheet").addEventListener("click",e=>{if(e.target.id==="sheet")shut();});addEventListener("keydown",e=>{if(e.key==="Escape")shut();});
/* يعيد محطة رآها، ثم يرجع إلى الآن */
async function again(z){const j=++job,s=me();pose(s,z.boom?.0699:z.pn?122.99:z.id==="s12"?z.d-1e-6:z.d);if(z.boom)V.bh=0,V.R=1;await stop(z,j,0,0);if(alive(j)){pose(s,dayOf(s));live();}}

/* لمسة على النجمة: توهج صغير. ولمسات أخرى يكتشفها الزائر */
let hop=0,wat=0,watT=0;$("#stage").addEventListener("pointerdown",e=>{if(!V.t||!$("#hold").hidden)return;const x=e.clientX,y=e.clientY,z=Math.min(W,520)/390,near=(a,b,r)=>Math.hypot(x-a,y-b)<r;
  if(V.wd<.5&&V.bh<1&&near(W/2,H*V.cy,cur().R*z+14)){tw(1100,k=>{V.flare=1.2*Math.sin(k*Math.PI);});snd.tick();}
  else if((V.era==="dino"||V.era==="dawn")&&G.hit.hop&&near(...G.hit.hop)&&!hop){hop=1;snd.tick();tw(620,k=>{V.hop=Math.sin(k*Math.PI)*20;}).then(()=>{hop=0;V.hop=0;});}
  else if(V.era==="city"&&G.hit.wat&&near(...G.hit.wat)&&!V.peek){const n=performance.now();wat=n-watT<1600?wat+1:1;watT=n;snd.tick();if(wat>=3){wat=0;snd.chord([440,554.37,659.25],.06);tw(700,k=>{V.peek=k;}).then(()=>wait(5200)).then(()=>tw(700,k=>{V.peek=1-k;})).then(()=>{V.peek=0;});}}});

/* ===== البداية ===== */
resize();addEventListener("resize",resize);if(ME.av){const a=$("#me");a.hidden=false;a.firstChild.src=ME.av;}
let hid=0;document.addEventListener("visibilitychange",()=>{if(document.hidden){hid=Date.now();if(hum)snd.hum(0);holding=false;}else if(hid&&Date.now()-hid>6e4&&me()&&V.t&&!V.nt)resume();});
addEventListener("storage",e=>{if(e.key===KEY_S)location.reload();});
requestAnimationFrame(frame);
/* للمعاينة: القفز في الزمن من خارج الصفحة */
if(TRY)window.LIFE={get star(){return me()||null;},day:()=>me()?dayOf(me()):0,to(d){const s=me();if(!s)return false;OFF+=(d-dayOf(s))*DAY;store.set("ufuq-life-off",OFF);resume();return true;},state:()=>({V,S,job,W,H,HZ,G,cur:cur()}),stations:()=>me()?ST[me().t]:[],go:gather};
me()?resume():intro();
