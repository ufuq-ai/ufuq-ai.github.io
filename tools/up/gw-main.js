/* ترتيب السقوط: الأقرب أولًا، ويبدأ بكلمة ثم يتسارع إلى انهيار. والبطاقة بعد ما بداخلها */
function plan(P,cx,cy,t0,span,dur,pw){const O=[...P].filter(p=>!p.hero).sort((a,b)=>Math.hypot(a.x-cx,a.y-cy)-Math.hypot(b.x-cx,b.y-cy)),n=O.length;O.forEach((p,i)=>{const j=((i*.618)%1)-.5;p.a=t0+span*clamp(Math.pow(i/Math.max(1,n-1),pw)+j*.10);p.d=dur*(.86+.28*((i*.382)%1))});
 P.forEach(p=>{p.t0=p.e.style.transform;p.o0=p.e.style.opacity;p.r1=Math.hypot(p.x-cx,p.y-cy);if(p.end&&p.end.length&&!p.hero){const l=Math.max(...p.end.filter(k=>!k.hero).map(k=>k.a+k.d*.8),0);p.a=Math.max(p.a,Math.min(l,t0+span+dur*.4))}})}
/* انحناء الضوء حول الثقب يزيح ما حوله للخارج: r′ = (r + √(r² + 4θ²))/2 */
const lf=m=>sm(190,64,m);
const lens=(r,E)=>.5*(r+Math.sqrt(r*r+4*E*E));
function path(p,k,cx,cy,E,out){const X=p.x-cx,Y=p.y-cy,r0=Math.hypot(X,Y)+1,a0=Math.atan2(Y,X),r=r0*Math.pow(Math.max(0,1-Math.pow(k,2.1)),.8),a=a0-1.5*Math.pow(k,2.4)*(1+90/(r+60)),R=k>0||r0>30?lens(r,E*lf(p.m)):r;out[0]=cx+Math.cos(a)*R;out[1]=cy+Math.sin(a)*R;out[2]=r;out[3]=r0;return out}
const A0=[0,0,0,0],A1=[0,0,0,0];
/* w: {t,x,y,s,E,wave:نصف قطر الموجة,wk:قوتها,sx,sy:اهتزاز الكاميرا} */
function fall(P,w){for(const p of P){if(p.gone||p.hero)continue;const k=clamp((w.t-p.a)/p.d);path(p,k,w.x,w.y,w.E,A0);const r0=A0[3];let dx=A0[0]-p.x+w.sx,dy=A0[1]-p.y+w.sy;
  if(w.wk>0){const z=(r0-w.wave)/80,g=w.wk*Math.exp(-z*z)*Math.exp(-r0/900);dx+=(p.x-w.x)/r0*g;dy+=(p.y-w.y)/r0*g}
  if(k<=0){const q=w.E*lf(p.m),mt=q>1?Math.min(1.35,lens(r0,q)/r0):1,mr=q>1?Math.max(.72,.5*(1+r0/Math.sqrt(r0*r0+4*q*q))):1;
   if(mt<1.004){p.e.style.transform=`translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px)`+p.base;continue}
   const a=Math.atan2(p.y-w.y,p.x-w.x),c=Math.cos(a),s=Math.sin(a);p.e.style.transform=`translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px) matrix(${(mr*c*c+mt*s*s).toFixed(4)},${((mr-mt)*c*s).toFixed(4)},${((mr-mt)*c*s).toFixed(4)},${(mr*s*s+mt*c*c).toFixed(4)},0,0)`+p.base;continue}
  path(p,Math.max(0,k-.02),w.x,w.y,w.E,A1);const va=Math.atan2(A0[1]-A1[1],A0[0]-A1[0]),q=A0[2]/r0,k3=k*k*k,sc=Math.pow(Math.max(q,.0001),.62)*(1/(1+k3*p.m/200)),str=1+2.6*k3,sa=sc*str,st=sc/Math.pow(str,.8),tw=-1.1*Math.pow(k,2.2),c=Math.cos(va),s=Math.sin(va),ct=Math.cos(tw),sn=Math.sin(tw);
  /* تمطّط باتجاه الحركة، بعد لفّة صغيرة */
  const m=sm(0,.35,k),SA=mix(1,sa,1),ST=mix(1,st,1),a=SA*c*c+ST*s*s,b=(SA-ST)*c*s,d=SA*s*s+ST*c*c,bb=b*m,aa=mix((SA+ST)/2,a,m),dd=mix((SA+ST)/2,d,m);
  p.e.style.transform=`translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px) matrix(${(aa*ct+bb*sn).toFixed(4)},${(bb*ct+dd*sn).toFixed(4)},${(-aa*sn+bb*ct).toFixed(4)},${(-bb*sn+dd*ct).toFixed(4)},0,0)`+p.base;
  if(p.im)p.e.style.borderRadius=(50*Math.min(1,k*1.5)).toFixed(1)+'%';p.e.style.opacity=k>=1?0:(p.op*(1-sm(.78,.99,k))).toFixed(3);if(k>=1)p.gone=1}}
/* لون القطعة لغبارها */
const rgb=s=>{const m=s&&s.match(/[\d.]+/g);return m&&m.length>=3&&(m.length<4||+m[3]>.15)?[m[0]/255,m[1]/255,m[2]/255]:null},PAL=[[.62,.40,1],[1,.55,.78],[1,.80,.52],[.45,.55,1]];
const R1=(()=>{let s=20261231;return()=>(s=(s*16807)%2147483647)/2147483647})();
function dustOf(P,N,h,t0,t1,amb){const o=[],w=innerWidth,V=P.filter(p=>!p.hero),W=V.reduce((a,p)=>a+Math.sqrt(p.m)*(p.im?5:1),0)||1;
 for(const p of V){const c=getComputedStyle(p.e),C=p.im?null:(p.end?rgb(c.backgroundColor):rgb(c.color))||null,n=Math.round(N*Math.sqrt(p.m)*(p.im?5:1)/W),r=p.e.getBoundingClientRect();for(let i=0;i<n;i++){const q=C?C.map(x=>.25+.75*x):PAL[(R1()*4)|0],b=.35+.9*Math.pow(R1(),3);o.push(r.left+R1()*r.width,h-(r.top+R1()*r.height),p.a+p.d*(.05+.5*R1()),p.d*(.75+.5*R1()),q[0]*b,q[1]*b,q[2]*b,R1(),0,0,.55+.9*Math.pow(R1(),2),0)}}
 for(let i=0;i<amb;i++){const q=PAL[(R1()*4)|0],b=.12+.5*Math.pow(R1(),3);o.push((R1()*1.5-.25)*w,(R1()*1.4-.2)*h,t0+(t1-t0)*Math.pow(R1(),.7),1.3+1.2*R1(),q[0]*b,q[1]*b,q[2]*b,R1(),0,0,.5+.7*R1(),0)}return o}
/* ---- المقلب: أول شاشة من الاتجاه الذي رفضه خالد، صورة ونصوص، بدخلة مبالغ فيها عمدًا ---- */
const JOKE=`<div class="gj-im" data-gw="1"></div><div class="gj-sh" data-gw="1"></div><div class="gj-gl" data-gw="1"></div><div class="gj-hd"><b>أفق الذكاء</b><span></span><svg viewBox="0 0 24 24"><path d="M4 8h9M19 8h1M4 16h1M11 16h9"/><circle cx="16" cy="8" r="2.6"/><circle cx="8" cy="16" r="2.6"/></svg></div>
<div class="gj-tx"><b class="gj-k">نقدّم لكم الشكل الجديد</b><b class="gj-h">أفق الذكاء</b><div class="gj-n"><span>فوق أفق الرياض الآن: الشعرى اليمانية والعيوق</span></div><p>موسوعة عربية للفلك والفضاء تستخدم الذكاء الاصطناعي: اسأل «أفق» فيجيبك من معلومات موثقة بمصادرها.</p><div class="gj-q"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.200-4.200"/></svg>مثل: لماذا المريخ أحمر؟</div></div>
<div class="gj-nv"><b>الرئيسية</b><b>جرّب</b><div class="gj-as"><svg viewBox="-50 -50 100 100"><defs><linearGradient id="gjg" x2="1" y2="1"><stop offset="0" stop-color="#fff0c0"/><stop offset=".35" stop-color="#e3b04b"/><stop offset=".62" stop-color="#a8731f"/><stop offset="1" stop-color="#f6d583"/></linearGradient></defs><path d="M0-48 14-34 34-34 34-14 48 0 34 14 34 34 14 34 0 48-14 34-34 34-34 14-48 0-34-14-34-34-14-34Z" fill="url(#gjg)" stroke="#5a3a10"/></svg><b>اسأل<br>أفق</b></div><b>المختبر</b><b>المزيد</b></div><div class="gj-v"><b>وش رأيك في شكلنا الجديد؟</b><div><i>رهيب</i><i>رجعوا القديم</i></div></div>`;
/* مواعيد المشهد بالثواني */
const A={spark:.45,bend:1.15,out:2.55,hit:3.5,fall:3.55,span:3.7,dur:1.3,last:7.35,snap:8.95,solo:9.95,dive:12,dark:13.5,joke:14.4,vote:18.7,plip:24,slurp:24.55,jend:25.4,burp:25.65,line:25.85,ask:27.35,rep:31.95,dress:33.95,dawn:35.65,sun:37,title:37.25,page:39.25,end:41.9};
/* جبهة التمزق: ثلاث بلعات، كل وحدة أوسع من اللي قبلها، وبأصابع مو دائرة */
const front=(d,a)=>{const x=clamp(Math.pow(d,.86)+(d*.6+.12)*(.13*Math.sin(3*a+1.2+d*5)+.10*Math.sin(5*a-.6-d*7)+.05*Math.sin(11*a+2.1+d*9)));return x<.27?A.fall+x/.27*.95:x<.60?A.fall+1.25+(x-.27)/.33*.85:A.fall+2.45+(x-.60)/.40*1.15};
/* مسار ناعم يمر بالنقاط في أوقاتها */
const spl=(K,t)=>{let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const a=K[Math.max(0,i-1)],b=K[i],c=K[i+1],d=K[Math.min(K.length-1,i+2)],h=c[0]-b[0],s=clamp((t-b[0])/h),s2=s*s,s3=s2*s;return b.slice(1).map((v,j)=>{const m0=i?(c[j+1]-a[j+1])/(c[0]-a[0])*h:0,m1=(d[j+1]-b[j+1])/(d[0]-b[0]||1)*h;return(2*s3-3*s2+1)*v+(s3-2*s2+s)*m0+(-2*s3+3*s2)*c[j+1]+(s3-s2)*m1})};
/* اهتزاز الكاميرا: مربع مجموع الصدمات، بضجيج ناعم */
const nz=(t,s)=>Math.sin(t*7.3+s)*.5+Math.sin(t*12.7+s*2.3)*.3+Math.sin(t*19.1+s*4.1)*.2,shake=t=>{let q=0;for(const[a,v,d]of[[A.hit,.85,.9],[A.snap+.1,.5,.9],[A.slurp+.55,.42,1.5]])if(t>=a)q=Math.max(q,v-(t-a)*d);q=Math.max(q,.36*sm(A.fall,A.fall+A.span,t)*(1-sm(A.solo-1.2,A.solo-.6,t)),.55*sm(A.dive+.45,A.dark-.35,t)*(1-sm(A.dark-.25,A.dark,t)));q=clamp(q);return[15*q*q*nz(t,1),15*q*q*nz(t,5),q]};
/* كلام الموقع مع الزائر: جملة وحدة في كل لحظة. [بداية، نهاية، الجملة، مكانها]. أي جملة جديدة تنضاف هنا. اللقب من شخصيته المحفوظة، ومن ما عنده لقب تكفيه الجملة بلا اسم */
const NM=["سهيل","الشعرى","العيوق","السماك","الدبران","الثريا","السها","الفرقد","النسر الطائر","فم الحوت","قلب العقرب","الجدي"],
 nick=()=>{try{const m=JSON.parse(localStorage.getItem('ufuq-me')||'null');if(m&&m.born&&Array.isArray(m.nm)&&NM[m.nm[0]]&&+m.nm[1]>0)return NM[m.nm[0]]+' '+(+m.nm[1])}catch(e){}return''},
 ANS=[['خوّفتوني','نعتذر…\nما توقعنا المقلب يضبط كذا'],['كنت عارف','أكيد،\nواضح إنك ما رمشت']],
 SAY=(n,a)=>[[.55,2.35,'لحظة… مو أنا اللي سويتها','lo'],[A.line,A.ask-.12,n?`يا ${n}، لسا معنا؟`:'لسا معنا؟'],[A.ask,A.rep-.1,'لا تخاف، نمزح معك'],...(a==null?[]:[[A.rep,A.dress-.1,ANS[a][1]]]),[A.dress,A.dawn+.1,'ما راح أفق،\nكان يغيّر ملابسه']];
let on=false,BAR=null,PRE=null;
const mk=(c,h)=>{const e=document.createElement('div');e.className=c;e.dataset.gw=1;if(h)e.innerHTML=h;return e};
/* زر التخطي وزر الصوت. الصوت لا يبدأ إلا منه */
function bars(){if(BAR)return BAR;const bar=mk('gw-bar'),skip=document.createElement('button'),snd=document.createElement('button');skip.type=snd.type='button';skip.className='gw-sk';skip.textContent='تخطَّ المشهد';snd.className='gw-sk gw-sn';snd.setAttribute('aria-pressed','false');snd.textContent='شغّل الصوت';bar.append(skip,snd);document.body.append(bar);
 const B=BAR={bar,skip,snd,S:null,now:()=>0,tog(){const v=snd.getAttribute('aria-pressed')!=='true';snd.setAttribute('aria-pressed',v);snd.textContent=v?'اكتم الصوت':'شغّل الصوت';try{if(!B.S)B.S=soundOn(()=>B.now());B.S.mute(!v)}catch(e){console.warn(e)}}};snd.onclick=B.tog;return B}
/* قبل الصفر بخمس ثوانٍ: أطراف الشاشة تعتم مع كل ثانية، والعين تنجمع على العدّ. left ترجع ما بقي بالملي ثانية */
function pre(o){if(on||PRE)return;const e=mk('gw-pre'),B=bars();e.setAttribute('aria-hidden','true');document.body.append(e);PRE={e,x:innerWidth/2,y:innerHeight*.42};B.skip.hidden=true;B.now=()=>-o.left()/1e3;B.bar.style.visibility='visible';
 const f=()=>{if(on||!PRE)return;const L=o.left()/1e3;if(L<-3){B.bar.remove();e.remove();BAR=PRE=null;return}const bp=o.at&&o.at();if(bp&&bp.y>40&&bp.y<innerHeight-40){PRE.x=bp.x;PRE.y=clamp(bp.y,90,innerHeight-90)}
  const k=clamp(5-L,0,5),n=Math.floor(k),v=(n+sm(0,.45,k-n))/5;e.style.setProperty('--x',PRE.x+'px');e.style.setProperty('--y',PRE.y+'px');e.style.opacity=(.86*v).toFixed(3);B.bar.style.opacity=sm(5.4,4.6,L)||sm(0,1,5.4-L);requestAnimationFrame(f)};f()}
/* o: base مكان الملفات، from عنصر العدّ، dark() يبدّل الشكل في الظلام، arc() قوس الأفق في أول شاشة، done() */
function play(o={}){if(on)return;on=true;
 /* رسوم الصفحة المتحركة تقف وقت المشهد، فيبقى الجهاز كله له، وترجع مع الشروق */
 const RA=window.requestAnimationFrame,CA=window.cancelAnimationFrame,raf0=RA.bind(window),caf0=CA.bind(window);let hold=[],hid=0;window.requestAnimationFrame=f=>{if(!hold)return raf0(f);hold.push([--hid,f]);return hid};window.cancelAnimationFrame=i=>{if(hold&&i<0)hold=hold.filter(x=>x[0]!==i);else caf0(i)};let sv=[];const quiet=()=>document.querySelectorAll('#view svg,header svg,.fw svg').forEach(s=>{if(s.pauseAnimations&&!s.ownerSVGElement&&!s.animationsPaused()){s.pauseAnimations();sv.push(s)}});
 const free=()=>{if(!hold)return;sv.forEach(s=>s.isConnected&&s.unpauseAnimations());sv=[];root.classList.remove('gw-lz');const h=hold;hold=null;window.requestAnimationFrame=RA;window.cancelAnimationFrame=CA;h.forEach(x=>raf0(x[1]))};
 const W=()=>innerWidth,H=()=>innerHeight,b=o.base||'',root=document.documentElement,B=bars(),{bar,skip,snd}=B,was=!!PRE;skip.hidden=false;
 const box=mk('gw');box.setAttribute('aria-hidden','true');const bk=mk('gw-bk'),jk=mk('gw-jk',JOKE.replace(/@/g,b)),cv=document.createElement('canvas'),tt=mk('gw-tt'),ln=mk('gw-ln','<b></b>'),dot=mk('gw-dt','<i></i>'),say=mk('gw-say'),rp=mk('gw-rp');ANS.forEach((x,i)=>{const e=document.createElement('button');e.type='button';e.textContent=x[0];e.onclick=()=>{if(ans!=null||!rp.classList.contains('on'))return;ans=i;off+=Math.max(0,A.rep-T);say.textContent=x[1].replace('\n',' ');B.S&&B.S.jump()};rp.append(e)});rp.inert=true;
 /* زرا السؤال فوق المرسوم في المزحة: أي واحد يجيب الثقب في لحظته */
 const vt=mk('gw-vt'),vk=[...jk.querySelectorAll('.gj-v i')];let vote=null,von=0;vk.forEach((v,i)=>{const e=document.createElement('button');e.type='button';e.setAttribute('aria-label',v.textContent);e.onclick=()=>{if(vote!=null||!von)return;vote=i;v.classList.add('on');jumpTo(A.plip-.30)};vt.append(e)});vt.inert=true;
 say.setAttribute('role','status');box.append(bk,jk,cv,dot,tt,ln);document.body.append(box,say);document.body.append(bar,rp,vt);root.classList.add('gw-lk','gw-lz');quiet();
 if(document.querySelector('dialog[open]')&&box.showPopover)[box,bar,rp,vt].forEach(e=>{e.popover='manual';e.showPopover()});
 setTimeout(()=>say.textContent='أفق يلبس شكله الجديد. المحتوى نفسه لم يتغير.',60);
 const lite=(navigator.deviceMemory||8)<=3||(navigator.hardwareConcurrency||8)<=4&&W()<700&&(navigator.deviceMemory||8)<4,NP=lite?420:1300;
 let tex=false,hole=null;try{hole=glStage(cv,lite)}catch(e){console.warn(e)}let canvas=cv;const flat=()=>{tex=false;canvas=document.createElement('canvas');cv.replaceWith(canvas);hole=flatStage(canvas)};if(!hole)flat();
 const bp=o.at&&o.at(),born=bp&&bp.y>40&&bp.y<H()-40?{x:bp.x,y:clamp(bp.y,90,H()-90)}:null;
 tex=!!(hole&&hole.hf)&&!window.GW.old;let sh=null,jsh=null,brR=null,hold0=0,hdd=false,hold1=0,stage=0;const dpr=Math.min(devicePixelRatio||1,lite?1.5:2),fail=e=>{console.warn('gw-tex',e);tex=false};
 const capture=async()=>{const w=W(),h=H(),be=document.querySelector('header .brand,.brand');const o=await TX.shot(document.body,w,h,Math.min(dpr,Math.sqrt(2.6e6/(w*h))),['full','art','base'],160);
  const c0=o.full.getContext('2d').getImageData(o.full.width*.5|0,o.full.height*.35|0,60,60).data;let a=0;for(let i=3;i<c0.length;i+=4)a+=c0[i];if(!a)throw Error('blank');
  if(be){const r=be.getBoundingClientRect();if(r.width>40&&r.bottom>0){const n=await TX.shot(be,r.width,r.height,Math.min(4,dpr*1.8),['full'],160,'*{box-shadow:none!important;filter:none!important;text-shadow:none!important}.brand,.brand *{color:#fff!important;-webkit-text-fill-color:#fff!important}');o.name=n.full;brR=r}}return o};
 const ready=o=>{const w=W(),h=H(),bo=born||{x:w/2,y:h*.42};const cx=mix(bo.x,w/2,.3),cy=mix(bo.y,h*.42,.3);const M=matter(o,{W:w,H:h,cx,cy,tm:front,lite,root:document.body,skip:brR&&[brR.left-6,brR.top-6,brR.right+6,brR.bottom+6],skipT:A.last-1.1});hole.page(o,M,w,h);if(o.name)hole.name(o.name,brR.width,brR.height,nameOf(o.name,brR,0,0,A.snap,.95,.95,lite));stage=1};
 if(tex)capture().then(o=>{if(!fin&&tex)ready(o)}).catch(fail);
 let pc=null,jc=null,dc=null,hero=null,ph=0,T=0,last=0,raf=0,off=0,fin=false,jokeOK=false,quick=0,rate=1;const small=()=>Math.min(W(),H()*.72);
 const lit=(m=>m&&(+m[0]+ +m[1]+ +m[2])>380)(getComputedStyle(document.body).backgroundColor.match(/[\d.]+/g));
 const big=new Image();big.src=b+(W()>H()?'as-w.webp':'as-p.webp');jk.style.setProperty('--im',`url("${big.src}")`);
 Promise.all([big.decode(),document.fonts?Promise.all([document.fonts.load('700 40px GwReem','أفق'),document.fonts.load('400 18px GwNaskh','أفق')]):0]).then(()=>jokeOK=true,()=>{});
 const hush=()=>{if(bk.style.opacity!=='1'){bk.style.opacity=1;root.classList.add('gw-on')}};let ud=0;const back=()=>{if(ud)return;ud=1;hush();if(pc){pc.undo();pc=null;root.classList.remove('gw-wh');if(hero&&hero.up){hero.up.e.style.background='';hero.up.e.style.borderColor=''}}};
 const swap=()=>{if(ph>=1)return;back();ph=1;try{o.dark&&o.dark()}catch(e){console.warn(e)}if(hold)quiet()};
 const finish=()=>{if(fin)return;fin=true;caf0(raf);free();clearTimeout(dog);clearInterval(slow);swap();if(dc){dc.undo();dc=null}EV.forEach(([t,f])=>removeEventListener(t,f,true));box.remove();bar.remove();rp.remove();vt.remove();root.classList.remove('gw-on','gw-lk','gw-wh','gw-hd');setTimeout(()=>say.remove(),4e3);try{hole.end()}catch(e){}B.S&&B.S.end();BAR=null;if(PRE){PRE.e.remove();PRE=null}on=false;o.done&&o.done()};
 /* أي لمسة وقت المقلب تكشف أفق مباشرة، والزر يتخطى المشهد كله */
 const jumpTo=t=>{off=0;T=t;B.S&&B.S.jump()};
 const reveal=e=>{if(T>=A.dawn||e===1&&quick===2)return;/* لمسات ورا بعض ما تعيد الجملة */von=0;vt.inert=true;vt.classList.remove('on');const pk=e===1&&T>A.joke-.2;quick=pk?2:1;rate=pk?1:1.6;swap();jk.style.display='none';dot.style.opacity=0;hole.noPage&&hole.noPage();if(pk)ph=3;jumpTo(pk?A.dawn-1.75:A.dawn+.55)};
 const next=()=>{if(T<A.line||quick)return reveal(1);const v=SAY(nk,ans).find(x=>x[0]>T+.15);if(T>A.line+.5)jumpTo(v?v[0]-.05:A.dawn)},near=e=>{for(const k of von?vt.children:rp.children){const b=k.getBoundingClientRect();if(e.clientX>b.left-22&&e.clientX<b.right+22&&e.clientY>b.top-26&&e.clientY<b.bottom+26)return von||rp.classList.contains('on')}};
 B.now=()=>T;const sound=B.tog;
 const inB=e=>e.target===skip||e.target===snd||rp.contains(e.target)||vt.contains(e.target),at=(e,k)=>{const r=k.getBoundingClientRect();return T>.8&&T<A.dark&&e.clientX>r.left&&e.clientX<r.right&&e.clientY>r.top&&e.clientY<r.bottom};
 const EV=[['pointerdown',e=>{if(inB(e))return;if(at(e,skip))setTimeout(reveal);else if(at(e,snd))sound();e.preventDefault();e.stopPropagation();if(T>A.dark&&!near(e))next()}],['click',e=>{if(inB(e))return;e.preventDefault();e.stopPropagation()}],['wheel',e=>{e.preventDefault();if(T>A.dark&&T<A.line)reveal(1)}],['touchmove',e=>e.preventDefault()],['keydown',e=>{if(e.metaKey||e.ctrlKey||e.altKey)return;if(e.key==='Tab'){/* التنقل بين أزرار المشهد فقط، لا الصفحة اللي وراه */const F=von?[...vt.children]:rp.classList.contains('on')?[...rp.children]:bar.style.visibility==='visible'?[skip,snd]:[];e.preventDefault();if(F.length){const i=F.indexOf(document.activeElement);F[(i+(e.shiftKey?-1:1)+F.length)%F.length].focus()}return}if(inB(e)&&/^(Enter| )$/.test(e.key))return;if(e.key==='Escape'){e.preventDefault();reveal()}else if(T>A.dark){e.preventDefault();next()}if(/^( |Page|Arrow|Home|End)/.test(e.key))e.preventDefault()}]];
 EV.forEach(([t,f])=>addEventListener(t,f,{capture:true,passive:false}));skip.onclick=()=>reveal();
 /* لو علق شيء، ترجع الصفحة طبيعية مهما صار */
 const dog=setTimeout(()=>window.GW.at==null&&finish(),(A.end+14)*1e3);let beat=performance.now();const slow=setInterval(()=>{if(!document.hidden&&window.GW.at==null&&performance.now()-beat>3500)finish()},1000);
 const frame=n=>{if(fin)return;raf=raf0(frame);beat=performance.now();try{step(n)}catch(e){console.warn('gw',e);if(hole&&hole.gl){try{flat();return}catch(x){}}finish()}};
 const css=(q,k,v)=>{const e=typeof q==='string'?jk.querySelector(q):q;e.style[k]=v};
 const step=n=>{const dt=last?n-last:0;last=n;T+=Math.min(dt,250)/1e3*rate+off;off=0;if(window.GW.at!=null){T=window.GW.at;if(T===window.GW._t&&++window.GW._n>1)return;if(T!==window.GW._t){window.GW._t=T;window.GW._n=0}}if(tex&&jsh&&!jsh.ok&&!jsh.no&&T>A.plip-.03&&T<A.plip+.3&&hold1<1400&&window.GW.at==null){hold1+=dt;T=A.plip-.03}
  if(tex&&!stage&&T>=A.bend&&T<A.dark){hold0+=dt;if(hold0>4600&&window.GW.at==null)fail('late');else{if(window.GW.at!=null)window.GW._n=0;else T=A.bend-.001}}
  const w=W(),h=H(),u=small(),mx=w/2,my=h*(w>h?.46:.42),[qx,qy]=shake(T);
  const q={x:mx,y:my,s:0,T,I:.15,RO:.16,Q:0,K:0,G:0,VL:0,VR:1.2,HT:0,WA:0,PT:0,SR:0,sx:0,sy:0,sw:120,PW:1,BS:.034,FL:0,CA:0,EX:1.15,P:0,E:0,M:0};
  bar.classList.toggle('z0',T>.6);bar.classList.toggle('dm',T>2.6);bar.style.opacity=(was?1:sm(.8,1.3,T))*(1-sm(A.dark-.2,A.dark,T));bar.style.visibility=(was||T>.8)&&T<A.dark?'visible':'hidden';if(PRE)PRE.e.style.opacity=.86*(1-sm(A.hit,A.hit+.7,T));
  if(T<A.dark&&tex&&stage===1&&T>=A.bend-.02){const bo=born||{x:mx,y:my},m=sm(A.hit,A.fall+3.6,T),mR=w/BC;hush();
   q.x=mix(bo.x,mx,m)+qx;q.y=mix(bo.y,my,m)+qy;q.PG=1;q.BS=.034*sm(A.bend,A.hit,T)+.002;
   /* الأثر قبل الشيء: الصفحة تنحني حول نقطة فاضية، وتعتم. ثم ظل بلا قرص. ثم يشتعل من أول رمل */
   const bn=sm(A.bend,A.out,T),op=sm(A.out-.25,A.hit-.25,T),ta=T-A.hit,g1=sm(0,.9,ta),g2=sm(1.25,2.1,ta),g3=sm(2.45,3.7,ta),maj=clamp((T-A.solo+.7)/(A.dive-A.solo+.7)),dv=clamp((T-A.dive)/(A.dark-A.dive-.03));
   const Mj=maj*maj*(3-2*maj)*.55+maj*.45;let R=mR*(.036*op*(1+.05*Math.sin(T*2.1))+.022*g1+.022*g2+.024*g3);R=R*Math.pow((w>h?.26*h/w:.40)/.104,Mj);if(dv>0)R*=Math.exp(Math.pow(dv,1.6)*3.6);q.s=Math.max(R,.02);
   q.E=Math.max(R*BC*1.22,mR*BC*(.03*bn+.045*bn*bn+.02*g1)*(1-Mj));q.TW=(.10*bn+.42*sm(A.hit-.2,A.fall+2.5,T))*(1+.6*g3);q.PU=.05*bn+.10*sm(A.hit,A.fall+3,T);
   const ig=sm(A.hit-.03,A.hit+.45,T),eat=.34*g1+.30*g2+.36*g3;
   q.Q=ig*(.40+.95*eat*(1-.25*Mj)+1.2*Math.exp(-Math.max(0,ta)*2.6))*(1+1.0*sm(.2,.7,dv))*(1-sm(.60,.90,dv));
   q.I=(mix(.10,.165,eat)+.005*Mj+.010*Math.sin(T*.6)*(1-Mj))*Math.exp(-Math.pow(dv,1.5)*3.3);q.RO=(.16+.06*Mj)*(1-sm(.25,.85,dv));q.HT=.25*Mj+dv*.6;q.TH=T<A.solo?T:A.solo+(T-A.solo)*.42;
   q.G=op*(1-sm(.5,1,dv));q.VL=1;q.K=sm(A.hit+.4,A.fall+2.2,T)*(1-sm(.5,.95,dv))*.42;q.WA=ta>0?ta*760:0;if(q.WA>1500)q.WA=0;
   q.DM=mix(mix(.80,.42,bn),lit?.16:.13,sm(A.out,A.hit-.1,T))*(1-.45*sm(A.fall+2,A.fall+3.6,T))+.10*Math.exp(-Math.max(0,ta)*1.5)*(ta>0?1:0);q.LT=ig*(.62+.38*eat);q.SA=.30*sm(A.fall+.6,A.last,T)+.6*sm(A.last,A.snap+.6,T);q.LFT=sm(A.fall+.3,A.fall+1.6,T);
   q.FL=.62*ig*(1-sm(.6,1,dv))*(1-.35*Mj);q.CA=.012*sm(.3,1,dv)*(1-sm(.9,1,dv))+.006*Math.exp(-Math.max(0,ta)*4)*ig;q.PT=0;
   if(brR){/* الاسم: ينسحب، يوقف، يرجع شوي عكس التيار، ثم ينفك حرفًا حرفًا، والشعار آخر شيء */
    const bx=brR.left+brR.width/2,by=brR.top+brR.height/2,g=sm(A.last-1.0,A.last+.35,T),st=Math.max(0,T-A.last),up=mix(1,Math.min(1.8,w*.66/brR.width),g),hx=clamp(bx,brR.width*up/2+14,w-brR.width*up/2-14),X=q.x-hx,Y=q.y-by;
    const f=.26*(1-Math.exp(-st*1.5))-.13*sm(.62,1.0,st)*(1-sm(1.15,1.6,st))+.16*sm(1.2,1.9,st),tr=(T>A.last?1.1+st*1.5:0)*(1-sm(1.5,1.9,st));q.HC=[mix(bx,hx,g)+X*f*.8+Math.sin(T*61)*tr*.55,by+34*g+Y*f*.8+Math.cos(T*53)*tr*.45];q.HU=up;q.HA=T>=A.last-1.1?1:0;q.HV=mix(q.DM,.44,g);q.FL*=1-.8*g*(1-sm(1.5,2,st));
    /* الشعار يثبت آخر واحد. ثم يذوب، ونقطته الذهبية آخر نور: تطيح، وتعبر القرص، وتلف في الظل، ثم تحمر وتقف عند الأفق */
    const lg=brR.height>0?Math.min(brR.height,brR.width*.24,44):34,lx=q.HC[0]+(brR.width/2-lg/2)*up,t0=A.snap+.95,fr=T-t0;
    if(fr<0){dot._p=[lx+(41/64-.5)*lg*up,q.HC[1]+(22/64-.5)*lg*up];const dg=sm(A.snap+.1,A.snap+.8,T);dot.style.opacity=dg;dot.style.transform=`translate(${dot._p[0].toFixed(1)}px,${dot._p[1].toFixed(1)}px) scale(${mix(.7,1.15,dg).toFixed(3)})`}
    else{const D=A.dive+.12-t0,k=clamp(fr/D),r=q.s*BC,d0=dot._p||[lx,by],K=[[0,d0[0],d0[1],1.15],[.20*D,d0[0]+5,d0[1]+12,1.3],[.43*D,q.x+r*.70,q.y-r*.66,1.55],[.57*D,q.x+r*.46,q.y-r*.20,1.4],[.71*D,q.x+r*.02,q.y-r*.12,1.2],[.85*D,q.x-r*.26,q.y-r*.36,.95],[D,q.x-r*.05,q.y-r*.42,.55]],P=spl(K,k*D),Q=spl(K,Math.max(0,k*D-.03)),vx=(P[0]-Q[0])/.03,vy=(P[1]-Q[1])/.03,rd=sm(.72,.97,k),sp=Math.hypot(vx,vy);
     dot.style.opacity=1-sm(.90,1,k);dot.style.filter=rd>0?`hue-rotate(${(-30*rd).toFixed(1)}deg) saturate(${(1+rd).toFixed(2)})`:'none';dot.style.transform=`translate(${P[0].toFixed(1)}px,${P[1].toFixed(1)}px) scale(${P[2].toFixed(3)})`;
     const tl=dot.firstChild;tl.style.opacity=sm(.10,.24,k)*(1-sm(.80,.95,k));tl.style.transform=`rotate(${(Math.atan2(vy,vx)*57.3).toFixed(1)}deg) scaleX(${clamp(sp/210,.05,1.5).toFixed(3)})`}}}
  else if(T<A.dark&&tex){/* السكون */q.PW=0;q.PT=0}
  else if(T<A.dark){const bo=born||{x:mx,y:my},m=sm(A.fall-.3,A.fall+2.6,T);q.x=mix(bo.x,mx,m)+qx;q.y=mix(bo.y,my,m)+qy;
   if(!pc&&T>.05){pc=pieces(document.body,w,h,lite?52:92);const Bx=mix(bo.x,mx,.35),By=mix(bo.y,my,.35);
    /* آخر من يبقى: «أفق الذكاء» */
    const br=pc.list.find(p=>p.e.matches('.brand'));if(br){hero={P:[br],x:br.x,y:br.y,w:br.w};br.hero=1;for(let i=pc.list.length;i--;){const p=pc.list[i];if(p===br)continue;if(br.e.contains(p.e))p.hero=2;else if(p.e.contains(br.e)){p.hero=3;hero.up=p}}}
    plan(pc.list,Bx,By,A.fall,A.span,A.dur,.52);hole.parts&&hole.parts(dustOf(pc.list,NP*.78,h,A.hit,A.solo-.6,NP*.22))}
   const seed=sm(A.out-.12,A.out+.5,T),eat=sm(A.hit,A.solo-.6,T),dv=clamp((T-A.dive)/(A.dark-A.dive-.04));
   q.PT=sm(A.spark,A.out-.12,T)*(1-sm(A.out-.1,A.out+.06,T))*.62;
   q.s=u*(.0125*seed+.0125*sm(A.hit-.05,A.hit+.35,T)+.027*eat)*Math.pow(1.3,sm(A.solo-.3,A.dive,T))*Math.exp(Math.pow(dv,1.9)*4.7);
   const ig=sm(A.hit-.04,A.hit+.5,T);q.Q=ig*(1.35+1.5*Math.exp(-Math.max(0,T-A.hit)*2.4)+.55*eat*(1-sm(A.solo-.6,A.solo+.5,T))+1.6*Math.exp(-Math.pow((T-A.snap-.62)/.28,2)))*(1+2.2*sm(.3,.7,dv))*(1-sm(.86,1,dv));
   q.I=(mix(.10,.20,sm(A.fall,A.solo,T))+.012*Math.sin(T*.7))*Math.exp(-Math.pow(dv,1.5)*5.6);q.RO=.16+.10*sm(A.fall,A.dive,T)*Math.sin(T*.35);q.HT=dv*.9;
   q.G=seed*(1-sm(.5,1,dv));q.VR=mix(.7,3.4,eat);
   /* الضوء ينسحب من الصفحة قبل الضربة، ثم يبرد كل شيء */
   q.VL=Math.min(1,.16*sm(.2,A.out,T)+(lit?.62:.22)*eat*(1-sm(A.solo-2.4,A.solo-2,T))+sm(A.last-(lit?1.3:.5),lit?A.last+.3:A.snap-.7,T)*(lit?1:.985)*1);if(T>A.snap-.7)q.VL=1;
   q.K=sm(A.hit,A.solo-.4,T)*sm(.12,.9,q.VL)*(1-sm(.5,.95,dv));
   q.WA=T>A.hit?(T-A.hit)*1150:0;if(q.WA>1500)q.WA=0;q.E=q.s*BC*1.12;q.P=T<A.solo+.3?1:0;q.BS=.034+.03*dv;q.FL=.75*ig*(1-sm(.6,1,dv));q.CA=.010*sm(.35,1,dv)*(1-sm(.9,1,dv))+.006*Math.exp(-Math.max(0,T-A.hit)*4)*ig;
   if(pc)fall(pc.list,{t:T,x:q.x,y:q.y,s:q.s,E:q.E,wave:q.WA,wk:q.WA?17:0,sx:qx,sy:qy});
   if(hero&&pc){/* تقاوم، تنسحب شبرًا، ترجع نصفه، ثم تُخطف */
    if(lit&&T>A.last+.35&&!hero.wt){hero.wt=1;root.classList.add('gw-wh')}
    if(hero.up&&T>A.last+(lit?.35:-.6)&&!hero.cl){hero.cl=1;hero.up.e.style.background='none';hero.up.e.style.borderColor='transparent'}
    const g=sm(A.last-.9,A.last+.5,T),z=clamp((T-A.snap)/.72),st=T>A.last?(T-A.last):0,X=q.x-hero.x,Y=q.y-hero.y,D=Math.hypot(X,Y)||1,pull=.42*(1-Math.exp(-st*.85))+.045*Math.sin(st*5.2)*Math.min(1,st)*(1-z),tr=(T>A.last?1.6+st*1.3:0)*(1-z),jx=Math.sin(T*61)*tr*.6,jy=Math.cos(T*53)*tr*.5;
    const f=z>0?mix(pull,1,Math.pow(z,2.3)):pull,up=mix(1,Math.min(1.75,w*.62/hero.w),g),hx=clamp(hero.x,hero.w*up/2+14,w-hero.w*up/2-14),cx=hx+(q.x-hx)*f+jx,cy=hero.y+Y*f+jy+26*g*(1-z),va=Math.atan2(Y,X),q1=1-Math.pow(z,2.6),str=1+.10*Math.min(1,st*.5)+3.2*Math.pow(z,1.6),sa=up*str*Math.max(q1,.02),sb=up*Math.max(q1,.02)/Math.pow(str,.75),c=Math.cos(va),s=Math.sin(va),al=sa*c*c+sb*s*s,be=(sa-sb)*c*s,de=sa*s*s+sb*c*c;
    for(const p of hero.P){const ox=p.x-hero.x,oy=p.y-hero.y;p.e.style.transform=`translate(${(cx+al*ox+be*oy-p.x+qx).toFixed(2)}px,${(cy+be*ox+de*oy-p.y+qy).toFixed(2)}px) matrix(${al.toFixed(4)},${be.toFixed(4)},${be.toFixed(4)},${de.toFixed(4)},0,0)`+p.base;p.e.style.opacity=z>=1?0:1-sm(.8,1,z)}
    q.SR=g*(1-sm(.55,1,z))*(lit?sm(A.last+.4,A.last+1.1,T):1);q.sx=cx;q.sy=cy;q.sw=Math.max(90,hero.w*up*.62)}}
  else if(T<A.dawn){hush();dot.style.opacity=0;if(T>A.dark+.18)back();if(T>A.dark+.4)swap();q.PW=0;if(T<A.joke-.1){/* تسخين رسمة الشروق وقت السواد، عشان ما تعلّق أول ظهورها */q.D=low(w,h);q.D.a=.02;q.D.n=.01;q.D.o=1;q.D.k=0;q.D.g=0;q.D.sn=-24}
   if(ph<2&&T>A.joke-.05){if(!jokeOK){/* الصورة ما وصلت: لا مقلب، والجملة الأخيرة تكفي */off=A.dress-.1-T;ph=3;box.classList.add('gw-nj');jk.style.display='none';hole.noPage&&hole.noPage();B.S&&B.S.jump();return}ph=2;box.classList.add('gw-j');
    /* ذرّ ذهب مع الدخلة */
    const g=[];for(let i=0;i<(lite?90:240);i++){const a=R1()*6.283,v=30+150*Math.pow(R1(),2),b=.25+.9*Math.pow(R1(),3);g.push(mx+(R1()-.5)*w*.9,h-h*(.10+.5*R1()),A.joke+.35+R1()*2.6,1.4+2.2*R1(),1*b,.72*b,.32*b,R1(),Math.cos(a)*v*.25,-14-26*R1(),.6+.8*R1(),6)}hole.parts&&hole.parts(g)}
   if(ph===2){const z=T-A.joke,wd=w>h,sc0=wd?Math.max(w/1440,h/900):Math.max(w/430,h/932),ix=mx,iy=(wd?252:264)*sc0,rA=(wd?300:228)*sc0,R0=Math.hypot(w,h),im=jk.querySelector('.gj-im');
    jk.style.opacity=1;q.PW=1;q.P=1;q.M=1;q.x=ix;q.y=iy;q.BS=.09;
    if(tex&&!jsh&&z>5.1){jsh={};TX.shot(jk,w,h,Math.min(dpr,1.6),['full','art','base'],120,'.gj-gl{display:none!important}',c=>{const d=c.getContext('2d').getImageData(c.width*.5-20|0,iy/h*c.height*.55|0,40,40).data;let m=0;for(let i=0;i<d.length;i+=4)m=Math.max(m,d[i]);return m>70}).then(o=>{if(fin)return;const M=matter(o,{W:w,H:h,cx:ix,cy:iy,lite,root:jk,seed:91,life:.44,near:w>h?300:235,gl:.9,tm:(d,a)=>A.slurp+.02+.56*clamp(Math.pow(d,.8)+d*(.07*Math.sin(4*a+2)+.05*Math.sin(9*a)))});hole.page(o,M,w,h);jsh.ok=1}).catch(e=>{jsh.no=1;console.warn(e)})}
    if(T<A.plip+.3||!jc&&!(jsh&&jsh.ok)){/* كشاف ينفتح، والآلة تنزل وتلف وتستقر بثقل */
     const op=sm(0,1.0,z),ez=1-Math.pow(1-clamp(z/1.5),4),over=Math.exp(-z*2.6)*Math.sin(z*7)*.05,r1=mix(rA*.12,R0*1.15,Math.pow(op,2.2));css(im,'webkitMaskImage',css(im,'maskImage',0)||'');const M=`radial-gradient(circle at ${ix}px ${iy}px,#000 ${r1*.72}px,transparent ${r1}px)`;im.style.webkitMaskImage=im.style.maskImage=op<1?M:'none';
     im.style.transformOrigin=`${ix}px ${iy}px`;/* بعد التصوير تتنفس الآلة ببطء، وترجع لمكانها قبل ما يجي الثقب */
     const pz=A.plip-A.joke,hp=vote==null?Math.pow(Math.sin(Math.PI*clamp((z-5.5)/(pz-5.9))),2):0;if(vote==null)jk._h=hp;const hm=vote==null?hp:(jk._h||0)*(1-sm(-.30,-.06,T-A.plip));im.style.transform=`scale(${(mix(1.36,1.06,ez)+over+.022*hm).toFixed(4)}) rotate(${(mix(-16,0,ez)+over*60+1.6*hm).toFixed(2)}deg)`;im.style.filter=op<1?`brightness(${(.25+.75*op+.35*Math.sin(op*Math.PI)).toFixed(3)})`:'none';
     css('.gj-sh','opacity',sm(.7,1.3,z));const gl=z<4?(z-.7)/2.6:(z-5.8)/2.2;css('.gj-gl','transform',`translateX(${mix(75,-75,clamp(gl))}%)`);css('.gj-gl','opacity',gl>0&&gl<1?1:0);
     const E=(s,a,y)=>{const k=1-Math.pow(1-clamp((z-a)/.7),3),e=jk.querySelector(s);e.style.opacity=k;e.style.transform=k<1?`translateY(${(y*(1-k)).toFixed(1)}px)`:'none'};E('.gj-hd',1.25,-26);E('.gj-k',.95,18);E('.gj-n',1.55,20);const pp=jk.querySelector('.gj-tx>p');pp.style.opacity=clamp((z-1.7)/.6);E('.gj-q',1.8,24);E('.gj-nv',1.45,90);E('.gj-v',A.vote-A.joke,190);css('.gj-v','opacity',z>A.vote-A.joke?1:0);{const on=vote==null&&z>A.vote-A.joke+.45&&T<A.plip-.08?1:0;if(on!==von){von=on;vt.inert=!on;vt.classList.toggle('on',!!on);if(on)say.textContent='وش رأيك في شكلنا الجديد؟ تقدر تختار: رهيب، أو رجعوا القديم.'}if(on)vk.forEach((v,i)=>{const r=v.getBoundingClientRect();vt.children[i].style.cssText=`left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px`})}
     const k=clamp((z-1.05)/.95),e=jk.querySelector('.gj-h');e.style.opacity=sm(0,.3,k);e.style.backgroundPosition=`${mix(140,0,1-Math.pow(1-k,3)).toFixed(1)}% 0`;e.style.transform=`scale(${mix(1.25,1,1-Math.pow(1-k,4)).toFixed(4)})`}
    if(T>A.plip-.02&&jsh&&jsh.ok){const x=sm(A.jend-.16,A.jend+.2,T),e=sm(A.slurp-.1,A.slurp+.55,T),pop=sm(0,.18,T-A.plip)*(1+.5*Math.exp(-(T-A.plip)*7)*Math.sin((T-A.plip)*26)),mR=w>h?h*.62/BC:w/BC;q.PG=1;q.M=0;q.P=0;q.x=mix(ix,mx,e)+qx;q.y=mix(iy,my,e)+qy;q.s=mR*(.030*pop+.095*e)*(1-x)+.02;q.E=q.s*BC*1.25;q.TW=.5*e;q.PU=.12*e;q.Q=(1.1*sm(.05,.35,T-A.plip)+1.2*e)*(1-x);q.G=pop*(1-x);q.I=.2;q.VL=1;q.K=e*(1-x);q.DM=mix(.98,.55,sm(0,.6,T-A.plip))*(1-.62*e);q.LT=(.5*pop+.5*e)*(1-x);q.SA=.2*e;q.WM=.002+.998*e;q.LFT=.8;q.FL=.4*e;q.BS=.034;q.EX=1.15;jk.style.opacity=0}
    else if(T>A.plip-.02){if(!jc){jc=pieces(jk,w,h,60);plan(jc.list,ix,iy,A.slurp,.42,.52,.8);const as=jc.list.filter(p=>p.e.closest&&p.e.closest('.gj-as'));as.forEach(p=>{p.a=A.slurp+.55;p.d=.42})}
     const pop=sm(0,.16,T-A.plip)*(1+.55*Math.exp(-(T-A.plip)*7)*Math.sin((T-A.plip)*26)),e=sm(A.slurp-.12,A.slurp+.5,T),x=sm(A.jend-.12,A.jend+.28,T),k=clamp((T-A.slurp)/.72);
     q.x=mix(ix,mx,e)+qx;q.y=mix(iy,my,e)+qy;q.s=u*(.0085*pop+.040*e)*(1-x);q.Q=(1.0*sm(0,.3,T-A.plip)+1.6*e*(1-x))*(1-x);q.G=pop*(1-x);q.VR=.5+2.5*e;q.I=.17;q.E=q.s*BC*1.1;q.VL=sm(A.slurp+.1,A.slurp+.6,T);q.K=q.VL*(1-x);q.FL=.5*e;q.BS=.030;q.M=0;q.P=0;
     fall(jc.list,{t:T,x:q.x,y:q.y,s:q.s,E:q.E,wave:0,wk:0,sx:qx,sy:qy});css('.gj-sh','opacity',1-e);
     /* الآلة تميل كأنها فهمت، ثم تُشفط */
     const gulp=sm(A.plip+.25,A.slurp-.1,T);im.style.transformOrigin=`${ix}px ${iy}px`;const r1=mix(R0,rA*1.02,sm(A.slurp-.08,A.slurp+.22,T)),M=`radial-gradient(circle at ${ix}px ${iy}px,#000 ${r1}px,transparent ${r1*1.12}px)`;im.style.webkitMaskImage=im.style.maskImage=M;const sc=Math.pow(1-Math.pow(k,1.7),.9)*(1.06-.03*gulp);im.style.transform=`translate(${(q.x-ix).toFixed(1)}px,${(q.y-iy).toFixed(1)}px) rotate(${(-3*gulp+Math.sin(T*30)*.5*gulp*(1-k)-210*k*k).toFixed(2)}deg) scale(${Math.max(.001,sc).toFixed(4)})`;if(k>=1)im.style.opacity=0}
    if(T>A.jend+.3){ph=3;hole.noPage&&hole.noPage();jk.style.display='none';/* شرارة ذهب أخيرة، ثم يستعد أفق في الظلام */
     const g=[];for(let i=0;i<34;i++){const a=R1()*6.283,v=20+120*R1();g.push(mx,h-my,A.burp+R1()*.05,.5+.5*R1(),1.3,.9,.42,R1(),Math.cos(a)*v,Math.sin(a)*v,.8+.5*R1(),2)}hole.parts&&hole.parts(g)}}
   if(ph===3){q.PW=1;q.P=1;q.M=1;q.x=mx;q.y=my;q.BS=.10;if(T>A.line+.7&&!dc)rise0();if(T>A.line-.15){const k=sm(A.line-.15,A.line+.9,T);q.D=low(w,h);q.D.a=.02;q.D.n=k*mix(mix(.34,.62,sm(A.ask,A.ask+.8,T)),1,sm(A.dress-.1,A.dress+.9,T))*(.88+.12*Math.sin((T-A.line)*2.4));q.D.o=sm(A.line-.15,A.line+.4,T);q.D.k=k;q.D.g=0;q.D.sn=-24}}
   if(ph>=2)talk()}
  else{/* الشروق */
   swap();if(ph<5){ph=5;jk.style.display='none';if(!dc)rise0();if(hole.parts){const g=[];for(let i=0;i<(lite?40:80);i++){const q=PAL[(R1()*4)|0],b=.06+.5*Math.pow(R1(),3),x=(R1()+R1()+R1()-1.5)*.55*w+low(w,h).sx;g.push(x,h-low(w,h).y+(R1()-.3)*6,A.sun-.1+R1()*1.7,1.5+1.7*R1(),q[0]*b+.1,q[1]*b+.05,q[2]*b,R1(),(x-mx)*.10,40+190*Math.pow(R1(),1.6),.5+.9*R1(),7)}hole.parts(g)}}
   const z=T-A.dawn,S=A.sun-A.dawn,Pg=A.page-A.dawn,end=A.end-A.dawn,ti=A.title-A.dawn,L0=low(w,h);talk();
   /* دفعات: خط، ثم وهج، ثم الشمس، ثم الاسم. تثبت اللقطة، ثم ترتفع كلها إلى مكانها في أول شاشة */
   const k1=sm(0,1.0,z)*.42+sm(.9,S+.55,z)*.58,up=(x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2)(clamp((z-Pg)/1.25)),fit=arc.fit,out=fit?sm(Pg+1.15,Pg+1.75,z):sm(Pg,Pg+1.0,z),sn=mix(-24,21,1-Math.pow(1-clamp((z-S+.75)/1.1),3));
   const D=q.D={...L0,a:Math.max(.02,k1),n:1-sm(0,.8,z),o:1-out,k:1-.35*up,g:sm(S-.75,S-.2,z)*(1-sm(Pg+.02,Pg+.34,z)),sn:sn+34*up};if(fit){D.y=mix(L0.y,arc.y,up);D.r=mix(L0.r,arc.r,up);D.a*=1-.5*up;D.f=.95*sm(0,.55,clamp((z-Pg)/1.25));}
   bk.style.opacity=1-sm(Pg+(fit?.95:-.05),Pg+(fit?1.15:.3),z);if(z>Pg+(fit?.95:0))root.classList.remove('gw-on');q.PW=1;q.EX=1.15;q.BS=.05;q.FL=0;q.P=1;q.M=1;q.x=D.x;q.y=D.y;
   /* الاسم فوق الأفق والشمس وراه، ثم يصغر لمكانه */
   if(z>ti-.5&&!tt._r){tt._r=1;const n=document.createElement('b'),e=document.querySelector('.hero h1');n.textContent=e?e.textContent.trim():'أفق الذكاء';tt.append(n);tt._w=n.offsetWidth||1;tt._h=n.offsetHeight;const f=fit&&e&&(()=>{const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect()})();tt._f=f&&f.width>20?[f.left+f.width/2,f.top+f.height/2,f.width]:null}
   if(tt.firstChild){const k=1-Math.pow(1-clamp((z-ti)/.8),3),n=tt.firstChild,s0=Math.min(1,(w-40)/tt._w),f=tt._f,cx=f?mix(w/2,f[0],up):w/2,cy=f?mix(L0.y-128*zf(w),f[1],up):L0.y-128*zf(w),sc=f?mix(s0,f[2]/tt._w,up):s0;tt.style.opacity=sm(0,.6,k)*(1-(fit?sm(Pg+1.55,Pg+2.0,z):sm(Pg,Pg+.6,z)));n.style.transform=`translate(${(cx-tt._w/2).toFixed(1)}px,${(cy-tt._h/2+18*(1-k)).toFixed(1)}px) scale(${sc.toFixed(4)})`}
   /* الشمس ترجع نقطة في شعار الشريط */
   {const b2=document.querySelector('header .brand svg,header .brand img'),g=clamp((z-Pg)/1.3);if(b2&&g>0&&!quick){const B=b2.getBoundingClientRect(),e=g*g*(3-2*g),yS=D.y+Math.pow(D.sx-D.x,2)/(2*D.r)-D.sn*zf(w);dot.style.filter='none';dot.style.opacity=sm(0,.10,g)*(1-sm(.93,1,g));dot.style.transform=`translate(${mix(D.sx,B.left+B.width*41/64,e).toFixed(1)}px,${mix(yS,B.top+B.height*22/64,e).toFixed(1)}px) scale(${mix(3.7,.8,sm(0,.8,g)).toFixed(3)})`}else dot.style.opacity=0;dot.firstChild.style.opacity=0}
   rise(z-Pg-(fit?.95:.2));if(z>Pg+2.4)free();if(z>=end){finish();return}}
  if(T<A.dark)talk();{const hd=ph>=1&&T<A.page+(arc.fit?.7:-.1);if(hd!==hdd){hdd=hd;root.classList.toggle('gw-hd',hd)}}hole.draw(q,w,h,dt)};
 /* بعد البلع يرجع كل شيء: محتوى أفق يصعد من خط أفقه، الأقرب للقوس أولًا */
 const zf=w=>clamp(w/390,1,1.9),low=(w,h)=>({x:w/2,y:h*.557,r:Math.max(1100,w*1.9),sx:w/2+Math.min(w*.14,180)});
 const nk=nick();let ans=null,asked=0;
 const talk=()=>{let v=null;for(const x of SAY(nk,ans))if(T>x[0]-.05&&T<x[1]+.45)v=x;if(quick)v=quick>1&&T<A.dawn+.6?[A.dawn-1.75,A.dawn+.1,'لا تخاف، نمزح معك']:null;const K=T>A.ask+.45&&T<A.rep-.15&&ans==null&&!quick;rp.classList.toggle('on',K);rp.inert=!K;if(K&&!asked){asked=1;say.textContent='لا تخاف، نمزح معك. تقدر ترد: خوّفتوني، أو كنت عارف.'}
  if(!v){ln.style.opacity=0;return}if(ln._v!==v[2]){ln._v=v[2];ln.firstChild.textContent=v[2];ln.className='gw-ln '+(v[3]||'')}const a=sm(v[0],v[0]+.32,T),z=1-sm(v[1],v[1]+.38,T);ln.style.opacity=a*z;ln.style.transform=`translateY(${(10*(1-a)-7*(1-z)).toFixed(1)}px)`;if(T>=A.rep-.12&&T<A.dress-.2&&ans==null&&!quick&&window.GW.at==null){off+=A.dress-.05-T;B.S&&B.S.jump()}};
 let arc={x:W()/2,y:H()*.4,r:Math.max(1100,W()*1.9)};
 const rise0=()=>{root.classList.remove('gw-hd');hdd=false;const w=W(),h=H(),a=o.arc&&o.arc();if(a&&a.y>60&&a.y<h-60){arc=a;arc.fit=1}else arc={x:w/2,y:h*.42,r:Math.max(1100,w*1.9)};
  dc=pieces(document.body,w,h,lite?40:70,1);dc.list.forEach(p=>{p.t0=p.e.style.transform;p.o0=p.e.style.opacity;const top=p.e.closest('header.top'),dock=p.e.closest('.dock,.fab,.fw');p.kind=top?1:dock?2:0;p.del=top?.2:dock?.95:p.e.closest('h1')?0:.12+Math.min(1,Math.abs(p.y-arc.y)/h)*.95;if(p.end&&p.end.length)p.del=Math.max(.1,Math.min(...p.end.map(k=>k.del))-.12)});rise(-1)};
 const rise=z=>{for(const p of dc?dc.list:[]){if(p.fin)continue;const k=clamp((z-p.del)/1.05),e=1-Math.pow(1-k,3.4);if(k>=1){p.fin=1;p.e.style.transform=p.t0||'';p.e.style.opacity=p.o0||'';continue}const y=p.e.matches('.hero h1')?0:p.kind===1?-30:p.kind===2?70:p.y>arc.y?Math.min(90,26+(p.y-arc.y)*.14):22;p.e.style.transform=`translate(0,${(y*(1-e)).toFixed(2)}px) scale(${(p.e.matches('.hero h1')?1:mix(.965,1,e)).toFixed(4)})`+p.base;p.e.style.opacity=(p.op*sm(0,.75,k)).toFixed(3)}};
 window.GW.seek=t=>{T=t;last=0};window.GW.t=()=>T;window.GW.ans=i=>ans=i;window.GW.vote=i=>vt.children[i].click();window.GW.rdy=()=>[stage,!!(jsh&&jsh.ok)];window.GW.q=()=>hole.q&&hole.q();raf=raf0(frame)}
