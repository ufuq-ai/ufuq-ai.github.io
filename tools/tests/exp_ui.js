/* 3.13 «قاعة التجارب» في المتصفح: القاعة والتجارب الخمس ودفتر المختبر ورابط «اسأل أفق»، بعرض جوال، بلا أخطاء JS، ويصوّرها في shots/ (لا تُرفع).
   يمر على الاكتشافات الخمسة عشر كلها كما يفعلها الزائر: يتوقع، ثم يحرك ويغير في المنصة حتى يتحقق الاكتشاف.
   التشغيل من داخل tools/tests بعد نسخ index.html إلى site.html:  node exp_ui.js   (و --webkit لمحرك سفاري أيضًا) */
const pw=require('playwright');const path=require('path'),fs=require('fs');
const file='file://'+path.resolve(process.argv.slice(2).find(a=>!a.startsWith('-'))||'site.html');
const shots=path.join(__dirname,'shots');fs.mkdirSync(shots,{recursive:true});
const engines=['chromium'].concat(process.argv.includes('--webkit')?['webkit']:[]);
(async()=>{let fail=0;const log=[];
for(const en of engines){const b=await pw[en].launch();
 for(const scheme of ['light','dark']){
  const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:en==='chromium',hasTouch:true,colorScheme:scheme,locale:'ar'});
  const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route(/fonts\.(googleapis|gstatic)\.com|goatcounter/,r=>r.abort());
  const t=async(name,fn)=>{try{const r=await fn();const ok=r===true;if(!ok)fail++;log.push((ok?'ok   ':'FAIL ')+en+'/'+scheme+' '+name+(ok?'':' -> '+JSON.stringify(r)));}catch(e){fail++;log.push('EXC  '+en+'/'+scheme+' '+name+' -> '+e.message.split('\n')[0]);}};
  const shot=async n=>{await p.screenshot({path:path.join(shots,en+'-'+scheme+'-x'+n+'.jpg'),type:'jpeg',quality:60,scale:'css'});};
  const noOver=async()=>await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1)||await p.evaluate(()=>document.documentElement.scrollWidth);
  const predict=async i=>{await p.locator('#xp-disc .xp-d.cur .xp-ch').nth(i).click();await p.waitForTimeout(150);};
  const doneN=async()=>await p.locator('#xp-disc .xp-d.done').count();
  const toBench=async()=>{await p.evaluate(()=>{const e=document.querySelector('#xp-bench');scrollTo(0,e.getBoundingClientRect().top+scrollY-72);});await p.waitForTimeout(300);};
  /* الرئيسية */
  await p.goto(file+'#home');await p.waitForTimeout(600);
  await t('home teaser',async()=>await p.locator('#xp-home .xp-tease').count()===1);
  if(scheme==='light'){await p.locator('#xp-home').scrollIntoViewIfNeeded();await p.waitForTimeout(300);await shot('0-home');}
  /* القاعة */
  await p.goto(file+'#exp');await p.waitForTimeout(900);
  await t('hall title',async()=>(await p.textContent('h1')).includes('قاعة')||await p.textContent('h1'));
  await t('five experiment cards',async()=>await p.locator('.xp-card').count()===5);
  await t('tab title',async()=>(await p.title()).includes('قاعة التجارب')||await p.title());
  await t('hall no horizontal overflow',noOver);
  await shot('1-hall');await p.screenshot({path:path.join(shots,en+'-'+scheme+'-x1-hall-full.jpg'),fullPage:true,type:'jpeg',quality:55,scale:'css'});
  /* من أين جاءت ذرّاتك؟ */
  await p.click('.xp-c-elements');await p.waitForTimeout(700);
  await t('elements: 118 tiles',async()=>await p.locator('.xp-elc').count()===118);
  await t('elements: tiles are inside the screen',async()=>await p.evaluate(()=>{const r=document.querySelector('.xp-elc[data-s="Og"]').getBoundingClientRect(),l=document.querySelector('.xp-elc[data-s="H"]').getBoundingClientRect();return r.right<=innerWidth&&l.left>=0&&r.width>=14;})||await p.evaluate(()=>JSON.stringify(document.querySelector('.xp-elc[data-s="Og"]').getBoundingClientRect())));
  await t('elements no horizontal overflow',noOver);
  await toBench();await shot('2-elements');
  await predict(1);await p.click('.xp-elc[data-s="H"]');await p.waitForTimeout(400);
  await t('elements: hydrogen discovered, prediction right',async()=>await doneN()===1&&await p.locator('.xp-d.done .xp-verd.ok').count()===1);
  await shot('3-elements-found');
  await predict(1);await p.click('.xp-elc[data-s="Fe"]');await p.waitForTimeout(300);
  await predict(1);await p.click('.xp-elc[data-s="Au"]');await p.waitForTimeout(300);
  await t('elements: three discoveries',async()=>await doneN()===3||await doneN());
  await p.click('.xp-of[data-k="ns"]');await p.waitForTimeout(300);
  await t('elements: neutron-star filter dims the others',async()=>{const d=await p.locator('.xp-elc.dim').count();return d===118-40||d;});
  await toBench();await shot('4-elements-filter');
  await p.click('.xp-of[data-k="life"]');await p.waitForTimeout(200);
  await t('elements: life list',async()=>await p.locator('.xp-ec-life li').count()>=15);
  /* أطوار القمر */
  await p.goto(file+'#exp-moon');await p.waitForTimeout(800);
  await t('moon no horizontal overflow',noOver);
  await predict(1);await p.fill('#xp-mday','14.8');await p.waitForTimeout(400);
  await t('moon: full moon discovered',async()=>await doneN()===1&&(await p.textContent('#xp-mph'))==='بدر'||await p.textContent('#xp-mph'));
  await toBench();await shot('5-moon-full');
  await predict(1);await p.fill('#xp-mday','7.4');await p.waitForTimeout(400);
  await t('moon: first quarter discovered',async()=>await doneN()===2||await doneN());
  await predict(1);await p.click('#xp-mctl .btn-accent');await toBench();await p.waitForTimeout(6000);await shot('6-moon-month');await p.waitForTimeout(8500);
  await t('moon: month discovered',async()=>await doneN()===3||await doneN());
  await t('moon: month message',async()=>(await p.textContent('#xp-msay')).includes('29.5')||await p.textContent('#xp-msay'));
  /* مختبر النجوم */
  await p.goto(file+'#exp-stars');await p.waitForTimeout(800);
  await t('stars no horizontal overflow',noOver);
  await toBench();await shot('7-stars-sun');
  await predict(0);await p.fill('#xp-st','1000');await p.waitForTimeout(400);
  await t('stars: hot star discovered, wrong prediction is shown honestly',async()=>await doneN()===1&&await p.locator('.xp-d.done .xp-verd.no').count()===1);
  await toBench();await shot('8-stars-blue');
  await predict(2);await p.click('.xp-pre .btn:nth-child(2)');await p.waitForTimeout(400);
  await t('stars: 16 times discovered',async()=>await doneN()===2||await doneN());
  await predict(1);await p.click('.xp-pre .btn:nth-child(4)');await p.waitForTimeout(400);
  await t('stars: cool bright giant discovered',async()=>await doneN()===3||await doneN());
  await toBench();await shot('9-stars-giant');
  /* اصنع ثقبًا أسود */
  await p.goto(file+'#exp-bh');await p.waitForTimeout(800);
  await t('bh no horizontal overflow',noOver);
  await toBench();await shot('10-bh-earth');
  await predict(1);await p.fill('#xp-bsq','60');await p.waitForTimeout(300);await shot('11-bh-squeeze');await p.fill('#xp-bsq','100');await p.waitForTimeout(400);
  await t('bh: earth black hole discovered',async()=>await doneN()===1||await doneN());
  await predict(1);
  {const bx=await p.locator('#xp-bcv canvas').boundingBox();await p.locator('#xp-bcv').scrollIntoViewIfNeeded();const b2=await p.locator('#xp-bcv canvas').boundingBox();
   await p.mouse.move(b2.x+b2.width*.5,b2.y+b2.height*.5);await p.mouse.down();for(let i=1;i<=12;i++){await p.mouse.move(b2.x+b2.width*(.5+.2*i/12),b2.y+b2.height*(.5-.16*i/12));await p.waitForTimeout(30);}await p.waitForTimeout(500);await p.mouse.up();await p.waitForTimeout(1200);await toBench();await p.waitForTimeout(400);await shot('12-bh-ring');}
  await t('bh: einstein ring discovered',async()=>await doneN()===2||await doneN());
  await predict(2);await p.click('.xp-seg button[data-k="sgr"]');await p.waitForTimeout(400);
  await t('bh: sgr a* discovered',async()=>await doneN()===3||await doneN());
  /* التلسكوب */
  await p.goto(file+'#exp-scope');await p.waitForTimeout(800);
  await t('scope no horizontal overflow',noOver);
  await toBench();await shot('13-scope-eye');
  await predict(1);await p.click('.xp-seg button[data-k="cluster"]');await p.click('.xp-seg button[data-k="70"]');await p.waitForTimeout(400);
  await t('scope: 100 times discovered',async()=>await doneN()===1||await doneN());
  await toBench();await shot('14-scope-cluster');
  await predict(1);await p.click('.xp-seg button[data-k="saturn"]');await p.click('.xp-seg button[data-k="50"]');await p.fill('#xp-tmag','920');await p.waitForTimeout(400);
  await t('scope: empty magnification discovered',async()=>await doneN()===2||await doneN());
  await toBench();await shot('15-scope-blur');
  await p.click('.xp-seg button[data-k="200"]');await p.fill('#xp-tmag','760');await p.waitForTimeout(400);await toBench();await shot('16-scope-sharp');
  await predict(1);await p.click('.xp-seg button[data-k="2400"]');await p.click('.xp-seg button[data-k="6500"]');await p.waitForTimeout(400);
  await t('scope: webb discovered',async()=>await doneN()===3||await doneN());
  /* الدفتر */
  await p.goto(file+'#exp-book');await p.waitForTimeout(700);
  await t('notebook has 15 discoveries',async()=>await p.locator('.xp-pe li.ok').count()===15||await p.locator('.xp-pe li.ok').count());
  await t('notebook no horizontal overflow',noOver);
  await shot('17-book');await p.screenshot({path:path.join(shots,en+'-'+scheme+'-x17-book-full.jpg'),fullPage:true,type:'jpeg',quality:55,scale:'css'});
  await p.goto(file+'#exp');await p.waitForTimeout(700);
  await t('hall shows 15 of 15',async()=>(await p.textContent('.xp-ring')).includes('15')||await p.textContent('.xp-ring'));
  /* «اسأل أفق» يربط المعلومة بالتجربة */
  await p.goto(file+'#home');await p.waitForTimeout(500);
  await p.evaluate(()=>openDrawer('لماذا الشهر القمري 29.5 يومًا مع أن القمر يدور حول الأرض في 27.3 يومًا؟'));await p.waitForTimeout(2500);
  await t('ask links the answer to the moon experiment',async()=>await p.locator('#drawer a.xp-go[href="#exp-moon"]').count()>=1||await p.evaluate(()=>document.querySelector('#drawer').innerText.slice(-300)));
  if(scheme==='light')await shot('18-ask');
  await t('no JS errors',async()=>errs.length===0||errs);
  await ctx.close();}
 if(en==='chromium'){const ctx=await b.newContext({viewport:{width:1280,height:900},locale:'ar'});const p=await ctx.newPage();await p.route(/fonts\.(googleapis|gstatic)\.com|goatcounter/,r=>r.abort());
  for(const [h,n] of [['#exp','hall'],['#exp-elements','elements'],['#exp-stars','stars']]){await p.goto(file+h);await p.waitForTimeout(900);if(h==='#exp-elements'){await p.click('.xp-elc[data-s="Au"]');await p.waitForTimeout(300);}await p.screenshot({path:path.join(shots,'chromium-desk-x'+n+'.jpg'),type:'jpeg',quality:60});}
  await ctx.close();}
 await b.close();}
console.log(log.join('\n'));console.log(fail?'EXP UI FAIL '+fail:'EXP UI OK');process.exit(fail?1:0);})();
