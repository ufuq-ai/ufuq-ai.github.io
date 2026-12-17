# 3.6 «تبويب حيّ» (فكرة خالد، 17 ديسمبر 2026): اسم أفق في التبويب يُكتب ويُمسح حرفًا حرفًا ومؤشره يرمش.
# التفاصيل في tools/README.md، قسم «تبويب حيّ». يُطبَّق بعد 3.5.1 لأنه يأخذ قمر الليلة من moonTonight.
import os
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(rel,a[:70],s.count(a));s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)

FX_AR='const TAB_FX=["\\u200f🌑🌒🌓🌔🌝","قمر الليلة {m}","ارفع رأسك ✨","\\u200f🌚"];'
FX_EN='const TAB_FX=["🌑🌒🌓🌔🌝","Tonight’s moon {m}","Look up ✨","🌚"];'
LIVE='''/* ===== تبويب حيّ (3.6، فكرة خالد) =====
   اسم الصفحة في التبويب يُكتب ويُمسح حرفًا حرفًا ومؤشره «_» يرمش، وبين كل دورة وأخرى شيء من TAB_FX بالتناوب ({m} وجه قمر الليلة).
   يبدأ بعد ست ثوانٍ من اكتمال التحميل: كروم يحفظ الاسم في سجل التصفح في أول خمس ثوانٍ بعده، وعدّاد الزيارات يقرؤه أثناءه،
   فيصل إليهما كاملًا. ويرجع الاسم كاملًا حين يترك الزائر التبويب أو يطبع الصفحة. ولا يعمل مع «تقليل الحركة» ولا الوضع الأحمر ولا
   إطفاء «أفق يكلمك»، ولا في أفق المثبّت (لا تبويب فيه)، ولا لمحركات البحث حتى لا تحفظ اسمًا ناقصًا */
'''+FX_AR+'''
const TAB_BOT=/bot|crawl|spider|slurp|google-|lighthouse/i.test(navigator.userAgent);
let tabT="",tabTm=0,tabN=0; /* tabT: الاسم كاملًا ما دام التأثير يعمل */
const tabOk=()=>!TAB_BOT&&document.visibilityState!=="hidden"&&fwOn()&&!setGet().red&&!eggStill()&&!matchMedia("(display-mode: standalone)").matches;
/* بحدود أسماء الأوجه نفسها في moonNow */
function tabMoon(t){const f=moonNow(t||moonTonight()).f,i=[.03,.22,.28,.47,.53,.72,.78,.97].findIndex(x=>f<x);return [..."🌑🌒🌓🌔🌕🌖🌗🌘"][i<0?0:i];}
/* دورة واحدة: [الاسم، مدته بالملّي ثانية]. الاسم الطويل يُكتب بأكثر من حرف في المرة، فلا تزيد الكتابة على 16 خطوة.
   وأول إطار هو الاسم وبعده حرف لا يُرى: كروم يحفظ في سجل التصفح أول عشرة أسماء بعد كل انتقال بين الصفحات، فيقع عاشرها على الاسم كاملًا بلا مؤشر */
function tabFrames(name,fx){
  const F=[[name+"\\u200b",500]],cut=s=>{const a=[...s],k=Math.ceil(a.length/16),r=[];for(let i=0;i<a.length;i+=k)r.push(a.slice(0,i).join(""));return r;},
    type=s=>{const r=cut(s).slice(1);r.forEach(x=>F.push([x+"_",Math.max(100,Math.round(1200/r.length))]));},
    wipe=s=>cut(s).reverse().forEach(x=>F.push([x+"_",x?85:600])),
    blink=(s,n)=>{while(n--)F.push([s+"_",500],[s,500]);};
  blink(name,8);wipe(name);type(fx);blink(fx,3);wipe(fx);type(name);return F;}
function tabStop(){clearTimeout(tabTm);if(tabT){document.title=tabT;tabT="";}}
function tabGo(){clearTimeout(tabTm);tabT="";tabTm=setTimeout(tabRun,6000);}
function tabRun(){
  if(!tabOk()||document.readyState!=="complete")return;
  tabT=document.title;const F=tabFrames(tabT,TAB_FX[tabN++%TAB_FX.length].replace("{m}",tabMoon()));let i=0;
  const step=()=>{if(i===F.length){tabStop();tabRun();return;}document.title=F[i][0];tabTm=setTimeout(step,F[i++][1]);};step();}
const tabAgain=()=>{tabStop();tabGo();};
document.addEventListener("visibilitychange",()=>{if(document.visibilityState==="hidden")tabStop();else tabAgain();}); /* قبل «أفق ينتظرك…» تحته، فيجد الاسم كاملًا */
[setRed,$("#set-talk")].forEach(b=>b.addEventListener("click",tabAgain));
addEventListener("load",tabAgain);addEventListener("beforeprint",tabStop);addEventListener("afterprint",tabAgain);
'''
AWAY='/* اسم التبويب حين يتركه الزائر، ثم «رجعت!» لثانيتين ونصف */\n'
TITLE='document.title=nm&&nm!=="أفق الذكاء"&&h&&h!=="home"?nm+" · أفق الذكاء":"أفق الذكاء";\n'
edit('src/ai-horizon.html',[
 (AWAY,LIVE+AWAY),
 (TITLE,TITLE+'  tabGo();\n'),
 ('<small class="ver">الإصدار 3.5.1 · آخر تحديث 17 ديسمبر 2026</small>','<small class="ver">الإصدار 3.6 · آخر تحديث 17 ديسمبر 2026</small>'),
 ('const CHANGELOG=[\n','const CHANGELOG=[\n {v:"3.6",date:"2026-12-17",title:"تبويب حيّ",items:['
  '"اسم «أفق» في تبويب المتصفح صار حيًّا: يُكتب ويُمسح حرفًا حرفًا ومؤشره يرمش، وبين مرة وأخرى يكتب لك شيئًا قصيرًا من السماء، مثل وجه قمر الليلة.",'
  '"ومن يفضّل تقليل الحركة يراه ثابتًا كما كان، وإن أردته ثابتًا فأطفئ «أفق يكلمك» من الإعدادات."]},\n'),
])
edit('src/en/ui.py',[
 ("PAIRS = [\n","PAIRS = [\n    # ---------- the living tab title (3.6) ----------\n    ("+repr(FX_AR)+",\n     "+repr(FX_EN)+"),\n"),
])
print('patch172 ok')
