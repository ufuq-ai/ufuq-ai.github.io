/* ===== تبويب حيّ (3.6، فكرة خالد؛ وجوهه وأسراره 3.7) =====
   اسم الصفحة في التبويب يُكتب ويُمسح حرفًا حرفًا ومؤشره «_» يرمش، وبين كل دورة وأخرى شيء من TAB_FX بالتناوب ({m} وجه قمر الليلة).
   وأحيانًا يأخذ مكانه شيء من TAB_SP (3.7، tabPick): «i see you :)» إن سكن الزائر دقيقة، و«ليش صاحي؟ :)» بعد منتصف الليل بساعته،
   و«>:3» و«📡 6EQUJ5» نادرًا، وعدّاد بلا شرح يعدّ ثواني البدر القادم (tabFull) في الدورة الرابعة ثم نادرًا. ولا شيء منها في أول دورة.
   يبدأ بعد ست ثوانٍ من اكتمال التحميل: كروم يحفظ الاسم في سجل التصفح في أول خمس ثوانٍ بعده، وعدّاد الزيارات يقرؤه أثناءه،
   فيصل إليهما كاملًا. ويرجع الاسم كاملًا حين يترك الزائر التبويب أو يطبع الصفحة، وحين يذهب بالفأرة إلى أعلى النافذة أو تفقد الصفحة
   التركيز أو يضغط اختصارًا بـ Ctrl أو ⌘ أو يفتح القائمة بالزر الأيمن (3.7)، حتى يأخذ من يضيفها إلى المفضلة أو يشاركها الاسم كاملًا.
   ولا يعمل مع «تقليل الحركة» ولا الوضع الأحمر ولا إطفاء «أفق يكلمك»، ولا في أفق المثبّت (لا تبويب فيه)، ولا لمحركات البحث */
const TAB_FX=["\u200f🌑🌒🌓🌔🌝","3:","قمر الليلة {m}",":)","ارفع رأسك ✨",":(","\u200f🌚"];
const TAB_SP={see:"i see you :)",night:"ليش صاحي؟ :)",cat:">:3",wow:"📡 6EQUJ5"};
const TAB_BOT=/bot|crawl|spider|slurp|google-|lighthouse/i.test(navigator.userAgent);
/* tabT: الاسم كاملًا ما دام التأثير يعمل. tabC: الدورات كلها، وtabN: دورات TAB_FX وحدها فيبقى ترتيبها.
   tabP: سبب التوقف المؤقت (1 الصفحة بلا تركيز، 2 الفأرة خرجت من أعلى النافذة) */
let tabT="",tabTm=0,tabN=0,tabC=0,tabP=0,tabAct=Date.now(),tabSaw=0,tabNight=0;
const tabOk=()=>!TAB_BOT&&!tabP&&document.visibilityState!=="hidden"&&fwOn()&&!setGet().red&&!eggStill()&&!matchMedia("(display-mode: standalone)").matches;
/* بحدود أسماء الأوجه نفسها في moonNow */
function tabMoon(t){const f=moonNow(t||moonTonight()).f,i=[.03,.22,.28,.47,.53,.72,.78,.97].findIndex(x=>f<x);return [..."🌑🌒🌓🌔🌕🌖🌗🌘"][i<0?0:i];}
/* لحظة البدر القادم بالتوقيت العالمي (ميوس، «خوارزميات فلكية»، الفصل 49، وفرق التوقيت 69 ثانية)، وخطؤها نحو دقيقة.
   ليست moonNow: تلك متوسطة تخطئ ساعات، والعدّاد يعدّ الثواني */
function tabFull(now){const R=Math.PI/180,s=x=>Math.sin(x*R);let k=Math.floor((now/864e5+2440587.5-2451550.09766)/29.530588861)-1.5;
  for(;;k++){const T=k/1236.85,E=1-.002516*T-.0000074*T*T,
    M=2.5534+29.1053567*k-.0000014*T*T,m=201.5643+385.81693528*k+.0107582*T*T+.00001238*T*T*T,F=160.7108+390.67050284*k-.0016118*T*T,O=124.7746-1.56375588*k+.0020672*T*T;
    let j=2451550.09766+29.530588861*k+.00015437*T*T
      -.40614*s(m)+.17302*E*s(M)+.01614*s(2*m)+.01043*s(2*F)+.00734*E*s(m-M)-.00515*E*s(m+M)+.00209*E*E*s(2*M)-.00111*s(m-2*F)-.00057*s(m+2*F)
      +.00056*E*s(2*m+M)-.00042*s(3*m)+.00042*E*s(M+2*F)+.00038*E*s(M-2*F)-.00024*E*s(2*m-M)-.00017*s(O)-.00007*s(m+2*M)+.00004*s(2*m-2*F)+.00004*s(3*M)
      +.00003*s(m+M-2*F)+.00003*s(2*m+2*F)-.00003*s(m+M+2*F)+.00003*s(m-M+2*F)-.00002*s(m-M-2*F)-.00002*s(3*m+M)+.00002*s(4*m);
    [[299.77,.107408,325],[251.88,.016321,165],[251.83,26.651886,164],[349.42,36.412478,126],[84.66,18.206239,110],[141.74,53.303771,62],[207.14,2.453732,60],
     [154.84,7.30686,56],[34.52,27.261239,47],[207.19,.121824,42],[291.34,1.844379,40],[161.72,24.198154,37],[239.56,25.513099,35],[331.55,3.592518,23]]
      .forEach(([a,b,c],i)=>{j+=c*1e-6*s(a+b*k-(i?0:.009173*T*T));});
    const t=(j-2440587.5)*864e5-69e3;if(t>now)return t;}}
/* العدّاد: أيام:ساعات:دقائق:ثوانٍ حتى البدر القادم، بلا كلمة تشرحه */
function tabCount(now){let x=Math.max(0,Math.floor((tabFull(now)-now)/1e3));const p=n=>String(n).padStart(2,"0"),d=Math.floor(x/86400);x%=86400;
  return p(d)+":"+p(Math.floor(x/3600))+":"+p(Math.floor(x/60)%60)+":"+p(x%60);}
/* ما يُكتب في هذه الدورة: "{cd}" للعدّاد */
function tabPick(){const c=tabC++,now=Date.now();
  if(c){if(now-tabAct>=60000&&!tabSaw){tabSaw=1;return TAB_SP.see;}
    if(new Date(now).getHours()<4&&(!tabNight||c%12===0)){tabNight=1;return TAB_SP.night;}
    if(c===3)return "{cd}";
    const r=Math.random();if(r<.07)return TAB_SP.cat;if(r<.17)return "{cd}";if(r<.24)return TAB_SP.wow;}
  return TAB_FX[tabN++%TAB_FX.length].replace("{m}",tabMoon());}
/* دورة واحدة: [الاسم، مدته بالملّي ثانية]. الاسم الطويل يُكتب بأكثر من حرف في المرة، فلا تزيد الكتابة على 16 خطوة.
   وأول إطار هو الاسم وبعده حرف لا يُرى: كروم يحفظ في سجل التصفح أول عشرة أسماء بعد كل انتقال بين الصفحات، فيقع عاشرها على الاسم كاملًا بلا مؤشر.
   وما ليس فيه حرف عربي (الوجوه و«i see you :)» والعدّاد) يُحاط بعلامة اتجاه من اليسار (\u200e) فيظهر كما كتبه خالد: «3:» لا «3:»، والمؤشر بعد آخره.
   والعدّاد يُكتب ثم يعدّ ست ثوانٍ أمامك، وكل إطار محسوب للحظة ظهوره */
function tabFrames(name,fx,t0){
  const F=[[name+"\u200b",500]],cut=s=>{const a=[...s],k=Math.ceil(a.length/16),r=[];for(let i=0;i<a.length;i+=k)r.push(a.slice(0,i).join(""));return r;},
    ltr=!/[\u0600-\u06ff\u200f]/.test(fx),w=x=>ltr?"\u200e"+x+"\u200e":x,
    type=(s,v)=>{const r=cut(s).slice(1);r.forEach(x=>F.push([v?w(x+"_"):x+"_",Math.max(100,Math.round(1200/r.length))]));},
    wipe=(s,v)=>cut(s).reverse().forEach(x=>F.push([v?w(x+"_"):x+"_",x?85:600])),
    blink=(s,n,v)=>{while(n--)F.push([v?w(s+"_"):s+"_",500],[v?w(s):s,500]);},
    at=()=>(t0||Date.now())+F.reduce((a,f)=>a+f[1],0);
  blink(name,8);wipe(name);
  if(fx==="{cd}"){type(tabCount(at()),1);for(let n=6;n--;)F.push([w(tabCount(at())),1000]);wipe(tabCount(at()),1);}
  else{type(fx,1);blink(fx,3,1);wipe(fx,1);}
  type(name);return F;}
function tabStop(){clearTimeout(tabTm);if(tabT){document.title=tabT;tabT="";}}
function tabGo(){clearTimeout(tabTm);tabT="";tabTm=setTimeout(tabRun,6000);}
/* على الجوال (اللمس) يبقى الاسم كاملًا عشرين ثانية بين الدورات: لا فأرة ولا اختصارات فيه تنبّهنا قبل المشاركة */
function tabRun(){
  if(!tabOk()||document.readyState!=="complete")return;
  tabT=document.title;const F=tabFrames(tabT,tabPick());let i=0;
  const step=()=>{if(i===F.length){tabStop();if(matchMedia("(pointer: coarse)").matches)tabTm=setTimeout(tabRun,20000);else tabRun();return;}document.title=F[i][0];tabTm=setTimeout(step,F[i++][1]);};step();}
const tabAgain=()=>{tabStop();tabGo();};
document.addEventListener("visibilitychange",()=>{if(document.visibilityState==="hidden")tabStop();else tabAgain();}); /* قبل «أفق ينتظرك…» تحته، فيجد الاسم كاملًا */
[setRed,$("#set-talk")].forEach(b=>b.addEventListener("click",tabAgain));
addEventListener("load",tabAgain);addEventListener("beforeprint",tabStop);addEventListener("afterprint",tabAgain);
/* 3.7: الزائر يتحرك فيعود عدّاد السكون (لـ«i see you :)») من الصفر */
["pointermove","pointerdown","keydown","wheel","touchstart","scroll"].forEach(e=>addEventListener(e,()=>{tabAct=Date.now();tabSaw=0;},{passive:true,capture:true}));
/* 3.7: حتى لا يُحفظ اسم ناقص. زر المفضلة والمشاركة وشريط العنوان في أعلى النافذة: الفأرة تخرج من أعلاها فيقف بالاسم كاملًا حتى ترجع.
   والضغط على شيء خارج الصفحة يُفقدها التركيز. واختصار Ctrl أو ⌘ (مثل Ctrl+D للمفضلة) أو القائمة بالزر الأيمن: يقف ويبدأ بعد ست ثوانٍ */
const tabHold=(b,on)=>{if(on){tabP|=b;tabStop();}else if(tabP&b){tabP&=~b;tabAgain();}};
addEventListener("blur",()=>tabHold(1,1));addEventListener("focus",()=>tabHold(1,0));
document.documentElement.addEventListener("mouseleave",e=>{if(e.clientY<=0)tabHold(2,1);});
document.documentElement.addEventListener("mouseenter",()=>tabHold(2,0));
addEventListener("keydown",e=>{if((e.ctrlKey||e.metaKey)&&tabT)tabAgain();},true);
addEventListener("contextmenu",()=>{if(tabT)tabAgain();},true);
