// 4.0.3: كل قسم وصفحة كما يراها زائر جاي من رابط، بمقاس جوال. للقراءة فقط: node tour.js [أسماء] [b|c|w]
const pw=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const ROOT=path.join(__dirname,'..','..'),BASE=path.join(ROOT,'base');
const MIME={html:'text/html; charset=utf-8',js:'text/javascript',css:'text/css',json:'application/json',woff2:'font/woff2',webp:'image/webp',svg:'image/svg+xml',png:'image/png',jpg:'image/jpeg'};
const serve=root=>new Promise(y=>{const s=http.createServer((q,r)=>{let f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(root)){r.writeHead(403);return r.end();}if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');if(!fs.existsSync(f)){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':MIME[path.extname(f).slice(1)]||'application/octet-stream'});fs.createReadStream(f).pipe(r);}).listen(0,'127.0.0.1',()=>y('http://127.0.0.1:'+s.address().port+'/'));});
const T=['astronomy','planets','blackholes','galaxies','astrophysics','phenomena','ai','exploration'];
const ALL=['#home',...T.map(t=>'#topic-'+t),...'saudi glossary starlife quiz students teachers about tools lab exp games myths moontrial path signal myai eclipse changelog rocket build sky solar birthstar vault'.split(' ').map(x=>'#'+x),
 ...(process.env.SUB||'').split(',').filter(Boolean).map(x=>'#'+x),'sky/','me/','glossary/',...T.map(t=>'topic/'+t+'/'),'en/'];
// أول ضغطة في كل قسم: هل تعطي ما وعدت به؟
const steps=async(b,U,eng)=>{const mk=async r=>{const c=await b.newContext({viewport:{width:390,height:700},hasTouch:true,isMobile:eng==='webkit'?undefined:true,colorScheme:'dark',serviceWorkers:'block',locale:'ar-SA',timezoneId:'Asia/Riyadh'}),p=await c.newPage();await p.goto(U+r);return p;};
 const img=async(p,n)=>{const x=await p.screenshot({type:'jpeg',quality:60});console.log('==IMG x-'+n+'\n'+x.toString('base64')+'\n==END');};
 const run=async(n,r,f)=>{try{const p=await mk(r);await f(p,t=>img(p,n+t));await p.context().close();}catch(e){console.log('EXC x-'+n+' '+e.message.split('\n')[0]);}},W=(p,t)=>p.waitForTimeout(t);
 const see=(p,q)=>p.evaluate(q=>document.querySelector(q).scrollIntoView({block:'center'}),q);
 await Promise.all([
  run('me','me/',async(p,s)=>{for(const t of [2,3,4,5,6]){await W(p,t*600);await s(t);}const b=p.locator('#touch');if(await b.isVisible()){await b.click();await W(p,4000);await s('t1');await W(p,5000);await s('t2');}}),
  run('sky','sky/',async(p,s)=>{await W(p,1500);await s(1);await W(p,2500);await s(2);const b=await p.locator('#spot').boundingBox();if(b){await p.mouse.move(b.x+b.width/2,b.y+b.height/2);await p.mouse.down();await W(p,3500);await s(3);await p.mouse.up();await W(p,6000);await s(4);await W(p,8000);await s(5);}}),
  run('build','#build',async(p,s)=>{await W(p,2500);await see(p,'#rw-items');await W(p,400);await s(1);await p.locator('#rw-items button').first().click();await W(p,900);await s(2);}),
  run('lab','#lab',async(p,s)=>{await W(p,2500);await see(p,'#h-lc');await W(p,500);await s(1);await p.click('#h-run');await W(p,4500);await s(2);}),
  run('quiz','#quiz',async(p,s)=>{await W(p,2500);await p.locator('.lv').first().click();await W(p,900);await s(1);await p.locator('.opt').first().click();await W(p,900);await s(2);}),
  run('topic','#topic-blackholes',async(p,s)=>{await W(p,2500);await p.locator('details.q summary').first().click();await W(p,900);await s(1);await p.locator('.next-q').first().click();await W(p,1300);await s(2);}),
  run('gloss','#glossary',async(p,s)=>{await W(p,2500);await see(p,'.g-all');await W(p,500);await s(1);}),
  run('myths','#myths',async(p,s)=>{await W(p,2500);await p.locator('.my-act button').first().click();await W(p,900);await s(1);}),
  run('rocket','#rocket',async(p,s)=>{await W(p,2500);await see(p,'#rk-parts');await W(p,500);await p.locator('#rk-parts button').nth(4).click();await W(p,2000);await s(1);await p.evaluate(()=>scrollTo(0,0));await W(p,300);await p.click('#rk-go');await W(p,3500);await s(2);}),
  run('hunt','#home',async(p,s)=>{await W(p,2500);await see(p,'.kf-foot');await W(p,500);await p.locator('.kf-slots button').first().click();await W(p,500);await s(1);}),
  run('sheet','#saudi',async(p,s)=>{await W(p,2500);await p.click('#dock-more');await W(p,1200);await s(1);})]);};
(async()=>{const a2=process.argv[2]||'',only=a2.split(',').filter(Boolean),eng=(process.argv[3]||'c')==='w'?'webkit':'chromium',who=(process.argv[4]||'now')==='base'?BASE:ROOT;
 const U=await serve(who),b=await pw[eng].launch(),L=ALL.filter(x=>!only.length||only.includes(x.replace('#','')));
 const [si,sn]=(process.env.SHARD||'0/1').split('/').map(Number),mine=L.filter((_,i)=>i%sn===si);
 const one=async r=>{const n=r.replace(/[#/]+/g,x=>x==='/'?'_':'')||'home';try{
   const c=await b.newContext({viewport:{width:390,height:700},deviceScaleFactor:1,hasTouch:true,isMobile:eng==='webkit'?undefined:true,colorScheme:'dark',serviceWorkers:'block',locale:'ar-SA',timezoneId:'Asia/Riyadh'}),p=await c.newPage(),errs=[];if(process.argv[6])await p.addInitScript(l=>{try{if(!localStorage.getItem('ufuq-set'))localStorage.setItem('ufuq-set',JSON.stringify({look:l}));}catch(_){}},process.argv[6]);if(process.argv[5]&&process.argv[5]!=='-')await p.clock.install({time:new Date(process.argv[5])});p.on('pageerror',e=>errs.push(e.message));
   await p.goto(U+r);await p.waitForTimeout(/^(sky|me)\/$/.test(r)?9000:3200);
   const img=async(k,o)=>{const x=await p.screenshot({type:'jpeg',quality:62,...o});console.log('==IMG '+n+k+'\n'+x.toString('base64')+'\n==END');};
   await img('');
   const d=await p.evaluate(()=>{const vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>4&&r.height>4&&s.visibility!=='hidden'&&+s.opacity>.05&&!e.closest('[hidden],dialog:not([open])');};
     const t=e=>(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim().slice(0,70),V=document.querySelector('#view')||document.body;
     const tap=[...V.querySelectorAll('a,button,input,select,summary,textarea')].filter(vis),first=tap.filter(e=>{const r=e.getBoundingClientRect();return r.top<620&&r.bottom>60;});
     return {h:document.documentElement.scrollHeight,ov:document.documentElement.scrollWidth-innerWidth,title:document.title,tapAll:tap.length,tap1:first.map(t),
       heads:[...V.querySelectorAll('h1,h2,h3')].filter(vis).map(e=>Math.round(e.getBoundingClientRect().top+scrollY)+' '+e.tagName+' '+t(e)).slice(0,30),links:[...V.querySelectorAll('a[href]')].filter(vis).map(e=>e.getAttribute('href')).slice(-6)};});
   console.log('TOUR '+JSON.stringify({n,...d,errs:errs.slice(0,3)}));
   if(!/^(sky|me)\/$/.test(r)){await p.evaluate(async()=>{for(let y=0;y<Math.min(document.body.scrollHeight,7000);y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,130));}scrollTo(0,0);});await p.waitForTimeout(400);
     await img('.full',{fullPage:true,scale:'css',quality:58,clip:{x:0,y:0,width:390,height:Math.min(d.h,3600)}});}
   await c.close();}catch(e){console.log('EXC '+n+' '+e.message.split('\n')[0]);}};
 const q=[...mine];await Promise.all([0,1,2].map(async()=>{while(q.length)await one(q.shift());}));
 if(process.env.SHARD?+process.env.SHARD[0]===0:1)if(!only.length||only.includes('x'))await steps(b,U,eng);
 await b.close();process.exit(0);})();
