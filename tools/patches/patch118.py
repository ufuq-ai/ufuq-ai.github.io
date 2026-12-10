# 2.2.4 حذف «رسالة وداع» (خالد، 10 ديسمبر 2026: «احذف رساله الوداع الحييين»):
#  - تُحذف الصفحة #bye (فتفتح الرئيسية مثل أي عنوان غير معروف)، وبطاقتها في آخر الرئيسية، ونصها، وألوانها،
#    وجمل أفق الهادئة فيها (BYE_FW) وفروعها في fwSay وfwIdle والتمرير. سجل التحديثات القديم يبقى كما هو تاريخًا.
import os,re
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
def cut(a,b):
    global s
    i=s.index(a);j=s.index(b,i);assert s.count(a)==1
    s=s[:i]+s[j:]
# الألوان
cut('/* رسالة وداع (1.16): بطاقة في آخر الرئيسية','@media (max-width:480px){.bye{padding:20px 16px}.bye p{font-size:1.02rem}}')
rep('@media (max-width:480px){.bye{padding:20px 16px}.bye p{font-size:1.02rem}}\n','')
# البطاقة في الرئيسية
m=re.findall(r'\n  <section class="sec" style="padding-top:0"><div class="wrap"><a class="bye-card" href="#bye">.*?</a></div></section>`;',s)
assert len(m)==1;rep(m[0],'`;')
# النص والصفحة
cut('/* رسالة وداع (1.16، بطلب خالد)','/* ================= إشارة أفق (2.0) =================')
rep('  else if(h==="bye") renderBye();\n','')
# كلام أفق
rep('if(!fwOn()||setGet().red||(location.hash==="#bye")!==key.startsWith("bye-")||fwS.k[key]||(fwS.n>=3&&key!=="bye-end")||(ever&&fwSeen(key)))return;',
    'if(!fwOn()||setGet().red||fwS.k[key]||fwS.n>=3||(ever&&fwSeen(key)))return;')
rep('if(location.hash==="#bye")fwSay("bye-idle",BYE_FW.idle);else fwSay("idle",FW_T.idle);','fwSay("idle",FW_T.idle);')
rep(',dy=Math.abs(y-fwY),bye=location.hash==="#bye";fwY=y;',',dy=Math.abs(y-fwY);fwY=y;')
rep('  if(bye){const g=document.querySelector(".bye-sign");if(g&&g.getBoundingClientRect().bottom<=H*.6){fwSay("bye-end",BYE_FW.end);return;}if(up)return;}\n  else if(D>H*3&&y+H>=D-40)fwSay("end",FW_T.end);',
    '  if(D>H*3&&y+H>=D-40)fwSay("end",FW_T.end);')
rep('>(bye?Math.min(H*2,(D-H)*.6):H*5)){if(bye)fwSay("bye-fast",BYE_FW.fast);else fwSay("fast",FW_T.fast);}}','>H*5)fwSay("fast",FW_T.fast);}')
rep('/* السكون ثلاث دقائق، وآخر صفحة طويلة، والنزول السريع (خمس شاشات في ثانية). وفي «رسالة وداع» (1.16.2) لها جملها،\n   وآخر الرسالة حين يصعد التوقيع إلى أعلى 60% من الشاشة (ولها الأولوية، فلا تأخذ جملة السرعة مكانها في الانتظار)،\n   والسريع نزولًا فقط، شاشتان في ثانية أو 60% من طول الصفحة، أيهما أقل. كلها',
    '/* السكون ثلاث دقائق، وآخر صفحة طويلة، والنزول السريع (خمس شاشات في ثانية). كلها')
# سجل التحديثات والرقم
rep('fixes:[{v:"2.2.3",','fixes:[{v:"2.2.4",date:"2026-12-10",text:"حُذفت صفحة «رسالة وداع» وبطاقتها من الرئيسية."},{v:"2.2.3",')
rep('الإصدار 2.2.3 · آخر تحديث 9 ديسمبر 2026','الإصدار 2.2.4 · آخر تحديث 10 ديسمبر 2026')
assert 'bye' not in s.lower() and 'BYE' not in s
open(P,'w',encoding='utf-8').write(s)
print('ok')
