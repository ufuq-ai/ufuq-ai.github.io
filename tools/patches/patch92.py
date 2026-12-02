# 1.10.1 (طلب خالد: «شيل ذا الزر، المفروض داخل الإعدادات… في واحد أصلًا داخل الإعدادات»):
#  يزيل زر الشمس/القمر من رأس الصفحة (#theme-tog، أُضيف في 1.7) وكوده وتنسيقه. تغيير المظهر يبقى في الإعدادات («المظهر»).
import os,re
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
m=re.findall(r'\n    <button class="set-btn theme-btn" id="theme-tog".*?</button>',s,re.S)
assert len(m)==1
rep(m[0],'')
rep('''.theme-btn:hover svg{transform:rotate(-20deg)}
.theme-btn .i-sun{display:none}
.theme-btn.is-dark .i-sun{display:block}.theme-btn.is-dark .i-moon{display:none}
''','')
rep('''function themeIcon(){const b=$("#theme-tog");if(!b)return;const d=themeEff()==="dark";b.classList.toggle("is-dark",d);const l=d?"الوضع الفاتح":"الوضع الداكن";b.setAttribute("aria-label",l);b.title=l;}
''','')
rep('''if(t==="auto")H.removeAttribute("data-theme");else H.setAttribute("data-theme",t);themeIcon();''','''if(t==="auto")H.removeAttribute("data-theme");else H.setAttribute("data-theme",t);''')
rep('''$("#theme-tog").onclick=()=>setPut({theme:themeEff()==="dark"?"light":"dark"});
try{themeMQ.addEventListener("change",themeIcon);}catch(_){}
themeIcon();
''','')
rep(''' {v:"1.10",date:"2026-12-02",title:"للطلاب وللمعلمين",items:[''',''' {v:"1.10",date:"2026-12-02",title:"للطلاب وللمعلمين",fixes:[{v:"1.10.1",date:"2026-12-02",text:"تغيير المظهر (فاتح أو داكن) صار من الإعدادات فقط، في «المظهر»، فصار أعلى الصفحة أخف."}],items:[''')
rep('''<small class="ver">الإصدار 1.10 · آخر تحديث 2 ديسمبر 2026</small>''','''<small class="ver">الإصدار 1.10.1 · آخر تحديث 2 ديسمبر 2026</small>''')
assert 'theme-tog' not in s and 'themeIcon' not in s
open(P,'w',encoding='utf-8').write(s)
print('patch92 ok')
