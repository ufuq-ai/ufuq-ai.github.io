# 1.16.2 كلام أفق في «رسالة وداع» (خالد، 8 ديسمبر 2026: «حطت تعليقات ل أفق ل ذي الرسالة»، ثم «سو ١ و ٢ و ٣ و اختار أ»):
#  - أربع جمل هادئة بالفصحى في BYE_FW، لا في FW_T (فـ AR_FW في tools/src/en/ui.py يبقى نسخة حرفية منه، ولا صفحة #bye في الإنجليزية):
#    in بعد فتح الصفحة بثلاث ثوانٍ مرة واحدة أبدًا، وfast للقراءة السريعة، وidle للسكون ثلاث دقائق، وend في آخر الرسالة.
#  - مزاح أفق المعتاد يبقى ساكتًا فيها: في #bye لا يقال إلا ما مفتاحه bye-، وهذه لا تقال في غيرها.
#  - الرسالة أقصر من صفحات الموسوعة (نحو أربع شاشات في الجوال وأقل في الكمبيوتر)، فلها قاعدتان:
#    آخر الرسالة حين يصعد التوقيع «خالد» إلى أعلى 60% من الشاشة (فلا تغطي الفقاعة آخر سطورها)، لا آخر الصفحة بعد التذييل،
#    ولها الأولوية على جملة السرعة (زر End أو نزول سريع إلى الآخر يطلب الاثنتين، والانتظار يتسع لواحدة)؛
#    والقراءة السريعة نزولًا فقط، شاشتان في ثانية أو 60% من طول الصفحة، أيهما أقل (خمس شاشات في ثانية لا تبلغها الرسالة كلها)،
#    فمن أنهى الرسالة وصعد بسرعة إلى أولها لا يقال له «على مهلك».
#  - فقاعة اختفت لأن صفحة الوداع فتحت (أو الوضع الأحمر أو إطفاء أفق يكلمك) لا يعود مؤقّتها يحسب أن أفق سكت،
#    فلا تقطع الفقاعة التي بعدها قبل وقتها.
#  - جملة آخر الرسالة تقال حتى بعد ثلاث فقاعات في الزيارة (خالد: «اي» على «تبي جملة «إنترستلر» تطلع حتى لو كذا؟»).
#  - (1.16.1 أخذه فحص الروابط الأسبوعي في patch108.py، فهذا 1.16.2)
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# الجمل، ومؤقّت جملة البداية
rep(' "بشتاق لكم والله، وكل ما أرفع راسي للسماء بتذكركم. شكرًا إنكم كنتم جزء من الحكاية."];\n',
    ' "بشتاق لكم والله، وكل ما أرفع راسي للسماء بتذكركم. شكرًا إنكم كنتم جزء من الحكاية."];\n'
    '/* كلام أفق في هذه الصفحة (1.16.2، اختاره خالد): هادئ بلا مزاح. خارج FW_T لأن الصفحة عربية فقط */\n'
    'const BYE_FW={in:"عادةً أمزح في كل صفحة… إلا هذه. اقرأها على مهلك.",\n'
    ' fast:"على مهلك… هذه رسالة تُقرأ بالقلب، لا بالسرعة.",\n'
    ' idle:"خذ وقتك. بعض الرسائل تحتاج لحظة صمت.",\n'
    ' end:"في «إنترستلر» قالت الدكتورة براند إن الحب هو الشيء الوحيد الذي يعبر الزمان والمكان. فالرسالة وصلت، أينما كنتم."};\n'
    'let byeT=0;\n')
rep('  fwNext=null;fwBox.replaceChildren();fwBusy=0;\n  const ps=a=>',
    '  fwNext=null;fwBox.replaceChildren();fwBusy=0;\n'
    '  clearTimeout(byeT);byeT=setTimeout(()=>fwSay("bye-in",BYE_FW.in,1),3000);\n'
    '  const ps=a=>')
rep('صفحة مؤقتة تُشال حين يطلب، و«أفق يكلمك» يسكت فيها */',
    'صفحة مؤقتة تُشال حين يطلب، و«أفق يكلمك» لا يمزح فيها */')

# في #bye لا يقال إلا ما مفتاحه bye-، وهذه لا تقال في غيرها
rep('if(!fwOn()||setGet().red||location.hash==="#bye"||fwS.k[key]||fwS.n>=3||',
    'if(!fwOn()||setGet().red||(location.hash==="#bye")!==key.startsWith("bye-")||fwS.k[key]||(fwS.n>=3&&key!=="bye-end")||')
# مؤقّت فقاعة شالها غيرها لا يمس fwBusy
rep('  setTimeout(()=>{b.classList.add("out");setTimeout(()=>{b.remove();fwBusy=0;},eggStill()?0:300);},Math.min(11000,4500+text.length*60));}',
    '  setTimeout(()=>{if(!b.isConnected)return;b.classList.add("out");setTimeout(()=>{b.remove();fwBusy=0;},eggStill()?0:300);},Math.min(11000,4500+text.length*60));}')

# السكون، وآخر الرسالة، والقراءة السريعة
rep('fwIt=setTimeout(()=>{if(document.visibilityState==="visible")fwSay("idle",FW_T.idle);},180000);}',
    'fwIt=setTimeout(()=>{if(document.visibilityState!=="visible")return;if(location.hash==="#bye")fwSay("bye-idle",BYE_FW.idle);else fwSay("idle",FW_T.idle);},180000);}')
rep('''addEventListener("scroll",()=>{const y=scrollY,t=performance.now(),H=innerHeight,dy=Math.abs(y-fwY);fwY=y;
  if(t-fwIn>1500)return;
  const D=document.documentElement.scrollHeight;if(D>H*3&&y+H>=D-40)fwSay("end",FW_T.end);
  if(dy>H*1.5)return;
  fwRun.push([t,dy]);fwRun=fwRun.filter(r=>t-r[0]<1000);
  if(fwRun.length>=8&&fwRun.reduce((a,r)=>a+r[1],0)>H*5)fwSay("fast",FW_T.fast);},{passive:true});''',
'''addEventListener("scroll",()=>{const y=scrollY,t=performance.now(),H=innerHeight,up=y<fwY,dy=Math.abs(y-fwY),bye=location.hash==="#bye";fwY=y;
  if(t-fwIn>1500)return;
  const D=document.documentElement.scrollHeight;
  if(bye){const g=document.querySelector(".bye-sign");if(g&&g.getBoundingClientRect().bottom<=H*.6){fwSay("bye-end",BYE_FW.end);return;}if(up)return;}
  else if(D>H*3&&y+H>=D-40)fwSay("end",FW_T.end);
  if(dy>H*1.5)return;
  fwRun.push([t,dy]);fwRun=fwRun.filter(r=>t-r[0]<1000);
  if(fwRun.length>=8&&fwRun.reduce((a,r)=>a+r[1],0)>(bye?Math.min(H*2,(D-H)*.6):H*5)){if(bye)fwSay("bye-fast",BYE_FW.fast);else fwSay("fast",FW_T.fast);}},{passive:true});''')
rep('/* السكون ثلاث دقائق، وآخر صفحة طويلة، والنزول السريع (خمس شاشات في ثانية).',
    '/* السكون ثلاث دقائق، وآخر صفحة طويلة، والنزول السريع (خمس شاشات في ثانية). وفي «رسالة وداع» (1.16.2) لها جملها،\n'
    '   وآخر الرسالة حين يصعد التوقيع إلى أعلى 60% من الشاشة (ولها الأولوية، فلا تأخذ جملة السرعة مكانها في الانتظار)،\n'
    '   والسريع نزولًا فقط، شاشتان في ثانية أو 60% من طول الصفحة، أيهما أقل.')

# سجل التحديثات والإصدار
rep('fixes:[{v:"1.16.1",date:"2026-12-08",text:"تحديث روابط مصادر: مسبار الأمل الإماراتي."}]',
    'fixes:[{v:"1.16.2",date:"2026-12-08",text:"في صفحة «رسالة وداع» صار أفق يقول كلمات قليلة هادئة تناسبها، ولا يمزح فيها."},{v:"1.16.1",date:"2026-12-08",text:"تحديث روابط مصادر: مسبار الأمل الإماراتي."}]')
rep('<small class="ver">الإصدار 1.16.1 · آخر تحديث 8 ديسمبر 2026</small>','<small class="ver">الإصدار 1.16.2 · آخر تحديث 8 ديسمبر 2026</small>')
open(P,'w',encoding='utf-8').write(s)
print('patch109 ok')
