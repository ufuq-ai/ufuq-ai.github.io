// متى يرتسم الصاروخ والساعة من فتحة باردة في محرك سفاري؟ متصفح جديد كل مرة، والنسختان بالتناوب
const pw=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const serve=(d,port)=>http.createServer((q,r)=>{let f=path.join(d,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.css':'text/css','.webp':'image/webp','.svg':'image/svg+xml','.json':'application/json'}[path.extname(f)]||'application/octet-stream'});r.end(b);});}).listen(port);
(async()=>{const look=process.argv[2],V={'3.21.2':['/tmp/v2',8101],'3.21.3':['/tmp/v3',8102]};for(const v in V)serve(...V[v]);
for(let i=0;i<4;i++)for(const v of i%2?['3.21.3','3.21.2']:['3.21.2','3.21.3']){const b=await pw.webkit.launch(),cx=await b.newContext({viewport:{width:390,height:780},hasTouch:true,colorScheme:'dark'}),p=await cx.newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/goatcounter|gc\.zgo/,r=>r.abort());
 await p.addInitScript(l=>{localStorage.setItem('ufuq-set',JSON.stringify({look:l,talk:false}));const T={};window.__T=T;const at=(k,c)=>{if(c&&!(k in T))T[k]=Math.round(performance.now());};let pt=0,mx=0;const F=n=>{if(pt&&n-pt>mx){mx=n-pt;T.gap=Math.round(mx);T.gapAt=Math.round(n);}pt=n;requestAnimationFrame(F);};requestAnimationFrame(F);
  setInterval(()=>{const e=document.querySelector('.kf[data-k="home"]'),q=document.querySelector('.kf-cd canvas');at('card',e);at('rocket',e&&e.S&&e.S.w&&e.S.t>0);at('clock',q&&q.width!==300);if(e&&!T.sc){T.sc=1;scrollTo(0,e.getBoundingClientRect().top+scrollY-80);}},20);},look);
 await p.goto('http://localhost:'+V[v][1]+'/index.html#home');await p.waitForTimeout(8000);
 console.log('DIAG',look,v,JSON.stringify(await p.evaluate(()=>__T)),errs.length?JSON.stringify(errs):'');await b.close();}
process.exit(0);})();
