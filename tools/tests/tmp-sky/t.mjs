import pw from 'playwright';import fs from 'fs';
const [,,part='a',q='.5',w='390',h='844',dpr='1']=process.argv;
const b=await pw[process.env.B].launch(process.env.B==='chromium'?{args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}:{});
const cx=await b.newContext({viewport:{width:+w,height:+h},deviceScaleFactor:+dpr,hasTouch:true,ignoreHTTPSErrors:true});const p=await cx.newPage();
p.on('console',m=>console.log('CON',m.type(),m.text().slice(0,900)));p.on('pageerror',e=>console.log('PAGEERR',e.message,(e.stack||'').slice(0,400)));
await p.addInitScript(q=>{window.__Q=q;},+q);
let n=0;const shot=async t=>{const f=`shots/${process.env.B}-${part}-${String(n++).padStart(2,'0')}-${t}.jpg`;await p.screenshot({path:f,type:'jpeg',quality:80});console.log(Date.now()%1e6,'SHOT',f);};
const W=ms=>p.waitForTimeout(ms);const E=f=>p.evaluate(f);const mode=(m,t=90000)=>p.waitForFunction(m=>__p.mode===m&&!__p.busy,m,{timeout:t});
const seed=o=>p.addInitScript(o=>{if(!localStorage.getItem('ufuq-sky-proto'))localStorage.setItem('ufuq-sky-proto',JSON.stringify(o));},{v:1,lit:1,head:3,col:0,eye:0,suit:3,acc:0,nm:[0,42],stage:2,path:0,n:1000,snd:true,sec:[],...o});
const url='file://'+process.cwd()+'/index.html';const S=(await import('./parts.mjs')).default;
try{await S[part]({p,shot,W,E,mode,seed,url,go:()=>p.goto(url,{waitUntil:'domcontentloaded'})});
console.log('overflow',await E(()=>document.documentElement.scrollWidth-innerWidth),'fps',await E(()=>new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;if(performance.now()-t>2000)r((n/2).toFixed(1));else requestAnimationFrame(f);};f();})));
}catch(e){console.log('FAILTEST',e.message.slice(0,600));await shot('fail').catch(()=>{});}
await b.close();
