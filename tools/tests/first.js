// 4.0.3: صور أول شاشة وأول دقيقة لزائر جديد، بمقاس جوال وفي الشكلين والمظهرين. تُطبع في السجل: node first.js
const pw=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const ROOT=path.join(__dirname,'..','..'),BASE=path.join(ROOT,'base');
const MIME={html:'text/html; charset=utf-8',js:'text/javascript',css:'text/css',json:'application/json',woff2:'font/woff2',webp:'image/webp',svg:'image/svg+xml',png:'image/png',jpg:'image/jpeg'};
const serve=root=>new Promise(y=>{const s=http.createServer((q,r)=>{let f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(root)){r.writeHead(403);return r.end();}if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');if(!fs.existsSync(f)){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':MIME[path.extname(f).slice(1)]||'application/octet-stream'});fs.createReadStream(f).pipe(r);}).listen(0,'127.0.0.1',()=>y('http://127.0.0.1:'+s.address().port+'/'));});
const out=async(p,n,o={})=>{const b=await p.screenshot({type:'jpeg',quality:70,...o});console.log('==IMG '+n);console.log(b.toString('base64'));console.log('==END '+n);};
(async()=>{const now=await serve(ROOT),old=fs.existsSync(BASE)?await serve(BASE):null;
 const only=(process.argv[2]||'').split(',').filter(Boolean),want=n=>!only.length||only.some(x=>n.startsWith(x));
 const open=async(b,url,set,vp,scheme)=>{const c=await b.newContext({viewport:vp,deviceScaleFactor:1.5,hasTouch:true,isMobile:b._w?undefined:true,colorScheme:scheme,serviceWorkers:'block',locale:'ar-SA',timezoneId:'Asia/Riyadh'}),p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));
   if(set)await p.addInitScript(s=>{try{if(!localStorage.getItem('ufuq-set'))localStorage.setItem('ufuq-set',JSON.stringify(s));}catch(_){}},set);
   await p.goto(url);await p.waitForTimeout(2600);return p;};
 for(const B of ['chromium','webkit']){if(only.length&&!only.some(x=>x[0]===B[0]))continue;const b=await pw[B].launch();b._w=B==='webkit';const P={width:390,height:700};
  const run=async(n,url,set,scheme,vp=P,fn)=>{n=B[0]+'-'+n;if(!want(n))return;try{const p=await open(b,url,set,vp,scheme);if(fn)await fn(p,n);else await out(p,n);
     console.log(n,JSON.stringify(await p.evaluate(()=>({up:document.documentElement.className,ov:document.documentElement.scrollWidth-innerWidth,start:(e=>e&&[Math.round(e.getBoundingClientRect().top),Math.round(e.getBoundingClientRect().bottom)])(document.querySelector('#start-sec')),q:(e=>e&&Math.round(e.getBoundingClientRect().top))(document.querySelector('#q')),seen:localStorage.getItem('ufuq-gw')}))),p.errs.slice(0,3));await p.context().close();}catch(e){console.log('EXC',n,e.message.split('\n')[0]);}};
  if(old)await run('before',old,null,'light');
  await run('new-light',now,null,'light');await run('new-dark',now,null,'dark');
  await run('classic-light',now,{look:'classic'},'light');await run('classic-dark',now,{look:'classic'},'dark');
  await run('small',now,null,'light',{width:360,height:640});
  await run('full',now,null,'light',P,async(p,n)=>{await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,160));}scrollTo(0,0);});await p.waitForTimeout(500);await out(p,n,{fullPage:true,scale:'css',quality:60});});
  await run('answer',now,null,'light',P,async(p,n)=>{await p.click('.ask1-q');await p.waitForTimeout(900);await out(p,n);});
  await run('next',now,null,'light',P,async(p,n)=>{await p.click('.ask1-q');await p.waitForTimeout(300);await p.click('.ask1-n');await p.waitForTimeout(700);await out(p,n);});
  await run('kf',now,null,'dark',{width:390,height:800},async(p,n)=>{const Q='.kf[data-k="home"]';await p.waitForSelector(Q);await p.evaluate(q=>{const e=document.querySelector(q);scrollTo(0,e.getBoundingClientRect().top+scrollY-90);},Q);await p.waitForTimeout(250);const g=()=>p.evaluate(q=>{const c=document.querySelector(q+' canvas').getBoundingClientRect(),S=document.querySelector(q).S,e=document.elementFromPoint(c.left+c.width/2,c.top+c.height*.62);return {top:Math.round(c.top),h:c.height,sy:Math.round(scrollY),on:e&&(e.className||e.tagName)+'',st:Object.keys(S.st).slice(0,8).join(),go:S.st.go,t:S.t};},Q);console.log('KF0 '+n,JSON.stringify(await g()));const x=await p.locator(Q+' canvas').first().boundingBox();await p.mouse.move(x.x+x.width/2,x.y+x.height*.62);await p.mouse.down();await p.waitForTimeout(1500);console.log('KF1 '+n,JSON.stringify(await g()));await p.waitForTimeout(3000);console.log('KF2 '+n,JSON.stringify(await g()));await out(p,n);});
  await run('was',now,null,'light',P,async(p,n)=>{await p.evaluate(()=>document.querySelector('.hero-stats').scrollIntoView({block:'center'}));await p.waitForTimeout(600);await out(p,n);});
  if(want(B[0]+'-og')){const p=await (await b.newContext({viewport:{width:1200,height:630}})).newPage();await p.goto('file://'+path.join(ROOT,'tools/brand/og.html'));await p.waitForTimeout(500);await out(p,B[0]+'-og',{quality:88});}
  await run('ask',now,null,'light',P,async(p,n)=>{await p.fill('#q','كم عمر الشمس؟');await p.click('.q-go');await p.waitForTimeout(2600);await out(p,n);});
  await run('more',now,null,'light',P,async(p,n)=>{await p.click('#dock-more');await p.waitForTimeout(1600);await out(p,n);});
  await run('tools',now+'#tools',null,'light',P,async(p,n)=>{await p.waitForTimeout(1500);await out(p,n);});
  await run('ticks',now,null,'dark',P,async(p,n)=>{await p.evaluate(()=>{localStorage.setItem('ufuq-tour','{"lab":1,"build":1}');});await p.reload();await p.waitForTimeout(2500);await out(p,n);});
  await run('desk',now,null,'light',{width:1280,height:800});
  await b.close();}
 process.exit(0);})();
