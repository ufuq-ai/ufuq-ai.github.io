// dumps candidate features for every test question (facts, out, blind, bout, old402 if given)
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const T='/home/claude/ufuq-ai.github.io/tools/tests';
const D=JSON.parse(fs.readFileSync(path.join(T,'ask_full.json'),'utf8'));
const extra=process.argv[3]?JSON.parse(fs.readFileSync(process.argv[3],'utf8')):[];
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto('file://'+path.join(T,'site.html'));await p.waitForTimeout(500);
await p.evaluate(t=>window.pqSetRaw&&pqSetRaw(t),fs.readFileSync('/home/claude/ufuq-ai.github.io/ai/askq.txt','utf8'));
const cases=[...D.facts.map(c=>[...c,'fact']),...D.out.map(c=>[...c,'out']),...(D.blind||[]).map(c=>[...c,'blind']),...(D.blind_out||[]).map(c=>[...c,'bout']),...extra];
const res=await p.evaluate(cases=>cases.map(([q,exp,kind])=>{
  const hits=searchKB(q),pick=kbPick(hits),got=pick?pick.e.id:'none';
  const pq=pqMatch(q);const ents=typeof chatEnts==='function'?null:null;
  const old=kbPick0(hits);
  const top=pq?pq.top.map(x=>({id:x.e.id,sim:x.sim,sim0:x.sim0,cq:x.cq,cp:x.cp,tc:x.tc,blk:pqBlocked(q,x.e)})):[];
  return {q,exp,kind,got,old:old?old.e.id:null,oh:hits.slice(0,3).map(h=>h.e.id),top};
}),cases);
await b.close();fs.writeFileSync(process.argv[2]||'feat.json',JSON.stringify(res));console.log('ok',res.length);})();
