/* ---- التشغيل ---- لحظة الصفر لمن الرئيسية مفتوحة عنده، ومرة واحدة لمن وصل بعدها. العلامة تُحفظ قبل أن يبدأ المشهد، فمن حدّث الصفحة في نصفه يفتح أفق الجديد مباشرة.
   الوقت من ساعة الخادم (WAS.sync)، فمن ساعة جهازه مقدّمة أو مؤخّرة يشوفها في وقتها. كود المشهد في ملف مستقل، يُطلب قبل الصفر بدقايق أو عند الحاجة */
(()=>{const SC=@SC@,E=KF_CD,KEY='ufuq-gw',root=document.documentElement,still=matchMedia('(prefers-reduced-motion:reduce)').matches;if(!window.UP||!UP.ok)return;
const get=()=>{try{return localStorage.getItem(KEY)}catch(e){return null}},mark=()=>{try{localStorage.setItem(KEY,'1')}catch(e){}},home=()=>/^#?(home)?$/.test(location.hash),isUp=()=>root.classList.contains('up'),wait=t=>new Promise(r=>setTimeout(r,t));
let went=0,due=0,B=null;
/* سجل التحديثات ورقم الإصدار: الجديد لا يُذكر قبل لحظته */
const vs=document.querySelector('.foot .ver'),vt=vs&&vs.textContent,top=CHANGELOG.filter(r=>+r.v>=4);const news=on=>{const i=CHANGELOG.indexOf(top[0]);if(on&&i<0)CHANGELOG.unshift(...top);if(!on&&i===0)CHANGELOG.splice(0,top.length);if(vs){const p=CHANGELOG[0],f=(p.fixes||[])[0]||p,d=new Date(f.date+'T12:00:00');vs.textContent=on?vt:'الإصدار '+f.v+' · آخر تحديث '+d.getDate()+' '+'يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split(' ')[d.getMonth()]+' '+d.getFullYear()}};
const set=v=>{upSet(v);news(v)};
/* ملف المشهد وصور الشكل المزحة */
const load=()=>B||(B=new Promise((y,n)=>{const l=document.createElement('style');fetch(GW_CSS).then(r=>r.ok?r.text():Promise.reject(r.status)).then(t=>{l.textContent=t;document.head.append(l);const j=document.createElement('script');j.src=GW_JS;j.onload=()=>{const i=new Image();i.src='up/as-'+(innerWidth>innerHeight?'w':'p')+'.webp';window.GW?y():n()};j.onerror=n;document.head.append(j)}).catch(n)}).catch(e=>{B=null;throw e}));
const ready=t=>!SC?Promise.resolve(0):Promise.race([load().then(()=>1),wait(t).then(()=>0)]).catch(()=>0);
/* الثقب يولد من رمل ساعة العدّ نفسه: وسط الكومة تحت */
const sand=()=>{const b=document.querySelector('.kf-cd'),c=b&&b.querySelector('canvas');if(!c)return null;const r=c.getBoundingClientRect();let x=.5,y=.5;try{const S=b.S,g=KF_ORB.g(S);x=g.X/S.w;y=(g.Y+.70*g.u)/S.h}catch(e){}return{x:r.left+x*r.width,y:r.top+y*r.height}};
const swap=()=>{set(1);typeof kfTick==='function'&&kfTick();if(home())scrollTo({top:0,behavior:'instant'});WAS.fill()},hzEl=()=>document.querySelector('.hero .up-hz');
WAS.on=()=>SC&&isUp();
const play=async again=>{const done=()=>setTimeout(WAS.land,250),plain=()=>{swap();done()};if(!SC||still&&!again)return plain();if(!window.GW&&!await ready(9e3))return plain();const a=document.activeElement;a&&a!==document.body&&a.blur&&a.blur();
  try{GW.play({base:'up/',at:sand,dark:swap,arc(){const e=hzEl();return e&&{x:innerWidth/2,y:e.getBoundingClientRect().top+15,r:Math.max(1100,innerWidth*1.9)}},done})}catch(e){console.warn(e);plain()}};
const shown=f=>{if(!document.hidden)return f();const g=()=>{if(!document.hidden){document.removeEventListener('visibilitychange',g);setTimeout(f,300)}};document.addEventListener('visibilitychange',g)};
/* يبدأ إذا كانت الرئيسية قدّام الزائر. من هو في لعبة أو معلومة لا نقاطعه: يشوفها أول ما يرجع للرئيسية */
const go=()=>{if(went||isUp())return;due=1;if(!home())return;went=1;shown(()=>{if(get()){swap();WAS.land();return}mark();play()})};
addEventListener('hashchange',()=>{if(due&&!went&&home())setTimeout(go,700)});
/* لحظة الصفر والصفحة مفتوحة */
let hit=0;const zero=()=>{if(hit)return;hit=1;document.querySelectorAll('.kf-cd .kf-dig b').forEach((b,i)=>b.textContent=i?'00':'0');WAS.here(E);if(home())go();else{due=1;typeof kfTick==='function'&&kfTick()}};
/* fest.js ينادينا أول ما يوصل عدّه للصفر، وساعة الجهاز قد تكون مقدّمة: نصبر للصفر الصحيح */
window.gwGo=()=>{const L=E-WAS.now();L>1500?setTimeout(gwGo,Math.min(L,6e4)):zero()};
WAS.replay=async()=>{if(document.querySelector('.gw'))return;if(!await ready(9e3))return;const f=()=>{set(0);scrollTo({top:0,behavior:'instant'});requestAnimationFrame(()=>requestAnimationFrame(()=>play(1)))};if(home())f();else{location.hash='home';setTimeout(f,600)}};
/* من عنده الموقع مفتوح في صفحتين: تكفي مرة */
addEventListener('storage',e=>{if(e.key===KEY&&e.newValue&&!isUp()&&!document.querySelector('.gw')&&document.hidden){went=1;swap()}});
if(get()||Date.now()>=E+864e5){mark();WAS.fill();return}
if(!isUp())news(0);
(async()=>{await WAS.sync();if(WAS.now()>=E){/* وصل بعد الصفر */if(still||!home()){mark();isUp()?WAS.fill():swap();return}await ready(9e3);await wait(500);go();return}
 if(isUp())set(0);
 /* قبل الصفر: نفس الساعة لو تغيّرت، ثم الملف في آخر عشر دقايق، ثم آخر ثواني العدّ */
 let pre=0,syn=0;const tick=()=>{if(went||hit)return;const L=E-WAS.now();if(L<=0){zero();return}if(L<6e5&&!syn){syn=1;WAS.sync();SC&&setTimeout(()=>load().catch(()=>setTimeout(()=>load().catch(()=>{}),2e4)),Math.random()*Math.max(0,Math.min(24e4,L-9e4)))}
  if(!still&&!pre&&L<5300&&home()&&window.GW){pre=1;GW.warm();GW.pre({left:()=>E-WAS.now(),at:sand})}setTimeout(tick,L>65e4?Math.min(L-6e5,6e5):L>8e3?1e3:200)};tick()})();
/* الجهاز كان نايمًا وصحا بعد الصفر */
document.addEventListener('visibilitychange',async()=>{if(document.hidden||went||hit||isUp())return;await WAS.sync();if(WAS.now()>=E)zero()});
WAS.fill()})();
