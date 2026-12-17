# 3.7.2 (بطلب خالد، 17 ديسمبر 2026): «يوم يصير التبويب اسمه أفق الذكاء هو اكثر واحد يطور»، «وجه القطوه ذا 3: خربان»،
# و«زيد اشياء شااااطحه انا ما اعرفها سوها مفاجئة لي». الاسم يقف وقتًا أقصر، والوجوه تظهر صحيحة على الأجهزة بالعربي،
# وخمس شطحات جديدة نادرة. التفاصيل في tools/README.md. يُطبَّق بعد patch174.py.
import os
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(rel,a[:70],s.count(a));s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
edit('src/ai-horizon.html',[
 ('   دار خمس دقائق من «🌙 أفق ينتظرك…» بدل الاسم ثم وقف عليه */\n',
  '   دار خمس دقائق من «🌙 أفق ينتظرك…» بدل الاسم ثم وقف عليه.\n'
  '   3.7.2: يرمش الاسم أربع مرات أسرع (كان ثماني)، ويرتاح على اللمس ثانية ونصفًا (كان أربعًا)، فلا يطول أكثر من الوجوه.\n'
  '   وخمس شطحات نادرة أخرى في TAB_SP (تحية العربية في أسطوانة فوياجر الذهبية، وكم قطعت الأرض حول الشمس منذ فتحت الصفحة،\n'
  '   وسنة الأرض كما تراها الشعرى الآن، وسؤال فيرمي، و«أنت هنا» من صورة النقطة الزرقاء الباهتة) */\n'),
 ('const TAB_SP={see:"i see you :)",night:"ليش صاحي؟ :)",cat:">:3",wow:"📡 6EQUJ5"};',
  '/* الشطحات الخمس الجديدة (3.7.2) بترتيب tabPick. gold: الجملة الثانية من التحية العربية في أسطوانة فوياجر الذهبية 1977\n'
  '   («تحياتنا لأصدقائنا في النجوم. ونتمنى أن نلتقي بكم يومًا ما»). km: سرعة الأرض في مدارها 29.78 كم/ث في المتوسط، منذ فتح الصفحة.\n'
  '   sirius: الشعرى على 8.6 سنة ضوئية، فالضوء الذي يصلها الآن غادر الأرض قبل 8.6 سنة */\n'
  'const TAB_SP={see:"i see you :)",night:"ليش صاحي؟ :)",cat:">:3",wow:"📡 6EQUJ5",gold:"📀 ونتمنى أن نلتقي بكم يومًا ما",km:"🌍 قطعنا {k} كم",sirius:"الشعرى ترانا في {y}",fermi:"أين الجميع؟",dot:"أنت هنا ·"};\n'
  'const TAB_NEW=["gold","{km}","sirius","fermi","dot"],TAB_T0=Date.now();\n'
  '/* الوجه بلا حروف (3: و:) و:( و>:3): سفاري الآيفون يحذف علامات الاتجاه من اسم التبويب ويعرضه باتجاه لغة الجهاز، فيظهر «3:» على جهاز بالعربي «:3».\n'
  '   فعلى جهاز لغته من اليمين إلى اليسار يُكتب الوجه مقلوبًا وأقواسه معكوسة (tabMir) ويُحاط بعلامة اتجاه من اليمين (\\u200f)،\n'
  '   فيظهر كما كتبه خالد بالعلامات أو بدونها */\n'
  'const tabRtl=/^(ar|he|fa|ur)\\b/i.test((navigator.languages&&navigator.languages[0])||navigator.language||"");\n'
  'const tabMir=s=>[...s].reverse().map(c=>({"(":")",")":"(","<":">",">":"<","[":"]","]":"[","{":"}","}":"{"})[c]||c).join("");'),
 ('    const r=Math.random();if(r<.07)return TAB_SP.cat;if(r<.17)return "{cd}";if(r<.24)return TAB_SP.wow;}',
  '    const r=Math.random();if(r<.07)return TAB_SP.cat;if(r<.17)return "{cd}";if(r<.24)return TAB_SP.wow;\n'
  '    if(r<.42){const k=TAB_NEW[Math.min(4,Math.floor((r-.24)/.036))];return k==="sirius"?TAB_SP.sirius.replace("{y}",Math.floor(1970+now/315576e5-8.6)):TAB_SP[k]||k;}}'),
 ('   والعدّاد يُكتب ثم يعدّ ست ثوانٍ أمامك، وكل إطار محسوب للحظة ظهوره */\n',
  '   والعدّاد يُكتب ثم يعدّ ست ثوانٍ أمامك، وكل إطار محسوب للحظة ظهوره، ومثله كيلومترات الأرض (3.7.2) */\n'),
 ('    ltr=!/[\\u0600-\\u06ff\\u200f]/.test(fx),w=x=>ltr?"\\u200e"+x+"\\u200e":x,\n',
  '    tk={"{cd}":tabCount,"{km}":t=>TAB_SP.km.replace("{k}",Math.round(Math.max(0,t-TAB_T0)/1e3*29.78).toLocaleString("en-US"))}[fx],\n'
  '    rtl=tabRtl&&!tk&&/^[!-~]+$/.test(fx)&&!/[A-Za-z]/.test(fx),\n'
  '    ltr=!rtl&&!/[\\u0600-\\u06ff\\u200f]/.test(tk?tk(t0||Date.now()):fx),w=x=>rtl?"\\u200f"+x+"\\u200f":ltr?"\\u200e"+x+"\\u200e":x,\n'),
 ('    blink=(s,n,v)=>{while(n--)F.push([v?w(s+"_"):s+"_",500],[v?w(s):s,500]);},',
  '    blink=(s,n,v,d=500)=>{while(n--)F.push([v?w(s+"_"):s+"_",d],[v?w(s):s,d]);},'),
 ('  blink(name,8);wipe(name);\n'
  '  if(fx==="{cd}"){type(tabCount(at()),1);for(let n=6;n--;)F.push([w(tabCount(at())),1000]);wipe(tabCount(at()),1);}\n'
  '  else{type(fx,1);blink(fx,3,1);wipe(fx,1);}\n',
  '  blink(name,4,0,350);wipe(name);\n'
  '  if(tk){type(tk(at()),1);for(let n=6;n--;)F.push([w(tk(at())),1000]);wipe(tk(at()),1);}\n'
  '  else{const s=rtl?tabMir(fx):fx;type(s,1);blink(s,3,1);wipe(s,1);}\n'),
 ('/* على الجوال (اللمس) يبقى الاسم كاملًا أربع ثوانٍ بين الدورات (كانت عشرين في 3.7، فلا يُرى شيء في قائمة التبويبات أغلب الوقت) */\n',
  '/* على الجوال (اللمس) يبقى الاسم كاملًا ثانية ونصفًا بين الدورات (كانت عشرين في 3.7 وأربعًا في 3.7.1، فلا يُرى شيء في قائمة التبويبات أغلب الوقت) */\n'),
 ('if(tabTouch())tabTm=setTimeout(tabRun,4000);else tabRun();','if(tabTouch())tabTm=setTimeout(tabRun,1500);else tabRun();'),
 ('<small class="ver">الإصدار 3.7.1 · آخر تحديث 17 ديسمبر 2026</small>','<small class="ver">الإصدار 3.7.2 · آخر تحديث 17 ديسمبر 2026</small>'),
 ('const CHANGELOG=[\n','const CHANGELOG=[\n {v:"3.7.2",date:"2026-12-17",title:"شطحات جديدة في التبويب",items:['
  '"صار اسم «أفق الذكاء» يقف في التبويب وقتًا أقصر، فتظهر الوجوه والأسرار أكثر.",'
  '"على الأجهزة التي لغتها العربية صار وجه القطوة يظهر \\u20663:\\u2069 كما هو، ومعه \\u2066:)\\u2069 و\\u2066:(\\u2069.",'
  '"وفي التبويب خمسة أسرار جديدة، كلها من الفضاء وكلها حقيقية. لن نقول ما هي 👀"]},\n'),
])
edit('src/en/ui.py',[
 ("""     'const TAB_SP={see:"i see you :)",night:"why are you up? :)",cat:">:3",wow:"📡 6EQUJ5"};'),""",
  """     'const TAB_SP={see:"i see you :)",night:"why are you up? :)",cat:">:3",wow:"📡 6EQUJ5",gold:"📀 hello from the children of planet Earth",km:"🌍 we’ve moved {k} km",sirius:"Sirius sees us in {y}",fermi:"where is everybody?",dot:"you are here ·"};'),"""),
 ("""    ('const TAB_SP={see:"i see you :)",night:"ليش صاحي؟ :)",cat:">:3",wow:"📡 6EQUJ5"};',""",
  """    ('const TAB_SP={see:"i see you :)",night:"ليش صاحي؟ :)",cat:">:3",wow:"📡 6EQUJ5",gold:"📀 ونتمنى أن نلتقي بكم يومًا ما",km:"🌍 قطعنا {k} كم",sirius:"الشعرى ترانا في {y}",fermi:"أين الجميع؟",dot:"أنت هنا ·"};',"""),
])
print('patch175 ok')
