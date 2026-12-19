# 3.10 «صالة ألعاب أفق» (19 ديسمبر 2026): بطلب خالد («سوها و حط كم شي يخليها مميزه اكثر … ابي شي فنااااان»)، بعد أن
# أعجبته فكرة الألعاب القصيرة في موقع مختبر علوم عربي، فأخذنا الفكرة وحدها (ألعاب سريعة بجولات ونجوم) لا شكله ولا ألعابه.
#  1) صفحة #games (patch182_games.js وpatch182.css، وفيزياء المقلاع في patch182_sling.js): ثلاث ألعاب في شاشة كاملة
#     (#games-catch «صيد السماء»، #games-scale «ميزان الكون»، #games-sling «مقلاع الجاذبية»)، و«تحدي اليوم» (#games-daily)،
#     ورتب ونجوم وثلاثة عشر وسامًا منها ثلاثة سرية، وصوت مصنوع بالكود، وبطاقة نتيجة صورة، وتلميحات تفتح «اسأل أفق».
#  2) سبع معلومات جديدة K339-K345 (مساعدة الجاذبية، وأقطار الكواكب وأبعادها وسنواتها وأيامها وحرارتها وجاذبيتها من جدول ناسا)،
#     وأدلتها الحرفية في tools/research/notes/games_3_10.json، وصيغها في ai/askq.txt (قانون أفق)، وترجمتها في content.json.
#  3) بطاقة الصالة في الرئيسية (gmHome)، ورابط في «كل أقسام أفق».
#  الإنجليزية: الصفحة ليست فيها (enRouteOk يرجع #games إلى الرئيسية)، والمعلومات السبع مترجمة.
import os,json
D=os.path.dirname(os.path.abspath(__file__))
R=os.path.join(D,'..','..')
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
assert 'function renderGames' not in s,'already applied'
css=open(os.path.join(D,'patch182.css'),encoding='utf-8').read()
sl=open(os.path.join(D,'patch182_sling.js'),encoding='utf-8').read()
sl=sl[:sl.index('if(typeof module!=="undefined")')].rstrip()
js=open(os.path.join(D,'patch182_games.js'),encoding='utf-8').read()

# ===== التنسيق والصفحة =====
rep('\n</style>','\n'+css.rstrip()+'\n</style>')
rep('\nfunction route(){','\n'+sl+'\n'+js.rstrip()+'\n\nfunction route(){')
rep('  else if(h==="starlife") renderStarLife(); /* 3.8 */\n',
    '  else if(h==="starlife") renderStarLife(); /* 3.8 */\n  else if(/^games(-|$)/.test(h)) renderGames(h.slice(6)); /* 3.10: الصالة، و#games-catch وأخواتها تفتح اللعبة فوقها */\n')

# ===== رابط في «كل أقسام أفق» (أول «جرّب والعب») =====
rep('\n    <h3 class="sheet-h">جرّب والعب</h3>\n',
    '\n    <h3 class="sheet-h">جرّب والعب</h3>\n    <a href="#games" data-d="games"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="7" width="19" height="11" rx="5.5"/><path d="M7.5 10.5v4M5.5 12.5h4"/><circle cx="15.5" cy="11.3" r="1" fill="currentColor" stroke="none"/><circle cx="17.8" cy="13.7" r="1" fill="currentColor" stroke="none"/></svg></i><b>صالة ألعاب أفق</b><small>العب بالكواكب والجاذبية</small></a>\n')

# ===== بطاقة في الرئيسية =====
rep('  <div id="sea-home"></div>\n  <section class="sec"><div class="wrap">\n    <h2>ما الذي يميز أفق؟</h2>',
    '  <div id="sea-home"></div>\n  <div id="gm-home"></div>\n  <section class="sec"><div class="wrap">\n    <h2>ما الذي يميز أفق؟</h2>')
rep('  funHome();\n','  funHome();\n  gmHome(); /* 3.10 */\n')

# ===== المعلومات الجديدة =====
d=json.load(open(os.path.join(N,'games_3_10.json'),encoding='utf-8'))
cards=d['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))
i=s.index('\n["K338", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
k=s.index('\n/* 3.8 «حياة نجم»، 19 ديسمبر 2026 */\n');k=s.index('\n',k+1);k=s.index('\n',k+1)
s=s[:k]+'\n/* 3.10 «صالة ألعاب أفق»، 19 ديسمبر 2026 */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');'+s[k:]

# ===== كلمات معلومتين قديمتين: حتى تبقى «كم حرارة عطارد» لـK19، بعد أن صارت
#       أسماء الكواكب في معلومات أكثر (فقلّ وزنها في البحث) =====
rep('["K19","planets","ما الذي يميز كوكب عطارد؟","عطارد اقرب كوكب للشمس mercury",','["K19","planets","ما الذي يميز كوكب عطارد؟","عطارد اقرب كوكب للشمس حراره عطارد mercury",')

# ===== الإصدار وسجل التحديثات =====
rep('الإصدار 3.9 · آخر تحديث 19 ديسمبر 2026','الإصدار 3.10 · آخر تحديث 19 ديسمبر 2026')
rep('\n {v:"3.9",date:"2026-12-19"','\n {v:"3.10",date:"2026-12-19",title:"صالة ألعاب أفق",items:['
    '"صالة ألعاب جديدة فيها ثلاث ألعاب فلكية قصيرة: «صيد السماء» تصطاد فيها فئة واحدة من الأجرام وهي تطير أمامك، و«ميزان الكون» تختار فيه أي الجرمين أكبر أو أبعد أو أسخن، و«مقلاع الجاذبية» تطلق فيه مسبارًا تلفه جاذبية الكواكب إلى البوابة. تجدها في الرئيسية وفي «كل أقسام أفق».",'
    '"و«تحدي اليوم»: عشرة أسئلة من «ميزان الكون»، نفسها لكل الناس في اليوم، تشارك نتيجتها مع أصحابك. ومعها نجوم ورتب وأوسمة، بعضها سري لن تعرف شرطه حتى تجده.",'
    '"تحتاج تلميحًا؟ «اسأل أفق» داخل الألعاب، ويشرح لك لماذا كان الجواب كذلك. وكل رقم في الألعاب من جدول ناسا للكواكب.",'
    '"وسبع معلومات جديدة في الموسوعة: مساعدة الجاذبية التي أوصلت فوييجر بعيدًا، وأقطار الكواكب وأبعادها عن الشمس وطول يومها وسنتها وحرارتها وجاذبيتها، و«اسأل أفق» يجيب عنها كلها."]},'
    '\n {v:"3.9",date:"2026-12-19"')
open(P,'w',encoding='utf-8').write(s)

# ===== عدد المعلومات في وصف الرابط =====
B=os.path.join(D,'..','build_public.py');b=open(B,encoding='utf-8').read()
assert b.count('338 معلومة موثقة')==1
open(B,'w',encoding='utf-8').write(b.replace('338 معلومة موثقة','345 معلومة موثقة'))

# ===== قانون أفق: صيغ الأسئلة =====
Q=os.path.join(R,'ai','askq.txt');q=open(Q,encoding='utf-8').read()
new=open(os.path.join(N,'games_askq.txt'),encoding='utf-8').read().strip()
for c in cards: assert ('\n'+c['id']+'|') not in q,c['id']
for l in new.split('\n'): assert len(l.split('|'))>=11,l[:20]
open(Q,'w',encoding='utf-8').write(q.rstrip('\n')+'\n'+new+'\n')

# ===== النسخة الإنجليزية: المعلومات السبع مترجمة، والصفحة بالعربية فقط =====
C=os.path.join(D,'..','src','en','content.json');cj=json.load(open(C,encoding='utf-8'))
have={f['id'] for f in cj['facts']}
for c in cards:
    assert c['id'] not in have,c['id']
    t,a=d['english'][c['id']]
    cj['facts'].append({"id":c['id'],"t":t,"a":a,"ar":{"t":c['q'],"a":c['a'],"tag":c['tag']}})
open(C,'w',encoding='utf-8').write(json.dumps(cj,ensure_ascii=False,indent=1)+'\n')
print('patch182 ok',len(cards),'facts')
