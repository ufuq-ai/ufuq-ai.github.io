# 1.13.2 (خالد: «شكله عدله»، 5 ديسمبر 2026): رسمة بطاقة «نشرة أفق» في الرئيسية كان أفقها البنفسجي يخرج من الدائرة
#  (المسار من 4 إلى 56 والدائرة نصف قطرها 29)، فبدت مثل صحن. صارت شعار أفق نفسه الذي في الشريط العلوي، بمعرّفات خاصة بها.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('<svg class="nl-art" viewBox="0 0 60 60" aria-hidden="true"><defs><radialGradient id="nl-sun"><stop offset="0" stop-color="#f7c66a"/><stop offset=".45" stop-color="#f7c66a" stop-opacity=".55"/><stop offset="1" stop-color="#f7c66a" stop-opacity="0"/></radialGradient></defs><circle cx="30" cy="30" r="29" fill="#0b0822" stroke="rgba(200,175,255,.3)"/><circle cx="38" cy="22" r="10" fill="url(#nl-sun)"/><circle cx="38" cy="22" r="3.6" fill="#f7c66a"/><circle cx="18" cy="18" r=".9" fill="#fff" opacity=".8"/><circle cx="24" cy="12" r=".7" fill="#fff" opacity=".6"/><path d="M4 40 Q30 31 56 40 L56 52 Q30 64 4 52Z" fill="#5a37c9"/><path d="M4 40 Q30 31 56 40" fill="none" stroke="#c9b3ff" stroke-width="1.6"/></svg>',
    '<svg class="nl-art" viewBox="0 0 64 64" aria-hidden="true"><defs><radialGradient id="nl-bg" cx="30%" cy="18%" r="100%"><stop offset="0" stop-color="#3d1f96"/><stop offset=".55" stop-color="#1a1245"/><stop offset="1" stop-color="#0b0822"/></radialGradient><linearGradient id="nl-pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b5cff"/><stop offset=".6" stop-color="#3b2296"/><stop offset="1" stop-color="#1b1150"/></linearGradient><radialGradient id="nl-gl"><stop offset="0" stop-color="#ffcd7a" stop-opacity=".55"/><stop offset="1" stop-color="#ffcd7a" stop-opacity="0"/></radialGradient><clipPath id="nl-cl"><rect width="64" height="64" rx="15"/></clipPath></defs><rect width="64" height="64" rx="15" fill="url(#nl-bg)"/><g clip-path="url(#nl-cl)"><circle cx="20" cy="17" r=".9" fill="#fff" opacity=".8"/><circle cx="50" cy="26" r=".8" fill="#fff" opacity=".6"/><circle cx="13" cy="31" r=".7" fill="#fff" opacity=".6"/><circle cx="41" cy="22" r="9" fill="url(#nl-gl)"/><circle cx="41" cy="22" r="5" fill="#ffcd7a"/><path d="M-2 47Q32 31 66 47V66H-2z" fill="url(#nl-pl)"/><path d="M-2 47Q32 31 66 47" fill="none" stroke="#e6dbff" stroke-width="2.4"/></g><rect x=".75" y=".75" width="62.5" height="62.5" rx="14.3" fill="none" stroke="#c4abff" stroke-opacity=".3" stroke-width="1.5"/></svg>')
rep('.nl-art{flex:none;width:56px;height:56px;align-self:flex-start}',
    '.nl-art{flex:none;width:56px;height:56px;align-self:flex-start;border-radius:13px;box-shadow:0 0 18px rgba(150,110,255,.35)}')
rep('{v:"1.13",date:"2026-12-05",title:"النسخة الإنجليزية",fixes:[{v:"1.13.1",',
    '{v:"1.13",date:"2026-12-05",title:"النسخة الإنجليزية",fixes:[{v:"1.13.2",date:"2026-12-05",text:"رسمة بطاقة «نشرة أفق» في الرئيسية صارت شعار أفق نفسه."},{v:"1.13.1",')
rep('<small class="ver">الإصدار 1.13.1 · آخر تحديث 5 ديسمبر 2026</small>','<small class="ver">الإصدار 1.13.2 · آخر تحديث 5 ديسمبر 2026</small>')
open(P,'w',encoding='utf-8').write(s)
print('patch101 ok')
