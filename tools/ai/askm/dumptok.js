const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const T='/home/claude/ufuq-ai.github.io/tools/tests';
const D=JSON.parse(fs.readFileSync(path.join(T,'ask_full.json'),'utf8'));
const old=JSON.parse(fs.readFileSync(process.argv[2]||'old402.json','utf8'));
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto('file://'+path.join(T,'site.html'));await p.waitForTimeout(500);
await p.evaluate(t=>window.pqSetRaw&&pqSetRaw(t),fs.readFileSync('/home/claude/ufuq-ai.github.io/ai/askq.txt','utf8'));
const qs=[...D.facts.map(c=>c[0]),...D.out.map(c=>c[0]),...D.blind.map(c=>c[0]),...D.blind_out.map(c=>c[0]),...old.map(c=>c[0])];
const res=await p.evaluate(qs=>{const P=pqBuild();
  const ents=P.ents.map(x=>({id:x.e.id,ph:x.ph,ts:[...x.ts]}));
  const idf=Object.fromEntries(P.idf);
  const Q={};for(const q of qs){Q[q]=pqTerms(q).map(t=>({w:t.w,wt:t.wt,m:[...t.m]}));}
  return {ents,idf,Q,unk:P.unk};},qs);
await b.close();fs.writeFileSync('tok.json',JSON.stringify(res));console.log('ok',res.ents.length,Object.keys(res.Q).length);})();
