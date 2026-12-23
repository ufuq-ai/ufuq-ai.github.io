// معاينة داخل إطار معزول بسياسة محتوى مثل صفحات Claude: الرحلة كلها بالضغط
const pw=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');const ROOT=path.join(__dirname,'pv');
const MIME={html:'text/html; charset=utf-8',js:'text/javascript',css:'text/css',json:'application/json',woff2:'font/woff2',webp:'image/webp',txt:'text/plain; charset=utf-8'};
const CSP="default-src 'self' data: blob:;script-src 'self' 'unsafe-inline' 'unsafe-eval' blob:;style-src 'self' 'unsafe-inline';img-src 'self' data: blob:;connect-src 'self' data: blob:;frame-src 'self'";
const srv=http.createServer((q,r)=>{const u=q.url.split('?')[0];if(u==='/outer'){r.writeHead(200,{'content-type':MIME.html});return r.end('<meta name=viewport content="width=device-width"><body style="margin:0"><iframe name=art sandbox="allow-scripts allow-same-origin allow-forms allow-popups" style="border:0;width:100vw;height:100vh;display:block" src="/index.html"></iframe>');}
 const f=path.join(ROOT,u);if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){console.log('404',u);r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':MIME[path.extname(f).slice(1)]||'application/octet-stream','content-security-policy':CSP});fs.createReadStream(f).pipe(r);});
(async()=>{await new Promise(r=>srv.listen(0,r));const base='http://127.0.0.1:'+srv.address().port;fs.mkdirSync('shots',{recursive:true});let bad=0;
for(const B of ['webkit','chromium']){const b=await pw[B].launch(B==='chromium'?{args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}:{});
 const cx=await b.newContext({viewport:{width:390,height:760},deviceScaleFactor:2,hasTouch:true,isMobile:true,colorScheme:'dark'}),p=await cx.newPage();p.setDefaultTimeout(120000);const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
 await p.addInitScript(()=>{window.__Q=.6;window.__FAST=.35;});
 const shot=n=>p.screenshot({path:'shots/pv-'+B+'-'+n+'.jpg',type:'jpeg',quality:80}).catch(e=>console.log(e.message));
 const F=async re=>{for(let i=0;i<240;i++){const f=p.frames().find(f=>re.test(f.url()));if(f){await f.waitForLoadState('domcontentloaded').catch(()=>{});return f;}await p.waitForTimeout(250);}throw new Error('no frame '+re+' '+p.frames().map(f=>f.url()));};
 try{await p.goto(base+'/outer');let s=await F(/site\.html/);await s.waitForSelector('#me-home a');await p.waitForTimeout(1500);await shot('1-home');
  await s.locator('#me-home').scrollIntoViewIfNeeded();await p.waitForTimeout(900);await shot('2-card');
  await s.locator('#me-home a').click();let m=await F(/me\/index\.html/);await m.waitForSelector('#touch:not([hidden])',{state:'attached'});await p.waitForTimeout(500);await shot('3-touch');await m.locator('#touch').click({force:true});
  await m.waitForSelector('#panel.on .go');await p.waitForTimeout(500);await m.locator('#panel .go').click({force:true});await m.waitForSelector('.opts.head');await m.locator('.op').nth(0).click({force:true});
  for(let i=0;i<5;i++){await m.locator('#panel .go').click({force:true});await p.waitForTimeout(250);}await m.waitForSelector('#panel .nm');await shot('4-name');await m.locator('#panel .go').click({force:true});
  await m.waitForFunction(()=>__p.mode==='world'&&!__p.busy);await p.waitForTimeout(1500);await shot('5-world');
  await m.locator('#home').click({force:true});s=await F(/site\.html/);await s.waitForSelector('#me-open img');await p.waitForTimeout(1200);await shot('6-home-after');
  await s.locator('#me-home').scrollIntoViewIfNeeded();await p.waitForTimeout(900);await shot('7-card-after');
  await s.evaluate(()=>{location.hash='tools';});await p.waitForTimeout(1200);await shot('8-tools');await s.evaluate(()=>{location.hash='games';});await p.waitForTimeout(2500);await shot('9-games');
  await s.evaluate(()=>{location.hash='k-K100';});await p.waitForTimeout(1500);await shot('10-fact');
  await s.evaluate(()=>{location.hash='home';});await s.locator('#set-open').click();await s.locator('#set-look [data-v=classic]').click();await p.waitForTimeout(400);await p.keyboard.press('Escape');await p.waitForTimeout(3500);await shot('c1-home');
  await s.locator('#me-home').scrollIntoViewIfNeeded();await p.waitForTimeout(900);await shot('c2-card');
  await s.evaluate(()=>{location.hash='tools';scrollTo(0,0);});await p.waitForTimeout(1200);await shot('c3-tools');await s.evaluate(()=>{location.hash='about';scrollTo(0,0);});await p.waitForTimeout(1000);await shot('c4-about');
  await s.locator('#me-open').click();m=await F(/me\/index\.html/);await m.waitForSelector('#panel.on .go, #panel .go');await p.waitForTimeout(900);await shot('c5-back');await m.locator('#panel .go').first().click({force:true});await m.waitForFunction(()=>typeof __p!=='undefined'&&__p.mode==='world'&&!__p.busy);await p.waitForTimeout(900);await shot('c5-world');await m.locator('#home').click({force:true});s=await F(/site\.html/);await s.waitForSelector('#me-open img');console.log(B,'classic kept',await s.evaluate(()=>document.documentElement.classList.contains('classic')&&!!document.querySelector('#me-open').getClientRects().length));
  console.log(B,'copy bar',await s.locator('.ufq-copy').count(),'overflow',await s.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
  console.log(B,'PV OK',JSON.stringify(errs.slice(0,8)));}catch(e){bad++;console.log(B,'PV FAIL',e.message.slice(0,400),JSON.stringify(errs.slice(0,8)));await shot('fail');}
 await b.close();}srv.close();process.exit(bad?1:0);})();
