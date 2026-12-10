# 2.3 صفحة «كسوف الشمس الكلي 2027» (#eclipse). خالد، 10 ديسمبر 2026: «افكار صفحه جديده» ثم «١ سوها في افضل طريقة».
# - الحساب كله في جهاز الزائر من عناصر بيسل التي نشرتها ناسا لهذا الكسوف (فريد إسبيناك، ΔT = 71.7 ثانية)، بالطريقة المعروفة
#   في «الملحق التوضيحي للتقويم الفلكي». قبل كتابة الصفحة طابقناه مع جدول مسار الكسوف في موقع ناسا (67 صفًا من 09:00 إلى
#   11:12 بالتوقيت العالمي): مدة الكلي على خط الوسط بفارق 0.18 ثانية أو أقل، ووقته بفارق 0.18 ثانية، وكل حدود المسار
#   الشمالية والجنوبية صحيحة (على بعد كيلومتر داخلها كلي، وخارجها جزئي). وأعظم كسوف: 10:06:37.8 ومدته 382.5 ثانية
#   (ناسا: 10:06:37.7 و382.6). والتفاصيل في tools/README.md لمن يريد أن يعيد الفحص.
# - المدن من GeoNames (رخصة CC BY 4.0)، ونوع الكسوف في كل مدينة يُحسب في الصفحة لا يُكتب باليد.
# - «أضف إلى تقويمك» بموعد المدينة نفسها. والآيفون لا يقبل إلا ملفًا منشورًا، فيكتب البناء ملفًا لكل مدينة
#   (tools/eclipse.py وtools/calfiles.py)، ويفتحه الزر باسمه (ev.key في calKey).
# - في الرئيسية بطاقة تعدّ إلى الكسوف وتختفي بعده. والصفحة بعد الكسوف تقول إنه مرّ، ولا تدّعي ما رآه الناس.
# - الصفحة بالعربية فقط الآن؛ النسخة الإنجليزية تفتح رئيستها لهذا العنوان كما تفعل مع الصفحات غير المترجمة.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)

DATE='2026-12-10'          # تاريخ الإصدار بتوقيت السعودية
DATE_AR='10 ديسمبر 2026'

# 1) الألوان والتخطيط: بعد آخر سطر من ألوان «إشارة أفق»
L=[l for l in s.split('\n') if l.startswith('@media (max-width:480px){.sg-card{gap:14px;')]
assert len(L)==1,L
CSS=r'''/* 2.3 كسوف 2 أغسطس 2027 (#eclipse): بطاقة الرئيسية بشكل بطاقة «إشارة أفق». وفي الصفحة سماء ترسم الكسوف كما يبدو من المكان
   المختار: تخفت مع ما يختفي من الشمس، وفي الكلي تظهر الهالة والنجوم ولون الغروب في الأفق من كل الجهات */
.ec-sec{padding-bottom:0}
.ec-hcard{display:flex;align-items:center;gap:18px;padding:18px 22px;text-decoration:none;color:var(--sky-fg);border:1px solid var(--sky-line);border-radius:18px;background:radial-gradient(80% 120% at 100% 0%,rgba(255,215,150,.16),transparent 60%),radial-gradient(80% 120% at 0% 100%,rgba(140,80,255,.42),transparent 62%),var(--sky-2)}
.ec-hcard:hover,.ec-hcard:focus-visible{border-color:var(--sky-accent)}
.ec-hcard .kick{color:#ffd796;font-size:.85rem}
.ec-hcard h3{font-family:var(--f-display);font-weight:700;font-size:1.22rem;line-height:1.6;color:var(--sky-fg);margin-top:2px;font-variant-numeric:tabular-nums}
.ec-hcard p{color:var(--sky-muted);font-size:.93rem;line-height:1.8;margin-top:2px}
.ec-hcard .ec-ic{flex:none;width:66px;height:66px}
.ec-live{margin-bottom:20px}
.ec-live .sg-sub b{color:#fff;font-variant-numeric:tabular-nums;white-space:nowrap}
.ec-now{font-family:var(--f-display);font-weight:700;font-size:1.5rem;line-height:1.6;color:#fff;margin-top:6px;font-variant-numeric:tabular-nums}
.ec-pick label{display:block;font-weight:700;margin-bottom:6px}
.ec-pr{display:flex;gap:10px;flex-wrap:wrap}
.ec-pr select{flex:1 1 210px;min-width:0;min-height:46px;padding:8px 14px;border:1px solid var(--line);border-radius:12px;background:var(--surface);color:var(--fg);font:inherit;font-size:1rem}
.ec-pr select:focus-visible,.ec-sim input:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.ec-me{min-height:46px;cursor:pointer;color:var(--fg);font:inherit;font-weight:600}
.ec-me svg{width:18px;height:18px;flex:none}
.ec-priv,.ec-msg{font-size:.86rem;color:var(--muted);margin-top:6px;line-height:1.8}
.ec-msg{color:var(--fg);font-weight:600}
.ec-msg:empty{display:none}
.ec-card{margin-top:18px;border:1px solid var(--line);border-radius:18px;background:var(--surface);padding:20px}
.ec-badge{display:inline-block;padding:3px 13px;border-radius:999px;font-size:.86rem;font-weight:700;background:var(--accent-soft);color:var(--accent)}
.ec-badge.ec-tot{background:#140f33;color:#ffd796;border:1px solid #3b2f72}
.ec-badge.ec-no{background:var(--surface-2);color:var(--muted)}
.ec-k{color:var(--muted);margin-top:12px;font-size:.95rem}
.ec-big{font-family:var(--f-display);font-size:1.3rem;line-height:1.45;margin-top:2px}
.ec-big b{font-size:2.7rem;font-weight:800;font-variant-numeric:tabular-nums}
.ec-lead{margin-top:10px;line-height:1.9}
.ec-tl{list-style:none;margin:16px 0 0;padding:0;border-top:1px solid var(--line)}
.ec-tl li{display:flex;gap:14px;align-items:baseline;padding:10px 0;border-bottom:1px solid var(--line)}
.ec-tl time{flex:none;min-width:6.4em;font-weight:700;font-variant-numeric:tabular-nums;color:var(--accent)}
.ec-tl li.tot time{color:var(--gold)}
.ec-tl div{min-width:0}
.ec-tl b{display:block}
.ec-tl small{display:block;color:var(--muted);font-size:.88rem;line-height:1.8}
.ec-p{font-size:.93rem;color:var(--muted);line-height:1.9;margin-top:10px}
.ec-row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:16px}
.ec-row .btn{min-height:44px;cursor:pointer;font:inherit;font-weight:600}
.ec-row .cal-btn{margin-top:0;min-height:44px}
.ec-sim{margin:22px 0 0}
.ec-sim[hidden],.ec-bar[hidden],.ec-btns .btn[hidden]{display:none}
.ec-sky{border-radius:18px;overflow:hidden;border:1px solid var(--line);line-height:0;background:#0b0822}
.ec-sky svg{display:block;width:100%;height:auto}
.ec-sim figcaption{margin-top:10px;font-weight:700;text-align:center;font-variant-numeric:tabular-nums}
.ec-sim input{display:block;width:100%;min-height:44px;margin:6px 0 0;accent-color:var(--accent);cursor:pointer}
.ec-bar{position:relative;height:6px;border-radius:3px;background:var(--line);margin-top:2px}
.ec-bar i{position:absolute;top:0;bottom:0;inset-inline-start:var(--a,0);width:var(--w,0);min-width:4px;border-radius:3px;background:#ffb938}
.ec-ends{display:flex;justify-content:space-between;gap:10px;font-size:.8rem;color:var(--muted);margin-top:4px;font-variant-numeric:tabular-nums}
.ec-ends span{white-space:nowrap}
.ec-btns{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin-top:12px}
.ec-btns .btn{min-height:44px;cursor:pointer;font:inherit;font-weight:600}
.ec-safe{margin-top:30px;padding:18px 20px;border-radius:16px;border:1px solid var(--warn);background:var(--warn-soft)}
.ec-safe h2{font-size:1.3rem}
.ec-safe ul,.ec-list{margin:10px 0 0;padding-inline-start:20px}
.ec-safe li,.ec-list li{margin:7px 0;line-height:1.9}
.ec-h{font-size:1.4rem;margin-top:32px}
.ec-src{font-size:.88rem;color:var(--muted);margin-top:10px;line-height:1.9}
@media (max-width:480px){.ec-hcard{gap:14px;padding:16px}.ec-hcard .ec-ic{width:54px;height:54px}.ec-card{padding:16px}.ec-big b{font-size:2.3rem}.ec-tl time{min-width:5.9em}.ec-safe{padding:16px}}
'''
rep(L[0]+'\n',L[0]+'\n'+CSS)

# 2) الكود: قبل احتفال «بحر الأحزان»
JS=r'''/* ===== 2.3 كسوف الشمس الكلي، الاثنين 2 أغسطس 2027 (#eclipse) =====
   كل الحساب في جهاز الزائر، من «عناصر بيسل» التي نشرتها ناسا لهذا الكسوف (حسابات فريد إسبيناك، ΔT = 71.7 ثانية)، بالطريقة
   المعروفة في «الملحق التوضيحي للتقويم الفلكي». طابقنا نتائجه مع جدول مسار الكسوف في موقع ناسا: مدة الكلي على خط الوسط بفارق
   0.2 ثانية أو أقل، وحدود المسار بدقة كيلومتر (tools/README.md). t: ساعات من t0 بالتوقيت الديناميكي.
   tools/eclipse.py يقرأ EC وECITY من هنا ويحسب بالخطوات نفسها لملفات التقويم في الآيفون: إن غيّرت الحساب هنا فغيّره هناك */
const EC={t0:10,dT:71.7,day:Date.UTC(2027,7,2),
  x:[-0.01964458,0.54471046,-0.00004438,-0.0000091],y:[0.16006303,-0.21115686,-0.00012167,0.00000369],
  d:[17.76247215,-0.01018139,-0.00000372],m:[328.42248535,15.00209332,0.00001343],
  l1:[0.53059578,0.0000138,-0.00001281],l2:[-0.01546428,0.00001374,-0.00001277],f1:0.00460638,f2:0.00458344};
const ERD=Math.PI/180;
const epv=(a,t)=>a.reduceRight((s,c)=>s*t+c,0),epd=(a,t)=>a.reduceRight((s,c,i)=>i?s*t+i*c:s,0),eAc=x=>Math.acos(Math.max(-1,Math.min(1,x)));
/* الراصد عند مستوى سطح البحر، كما في جداول ناسا */
function eObs(lat,lon){const f=lat*ERD,U=Math.atan(0.99664719*Math.tan(f));return {f,lon,ps:0.99664719*Math.sin(U),pc:Math.cos(U)};}
function eAt(o,t){const x=epv(EC.x,t),y=epv(EC.y,t),d=epv(EC.d,t)*ERD,dd=epd(EC.d,t)*ERD,
  H=(epv(EC.m,t)+o.lon-0.00417807*EC.dT)*ERD,dm=epd(EC.m,t)*ERD,sd=Math.sin(d),cd=Math.cos(d),sH=Math.sin(H),cH=Math.cos(H),
  xi=o.pc*sH,eta=o.ps*cd-o.pc*cH*sd,zeta=o.ps*sd+o.pc*cH*cd,u=x-xi,v=y-eta,a=epd(EC.x,t)-dm*o.pc*cH,b=epd(EC.y,t)-(dm*xi*sd-zeta*dd);
  return {t,u,v,a,b,n2:a*a+b*b,L1:epv(EC.l1,t)-zeta*EC.f1,L2:epv(EC.l2,t)-zeta*EC.f2,sd,cd,sH,cH};}
/* لحظة تلامس: L1 لبداية الكسوف ونهايته، L2 لبداية الكلي ونهايته؛ s=-1 للأولى و+1 للثانية */
function eContact(o,t,k,s){for(let i=0;i<50;i++){const e=eAt(o,t),L=Math.abs(e[k]),n=Math.sqrt(e.n2),q=(e.a*e.v-e.u*e.b)/(n*L);
  if(q*q>1)return NaN;const dt=-(e.u*e.a+e.v*e.b)/e.n2+s*Math.sqrt(1-q*q)*L/n;t+=dt;if(Math.abs(dt)<1e-7)break;}return t;}
const eAlt=(o,e)=>Math.asin(e.sd*Math.sin(o.f)+e.cd*Math.cos(o.f)*e.cH)/ERD;
const eAz=(o,e)=>(Math.atan2(-e.sH*e.cd,e.sd*Math.cos(o.f)-e.cH*Math.sin(o.f)*e.cd)/ERD+360)%360;
/* الكسوف في لحظة: كم يختفي من مساحة قرص الشمس (obsc)، وأين القمر منها: P من الشمال نحو الشرق، وV من جهة فوق الرأس */
function eState(o,t){const e=eAt(o,t),m=Math.hypot(e.u,e.v),L1=e.L1,L2=e.L2,mag=(L1-m)/(L1+L2),k=(L1-L2)/(L1+L2);let ob;
  if(mag<=0)ob=0;else if(m<=Math.abs(L2))ob=L2<0?1:k*k;
  else{const c=eAc((L1*L1+L2*L2-2*m*m)/(L1*L1-L2*L2)),b=eAc((L1*L2+m*m)/m/(L1+L2));ob=((k*k*(Math.PI-b-c)+b)-k*Math.sin(c))/Math.PI;}
  const P=Math.atan2(e.u,e.v),q=Math.atan2(e.sH,Math.tan(o.f)*e.cd-e.sd*e.cH);
  return {t,m,mag,ratio:k,obsc:Math.min(1,Math.max(0,ob)),tot:L2<0&&m<-L2,V:P-q,alt:eAlt(o,e),az:eAz(o,e),L1,L2};}
/* ظروف الكسوف في موقع: type 0 لا كسوف، 1 جزئي، 3 كلي؛ وt1..t4 أوقات التلامس، وtMax الذروة */
function eLocal(lat,lon){const o=eObs(lat,lon);let t=0;
  for(let i=0;i<50;i++){const e=eAt(o,t),dt=-(e.u*e.a+e.v*e.b)/e.n2;t+=dt;if(Math.abs(dt)<1e-7)break;}
  const mx=eState(o,t),n=Math.sqrt(eAt(o,t).n2),r={o,tMax:t,max:mx,type:mx.mag<=0?0:mx.tot?3:1};
  if(r.type){r.t1=eContact(o,t-mx.L1/n,"L1",-1);r.t4=eContact(o,t+mx.L1/n,"L1",1);
    if(r.type===3){const w=-mx.L2/n;r.t2=eContact(o,t-w,"L2",-1);r.t3=eContact(o,t+w,"L2",1);}
    r.alt1=eAlt(o,eAt(o,r.t1));r.alt4=eAlt(o,eAt(o,r.t4));}
  return r;}
const eMs=t=>EC.day+(EC.t0+t-EC.dT/3600)*36e5;
/* المسافة على الأرض (كرة نصف قطرها 6371 كم) واتجاهها، والانتقال من نقطة مسافةً في اتجاه */
function eDist(a,b){const f1=a[0]*ERD,f2=b[0]*ERD,h=Math.sin((f2-f1)/2)**2+Math.cos(f1)*Math.cos(f2)*Math.sin((b[1]-a[1])*ERD/2)**2;return 12742*Math.asin(Math.min(1,Math.sqrt(h)));}
function eBear(a,b){const f1=a[0]*ERD,f2=b[0]*ERD,dl=(b[1]-a[1])*ERD;return (Math.atan2(Math.sin(dl)*Math.cos(f2),Math.cos(f1)*Math.sin(f2)-Math.sin(f1)*Math.cos(f2)*Math.cos(dl))/ERD+360)%360;}
function eMove(p,km,brg){const d=km/6371,b=brg*ERD,f1=p[0]*ERD,f2=Math.asin(Math.sin(f1)*Math.cos(d)+Math.cos(f1)*Math.sin(d)*Math.cos(b));
  return [f2/ERD,p[1]+Math.atan2(Math.sin(b)*Math.sin(d)*Math.cos(f1),Math.cos(d)-Math.sin(f1)*Math.sin(f2))/ERD];}
/* لحظة الذروة في نقطة: بعدها عن محور ظل القمر (m)، وعن حافة الظل الكلي (g: موجب خارج المسار) */
function eMid(p){const o=eObs(p[0],p[1]);let t=0;for(let i=0;i<40;i++){const e=eAt(o,t),dt=-(e.u*e.a+e.v*e.b)/e.n2;t+=dt;if(Math.abs(dt)<1e-7)break;}
  const e=eAt(o,t),m=Math.hypot(e.u,e.v);return {m,g:m-Math.abs(e.L2)};}
/* أقرب نقطة على حافة مسار الكلي: نمشي مع الانحدار حتى نعبرها، ثم نضيّق بالتنصيف على الخط نفسه */
function eEdge(p0){const inn=eMid(p0).g<0,h=2;let p=p0.slice();
  for(let i=0;i<30;i++){const f=eMid(p).g;if(inn?f>0:f<0)break;
    const gn=(eMid(eMove(p,h,0)).g-f)/h,ge=(eMid(eMove(p,h,90)).g-f)/h,gl=Math.hypot(gn,ge);if(!gl)break;
    p=eMove(p,Math.min(800,Math.abs(f)/gl+0.5),(Math.atan2(inn?ge:-ge,inn?gn:-gn)/ERD+360)%360);}
  const brg=eBear(p0,p);let lo=0,hi=eDist(p0,p);
  for(let i=0;i<40&&hi-lo>0.05;i++){const md=(lo+hi)/2;if((eMid(eMove(p0,md,brg)).g<0)===inn)lo=md;else hi=md;}
  return {km:hi,brg};}
/* أقرب نقطة على خط وسط المسار، حيث الكلي أطول */
function eCentre(p0){let p=p0.slice();const h=2;
  for(let i=0;i<25;i++){const f=eMid(p).m;if(f<2e-4)break;
    const gn=(eMid(eMove(p,h,0)).m-f)/h,ge=(eMid(eMove(p,h,90)).m-f)/h,gl=Math.hypot(gn,ge);if(!gl)break;
    p=eMove(p,Math.min(800,f/gl),(Math.atan2(-ge,-gn)/ERD+360)%360);}
  return {p,km:eDist(p0,p),brg:eBear(p0,p)};}
/* المدن: الاسم وإحداثيات وسطها من GeoNames. هل الكسوف فيها كلي أو جزئي تحسبه الصفحة. ويُكتب لكل مدينة ملف تقويم باسم
   إحداثياتها (ecKey)، فلا تضع مدينتين بالإحداثيات نفسها حتى منزلتين بعد الفاصلة */
const ECITY=[["جدة",21.49012,39.18624],["مكة المكرمة",21.42664,39.82563],["الطائف",21.27028,40.41583],["الهدا",21.35903,40.2803],["الشفا",21.07268,40.31842],
  ["الجموم",21.61951,39.69659],["خليص",22.15553,39.32015],["ثول",22.28272,39.11245],["مدينة الملك عبدالله الاقتصادية",22.44633,39.12455],["الليث",20.14804,40.27224],
  ["الباحة",20.01288,41.46767],["بلجرشي",19.85944,41.55722],["المندق",20.1588,41.28337],["أبها",18.21639,42.50528],["خميس مشيط",18.3,42.73333],
  ["النماص",19.14547,42.12009],["بارق",18.92966,41.92953],["المجاردة",19.132,41.924],["سبت العلايا",19.5773,41.96357],["سراة عبيدة",18.089,43.132],
  ["جازان",16.88917,42.55111],["صبيا",17.1495,42.62537],["أبو عريش",16.96887,42.83251],["صامطة",16.59601,42.94435],["ضمد",17.10426,42.78155],
  ["فيفاء",17.2806,43.13735],["الدرب",17.72285,42.25261],["نجران",17.49326,44.12766],["حبونا",17.84722,44.02081],
  ["الرياض",24.68773,46.72185],["الخرج",24.15541,47.33457],["الدوادمي",24.50772,44.39237],["عفيف",23.9065,42.91724],["الزلفي",26.29945,44.81542],
  ["المجمعة",25.91097,45.35665],["السليل",20.46067,45.57792],["المدينة المنورة",24.46861,39.61417],["ينبع",24.08954,38.0618],["بدر",23.78292,38.79047],
  ["رابغ",22.79856,39.03493],["مهد الذهب",23.49966,40.88408],["العلا",26.60853,37.92316],["بيشة",20.00054,42.6052],["تثليث",19.53185,43.51972],
  ["رنية",21.2504,42.84751],["الخرمة",21.91149,42.03092],["تربة",21.21406,41.6331],["تبوك",28.3998,36.57151],["أملج",25.02126,37.2685],
  ["الوجه",26.23094,36.46492],["ضباء",27.35134,35.69014],["تيماء",27.62233,38.53882],["حائل",27.52188,41.69073],["بريدة",26.32599,43.97497],
  ["عنيزة",26.1,44.0],["الرس",25.86944,43.4973],["سكاكا",29.96974,40.20641],["القريات",31.33176,37.34282],["طريف",31.672,38.663],
  ["عرعر",30.97531,41.03808],["حفر الباطن",28.43279,45.97077],["الدمام",26.43442,50.10326],["الخبر",26.27944,50.20833],["الظهران",26.28864,50.11396],
  ["القطيف",26.56542,50.0089],["الجبيل",27.0174,49.62251],["الأحساء (الهفوف)",25.36467,49.58764],["الخفجي",28.43905,48.49132]];
let ecTypes=null,ecJ0=null;
const ecType=i=>(ecTypes||(ecTypes=ECITY.map(c=>eLocal(c[1],c[2]).type)))[i];
const ecJed=()=>ecJ0||(ecJ0=eLocal(ECITY[0][1],ECITY[0][2]));
const EC_DIR=["الشمال","الشمال الشرقي","الشرق","الجنوب الشرقي","الجنوب","الجنوب الغربي","الغرب","الشمال الغربي"],ecDir=b=>EC_DIR[Math.round(b/45)%8];
const ecKm=k=>k<10?Math.max(1,Math.round(k)):k<100?Math.round(k):Math.round(k/10)*10;
const ecPct=r=>Math.floor(r.max.obsc*1000)/10;
const EC_DAY="الاثنين 2 أغسطس 2027",EC_END=Date.UTC(2027,7,2,13);
const ecKey=(lat,lon)=>"ecl-"+Math.round(lat*100)+"-"+Math.round(lon*100);
const ecIn=s=>s.me?"في موقعك":"في "+s.n;
const ecOk=r=>!!r.type&&Math.max(r.max.alt,r.alt1,r.alt4)>0;
const ecIOS=()=>/iPhone|iPad|iPod/.test(navigator.userAgent)||(/Macintosh/.test(navigator.userAgent)&&navigator.maxTouchPoints>1);
/* حدث التقويم للمكان المختار. tools/eclipse.py يكتب الكلمات نفسها في ملفات الآيفون (cal/ecl-…)، وflows.js يقارن بينهما */
function ecEvent(s,r){const C=t=>sgClock(eMs(t)),inS=ecIn(s);
  return {t:"كسوف الشمس "+inS,d:new Date(eMs(r.t1)),mins:Math.ceil((r.t4-r.t1)*60),hash:"#eclipse",key:s.me?"":ecKey(s.lat,s.lon),
    note:(r.type===3?`كسوف كلي ${inS} لمدة ${sgDur(Math.round((r.t3-r.t2)*3600))}، من ${C(r.t2)} إلى ${C(r.t3)}.`
      :`كسوف جزئي ${inS}: يختفي ${ecPct(r)}% من الشمس في الذروة ${C(r.tMax)}.`)+` يبدأ ${C(r.t1)} وينتهي ${C(r.t4)} بتوقيت السعودية. لا تنظر إلى الشمس إلا بنظارة كسوف معتمدة.`};}
const EC_ICON='<svg class="ec-ic" viewBox="0 0 66 66" aria-hidden="true"><defs><radialGradient id="ec-hg"><stop offset=".44" stop-color="#fff8e1"/><stop offset=".6" stop-color="#ffd796" stop-opacity=".5"/><stop offset="1" stop-color="#ffd796" stop-opacity="0"/></radialGradient></defs><circle cx="33" cy="33" r="33" fill="url(#ec-hg)"/><circle cx="33" cy="33" r="15" fill="#07050f"/></svg>';
const EC_PIN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.1-7-11.5a7 7 0 0 1 14 0C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>';
/* مصادر الصفحة، ويقرؤها فحص الروابط الأسبوعي (tools/linkcheck.py) */
const ECSRC={"be":["https://eclipse.gsfc.nasa.gov/SEbeselm/SEbeselm2001/SE2027Aug02Tbeselm.html","ناسا: عناصر بيسل لهذا الكسوف"],
 "pa":["https://eclipse.gsfc.nasa.gov/SEpath/SEpath2001/SE2027Aug02Tpath.html","ناسا: جدول مسار الكسوف"],
 "sa":["https://eclipse.gsfc.nasa.gov/SEsaros/SEsaros136.html","ناسا: كسوفات عائلة ساروس 136"],
 "sf":["https://science.nasa.gov/eclipses/safety/","ناسا: سلامة مشاهدة الكسوف"],
 "wx":["https://science.nasa.gov/eclipses/future-eclipses/eclipse-2024/what-to-expect/","ناسا: ماذا ترى في الكسوف الكلي"],
 "gn":["https://www.geonames.org/","GeoNames: إحداثيات المدن"]};
const ecSrc=keys=>`<span class="sg-src">${keys.length>1?"المصادر":"المصدر"}: ${keys.map(k=>`<a class="src-link" href="${ECSRC[k][0]}" target="_blank" rel="noopener noreferrer">${ECSRC[k][1]}</a>`).join("، ")}</span>`;
/* الحالة: المكان المختار ونتيجته، وموقع الزائر إن طلبه، وموضع الرسم (0..1)، والتشغيل، وهل يتبع الرسم الوقت الحقيقي يوم الكسوف */
let ecSel=null,ecR=null,ecMeP=null,ecPos=0,ecPlay=false,ecFollow=false,ecMode="",ecSec=-1,ecLast=0;
function renderEclipse(){
  setNav("");
  const past=Date.now()>EC_END;
  view.innerHTML=`
  <section class="page-head"><div class="wrap"><h1>كسوف الشمس الكلي 2027</h1><p class="muted">${past
    ?`يوم ${EC_DAY} مرّ ظل القمر فوق غرب السعودية وجنوبها: كان الكسوف كليًا في جدة ومكة والطائف والباحة وأبها وجازان ونجران، وجزئيًا في بقية المملكة. اختر مدينتك لترى كيف بدا في سمائها.`
    :`يوم ${EC_DAY} يمر ظل القمر فوق غرب السعودية وجنوبها، فيصير النهار كالليل دقائق في جدة ومكة والطائف والباحة وأبها وجازان ونجران، وترى بقية المملكة كسوفًا جزئيًا. اختر مدينتك لترى ما سيحدث في سمائها بالضبط.`}</p></div></section>
  <section class="sec"><div class="wrap narrow">
    <div class="sg-live ec-live" id="ec-live"></div>
    <div class="ec-pick">
      <label for="ec-city">مدينتك</label>
      <div class="ec-pr"><select id="ec-city"></select><button class="btn btn-line ec-me" id="ec-me" type="button">${EC_PIN}<span>موقعي</span></button></div>
      <p class="ec-msg" id="ec-msg" role="status"></p>
      <p class="ec-priv">لم تجد مدينتك؟ اضغط «موقعي». كل شيء يُحسب في جهازك، ولا يُرسل موقعك إلى أحد.</p>
    </div>
    <div id="ec-res"></div>
    <figure class="ec-sim" id="ec-sim">
      <div class="ec-sky"><svg viewBox="0 0 360 230" role="img" aria-labelledby="ec-cap">
        <defs>
          <linearGradient id="ec-sg" x1="0" y1="0" x2="0" y2="1"><stop id="ec-s1" offset="0"/><stop id="ec-s2" offset="1"/></linearGradient>
          <linearGradient id="ec-hz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a4d" stop-opacity="0"/><stop offset="1" stop-color="#ff8a3d" stop-opacity=".65"/></linearGradient>
          <radialGradient id="ec-gl"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".5" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
          <radialGradient id="ec-cg"><stop offset=".4" stop-color="#fff" stop-opacity=".95"/><stop offset=".52" stop-color="#eef1ff" stop-opacity=".55"/><stop offset=".72" stop-color="#d3dbff" stop-opacity=".16"/><stop offset="1" stop-color="#d3dbff" stop-opacity="0"/></radialGradient>
          <radialGradient id="ec-sd"><stop offset=".55" stop-color="#fffdf4"/><stop offset="1" stop-color="#ffe49a"/></radialGradient>
        </defs>
        <rect width="360" height="230" fill="url(#ec-sg)"/>
        <rect id="ec-hzr" y="140" width="360" height="90" fill="url(#ec-hz)" opacity="0"/>
        <g id="ec-st" fill="#fff" opacity="0"><circle cx="38" cy="36" r="1.6"/><circle cx="302" cy="50" r="2.3"/><circle cx="322" cy="176" r="1.4"/><circle cx="58" cy="184" r="1.9"/><circle cx="96" cy="74" r="1.2"/><circle cx="252" cy="22" r="1.3"/><circle cx="140" cy="206" r="1.1"/></g>
        <circle id="ec-gw" cx="180" cy="115" r="108" fill="url(#ec-gl)"/>
        <g id="ec-co" opacity="0"><circle cx="180" cy="115" r="124" fill="url(#ec-cg)"/><ellipse cx="180" cy="115" rx="132" ry="12" fill="url(#ec-cg)" opacity=".7" transform="rotate(18 180 115)"/><ellipse cx="180" cy="115" rx="118" ry="10" fill="url(#ec-cg)" opacity=".6" transform="rotate(-38 180 115)"/><ellipse cx="180" cy="115" rx="104" ry="9" fill="url(#ec-cg)" opacity=".55" transform="rotate(96 180 115)"/></g>
        <circle cx="180" cy="115" r="50" fill="url(#ec-sd)"/>
        <circle id="ec-mn" cx="180" cy="115" r="53" stroke-width="1.2"/>
        <g id="ec-dr" opacity="0"><circle r="16" fill="url(#ec-gl)"/><circle r="3.6" fill="#fff"/></g>
      </svg></div>
      <figcaption id="ec-cap"></figcaption>
      <input type="range" id="ec-t" min="0" max="1000" step="1" aria-label="وقت الكسوف">
      <div class="ec-bar" id="ec-bar" aria-hidden="true"><i></i></div>
      <div class="ec-ends"><span id="ec-e1"></span><span id="ec-e4"></span></div>
      <div class="ec-btns"><button class="btn btn-accent" id="ec-play" type="button">شاهد الكسوف كاملًا</button><button class="btn btn-line" id="ec-mx" type="button">الذروة</button><button class="btn btn-line" id="ec-nw" type="button" hidden>الآن</button></div>
      <p class="ec-p">حرّك الشريط لترى الشمس كما ستبدو من المكان الذي اخترته، وأعلى الرسم هو جهة فوق رأسك. الرسم للتوضيح: لا تنظر إلى الشمس الحقيقية بلا نظارة كسوف.</p>
    </figure>
    <section class="ec-safe" aria-labelledby="ec-sfh">
      <h2 id="ec-sfh">احمِ عينيك</h2>
      <ul>
        <li><b>لا تنظر إلى الشمس بعينك المجردة</b> ولا لحظة، إلا في دقائق الكسوف الكلي نفسها حين تختفي الشمس كلها. وفي الكسوف الجزئي لا تنظر إليها بلا نظارة أبدًا، حتى لو اختفى معظمها.</li>
        <li><b>نظارة الكسوف ليست نظارة شمسية:</b> النظارة الشمسية العادية لا تحمي عينك مهما كانت داكنة. استعمل نظارة كسوف مطابقة للمعيار الدولي <span dir="ltr">ISO 12312-2</span>، وافحصها قبل استعمالها، وارمها إن كانت مخدوشة أو ممزقة، وراقب الأطفال وهم يستعملونها.</li>
        <li><b>لا تنظر عبر كاميرا أو منظار أو تلسكوب</b> إلا بمرشح شمسي خاص مثبت في مقدمته، واستشر فلكيًا قبل ذلك. ولا تنظر عبرها وأنت تلبس نظارة الكسوف: الأشعة المركزة تحرق النظارة وتؤذي العين.</li>
        <li><b>في الكسوف الكلي فقط:</b> حين لا ترى أي جزء من الشمس عبر نظارة الكسوف، يمكنك أن تنزعها وتنظر إلى الهالة بعينك. ومع أول ضوء يعود من الشمس، أعدها فورًا.</li>
        <li><b>بلا نظارة؟</b> اثقب بطاقة ثقبًا صغيرًا، وأعطِ الشمس ظهرك، فترى صورة الشمس على الأرض أو على ورقة. ولا تنظر إلى الشمس من الثقب.</li>
        <li>ستقضي وقتًا طويلًا تحت شمس الظهيرة: استعمل واقي الشمس والقبعة.</li>
      </ul>
      <p class="ec-src">${ecSrc(["sf"])}</p>
    </section>
    <h2 class="ec-h">ماذا سترى في دقائق الكسوف الكلي؟</h2>
    <ul class="ec-list">
      <li>يظلم الجو كأنه الفجر أو الغروب، وقد ترى بعض النجوم والكواكب اللامعة، ولون الغروب في الأفق من كل الجهات.</li>
      <li>قبيل الكلي تتقطع آخر أشعة الشمس عند حافة القمر الوعرة إلى حبات من الضوء («حبات بيلي»)، ثم تبقى نقطة لامعة واحدة كفص الخاتم: «الخاتم الماسي». وما زالت النظارة واجبة حتى تختفي.</li>
      <li>تظهر هالة الشمس بيضاء حول القمر الأسود، وقد ترى عند حافته حلقة وردية رفيعة ونتوءات وردية.</li>
      <li>تنخفض الحرارة، وكثيرًا ما يسود هدوء غريب. وقبل الكلي وبعده بقليل قد ترى «أشرطة الظل»: خطوطًا باهتة سريعة على الأرض والجدران.</li>
    </ul>
    <p class="ec-src">${ecSrc(["wx"])}</p>
    <h2 class="ec-h">عن هذا الكسوف</h2>
    <ul class="ec-list">
      <li>أطول كسوف كلي فيه 6 دقائق و23 ثانية، في مصر غرب نهر النيل بين أسيوط وسوهاج.</li>
      <li>عرض مسار الكسوف الكلي عند منتصفه نحو 258 كم. ويمر ظل القمر من المحيط الأطلسي عبر جنوب إسبانيا وشمال أفريقيا ومصر، ثم البحر الأحمر والسعودية واليمن والصومال، حتى المحيط الهندي.</li>
      <li>هو من عائلة «ساروس 136»: كسوفات متشابهة تعود كل 18 سنة و11 يومًا. قبله كسوف 22 يوليو 2009، وأطول كلي فيه 6 دقائق و39 ثانية، وبعده كسوف 12 أغسطس 2045.</li>
    </ul>
    <p class="ec-src">${ecSrc(["be","pa","sa"])}</p>
    <details class="sg-how"><summary>كيف حسبنا الأوقات؟</summary>
      <p>حسبنا كل شيء في جهازك من «عناصر بيسل» لهذا الكسوف، وهي معادلات نشرتها ناسا تصف حركة ظل القمر على الأرض ساعةً بساعة. وقبل نشر الصفحة طابقنا نتائجنا مع جدول مسار الكسوف الرسمي في موقع ناسا: مدة الكسوف الكلي على خط وسط المسار بفارق 0.2 ثانية أو أقل، وحدود المسار بدقة نحو كيلومتر.</p>
      <p>الأوقات بتوقيت السعودية، لوسط كل مدينة عند مستوى سطح البحر. ولا تدخل في الحساب جبال القمر ووديانه على حافته، فقد تختلف الأوقات الحقيقية ثواني قليلة، وأكثر قليلًا قرب حافة المسار. وفي المدن الكبيرة تختلف المدة من حي إلى حي، فاضغط «موقعي» لدقة أكبر. أما رؤية الكسوف نفسه فتعتمد على صفاء الجو يومها.</p>
      <p>إحداثيات المدن من GeoNames. وحسابات الكسوف لفريد إسبيناك في ناسا: <span dir="ltr" lang="en">Eclipse Predictions by Fred Espenak, NASA's GSFC</span>.</p>
      <p class="ec-src">${ecSrc(["be","pa","gn"])}</p>
    </details>
  </div></section>`;
  const sel=$("#ec-city");
  [["يُرى فيها كليًا",3],["يُرى فيها جزئيًا",1]].forEach(([lab,ty])=>{const g=el("optgroup");g.label=lab;
    ECITY.map((c,i)=>[c[0],i]).filter(([,i])=>ecType(i)===ty).sort((a,b)=>a[0].localeCompare(b[0],"ar")).forEach(([n,i])=>{const o=el("option",null,n);o.value=String(i);g.append(o);});
    if(g.children.length)sel.append(g);});
  let i=ECITY.findIndex(c=>c[0]===store.get("ufuq-ecl",""));if(i<0)i=0;sel.value=String(i);
  sel.onchange=()=>{$("#ec-msg").textContent="";if(sel.value==="me"){if(ecMeP)ecSet(ecMeP);return;}
    const c=ECITY[+sel.value];store.set("ufuq-ecl",c[0]);ecSet({n:c[0],lat:c[1],lon:c[2]});};
  $("#ec-me").onclick=ecMe;
  const rng=$("#ec-t");rng.oninput=()=>{ecPlay=false;ecFollow=false;ecDraw(+rng.value/1000);ecTimer(1000);ecBtns();};
  $("#ec-play").onclick=()=>{if(ecPlay){ecPlay=false;ecTimer(1000);ecBtns();return;}ecFollow=false;if(ecPos>=0.999)ecPos=0;ecPlay=true;ecLast=performance.now();ecBtns();ecTimer(40);};
  $("#ec-mx").onclick=()=>{ecPlay=false;ecFollow=false;ecDraw((ecR.tMax-ecR.t1)/(ecR.t4-ecR.t1));ecTimer(1000);ecBtns();};
  $("#ec-nw").onclick=()=>{ecPlay=false;ecFollow=true;ecTimer(1000);ecTick(true);ecBtns();};
  ecMeP=null;ecSet({n:ECITY[i][0],lat:ECITY[i][1],lon:ECITY[i][2]});
}
function ecTimer(ms){clearInterval(toolTimer);toolTimer=setInterval(ecTick,ms);}
/* «موقعي»: يُسأل الزائر مرة، ولا يُحفظ الموقع ولا يُرسل */
function ecMe(){const b=$("#ec-me"),msg=$("#ec-msg"),sel=$("#ec-city");
  if(!navigator.geolocation){msg.textContent="جهازك لا يتيح تحديد الموقع. اختر أقرب مدينة من القائمة.";return;}
  b.disabled=true;msg.textContent="نحدد موقعك…";
  navigator.geolocation.getCurrentPosition(p=>{if(!$("#ec-res"))return;b.disabled=false;msg.textContent="";
      ecMeP={n:"موقعك",lat:p.coords.latitude,lon:p.coords.longitude,me:true};
      let o=sel.querySelector('option[value="me"]');if(!o){o=el("option",null,"موقعي");o.value="me";sel.prepend(o);}
      sel.value="me";ecSet(ecMeP);},
    e=>{if(!$("#ec-res"))return;b.disabled=false;
      msg.textContent=e&&e.code===1?"لم تسمح بتحديد موقعك. اختر أقرب مدينة من القائمة.":"تعذّر تحديد موقعك الآن. اختر أقرب مدينة من القائمة.";},
    {enableHighAccuracy:false,timeout:15000,maximumAge:600000});}
function ecSet(s){ecSel=s;ecR=eLocal(s.lat,s.lon);ecPlay=false;ecFollow=false;ecMode="";ecSec=-1;ecRes();
  const r=ecR,ok=ecOk(r);$("#ec-sim").hidden=!ok;
  if(ok){const bar=$("#ec-bar"),L=r.t4-r.t1;bar.hidden=r.type!==3;
    if(r.type===3){bar.style.setProperty("--a",((r.t2-r.t1)/L*100).toFixed(2)+"%");bar.style.setProperty("--w",((r.t3-r.t2)/L*100).toFixed(2)+"%");}
    $("#ec-e1").textContent="البداية "+sgClock(eMs(r.t1));$("#ec-e4").textContent="النهاية "+sgClock(eMs(r.t4));
    ecDraw((r.tMax-r.t1)/L);}
  ecTick(true);ecTimer(1000);ecBtns();}
function ecRes(){const box=$("#ec-res"),r=ecR,s=ecSel,inS=ecIn(s),nm=s.me?"موقعك":s.n;
  if(!ecOk(r)){box.innerHTML=`<div class="ec-card"><span class="ec-badge ec-no">لا يُرى</span><p class="ec-lead">${r.type?"يحدث الكسوف والشمس تحت الأفق "+inS+"، فلا يُرى من هناك.":"لا يصل ظل القمر إلى هذا المكان، فلا يُرى منه هذا الكسوف."}</p></div>`;return;}
  const tot=r.type===3,pc=ecPct(r),C=t=>sgClock(eMs(t));
  const T=(t,b,n,cls)=>`<li${cls?` class="${cls}"`:""}><time>${C(t)}</time><div><b>${b}</b><small>${n}</small></div></li>`;
  const tl=[T(r.t1,"بداية الكسوف","يلمس القمر حافة الشمس.")];
  if(tot)tl.push(T(r.t2,"بداية الكسوف الكلي","تختفي الشمس كلها وتظهر هالتها. الآن فقط يمكنك النظر بلا نظارة.","tot"));
  tl.push(T(r.tMax,"الذروة",tot?"منتصف الكسوف الكلي.":"يختفي أكبر جزء من الشمس: "+pct(pc)+"."));
  if(tot)tl.push(T(r.t3,"نهاية الكسوف الكلي","يعود أول ضوء من الشمس: أعد نظارتك فورًا.","tot"));
  tl.push(T(r.t4,"نهاية الكسوف","يغادر القمر قرص الشمس."));
  const notes=[],here=[s.lat,s.lon],e=eEdge(here);
  if(tot){notes.push(e.km<25?`${nm} قرب حافة مسار الكسوف الكلي، على بعد نحو ${ecKm(e.km)} كم منها، فالكلي هناك أقصر، والأوقات قرب الحافة أقل دقة.`:`${nm} داخل مسار الكسوف الكلي، على بعد نحو ${ecKm(e.km)} كم من أقرب حافة له.`);
    const c=eCentre(here);if(c.km>=5){const rc=eLocal(c.p[0],c.p[1]);if(rc.type===3)notes.push(`وعلى خط وسط المسار، على بعد نحو ${ecKm(c.km)} كم جهة ${ecDir(c.brg)}، يطول الكلي إلى ${sgDur(Math.round((rc.t3-rc.t2)*3600))}.`);}}
  else{notes.push(e.km<1?`${nm} على حافة مسار الكسوف الكلي تقريبًا.`:`${nm} خارج مسار الكسوف الكلي، وأقرب نقطة منه على بعد نحو ${ecKm(e.km)} كم جهة ${ecDir(e.brg)}.`);
    let best=null;ECITY.forEach((c,i)=>{if(ecType(i)!==3)return;const d=eDist(here,[c[1],c[2]]);if(!best||d<best[1])best=[c[0],d];});
    if(best&&best[1]<1500)notes.push(`وأقرب مدينة في القائمة يُرى فيها كليًا: ${best[0]}، على بعد نحو ${ecKm(best[1])} كم.`);}
  const alt=Math.round(r.max.alt),sun=`في الذروة تكون الشمس على ارتفاع ${alt}° فوق الأفق، جهة ${ecDir(r.max.az)}${alt>=65?"، أي عالية قريبة من فوق رأسك":""}.`
    +(r.alt1<0?" ويبدأ الكسوف قبل شروق الشمس هناك.":"")+(r.alt4<0?" وتغرب الشمس هناك قبل أن ينتهي الكسوف.":"");
  box.innerHTML=`<div class="ec-card">
    <span class="ec-badge${tot?" ec-tot":""}">${tot?"كسوف كلي":"كسوف جزئي"}</span>
    ${tot?`<p class="ec-k">مدة الكسوف الكلي ${inS}</p><p class="ec-big">${sgDur(Math.round((r.t3-r.t2)*3600)).replace(/(\d+)/g,"<b>$1</b>")}</p>`
      :`<p class="ec-k">يختفي من قرص الشمس ${inS}</p><p class="ec-big"><b>${pct(pc)}</b></p>`}
    <ol class="ec-tl">${tl.join("")}</ol>
    <p class="ec-p">يستمر الكسوف من بدايته إلى نهايته ${sgDur((r.t4-r.t1)*3600)}. ${sun}</p>
    <p class="ec-p">${notes.join(" ")}</p>
    <div class="ec-row" id="ec-row"></div></div>`;
  const row=$("#ec-row"),sh=el("button","btn btn-accent","شارك النتيجة");sh.type="button";sh.onclick=ecShare;row.append(sh);
  if(eMs(r.t1)>Date.now()){if(s.me&&ecIOS())row.after(el("p","ec-p","لتضيفه إلى تقويم الآيفون، اختر مدينتك من القائمة."));else row.append(calBtn(ecEvent(s,r)));}
}
async function ecShare(){const r=ecR,s=ecSel,url=SITE+"#eclipse",inS=s.me?"في موقعي":"في "+s.n,C=t=>sgClock(eMs(t)),past=ecOk(r)&&Date.now()>eMs(r.t4);
  const text=(!ecOk(r)?`كسوف الشمس الكلي يوم ${EC_DAY} فوق جدة ومكة والطائف والباحة وأبها وجازان ونجران.`
    :r.type===3?`${inS} ${past?"كان":"يُرى"} كسوف الشمس يوم ${EC_DAY} كليًا لمدة ${sgDur(Math.round((r.t3-r.t2)*3600))}، من الساعة ${C(r.t2)} بتوقيت السعودية.`
    :`${inS} ${past?"اختفى":"يختفي"} ${ecPct(r)}% من الشمس في كسوف ${EC_DAY}، وذروته الساعة ${C(r.tMax)} بتوقيت السعودية.`)+" احسبه لمدينتك في «أفق الذكاء»:";
  if(navigator.share){try{await navigator.share({title:"كسوف "+EC_DAY,text,url});return;}catch(e){if(e&&e.name==="AbortError")return;}}
  try{await navigator.clipboard.writeText(text+" "+url);toast("نسخنا النتيجة، الصقها حيث تريد.");}catch(_){toast("تعذّر النسخ.");}}
function ecBtns(){const p=$("#ec-play");if(!p)return;const r=ecR,now=Date.now(),live=ecOk(r)&&now>=eMs(r.t1)&&now<=eMs(r.t4);
  p.textContent=ecPlay?"أوقف":"شاهد الكسوف كاملًا";p.hidden=matchMedia("(prefers-reduced-motion: reduce)").matches;$("#ec-nw").hidden=!live||ecFollow;}
/* يتكرر كل ثانية، وكل 40 جزءًا من الألف منها في أثناء «شاهد الكسوف كاملًا»: العدّ إلى الكسوف، ويوم الكسوف يتبع الرسم الوقت الحقيقي.
   التشغيل 900 ضعف السرعة الحقيقية، و50 ضعفًا قرب الكلي (40 ثانية قبله وبعده) */
function ecTick(force){const box=$("#ec-live");if(!box){clearInterval(toolTimer);return;}
  const r=ecR,ok=ecOk(r),J=ok?r:ecJed(),inS=ok?ecIn(ecSel):"في جدة",now=Date.now(),a=eMs(J.t1),b=eMs(J.t4),
    mode=now<a?"wait":now<=b?"now":"done",sec=Math.floor(now/1000);
  if(ecPlay&&ok){const pn=performance.now(),dt=Math.min(.25,Math.max(0,(pn-ecLast)/1000)),t=r.t1+ecPos*(r.t4-r.t1),
      near=r.type===3&&t>r.t2-40/3600&&t<r.t3+40/3600,nx=ecPos+dt*(near?50:900)/3600/(r.t4-r.t1);ecLast=pn;
    if(nx>=1){ecPlay=false;ecDraw(1);ecTimer(1000);ecBtns();}else ecDraw(nx);}
  if(mode!==ecMode){ecMode=mode;force=true;
    box.innerHTML=mode==="wait"
      ?`<span class="kick">يبدأ الكسوف ${inS} بعد</span><div class="sg-cd"><div><b id="ec-d"></b><span>يوم</span></div><div><b id="ec-h"></b><span>ساعة</span></div><div><b id="ec-mi"></b><span>دقيقة</span></div><div><b id="ec-se"></b><span>ثانية</span></div></div><p class="sg-sub">يوم ${EC_DAY}، الساعة <b>${sgClock(a)}</b> بتوقيت السعودية</p>`
      :mode==="now"?`<span class="kick">الكسوف يحدث الآن ${inS}</span><p class="ec-now" id="ec-nt"></p><p class="sg-sub" id="ec-ns"></p>`
      :`<span class="kick">كسوف ${EC_DAY}</span><p class="ec-now">مرّ هذا الكسوف</p><p class="sg-sub">بدأ ${inS} الساعة <b>${sgClock(a)}</b>، وانتهى الساعة <b>${sgClock(b)}</b> بتوقيت السعودية.${ok?" وما زال الرسم أدناه يريك كيف بدا من هناك.":""}</p>`;
    if(mode==="now"&&ok&&!ecPlay)ecFollow=true;
    ecBtns();}
  if(ecFollow&&mode==="now"&&ok&&!ecPlay)ecDraw((now-a)/(b-a));
  if(!force&&sec===ecSec)return;ecSec=sec;
  const two=n=>String(n).padStart(2,"0");
  if(mode==="wait"){const x=Math.ceil((a-now)/1000);$("#ec-d").textContent=Math.floor(x/86400);$("#ec-h").textContent=two(Math.floor(x%86400/3600));$("#ec-mi").textContent=two(Math.floor(x%3600/60));$("#ec-se").textContent=two(x%60);}
  else if(mode==="now"){const st=eState(J.o,(now-EC.day)/36e5-EC.t0+EC.dT/3600),tot=st.tot&&J.type===3,ns=$("#ec-ns");
    $("#ec-nt").textContent=tot?"الكسوف الكلي الآن!":st.obsc>0?"يختفي الآن "+pct(Math.floor(st.obsc*1000)/10)+" من الشمس":"يبدأ الآن";
    /* في دقائق الكلي وحدها يتغير السطر: متى ينتهي الكلي، وقاعدة «احمِ عينيك» نفسها. وفي غيرها: النظارة دائمًا */
    if(ns.dataset.t!==String(tot)){ns.dataset.t=tot;ns.innerHTML=tot
      ?`ينتهي الكلي الساعة <b>${sgClock(eMs(J.t3))}</b> بتوقيت السعودية. حين لا ترى أي جزء من الشمس عبر نظارة الكسوف يمكنك أن تنزعها، وأعدها فورًا مع أول ضوء يعود.`
      :`ينتهي الساعة <b>${sgClock(b)}</b> بتوقيت السعودية. لا تنظر إلى الشمس إلا بنظارة كسوف معتمدة.`;}}
}
/* الرسم: p من 0 (بداية الكسوف) إلى 1 (نهايته). ضوء السماء يخفت مع لوغاريتم ما بقي من ضوء الشمس، كما تراه العين تقريبًا.
   القمر بلون السماء خلفه فلا يبين إلا حيث يغطي الشمس، ومعه خط باهت يدل عليه */
const ecMix=(a,b,f)=>"#"+[0,2,4].map(i=>Math.round(parseInt(a.substr(i+1,2),16)*(1-f)+parseInt(b.substr(i+1,2),16)*f).toString(16).padStart(2,"0")).join("");
function ecDraw(p){const r=ecR;if(!r||!r.type||!$("#ec-mn"))return;ecPos=Math.min(1,Math.max(0,p));
  const t=r.t1+ecPos*(r.t4-r.t1),st=eState(r.o,t),R=50,dd=st.m/((st.L1+st.L2)/2)*R,rm=st.ratio*R;
  const mx=180-dd*Math.sin(st.V),my=115-dd*Math.cos(st.V);
  const lit=st.tot?0:Math.max(0,1+Math.log10(Math.max(1e-6,1-st.obsc))/5),top=ecMix("#05061a","#2f86de",lit),bot=ecMix("#17123c","#9fcdf9",lit),mid=ecMix(top,bot,.5);
  $("#ec-s1").setAttribute("stop-color",top);$("#ec-s2").setAttribute("stop-color",bot);
  const mn=$("#ec-mn");mn.setAttribute("cx",mx.toFixed(2));mn.setAttribute("cy",my.toFixed(2));mn.setAttribute("r",rm.toFixed(2));
  mn.setAttribute("fill",st.tot?"#04030a":mid);mn.setAttribute("stroke",st.tot?"none":"rgba(255,255,255,.3)");
  /* الخاتم الماسي: آخر نقطة من الشمس قبيل الكلي، وأولها بعده، في الجهة المقابلة لمركز القمر */
  const dr=$("#ec-dr"),ring=r.type===3&&!st.tot&&((t>r.t2-12/3600&&t<r.t2)||(t>r.t3&&t<r.t3+12/3600));
  dr.setAttribute("opacity",ring?"1":"0");if(ring)dr.setAttribute("transform",`translate(${(180+R*Math.sin(st.V)).toFixed(2)} ${(115+R*Math.cos(st.V)).toFixed(2)})`);
  $("#ec-gw").setAttribute("opacity",(0.6*lit).toFixed(3));$("#ec-co").setAttribute("opacity",st.tot?"1":ring?".35":"0");
  $("#ec-st").setAttribute("opacity",st.tot?"1":"0");$("#ec-hzr").setAttribute("opacity",(st.tot?1:Math.max(0,1-lit/0.45)*0.7).toFixed(3));
  const pc=Math.floor(st.obsc*1000)/10,txt=sgClock(eMs(t))+" · "+(st.tot?"كسوف كلي":pc>0?"يختفي "+pct(pc)+" من الشمس":ecPos<.5?"بداية الكسوف":"نهاية الكسوف");
  $("#ec-cap").textContent=txt;const rng=$("#ec-t");rng.value=String(Math.round(ecPos*1000));rng.setAttribute("aria-valuetext",txt);}
/* بطاقة الرئيسية: تعدّ إلى بداية الكسوف في جدة، وتختفي بعد يومه */
function ecHome(){const ph=$("#ecl-home");if(!ph)return;const now=Date.now();
  if(now>EC_END){ph.remove();return;}
  const a0=eMs(ecJed().t1),sec=el("section","sec ec-sec"),a=el("a","ec-hcard");a.href="#eclipse";
  a.innerHTML=EC_ICON+`<span class="sg-tx"><span class="kick">كسوف الشمس الكلي 2027</span><h3></h3><p>يوم ${EC_DAY} يمر ظل القمر فوق جدة ومكة والطائف والباحة وأبها وجازان ونجران. اعرف متى يبدأ في مدينتك، وكم يختفي فيها من الشمس.</p><span class="sg-go">احسبه لمدينتك ←</span></span>`;
  a.querySelector("h3").textContent=now>=a0?"الكسوف اليوم":(a0-now<864e5?"يبدأ في جدة بعد ":"يبدأ بعد ")+sgSpan(now,a0);
  const w=el("div","wrap");w.append(a);sec.append(w);ph.replaceWith(sec);}
'''
rep('/* احتفال «بحر الأحزان» (2.2): من الأربعاء 9 ديسمبر',JS+'/* احتفال «بحر الأحزان» (2.2): من الأربعاء 9 ديسمبر')

# 3) «أضف إلى تقويمك»: حدث له ملف باسمه (ev.key) يفتحه الآيفون بهذا الاسم
rep('''// the file name the build uses: the event's date in Saudi time (cal/YYYYMMDD.ics)
const calKey=ev=>ev.day?''','''// the file name the build uses: the event's date in Saudi time (cal/YYYYMMDD.ics), or its own key (2.3: cal/ecl-….ics per city)
const calKey=ev=>ev.key||(ev.day?''')
rep('''.toLocaleDateString("en-CA",{timeZone:"Asia/Riyadh"}).replace(/-/g,"");
function calICS''','''.toLocaleDateString("en-CA",{timeZone:"Asia/Riyadh"}).replace(/-/g,""));
function calICS''')

# 4) العنوان
rep('  else if(h==="teachers") renderTeachers();\n  else renderHome();','  else if(h==="teachers") renderTeachers();\n  else if(h==="eclipse") renderEclipse();\n  else renderHome();')

# 5) الرئيسية: البطاقة بعد الاستطلاع، والاستطلاع يبقى بعد بطاقة «إشارة أفق» مباشرة كما في 2.1
rep('  <div id="poll-home"></div>\n  <div id="start-sec"></div>','  <div id="poll-home"></div>\n  <div id="ecl-home"></div>\n  <div id="start-sec"></div>')
rep('  sgHome();\n  pollPut("#poll-home");','  sgHome();\n  ecHome();\n  pollPut("#poll-home");')

# 6) سجل التحديثات والإصدار
rep(' {v:"2.2",date:"2026-12-09",title:"أسبوع «بحر الأحزان»",items:[',
    ' {v:"2.3",date:"'+DATE+'",title:"كسوف الشمس الكلي 2027",items:[\n'
    '   "صفحة جديدة: كسوف الشمس الكلي يوم الاثنين 2 أغسطس 2027. اختر مدينتك، أو اضغط «موقعي»، لتعرف هل تراه كليًا أو جزئيًا، ومتى يبدأ وينتهي بالثانية بتوقيت السعودية، وكم يختفي من الشمس عندك.",\n'
    '   "وفيها سماء ترسم الكسوف كما سيبدو من مكانك، تحرّك وقتها بإصبعك، وإرشادات ناسا لحماية العين، وما سترى في دقائق الكسوف الكلي.",\n'
    '   "وزر «أضف إلى تقويمك» بموعد مدينتك نفسها، حتى في الآيفون. وفي الرئيسية بطاقة تعدّ الأيام إليه.",\n'
    '   "الأوقات محسوبة من بيانات ناسا لهذا الكسوف، وطابقناها مع جدول مساره الرسمي."]},\n'
    ' {v:"2.2",date:"2026-12-09",title:"أسبوع «بحر الأحزان»",items:[')
rep('الإصدار 2.2.5 · آخر تحديث 10 ديسمبر 2026','الإصدار 2.3 · آخر تحديث '+DATE_AR)

open(P,'w',encoding='utf-8').write(s)
print('patch120 ok')
