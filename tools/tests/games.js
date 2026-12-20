/* 3.10 «مقلاع الجاذبية»، و3.11 نماذج الألعاب الأربع الجديدة (تحت).
   «مقلاع الجاذبية»: يتأكد أن لكل مرحلة حلًّا (رمية واحدة على الأقل تصل البوابة)، وأن مرحلة «مساعدة الجاذبية» لا تُحل بلا المشتري،
   يعني أن الوصول يحتاج فعلًا السرعة التي يعطيها المشتري المتحرك. يشتغل بلا متصفح: node games.js (من داخل tools/tests)
   الفيزياء من tools/patches/patch182_sling.js، وهي نفسها المزروعة في الصفحة. إن غيّرت المراحل في الصفحة فغيّرها هناك وشغّل هذا. */
const path=require('path');
const {SL_LV,slSim,SL_VMAX}=require(path.join(__dirname,'..','patches','patch182_sling.js'));
const fs=require('fs');const page=fs.readFileSync(path.join(__dirname,'..','src','ai-horizon.html'),'utf8');
let fail=0;
const src=fs.readFileSync(path.join(__dirname,'..','patches','patch182_sling.js'),'utf8');
const lv=src.slice(src.indexOf('const SL_LV='),src.indexOf('function slPos'));
if(!page.includes(lv.trim())){console.log('FAIL المراحل في الصفحة غير المراحل في patch182_sling.js');fail++;}
function solve(L){let wins=0,loops=0;const vm=L.vmax||SL_VMAX,phases=L.b.some(o=>o.mv)?[0,.5,1,1.5,2,2.5,3,3.5]:[0];
  for(const t0 of phases)for(let a=-176;a<=-4;a+=2)for(let sp=30;sp<=vm;sp+=10){const r=a*Math.PI/180,o=slSim(L,sp*Math.cos(r),sp*Math.sin(r),t0);if(o.res==='win')wins++;if(o.loops)loops++;}
  return {wins,loops};}
let loops=0;
SL_LV.forEach((L,i)=>{const r=solve(L);loops+=r.loops;console.log((r.wins?'ok  ':'FAIL')+' المرحلة '+(i+1)+' «'+L.n+'»: '+r.wins+' رمية تصل');if(!r.wins)fail++;});
{const L=SL_LV.find(l=>l.sun),r=solve({...L,b:[]});console.log((r.wins?'FAIL':'ok  ')+' «'+L.n+'» بلا المشتري: '+r.wins+' رمية تصل (المطلوب صفر)');if(r.wins)fail++;}
console.log((loops?'ok  ':'FAIL')+' السر «دورة كاملة» ممكن: '+loops+' رمية تلف حول جرم');if(!loops)fail++;

/* ===== 3.11 «الصالة الكبرى»: نماذج الألعاب الأربع الجديدة (patch185_models.js، وهي نفسها في الصفحة) ===== */
const M=require(path.join(__dirname,'..','patches','patch185_models.js'));
{const ms=fs.readFileSync(path.join(__dirname,'..','patches','patch185_models.js'),'utf8'),body=ms.slice(0,ms.indexOf('if(typeof module!=="undefined")')).trim();
 if(!page.includes(body)){console.log('FAIL نماذج الألعاب في الصفحة غير ما في patch185_models.js');fail++;}else console.log('ok   نماذج الألعاب في الصفحة مطابقة');}
/* رمية الكواكب: لكل مرحلة رمية بثلاث نجوم، والجاذبية من K345، والرمية على القمر أبعد من الأرض نحو 6 مرات */
const K345=page.slice(page.indexOf('["K345"'),page.indexOf('\n',page.indexOf('["K345"')));
M.TH_LV.forEach((L,i)=>{let n3=0;for(let a=3;a<=87;a+=.5)for(let p=.05;p<=1.0001;p+=.01){const r=M.thSim(L,p*M.TH_V,a*Math.PI/180);if(r.res!=='land')continue;for(const t0 of L.mv?[0,5,10,20]:[0])if(M.thStars(L,r.x,t0+r.t)===3)n3++;}
  console.log((n3?'ok   ':'FAIL ')+'رمية الكواكب '+(i+1)+' «'+L.n+'»: '+n3+' رمية بثلاث نجوم');if(!n3)fail++;});
for(const [k,[n,g]] of Object.entries(M.TH_WORLD)){const ok=K345.includes(String(g).replace(/\.0$/,''))||(k==='earth'&&K345.includes('9.8'));if(!ok){console.log('FAIL جاذبية '+n+' ليست في K345');fail++;}}
{const e=M.thSim({w:'earth'},15,Math.PI/4).x,m=M.thSim({w:'moon'},15,Math.PI/4).x,r=m/e;console.log((r>5.4&&r<6.4?'ok   ':'FAIL ')+'الرمية على القمر أبعد '+r.toFixed(2)+' مرة');if(!(r>5.4&&r<6.4))fail++;}
{const L=M.TH_LV.find(l=>l.wall&&l.w==='earth'),low=M.thSim(L,15,10*Math.PI/180);console.log((low.res==='wall'?'ok   ':'FAIL ')+'الرمية المنخفضة تصطدم بالجدار في «'+L.n+'»');if(low.res!=='wall')fail++;}
/* ارسم الكوكبة: كل نجم في خط، وكل خط بين نجمين مختلفين، والإسقاط يحفظ المسافات الزاوية تقريبًا */
M.SK_CONS.forEach(C=>{const used=new Set();C.e.forEach(([a,b])=>{used.add(a);used.add(b);});const ok=used.size===C.s.length&&C.e.every(([a,b])=>a!==b&&a<C.s.length&&b<C.s.length);
  const P=M.skProject(C),R=Math.PI/180,sep=(s1,s2)=>Math.acos(Math.sin(s1[2]*R)*Math.sin(s2[2]*R)+Math.cos(s1[2]*R)*Math.cos(s2[2]*R)*Math.cos((s1[1]-s2[1])*R));
  let worst=0;C.e.forEach(([a,b])=>{const d=Math.hypot(P[a][0]-P[b][0],P[a][1]-P[b][1]),t=Math.tan(sep(C.s[a],C.s[b]));worst=Math.max(worst,Math.abs(d/t-1));});
  /* الشرق على اليسار: نجم مطلعه أكبر يكون أيسر */
  const [i,j]=[0,1].map(k=>k),east=(C.s[i][1]-C.s[j][1]+540)%360-180>0?P[i][0]<P[j][0]:P[i][0]>P[j][0];
  const good=ok&&worst<.25&&east;console.log((good?'ok   ':'FAIL ')+'كوكبة '+C.n+': '+C.s.length+' نجوم و'+C.e.length+' خطوط، أكبر انحراف للإسقاط '+(worst*100).toFixed(1)+'%');if(!good)fail++;});
/* عجلة الفصول: الأرقام المعروفة، ولكل مهمة أيام تحققها */
{const mx=Math.max(...[...Array(365)].map((_,d)=>M.snDay(24.71,M.snDecl(M.snLambda(d+1))))),mn=Math.min(...[...Array(365)].map((_,d)=>M.snDay(24.71,M.snDecl(M.snLambda(d+1)))));
 const ok=mx>13.5&&mx<13.85&&mn>10.4&&mn<10.7;console.log((ok?'ok   ':'FAIL ')+'نهار الرياض بين '+M.snHM(mn)+' و'+M.snHM(mx));if(!ok)fail++;}
{let pd=1;for(let d=1;d<=365;d++)if(M.snDist(d)<M.snDist(pd))pd=d;const ok=pd>=1&&pd<=6;console.log((ok?'ok   ':'FAIL ')+'أقرب نقطة من الشمس: '+M.snDate(pd)+' (K9: أوائل يناير)');if(!ok)fail++;}
M.SN_MS.forEach((m,i)=>{let n=0;for(let d=1;d<=365;d++)if(m.test(d,M.SN_EPS))n++;const ok=n>0&&n<200;console.log((ok?'ok   ':'FAIL ')+'مهمة الفصول '+(i+1)+' «'+m.n+'»: '+n+' يومًا');if(!ok)fail++;});
{const ok=[1,100,200,300].every(d=>Math.abs(M.snDay(24.71,M.snDecl(M.snLambda(d),0))-12.1)<.1);console.log((ok?'ok   ':'FAIL ')+'بلا ميل: النهار نحو 12 ساعة طوال السنة');if(!ok)fail++;}
/* حارس الأرض: الدفعة المبكرة تحرف الكويكب والمتأخرة لا تكفي، والكويكبات الآمنة لا تمر بالأرض */
{let s=7;const rnd=()=>((s=s*16807%2147483647)/2147483647);let early=0,late=0,N=0,safe=0;
 for(let i=0;i<300;i++){const a=M.gdMake(rnd,true,70,90,false);if(!a)continue;N++;const m=M.gdMiss(a);const b=Object.assign({},a);M.gdNudge(b);if(!M.gdHits(b))early++;
   const c=Object.assign({},a);c.x+=c.vx*(m.t-1.4);c.y+=c.vy*(m.t-1.4);M.gdNudge(c);if(!M.gdHits(c))late++;
   const z=M.gdMake(rnd,false,70,90,false);if(z&&!M.gdHits(z))safe++;}
 const ok=early/N>.9&&late/N<.35&&safe>=N*.98;console.log((ok?'ok   ':'FAIL ')+'حارس الأرض: الدفعة المبكرة تنجح '+Math.round(early/N*100)+'%، والمتأخرة '+Math.round(late/N*100)+'%، والآمنة آمنة '+safe+'/'+N);if(!ok)fail++;}
{let s=3;const rnd=()=>((s=s*16807%2147483647)/2147483647);const a=M.gdMake(rnd,true,60,60,true);let n=0;while(M.gdHits(a)&&n<5){M.gdNudge(a);n++;}const ok=n>=2;console.log((ok?'ok   ':'FAIL ')+'الكويكب الضخم يحتاج '+n+' دفعات');if(!ok)fail++;}
console.log(fail?'GAMES FAIL '+fail:'GAMES OK');process.exit(fail?1:0);
