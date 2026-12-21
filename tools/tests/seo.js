/* 3.18 «أفق في نتائج البحث»: صفحات المواضيع الثابتة والقاموس (tools/seo.py) في المتصفح، بعرض جوال، في الوضعين الفاتح والغامق.
   يتأكد: لكل صفحة عنوان ووصف ورابط أصلي خاص بها، وكل معلومة من الموسوعة في صفحة موضوعها مرة واحدة بمصدرها ورابطها في أفق،
   ولا شيء يخرج عن عرض الجوال، والخطوط من مجلد fonts/، وخريطة الموقع فيها كل الصفحات. ويصوّرها في shots/.
   التشغيل من داخل tools/tests (بعد البناء):  node seo.js   (و --webkit لمحرك سفاري أيضًا) */
const pw=require('playwright');const path=require('path'),fs=require('fs');
const ROOT=path.join(__dirname,'..','..');
const shots=path.join(__dirname,'shots');fs.mkdirSync(shots,{recursive:true});
const engines=['chromium'].concat(process.argv.includes('--webkit')?['webkit']:[]);
const src=fs.readFileSync(path.join(ROOT,'tools','src','ai-horizon.html'),'utf8');
const kb=src.slice(src.indexOf('const KB_RAW = ['),src.indexOf('\n];',src.indexOf('const KB_RAW = [')));
const IDS=[...kb.matchAll(/^\["(K\d+)",\s*"([a-z]+)"/gm)].map(m=>[m[1],m[2]]);
const TOPICS=[...new Set(IDS.map(x=>x[1]))];
const PAGES=TOPICS.map(t=>'topic/'+t+'/').concat(['glossary/']);
(async()=>{let fail=0;const log=[];const t=async(name,fn)=>{try{const r=await fn();const ok=r===true;if(!ok)fail++;log.push((ok?'ok   ':'FAIL ')+name+(ok?'':' -> '+JSON.stringify(r)));}catch(e){fail++;log.push('EXC  '+name+' -> '+e.message.split('\n')[0]);}};
const sm=fs.readFileSync(path.join(ROOT,'sitemap.xml'),'utf8');
await t('sitemap has every page',async()=>PAGES.filter(p=>!sm.includes('<loc>https://ufuq-ai.github.io/'+p+'</loc>'))[0]||true);
await t('home has <noscript> links to every page',async()=>{const h=fs.readFileSync(path.join(ROOT,'index.html'),'utf8');return PAGES.filter(p=>!h.includes('href="'+p+'"'))[0]||true;});
for(const en of engines){const b=await pw[en].launch();
 for(const scheme of ['light','dark']){
  const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:en==='chromium',hasTouch:true,colorScheme:scheme,locale:'ar'});
  const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));const bad=[];p.on('requestfailed',r=>{if(!/\/fonts\//.test(r.url()))bad.push(r.url().split('/').slice(-2).join('/'));}); // الخطوط لا تُحمَّل من file:// (كما في data.js)
  const seen={},titles=new Set(),descs=new Set();
  for(const pg of PAGES){
    await p.goto('file://'+path.join(ROOT,pg,'index.html'));await p.waitForTimeout(250);
    const info=await p.evaluate(()=>({title:document.title,desc:(document.querySelector('meta[name=description]')||{}).content||'',canon:(document.querySelector('link[rel=canonical]')||{}).href||'',
      h1:(document.querySelector('h1')||{}).textContent||'',ids:[...document.querySelectorAll('article.q')].map(a=>a.id),
      links:[...document.querySelectorAll('article.q')].every(a=>a.querySelector('a[href$="#k-'+a.id+'"]')&&a.querySelector('.meta span').textContent.startsWith('المصدر')),
      over:document.documentElement.scrollWidth-innerWidth,ld:[...document.querySelectorAll('script[type="application/ld+json"]')].every(s=>{try{JSON.parse(s.textContent);return true}catch(_){return false}}),
      font:getComputedStyle(document.querySelector('h1')).fontFamily}));
    const tag=en+'/'+scheme+' '+pg;
    await t(tag+' title, description, canonical',async()=>info.title.includes('أفق الذكاء')&&!titles.has(info.title)&&info.desc.length>=60&&info.desc.length<=170&&!descs.has(info.desc)
      &&info.canon==='https://ufuq-ai.github.io/'+pg&&info.h1.length>2&&info.ld||info);
    titles.add(info.title);descs.add(info.desc);
    await t(tag+' every question links to its source and to أفق',async()=>info.links||false);
    await t(tag+' nothing wider than the phone',async()=>info.over<=0||info.over);
    await t(tag+' site fonts',async()=>/Cairo/.test(info.font)||info.font);
    for(const id of info.ids)seen[id]=(seen[id]||0)+1;
    if(pg==='topic/galaxies/'||pg==='glossary/'){const n=pg==='glossary/'?'glossary':'galaxies';await p.screenshot({path:path.join(shots,en+'-'+scheme+'-seo-'+n+'.jpg'),type:'jpeg',quality:60,scale:'css'});
      if(n==='galaxies'){await p.evaluate(()=>scrollTo(0,innerHeight*1.2));await p.waitForTimeout(100);await p.screenshot({path:path.join(shots,en+'-'+scheme+'-seo-galaxies-2.jpg'),type:'jpeg',quality:60,scale:'css'});}}
  }
  await t(en+'/'+scheme+' every fact on its topic page once',async()=>{const miss=IDS.filter(([id])=>seen[id]!==1).map(x=>x[0]);return !miss.length||miss.slice(0,10);});
  await t(en+'/'+scheme+' no errors, nothing missing',async()=>!errs.length&&!bad.length||{errs,bad});
  await ctx.close();}
 await b.close();}
console.log(log.join('\n'));console.log(fail?'SEO FAIL '+fail:'SEO OK');process.exit(fail?1:0);})();
