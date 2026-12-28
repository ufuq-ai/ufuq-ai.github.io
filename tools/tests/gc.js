/* 3.4: عدّاد GoatCounter لـ«اسأل أفق»: يتأكد أن فتح «اسأل أفق» والجواب والاعتذار ترسل أحداثها (ask-open وask-answer وask-decline)،
   وأنها لا تحمل نص السؤال. يستبدل window.goatcounter بجاسوس لأن الصفحة المحلية لا تجلب count.js.
   التشغيل من داخل tools/tests بعد نسخ index.html إلى site.html:  node gc.js */
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const file=process.argv.slice(2).find(a=>!a.startsWith('-'))||'site.html';
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto('file://'+path.resolve(file));await p.waitForTimeout(500);
await p.evaluate(t=>window.pqSetRaw&&pqSetRaw(t),fs.readFileSync(path.join(__dirname,'..','..','ai','askq.txt'),'utf8'));
{const f=path.join(__dirname,'..','..','ai','askm.json');if(fs.existsSync(f))await p.evaluate(t=>window.pmSetModel&&pmSetModel(JSON.parse(t)),fs.readFileSync(f,'utf8'));}
await require('./aqload.js')(p); // 4.2: المخ الجديد
await p.evaluate(()=>{window.__gc=[];window.goatcounter={count:o=>window.__gc.push(o)};});
const Q1='متى نشوف الشهب؟',Q2='وش عاصمة اليابان؟';
await p.evaluate(()=>openDrawer());
await p.evaluate(q=>ask(q),Q1);await p.waitForTimeout(3000);
await p.evaluate(q=>ask(q),Q2);await p.waitForTimeout(3000);
const ev=await p.evaluate(()=>window.__gc);await b.close();
const paths=ev.map(e=>e.path),txt=JSON.stringify(ev);
const ok=paths.includes('ask-open')&&paths.includes('ask-answer')&&paths.includes('ask-decline')&&ev.every(e=>e.event===true)&&!txt.includes('الشهب')&&!txt.includes('اليابان');
console.log('events:',paths.join(', '));console.log(ok?'GOATCOUNTER OK':'GOATCOUNTER FAIL');process.exitCode=ok?0:1;})();
