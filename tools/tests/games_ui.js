/* 3.10 «صالة ألعاب أفق» و3.11 «الصالة الكبرى» في المتصفح: الصالة والألعاب الثلاث و«تحدي اليوم» بعرض جوال، بلا أخطاء JS، ويصوّرها في shots/ (لا تُرفع).
   التشغيل من داخل tools/tests بعد نسخ index.html إلى site.html:  node games_ui.js   (و --webkit لمحرك سفاري أيضًا) */
const pw=require('playwright');const path=require('path'),fs=require('fs');
const file='file://'+path.resolve(process.argv.slice(2).find(a=>!a.startsWith('-'))||'site.html');
const shots=path.join(__dirname,'shots');fs.mkdirSync(shots,{recursive:true});
const engines=['chromium'].concat(process.argv.includes('--webkit')?['webkit']:[]);
(async()=>{let fail=0;const log=[];
for(const en of engines){const b=await pw[en].launch();
 for(const scheme of ['light','dark']){
  const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:en==='chromium',hasTouch:true,colorScheme:scheme,locale:'ar'});
  const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));const _g=p.goto.bind(p);p.goto=async(u,o)=>{const r=await _g(u,o);await p.waitForFunction(()=>!/#(exp|games)/.test(location.hash)||(typeof hallOK==='function'&&hallOK()&&!document.querySelector('.hall-wait')),null,{timeout:9000}).catch(()=>{});return r;}; // 3.18: الصالة والقاعة من lazy/، فالانتظارات الثابتة تبدأ من رسمهما
  await p.route(/fonts\.(googleapis|gstatic)\.com|goatcounter/,r=>r.abort());
  const t=async(name,fn)=>{try{const r=await fn();const ok=r===true;if(!ok)fail++;log.push((ok?'ok   ':'FAIL ')+en+'/'+scheme+' '+name+(ok?'':' -> '+JSON.stringify(r)));}catch(e){fail++;log.push('EXC  '+en+'/'+scheme+' '+name+' -> '+e.message.split('\n')[0]);}};
  const shot=async n=>{await p.screenshot({path:path.join(shots,en+'-'+scheme+'-'+n+'.jpg'),type:'jpeg',quality:60,scale:'css'});};
  await p.goto(file+'#home');await p.waitForTimeout(600);
  await t('home teaser',async()=>{await p.waitForSelector('#gm-home .gm-tease',{timeout:9000}).catch(()=>{});return await p.locator('#gm-home .gm-tease').count()===1;}); // 3.18: البطاقة تُرسم حين يصل ملف الصالة (lazy/)
  if(scheme==='light'){await p.locator('#gm-home').scrollIntoViewIfNeeded();await p.waitForTimeout(300);await shot('0-home');}
  await p.goto(file+'#games');await p.waitForTimeout(700);
  await t('hall title',async()=>(await p.textContent('h1')).includes('صالة ألعاب')||await p.textContent('h1'));
  await t('seven cards',async()=>await p.locator('.gm-card').count()===7);
  await t('profile stats',async()=>await p.locator('.gm-stats div').count()===4);
  await t('filter sky shows two',async()=>{await p.click('.gm-fb:nth-child(4)');await p.waitForTimeout(150);const n=await p.locator('.gm-card').count();await p.click('.gm-fb:nth-child(1)');await p.waitForTimeout(150);return n===2||n;});
  await t('25 badges',async()=>await p.locator('.gm-bdg').count()===25);
  await t('tab title',async()=>(await p.title()).includes('صالة ألعاب'));
  await t('no horizontal overflow',async()=>await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1)||await p.evaluate(()=>document.documentElement.scrollWidth));
  await shot('1-hall');await p.screenshot({path:path.join(shots,en+'-'+scheme+'-1-hall-full.jpg'),fullPage:true,type:'jpeg',quality:55,scale:'css'});
  /* صيد السماء */
  await p.click('.gm-c-catch');await p.waitForTimeout(500);
  await t('catch overlay',async()=>await p.locator('#gm-ov .gm-pn h2').count()===1);
  await p.waitForTimeout(700);await shot('2-catch-intro');
  await t('catch intro shows the four rounds (3.12)',async()=>await p.locator('.gm-rds li').count()===4||await p.locator('.gm-rds li').count());
  await t('catch intro panel on top',async()=>await p.evaluate(()=>{const e=document.elementFromPoint(innerWidth/2,innerHeight/2);return !!(e&&e.closest('.gm-pn'))})||await p.evaluate(()=>{const e=document.elementFromPoint(innerWidth/2,innerHeight/2);return e&&(e.className||e.tagName)}));
  await p.click('.gm-hint');await p.waitForTimeout(200);
  await t('catch hint shows',async()=>(await p.textContent('.gm-hintbox')).includes('عطارد'));
  await p.click('.gm-go');await p.waitForTimeout(3500);
  await shot('3-catch-play');
  /* اضغط على الأجرام: نقرأ أماكنها من اللوحة نفسها عبر نقاط عشوائية */
  for(let i=0;i<14;i++){await p.mouse.click(40+Math.random()*310,140+Math.random()*560);await p.waitForTimeout(120);}
  await t('catch hud alive',async()=>(await p.textContent('.gm-hud')).length>0);
  await t('hearts are drawn, not emoji, and a lost one is dim',async()=>await p.evaluate(()=>{const h=document.querySelector('.gm-h-lv');if(!h||/♥/.test(h.textContent)||h.querySelectorAll('svg').length!==3)return false;
    const on=h.querySelector('i:not(.off)')||h.querySelector('i');const tmp=document.createElement('i');tmp.className='off';tmp.innerHTML=on.innerHTML;h.append(tmp);const a=getComputedStyle(on).color,b=getComputedStyle(tmp).color;tmp.remove();return a!==b;}));
  await shot('4-catch-taps');
  await p.click('.gm-x');await p.waitForTimeout(400);
  await t('close returns hall',async()=>(await p.evaluate(()=>location.hash))==='#games'&&await p.locator('#gm-ov').count()===0);
  /* ميزان الكون */
  await p.goto(file+'#games-scale');await p.waitForTimeout(600);
  await t('scale question',async()=>(await p.textContent('.gm-q')).startsWith('أيهما')||await p.textContent('.gm-q'));
  await shot('5-scale');
  await p.click('.gm-pan[data-s="0"]');await p.waitForTimeout(700);
  await t('scale reveals values',async()=>await p.evaluate(()=>[...document.querySelectorAll('.gm-val')].every(v=>v.textContent.trim().length>0)));
  await t('scale shows the to-scale comparison (3.12)',async()=>await p.evaluate(()=>{const c=document.querySelector('.gm-cmp');return !!c&&!c.hidden&&/[×°]/.test(c.querySelector('.gm-cmp-h b').textContent);}));
  await t('scale beam tilts after the answer (3.12)',async()=>await p.evaluate(()=>/rotate\(-?[0-9.]+deg\)/.test(document.querySelector('.gm-arm').style.transform)));
  await p.waitForTimeout(900);await shot('6-scale-reveal');
  for(let i=0;i<12;i++){if(await p.locator('.gm-res').count())break;if(await p.locator('.gm-next').count())await p.click('.gm-next');else await p.waitForTimeout(1400);await p.waitForTimeout(300);if(await p.locator('.gm-pan:not([disabled])').count())await p.click('.gm-pan[data-s="1"]');await p.waitForTimeout(500);}
  await shot('7-scale-later');
  /* تحدي اليوم */
  await p.goto(file+'#games-daily');await p.waitForTimeout(600);
  for(let i=0;i<10;i++){await p.waitForSelector('.gm-pan:not([disabled])',{timeout:4000});await p.click('.gm-pan[data-s="'+(i%2)+'"]');await p.waitForTimeout(400);
    if(await p.locator('.gm-next').count())await p.click('.gm-next');else await p.waitForTimeout(1300);}
  await p.waitForTimeout(1500);
  await t('daily result',async()=>await p.locator('.gm-res').count()===1||await p.locator('.gm-pn').count());
  await shot('8-daily-result');
  await p.goto(file+'#games');await p.waitForTimeout(500);
  await t('daily done state',async()=>(await p.textContent('#gm-daily')).includes('نتيجتك اليوم'));
  await p.goto(file+'#games-daily');await p.waitForTimeout(400);
  await t('daily only once',async()=>(await p.evaluate(()=>location.hash))==='#games');
  await shot('9-hall-after');
  /* مقلاع الجاذبية */
  await p.goto(file+'#games-sling');await p.waitForTimeout(600);
  await shot('10-sling-intro');
  await t('sling intro shows the level map (3.12)',async()=>await p.locator('.gm-pn .gm-slmap').count()===1);
  await p.click('.gm-go');await p.waitForTimeout(400);
  const bx=await p.locator('.gm-cv').boundingBox();
  const S=Math.min(bx.width/360,bx.height/600),ox=bx.x+(bx.width-360*S)/2,oy=bx.y+(bx.height-600*S)/2,P=(x,y)=>[ox+x*S,oy+y*S];
  {const [sx,sy]=P(180,540),[ex,ey]=P(186,640);await p.mouse.move(sx,sy);await p.mouse.down();await p.mouse.move((sx+ex)/2,(sy+ey)/2,{steps:4});await p.mouse.move(ex,ey,{steps:4});await p.waitForTimeout(200);await shot('11-sling-aim');await p.mouse.up();}
  await p.waitForTimeout(2500);await shot('12-sling-fly');
  await t('sling alive',async()=>(await p.textContent('.gm-hud')).includes('مرحلة'));
  /* رمية من الحل المحسوب: المرحلة 1 بزاوية −94 وسرعة 160 */
  await p.waitForTimeout(4000);
  {const vm=250,a=-94*Math.PI/180,frac=160/vm,d=frac*120,[sx,sy]=P(180,540),[ex,ey]=P(180-Math.cos(a)*d,540-Math.sin(a)*d);
   await p.mouse.move(sx,sy);await p.mouse.down();await p.mouse.move(ex,ey,{steps:6});await p.mouse.up();}
  await p.waitForTimeout(5000);await shot('13-sling-result');
  await t('sling level 1 solved by computed shot',async()=>await p.locator('.gm-res').count()===1||await p.evaluate(()=>JSON.parse(localStorage.getItem('ufuq-gm')||'{}')));
  await t('badges saved',async()=>await p.evaluate(()=>Object.keys((JSON.parse(localStorage.getItem('ufuq-gm')||'{}').badges)||{}).length>=2));
  await p.goto(file+'#games');await p.waitForTimeout(500);await shot('14-hall-badges');
  /* 3.11 الألعاب الأربع الجديدة */
  await p.goto(file+'#games-guard');await p.waitForTimeout(600);await shot('20-guard-intro');
  await t('guard intro',async()=>(await p.textContent('.gm-pn h2')).includes('حارس'));
  await p.click('.gm-go');await p.waitForTimeout(3200);await shot('21-guard-play');
  for(let i=0;i<8;i++){await p.mouse.click(60+Math.random()*270,120+Math.random()*360);await p.waitForTimeout(150);}
  await p.waitForTimeout(800);await shot('22-guard-taps');
  await t('guard hud',async()=>await p.locator('.gm-h-pr').count()===1);
  await p.goto(file+'#games-throw');await p.waitForTimeout(600);await shot('23-throw-intro');await p.click('.gm-go');await p.waitForTimeout(300);
  {const b=await p.locator('.gm-cv').boundingBox(),sx=b.x+b.width*.7,sy=b.y+b.height*.5;await p.mouse.move(sx,sy);await p.mouse.down();await p.mouse.move(sx+50,sy+48,{steps:6});await p.waitForTimeout(150);await shot('24-throw-aim');await p.mouse.up();}
  await p.waitForTimeout(1500);await shot('25-throw-fly');await p.waitForTimeout(2600);await shot('26-throw-after');
  await t('throw alive',async()=>(await p.textContent('.gm-hud')).includes('مرحلة'));
  await p.goto(file+'#games-sky');await p.waitForTimeout(600);await shot('27-sky-intro');await p.click('.gm-go');await p.waitForTimeout(1200);await shot('28-sky-study');
  await p.waitForTimeout(3000);await shot('29-sky-draw');
  await t('sky hud',async()=>(await p.textContent('.gm-hud')).includes('الدب الأكبر'));
  await p.goto(file+'#games-seasons');await p.waitForTimeout(800);await shot('30-seasons');
  await p.evaluate(()=>{const r=document.querySelector('.gm-sn-date input');r.value=172;r.dispatchEvent(new Event('input',{bubbles:true}));});await p.waitForTimeout(1400);await shot('31-seasons-solved');
  await t('seasons mission solved',async()=>(await p.textContent('.gm-sn-ms')).includes('الانقلاب الصيفي')||await p.textContent('.gm-sn-ms'));
  await t('seasons no overflow',async()=>await p.evaluate(()=>{const s=document.querySelector('.gm-sn-pn');return s.scrollWidth<=s.clientWidth+1;}));
  await p.goto(file+'#games');await p.waitForTimeout(500);
  await t('progress code round trip',async()=>await p.evaluate(()=>{const c=gmCode();document.querySelector('#gm-ps').click();document.querySelector('#gm-code').value=c;document.querySelector('#gm-ap').click();return document.querySelector('.gm-mv-msg').textContent.startsWith('تم');}));
  await p.screenshot({path:path.join(shots,en+'-'+scheme+'-32-hall-full.jpg'),fullPage:true,type:'jpeg',quality:55,scale:'css'});
  await t('no JS errors',async()=>errs.length===0||errs);
  /* الشكل الكلاسيكي: شريط الأقسام يُسحب */
  if(scheme==='light'){const c2=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,colorScheme:'dark'});await c2.addInitScript(()=>{try{localStorage.setItem('ufuq-set',JSON.stringify({look:'classic',talk:false}));}catch(e){}});
   const q=await c2.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com|goatcounter/,r=>r.abort());await q.goto(file+'#home');await q.waitForTimeout(700);
   await q.screenshot({path:path.join(shots,en+'-classic-home.jpg'),type:'jpeg',quality:60,scale:'css'});
   await t('classic tab bar scrolls',async()=>await q.evaluate(()=>{const L=document.querySelector('.links');const n=[...L.querySelectorAll('a:not([hidden])')].filter(a=>a.getClientRects().length).length;return L.scrollWidth>L.clientWidth+2&&n>=5||{n,sw:L.scrollWidth,cw:L.clientWidth};}));
   await q.goto(file+'#games');await q.waitForTimeout(600);await q.screenshot({path:path.join(shots,en+'-classic-games.jpg'),type:'jpeg',quality:60,scale:'css'});await c2.close();}
  await ctx.close();}
 /* الحاسوب */
 {const ctx=await b.newContext({viewport:{width:1280,height:860},colorScheme:'dark'});const p=await ctx.newPage();const _g=p.goto.bind(p);p.goto=async(u,o)=>{const r=await _g(u,o);await p.waitForFunction(()=>!/#(exp|games)/.test(location.hash)||(typeof hallOK==='function'&&hallOK()&&!document.querySelector('.hall-wait')),null,{timeout:9000}).catch(()=>{});return r;};await p.route(/fonts\.(googleapis|gstatic)\.com|goatcounter/,r=>r.abort());
  const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(file+'#games');await p.waitForTimeout(700);await p.screenshot({path:path.join(shots,en+'-desk-hall.jpg'),fullPage:true,type:'jpeg',quality:55});
  await p.goto(file+'#games-scale');await p.waitForTimeout(600);await p.screenshot({path:path.join(shots,en+'-desk-scale.jpg'),type:'jpeg',quality:55});
  await p.goto(file+'#games-sling');await p.waitForTimeout(600);await p.click('.gm-go');await p.waitForTimeout(300);await p.screenshot({path:path.join(shots,en+'-desk-sling.jpg'),type:'jpeg',quality:55});
  for(const g of ['seasons','sky','guard','throw']){await p.goto(file+'#games-'+g);await p.waitForTimeout(700);if(await p.locator('.gm-go').count()){await p.click('.gm-go');await p.waitForTimeout(1200);}await p.screenshot({path:path.join(shots,en+'-desk-'+g+'.jpg'),type:'jpeg',quality:55});}
  if(errs.length){fail++;log.push('FAIL '+en+' desktop errors '+JSON.stringify(errs));}else log.push('ok   '+en+' desktop no errors');
  await ctx.close();}
 await b.close();}
console.log(log.join('\n'));console.log(fail?'GAMES UI FAIL '+fail:'GAMES UI OK');process.exit(fail?1:0);})();
