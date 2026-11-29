# 1.7: الوضع الفاتح والداكن من داخل الموقع (طلب خالد). كان الموقع يتبع إعداد الجهاز فقط.
#  - زر شمس/قمر في رأس الصفحة بجانب الإعدادات: يبدّل بين الفاتح والداكن بضغطة.
#  - وفي الإعدادات صف «المظهر»: تلقائي (يتبع الجهاز، وهو الافتراضي) أو فاتح أو داكن.
#  - يُحفظ في ufuq-set (theme)، ويُطبَّق في أول سطر من الصفحة قبل رسمها حتى لا يومض اللون الآخر.
#  الألوان نفسها موجودة من قبل (:root[data-theme]). ووضع الرصد الأحمر يبقى فوق الاثنين.
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('''if(u.red)r.classList.add("red-mode");}catch(e){}</script>''','''if(u.red)r.classList.add("red-mode");if(u.theme==="light"||u.theme==="dark")r.setAttribute("data-theme",u.theme);}catch(e){}</script>''')
rep('''    <button class="set-btn" id="set-open" type="button"''','''    <button class="set-btn theme-btn" id="theme-tog" type="button" aria-label="الوضع الداكن" title="الوضع الداكن"><svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.6 14.4A8.6 8.6 0 0 1 9.6 3.4a.7.7 0 0 0-.9-.9A10 10 0 1 0 21.5 15.3a.7.7 0 0 0-.9-.9z"/></svg><svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.6" fill="currentColor"/><g stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 1.8v2.4M12 19.8v2.4M1.8 12h2.4M19.8 12h2.4M4.8 4.8l1.7 1.7M17.5 17.5l1.7 1.7M4.8 19.2l1.7-1.7M17.5 6.5l1.7-1.7"/></g></svg></button>
    <button class="set-btn" id="set-open" type="button"''')
rep('''.set-btn:hover svg{transform:rotate(45deg)}''','''.set-btn:hover svg{transform:rotate(45deg)}
.theme-btn:hover svg{transform:rotate(-20deg)}
.theme-btn .i-sun{display:none}
.theme-btn.is-dark .i-sun{display:block}.theme-btn.is-dark .i-moon{display:none}
:root{transition:background-color .3s}''')
i=s.index('''      <div class="set-row"><div><b id="set-fs-l">''')
s=s[:i]+'''      <div class="set-row"><div><b id="set-theme-l">المظهر</b><small>«تلقائي» يتبع إعداد جهازك.</small></div><div class="seg" id="set-theme" role="group" aria-labelledby="set-theme-l"></div></div>
'''+s[i:]
rep('''   حجم الخط والوضع الأحمر في ufuq-set،''','''   حجم الخط والوضع الأحمر والمظهر (theme: auto أو light أو dark) في ufuq-set،''')
rep('''function applySet(){const H=document.documentElement,fs=setFsNow();
  if(fs===1)H.style.removeProperty("--fs");else H.style.setProperty("--fs",fs);
  H.classList.toggle("red-mode",!!setGet().red);}''','''const THEMES=[["auto","تلقائي"],["light","فاتح"],["dark","داكن"]],themeMQ=matchMedia("(prefers-color-scheme: dark)");
function themeNow(){const v=setGet().theme;return v==="light"||v==="dark"?v:"auto";}
function themeEff(){const t=themeNow();return t!=="auto"?t:(themeMQ.matches?"dark":"light");}
function themeIcon(){const b=$("#theme-tog");if(!b)return;const d=themeEff()==="dark";b.classList.toggle("is-dark",d);const l=d?"الوضع الفاتح":"الوضع الداكن";b.setAttribute("aria-label",l);b.title=l;}
function applySet(){const H=document.documentElement,fs=setFsNow(),t=themeNow();
  if(fs===1)H.style.removeProperty("--fs");else H.style.setProperty("--fs",fs);
  if(t==="auto")H.removeAttribute("data-theme");else H.setAttribute("data-theme",t);themeIcon();
  H.classList.toggle("red-mode",!!setGet().red);}''')
rep('''function setSync(){const fs=setFsNow();''','''function setSync(){const fs=setFsNow(),th=themeNow();
  [...$("#set-theme").children].forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.v===th)));''')
rep('''FS.forEach(([v,n])=>{const b=el("button",null,n);b.type="button";b.dataset.v=v;b.onclick=()=>setPut({fs:v});setFs.append(b);});''','''FS.forEach(([v,n])=>{const b=el("button",null,n);b.type="button";b.dataset.v=v;b.onclick=()=>setPut({fs:v});setFs.append(b);});
THEMES.forEach(([v,n])=>{const b=el("button",null,n);b.type="button";b.dataset.v=v;b.onclick=()=>setPut({theme:v});$("#set-theme").append(b);});
$("#theme-tog").onclick=()=>setPut({theme:themeEff()==="dark"?"light":"dark"});
try{themeMQ.addEventListener("change",themeIcon);}catch(_){}
themeIcon();''')
open(P,'w',encoding='utf-8').write(s);print('patch79 ok')
