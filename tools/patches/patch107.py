# 1.16 «رسالة وداع» (خالد، 8 ديسمبر 2026: «سو صفحه فتره تكون بس تكون رساله وداع طويله»، ثم «ضيف ذي و بعدين أبنيها»):
#  - صفحة #bye فيها رسالة خالد إلى أصدقائه ومتابعيه في سبستاك، بكلامه هو (من المحادثة) ولمسات Claude بطلبه («خط عليها من عندك»).
#    الأسماء كما كتبها خالد، وبطلبه لا تُذكر فيها أسماء بنات («خل ذي الفقرة بشكل عام»).
#  - بطاقة لها في آخر الرئيسية (مكان بطاقة «نشرة أفق» التي شيلت في 1.15.2)، بألوان سماء أفق مثل «اليوم في تاريخ الفضاء».
#  - «أفق يكلمك» يسكت في هذه الصفحة، وتختفي فقاعته إن كانت ظاهرة لحظة فتحها، فلا تظهر مزحة فوق رسالة وداع.
#  - الصفحة مؤقتة: تُشال حين يطلب خالد. وفي النسخة الإنجليزية لا صفحة ولا بطاقة (#bye يفتح الرئيسية كأي عنوان غير مترجم).
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# التنسيق
rep('/* home: this day in space history */\n',
'''/* رسالة وداع (1.16): بطاقة في آخر الرئيسية وصفحة #bye، بألوان سماء أفق مثل «اليوم في تاريخ الفضاء» */
.bye-card,.bye{color:var(--sky-fg);border:1px solid var(--sky-line);border-radius:18px;background:radial-gradient(80% 120% at 100% 0%,rgba(255,215,150,.16),transparent 60%),radial-gradient(80% 120% at 0% 100%,rgba(140,80,255,.42),transparent 62%),var(--sky-2)}
.bye-card{display:block;padding:22px 24px;text-decoration:none}
.bye-card:hover,.bye-card:focus-visible{border-color:var(--sky-accent)}
.bye-card .kick{color:#ffd796;font-size:.85rem}
.bye-card h3{font-family:var(--f-display);font-weight:700;font-size:1.3rem;line-height:1.6;color:var(--sky-fg);margin-top:2px}
.bye-card p{color:var(--sky-muted);font-size:.95rem;line-height:1.8;margin-top:4px}
.bye-go{display:inline-block;margin-top:10px;font-weight:700;color:#ffd796}
.bye{padding:26px 24px}
.bye p{font-size:1.06rem;line-height:2.05;margin:0 0 14px}
.bye b{color:#ffd796;font-weight:700}
.bye a{color:var(--sky-accent);text-underline-offset:3px}
.bye-ppl{border-inline-start:3px solid rgba(255,215,150,.5);padding-inline-start:16px;margin:0 0 18px}
.bye .bye-sky{font-family:var(--f-display);font-size:1.3rem;font-weight:700;text-align:center;margin:26px 0 6px}
.bye .bye-sign{text-align:end;font-family:var(--f-display);font-size:1.25rem;font-weight:700;color:#ffd796;margin:0}
.bye-back{text-align:center;margin-top:18px}
@media (max-width:480px){.bye{padding:20px 16px}.bye p{font-size:1.02rem}}
/* home: this day in space history */
''')

# البطاقة في آخر الرئيسية
rep('<section class="sec" style="padding-top:0"><div class="wrap"><div class="hist" id="hist"></div></div></section>`;',
    '<section class="sec" style="padding-top:0"><div class="wrap"><div class="hist" id="hist"></div></div></section>\n'
    '  <section class="sec" style="padding-top:0"><div class="wrap"><a class="bye-card" href="#bye"><span class="kick">رسالة من خالد 💜💛</span><h3>شكرًا لكم… رسالة وداع</h3><p>إلى أصدقائه ومتابعيه في سبستاك.</p><span class="bye-go">اقرأ الرسالة ←</span></a></div></section>`;')

# الصفحة
rep('function renderChangelog(){',
'''/* رسالة وداع (1.16، بطلب خالد): رسالته إلى أصدقائه ومتابعيه في سبستاك. صفحة مؤقتة تُشال حين يطلب، و«أفق يكلمك» يسكت فيها */
const BYE_P=[
 "ما كنت أبي أكتب هذي الرسالة. بصراحة كنت أتمنى إنها ما تنكتب أبد.",
 "عمري ما تخيلت إني بيجي يوم وأودعكم. كنت أشوف ناس يعتزلون وأقول في نفسي: وين يصير معي ذا الشي؟… وصار.",
 "حساباتي في سبستاك انقفلت، وراحت معها «خالد | MD» ونشرة أفق والشات، وكل الردود اللي كانت تخليني أفتح الجوال وأنا أبتسم.",
 "«خالد | MD» بالذات كانت أقرب شي على قلبي. ثلاثة أشهر كنت أكتب فيها اللي في بالي، وكنتم تقرونه وتردون كأنكم أصحابي من زمان.",
 "أربعة أشهر في سبستاك كلها… يمكن قصيرة بالحساب، بس بالقلب كانت عمر كامل، ومن أحلى أيام حياتي.",
 "وفيه ناس لازم أوقف عندهم:"];
const BYE_PPL=[
 "<b>مؤيد | رحال الفلك</b>… والله ما أدري وش أقول. أول شخص تفاعلت معه هناك. سوّى الشي اللي كنت أبيه بالضبط: مكان يتجمع فيه كل اللي يحبون الفلك. صارت معه مواقف كثير، وأقسم بالله إنه نعم الرجل. وعندي له كلام في قلبي ما تكفيه هالسطور.",
 "<b>بيبو (BEBO)</b>… والله إنه عظيم، وفنان، ودايم يحب المزح. وكل اللي في شات بيبو أدق لهم التحية، أساطير والله. عمر ما أحد منهم زعلني.",
 "وتحية من القلب <b>للعتيبي</b> و<b>أبو الندى</b>، ونعم الرجال.",
 "وفيه ناس هناك دمهم خفيف بشكل ما يتوصف، والله العظيم كل ما أدخل أضحك من قلبي.",
 "وفيه ناس وقفوا معي وساعدوني، ما بذكر أسماءهم، بس أكيد بيعرفون نفسهم. شكرًا لكم من كل قلبي."];
const BYE_END=[
 "أكثر شي بشتاق له أنتم. عمر ما أحد منكم سوّى لي شي يزعلني، وإذا أحد حس إني ممكن أزعل، اعتذر على طول. وين ألقى ناس كذا؟",
 "وأفق نفسه كبر بسببكم. أكثر من 200 واحد تابعونا في أسبوع، وأنا اللي كنت أحسب إن ما أحد بيقرأ غير أهلي 😅",
 "ما أقدر أرد عليكم ولا أكلمكم مثل قبل، وهذا أصعب شي. بس اعرفوا إني بظل أتابعكم من بعيد، وكل خبر حلو عنكم بيفرحني كأني معكم.",
 "والله شعور مؤلم إني أشوفكم وما أقدر أتفاعل معكم… مثل كوبر ورا رف الكتب في نهاية «إنترستلر».",
 "وبحاول ألاقي طريقة أرجع لكم فيها، وإن شاء الله يجي يوم ونلتقي هناك من جديد.",
 "وإلى ذاك اليوم، أفق باقي. الموقع هنا، وكل جديدنا بيكون في <a href=\\"#changelog\\">«سجل التحديثات»</a>. ووعد البث باقي: لما نوصل الألف زيارة، بنعلن عنه هنا.",
 "والله في قلبي كثير لكم، وما أعرف أوصفه لكم.",
 "ودي أشكر كل واحد فيكم واحد واحد، بس الكلام ما يكفي…",
 "بشتاق لكم والله، وكل ما أرفع راسي للسماء بتذكركم. شكرًا إنكم كنتم جزء من الحكاية."];
function renderBye(){
  setNav("");
  fwNext=null;fwBox.replaceChildren();fwBusy=0;
  const ps=a=>a.map(x=>`<p>${x}</p>`).join("");
  view.innerHTML=`
  <section class="page-head"><div class="wrap"><h1>شكرًا لكم… رسالة وداع</h1><p class="muted">من خالد، إلى أصدقائه ومتابعيه في سبستاك.</p></div></section>
  <section class="sec"><div class="wrap narrow"><article class="bye">${ps(BYE_P)}<div class="bye-ppl">${ps(BYE_PPL)}</div>${ps(BYE_END)}<p class="bye-sky">نشوفكم تحت نفس السماء 💜💛</p><p class="bye-sign">خالد</p></article>
  <p class="bye-back"><a class="btn btn-line" href="#home">إلى الرئيسية</a></p></div></section>`;
}
function renderChangelog(){''')

# العنوان
rep('  else if(h==="changelog") renderChangelog();\n','  else if(h==="changelog") renderChangelog();\n  else if(h==="bye") renderBye();\n')

# «أفق يكلمك» يسكت في صفحة الوداع
rep('if(!fwOn()||setGet().red||fwS.k[key]','if(!fwOn()||setGet().red||location.hash==="#bye"||fwS.k[key]')

# سجل التحديثات والإصدار
rep(' {v:"1.15",date:"2026-12-07",title:"أفق يتذكرك",',
    ' {v:"1.16",date:"2026-12-08",title:"رسالة وداع",items:[\n'
    '  "صفحة «رسالة وداع»: رسالة من خالد إلى أصدقائه ومتابعيه في سبستاك، تفتحها من بطاقة في آخر الرئيسية. وهي صفحة مؤقتة."]},\n'
    ' {v:"1.15",date:"2026-12-07",title:"أفق يتذكرك",')
rep('<small class="ver">الإصدار 1.15.2 · آخر تحديث 8 ديسمبر 2026</small>','<small class="ver">الإصدار 1.16 · آخر تحديث 8 ديسمبر 2026</small>')
assert 'مَوَدَّة' not in s and 'دِيمْ' not in s
open(P,'w',encoding='utf-8').write(s)
print('patch107 ok')
