// مؤقت (يُحذف قبل الدمج): لقطات جوال لمحادثة «اسأل أفق» 3.8 بالشكلين والوضعين، وفحص الخروج عن عرض الشاشة
const {webkit,chromium,devices}=require('playwright');const path=require('path'),fs=require('fs');
const ROOT=path.join(__dirname,'..','..'),OUT=path.join(ROOT,'shots');fs.mkdirSync(OUT,{recursive:true});
const CONV=[["كم عمر الشمس","تمام شكرا"],["ما هو الثقب الأسود","وضح أكثر"],["زهقان","حلو","اي"]];
(async()=>{const report=[];
for(const [bn,bt,dev] of [["iphone",webkit,devices['iPhone 13']],["android360",chromium,{...devices['Pixel 5'],viewport:{width:360,height:740}}]])
for(const look of ["new","classic"])for(const theme of ["light","dark"]){
  const br=await bt.launch(),ctx=await br.newContext({...dev,locale:'ar',serviceWorkers:'block'});const p=await ctx.newPage();
  await p.addInitScript(([l,t])=>{localStorage.setItem('ufuq-set',JSON.stringify({look:l,theme:t}));},[look,theme]);
  await p.route(/fonts\.(googleapis|gstatic)\.com|goatcounter/,r=>r.abort());
  await p.route('https://ufuq-ai.github.io/**',r=>{const u=new URL(r.request().url());let f=path.join(ROOT,decodeURIComponent(u.pathname));if(u.pathname==='/'||!fs.existsSync(f))f=path.join(ROOT,'index.html');r.fulfill({path:f});});
  await p.goto('https://ufuq-ai.github.io/');await p.waitForTimeout(800);
  await p.evaluate(t=>window.pqSetRaw&&pqSetRaw(t),fs.readFileSync(path.join(ROOT,'ai','askq.txt'),'utf8'));
  for(let ci=0;ci<CONV.length;ci++){
    if(ci){await p.reload();await p.waitForTimeout(600);await p.evaluate(t=>window.pqSetRaw&&pqSetRaw(t),fs.readFileSync(path.join(ROOT,'ai','askq.txt'),'utf8'));}
    await p.click('#fab');await p.waitForTimeout(400);
    for(const q of CONV[ci]){await p.fill('#ask-input',q);await p.press('#ask-input','Enter');await p.waitForFunction(()=>!document.querySelector('#stop-btn')||document.querySelector('#stop-btn').hidden,null,{timeout:15000});await p.waitForTimeout(500);console.log(bn,look,theme,'Q',q,'=>',await p.evaluate(()=>{const m=[...document.querySelectorAll('#log .msg.bot')].pop();return m.innerText.slice(0,90).replace(/\s+/g,' ')+' | offer='+(CHAT.offer&&CHAT.offer.id)+' turn='+CHAT.turn+' ot='+CHAT.offerTurn;}));}
    await p.evaluate(()=>{const l=document.querySelector('#log');const m=[...l.querySelectorAll('.msg.bot')].pop();l.scrollTop=m.offsetTop-l.offsetTop-60;});await p.waitForTimeout(300);
    const ov=await p.evaluate(()=>{const W=innerWidth,bad=[];document.querySelectorAll('#drawer *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1))bad.push((e.className||e.tagName)+' in '+(e.parentElement&&e.parentElement.className)+'/'+(e.closest('details')?'details'+(e.closest('details').open?'-open':'-closed'):'')+' '+Math.round(r.left)+'..'+Math.round(r.right));});return {W,doc:document.documentElement.scrollWidth,bad:bad.slice(0,5)};});
    const f=`${bn}-${look}-${theme}-${ci}.jpg`;await p.screenshot({path:path.join(OUT,f),type:'jpeg',quality:50});
    if(bn==='iphone'||look==='new'&&theme==='light'){console.log('B64START '+f);const b=fs.readFileSync(path.join(OUT,f)).toString('base64');for(let i=0;i<b.length;i+=4000)console.log('B64 '+b.slice(i,i+4000));console.log('B64END '+f);}report.push(f+' width '+ov.W+' doc '+ov.doc+' overflow '+JSON.stringify(ov.bad));}
  await br.close();}
fs.writeFileSync(path.join(OUT,'report.txt'),report.join('\n'));console.log(report.join('\n'));})();
