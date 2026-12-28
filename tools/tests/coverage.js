/* قانون أفق (17 ديسمبر 2026، من خالد): «أي معلومة جديدة تجي للموسوعة، لازم «اسأل أفق» يعرف يجاوب عليها».
   هذا الفحص يحرس القانون: يمر على كل معلومة ومصطلح في الموسوعة، ويفشل إذا وجد معلومة:
     1) ما لها صيغ أسئلة كافية في بنك الصيغ ai/askq.txt (أقل من MIN_Q صيغة)،
     2) أو لا يجيبها «اسأل أفق» حين تُسأل سؤالها الأساسي (عنوان المعلومة نفسه، وللمصطلح: «ما معنى ...؟»)،
     3) أو لا يجيبها في أقل من نصف صيغها (يعني معلومة أخرى تبتلع أسئلتها).
   ويفشل كذلك إذا كان في البنك سطر لمعلومة غير موجودة.
   الجواب الصحيح هو المعلومة نفسها، أو «توأمها»: معلومة أخرى تشرح الشيء نفسه وأقرّها مُحكِّم في ask_full.json
   (سؤال جوابه قائمة فيها الرقمان، مثل ["G7","K248"] للقزم الأبيض في القاموس وفي المقالات).
   إذا أضفت معلومة: أضف لها سطرًا في ai/askq.txt بصيغ كثيرة (فصحى وعامية واختصار)، ثم شغّل هذا الفحص.
   التشغيل من داخل tools/tests بعد نسخ index.html إلى site.html:  node coverage.js   (و -v لكل التفاصيل)
   يخرج برمز 1 عند أي فشل، فيوقف الدمج في GitHub Actions (.github/workflows/ask-coverage.yml). */
const {chromium}=require('playwright');
const path=require('path'),fs=require('fs');
const MIN_Q=10,MIN_OWN=0.5;
const verbose=process.argv.includes('-v');
const only=(process.argv.find(a=>a.startsWith('--only='))||'').slice(7).split(',').filter(Boolean); // للتجربة السريعة: --only=K324,G7
const file=process.argv.slice(2).find(a=>!a.startsWith('-'))||'site.html';
const ROOT=path.join(__dirname,'..','..');
const raw=fs.readFileSync(path.join(ROOT,'ai','askq.txt'),'utf8');
const bank={};for(const l of raw.split('\n')){const i=l.indexOf('|');if(i<1)continue;const id=l.slice(0,i).trim();(bank[id]=bank[id]||[]).push(...l.slice(i+1).split('|').map(s=>s.trim()).filter(Boolean));}
const twins={};{const D=JSON.parse(fs.readFileSync(path.join(__dirname,'ask_full.json'),'utf8'));
  for(const k of ['facts','blind','blind2','train'])for(const [,e] of D[k]||[])if(Array.isArray(e))for(const a of e)for(const b of e)if(a!==b)(twins[a]=twins[a]||new Set()).add(b);}
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto('file://'+path.resolve(file));await p.waitForTimeout(500);
await p.evaluate(t=>window.pqSetRaw&&pqSetRaw(t),raw);
{const f=path.join(ROOT,'ai','askm.json');if(fs.existsSync(f))await p.evaluate(t=>window.pmSetModel&&pmSetModel(JSON.parse(t)),fs.readFileSync(f,'utf8'));}
await require('./aqload.js')(p); // 4.2: المخ الجديد
const tw=Object.fromEntries(Object.entries(twins).map(([k,v])=>[k,[...v]]));
const t0=Date.now();
const res=await p.evaluate(([bank,tw,only])=>{const ask=q=>{const pk=kbPick(searchKB(q));return pk?pk.e.id:'none'};
  return Object.values(KB_BY_ID).filter(e=>!only.length||only.includes(e.id)).map(e=>{const okIds=[e.id,...(tw[e.id]||[])],qs=bank[e.id]||[];
    const main=e.id[0]==='G'?'ما معنى '+e.t+'؟':e.t,got=ask(main);
    const own=qs.filter(q=>okIds.includes(ask(q))).length;
    return {id:e.id,t:e.t,n:qs.length,own,main,got,mainOk:okIds.includes(got)};});},[bank,tw,only]);
const ms=Date.now()-t0;await b.close();
const ids=new Set(res.map(r=>r.id));
const noQ=res.filter(r=>r.n<MIN_Q),noMain=res.filter(r=>!r.mainOk),weak=res.filter(r=>r.n>=MIN_Q&&r.own<r.n*MIN_OWN);
const stale=only.length?[]:Object.keys(bank).filter(k=>!ids.has(k));
for(const r of noQ)console.log('FAIL قليلة الصيغ',r.id,'«'+r.t+'»',r.n+' صيغة (المطلوب '+MIN_Q+' على الأقل في ai/askq.txt)');
for(const r of noMain)console.log('FAIL لا يجيب سؤالها الأساسي',r.id,'«'+r.main+'» أجاب',r.got);
for(const r of weak)console.log('FAIL أسئلتها تروح لغيرها',r.id,'«'+r.t+'» أجاب',r.own+'/'+r.n);
for(const k of stale)console.log('FAIL سطر في البنك لمعلومة غير موجودة',k);
if(verbose)for(const r of res)console.log(r.id,r.n+' صيغة','نفسها '+r.own+'/'+r.n,'الأساسي',r.mainOk?'نعم':'لا: '+r.got);
const fails=noQ.length+noMain.length+weak.length+stale.length;
const own=res.reduce((a,r)=>a+r.own,0),tot=res.reduce((a,r)=>a+r.n,0);
console.log('\nfile: '+file+'   ('+(ms/1000).toFixed(0)+' s)');
console.log('ENTRIES '+res.length+'   main question answered '+(res.length-noMain.length)+'/'+res.length+'   own phrasings answered '+own+'/'+tot+' ('+(own/tot*100).toFixed(1)+'%)   min phrasings '+Math.min(...res.map(r=>r.n)));
{const pe=errs.filter(m=>m&&m.trim());if(pe.length)console.log('page errors (not counted):',pe);}
console.log(fails?'COVERAGE FAILED: '+fails+' problem(s). كل معلومة في الموسوعة لازم «اسأل أفق» يعرف يجاوب عليها.':'COVERAGE OK: كل معلومة في الموسوعة يجاوب عليها «اسأل أفق».');
process.exit(fails?1:0);
})().catch(e=>{console.error(e);process.exit(1);});
