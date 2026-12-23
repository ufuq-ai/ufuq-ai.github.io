/* 3.13 «قاعة التجارب» (ومنذ 3.16 كل تجربة مختبر يملأ الشاشة) في المتصفح: القاعة والتجارب الخمس ودفتر المختبر ورابط «اسأل أفق»، بعرض جوال، بلا أخطاء JS، ويصوّرها في shots/ (لا تُرفع).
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
  const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));const _g=p.goto.bind(p);p.goto=async(u,o)=>{const r=await _g(u,o);await p.waitForFunction(()=>!/#(exp|games)/.test(location.hash)||(typeof hallOK==='function'&&hallOK()&&!document.querySelector('.hall-wait')),null,{timeout:9000}).catch(()=>{});return r;}; // 3.18: الصالة والقاعة من lazy/، فالانتظارات الثابتة تبدأ من رسمهما
  await p.route(/fonts\.(googleapis|gstatic)\.com|goatcounter/,r=>r.abort());
  const t=async(name,fn)=>{try{const r=await fn();const ok=r===true;if(!ok)fail++;log.push((ok?'ok   ':'FAIL ')+en+'/'+scheme+' '+name+(ok?'':' -> '+JSON.stringify(r)));}catch(e){fail++;log.push('EXC  '+en+'/'+scheme+' '+name+' -> '+e.message.split('\n')[0]);}};
  const shot=async n=>{await p.screenshot({path:path.join(shots,en+'-'+scheme+'-x'+n+'.jpg'),type:'jpeg',quality:60,scale:'css'});};
  /* 3.16: التجربة مختبر يملأ الشاشة: لوحة بداية، ثم لوحة توقّع، ثم ختم الاكتشاف، ثم لوحة «أكملت التجربة» */
  const predict=async i=>{await p.locator('#xp-ov .xp-pn-ask .xp-ch').nth(i).click();await p.waitForTimeout(400);};
  const begin=async()=>{await p.click('#xp-ov .xp-begin');await p.waitForTimeout(400);};
  const found=async()=>{await p.waitForSelector('#xp-ov .xp-pn-found',{timeout:5000});await p.waitForTimeout(300);};
  const next=async()=>{await p.click('#xp-ov .xp-pn-found .xp-next');await p.waitForTimeout(400);};
  const stay=async()=>{await p.click('#xp-ov .xp-pn-found .xp-stay');await p.waitForTimeout(400);};
  const askNext=async()=>{await p.click('#xp-dock .xp-dk-go');await p.waitForTimeout(400);};
  const finish=async n=>{await next();await p.waitForSelector('#xp-ov .xp-pn-done',{timeout:4000});await p.waitForTimeout(700);if(n)await shot(n);await p.click('#xp-ov .xp-pn-done .xp-free');await p.waitForTimeout(400);};
  const doneN=async()=>await p.locator('#xp-disc .xp-d.done').count();
  const toBench=async()=>{await p.evaluate(()=>{const s=document.querySelector('#xp-ov .xp-scr'),e=document.querySelector('#xp-bench');s.scrollTo(0,e.offsetTop-6);});await p.waitForTimeout(400);};
  const noOver=async()=>await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1&&(!document.querySelector('.xp-scr')||document.querySelector('.xp-scr').scrollWidth<=document.querySelector('.xp-scr').clientWidth+1))||await p.evaluate(()=>[document.documentElement.scrollWidth,(document.querySelector('.xp-scr')||{}).scrollWidth]);
  /* الرئيسية */
  await p.goto(file+'#home');await p.waitForTimeout(600);
  await t('home teaser',async()=>{await p.waitForSelector('#xp-home .xp-tease',{timeout:9000}).catch(()=>{});return await p.locator('#xp-home .xp-tease').count()===1;}); // 3.18: البطاقة تُرسم حين يصل ملف الصالة (lazy/)
  if(scheme==='light'){await p.locator('#xp-home').scrollIntoViewIfNeeded();await p.waitForTimeout(300);await shot('0-home');}
  /* القاعة */
  await p.goto(file+'#exp');await p.waitForTimeout(900);
  await t('hall title',async()=>(await p.textContent('h1')).includes('قاعة')||await p.textContent('h1'));
  await t('five experiment cards',async()=>await p.locator('.xp-card').count()===5);
  await t('researcher profile and 11 badges',async()=>await p.locator('.xp-cons2 .gm-stats div').count()===4&&await p.locator('#xp-badges .gm-bdg').count()===11||await p.locator('#xp-badges .gm-bdg').count());
  await t('tab title',async()=>(await p.title()).includes('قاعة التجارب')||await p.title());
  await t('hall no horizontal overflow',noOver);
  await shot('1-hall');await p.screenshot({path:path.join(shots,en+'-'+scheme+'-x1-hall-full.jpg'),fullPage:true,type:'jpeg',quality:55,scale:'css'});
  /* من أين جاءت ذرّاتك؟ */
  await p.click('.xp-c-elements');await p.waitForTimeout(900);
  await t('elements: lab opens full screen with a start panel',async()=>await p.locator('#xp-ov .xp-pn-start').count()===1&&await p.evaluate(()=>document.documentElement.classList.contains('gm-on')));
  await shot('2a-elements-start');
  await t('elements: 118 tiles',async()=>await p.locator('.xp-elc').count()===118);
  // البلاطات تدخل واحدة بعد واحدة (نحو ثانيتين للأخيرة)، فننتظر نهاية الدخول قبل القياس
  await p.waitForFunction(()=>document.querySelector('.xp-elc[data-s="Og"]').getAnimations().every(a=>a.playState==='finished'),null,{timeout:8000}).catch(()=>{});
  await t('elements: tiles are inside the screen',async()=>await p.evaluate(()=>{const r=document.querySelector('.xp-elc[data-s="Og"]').getBoundingClientRect(),l=document.querySelector('.xp-elc[data-s="H"]').getBoundingClientRect();return r.right<=innerWidth&&l.left>=0&&r.width>=14;})||await p.evaluate(()=>JSON.stringify(document.querySelector('.xp-elc[data-s="Og"]').getBoundingClientRect())));
  await t('elements no horizontal overflow',noOver);
  await begin();await shot('2-elements');
  await predict(1);await p.click('.xp-elc[data-s="H"]');await found();
  await t('elements: hydrogen discovered, prediction right',async()=>await doneN()===1&&await p.locator('.xp-pn-found .xp-verd.ok').count()===1);
  await shot('3-elements-found');
  await next();await predict(1);await p.click('.xp-elc[data-s="Fe"]');await found();
  await next();await predict(1);await p.click('.xp-elc[data-s="Au"]');await found();
  await t('elements: three discoveries',async()=>await doneN()===3||await doneN());
  await finish('3b-elements-done');
  await p.click('.xp-of[data-k="ns"]');await p.waitForTimeout(300);
  await t('elements: neutron-star filter dims the others',async()=>{const d=await p.locator('.xp-elc.dim').count();return d===118-40||d;});
  await toBench();await p.waitForTimeout(1500);await shot('4-elements-filter');
  await p.click('.xp-of[data-k="life"]');await p.waitForTimeout(200);
  await t('elements: life list',async()=>await p.locator('.xp-ec-life li').count()>=15);
  await t('elements: close returns to the hall',async()=>{await p.click('#xp-ov .gm-x');await p.waitForTimeout(700);return await p.locator('#xp-ov').count()===0&&(await p.evaluate(()=>location.hash))==='#exp'&&!await p.evaluate(()=>document.documentElement.classList.contains('gm-on'));});
  /* أطوار القمر */
  await p.goto(file+'#exp-moon');await p.waitForTimeout(900);
  await t('moon no horizontal overflow',noOver);
  await begin();await predict(1);await toBench();await shot('5a-moon-bench');
  await p.fill('#xp-mday','14.8');await found();
  await t('moon: full moon discovered',async()=>await doneN()===1&&(await p.textContent('#xp-mph'))==='بدر'||await p.textContent('#xp-mph'));
  await shot('5-moon-full');
  await next();await predict(1);await p.fill('#xp-mday','7.4');await found();
  await t('moon: first quarter discovered',async()=>await doneN()===2||await doneN());
  await next();await predict(1);await p.click('#xp-mctl .btn-accent');await toBench();await p.waitForTimeout(6000);await shot('6-moon-month');await p.waitForTimeout(8500);
  await t('moon: month discovered',async()=>await doneN()===3||await doneN());
  await t('moon: month message',async()=>(await p.textContent('#xp-msay')).includes('29.5')||await p.textContent('#xp-msay'));
  await finish();
  /* مختبر النجوم */
  await p.goto(file+'#exp-stars');await p.waitForTimeout(900);
  await t('stars no horizontal overflow',noOver);
  await begin();await predict(0);await toBench();await shot('7-stars-sun');
  await p.fill('#xp-st','1000');await found();
  await t('stars: hot star discovered, wrong prediction is shown honestly',async()=>await doneN()===1&&await p.locator('.xp-pn-found .xp-verd.no').count()===1);
  await shot('8a-stars-found');await stay();await toBench();await shot('8-stars-blue');
  await askNext();await predict(2);await p.click('.xp-pre .btn:nth-child(2)');await found();
  await t('stars: 16 times discovered',async()=>await doneN()===2||await doneN());
  await next();await predict(1);await p.click('.xp-pre .btn:nth-child(4)');await found();
  await t('stars: cool bright giant discovered',async()=>await doneN()===3||await doneN());
  await finish('9a-stars-done');await toBench();await p.evaluate(()=>{const s=document.querySelector('#xp-ov .xp-scr'),e=document.querySelector('#xp-shr');s.scrollTo(0,e.getBoundingClientRect().top+s.scrollTop-200);});await p.waitForTimeout(400);await shot('9-stars-giant');
  /* اصنع ثقبًا أسود */
  await p.goto(file+'#exp-bh');await p.waitForTimeout(900);
  await t('bh no horizontal overflow',noOver);
  await begin();await predict(1);await toBench();await shot('10-bh-earth');
  await p.fill('#xp-bsq','60');await p.waitForTimeout(300);await shot('11-bh-squeeze');await p.fill('#xp-bsq','100');await found();
  await t('bh: earth black hole discovered',async()=>await doneN()===1||await doneN());
  await next();await predict(1);
  {await p.locator('#xp-bcv').scrollIntoViewIfNeeded();await p.waitForTimeout(300);const b2=await p.locator('#xp-bcv canvas').boundingBox();
   await p.mouse.move(b2.x+b2.width*.5,b2.y+b2.height*.5);await p.mouse.down();for(let i=1;i<=12;i++){await p.mouse.move(b2.x+b2.width*(.5+.2*i/12),b2.y+b2.height*(.5-.16*i/12));await p.waitForTimeout(30);}await p.waitForTimeout(500);await p.mouse.up();await found();}
  await t('bh: einstein ring discovered',async()=>await doneN()===2||await doneN());
  await stay();await toBench();await shot('12-bh-ring');
  await askNext();await predict(2);await p.click('.xp-seg button[data-k="sgr"]');await found();
  await t('bh: sgr a* discovered',async()=>await doneN()===3||await doneN());
  await finish();
  /* التلسكوب */
  await p.goto(file+'#exp-scope');await p.waitForTimeout(900);
  await t('scope no horizontal overflow',noOver);
  await begin();await predict(1);await toBench();await shot('13-scope-eye');
  await p.click('.xp-seg button[data-k="cluster"]');await p.click('.xp-seg button[data-k="70"]');await found();
  await t('scope: 100 times discovered',async()=>await doneN()===1||await doneN());
  await stay();await toBench();await p.waitForTimeout(400);await shot('14-scope-cluster');
  await askNext();await predict(1);await p.click('.xp-seg button[data-k="saturn"]');await p.click('.xp-seg button[data-k="50"]');await p.fill('#xp-tmag','920');await found();
  await t('scope: empty magnification discovered',async()=>await doneN()===2||await doneN());
  await stay();await toBench();await shot('15-scope-blur');
  await p.click('.xp-seg button[data-k="200"]');await p.fill('#xp-tmag','760');await p.waitForTimeout(500);await toBench();await shot('16-scope-sharp');
  await askNext();await predict(1);await p.click('.xp-seg button[data-k="2400"]');await p.click('.xp-seg button[data-k="6500"]');await found();
  await t('scope: webb discovered',async()=>await doneN()===3||await doneN());
  await finish('16b-scope-done');
  /* الدفتر */
  await p.goto(file+'#exp-book');await p.waitForTimeout(700);
  await t('notebook has 15 discoveries',async()=>await p.locator('.xp-pe li.ok').count()===15||await p.locator('.xp-pe li.ok').count());
  await t('notebook has a seal for each discovery',async()=>await p.locator('.xp-pe li.ok .xp-seal').count()===15);
  await t('notebook no horizontal overflow',noOver);
  await shot('17-book');await p.screenshot({path:path.join(shots,en+'-'+scheme+'-x17-book-full.jpg'),fullPage:true,type:'jpeg',quality:55,scale:'css'});
  await p.goto(file+'#exp');await p.waitForTimeout(900);
  await t('hall shows 15 of 15',async()=>(await p.textContent('.xp-ring text'))==='15'||await p.textContent('.xp-ring'));
  await t('badges earned (first, five experiments, all)',async()=>await p.locator('#xp-badges .gm-bdg.got').count()>=7||await p.locator('#xp-badges .gm-bdg.got').count());
  await t('progress code round trip keeps everything',async()=>await p.evaluate(()=>{const B=xpImport(xpCode());const M=xpMerge(xpLoad(),B);return !!B&&Object.keys(M.d).length===5&&!xpImport('AFQ1-xyz');}));
  await t('old progress (3.13) still counts',async()=>await p.evaluate(()=>{const M=xpMerge({d:{},p:{},m:{},t:{},seen:{}},{d:{moon:[1,0,0]},p:{"moon.0":1},m:{},t:{},seen:{}});return M.d.moon[0]===1&&M.p["moon.0"]===1;}));
  await shot('19-hall-done');await p.screenshot({path:path.join(shots,en+'-'+scheme+'-x19-hall-done-full.jpg'),fullPage:true,type:'jpeg',quality:55,scale:'css'});
  /* «اسأل أفق» يربط المعلومة بالتجربة */
  await p.goto(file+'#home');await p.waitForTimeout(500);
  await p.evaluate(()=>openDrawer('لماذا الشهر القمري 29.5 يومًا مع أن القمر يدور حول الأرض في 27.3 يومًا؟'));await p.waitForTimeout(2500);
  await t('ask links the answer to the moon experiment',async()=>await p.locator('#drawer a.xp-go[href="#exp-moon"]').count()>=1||await p.evaluate(()=>document.querySelector('#drawer').innerText.slice(-300)));
  if(scheme==='light')await shot('18-ask');
  await t('no JS errors',async()=>errs.length===0||errs);
  await ctx.close();}
 if(en==='chromium'){const ctx=await b.newContext({viewport:{width:1280,height:900},locale:'ar'});const p=await ctx.newPage();const _g=p.goto.bind(p);p.goto=async(u,o)=>{const r=await _g(u,o);await p.waitForFunction(()=>!/#(exp|games)/.test(location.hash)||(typeof hallOK==='function'&&hallOK()&&!document.querySelector('.hall-wait')),null,{timeout:9000}).catch(()=>{});return r;};await p.route(/fonts\.(googleapis|gstatic)\.com|goatcounter/,r=>r.abort());
  for(const [h,n] of [['#exp','hall'],['#exp-elements','elements'],['#exp-stars','stars']]){await p.goto(file+h);await p.waitForTimeout(900);if(h!=='#exp'){await p.click('#xp-ov .xp-begin');await p.waitForTimeout(300);const l=p.locator('#xp-ov .xp-later');if(await l.count())await l.click();await p.waitForTimeout(300);}if(h==='#exp-elements'){await p.click('.xp-elc[data-s="Au"]');await p.waitForTimeout(1200);}await p.screenshot({path:path.join(shots,'chromium-desk-x'+n+'.jpg'),type:'jpeg',quality:60});}
  await ctx.close();}
 await b.close();}
console.log(log.join('\n'));console.log(fail?'EXP UI FAIL '+fail:'EXP UI OK');process.exit(fail?1:0);})();
