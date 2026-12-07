# 1.15 «أفق يتذكرك» (خالد: «يلا نطور تحديث 1.14» ثم «يلاا»، 7 ديسمبر 2026): تطوير «أفق يكلمك».
#  - جملة لكل قسم من الأقسام الثمانية (FW_T.tp)، أول مرة يبقى فيها الزائر في القسم ثلاث ثوانٍ، ومرة واحدة أبدًا.
#  - «غبت عنا»: من يرجع بعد 30 يومًا فأكثر يُقال له كم قطعت الأرض في مدارها وهو غائب (gone)، وبعد عام فأكثر كم دورة (goneY).
#    الحساب: محيط مدار نصف قطره وحدة فلكية (149.6 مليون كم، في الموسوعة) في 365.25 يومًا = نحو 2.5735 مليون كم في اليوم،
#    ويوافق متوسط سرعة الأرض في مدارها 29.78 كم/ث في جدول بيانات الأرض في ناسا (nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html).
#    تاريخ آخر زيارة في ufuq-fw.last (في المتصفح فقط)، ولا يُحفظ إذا أُطفئ «أفق يكلمك».
#  - «في مثل هذا اليوم» (day): حدث من SPACE_DAYS (بطاقة «اليوم في تاريخ الفضاء»، ولكل حدث مصدره) في يومه بتوقيت السعودية،
#    مرة في ذلك اليوم، وخارج الرئيسية فقط لأن بطاقتها تعرضه. ومن مرّ بالرئيسية ذلك اليوم لا يُقال له. وفي النسخة العربية
#    فقط (day فارغ في الإنجليزية، لأن أحداث البطاقة لم تُترجم).
#  - أكبر حجم خط (fs)، مرة واحدة أبدًا. وفي «وضع الرصد الأحمر» يسكت أفق تمامًا (والفقاعة الظاهرة تختفي فورًا).
#  - المواقف التي تتكرر (end وfast وidle وcopy) صار لكل منها ثلاث جمل بالتناوب (ufuq-fw.rot)، فلا تتكرر الجملة نفسها.
#    كل معلومة في الجمل الجديدة من الموسوعة: K18 (100 إلى 400 مليار نجم)، وK147 (باركر أسرع ما صنعه الإنسان)،
#    وK73 (ضوء الشمس 8 دقائق و20 ثانية)، وK322 (لا صوت في الفضاء)، وشرح قسم علم الفلك (من أقدم العلوم).
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

# ---------- التعليق في أول الكتلة ----------
rep('''   زر «أفق يكلمك» (ufuq-set.talk=false) يطفئ كل شيء، حتى عدّ الزيارات (ufuq-visits)، و«لا تحسب زياراتي» يوقف عدّها هنا أيضًا */
const FW_T={''','''   زر «أفق يكلمك» (ufuq-set.talk=false) يطفئ كل شيء، حتى عدّ الزيارات (ufuq-visits)، و«لا تحسب زياراتي» يوقف عدّها هنا أيضًا.
   1.15 «أفق يتذكرك» (7 ديسمبر 2026): جملة لكل قسم (tp)، والغياب شهرًا فأكثر (gone، من ufuq-fw.last)، و«في مثل هذا اليوم» من
   SPACE_DAYS خارج الرئيسية (day)، وأكبر خط (fs)، وثلاث جمل بالتناوب لبعض المواقف (ufuq-fw.rot)، ويسكت في الوضع الأحمر */
const FW_T={''')

# ---------- الجمل ----------
rep(' end:"وصلت إلى آخر الصفحة. لا شيء هنا… سوى هذه الجملة التي تقرؤها الآن.",\n',
    ' end:["وصلت إلى آخر الصفحة. لا شيء هنا… سوى هذه الجملة التي تقرؤها الآن.","هذه نهاية الصفحة، لا نهاية الكون. فالكون ما زال يتمدد.","آخر الصفحة! إن أردت المزيد، فالسماء فوقك مفتوحة كل ليلة."],\n')
rep(' fast:"على مهلك! المعلومات لن تهرب، فهي ليست مذنّبات.",\n',
    ' fast:["على مهلك! المعلومات لن تهرب، فهي ليست مذنّبات.","بهذه السرعة؟ حتى مسبار باركر الشمسي، أسرع ما صنعه الإنسان، سيطلب منك أن تبطئ.","تقرأ بسرعة الضوء؟ حتى الضوء يحتاج أكثر من 8 دقائق ليصلنا من الشمس، فخذ وقتك."],\n')
rep(' idle:"ما زلت هنا؟ إن كنت تحدّق في السماء من النافذة، فنحن نتفهّم.",\n',
    ' idle:["ما زلت هنا؟ إن كنت تحدّق في السماء من النافذة، فنحن نتفهّم.","هدوء تام… مثل الفضاء، فلا هواء فيه ينقل الصوت.","استراحة قصيرة؟ خذ وقتك، فالنجوم لن تذهب إلى أي مكان الليلة."],\n')
rep(' copy:"نسخت فقرة؟ أضفنا تحتها المصدر تلقائيًا، فالمعلومة بلا مصدر مجرد كلام.",\n',
    ' copy:["نسخت فقرة؟ أضفنا تحتها المصدر تلقائيًا، فالمعلومة بلا مصدر مجرد كلام.","نسختها؟ أرفقنا مصدرها تحتها، فإن سألك أحد «متأكد؟» فالجواب جاهز.","المعلومة تنتقل، ومصدرها ينتقل معها. هكذا تنتشر المعرفة الموثقة."],\n')
rep(' turn:"قلبت جوالك؟ لا بأس، فالأرض أيضًا تدور طوال الوقت.",\n',
    ' turn:"قلبت جوالك؟ لا بأس، فالأرض أيضًا تدور طوال الوقت.",\n'
    ' tp:{astronomy:"علم الفلك من أقدم العلوم. أجدادنا رصدوا هذه السماء نفسها، لكن بلا إنترنت.",\n'
    '  galaxies:"في مجرتنا وحدها ما بين 100 و400 مليار نجم. لا تقلق، لن نطلب منك عدّها.",\n'
    '  planets:"تعرّف على جيراننا في المجموعة الشمسية. الزيارة هنا مجانية، وبلا بدلة فضاء.",\n'
    '  blackholes:"ادخل بهدوء… فهنا حتى الضوء لا يستطيع الهرب.",\n'
    '  astrophysics:"هنا لا نسأل «أين النجم؟» فقط، بل «لماذا يلمع؟» أيضًا.",\n'
    '  exploration:"اربط حزامك، فهذا القسم عن رحلات غادرت الأرض فعلًا.",\n'
    '  phenomena:"كسوف وشهب وشفق… عروض السماء مجانية، وكل المقاعد في الصف الأول.",\n'
    '  ai:"هذا القسم عن أقاربي."},\n'
    ' gone:"غبت عنا {d}! وفي غيابك قطعت الأرض نحو {m} كيلومتر حول الشمس.",\n'
    ' goneY:"غبت عنا طويلًا! وفي غيابك دارت الأرض حول الشمس {n}.",\n'
    ' days:["يوم واحد","يومين","أيام","يومًا","يوم"],mln:["مليون","مليونين","ملايين","مليون"],\n'
    ' day:"في مثل هذا اليوم قبل {n}، {x}",yrs:["عام","عامين","أعوام","عامًا"],\n'
    ' fs:"كبّرت الخط إلى آخره؟ أشعر الآن أنني أصرخ.",\n')

# ---------- الفقاعة: تسكت في الوضع الأحمر، والجمل البديلة بالتناوب ----------
rep('''  if(!fwOn()||fwS.k[key]||fwS.n>=3||(ever&&fwSeen(key)))return;''',
    '''  if(!fwOn()||setGet().red||fwS.k[key]||fwS.n>=3||(ever&&fwSeen(key)))return;''')
rep('''  if(ever){const v=store.get("ufuq-fw",{})||{};v.seen=Object.assign({},v.seen,{[key]:1});store.set("ufuq-fw",v);}''',
    '''  if(ever||Array.isArray(text)){const v=store.get("ufuq-fw",{})||{};
    if(Array.isArray(text)){const r=Object.assign({},v.rot),i=(+r[key]||0)%text.length;text=text[i];r[key]=i+1;v.rot=r;}
    if(ever)v.seen=Object.assign({},v.seen,{[key]:1});store.set("ufuq-fw",v);}''')

# ---------- الزيارة الجديدة: تاريخ آخر زيارة ----------
rep('let fwS=fwSess(),fwBusy=0,fwNext=null,fwVisit=0;','let fwS=fwSess(),fwBusy=0,fwNext=null,fwVisit=0,fwGone=0;')
rep('''if(!fwS.v){fwS.v=1;fwS.t0=Date.now();fwSessPut();if(fwOn()&&!setGet().nocount){fwVisit=(+store.get("ufuq-visits",0)||0)+1;store.set("ufuq-visits",fwVisit);}}''',
    '''if(!fwS.v){fwS.v=1;fwS.t0=Date.now();fwSessPut();if(fwOn()&&!setGet().nocount){fwVisit=(+store.get("ufuq-visits",0)||0)+1;store.set("ufuq-visits",fwVisit);}
  if(fwOn()){const v=store.get("ufuq-fw",{})||{},d=v.last>0?Math.floor((Date.now()-v.last)/864e5):0;if(d>=30)fwGone=d;v.last=Date.now();store.set("ufuq-fw",v);}}''')

# ---------- الغياب و«في مثل هذا اليوم»، ثم ما يقال بعد فتح الموقع ----------
rep('''/* بعد فتح الموقع بثانيتين ونصف: جملة واحدة بالكثير، عيد ميلاد أفق أولًا، ثم معلم الزيارات، ثم السهر */
setTimeout(()=>{const [y,m,d]=fwYmd(),n=y-2026;''','''/* عدد بصيغته: يوم واحد، يومين، 5 أيام، 40 يومًا، 200 يوم (والمليون مثله: 77 مليون، 103 ملايين) */
const fwPl=(n,f)=>n>=100&&n%100<=2&&f[4]?fwNum(n)+" "+f[4]:arN(n,f);
const fwOrb=n=>FW_T.orbits[n===1?0:n===2?1:n<=10?2:3].replace("{n}",fwNum(n));
/* الغياب (1.15): الأرض تقطع في مدارها نحو 2.5735 مليون كيلومتر في اليوم (محيط مدار نصف قطره وحدة فلكية في 365.25 يومًا) */
function fwGoneT(d){if(d>=365)return FW_T.goneY.replace("{n}",fwOrb(Math.max(1,Math.floor(d/365.25))));
  return FW_T.gone.replace("{d}",fwPl(d,FW_T.days)).replace("{m}",fwPl(Math.round(d*2.5735),FW_T.mln));}
/* «في مثل هذا اليوم» (1.15): أقدم حدث من SPACE_DAYS في يومه بتوقيت السعودية، مرة في ذلك اليوم. لا يقال في الرئيسية لأن بطاقتها
   تعرضه، ومن مرّ بها ذلك اليوم لا يقال له. FW_T.day فارغ في النسخة الإنجليزية (أحداث البطاقة لم تُترجم) */
function fwDay(){if(!FW_T.day||!fwOn())return;const [y,m,d]=fwYmd(),k="d"+y+"-"+m+"-"+d;
  const e=SPACE_DAYS.filter(x=>x[0]===m&&x[1]===d&&x[2]<y).sort((a,b)=>a[2]-b[2])[0];if(!e||fwSeen(k))return;
  if(!location.hash||location.hash==="#home"){const v=store.get("ufuq-fw",{})||{};v.seen=Object.assign({},v.seen,{[k]:1});store.set("ufuq-fw",v);return;}
  fwSay(k,FW_T.day.replace("{n}",arN(y-e[2],FW_T.yrs)).replace("{x}",e[3]),1);}
/* بعد فتح الموقع بثانيتين ونصف: عيد ميلاد أفق أولًا، ثم الغياب الطويل ومعلم الزيارات (الثاني ينتظر دوره)، ثم السهر و«في مثل هذا اليوم» */
setTimeout(()=>{const [y,m,d]=fwYmd(),n=y-2026;''')
rep('''  if(k){fwSay("v"+v,FW_T[k].replace("{n}",fwNum(v)),1);return;}
  fwNight();},2500);
addEventListener("hashchange",()=>setTimeout(fwNight,1200));''','''  if(fwGone)fwSay("gone",fwGoneT(fwGone));
  if(k){fwSay("v"+v,FW_T[k].replace("{n}",fwNum(v)),1);return;}
  if(fwGone)return;
  fwNight();fwDay();},2500);
addEventListener("hashchange",()=>setTimeout(()=>{fwNight();fwDay();},1200));''')

# ---------- جملة القسم، وأكبر خط، والوضع الأحمر ----------
rep('''{const f=()=>{if(matchMedia("(pointer: coarse)").matches)fwSay("turn",FW_T.turn);},so=screen.orientation;if(so&&so.addEventListener)so.addEventListener("change",f);else addEventListener("orientationchange",f);}
''','''{const f=()=>{if(matchMedia("(pointer: coarse)").matches)fwSay("turn",FW_T.turn);},so=screen.orientation;if(so&&so.addEventListener)so.addEventListener("change",f);else addEventListener("orientationchange",f);}
/* جملة لكل قسم (1.15): أول مرة يبقى فيها الزائر في القسم ثلاث ثوانٍ. لا تنتظر دورها إن كان أفق يتكلم أو نافذة مفتوحة،
   فتأتي في مرة قادمة */
let fwTt=0;
function fwTopic(){clearTimeout(fwTt);const m=/^#topic-([a-z]+)$/.exec(location.hash),x=m&&FW_T.tp[m[1]];if(!x)return;
  fwTt=setTimeout(()=>{if(fwBusy||fwNext||document.visibilityState==="hidden"||document.querySelector(".toast,dialog[open],.egg-pop"))return;fwSay("t-"+m[1],x,1);},3000);}
addEventListener("hashchange",fwTopic);fwTopic();
/* أكبر حجم خط (1.15)، ويسكت أفق في الوضع الأحمر حتى لا يضيء شيء فجأة على من يرصد (والفقاعة الظاهرة تختفي فورًا) */
setFs.addEventListener("click",e=>{const b=e.target.closest("button");if(b&&+b.dataset.v===FS[FS.length-1][0])fwSay("fs",FW_T.fs,1);});
setRed.addEventListener("click",()=>{if(setGet().red){fwNext=null;fwBox.replaceChildren();fwBusy=0;}});
''')

# ---------- الخصوصية ----------
rep('أما «أفق يكلمك» فيعتمد على ساعة جهازك وعدد زياراتك وما قرأته، وكل ذلك يبقى في متصفحك ولا يُرسل إلى أحد.',
    'أما «أفق يكلمك» فيعتمد على ساعة جهازك، وعدد زياراتك وتاريخ آخرها، وما قرأته، وكل ذلك يبقى في متصفحك ولا يُرسل إلى أحد.')

# ---------- سجل التحديثات ورقم الإصدار ----------
rep(' {v:"1.14",date:"2026-12-06",title:"كسر الجدار الرابع",fixes:',
    ' {v:"1.15",date:"2026-12-07",title:"أفق يتذكرك",items:[\n'
    '  "صار لأفق ما يقوله لك أول مرة تدخل كل قسم، وحين ترجع بعد غياب طويل، وفي أيام من تاريخ الفضاء وأنت تتصفح. والباقي اكتشفه بنفسك.",\n'
    '  "المواقف التي تتكرر صار لها أكثر من جملة، فلا تسمع الكلام نفسه كل مرة.",\n'
    '  "وفي «وضع الرصد الأحمر» يسكت أفق تمامًا، حتى لا يضيء شيء فجأة وأنت ترصد النجوم.",\n'
    '  "ولتعمل جملة الغياب يحفظ متصفحك تاريخ آخر زيارة لك، ولا يُرسل إلى أحد."]},\n'
    ' {v:"1.14",date:"2026-12-06",title:"كسر الجدار الرابع",fixes:')
rep('<small class="ver">الإصدار 1.14.1 · آخر تحديث 6 ديسمبر 2026</small>','<small class="ver">الإصدار 1.15 · آخر تحديث 7 ديسمبر 2026</small>')
open(P,'w',encoding='utf-8').write(s)
print('patch104 ok')
