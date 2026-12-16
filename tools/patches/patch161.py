# 2.27 «مهمات بطابعها 4» (16 ديسمبر 2026): ألوان عالم كل مهمة تمتد من لافتتها إلى بطاقاتها وشريط مراحلها،
# للمهمات العشر التي صار لها رأس بلون عالمها. CSS فقط، والمهمات نفسها كما هي. يُطبَّق بعد patch160 (2.26).
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)
CSS_NEW=r"""/* 2.27: ألوان عالم كل مهمة تمتد إلى بطاقاتها وشريط مراحلها */
.msn-head[data-msn=k90]~*{--m-a:#ffd27a;--m-t:rgba(255,210,122,.12);--m-t2:rgba(255,140,60,.16);--m-l:rgba(255,210,122,.24)}
.msn-head[data-msn=vw]~*{--m-a:#4fe3a1;--m-t:rgba(79,227,161,.12);--m-t2:rgba(150,100,255,.24);--m-l:rgba(79,227,161,.24)}
.msn-head[data-msn=sh]~*{--m-a:#f1ead2;--m-t:rgba(241,234,210,.08);--m-t2:rgba(216,73,58,.15);--m-l:rgba(241,234,210,.2)}
.msn-head[data-msn=md]~*{--m-a:#ffa57a;--m-t:rgba(255,165,122,.12);--m-t2:rgba(95,184,255,.14);--m-l:rgba(255,165,122,.24)}
.msn-head[data-msn=mt]~*{--m-a:#f3d690;--m-t:rgba(243,214,144,.1);--m-t2:rgba(95,184,255,.12);--m-l:rgba(243,214,144,.22)}
.msn-head[data-msn=bs]~*{--m-a:#9fd0ff;--m-t:rgba(159,208,255,.12);--m-t2:rgba(120,90,255,.2);--m-l:rgba(159,208,255,.24)}
.msn-head[data-msn=ai]~*{--m-a:#7dffb0;--m-t:rgba(125,255,176,.1);--m-t2:rgba(195,166,255,.2);--m-l:rgba(125,255,176,.22)}
.msn-head[data-msn=sk]~*{--m-a:#ffd796;--m-t:rgba(255,215,150,.1);--m-t2:rgba(110,90,255,.22);--m-l:rgba(255,215,150,.22)}
.msn-head[data-msn=so]~*{--m-a:#ffc857;--m-t:rgba(255,200,87,.12);--m-t2:rgba(255,120,60,.14);--m-l:rgba(255,200,87,.24)}
.msn-head[data-msn=rk]~*{--m-a:#ffa57a;--m-t:rgba(255,165,122,.12);--m-t2:rgba(70,120,220,.2);--m-l:rgba(255,165,122,.24)}
:where(.msn-head~*) .k90-card:where(:not(.k90-win,.k90-file,.k90-target,.sh-orig)){border-color:var(--m-l);background:radial-gradient(80% 120% at 0% 0%,var(--m-t),transparent 60%),radial-gradient(80% 120% at 100% 100%,var(--m-t2),transparent 62%),var(--sky-2)}
:where(.msn-head~*) .k90-steps li{border-color:var(--m-l)}
:where(.msn-head~*) .k90-steps li.on{border-color:var(--m-a);color:var(--m-a);background:linear-gradient(180deg,var(--m-t),transparent 80%),var(--sky-2);box-shadow:inset 0 0 0 1px var(--m-a),0 8px 20px -12px var(--m-a)}
/* قبو أفق الذكاء */"""
CL_NEW=r""" {v:"2.27",date:"2026-12-16",title:"مهمات بطابعها 4",items:["لون عالم كل مهمة صار يمتد من لافتتها إلى بطاقاتها وشريط مراحلها: ذهبي كنجم كبلر-90، وأخضر كغيمة «هاني»، وورقي في «لعبة شانون»، وبرتقالي بلمسة زرقاء كغروب المريخ، وهكذا في المهمات العشر. والمرحلة التي أنت فيها صارت تضيء بلون مهمتها."]},
"""
edit('src/ai-horizon.html',[
 (' {v:"2.26",date:"2026-12-16",title:"مهمات بطابعها 3",items:[',CL_NEW+' {v:"2.26",date:"2026-12-16",title:"مهمات بطابعها 3",items:['),
 ("/* قبو أفق الذكاء */",CSS_NEW),
 ("الإصدار 2.26 · آخر تحديث 16 ديسمبر 2026","الإصدار 2.27 · آخر تحديث 16 ديسمبر 2026"),
])
