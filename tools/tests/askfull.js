/* اختبار التغطية الكاملة لـ«اسأل أفق» (3.3): لكل معلومة ومصطلح في الموسوعة أسئلة كتبها كاتب مستقل لم يرَ بنك الصيغ،
   من نص الجواب نفسه (فصحى، عامية، اختصار، وصف بدل الاسم، أخطاء إملاء)، ومعها أسئلة ليست في الموسوعة يجب ألا يجيب عنها.
   البيانات في ask_full.json: facts = [السؤال، رقم المعلومة أو قائمة أرقام تجيبه كلها]، وout = [السؤال، "none"].
   وblind وblind_out اختبار ثانٍ أصعب لم يُضف منه شيء إلى بنك الصيغ (للرقم الصادق). البنك نفسه ai/askq.txt يُمرَّر للصفحة لأنها لا تجلبه محليًا.
   التشغيل من داخل tools/tests بعد نسخ index.html إلى site.html:  node askfull.js   (و -v لكل خطأ، و --ids لقائمة المعلومات غير المكتملة)
   يطبع: نسبة الأسئلة، وكم معلومة نجحت كل أسئلتها، والإجابات الخاطئة، والإجابة عن أسئلة خارج الموسوعة. */
const {chromium}=require('playwright');
const path=require('path'),fs=require('fs');
const verbose=process.argv.includes('-v'),ids=process.argv.includes('--ids');
const file=process.argv.slice(2).find(a=>!a.startsWith('-'))||'site.html';
const D=JSON.parse(fs.readFileSync(path.join(__dirname,'ask_full.json'),'utf8'));
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto('file://'+path.resolve(file));await p.waitForTimeout(500);
await p.evaluate(t=>window.pqSetRaw&&pqSetRaw(t),fs.readFileSync(path.join(__dirname,'..','..','ai','askq.txt'),'utf8'));
{const f=path.join(__dirname,'..','..','ai','askm.json');if(fs.existsSync(f))await p.evaluate(t=>window.pmSetModel&&pmSetModel(JSON.parse(t)),fs.readFileSync(f,'utf8'));} // 3.4: طبقة القرار
await require('./aqload.js')(p); // 4.2: المخ الجديد
const cases=[...D.facts.map(c=>[...c,'fact']),...D.out.map(c=>[...c,'out']),...(D.blind||[]).map(c=>[...c,'blind']),...(D.blind_out||[]).map(c=>[...c,'bout']),...(D.blind2||[]).map(c=>[...c,'blind2']),...(D.blind2_out||[]).map(c=>[...c,'b2out']),...(D.train||[]).map(c=>[...c,'train']),...(D.train_out||[]).map(c=>[...c,'tout'])];
const t0=Date.now();
const res=await p.evaluate(cases=>cases.map(([q,exp,kind])=>{
  const hits=searchKB(q),pick=kbPick(hits),got=pick?pick.e.id:'none';
  const pq=hits.pq&&hits.pq.top?hits.pq.top.slice(0,2).map(h=>h.e.id+' '+h.sim.toFixed(2)+'/'+h.cq.toFixed(2)).join(' ; '):'-';
  return {q,exp,kind,got,pass:[].concat(exp).includes(got),via:pick&&pick.pq?(pick.pq.ml?'ml':'pq'):pick?'old':'-',pq,ids:typeof KB_BY_ID==='object'?Object.keys(KB_BY_ID).length:0};
}),cases);
const ms=Date.now()-t0;
await b.close();
const pct=x=>(x*100).toFixed(1);
const BF=res.filter(r=>r.kind==='blind'),BO=res.filter(r=>r.kind==='bout');
const F=res.filter(r=>r.kind==='fact'),O=res.filter(r=>r.kind==='out');
const wrong=F.filter(r=>!r.pass&&r.got!=='none'),miss=F.filter(r=>r.got==='none'),made=O.filter(r=>!r.pass);
const OK=k=>k==='out'||k==='bout'||k==='b2out'||k==='tout';
for(const r of res)if(!r.pass&&(verbose||OK(r.kind)||r.got!=='none'))console.log((OK(r.kind)?'MADE':r.got==='none'?'MISS':'WRNG'),r.q,'| expected',r.exp,'| got',r.got,'via',r.via,'| pq',r.pq);
const by={};for(const r of F){const k=[].concat(r.exp)[0];(by[k]=by[k]||{n:0,ok:0}).n++;if(r.pass)by[k].ok++;}
const ent=Object.entries(by),full=ent.filter(([,v])=>v.ok===v.n);
if(ids)console.log('incomplete:',ent.filter(([,v])=>v.ok<v.n).map(([k,v])=>k+' '+v.ok+'/'+v.n).join(', '));
console.log('\nfile: '+file+'   ('+res.length+' questions in '+ms+' ms, '+(ms/res.length).toFixed(1)+' ms each)');
console.log('FACT QUESTIONS '+(F.length-wrong.length-miss.length)+'/'+F.length+' ('+pct((F.length-wrong.length-miss.length)/F.length)+'%)  missed '+miss.length+'  wrong fact '+wrong.length);
console.log('ENTRIES WITH EVERY QUESTION ANSWERED '+full.length+'/'+ent.length);
console.log('OUT OF SCOPE declined '+(O.length-made.length)+'/'+O.length+'  answered '+made.length);
if(BF.length){const bw=BF.filter(r=>!r.pass&&r.got!=='none').length,bm=BF.filter(r=>r.got==='none').length;
  console.log('BLIND (second, harder) '+(BF.length-bw-bm)+'/'+BF.length+' ('+pct((BF.length-bw-bm)/BF.length)+'%)  missed '+bm+'  wrong '+bw+'   out declined '+BO.filter(r=>r.pass).length+'/'+BO.length);}
for(const [k,ko,nm] of [['blind2','b2out','BLIND2 (long questions, trained on since 4.2: the unseen set is aq.js)'],['train','tout','TRAIN (decision layer trained on these)']]){const A=res.filter(r=>r.kind===k),Z=res.filter(r=>r.kind===ko);if(!A.length)continue;
  const w=A.filter(r=>!r.pass&&r.got!=='none').length,m=A.filter(r=>r.got==='none').length;console.log(nm+' '+(A.length-w-m)+'/'+A.length+' ('+pct((A.length-w-m)/A.length)+'%)  missed '+m+'  wrong '+w+'   out declined '+Z.filter(r=>r.pass).length+'/'+Z.length);}
const pqn=res.filter(r=>r.via==='pq').length;console.log('picked by phrasings: '+pqn+', by the decision layer: '+res.filter(r=>r.via==='ml').length+', by the old rule: '+res.filter(r=>r.via==='old').length);
if(errs.length)console.log('ERR',errs);
})();
