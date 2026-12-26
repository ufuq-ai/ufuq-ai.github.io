/* ---- بعد اللحظة ---- «شوف وش صار» يعيد المشهد لمن فاته، وختم «كنت هنا يوم انبلع أفق» لمن كانت الصفحة مفتوحة عنده لحظة الصفر.
   الختم يحتاج ساعة الخادم لا ساعة الجوال: من ساعته غلط يأخذه إن كان حاضرًا فعلًا، ومن قدّم ساعته لا يأخذه. ويُحفظ في الجهاز وحده */
(()=>{'use strict';const WK='ufuq-was',root=document.documentElement,RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let C=null,rp=0,forced='';
 const get=()=>{if(forced==='miss')return 0;try{const v=JSON.parse(localStorage.getItem(WK)||'null');return v&&+v.t||0}catch(e){return 0}};
 /* فرق ساعة الجهاز عن ساعة الخادم. null: ما قدرنا نعرف */
 const sync=async()=>{if(!/^http/.test(location.protocol))return null;try{const a=Date.now(),r=await fetch(location.pathname+'?t='+a,{method:'HEAD',cache:'no-store'}),z=Date.now(),d=r.ok&&Date.parse(r.headers.get('date'));if(!d||z-a>8000)return null;return d+500-(a+z)/2}catch(e){return null}};
 /* الوقت الصحيح، أو وقت الجهاز إن ما وصلنا لغيره. فرق أقل من 3 ثوانٍ لا يُحسب */
 let off=null;const now=()=>Date.now()+(off!=null&&Math.abs(off)>3000?off:0);
 const W=window.WAS={sync:async()=>off=await sync(),now,get,
  /* تُنادى مرة لحظة البداية: الصفحة انفتحت قبل الصفر، والآن خلال عشر دقايق منه */
  async here(end){const p0=performance.now();for(const w of[0,6e3,2e4,6e4]){await new Promise(r=>setTimeout(r,w));const f=await sync();if(f==null)continue;const t=Date.now()+f-(performance.now()-p0);if(t>end-5e3&&t<end+6e5&&t-p0<end){W.give(end)}return}},
  give(t){if(get())return;try{localStorage.setItem(WK,JSON.stringify({v:1,t}))}catch(e){}fresh=1;fill()},
  force(v){forced=v;fill()},replay:null};
 let fresh=0;
 /* الختم مرسوم بالكود بأي مقاس: ثقب فوق خط الأفق */
 const seal=(c,x,y,r)=>{const T=(s,yy,z,w=700)=>{c.font=`${w} ${(z*r).toFixed(1)}px Cairo,sans-serif`;c.fillText(s,0,yy*r)};c.save();c.translate(x,y);c.rotate(-.13);c.textAlign='center';c.textBaseline='middle';c.direction='rtl';
  const R=(q,w,col)=>{c.beginPath();c.arc(0,0,q*r,0,7);c.lineWidth=w*r;c.strokeStyle=col;c.stroke()};c.beginPath();c.arc(0,0,r*.97,0,7);c.fillStyle='rgba(22,10,58,.88)';c.fill();
  c.save();c.beginPath();c.arc(0,0,r*.80,0,7);c.clip();let g=c.createLinearGradient(0,-.1*r,0,.9*r);g.addColorStop(0,'rgba(124,70,255,.55)');g.addColorStop(1,'rgba(60,24,140,.15)');c.fillStyle=g;c.beginPath();c.arc(0,r*2.34,r*2.4,0,7);c.fill();c.lineWidth=r*.022;c.strokeStyle='#efe6ff';c.stroke();
  /* الثقب: ظل، وحلقة، وقرص يقطعه */
  c.translate(0,-r*.40);g=c.createRadialGradient(0,0,r*.14,0,0,r*.42);g.addColorStop(0,'rgba(255,190,100,.55)');g.addColorStop(1,'rgba(255,170,80,0)');c.fillStyle=g;c.fillRect(-r,-r,2*r,2*r);const el=(q,k,a,b,w,col)=>{c.save();c.rotate(-.12);c.scale(1,k);c.beginPath();c.arc(0,0,r*q,a,b);c.restore();c.lineWidth=r*w;c.strokeStyle=col;c.stroke()};c.beginPath();c.arc(0,0,r*.215,0,7);c.lineWidth=r*.075;c.strokeStyle='#e8924a';c.stroke();c.beginPath();c.arc(0,0,r*.205,0,7);c.lineWidth=r*.022;c.strokeStyle='#ffe9c2';c.stroke();c.fillStyle='#04020a';c.beginPath();c.arc(0,0,r*.178,0,7);c.fill();
  g=c.createLinearGradient(-r*.5,0,r*.5,0);g.addColorStop(0,'rgba(255,190,110,0)');g.addColorStop(.25,'#ffc274');g.addColorStop(.7,'#fff0d2');g.addColorStop(1,'rgba(255,200,130,0)');el(.50,.13,0,Math.PI,.045,g);c.restore();
  R(.955,.030,'#ffd796');R(.865,.012,'rgba(255,215,150,.75)');for(let i=0;i<48;i++){const a=i*Math.PI/24;c.fillStyle='rgba(255,215,150,.85)';c.beginPath();c.arc(Math.cos(a)*r*.91,Math.sin(a)*r*.91,r*.011,0,7);c.fill()}
  c.fillStyle='#fff';T('كنت هنا',.215,.33);c.fillStyle='#ffe0ae';T('يوم انبلع أفق',.505,.185);c.restore()};
 const cv=(px,f)=>{const d=Math.min(3,devicePixelRatio||1),c=document.createElement('canvas');c.width=c.height=Math.round(px*d);c.style.width=c.style.height=px+'px';const go=()=>{const x=c.getContext('2d');x.setTransform(d,0,0,d,0,0);x.clearRect(0,0,px,px);seal(x,px/2,px/2,px/2-1)};go();document.fonts&&document.fonts.load&&document.fonts.load('700 20px Cairo','كنت').then(go).catch(()=>{});return c};
 const btn=(c,t,f)=>{const b=document.createElement('button');b.type='button';b.className=c;if(t)b.textContent=t;b.onclick=f;return b};
 const again=()=>{const d=document.querySelector('.was-d');d&&d.close();W.replay&&W.replay()};
 /* صورة الختم: تُصنع في الجهاز، ويشاركها هو إن أراد */
 const save=async m=>{const c=document.createElement('canvas');c.width=1080;c.height=1350;const x=c.getContext('2d');let g=x.createLinearGradient(0,0,0,1350);g.addColorStop(0,'#0b0726');g.addColorStop(.62,'#2a1470');g.addColorStop(.80,'#7a44ee');x.fillStyle=g;x.fillRect(0,0,1080,1350);let s=7;const R=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<130;i++){x.fillStyle=`rgba(255,255,255,${(.15+.6*R()).toFixed(2)})`;x.beginPath();x.arc(R()*1080,R()*980,.8+1.7*R(),0,7);x.fill()}
  x.beginPath();x.arc(540,3140,2070,0,7);g=x.createLinearGradient(0,1070,0,1350);g.addColorStop(0,'#2a1466');g.addColorStop(1,'#0c0728');x.fillStyle=g;x.fill();x.lineWidth=5;x.strokeStyle='#f3ecff';x.shadowColor='#b48cff';x.shadowBlur=40;x.stroke();x.shadowBlur=0;
  try{await document.fonts.load('700 60px Cairo','كنت')}catch(e){}seal(x,540,520,360);x.textAlign='center';x.direction='rtl';x.fillStyle='#fff';x.font='700 62px Cairo,sans-serif';x.fillText('السبت 26 ديسمبر 2026',540,1190);x.fillStyle='#d9ccff';x.font='600 40px Cairo,sans-serif';x.fillText('11:00 مساءً · أفق الذكاء',540,1262);
  const b=await new Promise(r=>c.toBlob(r,'image/jpeg',.92));if(!b){m.textContent='لم تُحفظ هنا. التقط صورة للشاشة.';return}const f=new File([b],'ufuq-stamp.jpg',{type:'image/jpeg'});if(navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f]})}catch(e){}return}const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='ufuq-stamp.jpg';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4e3);m.textContent='انحفظت الصورة'};
 const open=()=>{const d=document.createElement('dialog');d.className='was-d';d.setAttribute('aria-label','كنت هنا يوم انبلع أفق');const p=document.createElement('p'),m=document.createElement('p'),u=document.createElement('div');p.textContent='كنت هنا لحظة الصفر، السبت 26 ديسمبر 2026. الختم محفوظ في جهازك وحدك.';m.setAttribute('role','status');u.append(btn('was-p','احفظه صورة',()=>save(m)),btn('was-q','شوف وش صار',again));const x=btn('was-x','×',()=>d.close());x.setAttribute('aria-label','إغلاق');d.append(x,cv(Math.min(250,innerWidth*.62)),p,u,m);d.onclick=e=>{if(e.target===d)d.close()};d.onclose=()=>d.remove();document.body.append(d);d.showModal()};
 function fill(){const bd=document.querySelector('.hero .hero-badge');if(!bd)return;const st=get()?1:0,o=document.querySelector('.was');if(o){if(+o.dataset.s===st&&o.closest('.hero'))return;o.remove()}if(!W.on||!W.on())return;
  if(st){const b=btn('was was-s','',open);b.dataset.s=1;b.setAttribute('aria-label','ختمك: كنت هنا يوم انبلع أفق');b.append(cv(80));if(fresh&&!RM)b.classList.add('was-f');bd.closest('.hero').append(b)}
  else{const b=btn('was was-b','شوف وش صار',again);b.dataset.s=0;bd.closest('.hero').append(b);
   /* خط كبير على جوال: إن وصل الزر إلى الشارة انتقلت الشارة إلى أول السطر، فلا يغطي أحدهما الآخر */
   const fit=()=>{bd.style.marginInline='';if(b.isConnected&&b.offsetWidth&&b.getBoundingClientRect().right+6>bd.getBoundingClientRect().left)bd.style.marginInline='0 auto';b.style.top=bd.offsetTop+'px'};fit();
   if(window.ResizeObserver){const ro=new ResizeObserver(()=>{if(!b.isConnected||!bd.isConnected){ro.disconnect();bd.style.marginInline='';return}fit()});ro.observe(bd);ro.observe(b);ro.observe(bd.parentElement)}}}
 W.fill=fill;W.land=()=>{const b=document.querySelector('.was-s');if(b&&fresh&&!RM){b.classList.remove('was-f');void b.offsetWidth;b.classList.add('was-l');fresh=0}else if(b)b.classList.remove('was-f')};
 const v=document.querySelector('#view')||document.body;new MutationObserver(()=>fill()).observe(v,{childList:true,subtree:false});fill()})();
