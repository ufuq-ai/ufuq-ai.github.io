/* 4.2: فحصان لمخ «اسأل أفق» الجديد.
   1) الجدول: كل رقم في AQ_PLT (الرقم الكبير أول الجواب، مثل «قطر زحل: 120,536 كيلومترًا») موجود في نص معلومته نفسها.
   2) أسئلة ما تدرّب عليها أبدًا (ask_hold.txt): لا تضفها إلى بيانات التدريب، ولا تعدّل المخ على أخطائها. هي مقياس الصدق.
      إذا احتجت التدريب عليها فاكتب مجموعة جديدة أولًا.
   التشغيل من tools/tests بعد نسخ index.html إلى site.html:  node aq.js   (و -v لعرض ما أخطأ فيه) */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const MIN_RIGHT=.8,MAX_WRONG=.08,v=process.argv.includes('-v');
(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto('file://'+path.resolve('site.html'));await p.waitForTimeout(500);
await p.evaluate(t=>pqSetRaw(t),fs.readFileSync(path.join(__dirname,'..','..','ai','askq.txt'),'utf8'));await require('./aqload.js')(p);
const bad=await p.evaluate(()=>{const o=[],num=s=>(s.match(/\d[\d,.]*\d|\d/g)||[]);for(const [id,[,rows]] of Object.entries(AQ_PLT)){const e=KB_BY_ID[id];if(!e){o.push(id+' غير موجودة');continue;}
  const N=new Set(num(e.a.replace(/[\u200b-\u200f\u2060-\u2064\ufeff]/g,'')));for(const r of rows.split('|'))for(const n of num(r))if(!N.has(n))o.push(id+': '+r);}return o;});
bad.forEach(x=>console.log('FAIL رقم في الجدول ليس في نص المعلومة:',x));
const L=fs.readFileSync(path.join(__dirname,'ask_hold.txt'),'utf8').split('\n').filter(l=>/^[A-Z]\|/.test(l)).map(l=>{const [k,ids,...r]=l.split('|'),t=r.join('|').split(' >> ');
  const f=z=>z.split(',').map(x=>x[0]==='N'?'K'+(380+ +x.slice(1)):x);
  /* D: سؤالان في سطر، وجوابهما «أول+ثاني» */
  return {k,ex:ids==='-'?[]:ids.includes('+')?ids.split('+').map(f):f(ids),two:ids.includes('+'),q:t.pop(),ctx:t[0]||null};});
const R=await p.evaluate(L=>L.map(x=>{let c=null;if(x.ctx){const a=aqUnderstand(x.ctx,null);c={n:a.n,id:a.top.id,topic:aqTopic(a.top.id,a.n)};}const r=aqUnderstand(x.q,c),t=r&&aqTwoPick(x.q,c,r);if(t)return t.both?t.R.map(z=>z.top.id):[t.R[t.one].top.id];return r&&aqAns(r)?[r.top.id]:null;}),L);
let r=0,w=0,n=0,m=0,o=0;L.forEach((x,i)=>{const g=R[i];if(x.ex.length){n++;if(!g){if(v)console.log('ASK ',x.q);}else if(x.two?g.every(i=>x.ex.some(s=>s.includes(i))):g.every(i=>x.ex.includes(i))){if(x.two&&g.length<2){if(v)console.log('HALF',x.q);}else r++;}else{w++;if(v)console.log('WRONG',x.q,'->',g);}}else{m++;if(g){o++;if(v)console.log('MADE',x.q,'->',g);}}});
console.log('UNSEEN right '+r+'/'+n+' ('+(100*r/n).toFixed(1)+'%)  wrong '+w+' ('+(100*w/n).toFixed(1)+'%)  answered with no answer in the encyclopedia '+o+'/'+m);
const f=bad.length||r/n<MIN_RIGHT||w/n>MAX_WRONG;console.log(f?'AQ FAILED':'AQ OK');await b.close();process.exit(f?1:0);
})().catch(e=>{console.error(e);process.exit(1);});
