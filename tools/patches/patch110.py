# 2.0 «إشارة أفق» (خالد، 8 ديسمبر 2026: «ودي اسوي تحديث … 2.0 … للكل بشكل عام»، ثم «1 مررره حلوه»،
# والانطلاق «أول لحظة في 2027»، والرسالة «ج»):
#  - رسالة رمزية من أفق إلى الكون تنطلق بسرعة الضوء في أول لحظة من 2027 بتوقيت السعودية (31 ديسمبر 2026، 21:00 بالتوقيت العالمي).
#    الموقع لا يرسل شيئًا، والصفحة تقول ذلك صراحة؛ لكن المسافات والمواعيد حقيقية.
#  - صفحة #signal: عدّ تنازلي قبل الانطلاق، ثم عدّاد حي بالكيلومترات، وأين الإشارة الآن (بين محطتين)، ونص الرسالة،
#    ومحطات الرحلة من القمر إلى أندروميدا بمواعيدها بتوقيت السعودية، وكيف حسبناها بمصادرها.
#  - بطاقة حية في الرئيسية بعد أول قسم، وأفق يخبر بالانطلاق وبالمحطات الكبيرة (مرة لكل محطة، في الأيام السبعة بعدها).
#  - المواعيد: حين يلتقي سطح كرة الإشارة (مركزها موقع الأرض لحظة الانطلاق) بالجرم، مع حركته أثناء الرحلة.
#    القمر والكواكب والمسابير من نظام هورايزنز (مختبر الدفع النفاث، ناسا)، والنجوم من اختلاف المنظر في سيمباد
#    مع حركة كل نجم نحونا منذ القياس وفي أثناء الرحلة. التفاصيل في tools/research/notes/signal_2027.md
#  - النسخة الإنجليزية: لا صفحة ولا بطاقة ولا فقاعات (عربية أولًا، والإنجليزية لاحقًا إن أراد خالد).
#  - مصادر الإشارة في SGSRC، ويقرؤها فحص الروابط الأسبوعي (tools/linkcheck.py) مثل HSRC.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# ---------- CSS ----------
rep('/* home: this day in space history */\n',
r'''/* إشارة أفق (2.0): بطاقة في الرئيسية، وصفحة #signal بلوحة حية ونص الرسالة ومحطات الرحلة */
.sg-sec{padding-bottom:0}
.sg-card,.sg-live,.sg-msg{color:var(--sky-fg);border:1px solid var(--sky-line);border-radius:18px;background:radial-gradient(80% 120% at 100% 0%,rgba(255,215,150,.16),transparent 60%),radial-gradient(80% 120% at 0% 100%,rgba(140,80,255,.42),transparent 62%),var(--sky-2)}
.sg-card{display:flex;align-items:center;gap:18px;padding:18px 22px;text-decoration:none}
.sg-card:hover,.sg-card:focus-visible{border-color:var(--sky-accent)}
.sg-card .kick,.sg-live .kick,.sg-msg .kick{color:#ffd796;font-size:.85rem}
.sg-tx{flex:1;min-width:0;display:flex;flex-direction:column}
.sg-card h3{font-family:var(--f-display);font-weight:700;font-size:1.22rem;line-height:1.6;color:var(--sky-fg);margin-top:2px;font-variant-numeric:tabular-nums}
.sg-card p{color:var(--sky-muted);font-size:.93rem;line-height:1.8;margin-top:2px}
.sg-go{display:inline-block;margin-top:8px;font-weight:700;color:#ffd796}
.sg-wave{position:relative;flex:none;display:block;width:66px;height:66px}
.sg-wave i{position:absolute;inset:0;border-radius:50%;border:1.5px solid rgba(255,215,150,.75);transform:scale(.6);opacity:.3;animation:sgw 3.6s cubic-bezier(.2,.6,.4,1) infinite}
.sg-wave i:nth-child(2){animation-delay:1.2s;transform:scale(.8);opacity:.2}
.sg-wave i:nth-child(3){animation-delay:2.4s;transform:scale(1);opacity:.12}
.sg-wave b{position:absolute;top:50%;left:50%;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#b9e2ff,#3b7fe0 58%,#163a80);box-shadow:0 0 12px rgba(150,200,255,.55)}
.sg-wait .sg-wave i{animation:none}
@keyframes sgw{0%{transform:scale(.18);opacity:.95}100%{transform:scale(1);opacity:0}}
.sg-live{padding:24px 20px 22px;text-align:center}
.sg-live .sg-wave{width:112px;height:112px;margin:0 auto 12px}
.sg-live .sg-wave b{width:18px;height:18px;margin:-9px 0 0 -9px}
.sg-cd{display:flex;justify-content:center;gap:8px;margin:10px 0 2px}
.sg-cd div{min-width:64px;padding:8px 4px 6px;border-radius:12px;background:rgba(255,255,255,.07);border:1px solid var(--sky-line)}
.sg-cd b{display:block;font-family:var(--f-display);font-size:1.7rem;line-height:1.25;color:#fff;font-variant-numeric:tabular-nums}
.sg-cd span{font-size:.76rem;color:var(--sky-muted)}
.sg-sub,.sg-age{color:var(--sky-muted);font-size:.92rem;line-height:1.8;margin-top:6px}
.sg-km{margin-top:4px;line-height:1.3}
.sg-km b{font-family:var(--f-display);font-weight:700;font-size:clamp(1.45rem,7vw,2.3rem);color:#fff;font-variant-numeric:tabular-nums;direction:ltr;unicode-bidi:isolate;overflow-wrap:anywhere}
.sg-km small{font-size:1rem;color:var(--sky-muted);margin-inline-start:6px}
.sg-bt{margin-top:16px;text-align:start}
.sg-bl{display:flex;justify-content:space-between;gap:10px;font-size:.84rem;color:var(--sky-muted)}
.sg-bt .bar{max-width:none;height:8px;border-radius:99px;background:rgba(255,255,255,.12);overflow:hidden;margin:6px 0}
.sg-bt .bar i{display:block;height:100%;width:0;border-radius:99px;background:linear-gradient(270deg,#c3a6ff,#ffd796)}
.sg-nx{font-size:.92rem;color:var(--sky-fg);font-weight:600}
.sg-now{min-height:1.8em;margin-top:8px;font-weight:700;color:#ffd796}
.sg-note{font-size:.92rem;color:var(--muted);line-height:1.9;margin:14px 2px 0;padding-inline-start:12px;border-inline-start:3px solid var(--line)}
.sg-msg{margin:22px 0 0;padding:22px 22px 20px}
.sg-msg blockquote{margin:8px 0 0}
.sg-msg blockquote p{font-family:var(--f-display);font-size:1.12rem;line-height:2;margin:0 0 6px}
.sg-msg figcaption{text-align:end;font-weight:700;color:#ffd796;margin-top:8px}
.sg-gr{font-size:.92rem;color:var(--muted);line-height:1.9;margin:12px 2px 0}
.sg-h{font-size:1.5rem;margin:36px 0 0}
.sg-gh{font-family:var(--f-display);font-size:1.12rem;margin:22px 0 0}
.sg-gs{color:var(--muted);font-size:.88rem;margin:2px 0 6px}
.sg-list{list-style:none;margin:0;padding:0;position:relative}
.sg-list::before{content:"";position:absolute;top:14px;bottom:14px;inset-inline-start:9px;width:2px;background:var(--line)}
.sg-m{position:relative;display:flex;gap:12px;padding:9px 0}
.sg-dot{position:relative;flex:none;width:20px;height:20px;margin-top:3px;border-radius:50%;border:2px solid var(--line);background:var(--bg)}
.sg-m.past .sg-dot{border-color:#d9a646;background:#ffd796}
.sg-m.next .sg-dot{border-color:var(--accent);background:var(--accent)}
.sg-m.next .sg-dot::after{content:"";position:absolute;inset:-6px;border-radius:50%;border:2px solid var(--accent);opacity:0;animation:wkp 2.4s ease-out infinite}
.sg-mt{flex:1;min-width:0}
.sg-mh{display:flex;align-items:baseline;justify-content:space-between;gap:2px 12px;flex-wrap:wrap}
.sg-mh b{font-size:1.04rem}
.sg-w{font-size:.86rem;color:var(--muted);font-variant-numeric:tabular-nums}
.sg-st{display:block;font-size:.84rem;font-weight:600;color:var(--accent);margin-top:1px}
.sg-m.past .sg-st{color:var(--muted)}
.sg-mt p{font-size:.92rem;color:var(--muted);line-height:1.85;margin:3px 0 0}
.sg-how{margin-top:26px;border:1px solid var(--line);border-radius:14px;background:var(--surface);padding:12px 16px}
.sg-how summary{cursor:pointer;font-weight:700}
.sg-how p{font-size:.93rem;color:var(--muted);line-height:1.9;margin:10px 0 0}
@media (max-width:480px){.sg-card{gap:14px;padding:16px}.sg-card .sg-wave{width:52px;height:52px}.sg-cd div{min-width:0;flex:1}.sg-cd b{font-size:1.45rem}.sg-msg{padding:18px 16px}.sg-msg blockquote p{font-size:1.05rem}}
/* home: this day in space history */
''')

# ---------- الرئيسية: مكان البطاقة بعد أول قسم ----------
rep('  </section>\n  <div id="start-sec"></div>\n',
    '  </section>\n  <div id="sg-home"></div>\n  <div id="start-sec"></div>\n')
rep('  startCard();\n  weekEvent();\n', '  startCard();\n  sgHome();\n  weekEvent();\n')

# ---------- المسار ----------
rep('  else if(h==="bye") renderBye();\n', '  else if(h==="bye") renderBye();\n  else if(h==="signal") renderSignal();\n')

# ---------- البيانات والصفحة والبطاقة ----------
SIG = r'''/* ================= إشارة أفق (2.0) =================
   رسالة رمزية من أفق إلى الكون تنطلق بسرعة الضوء في أول لحظة من 2027 بتوقيت السعودية (31 ديسمبر 2026، 21:00 بالتوقيت العالمي).
   الموقع لا يرسل شيئًا. SG: محطات الرحلة بترتيب الوصول. s: ثوانٍ من الانطلاق حتى يلتقي سطح كرة الإشارة (مركزها الأرض لحظة
   الانطلاق) بالجرم، مع حركته أثناء الرحلة: القمر والكواكب والمسابير من نظام هورايزنز (مختبر الدفع النفاث)، والنجوم من اختلاف
   المنظر في سيمباد مع حركة كل نجم نحونا منذ القياس وفي أثناء الرحلة. p: دقة الموعد: s بالثانية، t بالدقيقة، d باليوم،
   m بالشهر (نحو)، y بالسنة (نحو)، k بعيد جدًا (w نصه). src: مفاتيح SGSRC أو أرقام معلومات الموسوعة في SRC.
   b: جملة أفق حين يصلها ({t} للمدة منذ وصولها، و1 للجملة العامة). to: اسمه داخل الجمل إن اختلف.
   الحساب كاملًا في tools/research/notes/signal_2027.md */
const SG_T0=Date.UTC(2026,11,31,21),SG_Y=31557600,SG_C=299792.458,SG_OFF=3*36e5;
const SG_MO=["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"];
const SGSRC={"hz":["https://ssd.jpl.nasa.gov/horizons/","ناسا (هورايزنز)"],
 "ly":["https://spaceplace.nasa.gov/light-year/en/","ناسا (السنة الضوئية)"],
 "vy":["https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/","ناسا (فوييجر 1)"],
 "pa":["https://science.nasa.gov/missions/pioneer/pioneer-10-sends-last-signal/","ناسا (بايونير 10)"],
 "pb":["https://science.nasa.gov/mission/pioneer-11/","ناسا (بايونير 11)"],
 "pl":["https://science.nasa.gov/missions/pioneer/pioneer-11/10-things-about-pioneer-spacecraft/","ناسا (لوحا بايونير)"],
 "gr":["https://science.nasa.gov/mission/voyager/golden-record-contents/greetings/","ناسا (تحيات الأسطوانة الذهبية)"],
 "pr":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=Proxima+Centauri","سيمباد"],
 "ac":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=alf+Cen","سيمباد"],
 "ba":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=GJ+699","سيمباد"],
 "si":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=Sirius","سيمباد"],
 "pc":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=Procyon","سيمباد"],
 "al":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=Altair","سيمباد"],
 "ve":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=Vega","سيمباد"],
 "fo":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=Fomalhaut","سيمباد"],
 "tr":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=TRAPPIST-1","سيمباد"],
 "ad":["https://simbad.cfa.harvard.edu/simbad/sim-id?Ident=Aldebaran","سيمباد"]};
const SG=[
 {k:"go",n:"الانطلاق من الأرض",to:"الأرض",s:0,p:"s",x:"بسرعة الضوء: 299,792 كيلومترًا في كل ثانية.",src:["ly"],b:"انطلقت «إشارة أفق» قبل {t} 📡 تابع رحلتها من الرئيسية."},
 {k:"moon",n:"القمر",s:1.3039,p:"s",x:"على بعد 390,908 كم تلك الليلة.",src:["hz"]},
 {k:"jwst",n:"تلسكوب جيمس ويب",s:5.6148,p:"s",x:"على بعد 1.68 مليون كم تلك الليلة، أي أبعد من القمر بأكثر من أربع مرات.",src:["hz"]},
 {k:"venus",n:"الزهرة",s:325.6314,p:"s",x:"أقرب الكواكب إلينا تلك الليلة: 97.6 مليون كم.",src:["hz"]},
 {k:"mars",n:"المريخ",s:456.5335,p:"s",x:"تصله قبل الشمس! فهو تلك الليلة أقرب إلينا منها: 136.9 مليون كم.",src:["hz"]},
 {k:"sun",n:"الشمس",s:490.6936,p:"s",x:"على بعد 147.1 مليون كم. وضوء الشمس يقطع المسافة نفسها إلينا، فالشمس التي تراها هي الشمس قبل 8 دقائق.",src:["hz"],b:"وصلت «إشارة أفق» إلى الشمس قبل {t} ☀️ تابع رحلتها من الرئيسية."},
 {k:"mercury",n:"عطارد",s:718.8896,p:"s",x:"تصله بعد الشمس، لأنه تلك الليلة خلفها تقريبًا من جهتنا: 215.5 مليون كم.",src:["hz"]},
 {k:"jupiter",n:"المشتري",s:2299.5923,p:"s",x:"أكبر كواكب المجموعة الشمسية، على بعد 689.4 مليون كم.",src:["hz"]},
 {k:"saturn",n:"زحل",s:4684.3158,p:"s",x:"على بعد 1.40 مليار كم.",src:["hz"]},
 {k:"uranus",n:"أورانوس",s:9301.0323,p:"s",x:"على بعد 2.79 مليار كم.",src:["hz"]},
 {k:"neptune",n:"نبتون",s:14972.6332,p:"s",x:"أبعد كواكب المجموعة الشمسية: 4.49 مليار كم.",src:["hz"],b:"تجاوزت «إشارة أفق» نبتون، أبعد كواكب المجموعة الشمسية، قبل {t} 📡"},
 {k:"pluto",n:"بلوتو",s:18246.9419,p:"s",x:"الكوكب القزم، على بعد 5.47 مليار كم.",src:["hz"]},
 {k:"nh",n:"مسبار نيو هورايزنز",s:33635.4941,p:"s",x:"أول مركبة استكشفت بلوتو عن قرب، عام 2015. وهو تلك الليلة على بعد 10.08 مليار كم.",src:["hz","K148"]},
 {k:"p11",n:"مسبار بايونير 11",s:59628.2713,p:"s",x:"انقطع الاتصال به عام 1995، ويحمل لوحًا معدنيًا يعرّف من يجده بمن صنعه ومن أين جاء. على بعد 17.88 مليار كم.",src:["hz","pb","pl"]},
 {k:"p10",n:"مسبار بايونير 10",s:70677.4389,p:"s",x:"وصلت آخر إشارة منه عام 2003، ويحمل لوحًا مثل لوح أخيه. على بعد 21.19 مليار كم.",src:["hz","pa","pl"]},
 {k:"v2",n:"مسبار فوييجر 2",s:72678.8767,p:"s",x:"المركبة الوحيدة التي زارت نبتون، عام 1989. على بعد 21.79 مليار كم.",src:["hz","K109"]},
 {k:"v1",n:"مسبار فوييجر 1",s:86609.1566,p:"s",x:"أبعد ما صنعه الإنسان: 25.96 مليار كم. وقد بلغ في 18 نوفمبر 2026 بُعد يوم ضوئي عن الأرض، فتصله إشارتنا بعد يوم كامل وثلاث دقائق.",src:["hz","vy"],b:"وصلت «إشارة أفق» إلى فوييجر 1، أبعد ما صنعه الإنسان، قبل {t} 📡"},
 {k:"ly",n:"سنة ضوئية كاملة",to:"مسافة سنة ضوئية",s:31557600,p:"t",x:"نحو 9.46 تريليون كم. وأقرب نجم أبعد من ذلك بأكثر من أربع مرات.",src:["ly"],b:"قطعت «إشارة أفق» سنة ضوئية كاملة قبل {t} 📡"},
 {k:"proxima",n:"بروكسيما قنطورس",s:133975072,p:"d",x:"أقرب نجم إلى الشمس.",src:["K74","pr"],b:"وصلت «إشارة أفق» إلى بروكسيما قنطورس، أقرب نجم إلى الشمس، قبل {t} ✨"},
 {k:"acen",n:"رجل قنطورس",s:138628959,p:"m",x:"نجمان يدوران معًا، يُعرفان أيضًا بألفا قنطورس.",src:["ac"],b:1},
 {k:"barnard",n:"نجم برنارد",s:187978410,p:"d",x:"يقترب منا بنحو 110 كم في الثانية، فتصله إشارتنا أبكر بيومين مما لو كان ثابتًا في مكانه.",src:["ba"],b:"وصلت «إشارة أفق» إلى نجم برنارد قبل {t} ✨"},
 {k:"sirius",n:"الشعرى اليمانية",s:271399468,p:"m",x:"ألمع نجم في سماء الليل.",src:["K4","si"],b:1},
 {k:"procyon",n:"الشعرى الشامية",s:361683856,p:"m",x:"ألمع نجوم كوكبة الكلب الأصغر.",src:["pc"],b:1},
 {k:"altair",n:"النسر الطائر",s:527819860,p:"m",x:"ألمع نجوم كوكبة العقاب، وفيها أيضًا أضخم ثقب أسود نجمي معروف في مجرتنا.",src:["al","K239"],b:1},
 {k:"vega",n:"النسر الواقع",s:790262421,p:"m",x:"ألمع نجوم كوكبة القيثارة، ومن قربه تبدو شهب القيثاريات منطلقة كل أبريل.",src:["ve","K276"],b:1},
 {k:"fomalhaut",n:"فم الحوت",s:792947636,p:"m",x:"تصله بعد النسر الواقع بنحو شهر، وقد تصله قبله، لأن المسافتين متقاربتان ولقياسهما هامش خطأ.",src:["fo"],b:1},
 {k:"trappist",n:"ترابيست-1",s:1282901106,p:"m",x:"نجم قزم أحمر تدور حوله سبعة كواكب صخرية بحجم الأرض تقريبًا.",src:["K140","tr"],b:1},
 {k:"aldebaran",n:"الدبران",s:2103715278,p:"y",x:"ألمع نجوم كوكبة الثور، واسمه عربي معناه «التابع» لأنه يتبع الثريا.",src:["K199","ad"],b:1},
 {k:"gc",n:"مركز مجرتنا",s:26000*SG_Y,p:"k",w:"نحو 26 ألف سنة",x:"قلب درب التبانة، وفيه الثقب الأسود الهائل القوس A*.",src:["ly","K236"]},
 {k:"m31",n:"مجرة أندروميدا",s:2.5e6*SG_Y,p:"k",w:"نحو 2.5 مليون سنة",x:"وتسمى «المرأة المسلسلة»، وهي أقرب مجرة كبيرة إلى مجرتنا.",src:["K224"]}];
const SG_MSG=["مرحبًا من أفق! إن كنت تقرأ هذا، فأنت أبعد قارئ عندنا.","نحن موسوعة صغيرة على كوكب اسمه الأرض، وردّك سيصلنا بعد سنين، فلا تستعجل.","وإن نقلت عنّا شيئًا… فلا تنسَ أن تذكر المصدر 😉"];
/* كلام أفق عن الإشارة (عربي فقط، خارج FW_T) */
const SG_FW={eve:"الليلة، في أول لحظة من 2027، تنطلق «إشارة أفق» برسالتنا إلى الكون 📡 تجدها في الرئيسية.",
 any:"وصلت «إشارة أفق» إلى {x} تقريبًا ✨ تابع رحلتها من الرئيسية."};
const sgTo=m=>m.to||m.n;
const SG_U=[[SG_Y,["سنة","سنتين","سنوات","سنة"]],[SG_Y/12,["شهر","شهرين","أشهر","شهرًا"]],[86400,["يوم","يومين","أيام","يومًا"]],[3600,["ساعة","ساعتين","ساعات","ساعة"]],[60,["دقيقة","دقيقتين","دقائق","دقيقة"]],[1,["ثانية","ثانيتين","ثوانٍ","ثانية"]]];
/* مدة أقل من 28 يومًا بأكبر وحدة، ومعها التالية إن لم تكن صفرًا: «8 دقائق و10 ثوانٍ»، «23 يومًا وساعة».
   one: وحدة واحدة. top: أكبر وحدة (3 للساعات) */
function sgDur(sec,one,top){if(sec<10&&sec%1>=.05)return (Math.floor(sec*10)/10).toLocaleString("en-US")+" ثانية";
  const r=Math.floor(sec+1e-6);let i=Math.max(top||0,2);while(i<5&&r<SG_U[i][0])i++;
  const a=Math.floor(r/SG_U[i][0]+1e-9),out=[arN(a,SG_U[i][1])];
  if(!one&&i<5){const b=Math.floor((r-a*SG_U[i][0])/SG_U[i+1][0]+1e-9);if(b>0)out.push(arN(b,SG_U[i+1][1]));}
  return out.join(" و");}
/* الفرق بالتقويم بين لحظتين بتوقيت السعودية: [سنوات، أشهر، أيام] */
function sgCal(a,b){const A=new Date(a+SG_OFF),B=new Date(b+SG_OFF),tod=d=>d.getTime()%864e5;
  let y=B.getUTCFullYear()-A.getUTCFullYear(),m=B.getUTCMonth()-A.getUTCMonth(),d=B.getUTCDate()-A.getUTCDate();
  if(tod(B)<tod(A))d--;
  if(d<0){m--;d+=new Date(Date.UTC(B.getUTCFullYear(),B.getUTCMonth(),0)).getUTCDate();}
  if(m<0){y--;m+=12;}
  return [y,m,d];}
/* المدة من لحظة a إلى لحظة b (بالملّي ثانية): تحت 28 يومًا بالأيام والساعات والدقائق والثواني، وفوقها بالتقويم:
   «سنة»، «4 سنوات وشهرين»، «11 شهرًا و29 يومًا» */
function sgSpan(a,b,one,top){const sec=(b-a)/1000;if(sec<28*86400)return sgDur(sec,one,top);
  const c=sgCal(a,b);let i=0;while(i<2&&!c[i])i++;
  const out=[arN(c[i],SG_U[i][1])];if(!one&&i<2&&c[i+1])out.push(arN(c[i+1],SG_U[i+1][1]));
  return out.join(" و");}
const sgApx=m=>m.p==="m"||m.p==="y";
const sgT=m=>SG_T0+m.s*1000;
/* المدة الباقية من الآن (a) حتى محطة: لما دقته شهر «نحو» بالأشهر وحدها تحت السنة، ولما دقته سنة السنوات وحدها */
function sgLeft(m,a){if(m.p==="k")return m.w;const b=sgT(m);if(b-a<1000)return "لحظات";
  if(m.p==="y")return "نحو "+sgSpan(a,b,1);
  if(m.p==="m"){const mo=Math.round((b-a)/1000/(SG_Y/12));return mo<1?"أيام قليلة":"نحو "+(mo<12?arN(mo,SG_U[1][1]):sgSpan(a,b));}
  return sgSpan(a,b);}
function sgClock(t,noSec){const d=new Date(t+SG_OFF);let h=d.getUTCHours();const pm=h>=12;h=h%12||12;
  return h+":"+String(d.getUTCMinutes()).padStart(2,"0")+(noSec?"":":"+String(d.getUTCSeconds()).padStart(2,"0"))+" "+(pm?"م":"ص");}
function sgDay(t,mo){const d=new Date(t+SG_OFF);return (mo?"":d.getUTCDate()+" ")+SG_MO[d.getUTCMonth()]+" "+d.getUTCFullYear();}
/* موعد الوصول بتوقيت السعودية، بالدقة المعروفة له */
function sgWhen(m){const t=SG_T0+m.s*1000,d=new Date(t+SG_OFF);
  if(m.p==="s")return (d.getUTCDate()!==1?d.getUTCDate()+" "+SG_MO[d.getUTCMonth()]+"، ":"")+sgClock(t);
  if(m.p==="t")return sgDay(t)+"، "+sgClock(t,1);
  if(m.p==="d")return sgDay(t);
  if(m.p==="m")return "نحو "+sgDay(t,1);
  if(m.p==="y")return "نحو "+d.getUTCFullYear();
  return "بعد "+m.w;}
/* حالة المحطة في اللحظة now: قبل الانطلاق كم بعده تصلها، وبعده وصلتها أو تصلها بعد كذا */
function sgState(m,now){const s=(now-SG_T0)/1000;
  if(s<0)return m.k==="go"?"في أول لحظة من 2027":m.p==="k"?"":"بعد "+(sgApx(m)?"نحو ":"")+sgSpan(SG_T0,sgT(m),m.p==="y",m.p==="s"?3:0)+" من الانطلاق";
  if(m.p==="k")return "";
  if(m.s<=s){if(m.k==="go")return "✓ انطلقت "+(s<60?"الآن":"قبل "+sgSpan(SG_T0,now,1));return sgApx(m)?"✓ وصلتها تقريبًا":"✓ وصلتها "+(s-m.s<60?"الآن":"قبل "+sgSpan(sgT(m),now,1));}
  return "تصلها بعد "+sgLeft(m,now);}
function sgSrc(keys){const a=keys.map(k=>/^K\d+$/.test(k)?SRC[k]:SGSRC[k]).filter(Boolean);
  return a.length?`<span class="sg-src">${a.length>1?"المصادر":"المصدر"}: ${a.map(([u,n])=>`<a class="src-link" href="${u}" target="_blank" rel="noopener noreferrer">${n}</a>`).join("، ")}</span>`:"";}
function sgIdx(s){let i=0;while(i<SG.length&&SG[i].s<=s)i++;return i;}
function renderSignal(){
  setNav("");
  const G=[["في الساعات الأولى","من الساعة 12:00 ص يوم الجمعة 1 يناير 2027، بتوقيت السعودية.",m=>m.p==="s"],
    ["في السنوات القادمة","ما قبله «نحو» موعده تقريبي، لأن لقياس مسافته هامش خطأ.",m=>"tdmy".includes(m.p)],
    ["بعيدًا جدًا","",m=>m.p==="k"]];
  const li=m=>`<li class="sg-m" data-k="${m.k}" data-i="${SG.indexOf(m)}"><span class="sg-dot" aria-hidden="true"></span><div class="sg-mt"><div class="sg-mh"><b>${m.n}</b><span class="sg-w">${sgWhen(m)}</span></div><small class="sg-st"></small><p>${m.x} ${sgSrc(m.src)}</p></div></li>`;
  view.innerHTML=`
  <section class="page-head"><div class="wrap"><h1>إشارة أفق</h1><p class="muted">رسالة رمزية من أفق إلى الكون، تنطلق بسرعة الضوء في أول لحظة من عام 2027 بتوقيت السعودية.</p></div></section>
  <section class="sec"><div class="wrap narrow">
    <div class="sg-live" id="sg-live"></div>
    <p class="sg-note">هذه رسالة رمزية: الموقع لا يرسل إشارة حقيقية إلى الفضاء. لكن المسافات والمواعيد حقيقية، محسوبة من موقع كل جرم لحظة الانطلاق، فهي المحطات التي كانت ستمر بها رسالة حقيقية لو أُرسلت تلك اللحظة.</p>
    <figure class="sg-msg"><span class="kick">نص الرسالة</span><blockquote>${SG_MSG.map(x=>`<p>${x.replace(" 😉","\u00a0😉")}</p>`).join("")}</blockquote><figcaption>من أفق الذكاء، ومن كل من زاره</figcaption></figure>
    <p class="sg-gr">ولسنا أول من كتب إلى النجوم بالعربية: على المسبارين فوييجر 1 و2، منذ إطلاقهما عام 1977، أسطوانة ذهبية فيها تحيات بـ55 لغة، منها تحية بالعربية معناها «تحياتنا للأصدقاء في النجوم، ونتمنى أن نلتقي بكم يومًا». ${sgSrc(["gr","K54"])}</p>
    <h2 class="sg-h">محطات الرحلة</h2>
    ${G.map(([h,sub,f])=>`<h3 class="sg-gh">${h}</h3>${sub?`<p class="sg-gs">${sub}</p>`:""}<ol class="sg-list">${SG.filter(f).map(li).join("")}</ol>`).join("")}
    <details class="sg-how"><summary>كيف حسبنا المواعيد؟</summary>
      <p>تنطلق الإشارة من الأرض فتكبر حولها كرةً سطحها يبتعد بسرعة الضوء، 299,792.458 كم في الثانية. وموعد وصولها إلى أي جرم هو لحظة يلتقي سطح هذه الكرة به، مع حساب حركته في أثناء رحلة الإشارة إليه.</p>
      <p>مواقع القمر والكواكب والمسابير لحظة الانطلاق من نظام «هورايزنز» في مختبر الدفع النفاث التابع لناسا. ومسافات النجوم من قياسات اختلاف المنظر التي جمعها مسبار «غايا» والقمر الصناعي «هيباركوس»، في قاعدة بيانات «سيمباد» لمركز البيانات الفلكية في ستراسبورغ، مع حساب حركة كل نجم نحونا أو بعيدًا عنا. والسنة هنا 365.25 يومًا، وهي السنة التي تُعرَّف بها السنة الضوئية.</p>
      <p>والمواعيد بتوقيت السعودية. ما عُرفت مسافته بدقة نذكر له اليوم، وما في قياس مسافته هامش أكبر نذكر له الشهر أو السنة تقريبًا. ${sgSrc(["hz","ly"])}</p>
    </details>
  </div></section>`;
  sgMode="";sgI=-1;sgSec=NaN;
  sgTick();toolTimer=setInterval(sgTick,matchMedia("(prefers-reduced-motion: reduce)").matches?1000:100);
}
/* اللوحة الحية: عشر مرات في الثانية للمسافة وشريط «بين محطتين» (ومرة في الثانية لمن يفضّل حركة أقل)، والباقي كل ثانية
   أو حين تصل الإشارة محطة. ومن يشاهد لحظة الانطلاق أو وصول محطة يُقال له ذلك (role=status) */
let sgMode="",sgI=-1,sgSec=NaN,sgSay=0;
function sgTick(){const box=$("#sg-live");if(!box){clearInterval(toolTimer);return;}
  const now=Date.now(),s=(now-SG_T0)/1000,mode=s<0?"wait":"on",sec=Math.floor(s),i=s<0?0:sgIdx(s),pv=SG[i-1],nx=SG[i];
  if(mode!==sgMode){sgI=sgMode==="wait"?0:-1;sgMode=mode;sgSec=NaN;box.className="sg-live"+(s<0?" sg-wait":"");
    box.innerHTML='<div class="sg-wave" aria-hidden="true"><i></i><i></i><i></i><b></b></div>'+(s<0
      ?'<span class="kick">تنطلق بعد</span><div class="sg-cd"><div><b id="sg-d"></b><span>يوم</span></div><div><b id="sg-h"></b><span>ساعة</span></div><div><b id="sg-mi"></b><span>دقيقة</span></div><div><b id="sg-se"></b><span>ثانية</span></div></div><p class="sg-sub">الساعة 12:00 ص يوم الجمعة 1 يناير 2027، بتوقيت السعودية</p>'
      :'<span class="kick">قطعت إشارتنا حتى الآن</span><div class="sg-km"><b id="sg-km"></b><small>كم</small></div><p class="sg-age" id="sg-age"></p><div class="sg-bt" id="sg-bt"><div class="sg-bl"><span id="sg-a"></span><span id="sg-b"></span></div><div class="bar"><i id="sg-bar"></i></div><p class="sg-nx" id="sg-nx"></p></div>')
      +'<p class="sg-now" id="sg-now" role="status" aria-live="polite"></p>';}
  if(s>=0){$("#sg-km").textContent=Math.floor(s*SG_C).toLocaleString("en-US");if(nx)$("#sg-bar").style.width=Math.min(100,(s-pv.s)/(nx.s-pv.s)*100)+"%";}
  const moved=i!==sgI;
  if(moved){if(s>=0&&sgI>=0&&i>sgI){const n=$("#sg-now");n.textContent=pv.k==="go"?"انطلقت الإشارة الآن! 📡":"وصلت الإشارة الآن إلى "+sgTo(pv)+" ✨";clearTimeout(sgSay);sgSay=setTimeout(()=>{n.textContent="";},8000);}
    sgI=i;if(s>=0){$("#sg-bt").hidden=!nx;$("#sg-a").innerHTML='<span class="sr-only">بين </span>'+sgTo(pv);$("#sg-b").innerHTML=nx?'<span class="sr-only">و</span>'+sgTo(nx):"";}}
  if(sec===sgSec&&!moved)return;sgSec=sec;
  const two=n=>String(n).padStart(2,"0");
  if(s<0){const r=Math.ceil(-s);$("#sg-d").textContent=Math.floor(r/86400);$("#sg-h").textContent=two(Math.floor(r%86400/3600));$("#sg-mi").textContent=two(Math.floor(r%3600/60));$("#sg-se").textContent=two(r%60);}
  else{$("#sg-age").textContent=(s<1?"انطلقت للتو":"انطلقت قبل "+sgSpan(SG_T0,SG_T0+sec*1000))+(s>=86400?"، أي "+(s/SG_Y).toFixed(s<SG_Y?4:2)+" سنة ضوئية":"");
    $("#sg-nx").textContent=nx?"تصل إلى "+sgTo(nx)+" بعد "+sgLeft(nx,now):"";}
  view.querySelectorAll(".sg-m").forEach(li=>{const j=+li.dataset.i,m=SG[j];
    li.classList.toggle("past",s>=0&&j<i);li.classList.toggle("next",j===i);li.querySelector(".sg-st").textContent=sgState(m,now);});
}
/* بطاقة الرئيسية: العدّ التنازلي قبل الانطلاق، ثم المسافة حية وأين الإشارة الآن (كل ثانية) */
function sgHome(){const ph=$("#sg-home");if(!ph)return;
  const sec=el("section","sec sg-sec"),a=el("a","sg-card");a.href="#signal";
  a.innerHTML='<span class="sg-wave" aria-hidden="true"><i></i><i></i><i></i><b></b></span><span class="sg-tx"><span class="kick">إشارة أفق 📡</span><h3></h3><p></p><span class="sg-go"></span></span>';
  const w=el("div","wrap");w.append(a);sec.append(w);ph.replaceWith(sec);
  const h=a.querySelector("h3"),p=a.querySelector("p"),g=a.querySelector(".sg-go");
  const paint=()=>{if(!a.isConnected){clearInterval(toolTimer);return;}const now=Date.now(),s=(now-SG_T0)/1000;a.classList.toggle("sg-wait",s<0);
    if(s<0){h.textContent="رسالتنا إلى الكون تنطلق بعد "+(s>-1?"لحظات":sgSpan(now,SG_T0));p.textContent="في أول لحظة من 2027 بتوقيت السعودية، بسرعة الضوء. اقرأها، وتعرّف على المحطات التي ستمر بها.";g.textContent="اعرف أكثر ←";return;}
    const i=sgIdx(s),pv=SG[i-1],nx=SG[i];
    h.textContent="قطعت إشارتنا "+Math.floor(s*SG_C).toLocaleString("en-US")+" كم";
    p.textContent=(pv.k==="go"?"انطلقت "+(s<1?"للتو":"قبل "+sgSpan(SG_T0,SG_T0+Math.floor(s)*1000)):"تجاوزت "+sgTo(pv))+(nx?"، وتصل إلى "+sgTo(nx)+" بعد "+sgLeft(nx,now)+".":".");
    g.textContent="تابع رحلتها ←";};
  paint();clearInterval(toolTimer);toolTimer=setInterval(paint,1000);
}
'''
rep('function renderChangelog(){\n', SIG + 'function renderChangelog(){\n')

# ---------- أفق يخبر بالإشارة ----------
rep('''addEventListener("hashchange",()=>setTimeout(()=>{fwNight();fwDay();},1200));''',
'''/* إشارة أفق (2.0): جملة في آخر 24 ساعة قبل الانطلاق، وجملة لكل محطة كبيرة (لها b في SG) في الأيام السبعة بعد وصولها،
   لأحدثها فقط، ومرة واحدة أبدًا. لا تقال في صفحتها ولا في الرئيسية (بطاقتها تعرضها، فتُحسب مقروءة)، ولا في النسخة الإنجليزية */
function fwSig(){if(document.documentElement.lang==="en"||!fwOn())return;const now=Date.now(),s=(now-SG_T0)/1000;let k,t;
  if(s<0){if(s<=-86400)return;k="sg-eve";t=SG_FW.eve;}
  else{let m=null;for(const x of SG)if(x.b&&x.s<=s)m=x;if(!m||s-m.s>7*86400)return;k="sg-"+m.k;
    t=m.b===1?SG_FW.any.replace("{x}",m.n):m.b.replace("{t}",s-m.s<60?"لحظات":sgSpan(sgT(m),now,1));}
  if(fwSeen(k))return;
  if(!location.hash||location.hash==="#home"||location.hash==="#signal"){const v=store.get("ufuq-fw",{})||{};v.seen=Object.assign({},v.seen,{[k]:1});store.set("ufuq-fw",v);return;}
  fwSay(k,t,1);}
addEventListener("hashchange",()=>setTimeout(()=>{fwSig();fwNight();fwDay();},1200));''')
rep('  if(fwGone)return;\n  fwNight();fwDay();},2500);', '  if(fwGone)return;\n  fwSig();fwNight();fwDay();},2500);')

# ---------- سجل التحديثات والإصدار ----------
rep(' {v:"1.16",date:"2026-12-08",title:"رسالة وداع",',
''' {v:"2.0",date:"2026-12-08",title:"إشارة أفق",items:[
  "«إشارة أفق»: رسالة رمزية من أفق إلى الكون، تنطلق بسرعة الضوء في أول لحظة من عام 2027 بتوقيت السعودية. وفي صفحتها عدّ تنازلي، ثم عدّاد حي يريك كم قطعت وأين وصلت.",
  "ومعها محطات رحلتها بمواعيدها: من القمر بعد نحو ثانية وثلث، إلى الشمس بعد 8 دقائق، إلى فوييجر 1 أبعد ما صنعه الإنسان بعد يوم كامل، ثم أقرب النجوم ومجرة أندروميدا.",
  "الإشارة رمزية، فالموقع لا يرسل شيئًا إلى الفضاء. أما المسافات والمواعيد فحقيقية، محسوبة من مواقع الأجرام لحظة الانطلاق بنظام «هورايزنز» من ناسا، ومن مسافات النجوم المقيسة.",
  "تجد بطاقتها في الرئيسية، وأفق يخبرك حين تنطلق، وحين تبلغ محطة كبيرة."]},
 {v:"1.16",date:"2026-12-08",title:"رسالة وداع",''')
rep('<small class="ver">الإصدار 1.16.2 · آخر تحديث 8 ديسمبر 2026</small>',
    '<small class="ver">الإصدار 2.0 · آخر تحديث 8 ديسمبر 2026</small>')

open(P,'w',encoding='utf-8').write(s)
print('ok')
