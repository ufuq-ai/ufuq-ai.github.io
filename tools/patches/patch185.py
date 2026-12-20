# 3.11 «الصالة الكبرى» (20 ديسمبر 2026): بطلب خالد («طب يلا ناخد افكار اكثر من ذاك الموقع ابي شي ثقيل شي اسطوري ... افضل نتيجة ممكنه»)،
# بعد صالة 3.10. أخذنا من صالة ألعاب مختبر العلوم العربي أفكارًا أخرى، لا شكلها ولا ألعابها:
#  1) أربع ألعاب جديدة كلها فلك (patch185_games.js، ونماذجها بلا رسم في patch185_models.js، ويختبرها tests/games.js):
#     «حارس الأرض» (#games-guard) و«رمية الكواكب» (#games-throw) و«ارسم الكوكبة» (#games-sky) و«عجلة الفصول» (#games-seasons).
#  2) صالة مرقّاة (patch185_hub.js وpatch185.css): ملف لاعب (رتبة بحلقة تقدم، ونجوم، وألعاب جرّبتها، وأوسمة، ووقت لعب)، ولعبة مميزة،
#     وتصنيف بالنوع، وصعوبة وعلامة «جديدة» لكل لعبة، ونقل التقدم إلى جهاز آخر بكود (يجمع الأفضل ولا يمسح)، و12 وسامًا جديدًا منها 3 سرية،
#     ورتب جديدة حتى «أسطورة أفق».
#  3) ست معلومات جديدة K346-K351 وأدلتها في tools/research/notes/games_3_11.json، وصيغها في ai/askq.txt (قانون أفق)، وترجمتها.
#  الإنجليزية: الصالة بالعربية فقط كما في 3.10، والمعلومات الست مترجمة.
import os,json
D=os.path.dirname(os.path.abspath(__file__))
R=os.path.join(D,'..','..')
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)
assert 'function gmThrow' not in s,'already applied'
rd=lambda f:open(os.path.join(D,f),encoding='utf-8').read()
models=rd('patch185_models.js');models=models[:models.index('if(typeof module!=="undefined")')].rstrip()
hub=rd('patch185_hub.js').rstrip();games=rd('patch185_games.js').rstrip();css=rd('patch185.css').rstrip()

# ===== التنسيق =====
rep('\n</style>','\n'+css+'\n</style>')

# ===== حذف الواجهة القديمة (الصالة وشاشة اللعبة)، والجديدة في patch185_hub.js =====
rep('function gmClose(){if(gmCur){gmCur.stop();gmCur=null;}document.documentElement.classList.remove("gm-on");const o=$("#gm-ov");if(o)o.remove();}\n','')
i=s.index('function renderGames(sub){');j=s.index('\nfunction gmStarRow(',i);s=s[:i]+s[j+1:]
i=s.index('function gmOpen(k){');j=s.index('\n/* لوحة فوق اللعبة',i);s=s[:i]+s[j+1:]

# ===== الحالة المحفوظة والنجوم والرتب =====
rep('function gmLoad(){const d=store.get(GM_KEY,null)||{};return Object.assign({catch:{best:0,stars:[0,0,0,0]},scale:{best:0},sling:{stars:[0,0,0,0,0,0]},badges:{},daily:{},snd:true,plays:0},d);}',
    'function gmLoad(){const d=store.get(GM_KEY,null)||{};\n'
    '  const o=Object.assign({catch:{best:0,stars:[0,0,0,0]},scale:{best:0},sling:{stars:[0,0,0,0,0,0]},throw:{stars:[0,0,0,0,0,0,0,0]},sky:{stars:[0,0,0,0,0,0],t:[0,0,0,0,0,0]},seasons:{stars:[0,0,0,0,0,0]},guard:{best:0,score:0},badges:{},daily:{},seen:null,snd:true,plays:0,time:0},d);\n'
    '  /* 3.11: «جرّبتها» للألعاب الثلاث القديمة عند من لعبها قبل هذا الإصدار */\n'
    '  if(!o.seen){o.seen={};if(o.catch.best||o.catch.stars.some(Boolean))o.seen.catch=1;if(o.scale.best)o.seen.scale=1;if(o.sling.stars.some(Boolean))o.seen.sling=1;}\n'
    '  return o;}')
rep('function gmStars(){return GM.catch.stars.reduce((a,b)=>a+b,0)+(GM.scale.best>=25?3:GM.scale.best>=15?2:GM.scale.best>=8?1:0)+GM.sling.stars.reduce((a,b)=>a+b,0);}\nconst GM_MAXST=12+3+18;',
    '/* 3.11: سبع ألعاب، والنجوم من كل لعبة كما في بطاقتها (GM_GAMES) */\nfunction gmStars(){return GM_GAMES.reduce((a,g)=>a+g.st()[0],0);}\nconst GM_MAXST=12+3+18+3+24+18+18;')
rep('const GM_RANKS=[[0,"راصد مبتدئ"],[4,"صائد أجرام"],[10,"ملّاح مداري"],[18,"قائد بعثة"],[26,"سيّد المدارات"]];',
    'const GM_RANKS=[[0,"راصد مبتدئ"],[4,"صائد أجرام"],[10,"ملّاح مداري"],[18,"قائد بعثة"],[26,"سيّد المدارات"],[42,"حارس الكوكب"],[62,"راوي النجوم"],[84,"أسطورة أفق"]];')
rep(' night:["راصد الليل","سر: العب بعد منتصف الليل.",1,"☾\\uFE0E"]};',
    ' night:["راصد الليل","سر: العب بعد منتصف الليل.",1,"☾\\uFE0E"],\n'
    ' /* 3.11 */\n'
    ' guard5:["حارس الأرض","اصمد حتى نهاية الموجة الخامسة في «حارس الأرض».",0,"⛨\\uFE0E"],\n'
    ' guardall:["درع الكوكب","أنهِ الموجات الثماني كلها في «حارس الأرض».",0,"✦\\uFE0E"],\n'
    ' early:["الدفعة المبكرة","احرف كويكبًا خطرًا بدفعة واحدة وهو ما زال بعيدًا.",0,"➹\\uFE0E"],\n'
    ' throw1:["أول إصابة","أصب هدفًا في «رمية الكواكب».",0,"◎\\uFE0E"],\n'
    ' shepard:["ضربة شيبرد","أنهِ «ضربة القمر الكبرى» في «رمية الكواكب».",0,"⛳\\uFE0E"],\n'
    ' thrower:["رامي الكواكب","أنهِ مراحل «رمية الكواكب» الثماني.",0,"✺\\uFE0E"],\n'
    ' sky1:["أول كوكبة","ارسم أول كوكبة من ذاكرتك.",0,"✧\\uFE0E"],\n'
    ' skyall:["راوي النجوم","ارسم الكوكبات الست كلها.",0,"✶\\uFE0E"],\n'
    ' seasons:["سيد الفصول","أنهِ مهام «عجلة الفصول» الست.",0,"❂\\uFE0E"],\n'
    ' north:["دليل الشمال","سر: بعد أن ترسم بنات نعش، نجم قريب منها يدلك على الشمال. المسه.",1,"✵\\uFE0E"],\n'
    ' notilt:["الأرض بلا ميل","سر: جرّب أرضًا بلا ميل في «عجلة الفصول».",1,"◐\\uFE0E"],\n'
    ' dimor:["ديمورفوس","سر: في «حارس الأرض» كويكب له قمر صغير. اصدم القمر كما فعلت DART.",1,"☍\\uFE0E"]};')

# ===== الكود الجديد قبل route =====
add=("\nObject.assign(GMSRC,{\"csn\":[\"https://www.iau.org/public/themes/naming_stars/\",\"الاتحاد الفلكي الدولي: أسماء النجوم\"],"
     "\"ety\":[\"https://dictionary.obspm.fr/terms/alkaid-%CE%B7-ursae-majoris/\",\"مرصد باريس: قاموس علم الفلك الاشتقاقي\"],"
     "\"dart\":[\"https://www.nasa.gov/centers-and-facilities/marshall/nasas-dart-data-validates-kinetic-impact-as-planetary-defense-method/\",\"ناسا: نتائج تجربة DART للدفاع الكوكبي\"],"
     "\"golf\":[\"https://www.smithsonianmag.com/smithsonian-institution/when-astronaut-alan-shepard-hit-golf-shot-heard-round-world-180976903/\",\"مجلة سميثسونيان: ضربة شيبرد على القمر\"]});\n")
rep('\nfunction route(){','\n'+models+'\n'+hub+'\n'+games+add+'\nfunction route(){')

# ===== بطاقة الرئيسية ورابط «كل أقسام أفق» =====
rep('<div class="gm-tz-art" aria-hidden="true">${gmCardArt("sling")}</div>','<div class="gm-tz-art" aria-hidden="true">${gmCardArt2("guard")}</div>')
rep('<span class="gm-kick">جديد · صالة ألعاب أفق</span><h3>العب بالكواكب والجاذبية</h3><p>صيد السماء، وميزان الكون، ومقلاع الجاذبية، وتحدي جديد كل يوم.',
    '<span class="gm-kick">جديد · الصالة الكبرى</span><h3>سبع ألعاب فلكية</h3><p>احمِ الأرض من الكويكبات، وارمِ الكرة على القمر، وارسم الكوكبات، وحرّك الأرض حول الشمس. ومعها صيد السماء وميزان الكون ومقلاع الجاذبية، وتحدي جديد كل يوم.')

# ===== المعلومات الجديدة =====
d=json.load(open(os.path.join(N,'games_3_11.json'),encoding='utf-8'))
cards=d['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))
i=s.index('\n["K345", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
k=s.index('\n/* 3.10 «صالة ألعاب أفق»، 19 ديسمبر 2026 */\nObject.assign(SRC,');k=s.index('\n',k+1);k=s.index('\n',k+1)
s=s[:k]+'\n/* 3.11 «الصالة الكبرى»، 20 ديسمبر 2026 */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');'+s[k:]

# ===== الإصدار وسجل التحديثات =====
rep('الإصدار 3.10.2 · آخر تحديث 19 ديسمبر 2026','الإصدار 3.11 · آخر تحديث 20 ديسمبر 2026')
rep('\n {v:"3.10",date:"2026-12-19"','\n {v:"3.11",date:"2026-12-20",title:"الصالة الكبرى",items:['
    '"أربع ألعاب جديدة في صالة ألعاب أفق: «حارس الأرض» تحمي فيه الأرض من الكويكبات بمركبات تدفعها عن طريقها كما فعلت مركبة DART، و«رمية الكواكب» ترمي فيها الكرة على الأرض والقمر والمريخ وعطارد وبلوتو بجاذبيتها الحقيقية، و«ارسم الكوكبة» ترسم فيها ست كوكبات من ذاكرتك بمواقع نجومها الحقيقية وأسمائها العربية، و«عجلة الفصول» تحرك فيها الأرض حول الشمس وتكتشف السبب الحقيقي للفصول.",'
    '"والصالة نفسها تجددت: ملفك فيه رتبتك ونجومك ووقت لعبك، والألعاب مصنفة بنوعها وصعوبتها، و12 وسامًا جديدًا منها ثلاثة سرية، ورتب جديدة حتى «أسطورة أفق».",'
    '"وتقدر تنقل تقدمك إلى جهاز ثانٍ بكود تنسخه وتلصقه، فنجمع لك الأفضل من الجهازين.",'
    '"وست معلومات جديدة في الموسوعة: لماذا تطير الكرة أبعد على القمر، وأصل أسماء نجوم الجبار وبنات نعش والعقرب وذات الكرسي والدجاجة والأسد، ولماذا يجب اكتشاف الكويكب الخطر مبكرًا. و«اسأل أفق» يجيب عنها كلها."]},'
    '\n {v:"3.10",date:"2026-12-19"')
open(P,'w',encoding='utf-8').write(s)

# ===== عدد المعلومات في وصف الرابط =====
B=os.path.join(D,'..','build_public.py');b=open(B,encoding='utf-8').read()
assert b.count('345 معلومة موثقة')==1
open(B,'w',encoding='utf-8').write(b.replace('345 معلومة موثقة','351 معلومة موثقة'))

# ===== قانون أفق: صيغ الأسئلة =====
Q=os.path.join(R,'ai','askq.txt');q=open(Q,encoding='utf-8').read()
new=open(os.path.join(N,'games311_askq.txt'),encoding='utf-8').read().strip()
for c in cards: assert ('\n'+c['id']+'|') not in q,c['id']
for l in new.split('\n'): assert len(l.split('|'))>=11,l[:20]
open(Q,'w',encoding='utf-8').write(q.rstrip('\n')+'\n'+new+'\n')

# ===== الإنجليزية: المعلومات الست مترجمة =====
C=os.path.join(D,'..','src','en','content.json');cj=json.load(open(C,encoding='utf-8'))
have={f['id'] for f in cj['facts']}
for c in cards:
    assert c['id'] not in have,c['id']
    t,a=d['english'][c['id']]
    cj['facts'].append({"id":c['id'],"t":t,"a":a,"ar":{"t":c['q'],"a":c['a'],"tag":c['tag']}})
cj['sources'].setdefault('مجلة سميثسونيان','Smithsonian Magazine')
open(C,'w',encoding='utf-8').write(json.dumps(cj,ensure_ascii=False,indent=1)+'\n')
print('patch185 ok',len(cards),'facts')
