// فحص الموقع الحي كزائر بعد دمج 3.20
const pw=require('playwright'),fs=require('fs');const B=process.argv[2]||'chromium',U='https://ufuq-ai.github.io';fs.mkdirSync('shots',{recursive:true});let bad=0;
const say=(n,r)=>{const ok=r===true;if(!ok)bad++;console.log((ok?'ok   ':'FAIL ')+B+' '+n+(ok?'':' -> '+JSON.stringify(r)));};
(async()=>{const b=await pw[B].launch(B==='chromium'?{args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}:{});
for(const look of ['new','classic']){const cx=await b.newContext({viewport:{width:390,height:760},hasTouch:true,colorScheme:'dark'}),p=await cx.newPage();p.setDefaultTimeout(90000);const errs=[],http=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(/GL_INVALID|INVALID_OPERATION/.test(m.text())||m.type()==='error'&&!/ReadPixels|goatcounter|Failed to load resource/.test(m.text()))errs.push(m.text().slice(0,200));});p.on('response',r=>{if(r.status()>=400&&!/goatcounter/.test(r.url()))http.push(r.status()+' '+r.url());});
 await p.route(/goatcounter|gc\.zgo/,r=>r.abort()); // لا نزيد عدد الزيارات
 await p.addInitScript(l=>{window.__Q=.3;window.__FAST=.35;try{if(!localStorage.getItem('lv')){localStorage.setItem('lv','1');localStorage.setItem('ufuq-set',JSON.stringify({look:l,talk:false}));localStorage.setItem('ufuq-me',JSON.stringify({v:1,born:1,head:2,col:1,eye:0,suit:3,acc:0,nm:[3,55],base:{}}));}}catch(_){}},look);
 try{
 await p.goto(U+'/#home');await p.waitForSelector('#sky-home a');await p.locator('#sky-home').scrollIntoViewIfNeeded();await p.waitForTimeout(1200);await p.screenshot({path:`shots/live-${B}-${look}-card.jpg`,type:'jpeg',quality:70});
 const c=await p.evaluate(()=>({v:document.body.innerText.includes('3.20')||document.documentElement.innerHTML.includes('الإصدار 3.20'),cl:document.documentElement.classList.contains('classic'),img:document.querySelector('#sky-home img').naturalWidth>0,t:document.querySelector('#sky-home a').innerText,no:document.documentElement.scrollWidth<=innerWidth}));
 say(look+': الرئيسية وبطاقة السماء',c.v&&c.cl===(look==='classic')&&c.img&&c.no&&c.t.includes('986')||c);
 await p.evaluate(()=>document.querySelector('#nav-more').click());await p.waitForTimeout(400);say(look+': بابها في المزيد',await p.locator('#more-sky').isVisible());
 await p.evaluate(()=>document.querySelector('#more-sky').click());await p.waitForURL(/\/sky\/$/);
 await p.waitForFunction(()=>document.querySelector('#spot').onclick);await p.waitForTimeout(700);await p.click('#spot',{force:true});await p.waitForSelector('#panel.on .go');await p.locator('#panel .go').click({force:true});await p.waitForSelector('#spot.hold');await p.waitForTimeout(300);
 const r=await p.locator('#spot').boundingBox();await p.mouse.move(r.x+r.width/2,r.y+r.height/2);await p.mouse.down();await p.waitForFunction(()=>__p.mode==='birth');await p.mouse.up();await p.waitForFunction(()=>window.__p&&__p.mode==='sky'&&!__p.busy);
 const s=await p.evaluate(()=>[__p.S.lit,__p.STARS.length]);say(look+': أشعلت نجمتي والسماء 986',s[0]===1&&s[1]===986||s);await p.waitForTimeout(800);await p.screenshot({path:`shots/live-${B}-${look}-sky.jpg`,type:'jpeg',quality:70});
 await p.reload();await p.waitForFunction(()=>window.__p&&__p.mode==='sky'&&!__p.busy);const a=await p.evaluate(()=>[__p.S.lit,__p.STARS.length,JSON.parse(localStorage['ufuq-sky']).lit]);say(look+': بعد إعادة الفتح النجمة محفوظة',a[0]===1&&a[1]===986&&a[2]===1||a);
 await p.goto(U+'/#home');await p.waitForSelector('#sky-home a');const t=await p.innerText('#sky-home a');say(look+': البطاقة تعرف نجمتي',t.includes('ما زالت مضيئة')||t);
 await p.goto(U+'/me/');await p.waitForTimeout(3500);await p.screenshot({path:`shots/live-${B}-${look}-me.jpg`,type:'jpeg',quality:70});const m=await p.evaluate(()=>JSON.parse(localStorage['ufuq-me']||'{}'));say(look+': الشخصية كما هي',m.born===1&&m.head===2&&m.nm[1]===55||m);
 }catch(e){say(look+': توقف',e.message.split('\n')[0]);}
 say(look+': بلا أخطاء',!errs.length&&!http.length||{errs:errs.slice(0,4),http:http.slice(0,4)});await cx.close();}
await b.close();console.log('LIVE '+B+(bad?' FAIL '+bad:' OK'));process.exit(bad?1:0);})();
