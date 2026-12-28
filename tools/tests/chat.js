/* اختبار «أفق يسولف» (3.9): المحادثة نفسها، لا جواب سؤال واحد.
   التشغيل من داخل tools/tests بعد نسخ index.html إلى site.html:  node chat.js      (و -v لكل الردود)

   جزآن:
   1) الحارس: السوالف لا تسرق سؤالًا حقيقيًا. يمر على كل أسئلة الاختبارات (ask.js وask_full.json) وكل صيغ بنك الأسئلة (ai/askq.txt):
      - لا يُفهم أي منها «سوالف فقط» (إلا أسئلة «من أنت؟» التي يجيبها أفق عن نفسه من قبل 3.9).
      - إذا قُطعت من أوله أو آخره كلمة سوالف («تمام…»، «…شكرًا»)، يبقى جوابه هو نفسه بلا قطع.
      - في أول المحادثة لا يُفهم أي منها «ليش؟» أو «وضح» بلا سؤال قبلها.
      - وبعد جواب سابق، لا يُفهم أي منها «السؤال نفسه عن شيء آخر» («والنجوم؟»)، إلا ما يبدأ بواو ويقصر عن ثلاث كلمات.
   2) محادثات: كل محادثة أدوار، ولكل دور ما يجب أن يحدث: answer:K… (أجاب بهذه المعلومة)، small (رد سوالف بلا بحث)،
      offer (رد ومعه سؤال مقترح)، has:"…" (في الرد هذا النص)، not:"…" (ليس فيه)، decline (اعتذر).
      كُتبت المحادثات من كلام الناس العادي قبل ضبط الردود، ومنها مثال خالد: «تمام شكرا» بعد جواب. */
const {chromium}=require('playwright');
const path=require('path'),fs=require('fs');
const verbose=process.argv.includes('-v');
const file=process.argv.slice(2).find(a=>!a.startsWith('-'))||'site.html';
const ROOT=path.join(__dirname,'..','..');

const CONVS=[
 // مثال خالد
 {name:"تمام شكرا بعد جواب",turns:[["كم عمر الشمس",{answer:"K"}],["تمام شكرا",{small:1,offer:1,has:"الشمس",not:"لم أجد"}],["اي",{answer:"K",has:"👇"}]]},
 {name:"3.19 شخصية الزائر",turns:[["وين شخصيتي؟",{small:1,has:"أعلى الصفحة"}],["كيف انقل شخصيتي لجوال ثاني",{small:1,has:"رمز"}],["كم عمر الشمس",{answer:"K"}]]},
 {name:"حلو ثم ليش",turns:[["وش اكبر كوكب",{answer:"K"}],["حلو",{small:1,offer:1}],["ليش؟",{small:1,has:"المشتري",not:"لم أجد جواب سؤالك السابق"}],["وضح أكثر",{small:1,not:"لم أجد"}]]},
 {name:"والشمس بعد المشتري",turns:[["وش اكبر كوكب",{answer:"K"}],["طيب والشمس؟",{answer:"K",has:"الشمس"}]]},
 {name:"والنجوم بعد الشمس",turns:[["كم عمر الشمس",{answer:"K"}],["والنجوم؟",{answer:"K",has:"النجوم"}]]},
 {name:"وش يعني كذا يشرح المصطلح",turns:[["ما هو الثقب الأسود",{answer:"G"}],["وش يعني كذا؟",{small:1,has:"«أفق الحدث» تعني"}]]},
 {name:"ما فهمت",turns:[["ما هو المستعر الأعظم",{answer:"G"}],["ما فهمت",{small:1,has:"الخلاصة"}]]},
 {name:"واو ثم اي ثم لا",turns:[["ما هو الثقب الأسود",{answer:"G"}],["واو",{small:1,offer:1}],["ايوه",{answer:"",has:"👇"}],["لا خلاص شكرا",{small:1,has:"العفو",not:"لم أجد"}],["باي",{small:1,has:"أمان الله"}]]},
 {name:"لا بعد اقتراح",turns:[["كم بعد القمر عنا",{answer:"K"}],["شكرا",{small:1,offer:1}],["لا",{small:1,not:"👇"}]]},
 {name:"سلام وسؤال حال",turns:[["السلام عليكم",{small:1,has:"وعليكم السلام"}],["كيفك",{small:1,has:"بخير"}],["تمام",{small:1,has:"الحمد لله"}]]},
 {name:"هلا كيف الحال بجملة",turns:[["هلا والله كيف حالك",{small:1,has:"أهلًا"}]]},
 {name:"اسم ثم شكر بالاسم",turns:[["اسمي خالد",{small:1,has:"خالد"}],["كم عمر القمر؟",{}],["مشكور",{small:1,has:"يا خالد"}]]},
 {name:"سؤال بعد شكر في جملة واحدة",turns:[["كم عمر الشمس",{answer:"K"}],["تمام شكرا، وكم بعد القمر عنا؟",{answer:"K",has:"العفو",not:"لم أجد"}]]},
 {name:"شكر في آخر السؤال",turns:[["كم بعد القمر عنا شكرا",{answer:"K",has:"العفو"}]]},
 {name:"زهقان ثم معلومة ثانية",turns:[["زهقان",{answer:"",has:"🎲"}],["معلومة ثانية",{answer:""}],["سولف معي",{answer:""}]]},
 {name:"أسئلة عن أفق",turns:[["كم عمرك",{small:1,has:"يومًا"}],["مين سواك",{small:1,has:"خالد"}],["وينك ساكن",{small:1,has:"متصفحك"}],["وش تحب",{small:1,has:"الثقوب السوداء"}],["انت ذكي",{small:1}],["احبك",{small:1}]]},
 {name:"زعلان من الجواب",turns:[["كم عمر الشمس",{answer:"K"}],["غلط",{small:1,has:"آسف"}],["ما فهمتني",{small:1,has:"🙏"}]]},
 {name:"ضحك وإيموجي",turns:[["ههههههه",{small:1}],["😂",{small:1,offer:1}],["👍",{answer:"",has:"👇"}],["❤️",{small:1}]]},
 {name:"ليش بلا سؤال قبلها",turns:[["ليش؟",{small:1,has:"اسألني أولًا"}]]},
 {name:"متأكد يبقى سؤال مصدر",turns:[["هل يوجد ماء على القمر",{answer:"K"}],["متاكد؟",{small:1,has:"مصدره"}],["صحيح؟",{small:1,has:"مصدره"}]]},
 {name:"السوالف لا تمسح الجواب السابق",turns:[["كم حجم المشتري",{answer:"K"}],["رهيب",{small:1}],["والله حلو",{small:1}],["زيدني",{small:1,has:"المشتري"}]]},
 // أسئلة تبدأ بكلمات تشبه السوالف: تبقى أسئلة
 {name:"أسئلة لا تُسرق",turns:[["اي كوكب اكبر",{answer:"K"}],["هل الثقب الاسود خطير",{not:"يسعدني"}],["طيب ليش المريخ احمر",{answer:"K"}],["لا يوجد ماء على القمر؟",{answer:"K"}],["تمام وش هي المجرة",{answer:""}]]},
];

(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto('file://'+path.resolve(file));await p.waitForTimeout(500);
{const f=path.join(ROOT,'ai','askq.txt');if(fs.existsSync(f))await p.evaluate(t=>window.pqSetRaw&&pqSetRaw(t),fs.readFileSync(f,'utf8'));}
{const f=path.join(ROOT,'ai','askm.json');if(fs.existsSync(f))await p.evaluate(t=>window.pmSetModel&&pmSetModel(JSON.parse(t)),fs.readFileSync(f,'utf8'));}
await require('./aqload.js')(p); // 4.2: المخ الجديد
if(!(await p.evaluate(()=>typeof chatParse==='function'))){console.log('CHAT: هذه النسخة قبل 3.9 (لا chatParse)');await b.close();return;}

// ===== 1) الحارس =====
const qs=new Map();const add=(q,id)=>{q=String(q).trim();if(q&&!qs.has(q))qs.set(q,id||null);};
fs.readFileSync(path.join(ROOT,'ai','askq.txt'),'utf8').split('\n').forEach(l=>{const [id,...ps]=l.split('|');ps.forEach(x=>add(x,id));});
{const J=JSON.parse(fs.readFileSync(path.join(__dirname,'ask_full.json'),'utf8'));Object.values(J).forEach(v=>Array.isArray(v)&&v.forEach(([q,e])=>add(q,[].concat(e)[0])));}
{const A=fs.readFileSync(path.join(__dirname,'ask.js'),'utf8');for(const m of A.matchAll(/\["[^"\]]{2,12}","([^"]+)",\s*(\[[^\]]*\]|"[^"]*")\]/g))add(m[1],null);}
const G=await p.evaluate(list=>{
  const out={n:list.length,small:[],strip:[],changed:[],first:[],ctx:[]};
  const reset=()=>{CHAT.last=null;CHAT.aq=null;CHAT.pick=null;CHAT.subj=null;CHAT.offer=null;CHAT.name="";CHAT.asked="";};
  const pick=q=>{const k=kbPick(searchKB(q.replace(GLOSS_TAIL,"")));return k?k.e.id:"none";};
  const sunQ="كم عمر الشمس",sun=kbPick(searchKB(sunQ));
  for(const [q,id] of list){
    reset();
    if(chatIsSmall(q)){out.small.push([q,id]);continue;}
    const sm=chatSmall(q);
    if(sm&&(sm.reply||sm.act))out.small.push([q,id,"reply"]);
    else if(sm&&sm.rest){out.strip.push(q);const a=pick(q),b2=pick(sm.rest);if(a!==b2)out.changed.push([q,id,a,b2,sm.rest]);}
    reset();if(chatFollow(q))out.first.push(q);
    reset();CHAT.last={e:sun.e,q:sunQ,rel:[],subj:{ent:"الشمس",s:"الشمس"}};const f=chatFollow(q);if(f&&f.loose)out.ctx.push([q,f.q]);
  }
  reset();return out;},[...qs]);
/* «كم عمرك» و«كيفك» في أسئلة الاختبار متوقعها «ما فيه جواب»: رد السوالف عليها ليس جوابًا خاطئًا. الخطأ أن يسرق سؤالًا جوابه معلومة */
const badSmall=G.small.filter(([q,id])=>/^[KG]\d/.test(String(id))&&String(id)!=="K187");
const better=G.changed.filter(([q,id,a,b2])=>id&&b2===id&&a!==id),worse=G.changed.filter(([q,id,a,b2])=>id&&a===id&&b2!==id);
console.log(`GUARD ${G.n} questions: understood as small talk ${G.small.length} (not «who are you»: ${badSmall.length}); small talk cut off ${G.strip.length}, answer changed ${G.changed.length} (better ${better.length}, worse ${worse.length}); «ليش/وضح» with no previous question ${G.first.length}; «والنجوم» rule after an answer ${G.ctx.length}`);
const show=(t,a)=>{if(a.length)console.log('  '+t+':\n'+a.slice(0,verbose?999:12).map(x=>'    '+JSON.stringify(x)).join('\n'));};
show('small talk (not K187)',badSmall);if(verbose)show('cut',G.strip);show('answer changed after cut',G.changed);show('first-turn follow-up',G.first);show('«والنجوم» rule',G.ctx);

// ===== 2) المحادثات =====
let pass=0,fail=0;
for(const c of CONVS){
  const res=await p.evaluate(async turns=>{const log=document.querySelector('#log');log.replaceChildren();
    CHAT.last=null;CHAT.aq=null;CHAT.pick=null;CHAT.subj=null;CHAT.offer=null;CHAT.name="";CHAT.asked="";CHAT.seen.clear();const out=[];
    for(const [q] of turns){const before=CHAT.last;await ask(q);await new Promise(r=>setTimeout(r,20));const m=[...log.querySelectorAll('.msg.bot')].pop();
      const cl=m.cloneNode(true);cl.querySelectorAll('details,.note').forEach(x=>x.remove());
      out.push({text:cl.textContent.replace(/[\u200B\u2060-\u2064]/g,'').replace(/\s+/g,' ').trim(),think:!!m.querySelector('details.think'),
        offer:!!m.querySelector('.schip.offer'),ans:CHAT.last&&CHAT.last!==before&&CHAT.last.e?CHAT.last.e.id:CHAT.last!==before?"none":null});}
    return out;},c.turns);
  const errs2=[];
  c.turns.forEach(([q,exp],i)=>{const r=res[i];
    if(exp.small&&(r.think||r.ans))errs2.push(`«${q}»: كان المتوقع رد سوالف، فبحث (${r.ans})`);
    if(exp.answer!=null&&(!r.ans||r.ans==="none"||!r.ans.startsWith(exp.answer)))errs2.push(`«${q}»: كان المتوقع جوابًا ${exp.answer}…، والنتيجة ${r.ans}`);
    if(exp.offer&&!r.offer)errs2.push(`«${q}»: لا سؤال مقترح`);
    if(exp.has&&!r.text.includes(exp.has))errs2.push(`«${q}»: ليس في الرد «${exp.has}»`);
    if(exp.not&&r.text.includes(exp.not))errs2.push(`«${q}»: في الرد «${exp.not}»`);});
  if(errs2.length){fail++;console.log('FAIL '+c.name+'\n  '+errs2.join('\n  '));}else pass++;
  if(verbose||errs2.length)res.forEach((r,i)=>console.log('    👤 '+c.turns[i][0]+'\n    🤖 '+r.text.slice(0,200)));
}
console.log(`CHAT CONVERSATIONS ${pass}/${pass+fail}`);
const guardFail=badSmall.length>0||worse.length>0||G.first.length>0;
console.log(guardFail||fail?'CHAT FAIL':'CHAT OK');
if(errs.length)console.log('page errors:',[...new Set(errs)].slice(0,5));
process.exitCode=guardFail||fail?1:0;await b.close();})();
