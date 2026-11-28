# 1.3: مدن من كل الدول العربية في «سماء الليلة» وفي «مدينتك» بالإعدادات (طلب من زائر عبر خالد).
#  كانت القائمة 14 مدينة سعودية، والأوقات كلها بتوقيت السعودية (SK_OFF ثابت +3).
#  الآن: 61 مدينة في 22 دولة (كل دول جامعة الدول العربية)، مجمّعة في القائمة حسب الدولة (optgroup) بترتيب: السعودية، الخليج، الشام، المغرب العربي وشمال أفريقيا، باقي الدول العربية.
#  لكل مدينة منطقتها الزمنية الرسمية (IANA)، والأوقات تُحسب بتوقيتها المحلي من قاعدة المناطق الزمنية في متصفح الزائر،
#  فتتبع التوقيت الصيفي حيث يُعمل به (مصر، لبنان، فلسطين) وتغييرات الدول دون أن نكتب فروق الساعات بأيدينا.
#  مدن السعودية الأربع عشرة باقية أولًا وبترتيبها، لأن المدينة المحفوظة عند الزائر (ufuq-sky-city) رقمها في القائمة.
#  القدس ونابلس والخليل بالتوقيت الفلسطيني (Asia/Hebron)، وغزة (Asia/Gaza).
#  الإحداثيات تقريبية لمراكز المدن (فرق كيلومترات قليلة لا يغيّر أوقات الشروق والغروب إلا ثواني).
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
SA=[["الرياض",24.7136,46.6753],["جدة",21.4858,39.1925],["مكة المكرمة",21.3891,39.8579],["المدينة المنورة",24.5247,39.5692],["الدمام",26.4207,50.0888],["الطائف",21.2703,40.4158],["أبها",18.2164,42.5053],["تبوك",28.3835,36.5662],["حائل",27.5114,41.7208],["بريدة",26.326,43.975],["جازان",16.8892,42.5511],["نجران",17.5656,44.2289],["العلا",26.6085,37.9232],["سكاكا",29.9697,40.2064]]
OLD='const SK_CITIES=['+','.join('["%s",%s,%s]'%(n,repr(a),repr(b)) for n,a,b in SA)+'];'
OTHER=[
 # الخليج
 ("الإمارات","Asia/Dubai",[["أبوظبي",24.4539,54.3773],["دبي",25.2048,55.2708],["الشارقة",25.3463,55.4209]]),
 ("الكويت","Asia/Kuwait",[["مدينة الكويت",29.3759,47.9774]]),
 ("قطر","Asia/Qatar",[["الدوحة",25.2854,51.531]]),
 ("البحرين","Asia/Bahrain",[["المنامة",26.2285,50.586]]),
 ("عُمان","Asia/Muscat",[["مسقط",23.588,58.3829],["صلالة",17.0151,54.0924]]),
 # الشام
 ("الأردن","Asia/Amman",[["عمّان",31.9539,35.9106],["إربد",32.5556,35.85],["العقبة",29.5321,35.0063]]),
 ("فلسطين","Asia/Hebron",[["القدس",31.7683,35.2137],["غزة",31.5017,34.4668,"Asia/Gaza"],["نابلس",32.2211,35.2544],["الخليل",31.5326,35.0998]]),
 ("لبنان","Asia/Beirut",[["بيروت",33.8938,35.5018],["طرابلس",34.4367,35.8497]]),
 ("سوريا","Asia/Damascus",[["دمشق",33.5138,36.2765],["حلب",36.2021,37.1343],["حمص",34.7324,36.7137]]),
 # المغرب العربي وشمال أفريقيا
 ("مصر","Africa/Cairo",[["القاهرة",30.0444,31.2357],["الإسكندرية",31.2001,29.9187],["الأقصر",25.6872,32.6396],["أسوان",24.0889,32.8998]]),
 ("ليبيا","Africa/Tripoli",[["طرابلس",32.8872,13.1913],["بنغازي",32.1167,20.0667]]),
 ("تونس","Africa/Tunis",[["تونس العاصمة",36.8065,10.1815],["صفاقس",34.7406,10.7603]]),
 ("الجزائر","Africa/Algiers",[["الجزائر العاصمة",36.7538,3.0588],["وهران",35.6971,-0.6308],["قسنطينة",36.365,6.6147]]),
 ("المغرب","Africa/Casablanca",[["الرباط",34.0209,-6.8416],["الدار البيضاء",33.5731,-7.5898],["مراكش",31.6295,-7.9811],["فاس",34.0181,-5.0078]]),
 ("موريتانيا","Africa/Nouakchott",[["نواكشوط",18.0735,-15.9582]]),
 # باقي الدول العربية
 ("العراق","Asia/Baghdad",[["بغداد",33.3152,44.3661],["البصرة",30.5085,47.7804],["الموصل",36.335,43.1189],["أربيل",36.1911,44.0092]]),
 ("اليمن","Asia/Aden",[["صنعاء",15.3694,44.191],["عدن",12.7855,45.0187]]),
 ("السودان","Africa/Khartoum",[["الخرطوم",15.5007,32.5599],["بورتسودان",19.6158,37.2164]]),
 ("الصومال","Africa/Mogadishu",[["مقديشو",2.0469,45.3182]]),
 ("جيبوتي","Africa/Djibouti",[["مدينة جيبوتي",11.5721,43.1456]]),
 ("جزر القمر","Indian/Comoro",[["موروني",-11.7172,43.2473]]),
]
rows=[[n,a,b,"Asia/Riyadh","السعودية"] for n,a,b in SA]
for c,tz,cs in OTHER:
    for x in cs: rows.append([x[0],x[1],x[2],x[3] if len(x)>3 else tz,c])
import json
NEW=('/* مدن «سماء الليلة»: [المدينة، خط العرض، خط الطول، المنطقة الزمنية، الدولة]. مدن السعودية أولًا وبترتيبها القديم لأن المدينة المحفوظة رقمها في القائمة؛ وتُضاف المدن الجديدة في آخرها */\n'
     'const SK_CITIES=[\n'+',\n'.join(' '+json.dumps(r,ensure_ascii=False) for r in rows)+'];')
rep(OLD,NEW)
rep('''const SK_OFF=3*36e5;
const skTime=t=>{const d=new Date(t+SK_OFF);''','''const SK_OFF=3*36e5;
/* فرق توقيت منطقة زمنية عن التوقيت العالمي عند لحظة t (بالملّي ثانية)، من قاعدة المناطق الزمنية في المتصفح */
function skTzOff(tz,t){try{const p={};new Intl.DateTimeFormat("en-US",{timeZone:tz,hourCycle:"h23",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",second:"2-digit"}).formatToParts(new Date(t)).forEach(x=>p[x.type]=x.value);
  const o=Date.UTC(+p.year,+p.month-1,+p.day,+p.hour%24,+p.minute,+p.second)-Math.floor(t/1e3)*1e3;return isFinite(o)?o:SK_OFF;}catch(_){return SK_OFF;}}
/* توقيت المدينة المختارة في «سماء الليلة» (يتغير مع المدينة والتاريخ) */
let skOff=SK_OFF;
function skCityOpts(sel){let g=null;SK_CITIES.forEach(([n,,,,c],i)=>{if(!g||g.label!==c){g=el("optgroup");g.label=c;sel.append(g);}const o=el("option",null,n);o.value=i;g.append(o);});}
const skTime=t=>{const d=new Date(t+skOff);''')
rep('''  const noon=Date.parse(dateStr+"T12:00:00Z")-SK_OFF;''','''  const noon=Date.parse(dateStr+"T12:00:00Z")-skOff;''')
rep('''  const sel=$("#sk-city"),dt=$("#sk-date"),rng=$("#sk-t");
  SK_CITIES.forEach(([n],i)=>{const o=el("option",null,n);o.value=i;sel.append(o);});
  const ci=+store.get("ufuq-sky-city",0);sel.value=SK_CITIES[ci]?ci:0;
  const today=new Date(Date.now()+SK_OFF).toISOString().slice(0,10);dt.value=today;''','''  const sel=$("#sk-city"),dt=$("#sk-date"),rng=$("#sk-t");
  skCityOpts(sel);
  const ci=+store.get("ufuq-sky-city",0);sel.value=SK_CITIES[ci]?ci:0;
  /* «اليوم» بتوقيت المدينة المختارة، ويتبعها التاريخ ما دام الزائر لم يغيّره بنفسه */
  const todayOf=()=>new Date(Date.now()+skTzOff(SK_CITIES[+sel.value][3],Date.now())).toISOString().slice(0,10);
  let today=todayOf(),autoDate=true;dt.value=today;''')
rep('''    stop();const [cn,la,lo]=SK_CITIES[+sel.value];lat=la;lon=lo;store.set("ufuq-sky-city",sel.value);''','''    stop();const [cn,la,lo,tz]=SK_CITIES[+sel.value];lat=la;lon=lo;store.set("ufuq-sky-city",sel.value);
    today=todayOf();if(autoDate)dt.value=today;
    skOff=skTzOff(tz,Date.parse((dt.value||today)+"T12:00:00Z"));''')
rep('''    sm.append(`${isToday?"الليلة":"في ليلة "+dt.value} في ${cn} ${cnt}. تغرب الشمس ${skTime(N.set)} وتشرق ${skTime(N.rise)}.`);''','''    sm.append(`${isToday?"الليلة":"في ليلة "+dt.value} في ${cn} ${cnt}. تغرب الشمس ${skTime(N.set)} وتشرق ${skTime(N.rise)}${tz==="Asia/Riyadh"?"":` بتوقيت ${cn}`}.`);''')
rep('''  sel.onchange=compute;dt.onchange=compute;rng.oninput''','''  sel.onchange=compute;dt.onchange=()=>{autoDate=!dt.value||dt.value===today;compute();};rng.oninput''')
rep('''SK_CITIES.forEach(([n],i)=>{const o=el("option",null,n);o.value=i;setCity.append(o);});''','''skCityOpts(setCity);''')
assert len(rows)==61 and len({r[4] for r in rows})==22,(len(rows),len({r[4] for r in rows}))
open(P,'w',encoding='utf-8').write(s);print('patch61 ok',len(rows),'cities')
