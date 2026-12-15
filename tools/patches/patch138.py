# 2.7.1 (15 ديسمبر 2026): بطلب خالد، الشريط العلوي (الشعار والقائمة) يصير فاتحًا في المظهر الفاتح.
# المظهر الفاتح = الإعداد «فاتح»، أو «تلقائي» والجهاز فاتح، وليس الوضع الأحمر (يبقى داكنًا دائمًا).
# يغيّر ألوان --sky-* داخل .top وحدها، فلا تتغير واجهة الرئيسية ولا التذييل ولا نافذة الإعدادات ولا نافذة «اسأل أفق».
# يأتي بعد كل قواعد .top (الأساسية والحيوية والبحر) فيغلبها بالترتيب.
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

LIGHT='{--sky-fg:var(--fg);--sky-muted:var(--muted);--sky-line:var(--line);--sky-accent:var(--accent);background:var(--surface);background:color-mix(in srgb,var(--surface) 90%,transparent)}'
HOV='{background:var(--surface-2)}'
STRIP='{background:var(--surface)}'
def rules(r):
    return f'{r} .top{LIGHT}\n{r} .top .set-btn:hover{HOV}\n{r} body::before{STRIP}'
SEA_TOP=':root.sea-on:not(.red-mode) .top{background:rgba(5,22,32,.92)}\n'
CSS=SEA_TOP+('/* 2.7.1: في المظهر الفاتح يصير الشريط العلوي فاتحًا مثل الصفحة (بطلب خالد). الواجهة والتذييل والنوافذ تبقى داكنة */\n'
  +rules(':root[data-theme="light"]:not(.red-mode)')+'\n'
  +'@media (prefers-color-scheme:light){\n'+rules(':root:not([data-theme]):not(.red-mode)')+'\n}\n')

FOOT_OLD='الإصدار 2.7 · آخر تحديث 13 ديسمبر 2026'
FOOT_NEW='الإصدار 2.7.1 · آخر تحديث 15 ديسمبر 2026'
CL_OLD='ابحث عنها."]},\n {v:"2.6",'
CL_NEW='ابحث عنها."],fixes:[{v:"2.7.1",date:"2026-12-15",text:"في المظهر الفاتح صار الشريط العلوي، الذي فيه الشعار والقائمة، فاتحًا مثل بقية الصفحة."}]},\n {v:"2.6",'

edit('src/ai-horizon.html',[(SEA_TOP,CSS),(FOOT_OLD,FOOT_NEW),(CL_OLD,CL_NEW)])
