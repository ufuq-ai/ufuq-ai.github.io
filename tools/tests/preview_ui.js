/* المعاينة الخاصة «قبل وبعد» لـ«اسأل أفق» (tools/preview/ask.py): السؤال يُكتب في الجديد، ثم ينتقل نفسه إلى القديم.
   node preview_ui.js <مجلد المعاينة> [--webkit] */
const {chromium,webkit}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const ROOT=path.resolve(process.argv[2]),wk=process.argv.includes('--webkit'),nm=wk?'webkit':'chrome',T={html:'text/html',js:'text/javascript',css:'text/css',json:'application/json',txt:'text/plain; charset=utf-8',svg:'image/svg+xml',png:'image/png',woff2:'font/woff2'};
const srv=http.createServer((q,r)=>{let f=path.join(ROOT,decodeURI(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);r.end();return;}r.writeHead(200,{'content-type':T[f.split('.').pop()]||'application/octet-stream'});r.end(b);});});
(async()=>{await new Promise(r=>srv.listen(0,r));let bad=0;const ok=(n,c,x)=>{if(!c)bad++;console.log((c?'PASS ':'FAIL ')+nm+' '+n+(x?' | '+x:''));};
 const b=await (wk?webkit:chromium).launch(),c=await b.newContext({viewport:{width:390,height:760},deviceScaleFactor:2,isMobile:!wk,hasTouch:true,serviceWorkers:'block'}),p=await c.newPage(),E=[];p.on('pageerror',e=>E.push(e.message));
 const shot=async n=>{await p.waitForTimeout(700);const j=await p.screenshot({type:'jpeg',quality:55,scale:'css'});console.log('==IMG pv-'+nm+'-'+n+' '+j.toString('base64'));};
 await p.goto('http://127.0.0.1:'+srv.address().port+'/');const f=k=>p.frames().find(x=>x.url().includes(k+'.html'));
 const last=async k=>{const x=f(k);await x.waitForFunction(()=>log.querySelector('.msg.user')&&!busy,null,{timeout:25000});await p.waitForTimeout(400);return x.evaluate(()=>({q:[...log.querySelectorAll('.msg.user')].pop().innerText.trim(),a:[...log.querySelectorAll('.msg.bot')].pop().innerText.replace(/\s+/g,' ').slice(0,90),n:log.querySelectorAll('.msg.user').length}));};
 await f('after').waitForFunction(()=>!document.getElementById('drawer').hidden,null,{timeout:20000});ok('الجديد يفتح على «اسأل أفق»',1);await shot('open');
 await f('after').evaluate(()=>{const i=document.getElementById('ask-input');i.value='ليش السما زرقا';document.getElementById('ask-form').requestSubmit();});
 let r=await last('after');ok('سؤال مكتوب',/زرقاء/.test(r.a),r.a);await shot('new');
 await p.click('[data-v=before]');await p.waitForFunction(()=>document.getElementById('before').getAttribute('src'));for(let i=0;i<60&&!f('before');i++)await p.waitForTimeout(100);
 r=await last('before');ok('السؤال نفسه في القديم',r.q.includes('ليش السما زرقا')&&r.n===1,r.a);await shot('old');
 await p.selectOption('#p',{index:3});r=await last('before');ok('سؤال جاهز في القديم',r.n>=2,r.q+' → '+r.a);
 await p.click('[data-v=after]');await p.waitForTimeout(1500);r=await last('after');ok('الرجوع يسأل الجديد بالمتابعة',r.n>=2,r.q+' → '+r.a);await shot('back');
 for(const k of ['after','before'])ok('لا شريط أصفر: '+k,!(await f(k).evaluate(()=>!!document.querySelector('.ufq-copy'))));
 ok('لا أخطاء',!E.length,E.join(' ; '));await b.close();srv.close();console.log(bad?'PREVIEW FAILED '+bad:'PREVIEW OK');process.exit(bad?1:0);})().catch(e=>{console.error('EXC',e);process.exit(1);});
