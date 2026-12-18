# 3.7.5 (18 ديسمبر 2026): بطلب خالد («صلحهم كلهم») بعد تقرير التحديث الأسبوعي: الفحوص السبعة التي كانت تفشل في flows.js.
#  السبب الأول (ثلاثة فحوص) خلل حقيقي في الموقع من 2.7.2: على الجوال يختفي زر «اسأل أفق» مع النزول، لكن الموقع نفسه
#  حين يحرّك الصفحة كان يُحسب نزولًا: إغلاق «اسأل أفق» يرجع القارئ إلى مكانه فيختفي الزر فورًا، وكذلك فتح رابط من جوابه.
#  الآن: حين يحرّك الموقع الصفحة بنفسه (إرجاع القارئ إلى مكانه بعد إغلاق «اسأل أفق»، أو فتح صفحة أو معلومة) يتجاهل
#  الزر هذه الحركة لحظات (fabCalm)، ويظهر مع كل صفحة جديدة. ونزول الزائر وصعوده كما كان في 2.7.2.
#  السبب الثاني (أربعة فحوص «المخ الصغير»): منذ 3.4 يجيب «اسأل أفق» مباشرة عن الأسئلة التي كانت الفحوص تستعملها لتصل إلى
#  «فكّر أعمق»، ويحمّل عند فتحه ملفين جديدين (ai/askm.json وai/askq.txt). فصارت الفحوص تسأل أسئلة ما زالت تحتاج «فكّر أعمق»،
#  وتعدّ ملفات المخ الصغير وحدها (kb وmini). وما تتحقق منه كما هو.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
T=os.path.join(D,'..','tests','flows.js')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# الموقع: حركة الصفحة التي يقوم بها الموقع نفسه لا تُخفي الزر
rep('const fullMQ=matchMedia("(max-width:560px)");let chatY=null;',
    'const fullMQ=matchMedia("(max-width:560px)");let chatY=null,fabCalm=0;')
rep('else if(!on&&chatY!==null){const y=chatY;chatY=null;H.classList.remove("chat-on");scrollTo(0,y);}',
    'else if(!on&&chatY!==null){const y=chatY;chatY=null;H.classList.remove("chat-on");fabCalm=Date.now()+700;scrollTo(0,y);}')
rep('''/* 2.7.2: على الجوال كان الزر يغطي النص وقت القراءة، فيختفي مع النزول ويرجع مع أي صعود */
{let fy=scrollY;const narrow=matchMedia("(max-width:560px)");
 addEventListener("scroll",()=>{const y=scrollY;
  if(narrow.matches&&y>fy+8&&y>160)fab.classList.add("away");''',
'''/* 2.7.2: على الجوال كان الزر يغطي النص وقت القراءة، فيختفي مع النزول ويرجع مع أي صعود.
   3.7.5: وحين يحرّك الموقع الصفحة بنفسه لا يحسبها نزولًا: كان الزر يختفي فور إغلاق «اسأل أفق» (ترجع الصفحة إلى مكان القارئ)،
   وبعد فتح رابط من جوابه. فيتجاهل الحركة لحظات (fabCalm)، ويظهر مع كل صفحة أو معلومة تُفتح */
{let fy=scrollY;const narrow=matchMedia("(max-width:560px)");
 addEventListener("hashchange",()=>{fabCalm=Date.now()+700;fab.classList.remove("away");});
 addEventListener("scroll",()=>{const y=scrollY;
  if(Date.now()<fabCalm){fy=y;if(y<=160||!narrow.matches)fab.classList.remove("away");return;}
  if(narrow.matches&&y>fy+8&&y>160)fab.classList.add("away");''')

# الإصدار وسجل التحديثات
rep('الإصدار 3.7.4 · آخر تحديث 18 ديسمبر 2026','الإصدار 3.7.5 · آخر تحديث 18 ديسمبر 2026')
rep('\n {v:"3.7.4",date:"2026-12-18",title:"تحديث أسبوعي"',
    '\n {v:"3.7.5",date:"2026-12-18",title:"زر «اسأل أفق» لا يختفي فجأة",items:["على الجوال كان زر «اسأل أفق» يختفي فور إغلاقه، أو بعد فتح رابط من جوابه، لأن الصفحة ترجع بك إلى مكانك. صار لا يختفي إلا حين تنزل في الصفحة بنفسك، ويرجع مع أي صعود كما كان، ويظهر مع كل صفحة تفتحها."]},'
    '\n {v:"3.7.4",date:"2026-12-18",title:"تحديث أسبوعي"')
open(P,'w',encoding='utf-8').write(s)

# الاختبارات
s=open(T,encoding='utf-8').read()
rep("await t('drawer closed on mobile after link',async()=>await p.locator('#drawer').isHidden());\n",
"""await t('drawer closed on mobile after link',async()=>await p.locator('#drawer').isHidden());
// 3.7.5: الزر يختفي مع نزول الزائر بنفسه (هنا بعجلة الفأرة) ويرجع مع الصعود، ولا يختفي حين يحرّك الموقع الصفحة: بعد إغلاق «اسأل أفق» وبعد رابط من جوابه
await t('ask button (2.7.2, 3.7.5): on a phone it hides while you scroll down and comes back when you scroll up; closing «اسأل أفق» or following a link from its answer keeps it',async()=>{
  const c=await b.newContext({viewport:{width:390,height:844}});const q=await c.newPage();await c.route(/gc\\.zgo\\.at|fonts\\.(googleapis|gstatic)\\.com/,r=>r.abort());
  q.on('pageerror',e=>log.push('JS ERROR (fab): '+e.message));await q.goto(base+'#topic-planets');await q.waitForTimeout(400);
  const away=()=>q.evaluate(()=>document.querySelector('#fab').classList.contains('away')),at=()=>q.evaluate(()=>scrollY);
  await q.mouse.move(200,400);await q.mouse.wheel(0,1500);await q.waitForTimeout(300);const a1=await away();
  await q.mouse.wheel(0,-300);await q.waitForTimeout(300);const a2=await away();
  await q.click('#fab');await q.fill('#ask-input','ليش المريخ احمر');await q.press('#ask-input','Enter');await q.waitForTimeout(200);
  await q.click('#d-close');await q.waitForTimeout(400);const y3=await at(),a3=await away();
  await q.click('#fab');await q.fill('#ask-input','ليش المريخ احمر');await q.press('#ask-input','Enter');await q.waitForTimeout(200);
  await q.click('.msg.bot:last-child a:not(.src-link)');await q.waitForTimeout(500);const y4=await at(),a4=await away(),h=await q.evaluate(()=>location.hash);await c.close();
  return a1&&!a2&&y3>160&&!a3&&y4>160&&!a4&&h.length>1||{a1,a2,y3,a3,y4,a4,h};});
""")
# «المخ الصغير»: أسئلة ما زالت تحتاج «فكّر أعمق» بعد 3.4، وملفات المخ الصغير وحدها
rep(" {let c,q,reqs;\n",
""" /* 3.7.5: منذ 3.4 يجيب «اسأل أفق» مباشرة عن «كم ياخذ وقت لين يوصلنا ضوء الشمس؟» و«ودي أعرف ليش رواد الفضاء ما يطيحون…»، ويعتذر عن
    «كم سعر رحلة سياحية للفضاء» على أنها خارج الموسوعة دون عرض «فكّر أعمق». فصارت هذه الفحوص تسأل أسئلة ما زالت تصل إليه،
    وتعدّ ملفات المخ الصغير وحدها (kb وmini)، لأن «اسأل أفق» يحمّل عند فتحه منذ 3.4 ملفين آخرين (askm.json وaskq.txt). */
 const SB_SUN='عندي سؤال يحيرني من زمان: الشمس تشتعل من مليارات السنين، طيب وش اللي يخليها تحترق إذا ما فيه هواء في الفضاء؟',
   SB_ECL='هل حقاً أن الأشعة التى تاتي اثناء كسوف الشمس مضرة للنظر وما السبب؟',sbFiles=r=>r.filter(x=>/^\\/ai\\/(kb|mini)\\./.test(x)).sort().join(',');
 {let c,q,reqs;
""")
rep("say(q,'كم ياخذ وقت لين يوصلنا ضوء الشمس؟',300)","say(q,SB_SUN,300)",2)
rep("tt==='كم عمر ضوء الشمس الذي يصلنا؟'","tt==='كيف تتوهج الشمس دون أكسجين في الفضاء؟'")
rep("ai=reqs.filter(x=>x.startsWith('/ai/')).sort().join(',')","ai=sbFiles(reqs)",2)
rep("say(q,'كم سعر رحلة سياحية للفضاء',100)","say(q,'كم سعر تذكرة رحلة للقمر',100)")
rep("say(q,'ودي أعرف ليش رواد الفضاء ما يطيحون على الأرض وهم فوق في المحطة',100)","say(q,SB_ECL,100)")
rep("tt==='لماذا يطفو رواد الفضاء في المحطة؟'","tt==='هل يمكن النظر إلى كسوف الشمس؟'")
open(T,'w',encoding='utf-8').write(s)
print('patch178 ok')
