# 3.7.1 (بطلب خالد «حلها»، 17 ديسمبر 2026): التبويب الحي يتحرك في قائمة التبويبات على الآيفون.
# سفاري على الآيفون لا يُظهر اسم الصفحة إلا في قائمة التبويبات، ولا يخبر الصفحة حين تُفتح هذه القائمة (علة WebKit 205942)،
# فكانت دورة 3.7 ترتاح عشرين ثانية بالاسم كاملًا، وتقف تمامًا حين تُخفى الصفحة. التفاصيل في tools/README.md. يُطبَّق بعد patch173.py.
import os
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(rel,a[:70],s.count(a));s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
edit('src/ai-horizon.html',[
 ('   ولا يعمل مع «تقليل الحركة» ولا الوضع الأحمر ولا إطفاء «أفق يكلمك»، ولا في أفق المثبّت (لا تبويب فيه)، ولا لمحركات البحث */\n',
  '   ولا يعمل مع «تقليل الحركة» ولا الوضع الأحمر ولا إطفاء «أفق يكلمك»، ولا في أفق المثبّت (لا تبويب فيه)، ولا لمحركات البحث.\n'
  '   وعلى الأجهزة باللمس (3.7.1): لا يُرى اسم الصفحة إلا في قائمة التبويبات، وسفاري الآيفون لا يخبر الصفحة حين تُفتح (علة WebKit 205942)،\n'
  '   فيدور فيها بلا توقف طويل (أربع ثوانٍ بالاسم كاملًا بين الدورات)، ولا يقف حين تفقد الصفحة التركيز، وإن أُخفيت الصفحة\n'
  '   دار خمس دقائق من «🌙 أفق ينتظرك…» بدل الاسم ثم وقف عليه */\n'),
 ('let tabT="",tabTm=0,tabN=0,tabC=0,tabP=0,tabAct=Date.now(),tabSaw=0,tabNight=0;\n'
  'const tabOk=()=>!TAB_BOT&&!tabP&&document.visibilityState!=="hidden"&&',
  'let tabT="",tabTm=0,tabN=0,tabC=0,tabP=0,tabAct=Date.now(),tabSaw=0,tabNight=0,tabHid=0;\n'
  'const tabTouch=()=>matchMedia("(pointer: coarse)").matches;\n'
  'const tabOk=()=>!TAB_BOT&&!tabP&&(document.visibilityState!=="hidden"||tabTouch()&&Date.now()-tabHid<300000)&&'),
 ('/* على الجوال (اللمس) يبقى الاسم كاملًا عشرين ثانية بين الدورات: لا فأرة ولا اختصارات فيه تنبّهنا قبل المشاركة */\n',
  '/* على الجوال (اللمس) يبقى الاسم كاملًا أربع ثوانٍ بين الدورات (كانت عشرين في 3.7، فلا يُرى شيء في قائمة التبويبات أغلب الوقت) */\n'),
 ('if(matchMedia("(pointer: coarse)").matches)tabTm=setTimeout(tabRun,20000);else tabRun();',
  'if(tabTouch())tabTm=setTimeout(tabRun,4000);else tabRun();'),
 ('document.addEventListener("visibilitychange",()=>{if(document.visibilityState==="hidden")tabStop();else tabAgain();}); /* قبل «أفق ينتظرك…» تحته، فيجد الاسم كاملًا */\n',
  '/* قبل «أفق ينتظرك…» تحته، فيجد الاسم كاملًا. وعلى اللمس يدور بعد ثانية ونصف من «أفق ينتظرك…» نفسه، ويرجع إليه كاملًا قبل «رجعت!» */\n'
  'document.addEventListener("visibilitychange",()=>{if(document.visibilityState==="hidden"){tabStop();tabHid=Date.now();if(tabTouch())tabTm=setTimeout(tabRun,1500);}else tabAgain();});\n'),
 ('addEventListener("blur",()=>tabHold(1,1));',
  'addEventListener("blur",()=>{if(!tabTouch())tabHold(1,1);}); /* لا على اللمس: قد يفقد التركيز في قائمة التبويبات نفسها */\n'),
 ('<small class="ver">الإصدار 3.7 · آخر تحديث 17 ديسمبر 2026</small>','<small class="ver">الإصدار 3.7.1 · آخر تحديث 17 ديسمبر 2026</small>'),
 ('const CHANGELOG=[\n','const CHANGELOG=[\n {v:"3.7.1",date:"2026-12-17",title:"التبويب يتحرك على الآيفون",items:['
  '"على الآيفون لا يظهر اسم الصفحة إلا في قائمة التبويبات، فصار تبويب «أفق» يتحرك فيها أغلب الوقت بدل أن يرتاح عشرين ثانية بين كل مرة وأخرى.",'
  '"وإذا انتقلت إلى تبويب آخر في الجوال يكتب «🌙 أفق ينتظرك…» ويتحرك منه خمس دقائق، ثم يقف عليه."]},\n'),
])
print('patch174 ok')
