# 2.7.2 (15 ديسمبر 2026)، تتمة بموافقة خالد: أول شاشة لزوار سناب شات.
# 1) بطاقة «إشارة أفق» (عدّ تنازلي لأول لحظة في 2027) ترتفع إلى أول الرئيسية، بعد الواجهة مباشرة.
# 2) بطاقة الاستطلاع بعد انتهاء التصويت تخرج من الرئيسية (تبقى في «سجل التحديثات» أسبوعًا كما كانت).
# 3) زر «اسأل أفق» العائم يغطي النص على الجوال: يختفي وقت النزول، ويرجع مع أي صعود.
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

HOME_OLD=('  <section class="sec qd-sec"><div class="wrap"><div class="card qd" id="fact"></div></div></section>\n'
          '  <div id="start-sec"></div>\n'
          '  <div id="sg-home"></div>\n')
HOME_NEW=('  <div id="sg-home"></div>\n'
          '  <section class="sec qd-sec"><div class="wrap"><div class="card qd" id="fact"></div></div></section>\n'
          '  <div id="start-sec"></div>\n')

POLL_OLD='if(document.documentElement.lang==="en"||now>=POLL.end+POLL.shut){ph.remove();return;}'
POLL_NEW=('/* 2.7.2: بعد انتهاء التصويت لا مكان له في الرئيسية، ويبقى في «سجل التحديثات» أسبوعًا */\n'
          '  if(document.documentElement.lang==="en"||now>=POLL.end+POLL.shut||!inCl&&now>=POLL.end){ph.remove();return;}')

CSS_OLD='.fab:hover{background:#21194a}\n'
CSS_NEW=('.fab:hover{background:#21194a}\n'
         '.fab{transition:transform .25s ease,opacity .25s ease}\n'
         '.fab.away{transform:translateY(calc(100% + 30px));opacity:0;pointer-events:none}\n'
         '.fab.away:focus-visible{transform:none;opacity:1;pointer-events:auto}\n')

FAB_OLD='fab.onclick=()=>openDrawer();\n'
FAB_NEW=('fab.onclick=()=>openDrawer();\n'
         '/* 2.7.2: على الجوال كان الزر يغطي النص وقت القراءة، فيختفي مع النزول ويرجع مع أي صعود */\n'
         '{let fy=scrollY;const narrow=matchMedia("(max-width:560px)");\n'
         ' addEventListener("scroll",()=>{const y=scrollY;\n'
         '  if(narrow.matches&&y>fy+8&&y>160)fab.classList.add("away");else if(y<fy-8||y<=160||!narrow.matches)fab.classList.remove("away");\n'
         '  if(Math.abs(y-fy)>8||y<=160)fy=y;},{passive:true});}\n')

CL_OLD='ونص خانة البحث لم يعد ينقطع على الجوال."}'
CL_NEW=('ونص خانة البحث لم يعد ينقطع على الجوال. وصارت بطاقة «إشارة أفق» في أول الرئيسية، وخرجت منها بطاقة الاستطلاع بعد انتهائه، '
        'وزر «اسأل أفق» على الجوال يختفي وأنت تنزل في الصفحة فلا يغطي النص، ويرجع إذا صعدت."}')

edit('src/ai-horizon.html',[(HOME_OLD,HOME_NEW),(POLL_OLD,POLL_NEW),(CSS_OLD,CSS_NEW),(FAB_OLD,FAB_NEW),(CL_OLD,CL_NEW)])
print('ok')
