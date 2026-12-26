# 4.0: أفق بعد الثقب الأسود. يركّب الرسومات الجديدة ومشهد اللحظة على النسخة العامة، ويناديه build_public.py.
#   up.css, up.js, ws.js, scenes*.js, boot*.js: داخل الصفحة. لا يظهر منها شيء قبل KF_CD (كلها تحت html.up).
#   secrets-*.js: مشاهد الأسرار، في lazy/up-*.js، وتُطلب أول ما يلقى الزائر سرًا.  gw*.js/gl3.js: مشهد الثقب، في lazy/gw-*.js، ويُطلب قبل الصفر بدقايق أو لمن وصل بعده.
#   art-lazy.js: رسومات الصالة والقاعة، تدخل ملف lazy/hall.  assets/: ملفات up/.
# الرجوع للشكل القديم كله: غيّر ON إلى 0 وابنِ. لا يضيع شيء مما حفظه الزائر.
import os,re,hashlib,shutil,importlib.util
ON=1
# الاحتياط: SCENE=0 يفتح الشكل الجديد عند الصفر بهدوء، بلا مشهد ولا ختم ولا زر إعادة
SCENE=int(os.environ.get('UP_SCENE','1'))
H=os.path.dirname(os.path.abspath(__file__));rd=lambda n:open(os.path.join(H,n),encoding='utf-8').read()
_s=importlib.util.spec_from_file_location('up_live',os.path.join(H,'live.py'));live=importlib.util.module_from_spec(_s);_s.loader.exec_module(live)
hx=lambda t:hashlib.sha1(t.encode()).hexdigest()[:10]
GW_PRE="""/* أفق الذكاء: ثقب أسود يبلع الصفحة، ثم ظلام، ثم الشكل المزحة، ثم يبلعه أيضًا، ثم يشرق أفق.
   الصفحة نفسها لا تتغير: قطعها تتحرك بـtransform فقط ثم ترجع كما كانت، فلا يضيع شيء مما فتحه الزائر أو كتبه. */
(()=>{'use strict';
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,sm=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
"""
# لو تعثّر كود الرسومات في متصفح قديم، يبقى أفق شغّالًا بشكله السابق
STUB='<script>if(!window.UP||!UP.ok){const z=()=>"",n=()=>{};document.documentElement.classList.remove("up");window.UP={a:z,ic:z,xp:z,orb:z,dd:()=>0,moon:n,mini:n,sx:()=>0,hx:n,S:{on:()=>false},ws:"",sky:"",bs:"",rk:"",so:"",gm:""}}</script>'
def gw():return GW_PRE+''.join(rd(n) for n in('gl3.js','gw-tex.js','gw-shard.js','gw-flat.js','gw-pieces.js','gw-main.js','gw-sound.js'))+"window.GW={play,pre,warm:TX.css}})();\n"
def files():
    a={'lazy/gw-%s.js':gw(),'lazy/gw-%s.css':rd('gw.css').replace('@gw-','up/gw-'),'lazy/up-%s.js':'/* أفق الذكاء: مشاهد الأسرار (4.0) */\n'+''.join(rd('secrets-%s.js'%q) for q in('a','b','b2','c','d','e'))}
    return {k:(k%hx(v),v) for k,v in a.items()}
def write(root):
    if not ON:return
    d=os.path.join(root,'lazy');os.makedirs(d,exist_ok=True);os.makedirs(os.path.join(root,'up'),exist_ok=True)
    for f in os.listdir(d):
        if re.fullmatch(r'(gw|up)-[0-9a-f]{10}\.(js|css)',f):os.remove(os.path.join(d,f))
    for n,t in files().values():open(os.path.join(root,n),'w',encoding='utf-8').write(t)
    for f in os.listdir(os.path.join(H,'assets')):shutil.copy(os.path.join(H,'assets',f),os.path.join(root,'up',f))
def rep(s,a,b,n=1):
    assert s.count(a)==n,('tools/up: السطر تغيّر في المصدر',s.count(a),a[:90]);return s.replace(a,b)
def fest(j):
    if not ON:return j
    # العدّ بساعة الخادم، وبعد اللحظة تختفي بطاقته. وعند الصفر على الرئيسية تبقى مكانها حتى يولد الثقب من رملها، والاحتفال يكمل إلى KF_END
    j=rep(j,'kfWait=()=>Math.max(0,KF_CD-Date.now());','kfUp=()=>document.documentElement.classList.contains("up"),kfWait=()=>kfUp()?0:Math.max(0,KF_CD-(window.WAS?WAS.now():Date.now()));')
    return rep(j,'if(kfLeft()){const w=kfWait();','if(kfLeft()){const w=kfWait();if(!w&&window.gwGo&&!kfUp()){if(!kfTick.e){kfTick.e=1;gwGo();}if(/^#?(home)?$/.test(location.hash))return;}')
def hall(z):
    if not ON:return z
    r=lambda a,b,n=1:rep(z,a,b,n)
    z=r('${gmCardArt2("guard")}</div>','${gmCardArt2("guard")}${UP.gm}</div>');z=z.replace('${xpCardArt("elements")}</div>','${xpCardArt("elements")}${UP.xp(XP_EL,XP_OR)}</div>')
    for a,b in LG:z=rep(z,a,b)
    return rd('art-lazy.js')+live.lazy(z)
LG=[('${gmCardArt2("guard",1)}</div>','${gmCardArt2("guard",1)}${UP.a("gm","guard")}</div>'),('${gmCardArt2(g.k)||gmCardArt(g.k)}','${gmCardArt2(g.k)||gmCardArt(g.k)}${UP.a("gm",g.k)}'),('${xpCardArt(nxt.k)}</div>','${xpCardArt(nxt.k)}${UP.a("xp",nxt.k)}</div>'),('${xpCardArt(x.k)}','${xpCardArt(x.k)}${UP.a("xp",x.k)}'),('${xpCardArt(X.k)}</div>','${xpCardArt(X.k)}${UP.a("xp",X.k)}</div>')]
def page(s,end):
    if not ON:return s
    def r(a,b,n=1):
        nonlocal s
        s=rep(s,a,b,n)
    F=files()
    r('</head>','<style>'+rd('up.css')+'</style><script>'+rd('boot-head.js').replace('@END@',str(end)).replace('@ON@','1')+'</script></head>')
    js='<script>'+rd('up.js')+rd('ws.js')+rd('scenes.js')+rd('scenes-b.js')+'UP.ok=1</script>'+STUB
    m=re.search(r'<script[^>]*>(?=[^<]{0,4000})',s[s.index('<main'):]);k=s.index('<main')+m.start();s=s[:k]+js+s[k:]
    def cta(fn,ins,b='</svg>`;return a;}'):
        nonlocal s
        i=s.index('function '+fn+'(');j=s.index(b,i);assert j-i<6000,fn;s=s[:j]+'</svg>'+ins+b[6:]+s[j+len(b):]
    cta('rwCta','${UP.ws}');cta('skyCta','${UP.sky}')
    for fn,k in [('k90Cta','k90'),('vwCta','vw'),('shCta','sh'),('mdCta','md'),('mtCta','mt')]:cta(fn,'${UP.a("cta","'+k+'")}','</svg>`;')
    r('ادخل المختبر ←</span></div>${miniCurve()}`','ادخل المختبر ←</span></div>${miniCurve()}${UP.a("cta","lab")}`')
    r('</div>${slMini()}`;return a;}','</div>${slMini()}${UP.a("cta","sl")}`;return a;}')
    r('${MSN_BAN[k]()}</div>`;}','${MSN_BAN[k]()}${UP.a("ban",k)}</div>`;}')
    r('${saBanner()}','${saBanner()}${UP.a("ban","sa")}')
    r('focusable="false">${d[k]||""}</svg>`;}','focusable="false">${d[k]||""}</svg>`+UP.a("sl",k);}')
    for fn,k in [('bsCta','bs'),('rocketCta','rk'),('solCta','so')]:
        i=s.index('function '+fn+'(');j=s.index('</svg>`;return a;}',i);assert j-i<4000;s=s[:j]+'</svg>${UP.'+k+'}`;return a;}'+s[j+len('</svg>`;return a;}'):]
    r('${xpCardArt("elements")}</div>','${xpCardArt("elements")}${UP.xp(XP_EL,XP_OR)}</div>',s.count('${xpCardArt("elements")}</div>'))
    # إشارة النجوم (السر الثنائي): تظهر وقت وميضها فقط، في ركن السماء الفارغ بعيدًا عن الاسم
    r('y=Math.max(18,h*.12)','up=document.documentElement.classList.contains("up"),y=up?15:Math.max(18,h*.12)')
    r('const a=.32+((on?.95:.1)-.32)*k','const a=up?(on?.95:.14)*k:.32+((on?.95:.1)-.32)*k')
    r('art.innerHTML=mnArt(m);','art.innerHTML=mnArt(m);UP.moon(art,m);')
    r('orb.innerHTML=mnOrb(m.f);','orb.innerHTML="<g class=\\"old\\">"+mnOrb(m.f)+"</g>"+UP.orb(m.f);')
    r('b.innerHTML=moonSVG({f:t,name:n},26);','b.innerHTML=moonSVG({f:t,name:n},26);UP.mini(b,t,28);')
    r('أُفُقُ الذَّكَاءِ</h1>','أُفُقُ الذَّكَاءِ</h1><span class="up-hz" aria-hidden="true"><i></i><b></b></span>',2)
    r('"200,180,255":"255,255,255"}));draw(0);}','"200,180,255":"255,255,255"}));if(UP.stars)list=UP.stars(cv,list);draw(0);}')
    a='<span class="up-hz" aria-hidden="true">';k=s.rindex(a);s=s[:k]+'<span class="up-hz" aria-hidden="true" style="--dd:${UP.dd()}s">'+s[k+len(a):]
    r('aria-hidden="true">${ICONS[id]||""}</svg>`;}','aria-hidden="true">${ICONS[id]||""}</svg>`+UP.ic(id,size);}')
    r('</body>','<script>'+rd('gw-was.js')+'const GW_JS="%s",GW_CSS="%s";'%(F['lazy/gw-%s.js'][0],F['lazy/gw-%s.css'][0])+rd('boot.js').replace('@SC@',str(SCENE))+'</script></body>')
    # «اسأل أفق» يعرف ما صار، بعد اللحظة فقط
    r('if(kfOn()&&Date.now()<KF_CD&&T("العد التنازلي|','if(document.documentElement.classList.contains("up")&&T("العد التنازلي|العداد التنازلي|(?:^| )(?:ال)?ثقب (?:الاسود )?(?:اللي |الذي )?(?:بلع|ابتلع|اكل) (?:افق|الموقع)|(?:بلع|ابتلع|انبلع) (?:افق|الموقع)|(?:وش|ايش|ماذا|شو) (?:اللي |الذي )?(?:صار|حصل|حدث) (?:في |ل|لـ)?(?:افق|الموقع)|(?:شكل|رسومات) (?:افق|الموقع) الجديد"))return "وصل العدّ إلى الصفر يوم السبت 26 ديسمبر 2026، الساعة 11 مساءً بتوقيت السعودية، فابتلع ثقب أسود الموقع كله، ثم أشرق أفق برسومات جديدة. والمشهد يُعاد من زر «شوف وش صار» أعلى الصفحة الرئيسية.";\n  if(kfOn()&&Date.now()<KF_CD&&T("العد التنازلي|')
    if not SCENE:
        r('وصل العدّ إلى الصفر، فابتلع ثقب أسود الموقع كله، ثم أشرق أفق برسومات جديدة. ومن فاته المشهد يعيده من زر «شوف وش صار» أعلى الصفحة الرئيسية.','وصل العدّ إلى الصفر، فأشرق أفق برسومات جديدة.');r(',"من كان في أفق لحظة الصفر يجد ختمًا في الصفحة الرئيسية: «كنت هنا يوم انبلع أفق»."','');r('أفق بعد الثقب الأسود','أفق الجديد')
        r('فابتلع ثقب أسود الموقع كله، ثم أشرق أفق برسومات جديدة. والمشهد يُعاد من زر «شوف وش صار» أعلى الصفحة الرئيسية.','فأشرق أفق برسومات جديدة.')
    s=s.replace('@UPX@',F['lazy/up-%s.js'][0])
    return live.page(s)
