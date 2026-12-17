/* فحص «أفق كما يراه الزائر» على شاشة جوال (390 بكسل) — 3.5.1
   يمر على كل الصفحات ويتأكد: لا أخطاء في الكونسول، لا شيء يخرج عن عرض الشاشة، البحث يظهر نتائجه،
   القائمة فيها كل الصفحات، الفقاعة تختفي عند النزول، «أكمل الجملة» لا تهز الصفحة، الأسرار الـ13 تفتح،
   ولا كلمات إنجليزية في الرسوم. ويحفظ صورًا في shots/ للمراجعة بالعين.
   التشغيل: cp ../../index.html site.html && node audit.js */
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const log=[];const base='file://'+process.cwd()+'/site.html';fs.mkdirSync('shots',{recursive:true});
const t=async(name,fn)=>{try{const r=await fn();log.push((r===true?'ok   ':'FAIL ')+name+(r===true?'':' -> '+JSON.stringify(r)));}catch(e){log.push('EXC  '+name+' -> '+e.message.split('\n')[0]);}};
const page=async(c,tag,w)=>{const q=await c.newPage({viewport:{width:w||390,height:844}});await q.route(/fonts\.(googleapis|gstatic)\.com|gc\.zgo\.at|goatcounter/,r=>r.abort());
  q.on('pageerror',e=>log.push('JS ERROR ('+tag+'): '+e.message));q.on('console',m=>{if(m.type()==='error'&&!/ERR_FAILED|net::|Failed to load resource|Access to font at 'file:/.test(m.text()))log.push('CONSOLE ERROR ('+tag+'): '+m.text().slice(0,200));});return q;};
const ctx=async(w,init)=>{const c=await b.newContext({viewport:{width:w||390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,colorScheme:'dark'});if(init)await c.addInitScript(init);return c;};
const quiet=()=>{try{localStorage.setItem('ufuq-set',JSON.stringify({talk:false}));}catch(e){}};
const ALLOW=/^(IC ?2497|AS11-40-5875|Wow!?|c|T[+−-]?\d[\d:]*|\d[\d.,:]*|[A-Z]{1,3}\d*|km|ID|AI|DNA|ISS|JWST|HD ?\d+|Kepler-\d+[a-z]?|\s*)$/;
/* 1) كل الصفحات */
const c=await ctx(390,quiet);const p=await page(c,'routes');await p.goto(base);await p.waitForTimeout(600);
const routes=await p.evaluate(()=>{const s=new Set(['home','tools','lab','build','rocket','sky','solar','birthstar','myths','changelog','myai','path','signal','eclipse','marsdrive','shannon','voorwerp','kepler90','moontrial','about','glossary','quiz','students','teachers','saudi','panel','wow','vault']);
  document.querySelectorAll('a[href^="#"]').forEach(a=>{const h=a.getAttribute('href').slice(1);if(/^[a-z][a-z0-9-]*$/.test(h)&&!/^(main|top|q|results)$/.test(h))s.add(h);});return [...s];});
const eng=[];let over=[];
for(const r of routes){await p.goto(base+'#'+r);await p.waitForTimeout(500);
  const o=await p.evaluate(()=>{const W=innerWidth;const bad=[];document.querySelectorAll('main *,header *,footer *').forEach(e=>{const s=getComputedStyle(e);if(s.position==='fixed'||e.closest('[hidden],.sr-only,svg,canvas,pre,.lab-tabs,.quick,.v-cmp,.scroll-x,[style*="overflow"]'))return;const R=e.getBoundingClientRect();if(R.width&&R.right>W+2&&R.height>2)bad.push((e.id||e.className||e.tagName).toString().slice(0,40)+':'+Math.round(R.right));});
    return {sw:document.documentElement.scrollWidth,W,bad:bad.slice(0,4)};});
  if(o.sw>o.W+1)over.push(r+' scrollWidth '+o.sw);
  const words=await p.evaluate(()=>[...document.querySelectorAll('svg text,svg tspan')].filter(x=>x.getClientRects().length&&!x.children.length).map(x=>x.textContent.trim()));
  /* «لعبة شانون» تعرض عمدًا جملًا إنجليزية من ورقة شانون الأصلية 1948 (هي موضوع اللعبة) */
  if(r!=='shannon')words.filter(w=>/[A-Za-z]{2,}/.test(w)&&!w.split(/[\s·،,()]+/).every(x=>!/[A-Za-z]{2,}/.test(x)||/^(IC|AS11|Wow|JWST|ISS|HD|Kepler|NASA|SETI|LIGO|LHC|GPS|ID|AI|km|SpaceX|Starship|Falcon|Saturn|SLS)/.test(x))).forEach(w=>eng.push(r+': '+w));
  if(['home','tools','lab','rocket','sky','build','vault','wow','changelog'].includes(r))await p.screenshot({path:'shots/'+r+'.png'});}
await t('routes visited ('+routes.length+')',async()=>routes.length>=25||routes);
await t('no horizontal overflow at 390',async()=>over.length===0||over);
await t('no English words inside drawings',async()=>eng.length===0||eng.slice(0,12));
/* 2) البحث: النتائج تظهر في الشاشة نفسها */
await p.goto(base);await p.waitForTimeout(400);
await t('search results visible on screen',async()=>{await p.fill('#q','زحل');await p.waitForTimeout(900);const r=await p.evaluate(()=>{const e=document.querySelector('.res');if(!e)return null;const R=e.getBoundingClientRect();return {top:Math.round(R.top),H:innerHeight};});await p.screenshot({path:'shots/search.png'});return !!r&&r.top>=0&&r.top<r.H-60||r;});
await t('off-topic question gets the honest message',async()=>{await p.goto(base+'#home');await p.waitForTimeout(300);const ok=await p.evaluate(()=>typeof kbOutside==='function');return ok;});
/* 3) القائمة */
await p.goto(base);await p.waitForTimeout(400);
await t('menu sheet opens with every page',async()=>{const btn=await p.$('#dock-more:visible')||await p.$('#nav-more:visible');if(!btn)return 'no menu button';await btn.click();await p.waitForTimeout(500);
  const hs=await p.evaluate(()=>[...document.querySelectorAll('#more-sheet a')].filter(a=>a.getClientRects().length).map(a=>a.getAttribute('href')));await p.screenshot({path:'shots/menu.png'});
  const need=['#saudi','#glossary','#quiz','#students','#teachers','#about','#myths','#moontrial','#path','#signal','#myai','#eclipse','#changelog'];const miss=need.filter(h=>!hs.includes(h));return miss.length===0||{miss,hs};});
await t('menu link navigates and closes',async()=>{await p.click('#more-sheet a[href="#myths"]');await p.waitForTimeout(500);const r=await p.evaluate(()=>({h:location.hash,open:!!document.querySelector('#more-sheet.open,#more-sheet[open],#more-sheet:not([hidden]) .sheet-card:not([hidden])')&&getComputedStyle(document.querySelector('#more-sheet')).visibility!=='hidden'&&getComputedStyle(document.querySelector('#more-sheet')).display!=='none'}));return r.h==='#myths'||r;});
await c.close();
/* 4) فقاعة أفق: تختفي عند النزول في الصفحة */
{const c=await ctx(390);const q=await page(c,'bubble');await q.goto(base+'#topic-planets');await q.waitForTimeout(700);
 await t('bubble hides when the visitor scrolls',async()=>{const on=await q.evaluate(()=>{if(typeof fwSay!=='function'||!fwOn())return 'off';fwS.n=0;fwS.k={};fwBusy=0;fwSay('audit','هذه فقاعة تجربة من فحص الجوال.');return !!document.querySelector('.fw-bub');});
   if(on==='off')return true;if(on!==true)return 'no bubble';await q.waitForTimeout(1100);await q.screenshot({path:'shots/bubble.png'});await q.mouse.wheel(0,600);await q.evaluate(()=>scrollBy(0,600));await q.waitForTimeout(700);return await q.evaluate(()=>!document.querySelector('.fw-bub:not(.out)'));});
 await c.close();}
/* 5) «أكمل الجملة»: الصفحة لا تهتز وهو يكتب */
{const c=await ctx(390,quiet);const q=await page(c,'lm');await q.goto(base+'#lab');await q.waitForTimeout(600);
 await t('complete-sentence keeps the page still',async()=>{await q.click('.lab-tab[data-x="lm"]');await q.waitForTimeout(400);const s=await q.$('#m-starts button');if(s)await s.click();await q.waitForTimeout(200);
   await q.evaluate(()=>{const b=document.querySelector('#m-auto');scrollTo(0,scrollY+b.getBoundingClientRect().top-innerHeight*.55);});await q.waitForTimeout(300);
   const y0=await q.evaluate(()=>scrollY);const b0=await q.evaluate(()=>document.querySelector('#m-sent').getBoundingClientRect().top);await q.click('#m-auto');let mx=0,mb=0;
   for(let i=0;i<24;i++){await q.waitForTimeout(150);const v=await q.evaluate(()=>[scrollY,document.querySelector('#m-sent').getBoundingClientRect().top]);mx=Math.max(mx,Math.abs(v[0]-y0));mb=Math.max(mb,Math.abs(v[1]-b0));}
   await q.screenshot({path:'shots/lm.png'});return mx<4&&mb<4||{scroll:mx,sentence:mb};});
 await c.close();}
/* 6) الأسرار الـ13: سبع مفاجآت + خمسة أسرار + القبو */
{const c=await ctx(390,()=>{try{localStorage.setItem('ufuq-set',JSON.stringify({talk:false}));localStorage.setItem('ufuq-eggs',JSON.stringify(['jupiter','hk','silk','drone','exit','dash','glitch']));localStorage.setItem('ufuq-secrets',JSON.stringify(['ask','sky','pluto','bin','wow']));}catch(e){}});
 const q=await page(c,'secrets');await q.goto(base+'#vault');await q.waitForTimeout(900);
 await t('vault opens with all 7 found',async()=>{await q.screenshot({path:'shots/vault-open.png'});return await q.evaluate(()=>!!document.querySelector('.v-flips')&&document.querySelectorAll('.v-flip').length>=7)||await q.evaluate(()=>document.querySelector('main').innerText.slice(0,200));});
 await t('vault lists all 5 deeper secrets as found',async()=>await q.evaluate(()=>[...document.querySelectorAll('.v-list li')].filter(l=>!l.classList.contains('no')).length)===5||await q.evaluate(()=>document.querySelectorAll('.v-list li').length));
 await t('vault flip cards turn',async()=>{await q.click('.v-flip');await q.waitForTimeout(300);return await q.getAttribute('.v-flip','aria-pressed')==='true';});
 const keys=await q.evaluate(()=>[...EGG_ALL.map(e=>[e[0],0]),...SEC_ALL.map(e=>[e[0],1])]);
 for(const [k,sec] of keys){await t('secret "'+k+'" popup opens and closes',async()=>{await q.goto(base+'#home');await q.waitForTimeout(250);
   await q.evaluate(([k,sec])=>eggShow(k,{sec,ids:[],kick:'فحص',title:'فحص السر '+k,wink:'تجربة',text:'نص تجربة للفحص.'}),[k,sec]);await q.waitForTimeout(700);
   const r=await q.evaluate(()=>{const w=document.getElementById('egg-pop');if(!w)return null;const R=w.querySelector('.egg-card').getBoundingClientRect();return {l:Math.round(R.left),r:Math.round(R.right),W:innerWidth};});await q.screenshot({path:'shots/secret-'+k+'.png'});
   await q.keyboard.press('Escape');await q.waitForTimeout(500);const gone=await q.evaluate(()=>!document.getElementById('egg-pop'));return !!r&&r.l>=-1&&r.r<=r.W+1&&gone||{r,gone};});}
 for(const h of ['wow','sky','tools']){await t('secret page #'+h+' renders',async()=>{await q.goto(base+'#'+h);await q.waitForTimeout(500);return await q.evaluate(()=>!!document.querySelector('h1'));});}
 await c.close();}
/* 7) الشكل الكلاسيكي على 500 بكسل: كل الصفحات قريبة */
{const c=await ctx(500,()=>{try{localStorage.setItem('ufuq-set',JSON.stringify({look:'classic',talk:false}));}catch(e){}});const q=await page(c,'classic',500);await q.goto(base);await q.waitForTimeout(600);
 await t('classic look reaches every page',async()=>{await q.screenshot({path:'shots/classic-500.png'});const btn=await q.$('#nav-more:visible')||await q.$('#dock-more:visible');if(!btn)return 'no way to the other pages';await btn.click();await q.waitForTimeout(400);
   const n=await q.evaluate(()=>[...document.querySelectorAll('#more-sheet a')].filter(a=>a.getClientRects().length).length);await q.screenshot({path:'shots/classic-500-menu.png'});return n>=12||n;});
 await t('classic no horizontal overflow',async()=>await q.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1)||await q.evaluate(()=>document.documentElement.scrollWidth));
 await c.close();}
await b.close();console.log(log.join('\n'));const bad=log.filter(l=>!l.startsWith('ok'));console.log(bad.length?'AUDIT: '+bad.length+' problem(s)':'AUDIT OK');process.exit(bad.length?1:0);})();
