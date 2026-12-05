# 1.13 (خالد: «تم»، 5 ديسمبر 2026): زر «English» في الإعدادات، بعد ترجمة المواضيع والقاموس والمعلومات الـ322.
#  قسم «اللغة» أول الإعدادات: «العربية» مضغوط، و«English» يفتح النسخة الإنجليزية (en/) على الصفحة نفسها إن كانت
#  مترجمة (عن المشروع، القاموس، المواضيع)، وإلا رئيستها. والرابط نسبي في الموقع وفي نسخة محفوظة بجانب مجلد en/،
#  وإلى الموقع في غيرهما (مثل نسخة Claude). والنسخة الإنجليزية تضع مكان هذا القسم قسمها (tools/src/en/ui.py).
#  ومعه سطر في «سجل التحديثات» ورقم الإصدار في التذييل.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
LANG=('<section class="set-sec" aria-labelledby="set-h-lang">\n'
      '      <h3 id="set-h-lang">اللغة</h3>\n'
      '      <div class="set-row"><div><b id="set-lang-l">لغة الموقع</b><small>في النسخة الإنجليزية الآن: المواضيع والقاموس والمعلومات.</small></div>'
      '<div class="seg" id="set-lang" role="group" aria-labelledby="set-lang-l"><button type="button" aria-pressed="true">العربية</button>'
      '<button type="button" id="set-lang-en" aria-pressed="false" lang="en" dir="ltr">English</button></div></div>\n'
      '    </section>\n    ')
rep('<section class="set-sec" aria-labelledby="set-h-read">\n      <h3 id="set-h-read">القراءة</h3>',
    LANG+'<section class="set-sec" aria-labelledby="set-h-read">\n      <h3 id="set-h-read">القراءة</h3>')
rep('$("#set-open").onclick=setOpen;$("#set-x").onclick=setClose;\n',
    '$("#set-open").onclick=setOpen;$("#set-x").onclick=setClose;\n'
    '/* «English» (1.13): النسخة الإنجليزية على الصفحة نفسها إن كانت مترجمة، وإلا رئيستها. الرابط نسبي في الموقع وفي نسخة محفوظة\n'
    '   بجانب مجلد en/، وإلى الموقع في غيرهما (مثل نسخة Claude). ولا يوجد الزر في النسخة الإنجليزية (فيها «العربية» مكانه) */\n'
    'function enHref(h){const p=/^#(about|glossary|topic-[a-z]+)$/.test(h||"")?h:"";return (location.protocol==="file:"||location.hostname==="ufuq-ai.github.io"?"en/":SITE+"en/")+p;}\n'
    '{const b=$("#set-lang-en");if(b)b.onclick=()=>{location.href=enHref(location.hash);};}\n')
rep(' {v:"1.12",date:"2026-12-05",title:"نشرة أفق",',
    ' {v:"1.13",date:"2026-12-05",title:"النسخة الإنجليزية",fixes:[],items:[\n'
    '  "نسخة إنجليزية من «أفق الذكاء» باسم AI Horizon، فيها المواضيع الثمانية بمستوييها، والقاموس بأدواته، والمعلومات الـ322 بمصادرها. افتحها من الإعدادات ← لغة الموقع ← English.",\n'
    '  "«جرّب» والمختبر والاختبار و«اسأل أفق» ما زالت بالعربية فقط، وزر «العربية» في إعدادات النسخة الإنجليزية يعيدك إلى هنا."]},\n'
    ' {v:"1.12",date:"2026-12-05",title:"نشرة أفق",')
rep('<small class="ver">الإصدار 1.12.1 · آخر تحديث 5 ديسمبر 2026</small>','<small class="ver">الإصدار 1.13 · آخر تحديث 5 ديسمبر 2026</small>')
open(P,'w',encoding='utf-8').write(s)
print('patch99 ok')
