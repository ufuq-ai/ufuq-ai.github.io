const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));const fontMsg=m=>/\/fonts\/[\w.-]+\.woff2/.test(m.text()+' '+((m.location()||{}).url||''));p.on('console',m=>{if((m.type()==='error'||m.type()==='warning')&&!fontMsg(m))errs.push(m.type()+': '+m.text().slice(0,160))});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto('file://'+process.cwd()+'/site.html');await p.waitForTimeout(500);
const r=await p.evaluate(()=>{
 const out={};
 const ids=KB.map(e=>e.id);out.dupIds=ids.filter((x,i)=>ids.indexOf(x)!==i);
 out.counts={KB:KB.length,KQ:KQ.length,KN,TERMS:TERMS.length,QUIZ:QUIZ.length,SECRETS:(typeof SECRETS!=='undefined'?SECRETS.length:'undef')};
 out.noUrl=KQ.filter(e=>!e.url).map(e=>e.id);
 out.badCat=KB.filter(e=>!['glossary','secret',...SECTIONS.map(s=>s.id)].includes(e.c)).map(e=>e.id);
 out.badTag=KB.filter(e=>e.tag&&!['تقدير','استنتاج','سؤال مفتوح'].includes(e.tag)).map(e=>e.id+':'+e.tag);
 out.quizBadRef=QUIZ.filter(q=>!KB_BY_ID[q[4]]).map(q=>q[0]);
 out.quizBadAns=QUIZ.filter(q=>q[2]<0||q[2]>=q[1].length).map(q=>q[0]);
 out.quizDupOpts=QUIZ.filter(q=>new Set(q[1]).size!==q[1].length).map(q=>q[0]);
 out.quizLevels=[1,2,3].map(n=>QUIZ.filter(q=>q[5]===n).length);
 out.srcOrphans=Object.keys(SRC).filter(k=>!KB_BY_ID[k]);
 out.levelsMissing=SECTIONS.filter(s=>!LEVELS[s.id]||!LEVELS[s.id].easy||!LEVELS[s.id].deep).map(s=>s.id);
 const titles=KQ.map(e=>e.t);out.dupTitles=titles.filter((x,i)=>titles.indexOf(x)!==i);
 out.longA=KQ.filter(e=>e.a.length>700).map(e=>e.id+':'+e.a.length);
 out.httpLinks=KQ.filter(e=>e.url&&!e.url.startsWith('https://')).map(e=>e.id);
 out.domains=[...new Set(KQ.map(e=>{try{return new URL(e.url).hostname}catch(_){return 'BAD'}}))];
 out.secretsLeft=['foundSecret','renderSecretsBox','FAN_NOTE','HINTS','ORIGINAL_TEXT','renderObservatory'].filter(n=>{try{return typeof eval(n)!=='undefined'}catch(_){return false}});
 out.heroFacts=document.querySelector('.hero')?null:'(hero on home only)';
 out.titleTag=document.title;
 // KB IDs referenced by LEVELS / goTo not needed
 out.emptyKeywords=KQ.filter(e=>!e.k||e.k.trim().length<4).map(e=>e.id);
 // per-entry self-findability: searching its own title should return itself top-3
 out.selfMiss=KQ.filter(e=>!searchKB(e.t).slice(0,3).some(h=>h.e.id===e.id)).map(e=>e.id+' '+e.t);
 // «حقيقة أم خرافة؟»: every correction must come from an existing fact
 out.mythsBadRef=typeof MYTHS==='undefined'?[]:MYTHS.filter(m=>!KB_BY_ID[m[3]]||typeof m[1]!=='boolean'||!m[0]||!m[2]).map(m=>m[3]);
 // «طريقك إلى الفضاء»: every line must come from an existing fact
 out.pathBadRef=typeof PATH_ARABS==='undefined'?[]:[...PATH_ARABS.map(r=>r[3]),...PATH_AGENCIES.map(r=>r[2]),...PATH_NOW.map(r=>r[2])].filter(id=>!KB_BY_ID[id]);
 // «نجم يوم ميلادك»: stars sorted by distance, sane values, known colour class, and its two facts exist
 out.birthBad=typeof BS_STARS==='undefined'?[]:[...BS_STARS.filter((r,i)=>!r[0]||!r[1]||!r[2]||!(r[3]>0)||!(r[4]>=0)||typeof r[5]!=='number'||!BS_COL[r[6]]||!r[7]||(i&&r[3]<BS_STARS[i-1][3])).map(r=>r[0]||'?'),...['K312','K313'].filter(id=>!KB_BY_ID[id])];
 // «سماء الليلة»: every city has coordinates, a time zone the browser knows, and a country; the 14 Saudi cities stay first (saved choice is an index)
 out.citiesBad=typeof SK_CITIES==='undefined'?[]:[...SK_CITIES.filter(c=>{let tz=true;try{new Intl.DateTimeFormat('en',{timeZone:c[3]});}catch(_){tz=false;}return !c[0]||!(Math.abs(c[1])<=90)||!(Math.abs(c[2])<=180)||!tz||!c[4];}).map(c=>c[0]||'?'),...(SK_CITIES.slice(0,14).every(c=>c[4]==='السعودية')&&SK_CITIES[0][0]==='الرياض'&&SK_CITIES[13][0]==='سكاكا'?[]:['saudi order changed'])];
 // بيضة «November 2011»: every crew row has a year, name, status, line and an https NASA source
 out.eggBad=typeof EGG_CREW==='undefined'?[]:EGG_CREW.filter(r=>!/^\d{4}$/.test(r[0])||!r[1]||!r[2]||!r[4]||!/^https:\/\/[a-z.]*nasa\.gov\//.test(r[5])).map(r=>r[1]||'?');
 // للطلاب وللمعلمين (1.10): كل معلومة في أفكار البحوث موجودة، ولكل سؤال اختبار معلومة وقسم ومستوى
 out.studentsBad=typeof ST_IDEAS==='undefined'?['ST_IDEAS missing']:ST_IDEAS.flatMap(([c,t,ids])=>[...(SECTIONS.some(s=>s.id===c)?[]:[c]),...ids.filter(id=>!KB_BY_ID[id]||KB_BY_ID[id].c!==c&&!(KB_BY_ID[id].c)).map(id=>t+': '+id)]);
 out.teachersBad=QUIZ.filter(q=>!KB_BY_ID[q[4]]||![1,2,3].includes(q[5])||q[1].length!==4).map(q=>q[0].slice(0,30));
 // وضع المزح (1.9): كل تعليق على معلومة موجودة، بنوع معروف وطول معقول، و«من التاريخ» له مصدر خاص، والغمزات قليلة
 out.funBad=typeof FUN==='undefined'?['FUN missing']:Object.entries(FUN).flatMap(([id,a])=>a.map((f,i)=>{const e=KB_BY_ID[id],n=String(f.x||'').length,q=[];
   if(!e||e.c==='glossary')q.push('no fact');if(!FUN_T[f.t])q.push('type '+f.t);if(n<20||n>260)q.push('length '+n);
   if(f.t==='hist'&&!f.s)q.push('history needs its own source');if(f.s&&!(/^https:\/\//.test(f.s[0])&&f.s[1]))q.push('bad source');
   if(/[\u200B\u2060-\u2064]/.test(f.x))q.push('fingerprint chars');return q.length?id+'#'+i+': '+q.join(', '):null;})).filter(Boolean);
 // الغمزات (آليات القتل واستوديو قليتش) خلف ضغطة، ولا تطغى على الوضع: 40 على الأكثر
 if(typeof FUN_ALL!=='undefined'&&FUN_ALL.filter(x=>x.f.t==='wink'||x.f.t==='glitch').length>40)out.funBad.push('too many winks');
 // رسومات بيانية (1.11): كل رسم على معلومة موجودة، ويُرسم دون خطأ، وصفوف جدوله بعدد أعمدته، وروابطه https أو معلومات موجودة
 out.chartsBad=typeof CHARTS==='undefined'?['CHARTS missing']:Object.entries(CHARTS).flatMap(([id,c])=>{const q=[],e=KB_BY_ID[id];
   if(!e||e.c==='glossary')q.push('no fact');if(!c.t||!c.cols||!c.rows||!c.rows.length||typeof c.draw!=='function')q.push('missing parts');
   (c.rows||[]).forEach((r,i)=>{if(r.length!==c.cols.length)q.push('row '+i+' cells');});
   (c.src||[]).filter(x=>typeof x!=='string').forEach(x=>{const m=/^#k-([KG]\d+)$/.exec(x[1]);if(!/^https:\/\//.test(x[1])&&!(m&&KB_BY_ID[m[1]]))q.push('bad link '+x[1]);});
   try{const f=e&&chartFor(e);if(!f||!f.querySelector('svg .ch-m'))q.push('no marks');}catch(err){q.push('draw: '+err.message);}
   return q.length?[id+': '+q.join(', ')]:[];});
 // «سجل التحديثات»: the newest entry must match the footer version, entries newest first, fixes under their own release
 out.changelog=[];
 if(typeof CHANGELOG==='undefined')out.changelog.push('no CHANGELOG');else{
  const fv=((document.querySelector('.ver')||{}).textContent||'').match(/الإصدار ([0-9.]+)/),top=CHANGELOG[0];
  const newest=top.fixes&&top.fixes.length?top.fixes[0].v:top.v;
  if(!fv||fv[1]!==newest)out.changelog.push('footer '+(fv?fv[1]:'?')+' but newest changelog entry '+newest);
  const k=v=>v.split('.').map(Number).concat([0,0,0]).slice(0,3),older=(a,b)=>{const x=k(a),y=k(b);for(let i=0;i<3;i++)if(x[i]!==y[i])return x[i]<y[i];return false;};
  const seq=[];CHANGELOG.forEach(r=>{(r.fixes||[]).forEach(f=>seq.push(f.v));seq.push(r.v);});
  for(let i=1;i<seq.length;i++)if(!older(seq[i],seq[i-1]))out.changelog.push('order: '+seq[i-1]+' then '+seq[i]);
  const dt=/^\d{4}-\d{2}-\d{2}$/;
  CHANGELOG.forEach(r=>{if(!dt.test(r.date)||!r.title||!(r.items&&r.items.length))out.changelog.push('bad entry '+r.v);
   (r.fixes||[]).forEach(f=>{if(!f.v.startsWith(r.v+'.')||!dt.test(f.date)||!f.text)out.changelog.push('bad fix '+f.v+' under '+r.v);});});
 }
 return out;});
console.log(JSON.stringify(r,null,1));console.log('ERR',errs);await b.close();})();
