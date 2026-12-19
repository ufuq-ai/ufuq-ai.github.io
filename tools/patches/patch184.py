# 3.10.2 (19 ديسمبر 2026): خطآن وجدهما خالد في سفاري الآيفون (مع صورتين):
#  1) «القلوب ما تنقص» في «صيد السماء»: كانت تنقص فعلًا، لكن الرمز ♥ يظهر في الآيفون رمزًا تعبيريًا أحمر ملونًا لا يأخذ لون الخط،
#     فالقلب «المفقود» (رمادي في CSS) بقي أحمر مثل غيره. صارت القلوب رسمًا (SVG) يأخذ لونه من CSS. ومثله في «ميزان الكون».
#     وأُضيف محدد النص (U+FE0E) إلى رموز الأوسمة التي يحولها الآيفون إلى رموز تعبيرية ملونة (☀ ☼ ☄ ⚖ ♎ ☾).
#  2) «الصفحات فوق ما اقدر احركها»: في الشكل الكلاسيكي على الجوال كان 3.7.6 (navFit) يخفي كل قسم لا يتسع كاملًا ويُبقي الحالي وحده،
#     وباقيها في «كل أقسام أفق». صار الشريط يُسحب يمينًا ويسارًا بكل أقسامه، مع التلاشي على طرفيه، ويقف كل قسم في مكانه حين تفلت
#     (scroll-snap)، والحالي يظهر كاملًا. ويبقى تصغير القسم الحالي إن لم يتسع وحده.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
# ===== القلوب =====
H='<svg class="gm-ht" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.6 10.6 19.3C5.4 14.6 2 11.5 2 7.7 2 4.6 4.4 2.2 7.5 2.2c1.7 0 3.4.8 4.5 2.1 1.1-1.3 2.8-2.1 4.5-2.1 3.1 0 5.5 2.4 5.5 5.5 0 3.8-3.4 6.9-8.6 11.6z" fill="currentColor"/></svg>'
rep('/* ---------- الصوت: نغمات قصيرة','/* 3.10.2: القلب رسم لا رمز، لأن ♥ في الآيفون رمز تعبيري ملون لا يأخذ لون «القلب المفقود» */\nconst GM_HEART=\''+H+'\';\nconst gmHearts=n=>`<i>${GM_HEART}</i>`.repeat(Math.max(0,n))+`<i class="off">${GM_HEART}</i>`.repeat(Math.max(0,3-n));\n/* ---------- الصوت: نغمات قصيرة')
rep('${"<i>♥</i>".repeat(lives)}${"<i class=off>♥</i>".repeat(3-lives)}','${gmHearts(lives)}',2)
rep('.gm-h-lv i{font-style:normal;color:#ff6f91;margin-inline-start:1px;font-size:1rem}\n.gm-h-lv i.off{color:rgba(255,255,255,.18)}',
    '.gm-h-lv{display:inline-flex;gap:2px;align-items:center}\n.gm-h-lv i{font-style:normal;color:#ff6f91;display:inline-flex;transition:color .3s,transform .3s}\n.gm-h-lv i.off{color:rgba(255,255,255,.2);transform:scale(.85)}\n.gm-ht{width:18px;height:18px;display:block}')
for g in ["☀","☼","☄","⚖","♎","☾"]:
    rep('"'+g+'"]','"'+g+'\\uFE0E"]')
# ===== شريط الأقسام في الشكل الكلاسيكي =====
rep('''    let used=cur>-1?w[cur]:0,full=cur>-1&&!w[cur];const keep=new Set(cur>-1?[cur]:[]);
    A.forEach((a,i)=>{if(i===cur||full)return;if(used+(keep.size?g:0)+w[i]<=W+.5){used+=(keep.size?g:0)+w[i];keep.add(i);}else full=true;});
    A.forEach((a,i)=>{if(!keep.has(i)||!w[i])a.classList.add("off");});L.scrollLeft=0;}''',
'''    /* 3.10.2: بطلب خالد صار الشريط يُسحب بكل أقسامه بدل إخفاء ما لا يتسع، والقسم الحالي يظهر كاملًا */
    if(cur>-1&&w[cur]){const lr=L.getBoundingClientRect(),ar=A[cur].getBoundingClientRect();if(ar.left<lr.left||ar.right>lr.right)L.scrollLeft+=(ar.left+ar.width/2)-(lr.left+lr.width/2);}}''')
rep('.links{display:flex;gap:2px;margin-inline-start:auto;overflow-x:auto;scrollbar-width:none;min-width:0}',
    '.links{display:flex;gap:2px;margin-inline-start:auto;overflow-x:auto;scrollbar-width:none;min-width:0;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain}\n.links a{scroll-snap-align:center}')
# ===== الإصدار =====
rep('الإصدار 3.10.1 · آخر تحديث 19 ديسمبر 2026','الإصدار 3.10.2 · آخر تحديث 19 ديسمبر 2026')
rep('title:"صالة ألعاب أفق",fixes:[{v:"3.10.1"','title:"صالة ألعاب أفق",fixes:[{v:"3.10.2",date:"2026-12-19",text:"في «صيد السماء» و«ميزان الكون» صار القلب الذي تخسره يبهت فعلًا على الآيفون، فتعرف كم محاولة بقيت لك. وفي الشكل الكلاسيكي على الجوال صار شريط الأقسام في الأعلى يُسحب يمينًا ويسارًا بكل أقسامه."},{v:"3.10.1"')
open(P,'w',encoding='utf-8').write(s)
print('patch184 ok')
