# 3.7.3 (بطلب خالد، 17 ديسمبر 2026): «شفت كم وحده من عندهم خذهم كلهم بدون تعديل و حطها في التبويب حقنا
# عشان تصير إشارات الى آليات القتل و حط كم وحده من عندك»، و«Absolute Solv_ ذي صورتها بالغلط شيلها».
# سبعة من عناوين تبويب موقع Absolute Solver بنصها، واثنتان من عندنا. التفاصيل في tools/README.md. يُطبَّق بعد patch175.py.
import os
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(rel,a[:70],s.count(a));s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
AR='const TAB_SOL=[">:)","callback complete_","admin override_","solve.","giggle.","*giggle*",">:D","📡 إشارة من Copper-9","⚠ overheating"];'
EN='const TAB_SOL=[">:)","callback complete_","admin override_","solve.","giggle.","*giggle*",">:D","📡 a signal from Copper-9","⚠ overheating"];'
edit('src/ai-horizon.html',[
 ('   وسنة الأرض كما تراها الشعرى الآن، وسؤال فيرمي، و«أنت هنا» من صورة النقطة الزرقاء الباهتة) */\n',
  '   وسنة الأرض كما تراها الشعرى الآن، وسؤال فيرمي، و«أنت هنا» من صورة النقطة الزرقاء الباهتة).\n'
  '   3.7.3: إشارات «آليات القتل» (TAB_SOL) */\n'),
 ('const TAB_NEW=["gold","{km}","sirius","fermi","dot"],TAB_T0=Date.now();\n',
  'const TAB_NEW=["gold","{km}","sirius","fermi","dot"],TAB_T0=Date.now();\n'
  '/* إشارات «آليات القتل» (Murder Drones، 3.7.3): السبع الأولى عناوين تبويب موقع absolutesolver.com كما صوّرها خالد، بنصها حرفًا حرفًا.\n'
  '   والأخيرتان من عندنا: Copper-9 الكوكب الذي تجري عليه أحداث السلسلة، والدرونات القاتلة تسخن حتى تكاد تحترق إن لم تشرب زيت الدرونات العاملة.\n'
  '   «_» في آخر العنوان مؤشرهم، فيصير هو مؤشرنا ولا يُكتب مرتين */\n'
  +AR+'\n'),
 ('    if(r<.42){const k=TAB_NEW[Math.min(4,Math.floor((r-.24)/.036))];return k==="sirius"?TAB_SP.sirius.replace("{y}",Math.floor(1970+now/315576e5-8.6)):TAB_SP[k]||k;}}',
  '    if(r<.42){const k=TAB_NEW[Math.min(4,Math.floor((r-.24)/.036))];return k==="sirius"?TAB_SP.sirius.replace("{y}",Math.floor(1970+now/315576e5-8.6)):TAB_SP[k]||k;}\n'
  '    if(r<.6)return TAB_SOL[Math.min(8,Math.floor((r-.42)/.02))];}'),
 ('  else{const s=rtl?tabMir(fx):fx;type(s,1);blink(s,3,1);wipe(s,1);}\n',
  '  else{const s=(rtl?tabMir(fx):fx).replace(/_$/,"");type(s,1);blink(s,3,1);wipe(s,1);}\n'),
 ('<small class="ver">الإصدار 3.7.2 · آخر تحديث 17 ديسمبر 2026</small>','<small class="ver">الإصدار 3.7.3 · آخر تحديث 17 ديسمبر 2026</small>'),
 ('const CHANGELOG=[\n','const CHANGELOG=[\n {v:"3.7.3",date:"2026-12-17",title:"إشارات في التبويب",items:['
  '"في التبويب إشارات نادرة لمحبي سلسلة «آليات القتل» (Murder Drones)، منها عناوين من موقع Absolute Solver كما هي، واثنتان من عندنا."]},\n'),
])
edit('src/en/ui.py',[
 ("""    # ---------- page head and header ----------\n""",
  """    ('"""+AR+"""',\n     '"""+EN+"""'),\n    # ---------- page head and header ----------\n"""),
])
F="""// 3.7.3: إشارات «آليات القتل»، كل واحدة بنصها، و«_» في آخرها هو المؤشر نفسه فلا يُكتب مرتين
 await t('tab: the Murder Drones signals, each exactly as written, never in the first round (3.7.3)',async()=>{const r={},L='\\u200e',N='أفق الذكاء';
   const want=[[.43,L+'>:)'+L],[.45,L+'callback complete'+L,L+'callback complete_'+L],[.47,L+'admin override'+L,L+'admin override_'+L],[.49,L+'solve.'+L],[.51,L+'giggle.'+L],
     [.53,L+'*giggle*'+L],[.55,L+'>:D'+L],[.57,'📡 إشارة من Copper-9'],[.59,L+'⚠ overheating'+L]];
   for(const [v] of want){const [c,q]=await fwCtx({rnd:v});await tabLog(q);const a=await tabSeen(q,40000);await c.close();r[v]=[tabWhole(a).slice(0,4),a];}
   const bad=want.filter(([v,x,y])=>{const [w,a]=r[v];return w.slice(0,3).join('|')!==[N,'\\u200f🌑🌒🌓🌔🌝',N].join('|')||w[3]!==x||y&&!a.includes(y)||a.some(z=>z.includes('__'));});
   return bad.length===0||bad.map(([v])=>[v,r[v][0]]);});
 await t('tab: on a device in Arabic >:) is written for right to left too, and >:D stays left to right (3.7.3)',async()=>{const r={},R='\\u200f',L='\\u200e';
   for(const v of [.43,.55]){const [c,q]=await fwCtx({rnd:v,ctx:{locale:'ar-SA'}});await tabLog(q);const a=await tabSeen(q,40000);await c.close();r[v]=tabWhole(a).filter(x=>!x.endsWith('_\\u200f')).slice(0,4);}
   return r[.43][3]===R+'(:<'+R&&r[.55][3]===L+'>:D'+L||r;});
"""
edit('tests/flows.js',[
 ("     &&km.length===6&&km.every((x,i)=>!i||Math.abs(x-km[i-1]-30)<=1)&&km[0]>300&&km[0]<1200&&!r.gold[1].length||r;});\n",
  "     &&km.length===6&&km.every((x,i)=>!i||Math.abs(x-km[i-1]-30)<=1)&&km[0]>300&&km[0]<1200&&!r.gold[1].length||r;});\n "+F),
])
E="""// 3.7.3: the Murder Drones signals, in English
await t('tab: the Murder Drones signals in English (3.7.3)',async()=>{const r=[];for(const v of [.43,.45,.57]){const c=await b.newContext({viewport:{width:390,height:844},timezoneId:'Asia/Riyadh'});const q=await c.newPage();
  await q.route(/fonts\\.(googleapis|gstatic)\\.com/,r=>r.abort());await q.addInitScript(v=>{Math.random=()=>v;},v);await q.clock.install({time:new Date('2026-12-07T12:00:00+03:00')});await q.goto(base);await q.waitForTimeout(300);
  await q.evaluate(()=>{window.__tab=[];new MutationObserver(m=>m.forEach(r=>r.addedNodes.forEach(n=>__tab.push(n.data)))).observe(document.querySelector('title'),{childList:true});});
  await q.clock.runFor(40000);await q.waitForTimeout(60);r.push(await q.evaluate(()=>__tab));await c.close();}
  const L='\\u200e';return r[0].includes(L+'>:)'+L)&&r[1].includes(L+'callback complete_'+L)&&!r[1].some(x=>x.includes('__'))&&r[2].includes(L+'📡 a signal from Copper-9'+L)
    &&!r.flat().some(x=>/[؀-ۿ\\u200f]/.test(x))||r.map(a=>a.slice(20,32));});
"""
edit('tests/en.js',[
 ("// 1.15: a topic line and the long-absence line in English;",E+"// 1.15: a topic line and the long-absence line in English;"),
])
R="""- **3.7.3 «إشارات في التبويب» (بطلب خالد: «خذهم كلهم بدون تعديل و حطها في التبويب حقنا عشان تصير إشارات الى آليات القتل و حط كم وحده من عندك»، `patch176.py`):**
  - `TAB_SOL`: سبعة من عناوين تبويب absolutesolver.com كما صوّرها خالد من قائمة تبويبات الآيفون (`>:)` و`callback complete_` و`admin override_` و`solve.` و`giggle.` و`*giggle*` و`>:D`)، بنصها. «Absolute Solv_» صوّرها بالغلط فلم تدخل. واثنتان من عندنا: «📡 إشارة من Copper-9» (كوكب السلسلة) و«⚠ overheating» (الدرونات القاتلة تسخن إن لم تشرب زيت الدرونات العاملة).
  - احتمال كل واحدة 2% في الدورة بعد الأولى (`r` من .42 إلى .6، فوق كل ما قبلها)، أي نحو 18% لها مجتمعة. ولا شيء منها في «اسأل أفق»: إشارات للسلسلة، لا معلومات للموسوعة.
  - «_» في آخر العنوان مؤشرهم، فيُحذف قبل الكتابة ويكتبه مؤشرنا، فيظهر العنوان كاملًا بنصه ولا يظهر «__». `>:)` بلا حروف فيمر بطريق `tabRtl` مثل باقي الوجوه، و`>:D` فيه حرف قوي فيبقى بعلامة من اليسار. في صور خالد ظهر `>:)` و`>:D` من موقعهم صحيحين على آيفونه بالعربي.
  - `flows.js`: اختباران (التسع بنصها، و`>:)`/`>:D` على جهاز بالعربي). `en.js`: ثلاث بالإنجليزية.
"""
edit('README.md',[("\n## رسومات بيانية داخل المعلومات (1.11)\n","\n"+R+"\n## رسومات بيانية داخل المعلومات (1.11)\n")])
print('patch176 ok')
