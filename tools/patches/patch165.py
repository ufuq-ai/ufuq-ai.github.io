# 3.2 «شكلان لأفق» (17 ديسمبر 2026): زر في الإعدادات يبدّل بين شكل أفق الجديد (3.x) وشكله الكلاسيكي (2.27).
#  يغيّر الشكل فقط: كل قواعد «الشكل الجديد» صارت تحت html:not(.classic)، فالمحتوى والأسرار والمهمات
#  و«اسأل أفق» المحسّن بحركة الكتابة نفسها في الشكلين، وأي إضافة قادمة تظهر في الاثنين.
#  الافتراضي: الشكل الجديد. الاختيار محفوظ في إعدادات المتصفح (ufuq-set.look)، ويُحسب في GoatCounter.
import os
D=os.path.dirname(os.path.abspath(__file__));T=os.path.join(D,'..')
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80]);s=s.replace(o,n)
    open(p,'w',encoding='utf-8').write(s)
SRC='src/ai-horizon.html'
s=open(os.path.join(T,SRC),encoding='utf-8').read()
# 1) phone media block of 3.0: every html[lang=ar] rule only in the new look
a=s.index('@media (max-width:560px){\n  html[lang=ar] header.top .links{display:none}')
b=s.index('\n}\n',a)+3
blk=s[a:b]
nb=blk.replace('html[lang=ar]:not(.chat-on) ','html[lang=ar]:not(.chat-on):not(.classic) ').replace('html[lang=ar] ','html[lang=ar]:not(.classic) ')
assert nb.count(':not(.classic)')==9,nb.count(':not(.classic)')
s=s[:a]+nb+s[b:]
open(os.path.join(T,SRC),'w',encoding='utf-8').write(s)
N='html:not(.classic) '
edit(SRC,[
 # 2) chat look of 3.0 (the thinking and word-by-word animation stay in both looks)
 ('.msg.bot{border-radius:6px 18px 18px 18px}',N+'.msg.bot{border-radius:6px 18px 18px 18px}'),
 ('.msg.user{border-radius:18px 6px 18px 18px;',N+'.msg.user{border-radius:18px 6px 18px 18px;'),
 ('.d-form{gap:6px;padding:5px;border-radius:26px;',N+'.d-form{gap:6px;padding:5px;border-radius:26px;'),
 ('.d-form:focus-within{border-color:var(--sky-accent)',N+'.d-form:focus-within{border-color:var(--sky-accent)'),
 ('.d-form textarea,.d-form textarea:focus{background:transparent;border:0;',N+'.d-form textarea,'+N+'.d-form textarea:focus{background:transparent;border:0;'),
 ('.d-form .ibtn{width:44px;height:44px;border-radius:50%;',N+'.d-form .ibtn{width:44px;height:44px;border-radius:50%;'),
 ('.d-form:not(.has) #send-btn{opacity:.5;',N+'.d-form:not(.has) #send-btn{opacity:.5;'),
 ('#starter .schip{transition:border-color .2s,background .2s}',N+'#starter .schip{transition:border-color .2s,background .2s}'),
 ('#starter .schip:hover{background:rgba(255,255,255,.06)}',N+'#starter .schip:hover{background:rgba(255,255,255,.06)}'),
 ('.d-head h2{font-size:1.25rem}\n',N+'.d-head h2{font-size:1.25rem}\n'),
 # 3) sections fading in (3.1): new look only
 ('.rv{opacity:0;transform:translateY(16px)}\n.rv.in{',N+'.rv{opacity:0;transform:translateY(16px)}\n'+N+'.rv.in{'),
 ('const scan=()=>{if(!io||!ASK_ANIM())return;','const scan=()=>{if(!io||!ASK_ANIM()||document.documentElement.classList.contains("classic"))return;'),
 # 4) the setting: early (no flash), apply, sync, row, click
 ('if(u.fun)r.classList.add("fun-on");','if(u.fun)r.classList.add("fun-on");if(u.look==="classic")r.classList.add("classic");'),
 ('H.classList.toggle("fun-on",!!setGet().fun);','H.classList.toggle("fun-on",!!setGet().fun);H.classList.toggle("classic",setGet().look==="classic");'),
 ('$("#set-fun").setAttribute("aria-checked",String(!!setGet().fun));',
  '$("#set-fun").setAttribute("aria-checked",String(!!setGet().fun));[...$("#set-look").children].forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.v===(setGet().look==="classic"?"classic":"new"))));'),
 ('<div class="set-row"><div><b id="set-fs-l">حجم الخط</b>',
  '<div class="set-row" id="set-look-row"><div><b id="set-look-l">شكل أفق</b><small>«الكلاسيكي» يرجّع شكل أفق قبل الإصدار 3.0. المعلومات والأسرار و«اسأل أفق» نفسها في الشكلين.</small></div><div class="seg" id="set-look" role="group" aria-labelledby="set-look-l"><button type="button" data-v="new">الجديد</button><button type="button" data-v="classic">الكلاسيكي</button></div></div>\n      <div class="set-row"><div><b id="set-fs-l">حجم الخط</b>'),
 ('$("#set-fun").onclick=()=>{',
  '$("#set-look").querySelectorAll("button").forEach(b=>b.onclick=()=>{const v=b.dataset.v,cur=setGet().look==="classic"?"classic":"new";if(v===cur)return;\n  setPut({look:v==="classic"?"classic":"new"});funGC("look-"+v,"شكل أفق: "+(v==="classic"?"الكلاسيكي":"الجديد"));\n  toast(v==="classic"?"رجع أفق لشكله الكلاسيكي. تقدر ترجع للجديد من هنا متى ما بغيت.":"هذا شكل أفق الجديد.");});\n$("#set-fun").onclick=()=>{'),
 # 5) version
 ('{v:"3.1",date:"2026-12-17",title:"أقرب وأنعم",',
  '{v:"3.2",date:"2026-12-17",title:"شكلان لأفق",items:["في «الإعدادات» صار فيه «شكل أفق»: «الجديد» أو «الكلاسيكي»، والكلاسيكي هو شكل أفق قبل الإصدار 3.0. الزر يغيّر الشكل فقط: المعلومات والأسرار والمهمات و«اسأل أفق» بحركة الكتابة نفسها في الشكلين، ويتذكر متصفحك اختيارك."]},\n {v:"3.1",date:"2026-12-17",title:"أقرب وأنعم",'),
 ('الإصدار 3.1.1 · آخر تحديث 17 ديسمبر 2026','الإصدار 3.2 · آخر تحديث 17 ديسمبر 2026'),
])
edit('src/en/en.css',[('#fab,#drawer,.ai-only,.dock,#more-sheet{display:none!important}','#fab,#drawer,.ai-only,.dock,#more-sheet,#set-look-row{display:none!important}')])
print('patch165 ok')
