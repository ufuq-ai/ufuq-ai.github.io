const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const log=[];const base='file://'+process.cwd()+'/site.html';
const p=await b.newPage({viewport:{width:400,height:860},colorScheme:'light'});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
p.on('pageerror',e=>log.push('JS ERROR: '+e.message));
const t=async(name,fn)=>{try{const r=await fn();log.push((r===true?'ok   ':'FAIL ')+name+(r===true?'':' -> '+JSON.stringify(r)));}catch(e){log.push('EXC  '+name+' -> '+e.message.split('\n')[0]);}};
await p.goto(base);await p.waitForTimeout(400);
await t('typing searches at once',async()=>{await p.fill('#q','الثقوب السوداء');await p.waitForTimeout(100);return (await p.inputValue('#q')).length>0&&await p.locator('.res').count()>0||{q:await p.inputValue('#q'),res:await p.locator('.res').count()}});
await t('top result relevant',async()=>{const txt=await p.textContent('.res summary b');return /ثقب|ثقوب/.test(txt)||txt});
await t('the big question: one tap shows its answer and source in place, then one next step, eight in a row, then the topics (4.0.3)',async()=>{const c=await b.newContext({viewport:{width:390,height:700}}),q=await c.newPage();await q.goto(base);await q.waitForTimeout(400);
  const r=await q.evaluate(()=>{const out=[],y0=document.querySelector('#ask1').getBoundingClientRect().top;const n0=document.querySelectorAll('.ask1 button').length,first=document.querySelector('.ask1-q b').textContent;document.querySelector('.ask1-q').click();
    for(let i=0;i<8;i++){const a=document.querySelector('.ask1-a'),e=KB_BY_ID[ASK1[i]],nx=KB_BY_ID[ASK1[i+1]];out.push(a.querySelector('h2').textContent===e.t&&a.querySelector('p').textContent===e.a&&!!a.querySelector('a.src-link')&&a.querySelectorAll('.ask1-n').length===1&&a.querySelector('.ask1-n b').textContent===(nx?nx.t:'اختر موضوعًا واقرأ أكثر'));if(i<7)a.querySelector('.ask1-n').click();}
    return {n0,first,out:out.join(),y:Math.round(document.querySelector('#ask1').getBoundingClientRect().top-y0),read:JSON.parse(localStorage.getItem('ufuq-read')||'[]').length};});
  await q.reload();await q.waitForTimeout(400);const again=await q.textContent('.ask1-q b');await c.close();
  return r.n0===1&&r.first==='ماذا يحدث لو اقتربت من ثقب أسود؟'&&r.out===Array(8).fill(true).join()&&r.read===8&&again===r.first||{r,again};});
await t('«اسأل» and the send key give the question to «اسأل أفق» (4.0.3)',async()=>{await p.fill('#q','كم عمر الشمس');await p.click('.q-go');await p.waitForTimeout(1500);const r=await p.evaluate(()=>({open:!document.querySelector('#drawer').hidden,q:document.querySelector('#log').textContent.includes('كم عمر الشمس')}));await p.reload();await p.waitForTimeout(400);return r.open&&r.q||r;});
await t('start doors: four, tick after a visit, old progress kept, hide works (4.0.3)',async()=>{const c=await b.newContext({viewport:{width:390,height:844}}),q=await c.newPage();await q.addInitScript(()=>{if(!localStorage.getItem('ufuq-tour'))localStorage.setItem('ufuq-tour','{"lab":1}');});await q.goto(base);await q.waitForTimeout(400);
  const st=()=>q.evaluate(()=>[...document.querySelectorAll('.start-step')].map(x=>x.dataset.k+(x.classList.contains('done')?'+':'')).join());const a=await st();await q.evaluate(()=>{location.hash='games';});await q.waitForTimeout(500);await q.evaluate(()=>{location.hash='home';});await q.waitForTimeout(400);const d=await st();await q.click('.start-x');const g=await q.locator('.start').count();await c.close();
  return a==='enc,games,build,lab+'&&d==='enc,games+,build,lab+'&&g===0||{a,d,g};});
await t('clear search hides results',async()=>{await p.fill('#q','');await p.waitForTimeout(50);return await p.locator('.res').count()===0});
await t('1-char search',async()=>{await p.fill('#q','ا');await p.waitForTimeout(50);return await p.locator('.results').count()===0});
await t('nonsense search shows ask-ufuq',async()=>{await p.fill('#q','وصفة كبسة');await p.waitForTimeout(50);return (await p.textContent('#results')).includes('اسأل أفق')});
await t('search with HTML chars safe',async()=>{await p.fill('#q','<img src=x onerror=alert(1)>');await p.waitForTimeout(50);return await p.locator('#results img').count()===0});
await t('open result + jump to section',async()=>{await p.fill('#q','حلقات زحل');await p.waitForTimeout(80);await p.click('.res summary');await p.click('.res .link-btn');await p.waitForTimeout(400);const h=await p.evaluate(()=>location.hash);const open=await p.locator('details.q[open]').count();const vis=await p.locator('details.q[open]').isVisible();return h==='#topic-planets'&&open===1&&vis||{h,open,vis}});
await t('opened question marked read',async()=>await p.locator('details.q.read[open]').count()===1);
await t('progress text updated',async()=>/قرأت [1-9]/.test(await p.textContent('.qs .muted')));
await t('level toggle deep',async()=>{await p.click('.seg button:nth-child(2)');return (await p.locator('.art-body p').count())>=3});
await t('level persists',async()=>{await p.goto(base+'#topic-galaxies');await p.waitForTimeout(200);return await p.getAttribute('.seg button:nth-child(2)','aria-pressed')==='true'});
await t('easy -> link to deep',async()=>{await p.click('.seg button:nth-child(1)');await p.click('.art-body .link-btn');return await p.getAttribute('.seg button:nth-child(2)','aria-pressed')==='true'});
await t('listen hidden w/o runtime',async()=>await p.locator('.tts-only').isHidden());
// زر «بلّغ عن خطأ» مخفي بقرار منذ 19 نوفمبر 2026 (6983abc)، والخانة لا تظهر
await t('report button hidden by design',async()=>{await p.click('details.q summary');await p.waitForTimeout(100);return await p.locator('details.q[open] .quiet').count()===0});
await t('no report box',async()=>await p.locator('.report').count()===0);
await t('ai-only hidden offline',async()=>await p.evaluate(()=>[...document.querySelectorAll('.ai-only')].every(e=>e.hidden)));
await t('pager next',async()=>{await p.click('.pager a.next');await p.waitForTimeout(250);return (await p.evaluate(()=>location.hash))==='#topic-planets'});
await t('scroll top on nav',async()=>(await p.evaluate(()=>scrollY))<5);
await t('planets filter',async()=>{await p.fill('#q-filter','المريخ');await p.waitForTimeout(80);const n=await p.evaluate(()=>[...document.querySelectorAll('.qlist>details')].filter(d=>!d.hidden).length);return n>=4||n});
await t('planets filter none',async()=>{await p.fill('#q-filter','زززز');await p.waitForTimeout(80);return await p.evaluate(()=>[...document.querySelectorAll('.qs p.muted')].some(x=>!x.hidden&&x.textContent.includes('لا يوجد')))});
await t('show all',async()=>{await p.fill('#q-filter','');await p.click('text=أظهر كل الأسئلة');return await p.evaluate(()=>[...document.querySelectorAll('.qlist>details')].every(d=>!d.hidden))});
await t('back button',async()=>{await p.goBack();await p.waitForTimeout(250);return (await p.evaluate(()=>location.hash))==='#topic-galaxies'});
// tools
await p.goto(base+'#tools');await p.waitForTimeout(250);
await t('moon card',async()=>/مضاء منه نحو/.test(await p.textContent('#t-moon')));
await t('eclipse countdown',async()=>/يومًا/.test(await p.textContent('#t-eclipse')));
await t('events list',async()=>await p.locator('.ev').count()>=4);
/* خانات الأرقام: «abc» لا تُكتب فيها أصلًا، فنضع القيمة بالكود كما يفعل لصق نص */
const setNum=async(sel,v)=>p.evaluate(([s,v])=>{const i=document.querySelector(s);i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}));},[sel,v]);
for(const v of ['','0','-5','abc','99999','70.5']){await t('weight input "'+v+'"',async()=>{await setNum('#w-in',v);await p.waitForTimeout(30);const s=await p.textContent('#w-out');return !/NaN|Infinity|-/.test(s)||s.slice(0,60)});}
for(const v of ['','0','-3','abc','1000','15']){await t('age input "'+v+'"',async()=>{await setNum('#a-in',v);await p.waitForTimeout(30);const s=await p.textContent('#a-out');return !/NaN|Infinity/.test(s)||s.slice(0,60)});}
await t('age 0 asks for an age',async()=>{await setNum('#a-in','0');await p.waitForTimeout(30);const s=await p.textContent('#a-out');return s==='اكتب عمرك لترى النتيجة.'||s});
// quiz full runs
for(const lv of [1,2,3,4]){await t('quiz level '+lv+' full run',async()=>{await p.goto(base+'#home');await p.goto(base+'#quiz');await p.waitForTimeout(150);await p.click('.lv:nth-child('+lv+')');for(let i=0;i<5;i++){await p.click('.opt >> nth=0');await p.click('.qrow .btn-accent');}return /\d \/ 5/.test(await p.textContent('.score'))});}
await t('quiz again/level buttons',async()=>{await p.click('text=غيّر الموضوع أو المستوى');return await p.locator('.lv').count()===4});
await t('quiz best saved',async()=>/أفضل نتيجة/.test(await p.textContent('.lv-grid')));
await t('quiz options shuffled keep answer',async()=>{await p.click('.lv:nth-child(1)');const q=await p.textContent('.qbox h2');const ok=await p.evaluate(q=>{const it=QUIZ.find(x=>x[0]===q);return it&&it[1][it[2]]},q);const right=await p.locator('.opt[data-ok]').textContent();return right===ok||{q,ok,right}});
await t('quiz read-more link',async()=>{const q=await p.textContent('.qbox h2');await p.click('.opt >> nth=0');const n=await p.locator('.qrow .link-btn').count();if(!n)return await p.evaluate(q=>{const it=QUIZ.find(x=>x[0]===q),e=it&&KB_BY_ID[it[4]];return !!e&&e.c==='glossary'||'no link';},q);  // سؤالا المعجم (G2 وG25) بلا رابط عن قصد
await p.click('.qrow .link-btn');await p.waitForTimeout(300);return (await p.evaluate(()=>location.hash)).startsWith('#topic-')&&await p.locator('details.q[open]').count()===1});
// glossary
await p.goto(base+'#glossary');await p.waitForTimeout(200);
await t('glossary (4.0.3): the term of the day and ten, then all of them',async()=>{const a=await p.locator('.term').count();await p.click('.g-all');const n=await p.locator('.term').count(),N=await p.evaluate(()=>TERMS.length);return a===11&&n===N+1&&await p.locator('.g-all').count()===0||[a,n,N]});  // كل المصطلحات + مصطلح اليوم
await t('glossary filter arabic',async()=>{await p.fill('#gloss-q','سديم');await p.waitForTimeout(50);return await p.locator('.term').count()===1});
await t('glossary filter english',async()=>{await p.fill('#gloss-q','redshift');await p.waitForTimeout(50);return await p.locator('.term').count()===1});
await t('glossary none',async()=>{await p.fill('#gloss-q','qqq');await p.waitForTimeout(50);return await p.locator('.terms p.muted').count()===1});
await t('glossary ask opens drawer',async()=>{await p.fill('#gloss-q','');await p.click('.term .g-act .link-btn');await p.waitForTimeout(200);return await p.locator('#drawer').isVisible()&&await p.locator('.msg.user').count()===1});
await t('local answer for term',async()=>/السنة الضوئية|الوحدة الفلكية|.{10}/.test(await p.textContent('.msg.bot:last-child')));
await t('esc closes drawer',async()=>{await p.keyboard.press('Escape');return await p.locator('#drawer').isHidden()&&await p.locator('#fab').isVisible()});
// chat
await t('chat empty send ignored',async()=>{await p.click('#fab');const n=await p.locator('.msg').count();await p.press('#ask-input','Enter');return await p.locator('.msg').count()===n});
await t('chat follow-up chip',async()=>{await p.fill('#ask-input','ليش المريخ احمر');await p.press('#ask-input','Enter');await p.waitForTimeout(200);const c=await p.locator('.msg.bot:last-child .schip').count();if(!c)return 'no chips';await p.click('.msg.bot:last-child .schip >> nth=0');await p.waitForTimeout(200);return await p.locator('.msg.user').count()>=3});
await t('chat open section link',async()=>{await p.click('.msg.bot:last-child a:not(.src-link)');await p.waitForTimeout(300);return (await p.evaluate(()=>location.hash)).startsWith('#topic-')});
await t('drawer closed on mobile after link',async()=>await p.locator('#drawer').isHidden());
// 3.10.2 (كان 3.7.6): الشكل الكلاسيكي على الجوال: شريط الأقسام فيه كل الأقسام ويُسحب يمينًا ويسارًا (بطلب خالد)، والقسم الحالي ظاهر كاملًا
await t('top tabs (3.10.2): in the classic look on a phone the tab bar keeps every tab and scrolls sideways, and the current one is fully shown',async()=>{
  const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{try{localStorage.setItem('ufuq-set',JSON.stringify({look:'classic',talk:false}));}catch(e){}});
  const q=await c.newPage();await c.route(/gc\.zgo\.at|fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (tabs): '+e.message));
  const look=async h=>{await q.goto(base+h);await q.waitForTimeout(400);return q.evaluate(()=>{const L=document.querySelector('.links'),lr=L.getBoundingClientRect();
    const all=[...L.querySelectorAll('a:not([hidden])')],vis=all.filter(a=>a.getClientRects().length),cur=L.querySelector('a[aria-current=page]'),cr=cur&&cur.getBoundingClientRect();
    const st=L.scrollLeft;L.scrollLeft=-1e5;const a1=L.scrollLeft;L.scrollLeft=1e5;const a2=L.scrollLeft;L.scrollLeft=st;
    return {n:all.length,vis:vis.length,cur:cur?cur.dataset.r:'',curIn:!cur||(cr.left>=lr.left-1&&cr.right<=lr.right+1),scrolls:L.scrollWidth>L.clientWidth+2&&a1!==a2};});};
  const s=await look('#students'),h=await look('#home'),a=await look('#about');await c.close();
  const ok=x=>x.n===x.vis&&x.n>=3&&x.curIn&&x.scrolls;
  return ok(s)&&s.cur==='students'&&ok(h)&&ok(a)&&a.cur==='about'||{s,h,a};});
// 3.7.5: الزر يختفي مع نزول الزائر بنفسه (هنا بعجلة الفأرة) ويرجع مع الصعود، ولا يختفي حين يحرّك الموقع الصفحة: بعد إغلاق «اسأل أفق» وبعد رابط من جوابه
await t('ask button (2.7.2, 3.7.5): on a phone it hides while you scroll down and comes back when you scroll up; closing «اسأل أفق» or following a link from its answer keeps it',async()=>{
  const c=await b.newContext({viewport:{width:390,height:844}});const q=await c.newPage();await c.route(/gc\.zgo\.at|fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  q.on('pageerror',e=>log.push('JS ERROR (fab): '+e.message));await q.goto(base+'#topic-planets');await q.waitForTimeout(400);
  const away=()=>q.evaluate(()=>document.querySelector('#fab').classList.contains('away')),at=()=>q.evaluate(()=>scrollY);
  await q.mouse.move(200,400);await q.mouse.wheel(0,1500);await q.waitForTimeout(300);const a1=await away();
  await q.mouse.wheel(0,-300);await q.waitForTimeout(300);const a2=await away();
  await q.click('#fab');await q.fill('#ask-input','ليش المريخ احمر');await q.press('#ask-input','Enter');await q.waitForTimeout(200);
  await q.click('#d-close');await q.waitForTimeout(400);const y3=await at(),a3=await away();
  await q.click('#fab');await q.fill('#ask-input','ليش المريخ احمر');await q.press('#ask-input','Enter');await q.waitForTimeout(200);
  await q.click('.msg.bot:last-child a:not(.src-link)');await q.waitForTimeout(500);const y4=await at(),a4=await away(),h=await q.evaluate(()=>location.hash);await c.close();
  return a1&&!a2&&y3>160&&!a3&&y4>160&&!a4&&h.length>1||{a1,a2,y3,a3,y4,a4,h};});
await t('note shown once',async()=>{await p.click('#fab');return await p.locator('.msg .note').count()===1});
await t('starter chips hidden after first q',async()=>await p.locator('#starter').isHidden());
// about/panel/unknown
await p.keyboard.press('Escape');
await p.goto(base+'#about');await p.waitForTimeout(150);
await t('about has team',async()=>/خالد يزيد العنزي/.test(await p.textContent('footer')));
await t('about goals 7',async()=>await p.locator('.goals li').count()===7);
await p.goto(base+'#panel');await p.waitForTimeout(150);
await t('panel -> home outside Claude',async()=>await p.locator('.hero').count()===1&&(await p.evaluate(()=>location.hash))==='#home');
await t('panel nav hidden',async()=>await p.locator('#nav-panel').isHidden());
await p.goto(base+'#observatory');await p.waitForTimeout(150);
await t('observatory -> home',async()=>await p.locator('.hero').count()===1&&(await p.evaluate(()=>location.hash))==='#home'&&await p.title()==='أفق الذكاء');
await t('home fact another',async()=>{const a=await p.textContent('#fact h3');await p.click('#fact .btn-soft');return (await p.textContent('#fact h3'))!==a});
await t('home sky card links tools',async()=>{await p.click('#sky');await p.waitForTimeout(200);return (await p.evaluate(()=>location.hash))==='#tools'});
await t('home progress text',async()=>{await p.goto(base);await p.waitForTimeout(200);const s=await p.textContent('#prog-txt'),N=await p.evaluate(()=>KQ.length);return new RegExp('^(استكشفت \\d+ من '+N+' سؤالًا|'+N+' سؤالًا تنتظرك)$').test(s)||s});
await t('topic card counts',async()=>{const tx=await p.locator('.topic').allTextContents(),N=await p.evaluate(()=>KQ.length);const sum=tx.map(x=>{const m=x.match(/من (\d+)/)||x.match(/(\d+) سؤالًا/);return m?+m[1]:0;}).reduce((a,b)=>a+b,0);return tx.length===8&&sum===N||[tx.length,sum,N]});
await t('nav current',async()=>{await p.goto(base+'#tools');await p.waitForTimeout(150);return await p.getAttribute('.links a[data-r=tools]','aria-current')==='page'});
await t('topic page nav current cleared',async()=>{await p.goto(base+'#topic-planets');await p.waitForTimeout(150);return await p.locator('.links a[aria-current]').count()===0});
// «حقيقة أم خرافة؟»
await t('myths page items',async()=>{await p.goto(base+'#myths');await p.waitForTimeout(200);const n=await p.locator('.my-item').count();return n>0&&n===await p.evaluate(()=>MYTHS.length)||n});
await t('myths answer reveals fix and score',async()=>{await p.locator('.my-item').first().locator('.my-act button').nth(1).click();await p.waitForTimeout(80);return await p.locator('.my-item').first().locator('.my-ans').isVisible()&&/أجبت عن 1 /.test(await p.textContent('.my-score'))||await p.textContent('.my-score')});
await t('myths answered buttons disabled',async()=>await p.locator('.my-item').first().locator('.my-act button[disabled]').count()===2);
await t('myths reveal all',async()=>{await p.click('.my-bar .link-btn');await p.waitForTimeout(80);return await p.locator('.my-ans:visible').count()===await p.evaluate(()=>MYTHS.length)});
await t('myths read more opens topic',async()=>{await p.locator('.my-item').first().locator('.my-more .link-btn').click();await p.waitForTimeout(300);return /^#topic-/.test(await p.evaluate(()=>location.hash))});
await t('quiz has myths mode',async()=>{await p.goto(base+'#quiz');await p.waitForTimeout(200);await p.click('.q-mode:has-text("حقيقة أم خرافة")');await p.waitForTimeout(200);return (await p.evaluate(()=>location.hash))==='#myths'&&await p.getAttribute('.links a[data-r=quiz]','aria-current')==='page'});
// «طريقك إلى الفضاء»
await t('path page sections',async()=>{await p.goto(base+'#path');await p.waitForTimeout(200);const n=[await p.locator('.pt-tl li').count(),await p.locator('.pt-card').count()];return n[0]===await p.evaluate(()=>PATH_ARABS.length)&&n[1]===await p.evaluate(()=>PATH_AGENCIES.length+PATH_NOW.length)||n});
await t('path read opens topic',async()=>{await p.locator('.pt-tl li').first().locator('.link-btn').click();await p.waitForTimeout(300);return /^#topic-/.test(await p.evaluate(()=>location.hash))});
await t('home teaser opens path',async()=>{await p.goto(base+'#home');await p.waitForTimeout(200);await p.click('a.pt-tease');await p.waitForTimeout(200);return (await p.evaluate(()=>location.hash))==='#path'&&await p.locator('.path h1').count()===1});
// «سماء الليلة»: مدن من كل الدول العربية، والأوقات بتوقيت المدينة
await t('sky lists Arab cities by country',async()=>{await p.goto(base+'#sky');await p.waitForTimeout(300);const g=await p.locator('#sk-city optgroup').count(),o=await p.locator('#sk-city option').count(),f=await p.locator('#sk-city optgroup').first().getAttribute('label');return g===22&&o===await p.evaluate(()=>SK_CITIES.length)&&f==='السعودية'&&await p.locator('#set-city option').count()===o||[g,o,f]});
await t('sky uses the city time zone',async()=>{const v=await p.evaluate(()=>SK_CITIES.findIndex(c=>c[0]==='القاهرة'));await p.selectOption('#sk-city',String(v));await p.waitForTimeout(200);
  const r=await p.evaluate(()=>[skOff,skTzOff('Africa/Cairo',Date.parse(document.getElementById('sk-date').value+'T12:00:00Z')),document.getElementById('sk-sum').textContent]);
  const ok=r[0]===r[1]&&(r[0]===2*36e5||r[0]===3*36e5)&&/بتوقيت القاهرة/.test(r[2]);await p.selectOption('#sk-city','0');await p.waitForTimeout(200);return ok&&await p.evaluate(()=>skOff)===3*36e5&&!/بتوقيت/.test(await p.locator('#sk-sum').textContent())||r});
// بيضة «November 2011» في «اسأل أفق»
await t('jupiter egg shows the truth, counts without text',async()=>{await p.goto(base+'#home');await p.waitForTimeout(200);
  await p.evaluate(()=>{window.__gc=[];window.goatcounter={count:o=>window.__gc.push(o)};});
  await p.click('#fab');await p.fill('#ask-input','November 2011');await p.press('#ask-input','Enter');await p.waitForTimeout(200);
  await p.fill('#ask-input','ما حجم المشتري؟');await p.press('#ask-input','Enter');await p.waitForTimeout(200);
  await p.locator('.egg-snd').click();await p.waitForTimeout(100);const snd=await p.locator('.egg-snd').isDisabled();
  const n=await p.locator('.msg.egg').count(),txt=await p.locator('.msg.egg').textContent(),ev=await p.evaluate(()=>window.__gc.filter(e=>!/^visit-/.test(e.path)));
  await p.evaluate(()=>closeDrawer());
  const crew=await p.locator('.msg.egg .egg-row').count();
  return crew===5&&/غاليليو/.test(txt)&&snd&&n===1&&/جونو/.test(txt)&&/أرتميس 2/.test(txt)&&ev.map(e=>e.path).join(',')==='ask-open,ask-egg,ask-answer'&&!/2011|المشتري/.test(JSON.stringify(ev.map(e=>e.path)))||[n,JSON.stringify(ev)]});
// بيض الصفحات (1.5): كل بيضة تظهر من مكانها، والعدّاد بلا نص
await t('page eggs open from their pages',async()=>{await p.emulateMedia({reducedMotion:'reduce'});await p.goto(base+'#home');await p.waitForTimeout(200);
  await p.evaluate(()=>{window.__gc=[];window.goatcounter={count:o=>window.__gc.push(o)};});
  const got=[],take=async()=>{const d=await p.getAttribute('#egg-pop','data-egg').catch(()=>null);got.push(d);if(d)await p.click('#egg-pop .btn-accent');await p.waitForTimeout(100);};
  await p.goto(base+'#glossary');await p.waitForTimeout(200);await p.fill('#gloss-q','هورنت');await p.waitForTimeout(100);await take();
  await p.goto(base+'#solar');await p.waitForTimeout(300);for(let i=0;i<5;i++){await p.locator('.sol-card',{hasText:'المريخ'}).first().click();await p.waitForTimeout(60);}await p.waitForTimeout(100);await take();
  await p.goto(base+'#about');await p.waitForTimeout(200);await p.click('.egg-door');await p.waitForTimeout(100);await take();
  await p.goto(base+'#home');await p.waitForTimeout(200);for(let i=0;i<3;i++){await p.click('a.brand');await p.waitForTimeout(60);}await p.waitForTimeout(100);await take();
  for(let i=0;i<5;i++){await p.click('a.ver-link');await p.waitForTimeout(60);}await p.waitForTimeout(100);await take();
  await p.goto(base+'#rocket');await p.waitForTimeout(300);for(let i=0;i<5;i++){await p.locator('.rp[data-p="dragon"],.rp[data-p="fairing"]').first().click({force:true});await p.waitForTimeout(60);}await p.waitForTimeout(100);await take();
  const ev=await p.evaluate(()=>window.__gc.filter(e=>!/^visit-/.test(e.path)).map(e=>e.path).join(','));await p.emulateMedia({reducedMotion:'no-preference'});
  return got.join(',')==='silk,drone,exit,dash,glitch,hk'&&ev==='egg-silk,egg-drone,egg-exit,egg-dash,egg-glitch,egg-hk'||[got.join(','),ev]});
// «قبو أفق الذكاء»: مقفل حتى تُجمع المفاجآت السبع، ثم يُفتح
await t('vault locked, then opens with all eggs',async()=>{await p.evaluate(()=>localStorage.removeItem('ufuq-eggs'));await p.goto(base+'#vault');await p.waitForTimeout(200);
  const locked=await p.locator('.v-list li').count()===7&&await p.locator('.v-cmp').count()===0;
  await p.evaluate(()=>localStorage.setItem('ufuq-eggs',JSON.stringify(['jupiter','hk','silk','drone','exit','dash','glitch'])));
  await p.emulateMedia({reducedMotion:'reduce'});await p.goto(base+'#home');await p.waitForTimeout(100);await p.goto(base+'#vault');await p.waitForTimeout(300);
  const open=await p.locator('.v-cmp img').count()===2&&await p.locator('.v-tl li').count()===await p.evaluate(()=>CHANGELOG.length+2)&&await p.locator('.v-flip').count()===7&&await p.locator('.v-first h3').count()===10;
  await p.evaluate(()=>localStorage.removeItem('ufuq-eggs'));await p.emulateMedia({reducedMotion:'no-preference'});return locked&&open||[locked,open]});
// 1.13: قسم «اللغة» أول الإعدادات: «العربية» مضغوط، و«English» يفتح en/ على الصفحة نفسها إن كانت مترجمة، وإلا رئيستها
await t('settings: language row with the English button',async()=>{await p.goto(base+'#home');await p.waitForTimeout(150);await p.click('#set-open');await p.waitForTimeout(100);
  const r=await p.evaluate(()=>{const b=[...document.querySelectorAll('#set-lang button')];const first=document.querySelector('#settings .set-sec h3').textContent;
    return [first,b.map(x=>x.textContent+':'+x.getAttribute('aria-pressed')).join(','),enHref('#about'),enHref('#topic-planets'),enHref('#quiz'),enHref('#home'),enHref('')].join('|');});
  await p.click('#set-x');return r==='اللغة|العربية:true,English:false|en/#about|en/#topic-planets|en/|en/|en/'||r});
// 1.13.1: محركات البحث ترى الصفحتين: كل صفحة تشير إلى أختها بـ hreflang، وsitemap.xml فيه الاثنتان
await t('search engines: hreflang to the English page, and both in sitemap.xml',async()=>{const a=await p.evaluate(()=>[...document.querySelectorAll('link[rel=alternate][hreflang]')].map(l=>l.hreflang+'='+l.href).join(' '));
  const sm=require('fs').readFileSync(process.cwd()+'/../../sitemap.xml','utf8'),locs=[...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m=>m[1]).join(' ');
  return a==='ar=https://ufuq-ai.github.io/ en=https://ufuq-ai.github.io/en/ x-default=https://ufuq-ai.github.io/'&&locs.startsWith('https://ufuq-ai.github.io/ https://ufuq-ai.github.io/en/')&&/* 3.18: ومعهما صفحات المواضيع الثابتة (seo.js يفحصها) */!await p.locator('meta[name=robots]').count()||[a,locs]});
// الوضع الفاتح والداكن (1.7): الزر يبدّل ويُحفظ، و«تلقائي» يرجع لإعداد الجهاز
// 1.10.1: زر المظهر أُزيل من رأس الصفحة بطلب خالد، والمظهر يُغيَّر من الإعدادات فقط
await t('theme set from settings and persists',async()=>{await p.goto(base+'#home');await p.waitForTimeout(150);
  const gone=await p.locator('#theme-tog').count()===0;await p.click('#set-open');await p.waitForTimeout(100);
  const first=await p.evaluate(()=>themeEff()),want=first==='dark'?'light':'dark';
  await p.click('#set-theme button[data-v="'+want+'"]');await p.click('#set-x');await p.waitForTimeout(100);
  const after=await p.evaluate(()=>[document.documentElement.getAttribute('data-theme'),JSON.parse(localStorage.getItem('ufuq-set')||'{}').theme]);
  await p.evaluate(()=>setPut({theme:'auto'}));const back=await p.evaluate(()=>document.documentElement.getAttribute('data-theme'));
  return gone&&after[0]===want&&after[1]===want&&back===null||[gone,first,after,back]});
// «نجم يوم ميلادك»
await t('birthstar ruler lists all stars',async()=>{await p.goto(base+'#birthstar');await p.waitForTimeout(200);const n=await p.locator('.bs-rl li').count();return n===await p.evaluate(()=>BS_STARS.length)&&await p.locator('.bs-me').count()===0||n});
await t('birthstar picks the nearest star',async()=>{const d=await p.evaluate(()=>new Date(Date.now()-16.7*BS_YR).toISOString().slice(0,10));await p.fill('#bs-date',d);await p.dispatchEvent('#bs-date','change');await p.waitForTimeout(200);
  const h=await p.locator('.bs-res h2').textContent();return h==='النسر الطائر'&&await p.locator('.bs-rl li.on').count()===1&&await p.locator('.bs-me').count()===1&&/قبل ولادتك|بعد ولادتك|وُلدت فيه/.test(await p.locator('.bs-say').textContent())||h});
await t('birthstar rejects a future date',async()=>{const d=await p.evaluate(()=>new Date(Date.now()+3*864e5).toISOString().slice(0,10));await p.fill('#bs-date',d);await p.dispatchEvent('#bs-date','change');await p.waitForTimeout(200);return await p.locator('.bs-err').count()===1&&await p.locator('.bs-res').count()===0});
await t('tools card opens birthstar',async()=>{await p.goto(base+'#tools');await p.waitForTimeout(200);await p.click('a.bs-cta');await p.waitForTimeout(200);return (await p.evaluate(()=>location.hash))==='#birthstar'&&(await p.locator('h1').first().textContent())==='نجم يوم ميلادك'});
// عدّاد «اسأل أفق»: ثلاثة أحداث فقط، بلا نص السؤال
await t('ask counter events without question text',async()=>{await p.goto(base+'#home');await p.waitForTimeout(200);
  await p.evaluate(()=>{window.__gc=[];window.goatcounter={count:o=>window.__gc.push(o)};});
  await p.click('#fab');await p.fill('#ask-input','ليش المريخ احمر');await p.press('#ask-input','Enter');await p.waitForTimeout(200);
  await p.fill('#ask-input','من فاز بكأس العالم 2022');await p.press('#ask-input','Enter');await p.waitForTimeout(200);
  const ev=await p.evaluate(()=>window.__gc.filter(e=>!/^visit-/.test(e.path)));const paths=ev.map(e=>e.path).join(','),txt=JSON.stringify(ev);
  return paths==='ask-open,ask-answer,ask-decline'&&ev.every(e=>e.event===true)&&!/المريخ|كأس/.test(txt)||txt});
// ختم المصدر عند النسخ (1.8): فقرة طويلة يُضاف لها المصدر، والقصيرة وخانات الكتابة لا
const copyAs=async(mode)=>p.evaluate(mode=>{const sel=window.getSelection();sel.removeAllRanges();let el;
  if(mode==='input'){el=document.querySelector('.filter');el.value='هذا نص طويل جدًا عن الكواكب والنجوم والمجرات البعيدة في الكون الواسع';el.focus();el.select();}
  else{el=mode==='para'?[...document.querySelectorAll('#view p')].find(x=>x.offsetParent&&x.textContent.length>80):document.querySelector('#view h1');const rg=document.createRange();rg.selectNodeContents(el);sel.addRange(rg);}
  const dt=new DataTransfer(),ev=new ClipboardEvent('copy',{clipboardData:dt,bubbles:true,cancelable:true});el.dispatchEvent(ev);
  return {txt:dt.getData('text/plain'),html:dt.getData('text/html'),blocked:ev.defaultPrevented};},mode);
await t('copy long text adds source',async()=>{await p.evaluate(()=>closeDrawer());await p.goto(base+'#about');await p.waitForTimeout(200);  // اختبار العدّاد قبله يترك «اسأل أفق» مفتوحًا
const r=await copyAs('para');
  return r.blocked&&/\n\nالمصدر: «أفق الذكاء» https:\/\/ufuq-ai\.github\.io\/#about$/.test(r.txt)&&/href="https:\/\/ufuq-ai\.github\.io\/#about"/.test(r.html)||r});
await t('copy short text unchanged',async()=>{const r=await copyAs('h1');return !r.blocked&&r.txt===''||r});
await t('copy inside a text box unchanged',async()=>{await p.goto(base+'#glossary');await p.waitForTimeout(200);const r=await copyAs('input');return !r.blocked||r});
await t('canonical link to the original site',async()=>await p.evaluate(()=>{const l=document.querySelector('link[rel=canonical]');return !!l&&l.href==='https://ufuq-ai.github.io/'}));
// الحارسان (1.8.1): على نطاق غريب يظهر الشريط مرة واحدة وسطر «النسخة الأصلية»، ويعود الشريط إن حُذف، ويعمل الحارس الثاني لو حُذف سكربت الأول
{const fs=require('fs'),html=fs.readFileSync(process.cwd()+'/site.html','utf8');
 const noFirst=html.replace(/<script>\/\* أفق الذكاء · [\s\S]*?<\/script>/,'');
 // 3.5: كل طلب إلى العدّاد يُسجَّل في q.gc ويُرد عليه بصورة فارغة، ولا يخرج شيء إلى الإنترنت
 const GIF=Buffer.from('R0lGODlhAQABAAAAACw=','base64');
 const foreign=async(body,url='http://copy.example/',init)=>{const q=await b.newPage({viewport:{width:400,height:860}});q.gc=[];if(init)await q.addInitScript(init);
   await q.route('**/*',r=>{const u=r.request().url();if(/goatcounter\.com\/count/.test(u)){q.gc.push({u,h:r.request().headers()});return r.fulfill({status:200,contentType:'image/gif',body:GIF});}
     if(u.startsWith(new URL(url).href))return r.fulfill({status:200,contentType:'text/html; charset=utf-8',body});return r.abort();});
   await q.goto(url);await q.waitForTimeout(1800);return q;};
 const copyHits=q=>q.gc.filter(x=>/[?&]p=copy-/.test(x.u));
 await t('copied site shows one strip and an original-site line',async()=>{const q=await foreign(html);const r=[await q.locator('.ufq-copy').count(),await q.locator('footer .ufq-orig').count()];
   await q.evaluate(()=>document.querySelector('.ufq-copy').remove());await q.evaluate(()=>{location.hash='glossary'});await q.waitForTimeout(300);r.push(await q.locator('.ufq-copy').count());await q.close();
   return r.join()==='1,1,1'||r});
 await t('second guard works without the first script',async()=>{if(noFirst===html)return 'first guard not found';const q=await foreign(noFirst);const n=await q.locator('.ufq-copy').count();await q.close();return n===1||n});
 await t('no strip on the real site files',async()=>{await p.goto(base+'#home');await p.waitForTimeout(200);return await p.locator('.ufq-copy, .ufq-orig').count()===0});
 // «الموقع يبلّغ عن سارقه» (3.5): النسخة المنقولة ترسل إلى العدّاد اسم نطاقها فقط، مرة واحدة في كل فتح، من أي من الحارسين
 await t('copied site reports only its host to the counter, once',async()=>{const q=await foreign(html);await q.evaluate(()=>{location.hash='glossary'});await q.waitForTimeout(400);
   const h=copyHits(q);await q.close();if(h.length!==1)return {hits:h.length};const u=new URL(h[0].u),k=[...u.searchParams.keys()].sort().join();
   return u.origin==='https://ufuq-ai.goatcounter.com'&&u.pathname==='/count'&&u.searchParams.get('p')==='copy-copy.example'&&u.searchParams.get('e')==='1'
     &&u.searchParams.get('t')==='نسخة منقولة على copy.example'&&/^(b,)?e,p,rnd,t$/.test(k)&&!h[0].h.referer||{url:h[0].u,k,ref:h[0].h.referer}});
 await t('second guard reports without the first script',async()=>{if(noFirst===html)return 'first guard not found';const q=await foreign(noFirst);await q.waitForTimeout(300);const n=copyHits(q).length;await q.close();return n===1||n});
 await t('report keeps only host letters, and a machine browser is flagged as a bot',async()=>{const q=await foreign(html,'http://www.Stolen-Copy.example:8080/');const h=copyHits(q);await q.close();
   const u=h.length&&new URL(h[0].u);return h.length===1&&u.searchParams.get('p')==='copy-www.stolen-copy.example'&&u.searchParams.get('b')==='153'||{hits:h.length,url:h[0]&&h[0].u}});
 await t('no report when this device stopped counting',async()=>{const q=await foreign(html,'http://copy.example/',()=>localStorage.setItem('ufuq-set','{"nocount":true}'));const n=copyHits(q).length,s=await q.locator('.ufq-copy').count();await q.close();return n===0&&s===1||{n,s}});
 await t('no report on the real site, Google Translate or the web archive',async()=>{const r=[];for(const u of ['https://ufuq-ai.github.io/','https://ufuq--ai-github-io.translate.goog/','https://web.archive.org/']){const q=await foreign(html,u);r.push(copyHits(q).length+await q.locator('.ufq-copy').count());await q.close();}
   return r.join()==='0,0,0'||r});
 await t('no report from the real site files',async()=>{let n=0;const f=r=>{if(/goatcounter\.com\/count/.test(r.url()))n++};p.on('request',f);await p.goto(base+'#about');await p.waitForTimeout(1800);p.off('request',f);return n===0||n});
 // «أفق في بيت غريب» (3.5): في النسخة المنقولة يقول «أفق يكلمك» مازحًا إنه ليس في بيته ويدل على الأصل، من أربعة أماكن (tools/guard_home.py)
 const homeKeys=q=>q.evaluate(()=>{try{return Object.keys((JSON.parse(sessionStorage.getItem('ufuq-fw-s'))||{}).k||{}).filter(k=>/^home/.test(k)).sort().join()}catch(_){return 'x'}});
 const bub=async q=>{try{await q.waitForSelector('.fw-bub p',{timeout:6000});return await q.locator('.fw-bub p').innerText();}catch(_){return ''}};
 const said=(k,n)=>JSON.stringify({n:n||1,k,v:1,t0:Date.now()});
 await t('copied site: Ufuq says it is not home and names the original',async()=>{const q=await foreign(html);const x=await bub(q),k=await homeKeys(q);await q.close();
   return /ufuq-ai\.github\.io/.test(x)&&/بيت|ساكن|نقلني/.test(x)&&k==='home'||{x,k}});
 await t('copied site: another not-home line on page change',async()=>{const q=await foreign(html,'http://copy.example/',`sessionStorage.setItem('ufuq-fw-s',${JSON.stringify(said({home:1}))})`);
   await q.evaluate(()=>{location.hash='glossary'});const x=await bub(q),k=await homeKeys(q);await q.close();return /ufuq-ai\.github\.io/.test(x)&&k==='home,home2'||{x,k}});
 await t('copied site: copying a paragraph names the original',async()=>{const q=await foreign(html,'http://copy.example/',`sessionStorage.setItem('ufuq-fw-s',${JSON.stringify(said({home:1}))})`);
   await q.evaluate(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('main'));const s=getSelection();s.removeAllRanges();s.addRange(r);document.dispatchEvent(new Event('copy'));});
   const x=await bub(q),k=await homeKeys(q);await q.close();return /ufuq-ai\.github\.io/.test(x)&&/نسخة منقولة/.test(x)&&k==='home,home3'||{x,k}});
 await t('not-home lines are in four places, with no plain site name',async()=>{const m=html.match(/fwSay\("home\d?"/g)||[],o=[...html.matchAll(/\{const o=\(\(o\)=>[\s\S]{0,400}?\}\)\(([^;]{0,200})\);/g)].map(x=>x[1]);
   return m.length===4&&o.length===4&&new Set(o).size===4&&!o.some(x=>x.includes('ufuq-ai.github.io'))||{m:m.length,o}});
 await t('English copy: Ufuq says it is not home and names the original',async()=>{const en=fs.readFileSync(process.cwd()+'/en.html','utf8');const q=await foreign(en,'http://copy.example/en/');
   const x=await bub(q);await q.close();return /ufuq-ai\.github\.io\/en/.test(x)&&/home|moved me/.test(x)||x});
 await t('no not-home line when talking is off',async()=>{const q=await foreign(html,'http://copy.example/',()=>localStorage.setItem('ufuq-set','{"talk":false}'));await q.waitForTimeout(1500);
   const n=await q.locator('.fw-bub').count(),k=await homeKeys(q);await q.close();return n===0&&k===''||{n,k}});
 await t('no not-home line on the real site, Google Translate or the web archive',async()=>{const r=[];for(const u of ['https://ufuq-ai.github.io/','https://ufuq--ai-github-io.translate.goog/','https://web.archive.org/']){
   const q=await foreign(html,u);await q.waitForTimeout(1500);await q.evaluate(()=>{location.hash='glossary'});await q.waitForTimeout(1600);r.push(await homeKeys(q));await q.close();}
   return r.join('|')==='||'||r});
 await t('no not-home line from the real site files',async()=>{await p.goto(base+'#about');await p.waitForTimeout(3000);await p.evaluate(()=>{location.hash='glossary'});await p.waitForTimeout(1600);
   const k=await homeKeys(p),x=await p.locator('.fw-bub p').allInnerTexts();return k===''&&!x.some(s=>/ufuq-ai\.github\.io/.test(s))||{k,x}});}
// وضع المزح (1.9): مطفي من البداية، ويشغّله الزائر، ولا يغيّر البحث
await t('fun mode off by default',async()=>{await p.goto(base+'#home');await p.waitForTimeout(200);const on=await p.evaluate(()=>document.documentElement.classList.contains('fun-on'));
  return !on&&await p.locator('#fun-teaser').isVisible()&&!(await p.locator('#fun-day').isVisible())||[on]});
await t('fun comments hidden when off',async()=>{await p.goto(base+'#k-K30');await p.waitForTimeout(400);const c=p.locator('details.q[data-id=K30] .fun');const n=await c.count();return n===2&&!(await c.first().isVisible())||n});
await t('fun switch in settings turns it on',async()=>{await p.click('#set-open');await p.waitForTimeout(100);const before=await p.getAttribute('#set-fun','aria-checked');await p.click('#set-fun');
  const after=await p.getAttribute('#set-fun','aria-checked');await p.click('#set-x');await p.waitForTimeout(100);
  const vis=await p.locator('details.q[data-id=K30] .fun').first().isVisible(),saved=await p.evaluate(()=>JSON.parse(localStorage.getItem('ufuq-set')||'{}').fun);
  await p.reload();await p.waitForTimeout(300);const early=await p.evaluate(()=>document.documentElement.classList.contains('fun-on'));
  return before==='false'&&after==='true'&&vis&&saved===true&&early||[before,after,vis,saved,early]});
await t('history comment shows its own source',async()=>{const h=await p.locator('details.q[data-id=K30] .fun[data-t=hist] .fun-src a').getAttribute('href');return h==='https://science.nasa.gov/dwarf-planets/pluto/facts/'||h});
await t('drum plays without errors',async()=>{await p.goto(base+'#k-K30');await p.waitForTimeout(400);const d=p.locator('details.q[data-id=K30] .fun').first().locator('.fun-b').first();await d.click();await p.waitForTimeout(150);return await d.evaluate(x=>x.classList.contains('hit'))});
await t('laugh counts once without personal data',async()=>{await p.evaluate(()=>{window.__gc=[];window.goatcounter={count:o=>window.__gc.push(o)};localStorage.removeItem('ufuq-fun-likes');});
  const l=p.locator('details.q[data-id=K30] .fun').first().locator('.fun-b').nth(1);await l.click();await p.waitForTimeout(100);const pressed=await l.getAttribute('aria-pressed');await l.click();await p.waitForTimeout(100);
  const ev=await p.evaluate(()=>window.__gc.filter(e=>!/^visit-/.test(e.path)));return pressed==='true'&&ev.length===1&&ev[0].path==='fun-K30-0'&&ev[0].event===true&&!/[0-9]{3,}|@/.test(ev[0].title)||JSON.stringify(ev)});
await t('share joke makes an image',async()=>{const r=await p.evaluate(async()=>{const c=await funCard('K30',1);return [c.width,c.height,c.toDataURL('image/jpeg',.5).length]});return r[0]===1080&&r[1]===1350&&r[2]>20000||r});
await t('joke of the day on home when on',async()=>{await p.goto(base+'#home');await p.waitForTimeout(200);const s=await p.locator('#fun-day .fun-day-text').textContent();
  return await p.locator('#fun-day').isVisible()&&!(await p.locator('#fun-teaser').isVisible())&&s.length>20||s});
await t('another joke changes it',async()=>{const a=await p.locator('#fun-day .fun-day-text').textContent();await p.click('#fun-day .btn-soft');const c=await p.locator('#fun-day .fun-day-text').textContent();return a!==c||'same'});
await t('ufuq jokes when it declines',async()=>{await p.click('#fab');await p.fill('#ask-input','من فاز بكأس العالم 2022');await p.press('#ask-input','Enter');await p.waitForTimeout(300);
  const s=await p.locator('.msg.bot').last().locator('.fun-say').textContent();const ok=await p.evaluate(s=>FUN_NO.includes(s),s);await p.evaluate(()=>closeDrawer());return ok||s});
await t('ask answer shows the fact comment',async()=>{await p.click('#fab');await p.fill('#ask-input','لماذا لم يعد بلوتو كوكبا');await p.press('#ask-input','Enter');await p.waitForTimeout(300);
  const c=p.locator('.msg.bot').last().locator('.fun');const n=await c.count(),v=n?await c.first().isVisible():false;await p.evaluate(()=>closeDrawer());return n===2&&v||[n,v]});
await t('quiz comment after an answer',async()=>{await p.goto(base+'#quiz');await p.waitForTimeout(200);await p.click('.lv:nth-child(1)');await p.waitForTimeout(150);await p.click('.opt >> nth=0');await p.waitForTimeout(150);
  const s=await p.locator('.explain .fun-say').textContent();return await p.evaluate(s=>FUN_QOK.includes(s)||FUN_QBAD.includes(s),s)||s});
await t('wink hidden behind a tap',async()=>{await p.goto(base+'#k-K144');await p.waitForTimeout(400);const w=p.locator('details.q[data-id=K144] .fun-wink');const closed=await w.evaluate(x=>!x.open);
  await w.locator('summary').click();await p.waitForTimeout(100);return closed&&await w.evaluate(x=>x.open)});
await t('fun mode does not change search',async()=>await p.evaluate(()=>kbPick(searchKB('ليش المريخ احمر')).e.id)==='K20');
await t('fun switch turns it off again',async()=>{await p.click('#set-open');await p.click('#set-fun');await p.click('#set-x');await p.waitForTimeout(100);
  return !(await p.evaluate(()=>document.documentElement.classList.contains('fun-on')))&&!(await p.locator('details.q[data-id=K144] .fun').first().isVisible())});
// للطلاب وللمعلمين (1.10): صفحتان جديدتان في القائمة
await t('students and teachers in the menu',async()=>await p.locator('.links a[href="#students"]').count()===1&&await p.locator('.links a[href="#teachers"]').count()===1);
await t('students search finds facts with sources',async()=>{await p.goto(base+'#students');await p.waitForTimeout(300);await p.fill('#st-q','المريخ');await p.waitForTimeout(400);
  const n=await p.locator('.st-card').count(),src=await p.locator('.st-card .pt-src').count();return n>=3&&src===n||[n,src]});
await t('students copy includes the source and link',async()=>{await p.evaluate(()=>{window.__c=null;navigator.clipboard.writeText=t=>{window.__c=t;return Promise.resolve();};});
  await p.locator('.st-card .btn-soft').first().click();await p.waitForTimeout(150);const c=await p.evaluate(()=>window.__c)||'';
  return /المصدر الأصلي: .+\nhttps:\/\/\S+\u200e\n/.test(c)&&/https:\/\/ufuq-ai\.github\.io\/#k-K\d+/.test(c)&&/اطّلعت عليه في/.test(c)||c.slice(-200)});
// 3.7.6: الروابط في مثال «اكتب المصدر» في أسطر خاصة معزولة الاتجاه، والنسخ يضع كل رابط في سطر وحده، ولا شيء يتجاوز عرض الجوال
await t('students cite (3.7.6): each link sits on its own line as an isolated LTR chip, and the copied text puts every link on its own line',async()=>{
  const r=await p.evaluate(()=>{const ce=document.querySelector('.st-cite'),ch=[...ce.querySelectorAll('.url-chip')];
    const cs=ch.map(a=>getComputedStyle(a)),c=stCite(KB_BY_ID.K20),lines=c.split('\n');
    return {n:ch.length,ltr:cs.every(x=>x.direction==='ltr'&&x.unicodeBidi==='isolate'&&x.display==='block'),
      urls:ch.map(a=>a.textContent).every(u=>/^https:\/\/\S+$/.test(u)),inside:ch.every(a=>a.getBoundingClientRect().right<=ce.getBoundingClientRect().right+1),
      own:lines.filter(l=>/https:/.test(l)).every(l=>/^https:\/\/\S+\u200e$/.test(l)),over:document.documentElement.scrollWidth<=innerWidth+1};});
  return r.n===2&&r.ltr&&r.urls&&r.inside&&r.own&&r.over||r;});
await t('students research ideas',async()=>{const n=await p.locator('.st-idea').count(),l=await p.locator('.st-idea li').count();return n===8&&l===32||[n,l]});
await t('students empty search hint',async()=>{await p.fill('#st-q','');await p.waitForTimeout(300);return await p.locator('.st-empty').count()===1});
await t('teachers quiz with answer key',async()=>{await p.goto(base+'#teachers');await p.waitForTimeout(300);await p.selectOption('#tc-topic','planets');await p.click('#tc-make');await p.waitForTimeout(150);
  const q=await p.locator('#tc-quiz .pr-q').count(),k=await p.locator('#tc-quiz .pr-key li').count(),o=await p.locator('#tc-quiz .pr-opts li').count();return q===5&&k===5&&o===20||[q,k,o]});
await t('teachers quiz topic filter',async()=>{const ok=await p.evaluate(()=>[...document.querySelectorAll('#tc-quiz .pr-q>b')].every(b=>{const q=QUIZ.find(x=>x[0]===b.textContent);return q&&KB_BY_ID[q[4]].c==='planets';}));return ok});
await t('teachers print only the sheet',async()=>{await p.evaluate(()=>{window.__pr=0;window.print=()=>{window.__pr++;};});await p.click('#tc-print');
  const r=await p.evaluate(()=>[window.__pr,document.documentElement.classList.contains('print-on'),document.querySelectorAll('#print-root .pr-q').length]);
  await p.evaluate(()=>dispatchEvent(new Event('afterprint')));const off=!(await p.evaluate(()=>document.documentElement.classList.contains('print-on')));return r.join()==='1,true,5'&&off||[r,off]});
await t('teachers 15 questions',async()=>{await p.selectOption('#tc-topic','all');await p.locator('#tc-make').locator('xpath=ancestor::section').locator('.seg').first().locator('button',{hasText:'15'}).click();await p.click('#tc-make');await p.waitForTimeout(150);return await p.locator('#tc-quiz .pr-q').count()===15});
await t('teachers cards',async()=>{await p.click('#tc-cmake');await p.waitForTimeout(150);const n=await p.locator('#tc-cards .pr-card').count(),s=await p.locator('#tc-cards .pr-src').count();return n===6&&s===6||[n,s]});
// رسومات بيانية داخل المعلومات (1.11، وثلاثة في 1.12): عشرة رسوم تحت جواب معلومتها، بجدول أرقام، ولا تخرج عن عرض الجوال
await t('ten charts on existing facts',async()=>await p.evaluate(()=>Object.keys(CHARTS).length===10&&Object.keys(CHARTS).every(id=>KB_BY_ID[id]&&KB_BY_ID[id].c!=='glossary')));
await t('chart inside its fact with a table',async()=>{await p.goto(base+'#k-K97');await p.waitForTimeout(400);
  const d=p.locator('details.q[data-id="K97"]'),open=await d.evaluate(x=>x.open),c=await d.locator('figure.chart svg circle').count(),rows=await d.locator('.ch-tbl tbody tr').count();
  await d.locator('.ch-tbl summary').click();const tbl=await d.locator('.ch-tbl table').isVisible(),still=await d.evaluate(x=>x.open);return open&&c===8&&rows===8&&tbl&&still||[open,c,rows,tbl,still]});
await t('charts only on their own facts',async()=>{const ids=await p.$$eval('details.q figure.chart',f=>f.map(x=>x.closest('details.q').dataset.id+'='+x.dataset.chart)),want=await p.evaluate(()=>Object.keys(CHARTS).filter(id=>KB_BY_ID[id].c==='planets').length);
  return ids.length===want&&want>0&&ids.every(s=>s.split('=')[0]===s.split('=')[1])||ids});
await t('every chart fits a phone screen',async()=>{const bad=[];for(const id of await p.evaluate(()=>Object.keys(CHARTS))){await p.goto(base+'#k-'+id);await p.waitForTimeout(250);
  const r=await p.evaluate(id=>{const f=document.querySelector(`details.q[data-id="${id}"] figure.chart`);if(!f)return 'missing';const b=f.querySelector('svg').getBoundingClientRect();
    return document.documentElement.scrollWidth<=innerWidth&&b.left>=0&&b.right<=innerWidth&&b.height>20||[b.left,b.right,b.height,document.documentElement.scrollWidth];},id);if(r!==true)bad.push(id+':'+JSON.stringify(r));}return bad.length?bad:true});
await t('chart colors follow the theme',async()=>{const f=()=>p.evaluate(()=>getComputedStyle(document.querySelector('figure.chart .ch-c1')).fill);const a=await f();
  await p.evaluate(()=>{document.documentElement.dataset.theme='dark';});const d=await f();await p.evaluate(()=>{delete document.documentElement.dataset.theme;});return a!==d&&/106, 47, 245/.test(a)||[a,d]});
await t('chart in search results',async()=>{await p.goto(base);await p.waitForTimeout(300);await p.fill('#q','مم يتكون الكون');await p.waitForTimeout(150);
  const r=p.locator('.res',{has:p.locator('summary b',{hasText:'مم يتكون الكون؟'})}).first();await r.locator(':scope>summary').click();await p.waitForTimeout(80);
  const n=await r.locator('figure.chart svg rect.ch-m').count();await p.fill('#q','');return n===3||n});
// نشرة أفق توقفت (1.15.2): لا بطاقة ولا رابط سبستاك، وأسفل كل صفحة يدل على سجل التحديثات، وسطر الخصوصية بلا النشرة
await t('newsletter removed: no card on home, no Substack link anywhere',async()=>{await p.goto(base+'#home');await p.waitForTimeout(300);
  return await p.locator('#view .nl').count()===0&&await p.locator('a[href*="substack"],a[data-nl]').count()===0&&await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)});
await t('footer line points to the changelog (1.15.2)',async()=>{await p.goto(base+'#about');await p.waitForTimeout(250);const a=p.locator('footer #news-link');
  if(await a.count()!==1||await a.getAttribute('href')!=='#changelog'||await a.getAttribute('target')!==null)return 'link';
  const txt=await p.textContent('footer p.copy:has(#news-link)');await a.click();await p.waitForTimeout(300);
  return txt==='كل جديد أفق تجده هنا في الموقع، في سجل التحديثات.'&&await p.evaluate(()=>location.hash)==='#changelog'||txt});
await t('privacy line no longer names the newsletter, and names the poll (1.15.2, 2.1)',async()=>{await p.goto(base+'#about');await p.waitForTimeout(250);
  const s=await p.evaluate(()=>([...document.querySelectorAll('#rights li')].find(li=>li.textContent.startsWith('الخصوصية'))||{}).textContent||'');
  return !s.includes('نشرة')&&s.includes('على تعليقاته، وكم صوتًا نال كل خيار في استطلاع «تحديث أفق الجاي»، دون أن نحفظ نص أي سؤال.')&&s.includes('وما اخترته في الاستطلاع يُحفظ في متصفحك فقط')||s});
// رسالة وداع حُذفت في 2.2.4 (طلب خالد): لا بطاقة في الرئيسية، و#bye يفتح الرئيسية، ولا شيء من نصها في الموقع
await t('farewell letter removed: no card on home, #bye opens home, none of its text anywhere (2.2.4)',async()=>{await p.goto(base+'#home');await p.waitForTimeout(300);
  const card=await p.locator('#view .bye-card,a[href="#bye"]').count();await p.goto(base+'#bye');await p.waitForTimeout(300);
  const r=await p.evaluate(()=>({hero:!!document.querySelector('#view .hero'),bye:!!document.querySelector('#view .bye'),t:document.title,
    src:document.documentElement.outerHTML.includes('رحال الفلك')||document.documentElement.outerHTML.includes('رسالة وداع</h1>')}));
  return card===0&&r.hero&&!r.bye&&!r.t.includes('وداع')&&!r.src||{card,r};});
// مفاجأة رقم الإصدار (1.12): مؤثر «خلل» ثم بطاقة استوديو «قليتش»، وتختفي الحركة بعدها
await t('glitch egg plays its effect, then the studio card',async()=>{await p.goto(base+'#home');await p.waitForTimeout(200);
  for(let i=0;i<5;i++){await p.click('a.ver-link');await p.waitForTimeout(60);}await p.waitForTimeout(150);
  const up=await p.evaluate(()=>document.documentElement.classList.contains('up')); // 4.0: للسر مشهد ظهور جديد مرسوم، ثم بطاقته نفسها
  if(up)await p.waitForSelector('#egg-pop[data-egg=glitch]',{timeout:9000}).catch(()=>{});
  const fx=await p.locator('.egg-fx-glitch .fx-gl').textContent().catch(()=>null),bars=await p.locator('.egg-fx-glitch i').count();await p.waitForTimeout(1500);
  const d=await p.getAttribute('#egg-pop','data-egg').catch(()=>null),k=await p.locator('#egg-pop').textContent().catch(()=>''),left=await p.locator('.egg-fx').count(),jit=await p.evaluate(()=>document.body.classList.contains('egg-glitching'));
  await p.click('#egg-pop .btn-accent').catch(()=>{});await p.waitForTimeout(100);
  return (up||fx==='خلل'&&bars===7)&&d==='glitch'&&/استوديو قليتش/.test(k)&&/فوييجر/.test(k)&&left===0&&!jit||[fx,bars,d,k.slice(0,90),left,jit]});
// «لا تحسب زياراتي» (1.10.3، لخالد فقط): الرابط السري يوقف العدّ، والوصف لا يظهر للزوار إلا بعد الإيقاف
await t('no-count row hidden for visitors',async()=>{await p.goto(base+'#home');await p.waitForTimeout(150);await p.click('#set-open');await p.waitForTimeout(80);
  const h=await p.locator('#set-nc-row').isHidden();await p.click('#set-x');return h});
await t('secret link stops counting now',async()=>{await p.evaluate(()=>{window.__gc=[];window.goatcounter={count:o=>window.__gc.push(o)};});
  await p.goto(base+'#no-count');await p.waitForTimeout(250);const hash=await p.evaluate(()=>location.hash);
  await p.evaluate(()=>askCount('open'));const ev=await p.evaluate(()=>window.__gc.length),saved=await p.evaluate(()=>JSON.parse(localStorage.getItem('ufuq-set')||'{}').nocount);
  return hash==='#home'&&ev===0&&saved===true||[hash,ev,saved]});
await t('no-count row lets it come back',async()=>{await p.click('#set-open');await p.waitForTimeout(80);const vis=await p.locator('#set-nc-row').isVisible(),on=await p.getAttribute('#set-nc','aria-checked');
  await p.click('#set-nc');const saved=await p.evaluate(()=>JSON.parse(localStorage.getItem('ufuq-set')||'{}').nocount),hid=await p.locator('#set-nc-row').isHidden();await p.click('#set-x');
  return vis&&on==='true'&&saved===false&&hid||[vis,on,saved,hid]});
{const fs=require('fs'),html=fs.readFileSync(process.cwd()+'/site.html','utf8');
 const real=async(nocount,hash)=>{const c=await b.newContext();if(nocount)await c.addInitScript(()=>{try{localStorage.setItem('ufuq-set',JSON.stringify({nocount:true}))}catch(_){}});
   const q=await c.newPage(),seen=[];await q.route('**/*',r=>{const u=r.request().url();if(u.startsWith('https://ufuq-ai.github.io/')&&r.request().resourceType()==='document')return r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:html});if(/gc\.zgo\.at/.test(u))seen.push(u);return r.abort();});
   await q.goto('https://ufuq-ai.github.io/'+(hash||''));await q.waitForTimeout(800);await c.close();return seen.length;};
 await t('counter loads on the real site',async()=>{const n=await real(false);return n>=1||n});
 await t('counter not loaded with no-count',async()=>{const n=await real(true);return n===0||n});
 await t('counter not loaded on the secret link',async()=>{const n=await real(false,'#no-count');return n===0||n});
 // 1.13: زر «English»: في الموقع رابط نسبي إلى en/ على الصفحة نفسها، ومن عنوان آخر (مثل نسخة Claude) إلى الموقع
 await t('English button opens en/ on the same page',async()=>{const c=await b.newContext(),q=await c.newPage(),doc=(r,body)=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body});
   await q.route('**/*',r=>{const u=r.request().url();if(r.request().resourceType()!=='document')return r.abort();
     if(u.startsWith('https://ufuq-ai.github.io/en/'))return doc(r,'<!doctype html><title>en</title>');
     if(u.startsWith('https://ufuq-ai.github.io/')||u.startsWith('https://copy.example/'))return doc(r,html);return r.abort();});
   const go=async(u,want)=>{await q.goto(u);await q.waitForTimeout(500);await q.click('#set-open');await q.waitForTimeout(100);
     await Promise.all([q.waitForURL(/\/en\//,{timeout:5000}),q.click('#set-lang-en')]);return q.url()===want||q.url();};
   const r=[await go('https://ufuq-ai.github.io/#topic-ai','https://ufuq-ai.github.io/en/#topic-ai'),await go('https://ufuq-ai.github.io/#lab','https://ufuq-ai.github.io/en/'),
     await go('https://ufuq-ai.github.io/#k-G9','https://ufuq-ai.github.io/en/#glossary'),await go('https://copy.example/x/#about','https://ufuq-ai.github.io/en/#about')];
   await c.close();return r.every(x=>x===true)||r;});}
// «أفق يكلمك» (1.14): every moment in its own fresh visit, on Saudi time, with a fake clock where time matters
{const fwCtx=async(o={})=>{const c=await b.newContext({viewport:o.viewport||{width:400,height:860},colorScheme:'light',timezoneId:'Asia/Riyadh',...(o.mobile?{isMobile:true,hasTouch:true}:{}),...(o.ctx||{})});
   const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (talk): '+e.message));
   if(o.store)await q.addInitScript(s=>{if(!sessionStorage.getItem('fw-init')){sessionStorage.setItem('fw-init','1');for(const k in s)localStorage.setItem(k,JSON.stringify(s[k]));}},o.store);
   if(o.rnd!==undefined)await q.addInitScript(v=>{Math.random=()=>v;},o.rnd);
   await q.clock.install({time:new Date(o.time||'2026-12-07T12:00:00+03:00')});
   await q.goto(base+(o.hash||''));await q.waitForTimeout(300);return [c,q];};
 const bub=q=>q.evaluate(()=>{const e=document.querySelector('.fw-bub p');return e?e.textContent:'';});
 const later=async(q,ms)=>{await q.clock.runFor(ms);await q.waitForTimeout(60);};
 await t('talk: on by default, and its switch turns it off and on',async()=>{const [c,q]=await fwCtx();await q.click('#set-open');await q.waitForTimeout(100);
   const a=await q.getAttribute('#set-talk','aria-checked');await q.click('#set-talk');const s1=await q.evaluate(()=>JSON.parse(localStorage.getItem('ufuq-set')||'{}').talk);
   const b2=await q.getAttribute('#set-talk','aria-checked');await q.click('#set-talk');const c2=await q.getAttribute('#set-talk','aria-checked');await c.close();
   return a==='true'&&s1===false&&b2==='false'&&c2==='true'||{a,s1,b2,c2};});
 await t('talk: 2:14 after midnight, the bubble says so, never blocks a click, then goes away',async()=>{const [c,q]=await fwCtx({time:'2026-12-07T02:14:00+03:00',store:{'ufuq-visits':1}});
   await later(q,3000);const x=await bub(q);
   const thru=await q.evaluate(()=>{const r=document.querySelector('.fw-bub').getBoundingClientRect(),e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);
     return getComputedStyle(document.querySelector('.fw')).pointerEvents==='none'&&!(e&&e.closest('.fw'))&&r.right<=innerWidth&&r.left>=0;});
   await later(q,12000);const gone=await q.locator('.fw-bub').count();await c.close();
   return x.includes('الساعة 2:14 بعد منتصف الليل')&&thru&&gone===0||{x,thru,gone};});
 await t('talk (4.0.3): on a first visit the midnight line waits for the second page',async()=>{const [c,q]=await fwCtx({time:'2026-12-07T02:14:00+03:00'});await later(q,3000);const x=await bub(q);await q.evaluate(()=>{location.hash='topic-planets';});await q.waitForTimeout(200);await later(q,1500);const y=await bub(q);await c.close();return x===''&&y.includes('2:14')||{x,y};});
await t('sections (4.0.3): what a newcomer came for is first (questions under the text, hunt first in the lab, rocket before its mission, claims before the moon trial, no profile full of zeros)',async()=>{const [c,q]=await fwCtx(),r={},g=async(h,f)=>{await q.evaluate(h=>{location.hash=h;},h);await q.waitForTimeout(900);r[h]=await q.evaluate(f);};
   await g('topic-blackholes',"(()=>{const y=s=>document.querySelector(s).offsetTop;const k=[...document.querySelectorAll('.qlist>details')].map(d=>d.dataset.id);return k[0]==='K33'&&k.length===KQ.filter(e=>e.c==='blackholes').length&&!!(document.querySelector('.qs').compareDocumentPosition(document.querySelector('.facts'))&4);})()");
   await g('lab',"!!(document.querySelector('#hunt').compareDocumentPosition(document.querySelector('#x-hunt .k90-cta'))&4)");
   await g('rocket',"!!(document.querySelector('#rk-parts').compareDocumentPosition(document.querySelector('#rk-m'))&4)");
   await g('myths',"!!(document.querySelector('.my-list').compareDocumentPosition(document.querySelector('.mt-cta'))&4)");
   await g('games',"!!(document.querySelector('#gm-cards').compareDocumentPosition(document.querySelector('.gm-cons'))&4)");
   await g('build',"(()=>{document.querySelector('#rw-items button').click();return /ركّبت «.+» على المنصة\\. التالي: خزان/.test(document.querySelector('#rw-hint').textContent);})()");
   await c.close();return Object.values(r).every(x=>x===true)&&Object.keys(r).length===6||r;});
 await t('next question (4.0.3): one per answer, before the source, no loops, every id exists, and a tap opens the next one',async()=>{const [c,q]=await fwCtx({hash:'#topic-planets'});await q.waitForTimeout(600);
   const r=await q.evaluate(()=>{const N=Object.entries(NEXT_Q),bad=N.filter(([a,b])=>!KB_BY_ID['K'+a]||!KB_BY_ID['K'+b]||a===b).length;let loops=0;for(const [a] of N){let x=NEXT_Q[a],i=0;while(x&&i<400){if(x===a){loops++;break;}x=NEXT_Q[x];i++;}}const A=document.querySelector('details[data-id=K20]');A.open=true;const b=A.querySelectorAll('.next-q');return {n:N.length,bad,loops,one:b.length,first:!!(b[0].compareDocumentPosition(A.querySelector('.meta'))&4)};});
   await q.click('details[data-id=K20] .next-q');await q.waitForTimeout(900);r.open=await q.evaluate(()=>{const d=document.querySelector('details[data-id=K21]'),t=d.getBoundingClientRect().top;return d.open&&!d.hidden&&t>40&&t<200;});
   await q.evaluate(()=>{const d=document.querySelector('details[data-id=K30]');d.hidden=false;d.open=true;d.querySelector('.next-q').click();});await q.waitForTimeout(900);r.cross=await q.evaluate(()=>location.hash+' '+!!document.querySelector('details[data-id=K148][open]'));
   await c.close();return r.n>200&&!r.bad&&!r.loops&&r.one===1&&r.first&&r.open&&r.cross==='#topic-exploration true'||r;});
 await t('talk: the tenth visit is counted once, and said once',async()=>{const [c,q]=await fwCtx({store:{'ufuq-visits':9}});await later(q,3000);const x=await bub(q);
   await q.reload();await q.waitForTimeout(300);await later(q,3000);const y=await bub(q);
   const st=await q.evaluate(()=>[localStorage.getItem('ufuq-visits'),JSON.parse(localStorage.getItem('ufuq-fw')).seen.v10]);await c.close();
   return x.includes('زيارتك العاشرة')&&y===''&&st[0]==='10'&&st[1]===1||{x,y,st};});
 await t('talk: the 25th fact read',async()=>{const ids=Array.from({length:24},(_,i)=>'X'+i);const [c,q]=await fwCtx({store:{'ufuq-read':ids},hash:'#topic-planets'});
   await q.locator('#view details.q summary').first().click();await q.waitForTimeout(150);await later(q,1000);const x=await bub(q);await c.close();return x.includes('قرأت 25 معلومة')||x;});
 await t('talk: the end of a long page',async()=>{const [c,q]=await fwCtx({hash:'#topic-planets'});await q.keyboard.press('End');await q.waitForTimeout(200);await later(q,200);
   const x=await bub(q);await c.close();return x.includes('وصلت إلى آخر الصفحة')||x;});
 await t('talk: scrolling down fast by hand',async()=>{const [c,q]=await fwCtx({hash:'#glossary'});await q.click('.g-all');await q.evaluate(()=>scrollTo(0,0));await later(q,200);await q.mouse.move(200,400);
   for(let i=0;i<12;i++){await q.mouse.wheel(0,700);await q.waitForTimeout(25);}await later(q,200);const x=await bub(q);await c.close();return x.includes('على مهلك')||x;});
 await t('talk: still there after three quiet minutes, and half an hour later',async()=>{const [c,q]=await fwCtx();await q.clock.fastForward(181000);await later(q,100);const x=await bub(q);await later(q,12000);
   await q.clock.fastForward(1800000-193100+1000);await later(q,100);const y=await bub(q);await c.close();return x.includes('ما زلت هنا')&&y.includes('نصف ساعة')||{x,y};});
 await t('talk: copying a paragraph',async()=>{const [c,q]=await fwCtx({hash:'#topic-planets'});
   await q.evaluate(()=>{const p=[...document.querySelectorAll('#view p')].find(e=>e.textContent.length>80),r=document.createRange();r.selectNodeContents(p);getSelection().removeAllRanges();getSelection().addRange(r);});
   await q.keyboard.press('Control+C');await later(q,600);const x=await bub(q);await c.close();return x.includes('نسخت فقرة')||x;});
 await t('talk: turning the phone',async()=>{const [c,q]=await fwCtx({mobile:true,viewport:{width:390,height:844}});await q.setViewportSize({width:844,height:390});
   await q.waitForTimeout(300);await later(q,200);const x=await bub(q);await c.close();return x.includes('قلبت جوالك')||x;});
 await t('talk: the tab title when you leave, and when you come back',async()=>{const [c,q]=await fwCtx({hash:'#glossary'});const t0=await q.title();
   const vis=v=>q.evaluate(v=>{Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>v});document.dispatchEvent(new Event('visibilitychange'));},v);
   await vis('hidden');const a=await q.title();await vis('visible');const r=await q.title();await later(q,2600);const e=await q.title();await c.close();
   return a==='🌙 أفق ينتظرك…'&&r==='🚀 رجعت!'&&e===t0||{t0,a,r,e};});
 // 3.6 «تبويب حيّ»: كل اسم يأخذه التبويب، بالترتيب، في وقت من الساعة المزيفة
 const tabLog=q=>q.evaluate(()=>{window.__tab=[];new MutationObserver(m=>m.forEach(r=>r.addedNodes.forEach(n=>__tab.push(n.data)))).observe(document.querySelector('title'),{childList:true});});
 const tabSeen=async(q,ms)=>{await later(q,ms);return q.evaluate(()=>__tab.splice(0));};
 const tabVis=(q,v)=>q.evaluate(v=>{Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>v});document.dispatchEvent(new Event('visibilitychange'));},v);
 /* يقدّم الساعة حتى يكون الاسم في التبويب ناقصًا، في وسط الكتابة أو المسح. حتى 14 ثانية (3.7.2): دورة عدّ نادرة قد تؤخره */
 const tabMid=async(q,name)=>{await later(q,12500);for(let i=0;i<240;i++){const x=(await q.title()).replace(/_$/,'');if(x&&x!==name&&name.startsWith(x))return x;await q.clock.runFor(60);}return '';};
 await t('tab: whole for the first five seconds, then it types itself, with the moon, 3: and tonight’s moon in turn, then a countdown (3.6, 3.7)',async()=>{const [c,q]=await fwCtx({rnd:.99});await tabLog(q);
   const early=await tabSeen(q,4500),a=await tabSeen(q,72000);const moon=await q.evaluate(()=>({'محاق':'🌑','هلال متزايد':'🌒','تربيع أول':'🌓','أحدب متزايد':'🌔','بدر':'🌕','أحدب متناقص':'🌖','تربيع أخير':'🌗','هلال متناقص':'🌘'}[moonNow(moonTonight()).name]));await c.close();
   const N='أفق الذكاء',L='\u200e',want=['\u200f🌑🌒🌓🌔🌝',L+'3:'+L,'قمر الليلة '+moon],whole=a.filter(x=>x===N||want.includes(x)).filter((x,i,l)=>x!==l[i-1]);
   const cd=a.filter(x=>/^\u200e\d\d:\d\d:\d\d:\d\d\u200e$/.test(x)),sec=cd.map(x=>x.slice(1,-1).split(':').reduce((t,v,i)=>t+v*[86400,3600,60,1][i],0));
   /* 7 ديسمبر الساعة 12:01 ظهرًا بتوقيت السعودية، والبدر 24 ديسمبر 01:28 بالتوقيت العالمي: نحو 16 يومًا و16 ساعة */
   return early.length===0&&['أفق الذكاء_','أفق الذكا_','أفق_','أ_','_','قمر_',L+'3_'+L,L+'3:_'+L].every(x=>a.includes(x))&&a.every(x=>x.trim())&&a.every(x=>!/__/.test(x))
     &&whole.slice(0,6).join('|')===want.map(x=>N+'|'+x).join('|')&&cd.length===6&&sec.every((x,i)=>!i||sec[i-1]-x===1)&&Math.abs(sec[0]-(Date.UTC(2026,11,24,1,28)-Date.parse('2026-12-07T12:01:00+03:00'))/1e3)<300
     ||{early,whole,cd,a:a.slice(0,40)};});
 await t('tab: leave while it is half typed, and the whole name comes back (3.6)',async()=>{const [c,q]=await fwCtx({hash:'#glossary'});const n=await q.title(),mid=await tabMid(q,n);
   await tabVis(q,'hidden');const a=await q.title();await later(q,30000);const a2=await q.title();await tabVis(q,'visible');const r=await q.title();await later(q,2600);const e=await q.title();await tabLog(q);const on=(await tabSeen(q,5000)).includes(n+'_');await c.close();
   return n==='قاموس المصطلحات · أفق الذكاء'&&!!mid&&a==='🌙 أفق ينتظرك…'&&a2===a&&r==='🚀 رجعت!'&&e===n&&on||{n,mid,a,a2,r,e,on};});
 await t('tab: open another page while it is half typed, and print while it is half typed (3.6)',async()=>{const [c,q]=await fwCtx();const mid=await tabMid(q,'أفق الذكاء');
   await q.evaluate(()=>{location.hash='#glossary';});await q.waitForTimeout(200);const g=await q.title(),mid2=await tabMid(q,g);
   const pr=await q.evaluate(()=>{dispatchEvent(new Event('beforeprint'));const x=document.title;dispatchEvent(new Event('afterprint'));return x;});await tabLog(q);const on=(await tabSeen(q,7000)).includes(g+'_');await c.close();
   return !!mid&&g==='قاموس المصطلحات · أفق الذكاء'&&!!mid2&&pr===g&&on||{mid,g,mid2,pr,on};});
 await t('tab: still with reduced motion, red night mode, «أفق يكلمك» off, the installed app and search engines (3.6)',async()=>{const bad={};
   for(const [k,o] of Object.entries({motion:{ctx:{reducedMotion:'reduce'}},red:{store:{'ufuq-set':{red:true}}},talk:{store:{'ufuq-set':{talk:false}}},
     google:{ctx:{userAgent:'Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)'}},app:{app:1}})){
     const [c,q]=await fwCtx(o);if(o.app)await q.evaluate(()=>{const m=window.matchMedia.bind(window);window.matchMedia=x=>/standalone/.test(x)?{matches:true}:m(x);});
     await tabLog(q);const a=await tabSeen(q,25000);if(a.length)bad[k]=a.slice(0,5);await c.close();}
   return !Object.keys(bad).length||bad;});
 await t('tab: after moving to another page, the tenth name is whole, as Chrome keeps the first ten in its history (3.6)',async()=>{const [c,q]=await fwCtx();await later(q,9000);await tabLog(q);
   await q.evaluate(()=>{location.hash='#glossary';});await q.waitForTimeout(200);const a=(await tabSeen(q,12000)),n='قاموس المصطلحات · أفق الذكاء',i=a.indexOf(n);await c.close();return i>=0&&a[i+9]===n||{i,a:a.slice(0,14)};});
 await t('tab: its switch stops it at once with the whole name, and starts it again (3.6)',async()=>{const [c,q]=await fwCtx();await q.click('#set-open');await q.waitForTimeout(100);const mid=await tabMid(q,'أفق الذكاء');
   await q.click('#set-talk');const off=await q.title();await later(q,20000);const off2=await q.title();await tabLog(q);await q.click('#set-talk');const on=(await tabSeen(q,7000)).includes('أفق الذكاء_');await c.close();
   return !!mid&&off==='أفق الذكاء'&&off2===off&&on||{mid,off,off2,on};});
 await t('tab: the moon it shows is the phase the site names, every night of a month (3.6)',async()=>{const [c,q]=await fwCtx();const bad=await q.evaluate(()=>{const E={'محاق':'🌑','هلال متزايد':'🌒','تربيع أول':'🌓','أحدب متزايد':'🌔','بدر':'🌕','أحدب متناقص':'🌖','تربيع أخير':'🌗','هلال متناقص':'🌘'},r=[],got=new Set();
     for(let h=0;h<30*24;h+=3){const t=Date.now()+h*36e5,e=tabMoon(t),n=moonNow(t).name;got.add(e);if(E[n]!==e)r.push([h,n,e]);}if(got.size!==8)r.push([...got]);return r;});await c.close();return bad.length===0||bad.slice(0,5);});
 // 3.7: وجوه خالد وأشياء غامضة في التبويب، وحماية الاسم من الحفظ ناقصًا. كل اسم كامل من دورة بلا مؤشر، بترتيبه
 /* أول تتابع من إطارات العدّ (العدّاد أو الكيلومترات): الدورات صارت أقصر في 3.7.2، فقد تبدأ دورة عدّ ثانية في وقت الاختبار */
 const tabRun1=(a,re)=>{const i=a.findIndex(x=>re.test(x));let j=i;while(j>=0&&j<a.length&&re.test(a[j]))j++;return i<0?[]:a.slice(i,j);};
 const tabWhole=a=>a.filter(x=>x&&!x.endsWith('_')&&!x.endsWith('_\u200e')&&!x.endsWith('\u200b')&&!/^\u200e\d\d:/.test(x)).filter((x,i,l)=>x!==l[i-1]);
 await t('tab: all seven in turn, each face exactly as written, left to right (3.7)',async()=>{const [c,q]=await fwCtx({rnd:.99});await q.evaluate(()=>{tabC=4;tabAct=Date.now()+1e9;});await tabLog(q);
   const a=await tabSeen(q,130000);await c.close();const L='\u200e',w=tabWhole(a).filter(x=>x!=='أفق الذكاء');
   const want=['\u200f🌑🌒🌓🌔🌝',L+'3:'+L,'قمر الليلة',L+':)'+L,'ارفع رأسك ✨',L+':('+L,'\u200f🌚'];
   return want.every((x,i)=>w[i]&&w[i].startsWith(x))&&a.filter(x=>x.startsWith(L)).every(x=>x.endsWith(L))||{w,a:a.slice(0,30)};});
 await t('tab: «i see you :)» only after a quiet minute, once, and again after you move and go quiet (3.7)',async()=>{const [c,q]=await fwCtx({rnd:.99});
   await q.evaluate(()=>{window.__tt=[];new MutationObserver(()=>__tt.push([document.title,Date.now()])).observe(document.querySelector('title'),{childList:true});});
   const t0=await q.evaluate(()=>Date.now()),S='\u200ei see you :)\u200e';await later(q,140000);await q.mouse.move(100,300);await q.mouse.move(120,320);await later(q,100000);
   const a=await q.evaluate(()=>__tt);await c.close();const hit=a.filter((x,i)=>x[0]===S&&(!i||a[i-1][0]!==S+'_'&&!a[i-1][0].startsWith(S)));
   const firsts=a.filter((x,i)=>x[0]===S&&!a.slice(Math.max(0,i-12),i).some(y=>y[0]===S));
   return firsts.length===2&&firsts[0][1]-t0>=60000&&firsts[0][1]-t0<100000&&firsts[1][1]-t0>140000+60000||{t0,firsts:firsts.map(x=>x[1]-t0),n:hit.length};});
 await t('tab: after midnight on the visitor’s clock it asks «ليش صاحي؟ :)», and never by day (3.7)',async()=>{
   const run=async time=>{const [c,q]=await fwCtx({rnd:.99,time});await tabLog(q);const a=await tabSeen(q,40000);await c.close();return tabWhole(a);};
   const n=await run('2026-12-08T01:30:00+03:00'),d=await run('2026-12-08T13:30:00+03:00');
   return n[3]==='ليش صاحي؟ :)'&&!d.includes('ليش صاحي؟ :)')||{n,d};});
 await t('tab: the rare ones, >:3 and 📡 6EQUJ5 and the countdown, never in the first round (3.7)',async()=>{const r={};
   for(const [k,v] of Object.entries({cat:.01,cd:.12,wow:.2})){const [c,q]=await fwCtx({rnd:v});await tabLog(q);const a=await tabSeen(q,40000);await c.close();
     r[k]=[tabWhole(a).slice(0,4),tabRun1(a,/^\u200e\d\d:\d\d:\d\d:\d\d\u200e$/).length];}
   const L='\u200e',N='أفق الذكاء';
   return r.cat[0].join('|')===[N,'\u200f🌑🌒🌓🌔🌝',N,L+'>:3'+L].join('|')&&r.wow[0][3]===L+'📡 6EQUJ5'+L&&r.cd[0][2]===N&&r.cd[1]===6&&r.cat[1]===0||r;});
 await t('tab: the countdown counts to the real full moon, to the minute (3.7)',async()=>{const [c,q]=await fwCtx();
   /* أوقات البدر بالتوقيت العالمي: من جداول أطوار القمر في ناسا (فريد إسبيناك)، والأخير من وولفرام ألفا (12:17) */
   const r=await q.evaluate(()=>[['2025-01-01T00:00Z','2025-01-13T22:27Z'],['2026-02-20T00:00Z','2026-03-03T11:38Z'],['2026-12-07T09:00Z','2026-12-24T01:28Z'],['2026-12-24T01:30Z','2027-01-22T12:17Z']]
     .map(([f,w])=>[w,Math.round((tabFull(Date.parse(f))-Date.parse(w))/1000)]));await c.close();return r.every(x=>Math.abs(x[1])<=90)||r;});
 await t('tab: whole name at once when the mouse goes up to the browser’s bar, the page loses focus, Ctrl+D or a right click, and it carries on after (3.7)',async()=>{
   const [c,q]=await fwCtx({rnd:.99}),N='أفق الذكاء',r={};
   const ev=(k)=>q.evaluate(k=>{const h=document.documentElement;({up:()=>h.dispatchEvent(new MouseEvent('mouseleave',{clientY:-3})),down:()=>h.dispatchEvent(new MouseEvent('mouseenter',{clientY:5})),
     blur:()=>dispatchEvent(new Event('blur')),focus:()=>dispatchEvent(new Event('focus')),menu:()=>dispatchEvent(new MouseEvent('contextmenu',{bubbles:true}))})[k]();},k);
   for(const [k,on,off] of [['up','up','down'],['blur','blur','focus']]){const mid=await tabMid(q,N);await ev(on);const a=await q.title();await tabLog(q);const still=(await tabSeen(q,30000)).length;
     await ev(off);const back=(await tabSeen(q,8000)).includes(N+'_');r[k]=[!!mid,a,still,back];}
   for(const k of ['ctrl','menu']){const mid=await tabMid(q,N);if(k==='ctrl')await q.keyboard.press('Control+d');else await ev('menu');const a=await q.title();await tabLog(q);const back=(await tabSeen(q,8000)).includes(N+'_');r[k]=[!!mid,a,0,back];}
   await c.close();return Object.values(r).every(x=>x[0]&&x[1]===N&&x[2]===0&&x[3])||r;});
 await t('tab: on a phone the name rests whole for a second and a half between rounds, and blinks only four times, and the page fits the screen (3.7, 3.7.1, 3.7.2)',async()=>{const [c,q]=await fwCtx({rnd:.99,mobile:true,viewport:{width:390,height:844}});
   await q.evaluate(()=>{window.__tt=[];new MutationObserver(()=>__tt.push([document.title,Date.now()])).observe(document.querySelector('title'),{childList:true});});
   const t0=await q.evaluate(()=>Date.now());await later(q,70000);const a=await q.evaluate(t0=>__tt.map(x=>[x[0],x[1]-t0]),t0);
   const fit=await q.evaluate(()=>document.documentElement.scrollWidth<=innerWidth);await c.close();
   const end=a.findIndex((x,i)=>i>3&&x[0]==='أفق الذكاء'&&a[i-1][0].endsWith('_')&&a[i-1][0]!=='أفق الذكاء_'),gap=end>=0&&a[end+1]?a[end+1][1]-a[end][1]:0;
   const st=a.findIndex(x=>x[0]==='أفق الذكاء\u200b'),bl=st>=0?a.slice(st+1).findIndex(x=>x[0]!=='أفق الذكاء'&&x[0]!=='أفق الذكاء_'):-1,dur=bl>0?a[st+1+bl][1]-a[st][1]:0;
   return end>0&&gap>=1500&&gap<2500&&bl===8&&dur>=3000&&dur<3700&&fit||{end,gap,bl,dur,fit,a:a.slice(0,5)};});
 // 3.7.2: سفاري الآيفون يحذف علامات الاتجاه ويعرض الاسم باتجاه لغة الجهاز، فعلى جهاز بالعربي يُكتب الوجه مقلوبًا بعلامة من اليمين
 await t('tab: on a device in Arabic each face is written for right to left, so it still shows as written (3.7.2)',async()=>{const [c,q]=await fwCtx({rnd:.99,ctx:{locale:'ar-SA'}});
   await q.evaluate(()=>{tabC=4;tabAct=Date.now()+1e9;});await tabLog(q);const a=await tabSeen(q,100000);await c.close();const R='\u200f',L='\u200e',w=tabWhole(a);
   return [R+':3'+R,R+'(:'+R,R+'):'+R].every(x=>w.includes(x))&&a.includes(R+':_'+R)&&!a.some(x=>x.startsWith(L))&&w.includes('ارفع رأسك ✨')||{w,a:a.slice(0,30)};});
 await t('tab: five new rare ones, never in the first round, and the kilometres count up with the Earth (3.7.2)',async()=>{const r={};
   for(const [k,v] of Object.entries({gold:.25,km:.30,sirius:.33,fermi:.37,dot:.40})){const [c,q]=await fwCtx({rnd:v});await tabLog(q);const a=await tabSeen(q,40000);await c.close();
     r[k]=[tabWhole(a).slice(0,4),tabRun1(a,/^🌍 قطعنا [\d,]+ كم$/).map(x=>+x.replace(/\D/g,''))];}
   const N='أفق الذكاء',km=r.km[1],ok=(k,x)=>r[k][0].slice(0,3).join('|')===[N,'\u200f🌑🌒🌓🌔🌝',N].join('|')&&r[k][0][3]===x;
   return ok('gold','📀 يا ليت يجمعنا الزمان')&&ok('sirius','الشعرى ترانا في 2018')&&ok('fermi','أين الجميع؟')&&ok('dot','أنت هنا ·')
     &&km.length===6&&km.every((x,i)=>!i||Math.abs(x-km[i-1]-30)<=1)&&km[0]>300&&km[0]<1200&&!r.gold[1].length||r;});
 // 3.7.3: إشارات «آليات القتل»، كل واحدة بنصها، و«_» في آخرها هو المؤشر نفسه فلا يُكتب مرتين
 await t('tab: the Murder Drones signals, each exactly as written, never in the first round (3.7.3)',async()=>{const r={},L='\u200e',N='أفق الذكاء';
   const want=[[.43,L+'>:)'+L],[.45,L+'callback complete'+L,L+'callback complete_'+L],[.47,L+'admin override'+L,L+'admin override_'+L],[.49,L+'solve.'+L],[.51,L+'giggle.'+L],
     [.53,L+'*giggle*'+L],[.55,L+'>:D'+L],[.57,'📡 إشارة من Copper-9'],[.59,L+'⚠ overheating'+L]];
   for(const [v] of want){const [c,q]=await fwCtx({rnd:v});await tabLog(q);const a=await tabSeen(q,40000);await c.close();r[v]=[tabWhole(a).slice(0,4),a];}
   const bad=want.filter(([v,x,y])=>{const [w,a]=r[v];return w.slice(0,3).join('|')!==[N,'\u200f🌑🌒🌓🌔🌝',N].join('|')||w[3]!==x||y&&!a.includes(y)||a.some(z=>z.includes('__'));});
   return bad.length===0||bad.map(([v])=>[v,r[v][0]]);});
 await t('tab: on a device in Arabic >:) is written for right to left too, and >:D stays left to right (3.7.3)',async()=>{const r={},R='\u200f',L='\u200e';
   for(const v of [.43,.55]){const [c,q]=await fwCtx({rnd:v,ctx:{locale:'ar-SA'}});await tabLog(q);const a=await tabSeen(q,40000);await c.close();r[v]=tabWhole(a).filter(x=>!x.endsWith('_\u200f')).slice(0,4);}
   return r[.43][3]===R+'(:<'+R&&r[.55][3]===L+'>:D'+L||r;});
 // 3.7.1: سفاري الآيفون لا يُظهر الاسم إلا في قائمة التبويبات، ولا يخبر الصفحة حين تُفتح، وقد تفقد فيها التركيز
 await t('tab: on a phone it keeps going when the page loses focus, and while hidden it plays from «أفق ينتظرك…» for five minutes, then rests on it (3.7.1)',async()=>{
   const [c,q]=await fwCtx({rnd:.99,mobile:true,viewport:{width:390,height:844}}),N='أفق الذكاء',W='🌙 أفق ينتظرك…',L='\u200e';await tabLog(q);await later(q,7000);
   await q.evaluate(()=>dispatchEvent(new Event('blur')));const fb=await tabSeen(q,10000);await q.evaluate(()=>dispatchEvent(new Event('focus')));await later(q,40000);
   await tabVis(q,'hidden');const a=await q.title();await tabLog(q);const h=await tabSeen(q,60000);
   await tabVis(q,'visible');const r=await q.title();await later(q,2600);const e=await q.title();
   await tabVis(q,'hidden');await later(q,330000);const z=await q.title();await tabLog(q);const z2=await tabSeen(q,60000);await c.close();
   return fb.length>10&&a===W&&h.includes(W+'_')&&h.includes('🌙 أفق_')&&h.some(x=>x.startsWith(L))&&h.every(x=>x!==N&&!x.startsWith('أفق الذ'))
     &&r==='🚀 رجعت!'&&e===N&&z===W&&z2.length===0||{fb:fb.length,a,h:h.slice(0,30),r,e,z,z2};});
 await t('tab: on a computer a hidden page still rests on «أفق ينتظرك…» and a lost focus still stops it (3.7.1)',async()=>{
   const [c,q]=await fwCtx({rnd:.99}),W='🌙 أفق ينتظرك…';await later(q,8000);await tabVis(q,'hidden');await tabLog(q);const h=await tabSeen(q,60000);const a=await q.title();await c.close();
   return h.length===0&&a===W||{h,a};});
 await t('talk: AI Horizon’s birthday, 27 November 2027 on Saudi time',async()=>{const [c,q]=await fwCtx({time:'2027-11-26T22:30:00+00:00'});await later(q,3000);const x=await bub(q);await c.close();
   return x.includes('عيد ميلاد أفق')&&x.includes('دورة كاملة')||x;});
 await t('talk: a greeting in the console for developers',async()=>{const c=await b.newContext();const q=await c.newPage();const m=[];q.on('console',x=>m.push(x.text()));
   await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await q.goto(base);await q.waitForTimeout(300);await c.close();return m.some(x=>x.includes('تفتّش في الكود؟'))||m;});
 await t('talk: three bubbles at most in one visit',async()=>{const [c,q]=await fwCtx();const n=[];
   for(let i=0;i<5;i++){await q.evaluate(i=>fwSay('t'+i,'جملة '+i),i);await q.waitForTimeout(60);n.push(await bub(q));await later(q,12000);}await c.close();
   return n.join('|')==='جملة 0|جملة 1|جملة 2||'||n;});
 await t('talk: switched off, it says nothing and counts nothing',async()=>{const m=[];const [c,q]=await fwCtx({store:{'ufuq-visits':9,'ufuq-set':{talk:false}},time:'2026-12-07T02:14:00+03:00'});
   await later(q,3000);const x=await bub(q);await q.keyboard.press('End');await later(q,500);const y=await bub(q);
   await q.evaluate(()=>{Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>'hidden'});document.dispatchEvent(new Event('visibilitychange'));});
   const tt=await q.title();const v=await q.evaluate(()=>localStorage.getItem('ufuq-visits'));await c.close();return x===''&&y===''&&!tt.includes('🌙')&&v==='9'||{x,y,tt,v};});
 await t('talk: in the privacy paragraph',async()=>{await p.goto(base+'#about');await p.waitForTimeout(150);return (await p.textContent('#view')).includes('أما «أفق يكلمك» فيعتمد على ساعة جهازك');});
 // 1.15 «أفق يتذكرك»: a line for each topic, back after a long time, on this day, the biggest text, red night mode, lines that take turns
 const tab=async(c,hash)=>{const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (talk): '+e.message));
   await q.goto(base+(hash||''));await q.waitForTimeout(300);return q;};
 const T0=Date.parse('2026-12-07T12:00:00+03:00');
 await t('talk: a line for each topic, after three seconds there, said once ever',async()=>{const [c,q]=await fwCtx({hash:'#topic-blackholes'});await later(q,1500);const a=await bub(q);
   await later(q,1700);const x=await bub(q);const q2=await tab(c,'#topic-blackholes');await later(q2,4000);const y=await bub(q2);
   await q2.evaluate(()=>{location.hash='#topic-ai';});await later(q2,3500);const z=await bub(q2);await c.close();
   return a===''&&x.includes('ادخل بهدوء… فهنا حتى الضوء لا يستطيع الهرب')&&y===''&&z==='هذا القسم عن أقاربي.'||{a,x,y,z};});
 await t('talk: leaving a topic within three seconds, nothing is said about it',async()=>{const [c,q]=await fwCtx({hash:'#topic-planets'});await later(q,1000);
   await q.evaluate(()=>{location.hash='#glossary';});await later(q,4000);const x=await bub(q);
   const s=await q.evaluate(()=>(JSON.parse(localStorage.getItem('ufuq-fw')||'{}').seen||{})['t-planets']);await c.close();return x===''&&!s||{x,s};});
 await t('talk: back after 40 days (the Earth went about 103 million km), and the tenth visit waits its turn',async()=>{
   const [c,q]=await fwCtx({store:{'ufuq-visits':9,'ufuq-fw':{last:T0-40*864e5}}});await later(q,3000);const x=await bub(q);await later(q,10000);const y=await bub(q);
   const last=await q.evaluate(()=>JSON.parse(localStorage.getItem('ufuq-fw')).last);await c.close();
   const [c2,q2]=await fwCtx({store:{'ufuq-fw':{last:T0-400*864e5}}});await later(q2,3000);const z=await bub(q2);await c2.close();
   return x==='غبت عنا 40 يومًا! وفي غيابك قطعت الأرض نحو 103 ملايين كيلومتر حول الشمس.'&&y.includes('زيارتك العاشرة')&&last>=T0&&z.includes('دارت الأرض حول الشمس دورة كاملة')||{x,y,last,z};});
 await t('talk: on this day (17 June) away from the home page, and not after the home page showed it',async()=>{
   const [c,q]=await fwCtx({time:'2027-06-17T12:00:00+03:00',hash:'#glossary'});await later(q,3000);const x=await bub(q);await c.close();
   const [c2,q2]=await fwCtx({time:'2027-06-17T12:00:00+03:00'});await later(q2,3000);const y=await bub(q2);
   await q2.evaluate(()=>{location.hash='#glossary';});await later(q2,3000);const z=await bub(q2);await c2.close();
   return x==='في مثل هذا اليوم قبل 42 عامًا، انطلق سلطان بن سلمان، أول رائد فضاء عربي ومسلم.'&&y===''&&z===''||{x,y,z};});
 await t('talk: the biggest text size, said once Settings is closed',async()=>{const [c,q]=await fwCtx();await q.click('#set-open');await q.waitForTimeout(100);
   await q.click('#set-fs button[data-v="1.3"]');await later(q,2500);const a=await bub(q);await q.click('#set-x');await later(q,2500);const x=await bub(q);await c.close();
   return a===''&&x.includes('أشعر الآن أنني أصرخ')||{a,x};});
 await t('talk: silent in red night mode, and turning it on hides the bubble at once',async()=>{
   const [c,q]=await fwCtx({time:'2026-12-07T02:14:00+03:00',store:{'ufuq-set':{red:true}}});await later(q,3000);const x=await bub(q);
   const v=await q.evaluate(()=>localStorage.getItem('ufuq-visits'));await c.close();
   const [c2,q2]=await fwCtx({time:'2026-12-07T02:14:00+03:00',store:{'ufuq-visits':1}});await later(q2,3000);const y=await bub(q2);
   await q2.click('#set-open');await q2.waitForTimeout(100);await q2.click('#set-red');const n=await q2.locator('.fw-bub').count();await c2.close();
   return x===''&&v==='1'&&y.includes('الساعة 2:14')&&n===0||{x,v,y,n};});
 await t('talk: lines that take turns, so the end of the page says something new next time',async()=>{const [c,q]=await fwCtx({hash:'#topic-planets'});const r=[];
   for(let i=0;i<4;i++){const p2=i?await tab(c,'#topic-planets'):q;await p2.keyboard.press('End');await p2.waitForTimeout(200);await later(p2,200);r.push(await bub(p2));}
   await c.close();return r[0].startsWith('وصلت إلى آخر الصفحة')&&r[1].startsWith('هذه نهاية الصفحة، لا نهاية الكون')&&r[2].startsWith('آخر الصفحة!')&&r[3]===r[0]||r;});
}
// إشارة أفق (2.0): رسالة رمزية تنطلق في أول لحظة من 2027 بتوقيت السعودية. الساعة مزيفة: الوقت يجري، وrunFor يقفز
{const sgCtx=async(time,hash,o={})=>{const c=await b.newContext({viewport:{width:390,height:844},colorScheme:'light',timezoneId:'Asia/Riyadh'});
   const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (signal): '+e.message));
   if(o.store)await q.addInitScript(s=>{if(!sessionStorage.getItem('sg-init')){sessionStorage.setItem('sg-init','1');for(const k in s)localStorage.setItem(k,JSON.stringify(s[k]));}},o.store);
   await q.clock.install({time:new Date(time)});await q.goto((o.base||base)+hash);await q.waitForTimeout(300);return [c,q];};
 const later=async(q,ms)=>{await q.clock.runFor(ms);await q.waitForTimeout(60);};
 const bub=q=>q.evaluate(()=>{const e=document.querySelector('.fw-bub p');return e?e.textContent:'';});
 const items=q=>q.evaluate(()=>Object.fromEntries([...document.querySelectorAll('.sg-m')].map(li=>[li.dataset.k,{c:li.className.replace('sg-m','').trim(),w:li.querySelector('.sg-w').textContent,st:li.querySelector('.sg-st').textContent}])));
 await t('signal: before launch, a countdown to the first moment of 2027 and every stop with its time, Saudi time (2.0)',async()=>{
   const [c,q]=await sgCtx('2026-12-08T23:00:00+03:00','#signal');
   const r=await q.evaluate(()=>({t:document.title,cd:['#sg-d','#sg-h','#sg-mi','#sg-se'].map(s=>document.querySelector(s).textContent),
     note:document.querySelector('.sg-note').textContent,msg:[...document.querySelectorAll('.sg-msg blockquote p')].map(p=>p.textContent.replace(/\u00a0/g,' ')),sig:document.querySelector('.sg-msg figcaption').textContent,
     n:document.querySelectorAll('.sg-m').length,ov:document.documentElement.scrollWidth-innerWidth,srcs:document.querySelectorAll('.sg-m .src-link').length}));
   const m=await items(q);await c.close();
   const ok=r.t==='إشارة أفق · أفق الذكاء'&&r.cd.join()==='23,01,00,00'&&r.note.startsWith('هذه رسالة رمزية: الموقع لا يرسل إشارة حقيقية إلى الفضاء.')
     &&r.msg.join('|')==='مرحبًا من أفق! إن كنت تقرأ هذا، فأنت أبعد قارئ عندنا.|نحن موسوعة صغيرة على كوكب اسمه الأرض، وردّك سيصلنا بعد سنين، فلا تستعجل.|وإن نقلت عنّا شيئًا… فلا تنسَ أن تذكر المصدر 😉'
     &&r.sig==='من أفق الذكاء، ومن كل من زاره'&&r.n===30&&r.ov<=0&&r.srcs>=30
     &&m.go.c==='next'&&m.moon.w==='12:00:01 ص'&&m.moon.st==='بعد 1.3 ثانية من الانطلاق'&&m.sun.w==='12:08:10 ص'&&m.sun.st==='بعد 8 دقائق و10 ثوانٍ من الانطلاق'
     &&m.mars.w==='12:07:36 ص'&&m.mercury.w==='12:11:58 ص'&&m.v1.w==='2 يناير، 12:03:29 ص'&&m.v1.st==='بعد 24 ساعة و3 دقائق من الانطلاق'
     &&m.ly.w==='1 يناير 2028، 6:00 ص'&&m.proxima.w==='31 مارس 2031'&&m.proxima.st==='بعد 4 سنوات وشهرين من الانطلاق'&&m.barnard.w==='15 ديسمبر 2032'
     &&m.acen.w==='نحو مايو 2031'&&m.sirius.w==='نحو أغسطس 2035'&&m.aldebaran.w==='نحو 2093'&&m.aldebaran.st==='بعد نحو 66 سنة من الانطلاق'&&m.m31.w==='بعد نحو 2.5 مليون سنة';
   return ok||{r,go:m.go,moon:m.moon,sun:m.sun,v1:m.v1,ly:m.ly,px:m.proxima,ad:m.aldebaran};});
 await t('signal: after launch, the distance live, where it is now, and the stops passed (2.0)',async()=>{
   const [c,q]=await sgCtx('2027-01-01T00:08:12+03:00','#signal');
   const r=await q.evaluate(()=>({km:+document.querySelector('#sg-km').textContent.replace(/,/g,''),age:document.querySelector('#sg-age').textContent,
     a:document.querySelector('#sg-a').textContent,b:document.querySelector('#sg-b').textContent,nx:document.querySelector('#sg-nx').textContent,w:document.querySelector('#sg-bar').style.width,ov:document.documentElement.scrollWidth-innerWidth}));
   await q.waitForTimeout(400);const km2=await q.evaluate(()=>+document.querySelector('#sg-km').textContent.replace(/,/g,''));const m=await items(q);await c.close();
   return r.km>147.4e6&&r.km<148.6e6&&km2>r.km&&/^انطلقت قبل 8 دقائق و1[23] ثانية$/.test(r.age)&&r.a==='بين الشمس'&&r.b==='وعطارد'&&/^تصل إلى عطارد بعد 3 دقائق و4[4-6] ثانية$/.test(r.nx)&&parseFloat(r.w)>0&&parseFloat(r.w)<10
     &&m.sun.c==='past'&&m.mercury.c==='next'&&m.mars.st==='✓ وصلتها الآن'&&m.moon.st==='✓ وصلتها قبل 8 دقائق'&&m.go.st==='✓ انطلقت قبل 8 دقائق'&&/^تصلها بعد 3 دقائق و4[4-6] ثانية$/.test(m.mercury.st)
     &&m.ly.st==='تصلها بعد سنة'&&m.sirius.st==='تصلها بعد نحو 8 سنوات و7 أشهر'&&m.gc.st===''&&r.ov<=0||{r,km2,sun:m.sun,me:m.mercury,mars:m.mars,ly:m.ly,si:m.sirius};});
 await t('signal: watching, the moment it leaves Earth and the moment it reaches the Sun are said out loud (2.0)',async()=>{
   const [c,q]=await sgCtx('2026-12-31T23:59:55+03:00','#signal');await q.clock.pauseAt(new Date('2026-12-31T23:59:58+03:00'));const cd=await q.evaluate(()=>['#sg-d','#sg-h','#sg-mi','#sg-se'].map(s=>document.querySelector(s).textContent).join());
   await later(q,2500);const go=await q.evaluate(()=>({now:document.querySelector('#sg-now').textContent,role:document.querySelector('#sg-now').getAttribute('role'),km:!!document.querySelector('#sg-km'),past:document.querySelector('.sg-m[data-k=go]').className}));
   await q.clock.setSystemTime(new Date('2027-01-01T00:08:08+03:00'));await later(q,3500);
   const sun=await q.evaluate(()=>({now:document.querySelector('#sg-now').textContent,c:document.querySelector('.sg-m[data-k=sun]').className}));await later(q,9000);
   const gone=await q.evaluate(()=>document.querySelector('#sg-now').textContent);await c.close();
   return cd==='0,00,00,02'&&go.now==='انطلقت الإشارة الآن! 📡'&&go.role==='status'&&go.km&&go.past.includes('past')&&sun.now==='وصلت الإشارة الآن إلى الشمس ✨'&&sun.c.includes('past')&&gone===''||{cd,go,sun,gone};});
 await t('signal: Voyager 1 a day and three minutes later, then the nearest star on 31 March 2031 (2.0)',async()=>{
   const [c,q]=await sgCtx('2027-01-02T00:04:00+03:00','#signal');const a=await items(q);const nx=await q.evaluate(()=>document.querySelector('#sg-nx').textContent);
   await q.clock.setSystemTime(new Date('2031-03-31T16:00:00+03:00'));await later(q,1200);const b2=await items(q);const age=await q.evaluate(()=>document.querySelector('#sg-age').textContent);await c.close();
   return a.v1.c==='past'&&a.v1.st==='✓ وصلتها الآن'&&a.ly.c==='next'&&nx==='تصل إلى مسافة سنة ضوئية بعد 11 شهرًا و30 يومًا'
     &&b2.proxima.c==='past'&&/^✓ وصلتها قبل 4[0-4] دقيقة$/.test(b2.proxima.st)&&b2.acen.c==='next'&&b2.acen.st==='تصلها بعد نحو شهرين'&&age==='انطلقت قبل 4 سنوات وشهرين، أي 4.25 سنة ضوئية'||{a:[a.v1,a.ly,nx],b:[b2.proxima,b2.acen,age]};});
 await t('signal: the home card counts down, then follows the signal live, and opens its page; right after the top since 2.7.2 (2.0)',async()=>{
   const [c,q]=await sgCtx('2026-12-08T22:59:00+03:00','#home');const card=q.locator('#view a.sg-card');
   const a=await q.evaluate(()=>{const x=document.querySelector('#view a.sg-card');return x&&{h:x.querySelector('h3').textContent,href:x.getAttribute('href'),go:x.querySelector('.sg-go').textContent,
     prev:!!(e=>e.id==='kf-home'?e.previousElementSibling:e)(x.closest('section').previousElementSibling).querySelector('#topics')};}); /* 4.0.3: بعد مواضيع الموسوعة، ومكان الاحتفال بينهما أيامه فقط */
   await q.clock.setSystemTime(new Date('2027-01-01T00:08:12+03:00'));await later(q,1100);
   const b2=await q.evaluate(()=>{const x=document.querySelector('#view a.sg-card');return {h:x.querySelector('h3').textContent,p:x.querySelector('p').textContent,go:x.querySelector('.sg-go').textContent};});
   await card.click();await q.waitForTimeout(300);const h=await q.evaluate(()=>location.hash);await c.close();
   return a&&a.h==='رسالتنا إلى الكون تنطلق بعد 23 يومًا وساعة'&&a.href==='#signal'&&a.go==='اعرف أكثر ←'&&a.prev
     &&/^قطعت إشارتنا 14[78],\d{3},\d{3} كم$/.test(b2.h)&&/^تجاوزت الشمس، وتصل إلى عطارد بعد 3 دقائق و4[2-6] ثانية\.$/.test(b2.p)&&b2.go==='تابع رحلتها ←'&&h==='#signal'||{a,b2,h};});
 await t('signal: Ufuq tells it once: the evening before, the launch and the big stops, never on home or its page, never a week late (2.0)',async()=>{
   let [c,q]=await sgCtx('2026-12-31T20:00:00+03:00','#about');await later(q,3000);const eve=await bub(q);await c.close();
   [c,q]=await sgCtx('2026-12-31T20:00:00+03:00','#about',{store:{'ufuq-fw':{seen:{'sg-eve':1}}}});await later(q,3000);const eve2=await bub(q);await c.close();
   [c,q]=await sgCtx('2027-01-01T00:05:00+03:00','#about');await later(q,3000);const go=await bub(q);await c.close();
   [c,q]=await sgCtx('2027-01-01T00:05:00+03:00','#home');await later(q,3000);const home=await bub(q);await q.evaluate(()=>{location.hash='#about';});await later(q,1500);const home2=await bub(q);
   const seen=await q.evaluate(()=>!!JSON.parse(localStorage.getItem('ufuq-fw')).seen['sg-go']);await c.close();
   [c,q]=await sgCtx('2027-01-01T00:20:00+03:00','#signal');await later(q,3000);const pg=await bub(q);await c.close();
   [c,q]=await sgCtx('2027-01-01T00:20:00+03:00','#quiz');await later(q,3000);const sun=await bub(q);await c.close();
   [c,q]=await sgCtx('2027-01-03T12:00:00+03:00','#about');await later(q,3000);const v1=await bub(q);await c.close();
   [c,q]=await sgCtx('2027-01-09T12:00:00+03:00','#about');await later(q,3000);const late=await bub(q);await c.close();
   [c,q]=await sgCtx('2031-04-03T12:00:00+03:00','#about');await later(q,3000);const px=await bub(q);await c.close();
   const no=x=>!x.includes('إشارة');
   return eve==='الليلة، في أول لحظة من 2027، تنطلق «إشارة أفق» برسالتنا إلى الكون 📡 تجدها في الرئيسية.'&&no(eve2)&&go==='انطلقت «إشارة أفق» قبل 5 دقائق 📡 تابع رحلتها من الرئيسية.'
     &&no(home)&&no(home2)&&seen&&no(pg)&&sun==='وصلت «إشارة أفق» إلى الشمس قبل 11 دقيقة ☀️ تابع رحلتها من الرئيسية.'&&v1==='وصلت «إشارة أفق» إلى فوييجر 1، أبعد ما صنعه الإنسان، قبل يوم 📡'
     &&no(late)&&px==='وصلت «إشارة أفق» إلى بروكسيما قنطورس، أقرب نجم إلى الشمس، قبل يومين ✨'||{eve,eve2,go,home,home2,seen,pg,sun,v1,late,px};});
 await t('signal: the English edition has no signal page, card or bubble (2.0)',async()=>{
   const [c,q]=await sgCtx('2027-01-01T00:05:00+03:00','#signal',{base:'file://'+process.cwd()+'/en.html'});await later(q,3000);
   const r=await q.evaluate(()=>({h:location.hash,card:document.querySelectorAll('.sg-card,.sg-live').length,b:(document.querySelector('.fw-bub p')||{}).textContent||''}));await c.close();
   return r.h==='#home'&&r.card===0&&!/إشارة|signal/i.test(r.b)||r;});}
// استطلاع «تحديث أفق الجاي» (2.1): صوت واحد لكل جهاز، والصوت حدث في العدّاد (نلتقطه هنا بعدّاد مزيف)
{const plCtx=async(time,hash,o={})=>{const c=await b.newContext({viewport:{width:390,height:844},colorScheme:'light',timezoneId:'Asia/Riyadh'});
   const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (poll): '+e.message));
   await q.addInitScript(v=>{window.__gc=[];window.goatcounter={count:x=>window.__gc.push(x)};try{localStorage.setItem('ufuq-set',JSON.stringify({talk:false}));if(v)localStorage.setItem('ufuq-poll',JSON.stringify(v));}catch(_){}},o.vote||null);
   await q.clock.install({time:new Date(time)});await q.goto((o.base||base)+hash);await q.waitForTimeout(300);return [c,q];};
 const look=q=>q.evaluate(()=>{const p=document.querySelector('#view .poll');return p?{h:p.querySelector('h3').textContent,opts:[...p.querySelectorAll('.poll-o')].map(l=>l.dataset.k).sort().join(),
   titles:[...p.querySelectorAll('.poll-o b')].map(b=>b.textContent).sort().join('|'),dis:(p.querySelector('.poll-go button')||{}).disabled,left:(p.querySelector('.poll-go .muted')||{}).textContent,
   done:(p.querySelector('.poll-done')||{}).textContent||'',gc:window.__gc.filter(x=>!/^visit-/.test(x.path)),ov:document.documentElement.scrollWidth-innerWidth}:null;});
 await t('poll: home shows four ideas below the signal card, one vote per device counted as an event (2.1, 2.7.2)',async()=>{
   const [c,q]=await plCtx('2026-12-09T13:00:00+03:00','#home');
   const a=await look(q),order=await q.evaluate(()=>{const s=[...document.querySelectorAll('#view section')];return s.findIndex(x=>x.classList.contains('poll-sec'))-s.findIndex(x=>x.classList.contains('sg-sec'));});
   await q.click('#view .poll-o[data-k="stars"]');const en=await q.evaluate(()=>!document.querySelector('#view .poll-go button').disabled&&document.querySelector('#view .poll-o[data-k="stars"]').classList.contains('on'));
   await q.click('#view .poll-go button');await q.waitForTimeout(100);const v=await look(q),ls=await q.evaluate(()=>localStorage.getItem('ufuq-poll'));
   await q.goto(base+'#about');await q.waitForTimeout(150);await q.goto(base+'#home');await q.waitForTimeout(300);const r2=await look(q);await q.goto(base+'#changelog');await q.waitForTimeout(300);const cl=await look(q);await c.close();
   return a&&a.h==='اختر تحديث أفق الجاي'&&a.opts==='cosmic,moon,planet,stars'&&a.titles==='اصنع كوكبك|التقويم الكوني|خريطة القمر|نجوم سمّاها العرب'&&a.dis===true
     &&a.left==='ينتهي بعد 3 أيام و11 ساعة'&&a.ov<=0&&order>0&&en
     &&v.done==='✓ صوّتَّ لـ«نجوم سمّاها العرب». شكرًا! نعلن النتيجة في «سجل التحديثات» بعد انتهاء التصويت، آخر يوم السبت 12 ديسمبر بتوقيت السعودية.'
     &&v.gc.length===1&&v.gc[0].path==='poll-p1-stars'&&v.gc[0].event===true&&v.gc[0].title==='استطلاع التحديث الجاي: نجوم سمّاها العرب'&&ls==='{"p1":"stars"}'
     &&r2.done===v.done&&r2.opts===''&&r2.gc.length===1&&cl&&cl.done===v.done&&cl.gc.length===1||{a,order,en,v,ls,r2,cl};});
 await t('poll: also at the top of the changelog, and voting there counts once (2.1)',async()=>{
   const [c,q]=await plCtx('2026-12-12T23:30:00+03:00','#changelog');
   const a=await look(q),top=await q.evaluate(()=>{const p=document.querySelector('#view .poll'),s=document.querySelector('#view .cl-sum');return !!p&&!!(p.compareDocumentPosition(s)&Node.DOCUMENT_POSITION_FOLLOWING);});
   await q.click('#view .poll-o[data-k="moon"]');await q.click('#view .poll-go button');await q.waitForTimeout(100);const v=await look(q);await c.close();
   return a&&a.opts==='cosmic,moon,planet,stars'&&a.left==='ينتهي بعد 30 دقيقة'&&top&&v.gc.length===1&&v.gc[0].path==='poll-p1-moon'&&v.done.startsWith('✓ صوّتَّ لـ«خريطة القمر»')||{a,top,v};});
 await t('poll: closes at the end of Saturday 12 December, leaves the home page at once, says so in the changelog for a week, then leaves (2.1, 2.7.2)',async()=>{
   const [c,q]=await plCtx('2026-12-13T00:00:01+03:00','#home',{vote:{p1:'planet'}});const h=await look(q);await q.goto(base+'#changelog');await q.waitForTimeout(300);const a=await look(q);await c.close();
   const [c2,q2]=await plCtx('2026-12-13T09:00:00+03:00','#changelog');const b2=await look(q2);await c2.close();
   const [c3,q3]=await plCtx('2026-12-20T00:00:01+03:00','#home');const h3=await look(q3);await q3.goto(base+'#changelog');await q3.waitForTimeout(300);const cl3=await look(q3);await c3.close();
   return a&&a.opts===''&&a.done==='انتهى التصويت، شكرًا لكل من صوّت! نعلن النتيجة قريبًا في «سجل التحديثات». واخترتَ «اصنع كوكبك».'
     &&h===null&&b2&&b2.done==='انتهى التصويت، شكرًا لكل من صوّت! نعلن النتيجة قريبًا في «سجل التحديثات».'&&h3===null&&cl3===null||{h,a,b2,h3,cl3};});
 await t('poll: the English edition has no poll (2.1)',async()=>{
   const [c,q]=await plCtx('2026-12-09T13:00:00+03:00','#home',{base:'file://'+process.cwd()+'/en.html'});const r=await q.evaluate(()=>document.querySelectorAll('.poll').length);await c.close();return r===0||r;});}
// أسبوع «بحر الأحزان» (2.2): ألوان البحر من الخميس 11 ديسمبر حتى آخر الخميس 17 ديسمبر بتوقيت السعودية، وزر يرجّع الشكل المعتاد
{const seCtx=async(time,hash,o={})=>{const c=await b.newContext({viewport:{width:390,height:844},colorScheme:o.dark?'dark':'light',reducedMotion:o.rm?'reduce':'no-preference',timezoneId:'Asia/Riyadh'});
   const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (sea): '+e.message));
   await q.addInitScript(v=>{if(!sessionStorage.getItem('se-init')){sessionStorage.setItem('se-init','1');try{localStorage.setItem('ufuq-set',JSON.stringify(Object.assign({talk:false},v||{})));}catch(_){}}},o.set||null);
   await q.clock.install({time:new Date(time)});await q.goto((o.base||base)+hash);await q.waitForTimeout(300);return [c,q];};
 const st=q=>q.evaluate(()=>{if(typeof setSync==='function')setSync();const H=document.documentElement,card=document.querySelector('#view .sea-card'),secs=[...document.querySelectorAll('#view section')];
   return {on:H.classList.contains('sea-on'),acc:getComputedStyle(H).getPropertyValue('--accent').trim(),card:!!card,h:card?card.querySelector('h3').textContent:'',btn:card?card.querySelector('button').textContent:'',
     srcs:card?card.querySelectorAll('a.src-link').length:0,art:card?!!card.querySelector('.sea-art svg[role="img"]'):false,afterEc:!!card&&card.closest('section').previousElementSibling.classList.contains('ec-sec'),
     row:!document.querySelector('#set-sea-row').hidden,sw:document.querySelector('#set-sea').getAttribute('aria-checked'),swc:getComputedStyle(document.querySelector('#set-sea')).backgroundColor,ov:document.documentElement.scrollWidth-innerWidth};});
 await t('sea week: nothing before Wednesday 9 December, Saudi time (2.2.2)',async()=>{const [c,q]=await seCtx('2026-12-08T23:59:00+03:00','#home');const r=await st(q);await c.close();
   return !r.on&&!r.card&&!r.row&&r.acc==='#6a2ff5'||r;});
 await t('sea week: on from the first visit, sea colors (teal switches since 2.2.1) and the celebration card with Suhail, last of the home news cards since 2.4 (2.2)',async()=>{
   const [c,q]=await seCtx('2026-12-09T00:00:01+03:00','#home');const r=await st(q);const txt=await q.evaluate(()=>document.querySelector('#view .sea-card').textContent);
   await q.goto(base+'#quiz');await q.waitForTimeout(200);const quiz=await st(q);await c.close();
   const [c2,q2]=await seCtx('2026-12-14T12:00:00+03:00','#home',{dark:true});const d=await st(q2);await c2.close();
   return r.on&&r.acc==='#0e6b78'&&r.card&&r.afterEc&&r.h==='أسبوع «بحر الأحزان»'&&r.btn==='رجّع شكل أفق المعتاد'&&r.srcs===2&&r.art&&r.row&&r.sw==='true'&&r.swc==='rgb(14, 107, 120)'&&r.ov<=0
     &&txt.includes('حتى آخر يوم الخميس 17 ديسمبر')&&txt.includes('ولا علاقة رسمية له بشركة «تيم شيري»')&&txt.includes('«سهيل» شخصية من رسم أفق')
     &&quiz.on&&!quiz.card&&d.on&&d.acc==='#6fd0dc'&&d.swc==='rgb(14, 107, 120)'||{r,txt:txt.slice(0,80),quiz,d};});
 await t('sea week: the card button and the Settings switch bring the usual look back, and it stays on the next visit (2.2)',async()=>{
   const [c,q]=await seCtx('2026-12-12T10:00:00+03:00','#home');await q.click('#view .sea-card button');await q.waitForTimeout(150);const off=await st(q);
   const saved=await q.evaluate(()=>JSON.parse(localStorage.getItem('ufuq-set')).sea);
   await q.click('#view .sea-card button');await q.waitForTimeout(150);const back=await st(q);
   const [c2,q2]=await seCtx('2026-12-12T10:05:00+03:00','#quiz',{set:{sea:false}});const re=await st(q2);await c2.close();
   await q.evaluate(()=>document.querySelector('#set-sea').click());await q.waitForTimeout(150);const sw=await st(q);await c.close();
   return !off.on&&off.acc==='#6a2ff5'&&off.btn==='شغّل ثيم البحر 🌊'&&saved===false&&!re.on&&re.acc==='#6a2ff5'&&back.on&&back.btn==='رجّع شكل أفق المعتاد'&&!sw.on&&sw.sw==='false'&&sw.btn==='شغّل ثيم البحر 🌊'||{off,saved,re,back,sw};});
 await t('sea week: red observing mode keeps its red, and the week ends at the start of Friday 18 December (2.2)',async()=>{
   const [c,q]=await seCtx('2026-12-13T21:00:00+03:00','#home',{set:{red:true}});const r=await st(q);await c.close();
   const [c2,q2]=await seCtx('2026-12-18T00:00:00+03:00','#home');const e=await st(q2);await c2.close();
   return r.acc==='#a888ff'&&r.swc==='rgb(211, 47, 47)'&&!e.on&&!e.card&&!e.row||{r,e};});
 await t('sea week: Suhail moves pixel by pixel (waves, stars, meteor, lantern frames, bob, cloak, blink) and stays still with reduced motion (2.2.3)',async()=>{
   const an=q=>q.evaluate(()=>{const g=[...document.querySelectorAll('#view .sea-art svg.sa-art g[class]')];const m={};g.forEach(x=>m[x.getAttribute('class')]=getComputedStyle(x).animationName);
     const svg=document.querySelector('#view .sea-art svg'),r=svg.getBoundingClientRect();return {m,ratio:Math.round(r.width/r.height*100)/100};});
   const [c,q]=await seCtx('2026-12-10T21:00:00+03:00','#home');const a=await an(q);
   const wx=()=>q.evaluate(()=>{const m=getComputedStyle(document.querySelector('#view .sa-w2')).transform;return m==='none'?0:+m.split(',')[4];});
   const xs=[];for(let i=0;i<6;i++){xs.push(await wx());await q.waitForTimeout(130);}await c.close();
   const [c2,q2]=await seCtx('2026-12-10T21:00:00+03:00','#home',{rm:true});const r=await an(q2);await c2.close();
   const want={'sa-w sa-w1':'sa-wave','sa-w sa-w2':'sa-wave','sa-st sa-s0':'sa-tw','sa-spk sa-p0':'sa-spk','sa-met':'sa-met','sa-ref sa-r0':'sa-jit','sa-glow sa-g1':'sa-gk1','sa-glow sa-g3':'sa-gk3','sa-glow sa-g5':'sa-gk5',
     'sa-fl sa-fa':'sa-fka','sa-fl sa-fb':'sa-fkb','sa-bob':'sa-bob','sa-hem sa-ha':'sa-hka','sa-hem sa-hm':'sa-hkm','sa-hem sa-hb':'sa-hkb','sa-eye':'sa-blink'};
   return Object.entries(want).every(([k,v])=>a.m[k]===v)&&a.ratio===1.09&&new Set(xs).size>1&&xs.every(x=>Number.isInteger(x))&&Object.values(r.m).every(v=>v==='none')||{a,xs,r};});
 await t('sea week: the English edition stays as it is (2.2)',async()=>{
   const [c,q]=await seCtx('2026-12-12T10:00:00+03:00','#home',{base:'file://'+process.cwd()+'/en.html'});
   const r=await q.evaluate(()=>({on:document.documentElement.classList.contains('sea-on'),card:document.querySelectorAll('.sea-card').length}));await c.close();return !r.on&&r.card===0||r;});}
/* 2.2.5: أفق يفتح أسرع. أعلى الرئيسية مكتوب في الصفحة (build_public.py) ويطابق ما يرسمه الكود، ويزول حين تُرسم أي صفحة؛
   وقبل أن يعمل الكود يبقى التذييل تحت الشاشة (#view:empty و.pre-home)، والصفحات الأخرى لا تُظهر أعلى الرئيسية (pre-off).
   «قبل أن يعمل الكود»: نمنع سكربت الموقع الكبير من العمل بحجز اسم route قبله، فتعمل السكربتات الصغيرة التي قبله فقط
   (ران الكود = امتلأ #view بصفحة مرسومة، لا بأعلى الرئيسية المكتوب) */
await t('speed: the top of the home page is written in the page, the same as the drawn one, and gone once any page is drawn (2.2.5)',async()=>{
  const hero=q=>q.evaluate(()=>[...document.querySelectorAll('#view .hero .hero-badge,#view .hero h1,#view .hero .lede')].map(x=>x.outerHTML).join('|'));
  const c0=await b.newContext({javaScriptEnabled:false});const q0=await c0.newPage();await q0.goto(base);
  const pre=await hero(q0),n0=await q0.evaluate(()=>document.querySelectorAll('#view>.pre-home .hero').length);await c0.close();
  const c1=await b.newContext();const q1=await c1.newPage();await q1.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await q1.goto(base);await q1.waitForTimeout(300);const drawn=await hero(q1);
  const st=()=>q1.evaluate(()=>({pre:document.querySelectorAll('.pre-home').length,hero:document.querySelectorAll('.hero').length,off:document.documentElement.classList.contains('pre-off'),q:!!document.querySelector('#view .hero #q'),h1:(document.querySelector('#view h1')||{}).textContent}));
  const home=await st();await q1.goto(base+'#about');await q1.waitForTimeout(100);await q1.reload();await q1.waitForTimeout(300);const about=await st();await c1.close();
  return n0===1&&pre.length>100&&pre===drawn&&home.pre===0&&home.hero===1&&!home.off&&home.q&&about.pre===0&&about.hero===0&&about.off&&!!about.h1||{n0,pre,drawn,home,about};});
await t('speed: before the code runs, the home top shows (hidden on other pages) and the footer waits below the screen, in English too (2.2.5)',async()=>{
  const before=async url=>{const c=await b.newContext({viewport:{width:390,height:844}});const q=await c.newPage();
    await q.addInitScript(()=>Object.defineProperty(window,'route',{value:0,writable:false,enumerable:false,configurable:false}));
    await q.goto(url);await q.waitForTimeout(100);
    const r=await q.evaluate(()=>{const h=document.querySelector('#view .hero'),f=document.querySelector('footer.foot');
      const v=document.querySelector('#view');return {ran:v.children.length>0&&!v.querySelector(':scope>.pre-home'),hero:h?getComputedStyle(h).visibility:'none',foot:Math.round(f.getBoundingClientRect().top),off:document.documentElement.classList.contains('pre-off')};});
    await c.close();return r;};
  const home=await before(base),about=await before(base+'#about'),en=await before('file://'+process.cwd()+'/en.html');
  return !home.ran&&home.hero==='visible'&&!home.off&&home.foot>=844&&!about.ran&&about.hero==='hidden'&&about.off&&about.foot>=844&&!en.ran&&en.hero==='none'&&en.foot>=844||{home,about,en};});
await t('speed: search works the moment the page opens, before the index is warmed up (2.2.5)',async()=>{
  const c=await b.newContext();const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await q.goto(base,{waitUntil:'domcontentloaded'});
  const r=await q.evaluate(()=>{const cold=!kOK;const id=(kbPick(searchKB('ليش المريخ احمر'))||{e:{}}).e.id;return {cold,id,ok:kOK,n:KB_INDEX.length===KB.length};});
  await q.waitForTimeout(100);await c.close();return r.cold&&r.id==='K20'&&r.ok&&r.n||r;});
// كسوف 2 أغسطس 2027 (2.3): الحساب في الصفحة نفسها، وملف تقويم لكل مدينة للآيفون. الساعة مزيفة: الوقت يجري، وrunFor يقفز
{const IPH='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1';
 const ecCtx=async(time,hash,o={})=>{const c=await b.newContext({viewport:{width:390,height:844},colorScheme:'light',timezoneId:o.tz||'Asia/Riyadh',
     ...(o.geo?{geolocation:o.geo,permissions:['geolocation']}:{}),...(o.ua?{userAgent:o.ua}:{}),...(o.rm?{reducedMotion:'reduce'}:{})});
   const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (eclipse): '+e.message));
   if(o.store)await q.addInitScript(s=>{if(!sessionStorage.getItem('ec-init')){sessionStorage.setItem('ec-init','1');for(const k in s)localStorage.setItem(k,JSON.stringify(s[k]));}},o.store);
   await q.clock.install({time:new Date(time)});await q.goto((o.base||base)+hash);await q.waitForTimeout(300);return [c,q];};
 const later=async(q,ms)=>{await q.clock.runFor(ms);await q.waitForTimeout(60);};
 const res=q=>q.evaluate(()=>{const tx=s=>{const e=document.querySelector(s);return e?e.textContent.replace(/[\u2066-\u2069]/g,''):null;};
   return {badge:tx('.ec-badge'),k:tx('.ec-k'),big:tx('.ec-big'),tl:[...document.querySelectorAll('.ec-tl li')].map(li=>li.querySelector('time').textContent+' '+li.querySelector('b').textContent),
     notes:[...document.querySelectorAll('#ec-res .ec-p')].map(p=>p.textContent.replace(/[\u2066-\u2069]/g,'')),cap:tx('#ec-cap'),live:tx('#ec-live'),
     sim:!!document.querySelector('#ec-sim')&&!document.querySelector('#ec-sim').hidden,cal:document.querySelectorAll('#ec-res .cal-btn').length,sel:(document.querySelector('#ec-city')||{}).value};});
 const setT=(q,v)=>q.evaluate(v=>{const i=document.querySelector('#ec-t');i.value=String(v);i.dispatchEvent(new Event('input',{bubbles:true}));},v);
 const sky=q=>q.evaluate(()=>{const a=(s,n)=>document.querySelector(s).getAttribute(n);return {co:a('#ec-co','opacity'),st:a('#ec-st','opacity'),dr:a('#ec-dr','opacity'),cx:+a('#ec-mn','cx'),cy:+a('#ec-mn','cy'),r:+a('#ec-mn','r'),v:+document.querySelector('#ec-t').value};});
 await t('eclipse: Jeddah by default: total for 5 minutes 59 seconds, every time in Saudi time as hours and minutes (2.3.2), and a countdown to its start (2.3)',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse');const r=await res(q);r.secs=await q.evaluate(()=>(document.querySelector('#view').textContent.match(/\d:\d\d:\d\d/)||[''])[0]);
   const cd=await q.evaluate(()=>['#ec-d','#ec-h','#ec-mi','#ec-se'].map(s=>document.querySelector(s).textContent));const h=await q.evaluate(()=>[document.querySelector('#view h1').textContent,document.title,[...document.querySelectorAll('#ec-city optgroup')].map(g=>g.label+':'+g.children.length).join('|')]);await c.close();
   return r.badge==='كسوف كلي'&&r.k==='مدة الكسوف الكلي في جدة'&&r.big==='5 دقائق و59 ثانية'&&r.sel==='0'
     &&r.tl.join('|')==='12:00 م بداية الكسوف|1:22 م بداية الكسوف الكلي|1:25 م الذروة|1:28 م نهاية الكسوف الكلي|2:43 م نهاية الكسوف'
     &&cd[0]==='234'&&cd[1]==='14'&&cd[2]==='00'&&/^2[3-5]$/.test(cd[3])&&r.live.includes('يبدأ الكسوف في جدة بعد')&&r.live.includes('الساعة 12:00 م بتوقيت السعودية')&&!r.secs
     &&/جدة داخل مسار الكسوف الكلي، على بعد نحو \d+ كم من أقرب حافة له\./.test(r.notes[1])&&r.sim&&r.cal===1&&r.cap.includes('كسوف كلي')
     &&h[0]==='كسوف الشمس الكلي 2027'&&h[1]==='كسوف الشمس الكلي 2027 · أفق الذكاء'&&h[2]==='يُرى فيها كليًا:29|يُرى فيها جزئيًا:39'||{r,cd,h};});
 await t('eclipse: Riyadh is partial, 75.8% at 1:32 pm, how far the path is and the nearest total city; the choice is remembered (2.3)',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse');await q.selectOption('#ec-city','29');await q.waitForTimeout(100);const r=await res(q);
   const saved=await q.evaluate(()=>localStorage.getItem('ufuq-ecl'));await q.reload();await q.waitForTimeout(300);const r2=await res(q);await c.close();
   return r.badge==='كسوف جزئي'&&r.k==='يختفي من قرص الشمس في الرياض'&&r.big==='75.8%'&&r.tl.join('|')==='12:13 م بداية الكسوف|1:32 م الذروة|2:44 م نهاية الكسوف'
     &&r.notes[1].startsWith('الرياض خارج مسار الكسوف الكلي، وأقرب نقطة منه على بعد نحو 690 كم جهة الجنوب الغربي.')&&/وأقرب مدينة في القائمة يُرى فيها كليًا: .+، على بعد نحو \d+ كم\.$/.test(r.notes[1])
     &&r.live.includes('يبدأ الكسوف في الرياض بعد')&&saved==='"الرياض"'&&r2.sel==='29'&&r2.big==='75.8%'||{r,saved,r2};});
 await t('eclipse: every city, Saudi and Arab (2.5), has a result with no NaN, and Taif and Jazan are total but near the edge (2.3)',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse');const bad=[];let tf=null,jz=null;
   const n=await q.evaluate(()=>ECITY.length);
   for(let i=0;i<n;i++){const cc=await q.evaluate(i=>ecCc(ECITY[i]),i);if(await q.inputValue('#ec-cc')!==cc)await q.selectOption('#ec-cc',cc);
     await q.selectOption('#ec-city',String(i));const r=await res(q);const all=JSON.stringify(r);
     if(/NaN|undefined|Infinity/.test(all)||!r.badge||r.tl.length<3)bad.push(i);if(i===2)tf=r;if(i===20)jz=r;}
   await c.close();return n===241&&bad.length===0&&tf.badge==='كسوف كلي'&&/^الطائف داخل مسار الكسوف الكلي، على بعد نحو 2\d كم/.test(tf.notes[1])
     &&jz.badge==='كسوف كلي'&&/^جازان قرب حافة مسار الكسوف الكلي، على بعد نحو 1\d كم منها/.test(jz.notes[1])||{n,bad,tf,jz};});
 await t('eclipse: «my location» works in the device, is never stored, and on iPhone says to pick a city for the calendar (2.3)',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse',{geo:{latitude:20.9,longitude:40.1}});await q.click('#ec-me');await q.waitForTimeout(300);const r=await res(q);
   const st=await q.evaluate(()=>JSON.stringify(Object.assign({},localStorage)));const opt=await q.evaluate(()=>document.querySelector('#ec-city option[value="me"]').textContent);await c.close();
   const [c2,q2]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse',{geo:{latitude:20.9,longitude:40.1},ua:IPH});await q2.click('#ec-me');await q2.waitForTimeout(300);const r2=await res(q2);await c2.close();
   const [c3,q3]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse');await q3.click('#ec-me');await q3.waitForTimeout(500);const msg=await q3.textContent('#ec-msg');const r3=await res(q3);await c3.close();
   return r.badge==='كسوف كلي'&&r.k==='مدة الكسوف الكلي في موقعك'&&r.sel==='me'&&opt==='موقعي'&&r.cal===1&&!/20\.9|40\.1/.test(st)&&r.notes[1].startsWith('موقعك ')
     &&r2.cal===0&&r2.notes.some(x=>x==='لتضيفه إلى تقويم الآيفون، اختر مدينتك من القائمة.')
     &&msg==='لم تسمح بتحديد موقعك. اختر أقرب مدينة من القائمة.'&&r3.sel==='0'&&r3.badge==='كسوف كلي'||{r,st,opt,r2,msg,r3};});
 await t('eclipse: the sky drawing: totality at mid-eclipse with corona and stars, the slider moves the Moon, the timeline plays, and stays still with reduced motion (2.3)',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse');const mx=await sky(q),cap0=(await res(q)).cap;
   await setT(q,0);const s0=await sky(q),cap1=(await res(q)).cap;await setT(q,250);const cap2=(await res(q)).cap;
   await q.click('#ec-play');const lbl=await q.textContent('#ec-play');await later(q,2000);const s2=await sky(q);
   const ring=await q.evaluate(()=>{const r=ecR;ecDraw((r.t2-6/3600-r.t1)/(r.t4-r.t1));return document.querySelector('#ec-dr').getAttribute('opacity');});await c.close();
   const [c2,q2]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse',{rm:true});const hid=await q2.evaluate(()=>document.querySelector('#ec-play').hidden);await c2.close();
   return mx.co==='1'&&mx.st==='1'&&Math.abs(mx.cx-180)<3&&cap0.startsWith('1:25 م · كسوف كلي')&&s0.co==='0'&&s0.st==='0'&&Math.hypot(s0.cx-180,s0.cy-115)>95
     &&cap1==='12:00 م · بداية الكسوف'&&/^12:4\d م · يختفي \d+(\.\d)?% من الشمس$/.test(cap2)&&lbl==='أوقف'&&s2.v>250&&ring==='1'&&hid||{mx,cap0,s0,cap1,cap2,lbl,s2,ring,hid};});
 await t('eclipse: on the day the drawing follows the real time, totality says when it ends and when glasses may come off, then the page says it passed without claiming what people saw (2.3)',async()=>{
   const [c,q]=await ecCtx('2027-08-02T13:25:00+03:00','#eclipse');const r=await res(q);const nt=await q.textContent('#ec-nt');
   await setT(q,100);const nw=await q.evaluate(()=>!document.querySelector('#ec-nw').hidden);await q.click('#ec-nw');await later(q,1100);const back=(await res(q)).cap;await later(q,230000);const aft=(await res(q)).live,nt3=await q.textContent('#ec-nt');await c.close();
   const [c2,q2]=await ecCtx('2027-08-02T12:30:00+03:00','#eclipse');const nt2=(await q2.textContent('#ec-nt')).replace(/[\u2066-\u2069]/g,''),l2=(await res(q2)).live;await c2.close();
   const [c3,q3]=await ecCtx('2027-08-03T10:00:00+03:00','#eclipse');const r3=await res(q3);const head=await q3.textContent('.page-head p');await q3.goto(base+'#home');await q3.waitForTimeout(200);const card=await q3.locator('.ec-hcard').count();await c3.close();
   const glass=x=>x.includes('ينتهي الساعة 2:43 م')&&x.includes('لا تنظر إلى الشمس إلا بنظارة كسوف معتمدة.')&&!x.includes('تنزعها');
   return r.live.includes('الكسوف يحدث الآن في جدة')&&r.live.includes('ينتهي الكلي الساعة 1:28 م')&&r.live.includes('حين لا ترى أي جزء من الشمس عبر نظارة الكسوف يمكنك أن تنزعها')&&!r.live.includes('إلا بنظارة')&&nt==='الكسوف الكلي الآن!'
     &&glass(aft)&&/^يختفي الآن /.test(nt3)&&glass(l2)&&r.cap.startsWith('1:25 م')&&r.cal===0&&nw&&back.startsWith('1:25 م')
     &&/^يختفي الآن \d+(\.\d)?% من الشمس$/.test(nt2)&&r3.live.includes('مرّ هذا الكسوف')&&r3.live.includes('بدأ في جدة الساعة 12:00 م، وانتهى الساعة 2:43 م')&&r3.cal===0
     &&head.startsWith('يوم الاثنين 2 أغسطس 2027 مرّ ظل القمر')&&card===0||{r,nt,nw,back,aft,nt3,nt2,l2,r3,head,card};});
 await t('eclipse: the home card counts down to it and opens the page (2.3)',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#home');const a=await q.evaluate(()=>{const e=document.querySelector('a.ec-hcard');return e&&{h:e.querySelector('h3').textContent,href:e.getAttribute('href'),go:e.querySelector('.sg-go').textContent,after:!!e.closest('section').previousElementSibling};});
   await q.click('a.ec-hcard');await q.waitForTimeout(300);const h=await q.evaluate(()=>[location.hash,document.querySelector('#view h1').textContent]);await c.close();
   const [c2,q2]=await ecCtx('2027-08-02T09:00:00+03:00','#home');const d=await q2.textContent('a.ec-hcard h3');await c2.close();
   return a&&a.h==='يبدأ بعد 7 أشهر و22 يومًا'&&a.href==='#eclipse'&&a.go==='احسبه لمدينتك ←'&&h[0]==='#eclipse'&&h[1]==='كسوف الشمس الكلي 2027'&&d==='يبدأ في جدة بعد 3 ساعات'||{a,h,d};});
 await t('eclipse: the «كسوف 2027» chip on home opens the eclipse page, and Jeddah\'s totality is «قرابة 6 دقائق» everywhere, never 5:55 (2.3.1)',async()=>{
   const [c,q]=await ecCtx('2026-12-11T02:00:00+03:00','#home');const chip=q.locator('#view a.ec-hcard');const n=await chip.count();await chip.click();await q.waitForTimeout(300);
   const h=await q.evaluate(()=>[location.hash,document.querySelector('#view h1').textContent,!document.querySelector('#view .res')]);
   const src=await q.evaluate(()=>document.documentElement.outerHTML);await c.close();
   const six=(src.match(/في جدة قرابة 6 دقائق/g)||[]).length;
   return n===1&&h[0]==='#eclipse'&&h[1]==='كسوف الشمس الكلي 2027'&&h[2]&&!src.includes('5 دقائق و55')&&six===2&&src.includes('ويستمر قرابة 6 دقائق. جهّز نظارة')||{n,h,six};});
 await t('eclipse: «add to calendar» uses the city times; on iPhone it opens the city file the build wrote, and every city file, Saudi and Arab (2.5), matches the page word for word (2.3)',async()=>{
   const fs=require('fs'),path=require('path'),dir=path.join(process.cwd(),'..','..','cal');
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse',{ua:IPH});const urls=[];
   await q.route('https://ufuq-ai.github.io/cal/**',r=>{urls.push(r.request().url());r.fulfill({status:200,contentType:'text/calendar',body:'BEGIN:VCALENDAR\r\nEND:VCALENDAR\r\n'});});
   const mine=await q.evaluate(()=>ECITY.map((c,i)=>{const s=ecOf(i),ev=ecEvent(s,eLocal(s.lat,s.lon));return {key:calKey(ev),ics:calICS(ev)};}));
   await q.click('#ec-res .cal-btn');await q.waitForTimeout(400);await c.close();
   const pick=(ics,k)=>{const u=ics.replace(/\r\n /g,'');const m=u.match(new RegExp('^'+k+'[:;][^\\r\\n]*','m'));return m?m[0]:null;};
   const bad=[];for(const m of mine){const f=path.join(dir,m.key+'.ics');if(!fs.existsSync(f)){bad.push(m.key+' missing');continue;}const s=fs.readFileSync(f,'utf8');
     for(const k of ['SUMMARY','DTSTART','DTEND','DESCRIPTION','URL'])if(pick(s,k)!==pick(m.ics,k))bad.push(m.key+' '+k+': '+pick(s,k)+' / '+pick(m.ics,k));}
   const files=fs.readdirSync(dir).filter(f=>/^ecl-.*\.ics$/.test(f)).length;
   return bad.length===0&&files===mine.length&&mine.length===241&&urls.length===1&&urls[0]==='https://ufuq-ai.github.io/cal/ecl-2149-3919.ics'
     &&pick(mine[0].ics,'SUMMARY')==='SUMMARY:كسوف الشمس في جدة'&&pick(mine[0].ics,'DTSTART')==='DTSTART:20270802T090000Z'||{bad:bad.slice(0,5),files,n:mine.length,urls};});
 // 2.5: مدن الدول العربية، كل مدينة بتوقيت بلدها يوم الكسوف (ECC)، وتحت كل وقت ما يقابله بتوقيت السعودية إن اختلف
 await t('eclipse (2.5): the country list is Saudi Arabia then 21 Arab countries in letter order; Egypt opens Cairo, its cities grouped, in Egypt\'s time that equals Saudi time, and the choice is remembered',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse');
   const cs=await q.evaluate(()=>[...document.querySelectorAll('#ec-cc option')].map(o=>o.textContent));
   await q.selectOption('#ec-cc','eg');await q.waitForTimeout(100);const r=await res(q);
   const g=await q.evaluate(()=>[document.querySelector('#ec-city').selectedOptions[0].textContent,[...document.querySelectorAll('#ec-city optgroup')].map(g=>g.label+':'+g.children.length).join('|'),
     document.querySelector('.ec-zn').textContent,document.querySelectorAll('.ec-tm small').length,localStorage.getItem('ufuq-ecl')]);
   await q.reload();await q.waitForTimeout(300);const r2=await res(q),cc2=await q.inputValue('#ec-cc');await c.close();
   const rest=cs.slice(1),sorted=[...rest].sort((a,b)=>a.localeCompare(b,'ar'));
   return cs.length===22&&cs[0]==='السعودية'&&rest.join()===sorted.join()&&cs.includes('موريتانيا')&&cs.includes('جزر القمر')
     &&g[0]==='القاهرة'&&g[1]==='يُرى فيها كليًا:9|يُرى فيها جزئيًا:16'&&r.badge==='كسوف جزئي'&&r.big==='94.7%'
     &&r.tl.join('|')==='11:33 ص بداية الكسوف|12:55 م الذروة|2:16 م نهاية الكسوف'&&g[2]==='الأوقات هنا بتوقيت مصر، وهو مثل توقيت السعودية يوم الكسوف.'&&g[3]===0
     &&r.live.includes('الساعة 11:33 ص بتوقيت مصر')&&!r.live.includes('بتوقيت السعودية')&&/وأقرب مدينة في القائمة يُرى فيها كليًا: المنيا، على بعد نحو \d+ كم\./.test(r.notes[1])
     &&g[4]==='"القاهرة|eg"'&&cc2==='eg'&&r2.big==='94.7%'||{cs,g,r,cc2,r2};});
 await t('eclipse (2.5): Tangier is total for 4 minutes 51 seconds, in Morocco time (+0 since September 2026) with Saudi time under each time, on the day and after it, and its calendar file is in Morocco time',async()=>{
   const fs=require('fs'),path=require('path');
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse',{store:{'ufuq-ecl':'طنجة|ma'}});const r=await res(q);
   const x=await q.evaluate(()=>[document.querySelector('#ec-cc').value,[...document.querySelectorAll('.ec-tm small')].map(s=>s.textContent).join('|'),document.querySelector('.ec-zn').textContent,
     document.querySelector('.ec-ends').textContent,ecKey(ecSel.lat,ecSel.lon)]);await c.close();
   const ics=fs.readFileSync(path.join(process.cwd(),'..','..','cal',x[4]+'.ics'),'utf8').replace(/\r\n /g,'');
   const [c2,q2]=await ecCtx('2027-08-02T11:46:00+03:00','#eclipse',{store:{'ufuq-ecl':'طنجة|ma'}});const l2=(await res(q2)).live;await c2.close();
   const [c3,q3]=await ecCtx('2027-08-03T10:00:00+03:00','#eclipse',{store:{'ufuq-ecl':'طنجة|ma'}});const l3=(await res(q3)).live;await c3.close();
   return x[0]==='ma'&&r.badge==='كسوف كلي'&&r.big==='4 دقائق و51 ثانية'&&r.k==='مدة الكسوف الكلي في طنجة'
     &&r.tl.join('|')==='7:40 ص بداية الكسوف|8:44 ص بداية الكسوف الكلي|8:47 ص الذروة|8:49 ص نهاية الكسوف الكلي|10:00 ص نهاية الكسوف'
     &&x[1]==='السعودية 10:40 ص|السعودية 11:44 ص|السعودية 11:47 ص|السعودية 11:49 ص|السعودية 1:00 م'
     &&x[2]==='الأوقات هنا بتوقيت المغرب، وهو متأخر عن توقيت السعودية 3 ساعات.'&&r.live.includes('الساعة 7:40 ص بتوقيت المغرب (10:40 ص بتوقيت السعودية)')
     &&r.cap.startsWith('8:47 ص · كسوف كلي')&&x[3].includes('البداية 7:40 ص')&&x[3].includes('النهاية 10:00 ص')
     &&ics.includes('SUMMARY:كسوف الشمس في طنجة')&&ics.includes('DTSTART:20270802T074000Z')&&ics.includes('يبدأ 7:40 ص وينتهي 10:00 ص بتوقيت المغرب.')
     &&l2.includes('الكسوف يحدث الآن في طنجة')&&l2.includes('ينتهي الكلي الساعة 8:49 ص بتوقيت المغرب.')
     &&l3.includes('بدأ في طنجة الساعة 7:40 ص، وانتهى الساعة 10:00 ص بتوقيت المغرب.')||{x,r,l2,l3,ics:ics.slice(0,700)};});
 await t('eclipse (2.5): Lebanon\'s Tripoli is remembered apart from Libya\'s, the nearest total city names its country only when it is in another one, and the UAE is an hour ahead of Saudi time',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse',{store:{'ufuq-ecl':'طرابلس|lb'}});const r=await res(q);const cc=await q.inputValue('#ec-cc');
   await q.selectOption('#ec-cc','ly');await q.waitForTimeout(100);const ly=await res(q);
   await q.selectOption('#ec-cc','ae');await q.selectOption('#ec-city',await q.evaluate(()=>String(ECITY.findIndex(c=>c[0]==='دبي'))));await q.waitForTimeout(100);const ae=await res(q);
   const sm=await q.evaluate(()=>[...document.querySelectorAll('.ec-tm small')].map(s=>s.textContent).join('|'));const zn=await q.textContent('.ec-zn');await c.close();
   return cc==='lb'&&r.big==='70.1%'&&r.k==='يختفي من قرص الشمس في طرابلس'&&/وأقرب مدينة في القائمة يُرى فيها كليًا: المنيا \(مصر\)، على بعد نحو \d+ كم\./.test(r.notes[1])
     &&ly.big==='99.9%'&&ly.k==='يختفي من قرص الشمس في طرابلس'&&/وأقرب مدينة في القائمة يُرى فيها كليًا: تاجوراء، على بعد نحو \d+ كم\./.test(ly.notes[1])
     &&ae.tl.join('|')==='1:33 م بداية الكسوف|2:44 م الذروة|3:48 م نهاية الكسوف'&&sm==='السعودية 12:33 م|السعودية 1:44 م|السعودية 2:48 م'
     &&zn==='الأوقات هنا بتوقيت الإمارات، وهو متقدم على توقيت السعودية ساعة.'||{cc,r,ly,ae,sm,zn};});
 await t('eclipse (2.5): «my location» shows the device time, with Saudi time under it when they differ',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse',{geo:{latitude:35.77,longitude:-5.8},tz:'Africa/Algiers'});await q.click('#ec-me');await q.waitForTimeout(300);const r=await res(q);
   const x=await q.evaluate(()=>[document.querySelector('.ec-zn').textContent,document.querySelector('.ec-tm small').textContent]);await c.close();
   return r.sel==='me'&&r.k==='مدة الكسوف الكلي في موقعك'&&r.tl[0]==='8:40 ص بداية الكسوف'&&x[1]==='السعودية 10:40 ص'
     &&x[0]==='الأوقات هنا بتوقيت جهازك، وهو متأخر عن توقيت السعودية ساعتين.'&&r.live.includes('الساعة 8:40 ص بتوقيت جهازك (10:40 ص بتوقيت السعودية)')||{r,x};});
 await t('eclipse: the English edition has no eclipse page or card (2.3)',async()=>{
   const [c,q]=await ecCtx('2026-12-10T22:00:00+03:00','#eclipse',{base:'file://'+process.cwd()+'/en.html'});
   const r=await q.evaluate(()=>({h:location.hash,card:document.querySelectorAll('.ec-hcard,#ec-live').length}));await c.close();return r.h==='#home'&&r.card===0||r;});}
// 2.4 «سؤال اليوم» وترتيب الرئيسية، وقياس بقاء الزوار: خمسة أحداث في العدّاد (نلتقطها هنا بعدّاد مزيف)، كل واحد مرة واحدة في كل فتح للموقع.
// ظهور الصفحة مزيف أيضًا (window.__vis)، لنتأكد أن الثلاثين ثانية لا تُحسب والموقع في الخلفية
{const vCtx=async(time,hash,o={})=>{const c=await b.newContext({viewport:{width:390,height:844},colorScheme:'light',timezoneId:'Asia/Riyadh'});
   const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (2.4): '+e.message));
   await q.addInitScript(v=>{window.__gc=[];window.goatcounter={count:x=>window.__gc.push(x)};window.__vis='visible';
     Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>window.__vis});
     try{localStorage.setItem('ufuq-set',JSON.stringify({talk:false}));if(v)localStorage.setItem('ufuq-tour-off','true');}catch(_){}},!!o.tourOff);
   await q.clock.install({time:new Date(time)});await q.goto((o.base||base)+hash);await q.waitForTimeout(300);return [c,q];};
 const later=async(q,ms)=>{await q.clock.runFor(ms);await q.waitForTimeout(60);};
 const gc=q=>q.evaluate(()=>window.__gc.filter(x=>/^visit-/.test(x.path)).map(x=>x.path).join(','));
 const go=async(q,h)=>{await q.evaluate(h=>{location.hash=h;},h);await q.waitForTimeout(250);};
 await t('home (4.0.3): «ابدأ من هنا» inside the first phone screen, then «سؤال اليوم», the eight topics, «إشارة أفق», poll, eclipse, and the sea week last',async()=>{
   const order=q=>q.evaluate(()=>{const kf=[...document.querySelectorAll('.kf-sec')].reduce((a,x)=>a+x.offsetHeight,0),k1=(document.querySelector('#kf-home')||{}).offsetHeight||0; /* 3.21: الترتيب الدائم يُقاس بلا بطاقات الاحتفال المؤقتة */const top=s=>{const x=document.querySelector(s);return x?Math.round(x.getBoundingClientRect().top):-1;};
     return {s:[...document.querySelectorAll('#view>section')].slice(0,8).map(x=>x.classList.contains('hero')?'hero':x.id==='start-sec'?'start':((x.className.match(/\b(qd|sg|poll|ec|sea)-sec\b/)||[])[1]||(x.querySelector('h2')||{}).textContent||'?')).join('|'),
       qd:top('#fact'),start:top('#start-sec'),H:innerHeight,duo:!!document.querySelector('#view .duo #sky')&&!!document.querySelector('#view .duo .quiz-card')&&!document.querySelector('#view .trio'),
       ov:document.documentElement.scrollWidth-innerWidth};});
   let [c,q]=await vCtx('2026-12-11T21:00:00+03:00','#home');const a=await order(q);await c.close();
   [c,q]=await vCtx('2026-12-11T21:00:00+03:00','#home',{tourOff:true});const d=await order(q);await c.close();
   [c,q]=await vCtx('2026-12-20T12:00:00+03:00','');const e=await order(q);await c.close();
   return a.s==='hero|qd|مواضيع الموسوعة|sg|poll|ec|sea|ما الذي يميز أفق؟'&&a.qd>0&&a.qd<2*a.H&&a.start>0&&a.start<.75*a.H&&a.duo&&a.ov<=0
     &&d.s===a.s&&d.start===-1&&e.s.startsWith('hero|qd|مواضيع الموسوعة|sg|ec|ما الذي يميز أفق؟|')||{a,d,e};});
 await t('«سؤال اليوم» (2.4): the question first; one tap shows the answer and its source, marks it read and counts once; «سؤال آخر» hides it again; its link opens the question in its topic',async()=>{
   const [c,q]=await vCtx('2026-12-11T21:00:00+03:00','#home');
   const look=()=>q.evaluate(()=>{const f=document.querySelector('#fact'),a=f.querySelector('.qd-ans'),e=KQ.find(x=>x.t===f.querySelector('h3').textContent)||{};
     return {k:f.querySelector('.kick').textContent,h:f.querySelector('h3').textContent,hint:(f.querySelector('.qd-hint')||{}).textContent||'',hid:a.hidden,
       src:a.querySelectorAll('a.src-link').length,ans:a.querySelector('p').textContent===e.a,btn:[...f.querySelectorAll('.row>*')].filter(x=>!x.hidden).map(x=>x.textContent).join('|'),
       foc:document.activeElement===a?'ans':document.activeElement===f.querySelector('.btn-soft')?'more':'other',read:JSON.parse(localStorage.getItem('ufuq-read')||'[]'),id:e.id,cat:e.c,catName:CAT_NAMES[e.c],
       gc:window.__gc.map(x=>x.path).join(','),ov:document.documentElement.scrollWidth-innerWidth};});
   const a=await look();await q.click('#fact .btn-accent');await q.waitForTimeout(100);const r=await look();
   await q.click('#fact .btn-soft');await q.waitForTimeout(100);const m=await look();
   await q.click('#fact .btn-accent');await q.waitForTimeout(100);const m2=await look();
   await q.click('#fact a.btn-line');await q.waitForTimeout(500);
   const z=await q.evaluate(id=>{const d=document.querySelector('details.q[data-id="'+id+'"]');return {h:location.hash,open:!!d&&d.open,gc:window.__gc.map(x=>x.path).join(',')};},m.id);await c.close();
   return a.k==='سؤال اليوم · '+a.catName&&a.h.endsWith('؟')&&a.hint==='فكّر في جوابك قبل أن تكشفه.'&&a.hid&&a.btn==='اكشف الجواب|سؤال آخر'&&a.gc==='visit-enter'&&!a.read.includes(a.id)
     &&!r.hid&&r.hint===''&&r.src===1&&r.ans&&r.btn==='اقرأ في قسمها ←|سؤال آخر'&&r.foc==='ans'&&r.read.includes(a.id)&&r.gc==='visit-enter,visit-qd'&&r.ov<=0
     &&m.h!==a.h&&m.hid&&m.hint==='فكّر في جوابك قبل أن تكشفه.'&&m.btn==='اكشف الجواب|سؤال آخر'&&m.foc==='more'
     &&!m2.hid&&m2.gc==='visit-enter,visit-qd'&&z.h==='#topic-'+m.cat&&z.open&&z.gc==='visit-enter,visit-qd,visit-page2'||{a,r,m,m2,z};});
 await t('visit counter (2.4): «entered» once on load; 30 seconds count only while the page shows; a second page once; nothing but the event name',async()=>{
   const [c,q]=await vCtx('2026-12-11T21:00:00+03:00','#home');const a=await gc(q);
   await later(q,20000);const b1=await gc(q);
   await q.evaluate(()=>{window.__vis='hidden';document.dispatchEvent(new Event('visibilitychange'));});await later(q,60000);const hid=await gc(q);
   await q.evaluate(()=>{window.__vis='visible';document.dispatchEvent(new Event('visibilitychange'));});await later(q,9000);const b2=await gc(q);
   await later(q,2000);const b3=await gc(q);
   await go(q,'#lab');const p1=await gc(q);await go(q,'#tools');await go(q,'#home');await later(q,60000);const p2=await gc(q);
   const all=await q.evaluate(()=>window.__gc);await c.close();
   const T={'visit-enter':'زيارة: دخل الموقع','visit-30s':'زيارة: بقي 30 ثانية','visit-page2':'زيارة: فتح صفحة ثانية'};
   return a==='visit-enter'&&b1==='visit-enter'&&hid==='visit-enter'&&b2==='visit-enter'&&b3==='visit-enter,visit-30s'&&p1==='visit-enter,visit-30s,visit-page2'&&p2===p1
     &&all.every(x=>Object.keys(x).sort().join()==='event,path,title'&&x.event===true&&T[x.path]===x.title)||{a,b1,hid,b2,b3,p1,p2,all};});
 await t('visit counter (2.4): half of the home counts once; scrolling other pages never; landing elsewhere then opening home is a second page',async()=>{
   const [c,q]=await vCtx('2026-12-11T21:00:00+03:00','#lab');const a=await gc(q);
   await q.evaluate(()=>scrollTo(0,document.documentElement.scrollHeight));await q.waitForTimeout(150);const lab=await gc(q);
   await go(q,'#home');const h0=await gc(q);
   const at=f=>q.evaluate(f=>{scrollTo(0,document.documentElement.scrollHeight*f-innerHeight);},f);
   await at(.45);await q.waitForTimeout(150);const h1=await gc(q);
   await at(.55);await q.waitForTimeout(150);const h2=await gc(q);
   await q.evaluate(()=>scrollTo(0,0));await q.waitForTimeout(100);await at(.9);await q.waitForTimeout(150);const h3=await gc(q);
   const title=await q.evaluate(()=>(window.__gc.find(x=>x.path==='visit-half')||{}).title);await c.close();
   return a==='visit-enter'&&lab==='visit-enter'&&h0==='visit-enter,visit-page2'&&h1===h0&&h2==='visit-enter,visit-page2,visit-half'&&h3===h2&&title==='زيارة: نزل إلى نصف الرئيسية'||{a,lab,h0,h1,h2,h3,title};});
 await t('visit counter (2.4): none in the English edition, and «لا تحسب زياراتي» silences them all',async()=>{
   let [c,q]=await vCtx('2026-12-11T21:00:00+03:00','#home',{base:'file://'+process.cwd()+'/en.html'});await later(q,31000);await go(q,'#glossary');
   await q.evaluate(()=>scrollTo(0,document.documentElement.scrollHeight));await q.waitForTimeout(150);const en=await gc(q);await c.close();
   [c,q]=await vCtx('2026-12-11T21:00:00+03:00','#no-count');await later(q,31000);await go(q,'#lab');await go(q,'#home');
   await q.evaluate(()=>scrollTo(0,document.documentElement.scrollHeight));await q.waitForTimeout(150);await q.click('#fact .btn-accent');
   const nc=await q.evaluate(()=>window.__gc.length);await c.close();
   return en===''&&nc===0||{en,nc};});
 await t('visit counter (2.5.1): «entered» waits for the counter that loads after the page, as on the real site, and is sent once; it gives up after 30 seconds',async()=>{
   const mk=async()=>{const c=await b.newContext({viewport:{width:390,height:844},colorScheme:'light',timezoneId:'Asia/Riyadh'});
     const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());q.on('pageerror',e=>log.push('JS ERROR (2.5.1): '+e.message));
     await q.addInitScript(()=>{window.__gc=[];window.__vis='visible';Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>window.__vis});
       try{localStorage.setItem('ufuq-set',JSON.stringify({talk:false}));}catch(_){}});
     await q.clock.install({time:new Date('2026-12-12T21:00:00+03:00')});await q.goto(base+'#home');await q.waitForTimeout(300);return [c,q];};
   const load=q=>q.evaluate(()=>{window.goatcounter={count:x=>window.__gc.push(x)};});
   let [c,q]=await mk();const a=await gc(q);await later(q,1000);await load(q);await later(q,2500);const b1=await gc(q);await later(q,40000);const b2=await gc(q);await c.close();
   [c,q]=await mk();await later(q,40000);await load(q);await later(q,5000);const late=await gc(q);await c.close();
   return a===''&&b1==='visit-enter'&&b2==='visit-enter,visit-30s'&&late==='visit-30s'||{a,b1,b2,late};});
 await t('privacy line names the new visit counts (2.4)',async()=>{const [c,q]=await vCtx('2026-12-11T21:00:00+03:00','#about');const tx=await q.textContent('#view');await c.close();
   return tx.includes('ولنعرف هل يفيدك الموقع، نعدّ كم زيارة بقيت فيه 30 ثانية، وكم زيارة فُتحت فيها صفحة ثانية، أو نزلت إلى نصف الرئيسية، أو كُشف فيها جواب «سؤال اليوم»، دون أن نعرف من صاحبها.')||tx.slice(0,120);});}
// 2.6 «أفق الذكي»: السوالف والمتابعة (من الملف نفسه)، و«مخ أفق الصغير» (الصفحة كأنها على الموقع، لأن المتصفح لا يحمّل ai/ من file://، والملفات من المستودع)
{const fs=require('fs'),path=require('path'),ROOT=path.resolve(process.cwd(),'../..'),zw=s=>String(s).replace(/[​-⁤]/g,'');
 const chatPage=async(opt={})=>{const c=await b.newContext({viewport:{width:390,height:844},serviceWorkers:'block'});const q=await c.newPage();const reqs=[];
   q.on('pageerror',e=>log.push('JS ERROR (2.6): '+e.message));await c.route(/gc\.zgo\.at|fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
   if(opt.site){await c.route('https://ufuq-ai.github.io/**',r=>{const u=new URL(r.request().url());reqs.push(u.pathname);
       if(opt.block&&opt.block.test(u.pathname))return r.abort();
       const f=u.pathname==='/'?path.join(process.cwd(),'site.html'):path.join(ROOT,u.pathname);if(!fs.existsSync(f))return r.fulfill({status:404,body:''});
       r.fulfill({status:200,body:fs.readFileSync(f),contentType:f.endsWith('.html')?'text/html; charset=utf-8':'application/octet-stream'});});
     await q.goto('https://ufuq-ai.github.io/');}
   else await q.goto(base);
   await q.waitForTimeout(400);await q.evaluate(()=>{window.__gc=[];window.goatcounter={count:o=>window.__gc.push(o)};});await q.click('#fab');await q.waitForTimeout(100);return [c,q,reqs];};
 const say=async(q,text,wait=150)=>{await q.fill('#ask-input',text);await q.press('#ask-input','Enter');await q.waitForTimeout(wait);return q.locator('.msg.bot').last();};
 const deepDone=q=>q.waitForFunction(()=>{const m=[...document.querySelectorAll('.msg.bot')].pop(),d=m&&m.querySelector('.deep');return !!m&&(!d||/فكّرت أعمق|لم أستطع/.test(d.textContent));},null,{timeout:120000});
 const evs=q=>q.evaluate(()=>window.__gc.filter(e=>!/^visit-/.test(e.path)).map(e=>e.path).join(','));
 await t('small talk (2.6): greeting, name, how are you, laughter, bye; counted as «سوالف» without text',async()=>{const [c,q]=await chatPage();const r=[];
   let chips=-1;for(const x of ['السلام عليكم','اسمي سهيل','كيف حالك','هههههه','مع السلامة']){const m=await say(q,x);r.push(await m.innerText());if(chips<0)chips=await m.locator('.schip').count();}
   const ev=await evs(q),all=await q.evaluate(()=>JSON.stringify(window.__gc));await c.close();
   return /^وعليكم السلام! 👋 أنا أفق/.test(r[0])&&chips===3&&/تشرّفنا بمعرفتك يا سهيل!/.test(r[1])&&/وأنت يا سهيل؟/.test(r[2])&&/وضع المزح/.test(r[3])&&/^في أمان الله يا سهيل!/.test(r[4])
     &&ev==='ask-open,ask-chat,ask-chat,ask-chat,ask-chat,ask-chat'&&!/سهيل|السلام/.test(all)||{r,chips,ev};});
 await t('who are you (2.6): counts from the encyclopedia, and its chip opens «كيف يعمل أفق»',async()=>{const [c,q]=await chatPage();const m=await say(q,'مين انت');const tx=await m.innerText();
   const N=await q.evaluate(()=>[KN,KB.length-KN]);await m.locator('.schip').click();await q.waitForTimeout(200);const last=zw(await q.locator('.msg.bot').last().locator('strong').first().textContent());await c.close();
   return tx.includes('أجيب من '+N[0]+' معلومة موثقة و'+N[1]+' مصطلحًا')&&tx.includes('يفكّر «مخي الصغير» في معناه')&&last==='كيف يعمل أفق، مساعد هذه الموسوعة؟'||{tx,N,last};});
 await t('greeting with a question (2.6): greets, then answers the question',async()=>{const [c,q]=await chatPage();const m=await say(q,'السلام عليكم، كم بعد القمر عنا؟');
   const lead=await m.locator('.lead').first().textContent(),tt=zw(await m.locator('strong').first().textContent()),ev=await evs(q);await c.close();
   return lead==='وعليكم السلام! 👋'&&tt==='كم يبعد القمر عن الأرض؟'&&ev==='ask-open,ask-answer'||{lead,tt,ev};});
 await t('follow-ups (2.6): «والمريخ؟» asks the same about Mars; «زيدني» and «متأكد؟» use the last answer',async()=>{const [c,q]=await chatPage();await say(q,'كم تبلغ حرارة الشمس');
   const m1=await say(q,'والمريخ؟');const lead=await m1.locator('.lead').first().textContent(),t1=zw(await m1.locator('strong').first().textContent());
   const t2=await (await say(q,'زيدني')).innerText(),t3=await (await say(q,'متأكد؟')).innerText(),ev=await evs(q);await c.close();
   return lead==='فهمت أنك تسأل السؤال نفسه عن المريخ:'&&t1==='كم تبلغ الحرارة على المريخ؟'&&/^هذه معلومات أخرى قريبة من «كم تبلغ الحرارة على المريخ»:/.test(t2)
     &&/^هذا نص الموسوعة كما هو، ومصدره \(«.+»\) مذكور تحت الجواب/.test(t3)&&ev==='ask-open,ask-answer,ask-answer,ask-chat,ask-chat'||{lead,t1,t2,t3,ev};});
 await t('follow-ups (2.6): no fact about that planet → says so, suggests facts about it, and «متأكد؟» says it does not know',async()=>{const [c,q]=await chatPage();await say(q,'كم قمر للمشتري');
   const m1=await say(q,'طيب والمريخ؟');const t1=await m1.innerText(),chips=(await m1.locator('.schip').allTextContents()).map(zw);const t2=await (await say(q,'متأكد؟')).innerText(),ev=await evs(q);await c.close();
   return /^فهمت أنك تسأل السؤال نفسه عن المريخ:\s*لم أجد في الموسوعة جوابًا عن هذا بعد\. وهذه معلومات عن المريخ:/.test(t1)&&chips.length>0&&chips.every(x=>x.includes('المريخ'))
     &&/وأفضّل أن أقول «لا أعرف» على أن أخمّن/.test(t2)&&ev==='ask-open,ask-answer,ask-decline,ask-chat'||{t1,chips,t2,ev};});
 await t('follow-ups (2.6): «متى اكتشفوه» completes the question with its subject; a new question is not a follow-up',async()=>{const [c,q]=await chatPage();await say(q,'وش الجاذبيه');
   const m1=await say(q,'متى اكتشفوه');const lead=await m1.locator('.lead').first().textContent(),t1=zw(await m1.locator('strong').first().textContent());
   const l2=await (await say(q,'كيف تتكون النجوم')).locator('.lead').count(),l3=await (await say(q,'فيه كائنات فضائية؟')).locator('.lead').count();await c.close();
   return lead==='فهمت أنك تكمل سؤالك عن «الجاذبيه»:'&&/الجاذبية/.test(t1)&&l2===0&&l3===0||{lead,t1,l2,l3};});
 await t('subject guard (2.6.1): a question about a planet whose best match is about something else says so, suggests facts about that planet, and offers no «فكّر أعمق»',async()=>{const [c,q]=await chatPage({site:true});
   const m=await say(q,'كم حجم المريخ',300);const tx=await m.innerText(),chips=(await m.locator('.schip').allTextContents()).map(zw),deep=await m.locator('.deep').count();
   await m.locator('details.think summary').click();const step=zw(await m.locator('details.think ol > li').nth(3).innerText());
   const m2=await say(q,'كم قمر للمريخ',300);const t2=zw(await m2.innerText()),deep2=await m2.locator('.deep').count(),ev=await evs(q);await c.close();
   return /^[^\n]*\n?لم أجد في الموسوعة جوابًا عن هذا بعد\. وهذه معلومات عن المريخ:/m.test(tx)&&chips.length===3&&chips.every(x=>x.includes('المريخ'))&&deep===0
     &&/^اختار الجواب\. سؤالك عن المريخ، والمعلومة الأعلى درجة \(«ما حجم الكون المرئي؟»\) عن شيء آخر\. فاعتذر/.test(step)
     &&/وهذه معلومات عن المريخ:/.test(t2)&&!/يوروبا/.test(t2)&&deep2===0&&ev==='ask-open,ask-decline,ask-decline'||{tx:tx.slice(0,200),chips,deep,step:step.slice(0,160),t2:t2.slice(0,200),deep2,ev};});
 await t('subject guard (2.6.1): a body named only as a reference does not block the answer, and «كائنات فضائية» means life beyond Earth, not space weather',async()=>{const [c,q]=await chatPage();
   const a=zw(await (await say(q,'وش اقرب كوكب للشمس')).locator('strong').first().textContent());
   const a2=zw(await (await say(q,'كم قمر لنبتون')).locator('strong').first().textContent());
   const b2=zw(await (await say(q,'فيه كائنات فضائية؟')).locator('strong').first().textContent());
   const st=await q.evaluate(()=>['الفضائيين','فضايين','الفضاء','فضائية'].map(w=>ktoks(w).join('+')).join(' '));await c.close();
   return a==='ما الذي يميز كوكب عطارد؟'&&a2==='ما قمر ترايتون؟'&&['هل يبحث الذكاء الاصطناعي عن حضارات فضائية؟','هل وُجدت حياة خارج الأرض؟'].includes(b2)
     &&st==='فضايين فضايين فضا فضا'||{a,a2,b2,st};});
 /* 3.7.5: منذ 3.4 يجيب «اسأل أفق» مباشرة عن «كم ياخذ وقت لين يوصلنا ضوء الشمس؟» و«ودي أعرف ليش رواد الفضاء ما يطيحون…»، ويعتذر عن
    «كم سعر رحلة سياحية للفضاء» على أنها خارج الموسوعة دون عرض «فكّر أعمق». فصارت هذه الفحوص تسأل أسئلة ما زالت تصل إليه،
    وتعدّ ملفات المخ الصغير وحدها (kb وmini)، لأن «اسأل أفق» يحمّل عند فتحه منذ 3.4 ملفين آخرين (askm.json وaskq.txt). */
 const SB_SUN='عندي سؤال يحيرني من زمان: الشمس تشتعل من مليارات السنين، طيب وش اللي يخليها تحترق إذا ما فيه هواء في الفضاء؟',
   SB_ECL='هل حقاً أن الأشعة التى تاتي اثناء كسوف الشمس مضرة للنظر وما السبب؟',sbFiles=r=>r.filter(x=>/^\/ai\/(kb|mini)\./.test(x)).sort().join(',');
 {let c,q,reqs;
  await t('small brain (2.6): a declined question offers «فكّر أعمق»; it downloads once, then answers from the encyclopedia; counted without text',async()=>{[c,q,reqs]=await chatPage({site:true});
    const m=await say(q,SB_SUN,300);const offer=await m.locator('.deep .dbtn').textContent(),note=await m.locator('.deep small').textContent();
    await m.locator('.deep .dbtn').click();await deepDone(q);
    const lead=await m.locator('.lead').first().textContent(),tt=zw(await m.locator('strong').first().textContent());await m.locator('details.think summary').click();
    const step=await m.locator('details.think ol > li').last().innerText(),ev=await evs(q),ai=sbFiles(reqs);
    return offer==='🧠 فكّر أعمق'&&/31 ميغابايت/.test(note)&&/لا يخرج من جهازك/.test(note)&&lead==='🧠 بعد تفكير أعمق في معنى سؤالك، أظن أنك تسأل:'&&tt==='كيف تتوهج الشمس دون أكسجين في الفضاء؟'
      &&/^فكّر أعمق\. حوّل «المخ الصغير» سؤالك إلى 384 رقمًا/.test(step)&&/فاتفقت الطريقتان/.test(step)&&ev==='ask-open,ask-decline,ask-mini,ask-deep'
      &&ai==='/ai/kb.bin,/ai/kb.json,/ai/mini.bin,/ai/mini.json'||{offer,note,lead,tt,step:step.slice(0,120),ev,ai};});
  await t('small brain (2.6): next time it thinks without asking; when the two ways disagree it keeps its apology and says why',async()=>{if(!q)return 'no page';
    const m=await say(q,'كم سعر تذكرة رحلة للقمر',100);await deepDone(q);
    const tx=await m.locator('.deep').innerText(),chip=await m.locator('.deep .schip').count(),btn=await m.locator('.deep .dbtn').count();await m.locator('details.think summary').click();
    const step=await m.locator('details.think ol > li').last().innerText(),ev=await evs(q);
    return /^🧠 فكّرت أعمق، وما زلت غير متأكد أن عندي جواب سؤالك\./.test(tx)&&chip===1&&btn===0&&/فبقي على اعتذاره\.$/.test(step.trim())&&/ask-decline,ask-deepno$/.test(ev)||{tx,chip,btn,step:step.slice(-90),ev};});
  await t('small brain (2.6): after reopening the site it is saved in the browser: the model is not downloaded again',async()=>{if(!q)return 'no page';reqs.length=0;await q.reload();await q.waitForTimeout(400);await q.click('#fab');await q.waitForTimeout(100);
    const m=await say(q,SB_ECL,100);await deepDone(q);
    const tt=zw(await m.locator('strong').first().textContent()),ai=sbFiles(reqs);await c.close();
    return tt==='هل يمكن النظر إلى كسوف الشمس؟'&&ai==='/ai/kb.bin,/ai/kb.json'||{tt,ai};});}
 await t('small brain (2.6): no offer when the question shares too few words with the encyclopedia; a failed download offers to try again',async()=>{const [c,q]=await chatPage({site:true,block:/^\/ai\/mini\.bin/});
   const n1=await (await say(q,'كيف اسوي كيكة بالشوكولاتة',200)).locator('.deep').count();
   const m=await say(q,SB_SUN,300);await m.locator('.deep .dbtn').click();await deepDone(q);
   const tx=await m.locator('.deep').innerText(),retry=await m.locator('.deep .dbtn').textContent();await c.close();
   return n1===0&&/^لم أستطع تحميل المخ الصغير الآن/.test(tx)&&retry==='جرّب مرة أخرى'||{n1,tx,retry};});
 await t('no small brain in the English edition or the Claude copy (2.6)',async()=>{const q=await b.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
   await q.goto('file://'+process.cwd()+'/en.html');await q.waitForTimeout(300);const en=await q.evaluate(()=>typeof MINI_URL==='string'?MINI_URL:'none');await q.close();
   const src=fs.readFileSync(path.join(ROOT,'tools/src/ai-horizon.html'),'utf8'),site=fs.readFileSync(path.join(process.cwd(),'site.html'),'utf8');
   return en===''&&src.includes('const MINI_URL="",MINI_VER=""')&&/const MINI_URL="ai\/",MINI_VER="[0-9a-f]{12}"/.test(site)||{en};});
 await t('offline file (2.6) leaves ai/ to the page and keeps the saved small brain',async()=>{const sw=fs.readFileSync(path.join(ROOT,'sw.js'),'utf8');
   return sw.includes('u.pathname.startsWith("/ai/")')&&sw.includes('k !== MINI')&&sw.includes('MINI = "ufuq-mini"')&&sw.includes('const CACHE = "ufuq-v6"')&&sw.includes('"./me/"')&&sw.includes('"./sky/"')&&sw.includes('"./star/"')||'sw.js';});
 await t('privacy line names the small brain (2.6)',async()=>{await p.goto(base+'#about');await p.waitForTimeout(200);const tx=await p.textContent('#view');
   return tx.includes('و«مخ أفق الصغير» في «اسأل أفق» يفهم سؤالك داخل جهازك، فلا يُرسل سؤالك إلى أي مكان، ونعدّ فقط كم مرة حُمّل وكم مرة وجد جوابًا')||tx.slice(0,100);});}
// 2.6 «اصنع ذكاءك بنفسك» (#myai): نموذج لغوي صغير يتعلم من الصفر في المتصفح (المخ رقم 1 يتعلم بالطريقة نفسها كل مرة)
{const myPage=async(opt={})=>{const c=await b.newContext({viewport:{width:390,height:844},reducedMotion:opt.still?'reduce':'no-preference'});const q=await c.newPage();
   q.on('pageerror',e=>log.push('JS ERROR (myai): '+e.message));await c.route(/gc\.zgo\.at|fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
   await q.goto(base+'#myai');await q.waitForTimeout(400);await q.evaluate(()=>{window.__gc=[];window.goatcounter={count:o=>window.__gc.push(o)};});return [c,q];};
 const tiles=(q,id)=>q.$$eval(id+' > div',d=>d.map(x=>x.querySelector('b').textContent+'|'+x.querySelector('span').textContent));
 const fin=q=>q.waitForFunction(()=>!document.querySelector('#my-fin').hidden,null,{timeout:240000});
 let c,q;
 await t('make your own AI (2.6): an untrained model writes random letters; 3,000 steps lift its next-letter score; counted once, without text',async()=>{[c,q]=await myPage();
   const exp=await q.evaluate(()=>{const D=myData();return {L:D.L.length.toLocaleString('en-US'),ep:arN(Math.floor(MY.N*MY.B/D.n),W_TIME)};});
   const t0=await tiles(q,'#my-st0'),z=await q.locator('#my-zero span').count(),title=await q.title(),go0=await q.textContent('#my-go'),nav=await q.getAttribute('.links a[href="#lab"]','aria-current');
   await q.click('#my-go');await fin(q);
   const st=await tiles(q,'#my-st'),tl=await q.$$eval('#my-tl small b',x=>x.map(e=>e.textContent)),fx=await q.textContent('#my-fin'),lbl=await q.getAttribute('#my-lc','aria-label'),
     ev=await q.evaluate(()=>window.__gc.filter(e=>!/^visit-/.test(e.path)).map(e=>e.path).join(',')),go1=await q.locator('#my-go').isHidden(),nw=await q.locator('#my-new').isVisible(),
     ow=await q.evaluate(()=>document.documentElement.scrollWidth-innerWidth),acc=parseInt(st[2]);
   return title==='اصنع ذكاءك بنفسك · أفق الذكاء'&&nav==='page'&&/^27,\d{3}\|رقمًا عشوائيًا في نموذجك$/.test(t0[0])&&t0[1]==='36|حرفًا يستطيع كتابتها'&&t0[2].startsWith(exp.L+'|')&&z===2&&go0==='▶ ابدأ التدريب'
     &&st[0]==='3,000|خطوة من 3,000'&&st[1]===exp.ep+'|قرأ كل الأسئلة'&&acc>=75&&tl.join(',')==='قبل التدريب,بعد 100 خطوة,بعد 300 خطوة,بعد 1,000 خطوة,بعد 3,000 خطوة'
     &&fx.startsWith('انتهى التدريب!قرأ نموذجك أسئلة الموسوعة '+exp.ep+' في ')&&lbl.includes('إلى '+acc+'%')&&ev==='myai-start,myai-done'&&go1&&nw&&ow<=0||{t0,z,title,nav,go0,st,tl,fx,lbl,ev,go1,nw,ow};});
 await t('write with it (2.6): its five likeliest next letters, add one, finish the question, and it says whether it copied it',async()=>{if(!q)return 'no page';
   await q.click('#my-starts button:nth-child(1)');const ps=await q.$$eval('#my-pred .m-opt b',x=>x.map(e=>parseFloat(e.textContent))),s0=await q.textContent('#my-sent'),hint=await q.textContent('#my-pred .lab-note');
   await q.locator('#my-pred .m-opt').first().click();const s1=await q.textContent('#my-sent');
   await q.click('#my-auto');await q.waitForFunction(()=>document.querySelector('#my-note').textContent.length>0,null,{timeout:15000});
   const note=await q.textContent('#my-note'),txt=(await q.textContent('#my-sent')),copied=await q.evaluate(t=>myData().by.has(t),txt),auto=await q.isDisabled('#my-auto'),undo=await q.isEnabled('#my-undo');
   await q.click('#my-undo');const back=await q.locator('#my-pred .m-opt').count();
   await q.fill('#my-in','abc');await q.press('#my-in','Enter');const bad=await q.textContent('#my-note');
   return ps.length===5&&ps.every((x,i)=>!i||x<=ps[i-1])&&s0==='ما ▍'&&hint==='يرى نموذجك ما كتبته: «ما ». وهذه أرجح الحروف بعدها عنده:'&&s1!==s0
     &&(copied?note==='هذا السؤال موجود في الموسوعة كما هو: نسخه نموذجك مما قرأ.':note==='هذا السؤال ليس في الموسوعة: ألّفه نموذجك من عنده، حرفًا حرفًا.')&&!txt.includes('▍')&&auto&&undo&&back===5
     &&bad==='لم يرَ نموذجك «a» في أسئلة الموسوعة أبدًا، فلا يعرف ما يأتي بعده. النموذج لا يعرف إلا ما تعلّمه.'||{ps,s0,hint,s1,note,txt,copied,auto,undo,back,bad};});
 await t('does it know what it writes (2.6): five questions, each checked against the encyclopedia, then what hallucination is',async()=>{if(!q)return 'no page';
   await q.click('#my-five-b');const rows=await q.$$eval('#my-five li',L=>L.map(li=>[li.querySelector('.my-q').textContent,li.querySelector('.my-tag').textContent]));
   const real=await q.evaluate(r=>r.map(([x])=>myData().by.has(x)),rows),h3=await q.textContent('#my-why h3'),g97=await q.locator('#my-why a[href="#k-G97"]').count(),mine=rows.filter(r=>r[1]==='من تأليفه').length;
   await c.close();
   return rows.length===5&&rows.every((r,i)=>r[1]===(real[i]?'موجود في الموسوعة ←':'من تأليفه'))&&g97===1&&(mine?h3.startsWith('ألّف '):h3==='نسخ الأسئلة الخمسة من الموسوعة')||{rows,real,h3,g97};});
 await t('make your own AI (2.6): pause, resume, a new model from scratch, and leaving the page stops the training',async()=>{const [c,q]=await myPage();
   await q.evaluate(()=>{const o=myStep;window.__n=0;myStep=function(){window.__n++;return o.apply(this,arguments);};});const z1=await q.textContent('#my-zero');
   await q.click('#my-go');await q.waitForTimeout(700);await q.click('#my-go');const paused=await q.textContent('#my-go'),nv=await q.locator('#my-new').isVisible(),n1=await q.evaluate(()=>__n);
   await q.waitForTimeout(400);const n2=await q.evaluate(()=>__n);await q.click('#my-go');await q.waitForTimeout(300);const n3=await q.evaluate(()=>__n);
   await q.click('#my-go');await q.click('#my-new');const st=await tiles(q,'#my-st'),go=await q.textContent('#my-go'),z2=await q.textContent('#my-zero'),tl=await q.locator('#my-tl li').count();
   await q.click('#my-go');await q.waitForTimeout(300);await q.evaluate(()=>{location.hash='home';});await q.waitForTimeout(100);const n4=await q.evaluate(()=>__n);await q.waitForTimeout(500);const n5=await q.evaluate(()=>__n);
   const ev=await q.evaluate(()=>window.__gc.filter(e=>!/^visit-/.test(e.path)).map(e=>e.path).join(','));await c.close();
   return paused==='▶ أكمل التدريب'&&nv&&n1>0&&n2===n1&&n3>n2&&st[0]==='0|خطوة من 3,000'&&st[2]==='—|يصيب الحرف التالي'&&go==='▶ ابدأ التدريب'&&z2!==z1&&tl===0&&n4>0&&n5===n4&&ev==='myai-start'||{paused,nv,n1,n2,n3,st,go,z1,z2,tl,n4,n5,ev};});
 await t('make your own AI (2.6): with reduced motion «أكمل السؤال» writes at once',async()=>{const [c,q]=await myPage({still:true});await q.click('#my-starts button:nth-child(5)');await q.click('#my-auto');
   const note=await q.textContent('#my-note'),cur=(await q.textContent('#my-sent')).includes('▍');await c.close();return /^هذا السؤال (موجود|ليس)/.test(note)&&!cur||{note,cur};});
 await t('make your own AI (2.6): a card on the home page, a link from the lab, three sources, and the weekly link check reads them',async()=>{
   await p.goto(base+'#home');await p.waitForTimeout(300);const home=await p.textContent('a.pt-tease[href="#myai"] h3');
   await p.goto(base+'#lab');await p.waitForTimeout(300);await p.click('.lab-tab[data-x="lm"]');const lab=await p.locator('#x-lm a[href="#myai"]').count();
   await p.goto(base+'#myai');await p.waitForTimeout(300);const src=await p.$$eval('#my-big .my-src a',a=>a.map(x=>x.href)),want=await p.evaluate(()=>Object.values(MYSRC).map(x=>x[0])),tl=await p.locator('#my-scale > div').count();
   const lc=require('child_process').execSync('python3 ../linkcheck.py --all',{encoding:'utf8'}),n=(lc.match(/"MYSRC:[a-z0-9]+"/g)||[]).length;
   return home==='اصنع ذكاءك بنفسك'&&lab===1&&src.join()===want.join()&&src.length===3&&tl===3&&n===3||{home,lab,src,tl,n};});
 await t('the English edition does not open «اصنع ذكاءك بنفسك» (2.6)',async()=>{const q=await b.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
   await q.goto('file://'+process.cwd()+'/en.html#myai');await q.waitForTimeout(400);const h=await q.textContent('#view h1'),g=await q.locator('#my-go').count();await q.close();return h==='AI Horizon'&&g===0||{h,g};});
 await t('privacy line names the training count (2.6)',async()=>{await p.goto(base+'#about');await p.waitForTimeout(200);
   return (await p.textContent('#view')).includes('وفي «اصنع ذكاءك بنفسك» نعدّ كم مرة بدأ تدريب نموذج وكم مرة اكتمل، والتدريب كله يجري في جهازك.')||'missing';});}
// 3.8: صفحة «حياة نجم»: مساران بثماني مراحل، وخطوات «لماذا يتمدد ويبرد؟»، ومختبر الحرارة، وروابطها، وما تخفيه الإنجليزية
await t('star life (3.8): two paths of 8 stages, the four why-steps, the temperature lab, fact links, ask chips and sources, no overflow',async()=>{
  await p.goto(base+'#starlife');await p.waitForTimeout(400);
  const r=await p.evaluate(()=>{const o={},q=s=>document.querySelector(s);o.sun=document.querySelectorAll('.sl-st').length;o.h1=q('#view h1').textContent;
    q('.sl-switch button[data-p="big"]').click();o.big=document.querySelectorAll('.sl-st').length;o.last=q('.sl-st:last-child h3').textContent;
    const n=q('#slw-next');n.click();n.click();n.click();o.why=q('#slw-t').textContent;
    q('.sl-pre button:nth-child(2)').click();o.t=q('#sl-t').textContent;o.f=q('#sl-f').textContent;
    q('.sl-pre button:nth-child(1)').click();o.t1=q('#sl-t').textContent;
    o.links=[...document.querySelectorAll('.sl-lnk a[href^="#k-"]')].every(a=>KB_BY_ID[a.getAttribute('href').slice(3)]);
    o.ask=document.querySelectorAll('#sl-ask .schip').length;o.src=document.querySelectorAll('#sl-src a').length;o.over=document.documentElement.scrollWidth<=innerWidth+1;
    q('.sl-switch button[data-p="sun"]').click();return o;});
  return r.sun===8&&r.big===8&&r.h1==='حياة نجم'&&r.last==='نجم نيوتروني أو ثقب أسود'&&r.why==='4. عملاق أحمر'&&r.t==='نحو 3,300 كلفن'&&r.f==='10% مما يطلقه سطح الشمس'&&r.t1==='نحو 5,800 كلفن'&&r.links&&r.ask===8&&r.src===8&&r.over||r;});
await t('star life (3.8): a link under star facts, a card in the topic, a button in all sections, and none of it in English',async()=>{
  await p.goto(base+'#topic-astrophysics');await p.waitForTimeout(300);const cta=await p.locator('.sl-cta').count();
  await p.goto(base+'#k-K332');await p.waitForTimeout(400);const go=await p.locator('details.q[open] .sl-go').count();
  const sheet=await p.locator('#more-sheet a[href="#starlife"]').count();
  const q=await b.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await q.goto('file://'+process.cwd()+'/en.html#starlife');await q.waitForTimeout(400);const h=await q.textContent('#view h1');
  await q.goto('file://'+process.cwd()+'/en.html#topic-astrophysics');await q.waitForTimeout(300);const ecta=await q.locator('.sl-cta').count(),ego=await q.locator('.sl-go').count();await q.close();
  return cta===1&&go===1&&sheet===1&&h==='AI Horizon'&&ecta===0&&ego===0||{cta,go,sheet,h,ecta,ego};});
// 3.15 «أفق على شاشتك الرئيسية»: شاشات فتح الآيفون، ولون شريط الجوال، ودعوة الإضافة مرة واحدة
{const fs=require('fs'),path=require('path'),ROOT=path.resolve(process.cwd(),'../..');
 const IPH='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1';
 await t('3.15 home screen: 16 iPhone/iPad splash screens exist, and theme-color follows light and dark',async()=>{
   const site=fs.readFileSync(path.join(process.cwd(),'site.html'),'utf8');const ls=[...site.matchAll(/apple-touch-startup-image" href="(splash\/[^"]+)"/g)].map(m=>m[1]);
   const miss=ls.filter(f=>!fs.existsSync(path.join(ROOT,f)));
   const c=await b.newContext({viewport:{width:390,height:844},colorScheme:'light'});const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
   await q.goto(base);await q.waitForTimeout(300);const light=await q.getAttribute('meta[name="theme-color"]','content');
   await q.evaluate(()=>localStorage.setItem("ufuq-set",JSON.stringify({theme:"dark"})));await q.reload();await q.waitForTimeout(300);
   const dark=await q.getAttribute('meta[name="theme-color"]','content'),bar=await q.getAttribute('meta[name="apple-mobile-web-app-status-bar-style"]','content');await c.close();
   return ls.length===16&&!miss.length&&light==='#ffffff'&&dark==='#0b0822'&&bar==='black'||{n:ls.length,miss,light,dark,bar};});
 await t('3.15 «add to home screen» card: iPhone steps, closes, shows once, never by itself under automation',async()=>{
   const c=await b.newContext({viewport:{width:390,height:844},userAgent:IPH,colorScheme:'light'});const q=await c.newPage();await q.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
   await q.goto(base);await q.waitForTimeout(300);await q.reload();await q.waitForTimeout(300);
   const auto=await q.evaluate(()=>{a2Show();return document.querySelectorAll('.a2hs').length;});
   await q.evaluate(()=>{window.__a2test=1;a2Show();});await q.waitForTimeout(500);
   const tx=await q.textContent('.a2hs'),go=await q.locator('.a2hs .a2-go').count(),box=await q.locator('.a2hs').boundingBox(),dock=await q.locator('.dock').boundingBox();
   const done=await q.evaluate(()=>JSON.parse(localStorage.getItem("ufuq-a2hs")||"{}").done);
   await q.click('.a2hs .a2-x');await q.waitForTimeout(500);const gone=await q.locator('.a2hs').count();
   await q.evaluate(()=>a2Show());await q.waitForTimeout(300);const again=await q.locator('.a2hs').count();await c.close();
   const above=!dock||box.y+box.height<=dock.y+1;
   return auto===0&&/إضافة إلى الشاشة الرئيسية/.test(tx)&&go===0&&done===1&&gone===0&&again===0&&box.x>=0&&box.x+box.width<=390&&above||{auto,tx,go,done,gone,again,box,dock};});}
// 3.17: صفحتا الفريق السريتان: خمس نقرات سريعة على اسم في التذييل
await t('3.17 team pages: locked until found, 4 taps do nothing, 5 fast taps open the page, both complete the logo',async()=>{
  await p.emulateMedia({reducedMotion:'reduce'});await p.goto(base+'#home');await p.evaluate(()=>localStorage.removeItem('ufuq-team'));
  await p.goto(base+'#turki');await p.waitForTimeout(200);const locked=await p.evaluate(()=>location.hash);
  const tap=async(i,n)=>{const d=p.locator('.foot .team>div').nth(i);await d.scrollIntoViewIfNeeded();for(let j=0;j<n;j++)await d.click();await p.waitForTimeout(300);};
  await tap(0,4);const four=await p.evaluate(()=>location.hash);await p.waitForTimeout(2200);
  await tap(0,5);const k=await p.evaluate(()=>({h:location.hash,h1:document.querySelector('.tm h1')&&document.querySelector('.tm h1').textContent,both:!!document.querySelector('.tm-both'),fit:document.documentElement.scrollWidth<=innerWidth,stats:[...document.querySelectorAll('.tm-stats b')].map(b=>+b.textContent),orbit:document.querySelectorAll('.tm-orbit li').length,title:document.title,prog:(document.querySelector('.tm-prog')||{}).textContent}));
  const kx=await p.evaluate(()=>({win:document.querySelectorAll('.tm-wsw .tm-won').length,sim:document.querySelectorAll('.tm-sim .tm-ctl').length,days:document.querySelectorAll('.tm-days li').length,path:document.querySelectorAll('.tm-path li').length,filter:!!document.querySelector('.tm-filter svg'),proj:document.querySelectorAll('.tm-proj article').length,tags:document.querySelectorAll('.tm-tags').length,quote:!!document.querySelector('.tm-quote'),fit:document.documentElement.scrollWidth<=innerWidth}));
  k.more=kx.win===1&&kx.sim===4&&kx.days===4&&kx.path===3&&kx.filter&&kx.proj===6&&kx.tags===2&&kx.quote&&kx.fit||kx; /* 3.17.1: ملف خالد كاملًا */
  require('fs').mkdirSync('shots',{recursive:true});await p.screenshot({path:'shots/chromium-tm1-khalid.jpg',fullPage:true,quality:70});
  await tap(1,5);const tr=await p.evaluate(()=>({h:location.hash,h1:document.querySelector('.tm h1')&&document.querySelector('.tm h1').textContent,both:!!document.querySelector('.tm-both'),whole:!!document.querySelector('.tm-half.whole'),story:document.querySelectorAll('.tm-story li').length,said:!!document.querySelector('.tm-said'),fit:document.documentElement.scrollWidth<=innerWidth}));
  await p.screenshot({path:'shots/chromium-tm2-turki.jpg',fullPage:true,quality:70});
  await p.goto(base+'#khalid');await p.waitForTimeout(250);const kb=await p.evaluate(()=>!!document.querySelector('.tm-khalid.tm-both'));
  await p.screenshot({path:'shots/chromium-tm3-khalid-both.jpg',fullPage:true,quality:70});
  await p.evaluate(()=>localStorage.removeItem('ufuq-team'));await p.emulateMedia({reducedMotion:'no-preference'});
  const ok=locked==='#home'&&four==='#home'&&k.h==='#khalid'&&k.h1==='خالد يزيد العنزي'&&!k.both&&k.fit&&k.stats.length===3&&k.stats.every(n=>n>0)&&k.orbit===6&&/خالد/.test(k.title)&&/1 من/.test(k.prog||'')&&k.more===true
    &&tr.h==='#turki'&&tr.h1==='تركي عبدالكريم الدغيمان'&&tr.both&&tr.whole&&tr.story===4&&tr.said&&tr.fit&&kb;
  return ok||{locked,four,k,tr,kb};});
console.log(log.join('\n'));await b.close();})();
