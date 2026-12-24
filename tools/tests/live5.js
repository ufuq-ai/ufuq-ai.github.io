// زائر قديم على الموقع المنشور: نجمته، ونجوم أخذ نورها، وكوكبة رسمها. أماكنها مقارنة بأماكنها في 3.21.1 (old.json من النسخة القديمة)
const pw=require('playwright'),fs=require('fs');const B=process.argv[2],U='https://ufuq-ai.github.io';fs.mkdirSync('shots',{recursive:true});let bad=0;const say=(n,r)=>{if(r!==true)bad++;console.log((r===true?'ok   ':'FAIL ')+B+' '+n+(r===true?'':' -> '+JSON.stringify(r)));};
const OLD=JSON.parse(fs.readFileSync(__dirname+'/old.json'));
(async()=>{const b=await pw[B].launch(B==='chromium'?{args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}:{});
for(const look of ['new','classic']){const cx=await b.newContext({viewport:{width:390,height:780},hasTouch:true,colorScheme:'dark'}),p=await cx.newPage();p.setDefaultTimeout(60000);const errs=[],http=[];p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400&&!/goatcounter/.test(r.url()))http.push(r.status()+' '+r.url());});await p.route(/goatcounter|gc\.zgo/,r=>r.abort());
 await p.addInitScript(([l,s])=>{window.__Q=.3;window.__FAST=.35;if(!localStorage.getItem('lv')){localStorage.setItem('lv','1');localStorage.setItem('ufuq-set',JSON.stringify({look:l,talk:false}));localStorage.setItem('ufuq-sky',s);localStorage.setItem('ufuq-read','["K1","K2","K3","K4"]');localStorage.setItem('ufuq-kf','{"p":["saudi","topic"]}');}},[look,OLD.ls]);
 const shot=n=>p.screenshot({path:`shots/live5-${B}-${look}-${n}.jpg`,type:'jpeg',quality:72}).catch(()=>{});
 try{await p.goto(U+'/index.html#home');await p.waitForSelector('#sky-home a');await p.waitForSelector('.kf-slots button');const h=await p.evaluate(()=>({v:document.documentElement.innerHTML.includes('الإصدار 3.21.3'),cl:document.documentElement.classList.contains('classic'),sky:document.querySelector('#sky-home a').innerText,ev:KF_N,on:document.querySelectorAll('.kf-slots .on').length,ask:['كم زيارة لأفق؟','وش عرض الألف ضوء؟'].map(q=>(chatSmall(q)||{}).reply||'')}));
 say(look+': الرئيسية 3.21.3 بـ1,024، والاحتفال على 1,001',h.v&&h.cl===(look==='classic')&&h.sky.includes('1,024')&&h.ev===1001&&h.on===2&&h.ask[0].includes('1,024')&&h.ask[1].includes('1,001')||h);
 /* المشاهد المرسومة، وفعالية تُلعب، والقطع القديمة تبقى */
 const top=q=>p.evaluate(q=>{const e=document.querySelector(q);scrollTo(0,e.getBoundingClientRect().top+scrollY-80);},q).then(()=>p.waitForTimeout(900));
 await top('.kf[data-k="home"]');await shot('home');await top('.kf-cd');await shot('count');
 const d=await p.evaluate(()=>({dr:typeof KF_DR,img:document.querySelectorAll('.kf-slots img').length,svg:document.querySelectorAll('.kf-slots svg').length}));
 await p.evaluate(()=>{location.hash='games';});await p.waitForSelector('.kf[data-k="games"]');const t0=Date.now();await p.waitForFunction(()=>{const e=document.querySelector('.kf[data-k="games"]');return e&&e.S&&e.S.st.B;});console.log('     بطاقة الألعاب جهزت بعد',Date.now()-t0,'ms');await top('.kf[data-k="games"]');
 const fw=await p.evaluate(()=>new Promise(r=>{const e=document.querySelector('.kf[data-k="games"]'),S=e.S,o=S.pop;let n=0;S.pop=(...a)=>{o(...a);const k=S.P[S.P.length-1];requestAnimationFrame(()=>requestAnimationFrame(()=>{if(S.P.includes(k))n++;}));};for(const x of S.st.B.slice())KF_SC.games.hit(S,x);S.kick();setTimeout(()=>r(n),4000);}));await shot('games');
 await p.waitForTimeout(1500);const kf=await p.evaluate(()=>JSON.parse(localStorage['ufuq-kf']).p.slice().sort().join());
 say(look+': المشاهد مرسومة، والألعاب النارية تنفجر، والقطع القديمة باقية ومعها الجديدة',d.dr==='object'&&!d.img&&d.svg===10&&fw>=3&&kf==='games,saudi,topic'||{d,fw,kf});
 await p.goto(U+'/index.html#home');await p.reload();await p.waitForSelector('.kf-slots .on');const on=await p.locator('.kf-slots .on').count();say(look+': الشريط فيه 3 نجوم بعد الرجوع',on===3||on);
 await p.goto(U+'/sky/');await p.waitForFunction(()=>window.__p&&__p.mode==='sky'&&!__p.busy);await p.waitForTimeout(500);
 const s=await p.evaluate(ids=>({n:__p.STARS.length,ls:localStorage['ufuq-sky'],lit:__p.S.lit,nm:__p.S.nm,own:__p.S.own,P:ids.map(i=>__p.STARS[i].P[0]),lands:__p.LANDS.map(L=>[L.k,L.n])}),OLD.ids);
 const mv=s.P.reduce((m,q,i)=>Math.max(m,Math.hypot(...q.map((v,k)=>v-OLD.P[i][k]))),0),a=JSON.parse(s.ls),o=JSON.parse(OLD.ls);
 say(look+': نجمة الزائر وكوكبته كما كانت، وفي مكانها',s.n===1024&&s.lit===1&&JSON.stringify(s.nm)===JSON.stringify(o.nm)&&JSON.stringify(s.own)===JSON.stringify(o.own)&&JSON.stringify(a.took)===JSON.stringify(o.took)&&mv<.001||{n:s.n,lit:s.lit,nm:s.nm,own:s.own,mv});
 say(look+': الدول بأعدادها',JSON.stringify(s.lands)===JSON.stringify([['السعودية',551],['مصر',112],['فلسطين',68],['الجزائر',53],['العراق',39],['ليبيا',34],['دول ثانية',167]])||s.lands);
 await shot('sky');await p.click('#s-g');await p.waitForTimeout(2600);await shot('lands');}catch(e){await shot('stop');say(look+': توقف',e.message.split('\n')[0]);}
 say(look+': بلا أخطاء ولا ملف ناقص',!errs.length&&!http.length||[errs.slice(0,3),http.slice(0,3)]);await cx.close();}
await b.close();console.log('LIVE5 '+B+(bad?' FAIL '+bad:' OK'));process.exit(bad?1:0);})();
