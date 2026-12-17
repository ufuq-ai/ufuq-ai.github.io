// مؤقت: صور الجوال للتحقق من 3.5 (يُحذف قبل الدمج)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();fs.mkdirSync('shots',{recursive:true});
const html=fs.readFileSync('site.html','utf8');
for(const look of ['new','classic'])for(const theme of ['light','dark']){
 const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:theme,isMobile:true,hasTouch:true});
 await c.addInitScript(s=>localStorage.setItem('ufuq-set',s),JSON.stringify({look,theme}));
 const p=await c.newPage();
 await p.goto('file://'+process.cwd()+'/site.html#changelog');await p.waitForTimeout(1200);
 await p.screenshot({path:`shots/changelog-${look}-${theme}.png`});
 await p.goto('file://'+process.cwd()+'/site.html#about');await p.waitForTimeout(1200);
 await p.evaluate(()=>{const l=[...document.querySelectorAll('li')].find(x=>x.textContent.includes('نسخة منقولة'));l&&l.scrollIntoView({block:'center'});});await p.waitForTimeout(300);
 await p.screenshot({path:`shots/privacy-${look}-${theme}.png`});
 const q=await c.newPage();await q.route('**/*',r=>{const u=new URL(r.request().url());if(u.host!=='copy.example')return r.abort();
   if(u.pathname==='/')return r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:html});
   if(u.pathname==='/en/')return r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:fs.readFileSync('en.html','utf8')});
   const f='../..'+decodeURIComponent(u.pathname);return fs.existsSync(f)&&fs.statSync(f).isFile()?r.fulfill({path:f}):r.abort();});
 await q.goto('http://copy.example/');await q.waitForTimeout(3800);await q.screenshot({path:`shots/copy-${look}-${theme}.png`});
 if(look==='new'){await q.goto('http://copy.example/en/');await q.waitForTimeout(3800);await q.screenshot({path:`shots/copy-en-${theme}.png`});}
 await c.close();}
await b.close();})();
