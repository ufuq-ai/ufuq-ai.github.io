// تشخيص مؤقت: ما الذي يمنع اللمس في بطاقات الاحتفال؟
const fs=require('fs');let s=fs.readFileSync(__dirname+'/fest.js','utf8');
s=s.slice(0,s.indexOf('const parts={'));
s+=`
const at=(p,x,y)=>p.evaluate(([x,y])=>document.elementsFromPoint(x,y).slice(0,5).map(e=>e.tagName+'#'+e.id+'.'+String(e.className&&e.className.baseVal===undefined?e.className:'')).join(' > '),[x,y]);
const img=async(p,n)=>console.log('==IMG '+n+' '+(await p.screenshot({type:'jpeg',quality:45,scale:'css'})).toString('base64'));
(async()=>{await new Promise(r=>srv.listen(0,r));base='http://127.0.0.1:'+srv.address().port;b=await pw.chromium.launch();
 {const p=await open(CD-2*DAY,{look:'new'});await p.goto(base+'/index.html#home');const q=await go(p,'home');const bx=()=>p.locator(q+' canvas').first().boundingBox();
  const x=await bx();console.log('home box',JSON.stringify(x),await at(p,x.x+x.width/2,x.y+x.height*.62));await img(p,'home');
  await p.mouse.move(x.x+x.width/2,x.y+x.height*.62);await p.mouse.down();for(let i=0;i<12;i++){await p.waitForTimeout(400);console.log('  t',i*400,JSON.stringify(await p.evaluate(q=>{const S=document.querySelector(q).S;return {hold:S.st.hold,k:S.st.k,go:S.st.go,T:S.t,y:document.querySelector(q+' canvas').getBoundingClientRect().top,sy:scrollY};},q)));}
  await p.mouse.up();await img(p,'home2');
  const q2=await go(p,'topic-astronomy');for(let i=0;i<8;i++){const n=await p.locator(q2+' .kf-ui button').count();const r=await p.evaluate(q=>{const S=document.querySelector(q).S,b=document.querySelector(q+' .kf-ui button'),r=b&&b.getBoundingClientRect();return {st:JSON.stringify(S.st).slice(0,200),r:r&&[r.left,r.top,r.width,r.height],t:b&&b.textContent};},q2);console.log('topic',i,n,JSON.stringify(r),r.r?await at(p,r.r[0]+r.r[2]/2,r.r[1]+r.r[3]/2):'');if(i===0)await img(p,'topic');if(!n)break;await p.locator(q2+' .kf-ui button').first().click({force:true}).catch(e=>console.log(e.message.slice(0,300)));await p.waitForTimeout(160);}
  await p.waitForTimeout(2500);await img(p,'topic2');console.log('errs',p.errs,await p.evaluate(()=>localStorage['ufuq-kf']));await p.context().close();}
 {const p=await open(CD-2*DAY,{look:'new',w:360});await p.goto(base+'/index.html#home');await go(p,'about');await go(p,'solar','any');p.setDefaultTimeout(6000);await img(p,'w360');const r=await p.evaluate(()=>[...document.querySelectorAll('.kf-x')].map(e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height];}));console.log('x',JSON.stringify(r),await at(p,r[0][0]+r[0][2]/2,r[0][1]+r[0][3]/2));await p.locator('.kf-x').first().click().catch(e=>console.log(e.message.slice(0,1500)));await img(p,'w360b');}
 await b.close();srv.close();})();`;
fs.writeFileSync(__dirname+'/diag_run.js',s);require('./diag_run.js');
