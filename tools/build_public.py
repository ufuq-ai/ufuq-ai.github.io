import sys
import os
import re
import json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import fingerprint as fp
import calfiles
import fonts
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'src','ai-horizon.html'),encoding='utf-8').read()
i=src.index('</style>')+len('</style>')
head,body=src[:i],src[i:]
head=head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
# 2.2.5: the fonts come from this repository (fonts/), not from Google Fonts: the page draws without waiting for another site.
# The Claude copy (the source) keeps its Google Fonts link. Details in tools/fonts.py
head=fonts.swap(head,'fonts/',['plex-arabic-400-arabic.woff2','cairo-arabic.woff2'])
body=body.replace('أفق يجيب الآن من معلومات الموسوعة المحفوظة. للحوار الكامل افتح الموقع داخل Claude.','أفق يجيب هنا من معلومات الموسوعة المحفوظة.')
# 2.6 «مخ أفق الصغير»: نموذج في ai/ يفهم معنى السؤال في جهاز الزائر (التفاصيل في tools/ai/mini.py وtools/patches/patch129.py).
# يعمل في الموقع العام فقط: MINI_URL مكان ملفاته، وMINI_VER بصمة ai/mini.bin (بها تتجدد نسخته المحفوظة في متصفح الزائر إن تغيّر)، وMINI_MB حجمه.
# ومعاني المعلومات (ai/kb.*) تُحسب هنا مع كل بناء، للمعلومات الجديدة أو المتغيرة فقط (تحتاج numpy). نسخة Claude والإنجليزية بلا مخ صغير.
import hashlib
AI_DIR=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'ai')
MINI_BIN=os.path.join(AI_DIR,'mini.bin')
if os.path.exists(MINI_BIN):
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'ai'))
    try:
        import mini
        mini.kb_build(src)
    except ImportError as e:
        print('build_public: تنبيه: لم تُحسب معاني المعلومات الجديدة أو المتغيرة (ai/kb.*)، لأن numpy غير مثبت:',e)
    MI='const MINI_URL="",MINI_VER="",MINI_MB=31,'
    assert body.count(MI)==1,'build_public: the MINI line changed; update the 2.6 part'
    body=body.replace(MI,'const MINI_URL="ai/",MINI_VER="%s",MINI_MB=%d,'%(hashlib.sha1(open(MINI_BIN,'rb').read()).hexdigest()[:12],round(os.path.getsize(MINI_BIN)/1e6)))
else:
    print('build_public: تنبيه: ai/mini.bin غير موجود، فالموقع بلا «مخ أفق الصغير»')
# 3.3: بنك صيغ «اسأل أفق» في ai/askq.txt (يكتبه tools/ai/askq.py)، يُجلب عند فتح «اسأل أفق»، وبصمته في رابطه ليتجدد عند الزوار
ASKQ_TXT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'ai','askq.txt')
AQ='const ASKQ_URL="";'
if os.path.exists(ASKQ_TXT) and body.count(AQ)==1:
    body=body.replace(AQ,'const ASKQ_URL="ai/askq.txt?v=%s";'%hashlib.sha1(open(ASKQ_TXT,'rb').read()).hexdigest()[:12])
else:
    print('build_public: تنبيه: ai/askq.txt غير موجود، فـ«اسأل أفق» بلا بنك الصيغ')
# 3.4: طبقة القرار المتعلَّمة لـ«اسأل أفق» في ai/askm.json (يكتبها tools/ai/askm/train.py)، تُجلب مع بنك الصيغ
ASKM_JSON=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'ai','askm.json')
AM='const ASKM_URL="";'
if os.path.exists(ASKM_JSON) and body.count(AM)==1:
    body=body.replace(AM,'const ASKM_URL="ai/askm.json?v=%s";'%hashlib.sha1(open(ASKM_JSON,'rb').read()).hexdigest()[:12])
else:
    print('build_public: تنبيه: ai/askm.json غير موجود، فـ«اسأل أفق» بمطابقة 3.3 وحدها')
# 4.2: مخ «اسأل أفق» في ai/aq.json وai/aq.bin (يكتبهما tools/ai/aq/build.sh)، يُجلبان عند فتح «اسأل أفق». بدونهما يعمل البحث القديم بالكلمات
AQJ,AQN=[os.path.join(AI_DIR,x) for x in ('aq.json','aq.bin')]
AQL='const AQ_URL="",AQ_BIN="";'
assert body.count(AQL)==1,'build_public: the 4.2 AQ_URL line changed'
if os.path.exists(AQJ) and os.path.exists(AQN):
    _h=hashlib.sha1(open(AQJ,'rb').read()+open(AQN,'rb').read()).hexdigest()[:12]
    body=body.replace(AQL,'const AQ_URL="ai/aq.json?v=%s",AQ_BIN="ai/aq.bin?v=%s";'%(_h,_h))
else:
    print('build_public: تنبيه: ai/aq.json أو ai/aq.bin غير موجود، فـ«اسأل أفق» بالبحث القديم')
# 3.19 «وجهك في أفق»: صفحة شخصية الزائر me/ (المصدر في tools/me/، وتُبنى في آخر هذا الملف)
ME='const ME_URL="";'
assert body.count(ME)==1,'build_public: the 3.19 ME_URL line changed'
body=body.replace(ME,'const ME_URL="me/";')
# 3.20: سماء أفق، وعدد زياراتها من tools/sky/visits.json
SKY='const SKY_URL="",SKY_N=0,SKY_C=0,SKY_FROM="",SKY_TO="";'
assert body.count(SKY)==1,'build_public: the 3.20 SKY_URL line changed'
SKYV=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sky','visits.json'),encoding='utf-8'))
_MON='يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split()
_DAY=lambda v:'%d %s'%(int(v[8:]),_MON[int(v[5:7])-1])
body=body.replace(SKY,'const SKY_URL="sky/",SKY_N=%d,SKY_C=%d,SKY_FROM="%s",SKY_TO="%s";'%(SKYV['n'],SKYV['countries'],_DAY(SKYV['from']),_DAY(SKYV['to'])+' '+SKYV['to'][:4]))
# «نجمتك تعيش»: star/ من tools/star/، وأسماء محطاتها وصورها الصغيرة للرئيسية من ملفاتها نفسها
_sd=os.path.join(os.path.dirname(os.path.abspath(__file__)),'star');_dj=open(os.path.join(_sd,'data.js'),encoding='utf-8').read();_st={}
for _k,_b in re.findall(r'^ (red|sun|blue):\[\n(.*?)\](?:,\n|\};)',_dj[_dj.index('const ST='):],re.M|re.S):_st[_k]=[[float(a),t] for a,t in re.findall(r'\{id:"\w+",d:([\d.]+),t:"([^"]+)"',_b)]
assert [len(_st[k]) for k in ('blue','sun','red')]==[4,17,8],'star: تغيّر شكل المحطات في data.js'
LF='const LIFE_URL="",LIFE_ST={},LIFE_IMG={};'
assert body.count(LF)==1
body=body.replace(LF,'const LIFE_URL="star/",LIFE_ST=%s,LIFE_IMG=%s;'%(json.dumps(_st,ensure_ascii=False,separators=(',',':')),open(os.path.join(_sd,'thumbs-s.json')).read()))
# 3.21: ليلة الألف. ملفا fest/ ببصمة في الاسم، ونهاية الاحتفال والعدّ في سطر واحد: tools/fest/when.json
import datetime
KFD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fest')
KF_SRC={x:open(os.path.join(KFD,'fest.'+x),encoding='utf-8').read() for x in ('js','css')}
assert KF_SRC['js'].count('/*ALF*/0')==1;KF_SRC['js']=KF_SRC['js'].replace('/*ALF*/0',str(SKYV['alf']))  # 3.21.2: عدد الاحتفال ثابت
# 4.0: أفق بعد الثقب الأسود (tools/up/build.py)
_us=__import__('importlib.util').util.spec_from_file_location('up_build',os.path.join(os.path.dirname(os.path.abspath(__file__)),'up','build.py'));up=__import__('importlib.util').util.module_from_spec(_us);_us.loader.exec_module(up)
KF_SRC['js']=up.fest(KF_SRC['js'])
KF_END,KF_CD=[int(datetime.datetime.fromisoformat(json.load(open(os.path.join(KFD,'when.json')))[k]).timestamp()*1000) for k in ('end','count')]  # 3.21.4: للعدّ موعده
KF_F={x:'fest/fest-%s.%s'%(hashlib.sha1(KF_SRC[x].encode()).hexdigest()[:10],x) for x in KF_SRC}
KF='const KF_JS="",KF_CSS="",KF_END=0,KF_CD=0;'
assert body.count(KF)==1,'build_public: the 3.21 KF line changed'
body=body.replace(KF,'const KF_JS="%s",KF_CSS="%s",KF_END=%d,KF_CD=%d;'%(KF_F['js'],KF_F['css'],KF_END,KF_CD))
ver=re.search(r'الإصدار ([0-9.]+)',src);bid=fp.build_id(src,ver.group(1) if ver else '0')
body,marked=fp.mark_kb(body)
body,marked_more=fp.mark_more(body)  # 1.8.1: القاموس و«حقيقة أم خرافة» وشرح المواضيع
SIG='<!-- أفق الذكاء (AI Horizon) · https://ufuq-ai.github.io/ · © 2026 خالد يزيد العنزي وتركي عبدالكريم الدغيمان. جميع الحقوق محفوظة. نسخ الكود أو المحتوى أو إعادة نشره دون إذن مكتوب مخالف للترخيص. بصمة الإصدار: '+bid+' --><meta name="ufuq-build" content="'+bid+'">'
# 3.5 «الموقع يبلّغ عن سارقه»: إن فُتحت النسخة العامة على نطاق غريب (بشروط الشريط الأصفر نفسها)، ترسل حدثًا واحدًا إلى عدّاد
# GoatCounter فيه اسم النطاق فقط: copy-<النطاق>. صورة صغيرة (count?e=1) لا سكربت العدّاد، لأن العدّاد لا يُحمَّل إلا على الموقع،
# وبلا Referer (no-referrer)، فلا يخرج شيء عن الزائر ولا عن الصفحة غير اسم النطاق. مرة واحدة في كل فتح (window.__ufqR)،
# ومزروع في الحارسين (GUARD وGUARD2 داخل كود الموقع)، وعنوان العدّاد مقلوب حتى لا يجده بحث عن اسمه، فلا يكفي حذف واحد منهما.
# لا يرسل إن أوقف الجهاز العدّ (ufuq-set.nocount)، ويعلّم المتصفحات الآلية بـ b=153 فيتجاهلها العدّاد. تفاصيله في tools/README.md.
from guard_report import report
REPORT=report('copy-','نسخة منقولة على ')
GUARD=('<script>/* أفق الذكاء · '+bid+' */(function(){try{'
 'var o=["oi.buhtig.ia-qufu"].map(function(s){return s.split("").reverse().join("")}),h=(location.hostname||"").toLowerCase(),p=location.protocol;'
 'console.log("%cأفق الذكاء","font:700 20px sans-serif;color:#7b45ff","\\n© 2026 خالد يزيد العنزي وتركي عبدالكريم الدغيمان. جميع الحقوق محفوظة.\\nالموقع الأصلي: https://ufuq-ai.github.io/\\nنسخ الكود أو المحتوى دون إذن مكتوب مخالف للترخيص.\\nبصمة الإصدار: '+bid+'");'
 'if(p==="file:"||!h||h==="localhost"||h==="127.0.0.1"||o.indexOf(h)>=0||/\\.translate\\.goog$/.test(h)||h==="web.archive.org")return;'
 +REPORT+
 'var b=document.createElement("div");b.setAttribute("role","note");b.className="ufq-copy";'
 'b.style.cssText="position:relative;z-index:60;background:#ffd796;color:#2a1a00;text-align:center;font:700 14px/1.7 Tahoma,sans-serif;padding:8px 14px;direction:rtl";'
 'b.innerHTML="هذه نسخة منقولة من «أفق الذكاء». الموقع الأصلي: <a href=\\"https://ufuq-ai.github.io/\\" dir=\\"ltr\\" style=\\"color:#5a2d00;text-decoration:underline;white-space:nowrap;unicode-bidi:isolate\\">ufuq-ai.github.io</a> · من إعداد خالد يزيد العنزي وتركي عبدالكريم الدغيمان";'
 'document.body.insertBefore(b,document.body.firstChild);'
 '}catch(e){}})();</script>')
# حارس ثانٍ (1.8.1) داخل كود الموقع نفسه، لا في سكربت مستقل: إن حُذف الشريط الأصفر أو سكربته في نسخة منقولة،
# يعيده هذا عند كل تنقّل وكل 20 ثانية، ويضيف في أسفل الصفحة سطر «النسخة الأصلية». الشروط نفسها: لا يعمل على الموقع ولا في file: ولا localhost.
GUARD2=(';(function(){var k=["oi.buhtig.ia-qufu"].map(function(s){return s.split("").reverse().join("")})[0];'
 'function g(){try{var h=(location.hostname||"").toLowerCase(),p=location.protocol;'
 'if(p==="file:"||!h||h==="localhost"||h==="127.0.0.1"||h===k||/\\.translate\\.goog$/.test(h)||h==="web.archive.org")return;'
 +REPORT+
 'var a="<a href=\\"https://"+k+"/\\" dir=\\"ltr\\" style=\\"color:#5a2d00;text-decoration:underline;white-space:nowrap;unicode-bidi:isolate\\">"+k+"</a>";'
 'if(!document.querySelector(".ufq-copy")){var b=document.createElement("div");b.setAttribute("role","note");b.className="ufq-copy";'
 'b.style.cssText="position:relative;z-index:60;background:#ffd796;color:#2a1a00;text-align:center;font:700 14px/1.7 Tahoma,sans-serif;padding:8px 14px;direction:rtl";'
 'b.innerHTML="هذه نسخة منقولة من «أفق الذكاء». الموقع الأصلي: "+a+" · من إعداد خالد يزيد العنزي وتركي عبدالكريم الدغيمان";document.body.insertBefore(b,document.body.firstChild);}'
 'var f=document.querySelector("footer.foot");if(f&&!f.querySelector(".ufq-orig")){var n=document.createElement("p");n.className="ufq-orig";'
 'n.style.cssText="margin:18px auto 0;display:inline-block;background:#ffd796;color:#2a1a00;border-radius:999px;padding:4px 14px;font-weight:700";'
 'n.innerHTML="النسخة الأصلية: "+a;f.appendChild(n);}}catch(e){}}'
 'addEventListener("hashchange",g);setTimeout(g,1500);setInterval(g,20000);})();')
# ختم المصدر عند النسخ (1.8): نسخ فقرة من الموقع (40 حرفًا فأكثر بلا مسافات) يضيف تحتها المصدر ورابط الصفحة الأصلية.
# لا يعمل داخل خانات الكتابة، ويبقي البصمة المخفية في النص، ويضع الرابط على ufuq-ai.github.io حتى في نسخة منقولة.
COPYSRC=('<script>document.addEventListener("copy",function(e){try{'
 'var t=e.target,el=t&&(t.nodeType===1?t:t.parentElement);if(el&&el.closest&&el.closest("input,textarea,[contenteditable]"))return;'
 'var s=window.getSelection();if(!s||s.isCollapsed||!s.rangeCount||!e.clipboardData)return;'
 'var x=s.toString();if(x.replace(/[\\s\\u200b\\u2060-\\u2064]/g,"").length<40)return;'
 'var h=location.hash,u="https://ufuq-ai.github.io/"+(/^#[\\w-]+$/.test(h)?h:""),l="المصدر: «أفق الذكاء» "+u,d=document.createElement("div");'
 'for(var i=0;i<s.rangeCount;i++)d.appendChild(s.getRangeAt(i).cloneContents());'
 'e.clipboardData.setData("text/plain",x+"\\n\\n"+l);'
 'e.clipboardData.setData("text/html",d.innerHTML+"<p>المصدر: «أفق الذكاء» <a href=\\""+u+"\\">"+u+"</a></p>");'
 'e.preventDefault();}catch(_){}});</script>')
# works offline (sw.js in the repo root): only on the real site and local tests, never inside the Claude copy
SW=('<script>if("serviceWorker"in navigator&&/^(ufuq-ai\\.github\\.io|localhost|127\\.0\\.0\\.1)$/.test(location.hostname))'
 'addEventListener("load",function(){navigator.serviceWorker.register("sw.js").catch(function(){})});</script>')
# visit counter (GoatCounter: no cookies, no personal data stored): only on the real site, never in tests or the Claude copy.
# The site navigates by #hash, so each section and fact is counted as its own path (e.g. /#tools, /#k-K123).
# Dashboard: https://ufuq-ai.goatcounter.com (Khalid's account). The privacy line is in the «الحقوق وشروط الاستخدام» card.
# «لا تحسب زياراتي» (1.10.3): إن كان ufuq-set.nocount، أو فُتح الرابط السري #no-count، فلا يُحمَّل العدّاد أصلًا.
GC=('<script>if(location.hostname==="ufuq-ai.github.io"&&location.hash!=="#no-count"&&!(function(){try{return (JSON.parse(localStorage.getItem("ufuq-set")||"{}")||{}).nocount}catch(e){return false}})()){'
 'window.goatcounter={path:function(){return location.pathname+location.hash}};'
 'addEventListener("hashchange",function(){var g=window.goatcounter;if(g&&g.count)g.count({path:location.pathname+location.hash})});'
 'var gc=document.createElement("script");gc.async=true;gc.src="https://gc.zgo.at/count.js";'
 'gc.setAttribute("data-goatcounter","https://ufuq-ai.goatcounter.com/count");document.head.appendChild(gc)}</script>')
HC='addEventListener("hashchange",route);'  # الحارس الثاني يُزرع داخل كود الموقع نفسه
assert body.count(HC)==1
body=body.replace(HC,HC+GUARD2)
# 3.5 «أفق في بيت غريب»: في نسخة منقولة يقول «أفق يكلمك» بمزاح إنه ليس في بيته، من أربعة أماكن في كوده (tools/guard_home.py)
from guard_home import plant
body=plant(body,'ar')
# 2.2.5: أعلى الرئيسية (الشارة والعنوان والسطر الأول) مكتوب في الصفحة نفسها داخل <main id="view">، فيظهر على الجوال قبل أن
# يُحمَّل الكود ويعمل (كان ينتظره كله). يُنسخ من قالب renderHome نفسه، ثم يزيله route() ويرسم الرئيسية مكانه بالنص والمكان نفسيهما.
# وإن فُتحت صفحة أخرى (#about وغيرها) أخفاه سطر قبله (pre-off) حتى تُرسم، فلا تظهر الرئيسية لحظة. ألوانه في المصدر (#view:empty,.pre-home).
# النسخة الإنجليزية ونسخة Claude بلا هذا: مكان الصفحة فيهما فارغ بطول الشاشة حتى تُرسم.
m=re.search(r'view\.innerHTML=`\n  (<section class="hero">\n.*?)\n      <div class="ask1" id="ask1"',body,re.S)
assert m and '${' not in m.group(1) and body.count('<main id="view"></main>')==1,'build_public: hero of renderHome changed; update the 2.2.5 part'
body=body.replace('<main id="view"></main>','<script>if(location.hash&&!/^#(home)?$/.test(location.hash))document.documentElement.classList.add("pre-off")</script>\n'
 '<main id="view"><div class="pre-home">'+m.group(1)+'\n    </div>\n  </section></div></main>')
# 2.6.3 (محركات البحث): بيانات منظمة (WebSite) تخبر Google باسم الموقع «أفق الذكاء» وأسمائه الأخرى، فيظهر الاسم فوق الرابط
# في نتائج البحث بدل «ufuq-ai.github.io». في الموقع العربي فقط، لأن Google يقرأ اسم الموقع من صفحته الرئيسية (الجذر). انظر tools/README.md («محركات البحث»).
LDJSON=('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"أفق الذكاء",'
 '"alternateName":["AI Horizon","أفق"],"url":"https://ufuq-ai.github.io/","inLanguage":"ar",'
 '"description":"موسوعة عربية لعلوم الفلك والفضاء ودور الذكاء الاصطناعي فيها، كل معلومة فيها بمصدرها."}</script>')
# 3.15: شاشات فتح أفق المثبّت على الآيفون والآيباد (splash/، يرسمها tools/brand/splash.js ويكتب مقاساتها في splash.json)
_SP=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'brand','splash.json')))
SPLASH=''.join('<link rel="apple-touch-startup-image" href="splash/splash-%dx%d.png" media="(device-width: %dpx) and (device-height: %dpx) and (-webkit-device-pixel-ratio: %d) and (orientation: portrait)">'%(w*d,h*d,w,h,d) for w,h,d in _SP)
# 3.15: لون شريط الجوال وشريط ساعة الآيفون في أفق المثبّت يتبعان المظهر من أول لحظة (الكود نفسه يحدّث theme-color بعدها في appBar)
BAR=('<script>try{var u=JSON.parse(localStorage.getItem("ufuq-set")||"{}")||{},d=u.red||u.theme==="dark"||(u.theme!=="light"&&matchMedia("(prefers-color-scheme: dark)").matches);'
 'if(!d){document.querySelector(\'meta[name="theme-color"]\').content="#ffffff";document.querySelector(\'meta[name="apple-mobile-web-app-status-bar-style"]\').content="default"}}catch(e){}</script>')
out=('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'+SIG+'<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
 '<meta name="author" content="خالد يزيد العنزي، تركي عبدالكريم الدغيمان"><meta name="copyright" content="© 2026 خالد يزيد العنزي وتركي عبدالكريم الدغيمان. جميع الحقوق محفوظة.">'
 '<meta name="description" content="أفق الذكاء: موسوعة عربية لعلوم الفلك والفضاء ودور الذكاء الاصطناعي فيها، ببحث فوري ومواضيع وأدوات ومختبر واختبارات.">'
 '<meta name="theme-color" content="#0b0822"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="canonical" href="https://ufuq-ai.github.io/"><link rel="alternate" hreflang="ar" href="https://ufuq-ai.github.io/"><link rel="alternate" hreflang="en" href="https://ufuq-ai.github.io/en/"><link rel="alternate" hreflang="x-default" href="https://ufuq-ai.github.io/"><link rel="manifest" href="manifest.webmanifest"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="أفق"><meta name="apple-mobile-web-app-status-bar-style" content="black"><meta property="og:type" content="website"><meta property="og:site_name" content="أفق الذكاء"><meta property="og:locale" content="ar_SA"><meta property="og:url" content="https://ufuq-ai.github.io/"><meta property="og:title" content="أفق الذكاء · موسوعة عربية للفلك والفضاء"><meta property="og:description" content="موسوعة الفضاء بالعربية: اسأل سؤالًا، واقرأ جوابًا قصيرًا بمصدره. 420 معلومة موثقة بمصادرها، وألعاب، وورشة تطلق منها صاروخك. مشروع طلابي."><meta property="og:image" content="https://ufuq-ai.github.io/og.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="أفق الذكاء: موسوعة عربية للفلك والفضاء والذكاء الاصطناعي"><meta name="twitter:card" content="summary_large_image">'
 +SPLASH+BAR+LDJSON+
 '<style>:root{color-scheme:light;padding:env(safe-area-inset-top,0px) 0 env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>'
 +head+'</head><body>'+body+GUARD+COPYSRC+SW+GC+'</body></html>')
# 3.18: صالة الألعاب وقاعة التجارب (ما بين علامتي /*@hall*/ و/*@/hall*/ في المصدر) في ملفين مستقلين في lazy/، ببصمة في الاسم
# حتى يأخذ الزائر الجديد منهما مع كل تحديث. تُحمَّلان وقت الحاجة (hallNeed في المصدر)، فلا تنتظرهما الشاشة الأولى.
HJ=re.compile(r'/\*@hall\*/(.*?)/\*@/hall\*/',re.S)
hall_js='\n'.join(HJ.findall(out[out.index('<body>'):]));hall_css='\n'.join(HJ.findall(out[:out.index('<body>')]))
assert hall_js and hall_css and out.count('const HALL_JS="",HALL_CSS="";')==1,'build_public: the 3.18 hall markers changed; update the 3.18 part'
hall_js=up.hall(hall_js);out=HJ.sub('',out);out=up.page(out,KF_CD)
# 3.18: من لا يشغّل الكود (وبعض محركات البحث) يجد روابط صفحات المواضيع الثابتة (tools/seo.py)
import seo as _seo
_S,_T,_K,_ = _seo.data(src)
NOSCRIPT=('<noscript><nav class="wrap" style="padding:24px 20px"><h2>مواضيع الموسوعة</h2><ul>'+''.join('<li><a href="topic/%s/">%s</a></li>'%(t['id'],t['name']) for t in _S)
 +'<li><a href="glossary/">قاموس مصطلحات الفلك والفضاء</a></li></ul></nav></noscript>')
assert out.count('</main>')==1
out=out.replace('</main>','</main>'+NOSCRIPT,1)
hj='lazy/hall-%s.js'%hashlib.sha1(hall_js.encode()).hexdigest()[:10];hc='lazy/hall-%s.css'%hashlib.sha1(hall_css.encode()).hexdigest()[:10]
out=out.replace('const HALL_JS="",HALL_CSS="";','const HALL_JS="%s",HALL_CSS="%s";'%(hj,hc))
ncal=0
for p in sys.argv[1:]:
    ld=os.path.join(os.path.dirname(os.path.abspath(p)),'lazy');os.makedirs(ld,exist_ok=True)
    for f in os.listdir(ld):
        if re.fullmatch(r'hall-[0-9a-f]{10}\.(js|css)',f):os.remove(os.path.join(ld,f))
    open(os.path.join(ld,os.path.basename(hj)),'w',encoding='utf-8').write('/* أفق الذكاء: صالة الألعاب وقاعة التجارب (3.18). © 2026 خالد يزيد العنزي وتركي عبدالكريم الدغيمان. */\n'+hall_js)
    open(os.path.join(ld,os.path.basename(hc)),'w',encoding='utf-8').write(hall_css)
    up.write(os.path.dirname(os.path.abspath(p)))
    fd=os.path.join(os.path.dirname(os.path.abspath(p)),'fest');os.makedirs(fd,exist_ok=True)  # 3.21
    for f in os.listdir(fd):
        if re.fullmatch(r'fest-[0-9a-f]{10}\.(js|css)',f):os.remove(os.path.join(fd,f))
    for x in KF_SRC:open(os.path.join(fd,os.path.basename(KF_F[x])),'w',encoding='utf-8').write(KF_SRC[x])
    open(p,'w',encoding='utf-8').write(out)
    ncal=calfiles.write(src,os.path.dirname(os.path.abspath(p)))  # cal/*.ics next to the page, for «أضف إلى تقويمك» on iPhone
# sitemap.xml next to the page, for search engines: the Arabic page and the English one (1.13.1), one URL each, because the
# site navigates by #hash, which search engines ignore. Both pages also link to each other with hreflang (above and in build_en.py).
# lastmod = the newest date in «سجل التحديثات» (CHANGELOG), so it changes only when the site is actually updated.
cl=src[src.index('const CHANGELOG=['):];cl=cl[:cl.index('\n];')]
# 3.18: صفحات ثابتة لمواضيع الموسوعة والقاموس (tools/seo.py)، تُكتب بجانب index.html الأصلي فقط، وتدخل خريطة الموقع
import seo
SEO=[]
for p in sys.argv[1:]:
    if os.path.abspath(p)==os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'index.html'):
        SEO=seo.build(src)[0]
# 3.19: me/index.html وملف معلوماتها، بجانب index.html الأصلي فقط، ومعها العدّاد و«يعمل دون إنترنت» كالموقع
for p in sys.argv[1:]:
    if os.path.abspath(p)==os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'index.html'):
        sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'me'))
        import build as me_build
        print('me/ (facts, bytes):',me_build.build(src,extra=SIG+GC+SW.replace('register("sw.js")','register("../sw.js")')))
        import importlib.util;ROOT0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        _sp=importlib.util.spec_from_file_location('sky_build',os.path.join(os.path.dirname(os.path.abspath(__file__)),'sky','build.py'));sky_build=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(sky_build)
        print('sky/ (visits, bytes):',sky_build.build(src,extra=SIG+GC+SW.replace('register("sw.js")','register("../sw.js")')))
        _sp=importlib.util.spec_from_file_location('star_build',os.path.join(os.path.dirname(os.path.abspath(__file__)),'star','build.py'));star_build=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(star_build)
        print('star/ (bytes):',star_build.build(ROOT0,os.path.join(ROOT0,'star'),extra=SIG+GC+SW.replace('register("sw.js")','register("../sw.js")')))
        SEO=SEO+['me/','sky/','star/']
last=max(re.findall(r'date:"(\d{4}-\d{2}-\d{2})"',cl))
SITEMAP=('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
 '  <url>\n    <loc>https://ufuq-ai.github.io/</loc>\n    <lastmod>'+last+'</lastmod>\n  </url>\n'
 '  <url>\n    <loc>https://ufuq-ai.github.io/en/</loc>\n    <lastmod>'+last+'</lastmod>\n  </url>\n'
 +''.join('  <url>\n    <loc>https://ufuq-ai.github.io/'+x+'</loc>\n    <lastmod>'+last+'</lastmod>\n  </url>\n' for x in SEO)+'</urlset>\n')
for p in sys.argv[1:]:
    open(os.path.join(os.path.dirname(os.path.abspath(p)),'sitemap.xml'),'w',encoding='utf-8').write(SITEMAP)
print('built',len(out),'seo pages',len(SEO),'hall',len(hall_js)+len(hall_css),'marked',marked,'+',marked_more,'build',bid,'calendar files',ncal,'sitemap',last)
# The English edition (en/index.html, from tools/build_en.py) is rebuilt with the site's own index.html, so it never
# falls behind the Arabic. A problem there is printed here but never stops the Arabic build.
import subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in sys.argv[1:]:
    if os.path.abspath(p) == os.path.join(ROOT, 'index.html'):
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'build_en.py'), os.path.join(ROOT, 'en', 'index.html')], capture_output=True, text=True)
        print(((r.stdout + r.stderr).strip() or 'build_en: no output') + ('' if r.returncode == 0 else '\nبنينا الموقع العربي، لكن النسخة الإنجليزية لم تُبنَ: راجع tools/README.md («النسخة الإنجليزية»).'))
