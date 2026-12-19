/* مؤقت (3.8): فحص «حياة نجم» على الجوال ولقطاته، وأسئلة «اسأل أفق». يُحذف قبل الدمج. */
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const ROOT=path.join(__dirname,'..','..'),OUT=path.join(ROOT,'shots');fs.mkdirSync(OUT,{recursive:true});
const base='file://'+path.join(__dirname,'site.html');
(async()=>{const b=await chromium.launch();const log=[];
const page=async(o={})=>{const c=await b.newContext({viewport:{width:o.w||390,height:o.h||844},deviceScaleFactor:2,colorScheme:o.dark?'dark':'light',isMobile:true,hasTouch:true,reducedMotion:o.still?'reduce':'no-preference'});
  await c.addInitScript(s=>{try{localStorage.setItem('ufuq-set',JSON.stringify(s));localStorage.setItem('ufuq-tour','1');}catch(e){}},o.set||{});
  const p=await c.newPage();p.on('pageerror',e=>log.push('JS ERROR '+(o.tag||'')+': '+e.message));await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());return [c,p];};
const over=p=>p.evaluate(()=>{const W=document.documentElement.clientWidth;const bad=[...document.querySelectorAll('#view *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>W+1||r.left<-1)&&!e.closest('svg')&&getComputedStyle(e).position!=='fixed';}).slice(0,5).map(e=>e.className+' '+Math.round(e.getBoundingClientRect().left)+'..'+Math.round(e.getBoundingClientRect().right));return {sw:document.documentElement.scrollWidth,W,bad};});
for(const [look,dark] of [['new',false],['new',true],['classic',false],['classic',true]]){
  const tag=look+(dark?'-dark':'-light');const [c,p]=await page({dark,set:look==='classic'?{look:'classic'}:{},tag});
  await p.goto(base+'#starlife');await p.waitForTimeout(900);
  const o=await over(p);log.push(tag+' overflow '+JSON.stringify(o));
  const st=await p.locator('.sl-st').count(),t=await p.title();log.push(tag+' stages '+st+' title '+t);
  await p.screenshot({path:path.join(OUT,'sl-'+tag+'-full.png'),fullPage:true});
  await p.click('.sl-switch button[data-p="big"]');await p.waitForTimeout(500);
  log.push(tag+' big stages '+await p.locator('.sl-st').count()+' note '+await p.textContent('#sl-pnote'));
  await p.locator('#sl-road').screenshot({path:path.join(OUT,'sl-'+tag+'-big.png')});
  for(let i=0;i<3;i++){await p.click('#slw-next');await p.waitForTimeout(1300);}
  log.push(tag+' why step4 '+await p.textContent('#slw-t'));
  await p.locator('.sl-why').screenshot({path:path.join(OUT,'sl-'+tag+'-why4.png')});
  await p.click('.sl-pre button:nth-child(2)');await p.waitForTimeout(400);
  log.push(tag+' lab giant '+await p.textContent('#sl-t')+' | '+await p.textContent('#sl-f')+' | '+await p.textContent('#sl-rv')+' | '+await p.textContent('#sl-lv'));
  await p.locator('.sl-lab').screenshot({path:path.join(OUT,'sl-'+tag+'-lab.png')});
  await p.click('.sl-pre button:nth-child(1)');await p.waitForTimeout(300);log.push(tag+' lab sun '+await p.textContent('#sl-t')+' | '+await p.textContent('#sl-f'));
  const o2=await over(p);log.push(tag+' overflow after '+JSON.stringify(o2));
  await p.goto(base+'#topic-astrophysics');await p.waitForTimeout(500);
  await p.locator('.sl-cta').screenshot({path:path.join(OUT,'sl-'+tag+'-cta.png')});
  await c.close();}
/* 360 وتقليل الحركة */
{const [c,p]=await page({w:360,still:true,tag:'360'});await p.goto(base+'#starlife');await p.waitForTimeout(700);log.push('360 overflow '+JSON.stringify(await over(p)));
 await p.screenshot({path:path.join(OUT,'sl-360-top.png')});await c.close();}
/* ديسكتوب */
{const c=await b.newContext({viewport:{width:1280,height:900}});const p=await c.newPage();await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());p.on('pageerror',e=>log.push('JS ERROR desk: '+e.message));
 await p.goto(base+'#starlife');await p.waitForTimeout(700);await p.screenshot({path:path.join(OUT,'sl-desk-full.png'),fullPage:true});await c.close();}
/* «اسأل أفق»: الأسئلة الحقيقية، وجواب بالرابط إلى الرحلة */
{const [c,p]=await page({tag:'ask'});await p.goto(base);await p.waitForTimeout(600);
 const raw=fs.readFileSync(path.join(ROOT,'ai','askq.txt'),'utf8');await p.evaluate(t=>window.pqSetRaw&&pqSetRaw(t),raw);
 {const f=path.join(ROOT,'ai','askm.json');if(fs.existsSync(f))await p.evaluate(t=>window.pmSetModel&&pmSetModel(JSON.parse(t)),fs.readFileSync(f,'utf8'));}
 const Q=["وش هي دورة حياة النجوم؟","ما دورة حياة النجم؟","في مرحلة الشيخوخة قوة الإشعاع تتغلب على قوة الجذب نحو المركز فيتمدد وتقل حرارته ليش؟","ليش العملاق الأحمر يتمدد وسطحه يبرد؟","هل العملاق الأحمر أسطع من الشمس؟","كم عمر الشمس؟","كم باقي من عمر الشمس؟","متى ينفجر منكب الجوزاء؟","ليش منكب الجوزاء خفت؟","ما مصير الشمس؟","هل ستنفجر الشمس؟","كيف ينفجر النجم الضخم؟","ما القزم الأبيض؟","كيف تولد النجوم؟","وش هو وميض الهيليوم؟","ليش النجم ما ينهار على نفسه؟","طبقات البصل في النجوم","أي النجوم تصير ثقوب سوداء؟","هل كل النجوم تعيش نفس المدة؟","ما هي الشمس وكم حجمها؟","تمام شكرا"];
 const r=await p.evaluate(Q=>Q.map(q=>{const pk=kbPick(searchKB(q));return q+' => '+(pk?pk.e.id+' «'+pk.e.t+'»':'none');}),Q);r.forEach(x=>log.push('ASK '+x));
 await p.click('#fab');await p.waitForTimeout(300);await p.fill('#ask-input','وش هي دورة حياة النجوم؟');await p.click('#send-btn');await p.waitForTimeout(5000);
 log.push('ask link '+await p.locator('#log .sl-go').count());await p.screenshot({path:path.join(OUT,'sl-ask.png')});
 if(await p.locator('#log .sl-go').count()){await p.locator('#log .sl-go').last().click();await p.waitForTimeout(800);log.push('after link hash '+await p.evaluate(()=>location.hash)+' drawer hidden '+await p.evaluate(()=>drawer.hidden));}
 await c.close();}
/* الإنجليزية */
{const [c,p]=await page({tag:'en'});await p.goto('file://'+path.join(__dirname,'en.html')+'#starlife');await p.waitForTimeout(500);log.push('en #starlife h1 '+await p.textContent('#view h1'));
 await p.goto('file://'+path.join(__dirname,'en.html')+'#topic-astrophysics');await p.waitForTimeout(500);log.push('en cta '+await p.locator('.sl-cta').count()+' slgo '+await p.locator('.sl-go').count());
 await p.goto('file://'+path.join(__dirname,'en.html')+'#k-K332');await p.waitForTimeout(500);log.push('en K332 open '+(await p.textContent('#view')).includes('Why does a star swell'));await c.close();}
console.log(log.join('\n'));fs.writeFileSync(path.join(OUT,'log.txt'),log.join('\n'));await b.close();})().catch(e=>{console.error(e);process.exit(1);});
