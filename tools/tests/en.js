// English edition (en/index.html). Run from tools/tests after: cp ../../en/index.html en.html
// Checks every English page for Arabic left on screen (Arabic is allowed only inside [lang=ar], such as the
// Arabic name under each term), JS errors, pages wider than a phone, the hidden pages, the glossary tools,
// and (stage 2) the questions under each topic: all of them in English, each with its source, and the share picture.
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const log=[];const base='file://'+process.cwd()+'/en.html';
const p=await b.newPage({viewport:{width:390,height:844},colorScheme:'light'});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
let away=false;p.on('pageerror',e=>{if(!away)log.push('JS ERROR: '+e.message);});  // away: on the Arabic page (a folder listing in file:)
const t=async(name,fn)=>{try{const r=await fn();log.push((r===true?'ok   ':'FAIL ')+name+(r===true?'':' -> '+JSON.stringify(r)));}catch(e){log.push('EXC  '+name+' -> '+e.message.split('\n')[0]);}};
// visible text with Arabic letters, outside [lang=ar]; also titles, labels and placeholders of visible elements
const arabicLeft=()=>p.evaluate(()=>{const AR=/[؀-ۿ]/,out=[];
  const vis=e=>{for(let x=e;x&&x!==document;x=x.parentElement){if(x.hidden)return false;const cs=getComputedStyle(x);if(cs.display==='none'||cs.visibility==='hidden')return false;}return true;};
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
  while((n=w.nextNode())){const e=n.parentElement;if(!AR.test(n.data)||!e||e.closest('[lang=ar],script,style'))continue;if(vis(e))out.push(n.data.trim().slice(0,60));}
  document.querySelectorAll('[title],[aria-label],[placeholder]').forEach(e=>{if(e.closest('[lang=ar]')||!vis(e))return;['title','aria-label','placeholder'].forEach(a=>{const v=e.getAttribute(a);if(v&&AR.test(v))out.push(a+': '+v.slice(0,60));});});
  if(AR.test(document.title))out.push('title: '+document.title);
  return out;});
const fits=()=>p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1||document.documentElement.scrollWidth);
const page=async h=>{await p.goto('about:blank');await p.goto(base+h);await p.waitForTimeout(250);};  // a fresh load every time
const clean=async()=>{const a=await arabicLeft();return a.length?a.slice(0,8):true;};

await page('');
await t('home: lang en, ltr',async()=>await p.evaluate(()=>document.documentElement.lang==='en'&&document.documentElement.dir==='ltr'&&getComputedStyle(document.body).direction==='ltr'));
await t('home: search engines may show it, with its Arabic sister page',async()=>await p.evaluate(()=>!document.querySelector('meta[name=robots]')&&document.querySelector('link[rel=canonical]').href==='https://ufuq-ai.github.io/en/'&&
  [...document.querySelectorAll('link[rel=alternate][hreflang]')].map(l=>l.hreflang+'='+l.href).join(' ')==='ar=https://ufuq-ai.github.io/ en=https://ufuq-ai.github.io/en/ x-default=https://ufuq-ai.github.io/'));
await t('home: link preview in English, with its own picture (og-en.jpg, 1200x630)',async()=>{const m=await p.evaluate(()=>{const g=n=>(document.querySelector('meta[property="og:'+n+'"]')||{}).content||'';
  return {ok:g('url')==='https://ufuq-ai.github.io/en/'&&g('locale')==='en_US'&&g('image')==='https://ufuq-ai.github.io/og-en.jpg'&&g('image:width')==='1200'&&g('image:height')==='630'&&!!document.querySelector('meta[name="twitter:card"]'),
  txt:['title','description','image:alt','site_name'].map(g)};});
  const fs=require('fs'),path=require('path'),f=path.join(__dirname,'..','..','og-en.jpg');if(!fs.existsSync(f))return 'og-en.jpg missing';
  const b=fs.readFileSync(f);let i=2,w=0,h=0;while(i<b.length&&b[i]===0xFF){const k=b[i+1],L=b.readUInt16BE(i+2);if(k>=0xC0&&k<=0xC3){h=b.readUInt16BE(i+5);w=b.readUInt16BE(i+7);break;}i+=2+L;}
  return (m.ok&&m.txt.every(x=>x&&!/[؀-ۿ]/.test(x))&&b[0]===0xFF&&b[1]===0xD8&&w===1200&&h===630)||JSON.stringify({m,w,h});});
await t('home: title',async()=>(await p.title())==='AI Horizon'||await p.title());
await t('home: no Arabic on screen',clean);
await t('home: fits the phone',fits);
await t('home: eight topics',async()=>await p.locator('.topics .topic').count()===8);
await t('home: term of the day has its Arabic name marked',async()=>await p.locator('#en-term .en[lang=ar]').count()===1);
await t('home: another term changes it',async()=>{const a=await p.textContent('#en-term h3');await p.click('#en-term button');return (await p.textContent('#en-term h3'))!==a});
await t('home: term link opens it in the glossary',async()=>{await p.click('#en-term a');await p.waitForTimeout(400);const h=await p.textContent('#en-term h3').catch(()=>null);
  return (await p.evaluate(()=>location.hash))==='#glossary'&&await p.locator('.term.flash').count()===1});
await t('menu: only the English pages',async()=>{const r=await p.$$eval('.links a:not([hidden])',a=>a.map(x=>x.dataset.r).join(','));return r==='home,glossary,about'||r});
await t('assistant hidden',async()=>await p.locator('#fab').isHidden()&&await p.locator('#drawer').isHidden());
await page('#home');
// the one check that fails while a fact waits for its translation (the build lists it as «left out of English»); every other check passes either way
await t('every fact is in English (the build left none out)',async()=>{const r=await p.evaluate(()=>[KN,EN_AR_FACTS]);return r[0]===r[1]||r});
await t('home: the facts count',async()=>{const [kn,n]=await p.evaluate(()=>[KN,EN_AR_FACTS]),b=await p.textContent('#hero-stats b'),pv=await p.textContent('.en-pv');
  return kn>=300&&b===String(kn)&&pv.includes(kn>=n?'all '+kn+' sourced facts':kn+' of the '+n+' sourced facts')||[kn,n,b,pv]});
await t('home: each topic card counts its questions',async()=>{const c=await p.$$eval('.topics .topic .cnt',x=>x.map(e=>e.textContent));const kn=await p.evaluate(()=>KN);
  const sum=c.reduce((a,x)=>a+Number((/(\d+)(?: questions?)?$/.exec(x)||[0,0])[1]),0);return c.length===8&&c.every(x=>/^(\d+ questions|1 question|Read \d+ of \d+)$/.test(x))&&sum===kn||[c,sum]});

for(const s of ['astronomy','galaxies','planets','blackholes','astrophysics','exploration','phenomena','ai']){
  await page('#topic-'+s);
  await t('topic '+s+': no Arabic on screen',clean);
  await t('topic '+s+': fits the phone',fits);
  await t('topic '+s+': Arabic name marked',async()=>await p.locator('.page-head .en[lang=ar]').count()===1);
  await t('topic '+s+': questions listed + still in Arabic = the Arabic count',async()=>{const n=await p.locator('.qlist details.q').count(),N=await p.evaluate(id=>EN_AR_Q[id],s);
    const note=await p.locator('.en-later p').count()?await p.textContent('.en-later p'):'',m=/^(One|\d+) more questions? (?:is|are) still only in the Arabic edition/.exec(note)||/^This topic has (\d+) questions/.exec(note);
    const rest=m?(m[1]==='One'?1:+m[1]):0,link=await p.locator('.en-later a[href="../#topic-'+s+'"]').count();
    return N>0&&n+rest===N&&link===(rest?1:0)&&!!note===rest>0||[n,rest,N,note]});
  await t('topic '+s+': every answer open: no Arabic, fits the phone',async()=>{await p.evaluate(()=>document.querySelectorAll('.qlist details.q').forEach(d=>{d.hidden=false;d.open=true;}));
    await p.waitForTimeout(150);const a=await clean();return a===true?await fits():a});
  await t('topic '+s+': every answer has its source link',async()=>{const bad=await p.$$eval('.qlist details.q',ds=>ds.filter(d=>{const a=d.querySelector('.meta a.src-link');
    return !(a&&/^https?:\/\/\S+$/.test(a.getAttribute('href'))&&/^Source: \S/.test(a.textContent));}).map(d=>d.dataset.id));
    return bad.length===0||(s==='ai'&&bad.join()==='K187')||bad});  // K187 is about the site itself, with no source in Arabic either
  await t('topic '+s+': answer tags in English',async()=>{const tags=await p.$$eval('.qlist .meta .tag',x=>x.map(e=>e.textContent));return tags.every(x=>/^(Estimate|Inference|Open question)$/.test(x))||tags});
  await t('topic '+s+': no charts, jokes or assistant links yet',async()=>await p.locator('.qlist figure.chart,.qlist .fun-x').count()===0&&await p.locator('.qlist .ai-only:visible').count()===0);
  await t('topic '+s+': no links to pages that are not in English',async()=>{const bad=await p.$$eval('#view a[href^="#"]',a=>a.map(x=>x.getAttribute('href')).filter(h=>!/^#(home|about|glossary|topic-[a-z]+|k-[KG]\d+)$/.test(h)));return bad.length?bad:true});
}
// the questions: the first ten, «Show all», the search box, a fact's own address, the share picture
await page('#topic-planets');
const FK=await p.evaluate(()=>{const x=KQ.filter(e=>e.c==='galaxies');return x[Math.min(2,x.length-1)].id;});
await t('questions: ten shown, then all',async()=>{const v=()=>p.$$eval('.qlist details.q',d=>d.filter(x=>!x.hidden).length);const a=await v(),N=await p.evaluate(()=>KQ.filter(e=>e.c==='planets').length);
  const btn=p.locator('.qs button',{hasText:'Show all the questions'}),label=await btn.textContent();await btn.click();const b2=await v();
  return a===10&&label==='Show all the questions ('+N+')'&&b2===N||[a,label,b2,N]});
await t('questions: progress line',async()=>/^You have read \d+ of \d+\. Open any question to read its answer and its source\.$/.test(await p.textContent('.qs > p.muted'))||await p.textContent('.qs > p.muted'));
await t('questions: search in English, any letter case',async()=>{const [k,w]=await p.evaluate(()=>{const e=KQ.filter(x=>x.c==='planets')[1];
    return [e.id,e.t.replace(/[^A-Za-z ]/g,' ').split(/\s+/).sort((a,b)=>b.length-a.length)[0]];});  // the longest word of a question, typed in capitals
  await p.fill('#q-filter',w.toUpperCase());await p.waitForTimeout(50);const ids=await p.$$eval('.qlist details.q',d=>d.filter(x=>!x.hidden).map(x=>x.dataset.id));
  const all=await p.evaluate(([ids,w])=>ids.every(i=>{const e=KB_BY_ID[i];return (e.t+' '+e.k+' '+e.a).toLowerCase().includes(w.toLowerCase());}),[ids,w]);
  return ids.includes(k)&&all||[w,ids]});
await t('questions: search placeholder',async()=>(await p.getAttribute('#q-filter','placeholder'))==='Search the questions in this topic…');
await t('questions: nothing found',async()=>{await p.fill('#q-filter','qqqq');await p.waitForTimeout(50);const m=p.locator('.qlist + p.muted');
  return await m.isVisible()&&(await m.textContent())==='No question in this topic has these words. Try other words.'});
await t('questions: opening one counts it as read',async()=>{await p.evaluate(()=>localStorage.removeItem('ufuq-read'));await page('#topic-galaxies');const n0=await p.evaluate(()=>readIn('galaxies'));await p.click('.qlist details.q:not([open]) summary');await p.waitForTimeout(100);
  return await p.evaluate(()=>readIn('galaxies'))===n0+1&&new RegExp('^You have read '+(n0+1)+' of ').test(await p.textContent('.qs > p.muted'))});
await t('questions: «Report a mistake» stays hidden, as in the Arabic edition',async()=>await p.locator('.qlist button:has-text("Report a mistake")').count()===0);
await t('fact address opens its answer',async()=>{await page('#k-'+FK);await p.waitForTimeout(300);return await p.evaluate(k=>{const d=document.querySelector('details[data-id='+k+']'),r=d&&d.getBoundingClientRect();
  const ok=location.hash==='#topic-'+KB_BY_ID[k].c&&!!d&&d.open&&!d.hidden&&r.top>=0&&r.top<innerHeight;
  return ok||{k,hash:location.hash,topic:KB_BY_ID[k].c,found:!!d,open:!!d&&d.open,hidden:!!d&&d.hidden,top:r&&Math.round(r.top),h:innerHeight,y:Math.round(scrollY),doc:document.documentElement.scrollHeight};},FK)});
await t('fact address deep in a long list (#k-K1 to the last)',async()=>{const ids=await p.evaluate(()=>{const x=KQ.filter(e=>e.c==='exploration');return [x[0].id,x[x.length-1].id];});
  for(const k of ids){await page('#k-'+k);await p.waitForTimeout(300);const ok=await p.evaluate(k=>{const d=document.querySelector('details[data-id='+k+']'),r=d&&d.getBoundingClientRect();return !!d&&d.open&&!d.hidden&&r.top>=0&&r.top<innerHeight;},k);if(!ok)return k;}return true});
await t('share button in English',async()=>{await page('#k-'+FK);const b='details[data-id='+FK+'] .share-btn';return (await p.getAttribute(b,'aria-label'))==='Share this fact as a picture'&&(await p.textContent(b))==='Share'});
await t('share picture: drawn in English, left to right',async()=>await p.evaluate(async k=>{const c=await factCard(KB_BY_ID[k]);return c.width===1080&&c.height===1350&&c.toDataURL('image/png').length>50000&&factLink(KB_BY_ID[k])===SITE+'en/#k-'+k;},FK));
await t('share picture: a long question and a long source still fit',async()=>await p.evaluate(async()=>{const e=KQ.reduce((a,b)=>(b.t+b.a+b.src).length>(a.t+a.a+a.src).length?b:a);const c=await factCard(e);return c.width===1080||e.id;}));
await page('#topic-planets');
await t('topic: in-depth level',async()=>{await p.click('.art-bar .seg button:nth-child(2)');return (await p.locator('.art-body p').count())>=3&&!/[؀-ۿ]/.test(await p.textContent('.art-body'))});
await t('topic: level remembered',async()=>{await page('#topic-galaxies');return await p.getAttribute('.art-bar .seg button:nth-child(2)','aria-pressed')==='true'});
await t('topic: tags in English',async()=>{const tags=await p.$$eval('.facts .tag',x=>x.map(e=>e.textContent));return tags.length>0&&tags.every(x=>/^(Estimate|Inference|Open question)$/.test(x))||tags});
await t('topic: estimate tag styled',async()=>await p.locator('.facts .tag.est').count()>0);
await t('topic: pager next',async()=>{await p.click('.pager a.next');await p.waitForTimeout(200);return (await p.evaluate(()=>location.hash))==='#topic-planets'});

await page('#glossary');
await t('glossary: no Arabic on screen',clean);
await t('glossary: fits the phone',fits);
await t('glossary: all terms + term of the day',async()=>{await p.click('.g-all');const n=await p.locator('.term').count(),N=await p.evaluate(()=>TERMS.length);return n===N+1||[n,N]});
await t('glossary: sorted A to Z',async()=>{const a=await p.$$eval('.term:not(.g-spot) h3',x=>x.map(e=>e.textContent));const s=[...a].sort((x,y)=>x.localeCompare(y,'en'));return a.join('|')===s.join('|')||a.slice(0,5)});
await t('glossary: Arabic names marked',async()=>await p.evaluate(()=>[...document.querySelectorAll('.term .en')].every(e=>e.lang==='ar'&&e.dir==='rtl')));
await t('glossary: letters A to Z',async()=>{const l=await p.$$eval('.g-letters button',x=>x.slice(1).map(e=>e.textContent).join(''));return /^[A-Z]+$/.test(l)||l});
await t('glossary: search english',async()=>{await p.fill('#gloss-q','redshift');await p.waitForTimeout(50);return await p.locator('.term').count()===1});
await t('glossary: search arabic',async()=>{await p.fill('#gloss-q','سديم');await p.waitForTimeout(50);return await p.locator('.term').count()===1});
await t('glossary: none',async()=>{await p.fill('#gloss-q','qqq');await p.waitForTimeout(50);return (await p.textContent('.terms p.muted'))==='No term by that name yet. Try another word.'});
await t('glossary: letter filter',async()=>{await p.fill('#gloss-q','');await p.click('.g-letters button:has-text("Q")');const a=await p.$$eval('.term h3',x=>x.map(e=>e.textContent));return a.length>0&&a.every(x=>x[0]==='Q')||a});
await t('glossary: count line',async()=>/^\d+ terms?$/.test(await p.textContent('.g-count'))||await p.textContent('.g-count'));
await page('#glossary');await p.click('.g-all');
await t('glossary: links between terms',async()=>{const n=await p.locator('.term .g-x').count();return n>=40||n});
await t('glossary: plural links ("galaxies")',async()=>await p.evaluate(()=>[...document.querySelectorAll('.term .g-x')].some(b=>/^galaxies$/i.test(b.textContent))));
await t('glossary: a link jumps to its term',async()=>{const b=p.locator('.term:not(.g-spot) .g-x').first();const name=(await b.getAttribute('title')).replace(/^Show the term “|”$/g,'');await b.click();await p.waitForTimeout(500);
  return (await p.locator('.term.flash h3').textContent())===name});
await t('glossary: «In the encyclopedia» opens the answer',async()=>{const n=await p.locator('.term:not(.g-spot) .g-rel .link-btn').count();if(n<40)return n;
  const b=p.locator('.term:not(.g-spot) .g-rel .link-btn').first(),q=await b.textContent();await b.click();await p.waitForTimeout(500);
  const ok=await p.evaluate(q=>{const d=[...document.querySelectorAll('.qlist details.q')].find(x=>x.querySelector('summary').textContent===q);return /^#topic-/.test(location.hash)&&!!d&&d.open;},q);
  await page('#glossary');return ok||q});
await t('glossary: no ask button',async()=>await p.locator('.term .g-act .link-btn:not(.tts-only)').count()===0);
await t('glossary: flashcards',async()=>{await p.click('.g-tools .seg button:nth-child(2)');await p.waitForTimeout(100);const a=await clean();if(a!==true)return a;
  await p.click('.g-fc .btn-accent');const b2=await clean();if(b2!==true)return b2;return await p.locator('.g-card p').count()===1});
await t('glossary: flashcards round to the end',async()=>{for(let i=0;i<60;i++){const y=p.locator('.g-fc-row .btn-accent').first();if(!(await y.count()))break;const tx=await y.textContent();if(/Review|New/.test(tx))break;await y.click();await p.waitForTimeout(20);}
  return /Round complete/.test(await p.textContent('.g-fc'))&&await clean()});
await t('glossary: matching game in English',async()=>{await p.click('.g-tools .seg button:nth-child(3)');await p.waitForTimeout(100);return await clean()});
// each hint must hide its own term. Another term of the round may appear in it (like “orbits” in the hint of “satellite”
// when “orbit” is in the same round): that is a fair distractor, not the answer, and the game does not hide it
await t('glossary: each matching hint hides its own term',async()=>p.evaluate(()=>{const bad=[...document.querySelectorAll('.g-mt')].map(b=>{
  const term=b.textContent.toLowerCase().replace(/\s*\(.*\)$/,''),h=document.querySelector('.g-md[data-k="'+b.dataset.k+'"]');
  return !h?term+': no hint':h.textContent.toLowerCase().includes(term)?term+' <- '+h.textContent:'';}).filter(Boolean);return bad.length===0||bad;}));
await t('glossary: matching game solved',async()=>{const k=await p.locator('.g-mt').count();for(let i=0;i<k;i++){await p.click('.g-mt[data-k="'+i+'"]');await p.click('.g-md[data-k="'+i+'"]');}
  await p.waitForTimeout(100);return /Well done!/.test(await p.textContent('.g-mdone'))&&await clean()});
await t('glossary: fits after the games',fits);

await page('#about');
await t('about: no Arabic on screen',clean);
await t('about: fits the phone',fits);
await t('about: rights and built cards',async()=>await p.locator('#rights').count()===1&&await p.locator('#built').count()===1);
await t('footer: terms link scrolls to the rights',async()=>{await page('#home');await p.click('#rights-link');await p.waitForTimeout(500);return (await p.evaluate(()=>location.hash))==='#about'&&(await p.evaluate(()=>document.getElementById('rights').getBoundingClientRect().top))<300});
await t('footer: version line, no link',async()=>{const v=await p.textContent('.foot .ver');return /^Version \d+(\.\d+)+ · Updated \d{1,2} [A-Z][a-z]+ \d{4}$/.test(v.trim())&&await p.locator('a[href="#changelog"]').count()===0||v});
await t('footer and rights: team names in English',async()=>{await page('#about');return await p.evaluate(()=>{const b=[...document.querySelectorAll('.foot .team b')],n='Khalid Yazid Al-Anazi and Turki Abdulkareem Al-Dughaiman';
  return b.map(e=>e.textContent).join(' and ')===n&&b.every(e=>!e.lang)&&document.querySelector('.foot .copy').textContent.includes('© 2026 '+n+'.')&&document.getElementById('rights').textContent.includes('© 2026 '+n+'.');})});

// pages that are not in English yet open the home page
for(const h of ['#tools','#lab','#quiz','#saudi','#rocket','#build','#sky','#solar','#changelog','#myths','#path','#birthstar','#vault','#students','#teachers','#panel','#khalid','#turki','#k-K9999','#nonsense']){
  await t('hidden '+h+' → home',async()=>{await page(h);return (await p.evaluate(()=>location.hash))==='#home'&&await p.locator('.hero h1').textContent()==='AI Horizon'});
}
await t('glossary deep link',async()=>{await page('#k-G9');await p.waitForTimeout(300);return (await p.evaluate(()=>location.hash))==='#glossary'&&/Redshift/.test(await p.textContent('.term.flash h3'))});

// settings
await page('#home');
await t('settings: no Arabic except the Arabic button',async()=>{await p.click('#set-open');await p.waitForTimeout(150);return await clean()});
await t('settings: only the rows that work in English',async()=>{const v=await p.$$eval('#settings .set-row',r=>r.filter(x=>!x.hidden).map(x=>x.querySelector('b,label').textContent));
  return v.join('|')==='Site language|Appearance|Text size|Explanation level|AI Horizon talks to you 💬|Red night mode|Clear my data'||v});
await t('settings: language row of this edition (English pressed, no «English» button of the Arabic page)',async()=>{const r=await p.evaluate(()=>[...document.querySelectorAll('#set-lang button')].map(x=>x.textContent+':'+x.getAttribute('aria-pressed')).join(','));
  return r==='English:true,العربية:false'&&await p.locator('#set-lang-en').count()===0||r});
await t('settings: theme dark',async()=>{await p.click('#set-theme button:has-text("Dark")');return await p.evaluate(()=>document.documentElement.dataset.theme==='dark')});
await t('settings: level switch',async()=>{await p.click('#set-lv button[data-v="deep"]');return await p.evaluate(()=>store.get("ufuq-level")==='deep')});
await t('settings: clear asks first',async()=>{await p.click('#set-clear');return (await p.textContent('#set-clear'))==='Sure? Press again'});
await t('settings: Arabic button goes to the Arabic page',async()=>{await p.click('#set-x');await page('#topic-ai');await p.click('#set-open');
  away=true;await p.click('#set-lang-ar');await p.waitForTimeout(300);const u=p.url();await page('#home');away=false;return /\/tools\/#topic-ai$/.test(u)||u});
await page('#home');
await t('dark home: no Arabic, fits',async()=>{const a=await clean();return a===true?await fits():a});
await t('eggs quiet: brand tapped 5 times',async()=>{for(let i=0;i<5;i++)await p.click('.brand');await p.waitForTimeout(300);return await p.locator('.egg,.egg-fx').count()===0&&await clean()});

// «AI Horizon talks to you» (1.14): the lines, the tab title and the privacy line are English too
await t('talk: every line is in English',async()=>p.evaluate(()=>{const a=JSON.stringify(FW_T);return !/[؀-ۿ]/.test(a)&&FW_T.who==='AI Horizon'||a.slice(0,200);}));
await t('talk: the tenth visit, said in English, and the tab title when you leave',async()=>{const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Riyadh'});const q=await c.newPage();
  await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (talk): '+e.message));
  await q.addInitScript(()=>{if(!sessionStorage.getItem('fw-init')){sessionStorage.setItem('fw-init','1');localStorage.setItem('ufuq-visits','9');}});
  await q.clock.install({time:new Date('2026-12-07T12:00:00+03:00')});await q.goto(base);await q.waitForTimeout(300);await q.clock.runFor(3000);await q.waitForTimeout(60);
  const x=await q.evaluate(()=>(document.querySelector('.fw')||{}).textContent||'');
  await q.evaluate(()=>{Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>'hidden'});document.dispatchEvent(new Event('visibilitychange'));});
  const tt=await q.title();await c.close();return x==='AI Horizon: Your tenth visit! We’re starting to think you love space more than we do.'&&tt==='🌙 AI Horizon is waiting…'||{x,tt};});
// 3.6: the living tab title: every name the tab takes in all its rounds, all in English; 3.7: its faces, its secrets and the after-midnight line too
await t('tab: the living title is in English (3.6, 3.7)',async()=>{const run=async(time,ms)=>{const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Riyadh'});const q=await c.newPage();
  await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (tab): '+e.message));await q.addInitScript(()=>{Math.random=()=>.99;});
  await q.clock.install({time:new Date(time)});await q.goto(base);await q.waitForTimeout(300);
  await q.evaluate(()=>{window.__tab=[];new MutationObserver(m=>m.forEach(r=>r.addedNodes.forEach(n=>__tab.push(n.data)))).observe(document.querySelector('title'),{childList:true});});
  await q.clock.runFor(ms);await q.waitForTimeout(60);const a=await q.evaluate(()=>__tab);await c.close();return a;};
  const a=await run('2026-12-07T12:00:00+03:00',165000),n=await run('2026-12-08T01:30:00+03:00',40000),L='\u200e';
  return ['AI Horizon_','AI H_',L+'🌑🌒🌓🌔🌝'+L,L+'3:'+L,L+':)'+L,L+'Look up ✨'+L,L+':('+L,L+'🌚'+L,L+'i see you :)'+L].every(x=>a.includes(x))&&a.some(x=>/^\u200eTonight’s moon \S+\u200e$/.test(x)&&!x.endsWith('_'))
    &&a.some(x=>/^\u200e\d\d:\d\d:\d\d:\d\d\u200e$/.test(x))&&n.includes(L+'why are you up? :)'+L)&&![...a,...n].some(x=>/[؀-ۿ\u200f]/.test(x))||{a:a.slice(0,40),n:n.slice(0,30)};});
// 3.7.2: the five new rare ones, in English
await t('tab: the five new rare ones are in English (3.7.2)',async()=>{const r=[];for(const v of [.25,.30,.33,.37,.40]){const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Riyadh'});const q=await c.newPage();
  await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await q.addInitScript(v=>{Math.random=()=>v;},v);await q.clock.install({time:new Date('2026-12-07T12:00:00+03:00')});await q.goto(base);await q.waitForTimeout(300);
  await q.evaluate(()=>{window.__tab=[];new MutationObserver(m=>m.forEach(r=>r.addedNodes.forEach(n=>__tab.push(n.data)))).observe(document.querySelector('title'),{childList:true});});
  await q.clock.runFor(40000);await q.waitForTimeout(60);r.push(await q.evaluate(()=>__tab));await c.close();}
  const L='\u200e';return r[0].includes(L+'📀 hello from the children of planet Earth'+L)&&r[1].some(x=>/^\u200e🌍 we’ve moved [\d,]+ km\u200e$/.test(x))&&r[2].includes(L+'Sirius sees us in 2018'+L)
    &&r[3].includes(L+'where is everybody?'+L)&&r[4].includes(L+'you are here ·'+L)&&!r.flat().some(x=>/[؀-ۿ\u200f]/.test(x))||r.map(a=>a.slice(20,32));});
// 3.7.3: the Murder Drones signals, in English
await t('tab: the Murder Drones signals in English (3.7.3)',async()=>{const r=[];for(const v of [.43,.45,.57]){const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Riyadh'});const q=await c.newPage();
  await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await q.addInitScript(v=>{Math.random=()=>v;},v);await q.clock.install({time:new Date('2026-12-07T12:00:00+03:00')});await q.goto(base);await q.waitForTimeout(300);
  await q.evaluate(()=>{window.__tab=[];new MutationObserver(m=>m.forEach(r=>r.addedNodes.forEach(n=>__tab.push(n.data)))).observe(document.querySelector('title'),{childList:true});});
  await q.clock.runFor(40000);await q.waitForTimeout(60);r.push(await q.evaluate(()=>__tab));await c.close();}
  const L='\u200e';return r[0].includes(L+'>:)'+L)&&r[1].includes(L+'callback complete_'+L)&&!r[1].some(x=>x.includes('__'))&&r[2].includes(L+'📡 a signal from Copper-9'+L)
    &&!r.flat().some(x=>/[؀-ۿ\u200f]/.test(x))||r.map(a=>a.slice(20,32));});
// 1.15: a topic line and the long-absence line in English; no «on this day» line in English (its events are Arabic only), even on 17 June
await t('talk: a topic line and the long-absence line in English, and no «on this day» line',async()=>{const fw=async(time,hash,last)=>{
    const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Riyadh'});const q=await c.newPage();
    await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (talk): '+e.message));
    if(last)await q.addInitScript(l=>{if(!sessionStorage.getItem('fw-init')){sessionStorage.setItem('fw-init','1');localStorage.setItem('ufuq-fw',JSON.stringify({last:l}));}},last);
    await q.clock.install({time:new Date(time)});await q.goto(base+hash);await q.waitForTimeout(300);await q.clock.runFor(3500);await q.waitForTimeout(60);
    const x=await q.evaluate(()=>(document.querySelector('.fw')||{}).textContent||'');await c.close();return x;};
  const x=await fw('2027-06-17T12:00:00+03:00','#topic-blackholes'),y=await fw('2026-12-07T12:00:00+03:00','#glossary',Date.parse('2026-12-07T12:00:00+03:00')-40*864e5);
  return x==='AI Horizon: Step in quietly… here, not even light can escape.'&&y==='AI Horizon: You’ve been away for 40 days! While you were gone, the Earth traveled about 103 million km around the Sun.'||{x,y};});
await page('#about');
await t('talk: in the English privacy paragraph',async()=>(await p.textContent('#view')).includes('“AI Horizon talks to you” uses only your device’s clock'));

console.log(log.join('\n'));const f=log.filter(l=>!l.startsWith('ok')).length;console.log(f?`\n${f} problem(s)`:`\nall ${log.length} passed`);await b.close();})();
