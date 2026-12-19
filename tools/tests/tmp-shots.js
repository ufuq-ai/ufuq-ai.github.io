// مؤقت (3.7.6): لقطات الجوال لصفحة «للطلاب» وشريط التبويبات. يُحذف قبل الدمج.
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const base='file://'+process.cwd()+'/site.html',out=process.argv[2]||'shots-x';require('fs').mkdirSync(out,{recursive:true});
const info=[];
for(const [w,h,look,scheme] of [[390,844,'classic','dark'],[390,844,'new','dark'],[360,780,'classic','light'],[390,844,'new','light'],[430,932,'classic','dark'],[768,1024,'classic','dark']]){
  const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:2,colorScheme:scheme,isMobile:w<600,hasTouch:w<600});
  await c.addInitScript(([look])=>{try{localStorage.setItem('ufuq-set',JSON.stringify({look,talk:false}));}catch(e){}},[look]);
  const q=await c.newPage();const tag=`${w}-${look}-${scheme}`;
  for(const r of ['students','home','about','saudi']){await q.goto(base+'#'+r);await q.waitForTimeout(700);
    const m=await q.evaluate(()=>{const L=document.querySelector('.links'),lr=L.getBoundingClientRect();return {W:Math.round(lr.width),shown:[...L.querySelectorAll('a')].filter(a=>a.getClientRects().length).map(a=>a.textContent.trim()+':'+Math.round(a.getBoundingClientRect().width)),over:document.documentElement.scrollWidth-innerWidth};});
    info.push(tag+' #'+r+' '+JSON.stringify(m));
    await q.screenshot({path:`${out}/${tag}-${r}-top.png`,clip:{x:0,y:0,width:w,height:110}});}
  await q.goto(base+'#students');await q.waitForTimeout(700);
  await q.evaluate(()=>{const e=document.querySelector('.st-cite');scrollTo(0,e.getBoundingClientRect().top+scrollY-200);});await q.waitForTimeout(300);
  await q.screenshot({path:`${out}/${tag}-students-cite.png`});
  if(look==='classic'&&w===390){await q.fill('#st-q','المريخ');await q.waitForTimeout(500);await q.evaluate(()=>scrollTo(0,document.querySelector('.st-res').getBoundingClientRect().top+scrollY-150));await q.waitForTimeout(200);await q.screenshot({path:`${out}/${tag}-students-search.png`});
    await q.goto(base+'#teachers');await q.waitForTimeout(600);await q.click('#tc-make');await q.waitForTimeout(400);
    await q.evaluate(()=>{const e=document.querySelector('.pr-key');scrollTo(0,e.getBoundingClientRect().top+scrollY-120);});await q.waitForTimeout(200);await q.screenshot({path:`${out}/${tag}-teachers-key.png`});}
  await c.close();}
require('fs').writeFileSync(out+'/info.txt',info.join('\n'));console.log(info.join('\n'));await b.close();})();
