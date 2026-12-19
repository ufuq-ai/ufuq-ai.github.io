# 3.8 «حياة نجم» (19 ديسمبر 2026): بطلب خالد («أضفه لأفق»). صديقة له سألت «اسأل أفق»: «وش هي دورة حياة النجوم؟»
# فجاءها جواب قصير (K31)، ولم تجد في الموقع شرحًا أعمق، وحيّرتها جملة كتابها: «قوة الإشعاع تتغلب على قوة الجذب نحو المركز
# فيتمدد وتقل حرارته نسبيًا». أضفنا:
#  1) صفحة #starlife «حياة نجم» (patch180_page.js وpatch180.css): مساران (نجم مثل الشمس، ونجم ضخم) بثماني مراحل مرسومة،
#     و«لماذا يتمدد العملاق الأحمر ويبرد سطحه؟» بأربع خطوات متحركة وشرح جملة الكتاب، ومختبر يحسب حرارة السطح من القطر
#     والسطوع (قانون ستيفان-بولتزمان)، والشمس ومنكب الجوزاء، وطبقات البصل بمقياس لوغاريتمي، وأسئلة لأفق، ومصادر (SLSRC).
#  2) ثماني معلومات جديدة K331-K338 (tools/research/notes/starlife_3_8.json، وفيه الاقتباسات الحرفية من ناسا ووكالة الفضاء
#     الأوروبية)، وصيغها في ai/askq.txt (قانون أفق)، وترجمتها في tools/src/en/content.json.
#  3) رابط «رحلة حياة نجم كاملة» (slFor) تحت معلومات النجوم في «اسأل أفق» والبحث وصفحات المواضيع، وبطاقة في موضوعي
#     «الفيزياء الفلكية» و«الثقوب السوداء والنجوم» (slCta)، وزر في «كل أقسام أفق».
#  الإنجليزية: الصفحة ليست فيها بعد (تفتح الرئيسية)، والرابط والبطاقة مخفيان، والمعلومات الثماني مترجمة.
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
assert 'function renderStarLife' not in s,'already applied'
css=open(os.path.join(D,'patch180.css'),encoding='utf-8').read()
js=open(os.path.join(D,'patch180_page.js'),encoding='utf-8').read()

# ===== التنسيق والصفحة =====
rep('\n</style>','\n'+css.rstrip()+'\n</style>')
rep('\nfunction route(){','\n'+js.rstrip()+'\n\nfunction route(){')
rep('  else if(h==="eclipse") renderEclipse();\n','  else if(h==="eclipse") renderEclipse();\n  else if(h==="starlife") renderStarLife(); /* 3.8 */\n')

# ===== زر في «كل أقسام أفق» =====
rep('\n    <a href="#quiz" data-d="quiz">',
    '\n    <a href="#starlife" data-d="starlife"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="14" r="6.2"/><circle cx="9" cy="14" r="2" fill="currentColor" stroke="none" opacity=".45"/><circle cx="19" cy="5.6" r="2.1"/><path d="M14 9.4 17.3 7"/></svg></i><b>حياة نجم</b><small>من السديم إلى آخر نفس</small></a>\n    <a href="#quiz" data-d="quiz">')

# ===== بطاقة في صفحتي الموضوعين، ورابط الرحلة تحت معلومات النجوم =====
rep('  if(s.id==="ai")art.append(labCta(',
    '  if(s.id==="astrophysics"||s.id==="blackholes")art.append(slCta()); /* 3.8 */\n  if(s.id==="ai")art.append(labCta(')
rep('    {const fx=funFor(e);if(fx)ans.append(fx);}\n','    {const fx=funFor(e);if(fx)ans.append(fx);}\n    {const sx=slFor(e);if(sx)ans.append(sx);}\n',2)
rep('    {const fx=funFor(e);if(fx)bubble.append(fx);}\n','    {const fx=funFor(e);if(fx)bubble.append(fx);}\n    {const sx=slFor(e);if(sx)bubble.append(sx);}\n')

# ===== المعلومات الجديدة =====
d=json.load(open(os.path.join(N,'starlife_3_8.json'),encoding='utf-8'))
cards=d['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))
i=s.index('\n["K330", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
k=s.index('\n/* النمو الأسبوعي 18 ديسمبر 2026 */\n');k=s.index('\n',k+1);k=s.index('\n',k+1)
s=s[:k]+'\n/* 3.8 «حياة نجم»، 19 ديسمبر 2026 */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');'+s[k:]

# ===== الإصدار وسجل التحديثات =====
rep('الإصدار 3.7.6 · آخر تحديث 19 ديسمبر 2026','الإصدار 3.8 · آخر تحديث 19 ديسمبر 2026')
rep('\n {v:"3.7.6",date:"2026-12-19"','\n {v:"3.8",date:"2026-12-19",title:"حياة نجم",items:['
    '"صفحة جديدة «حياة نجم» تأخذك في رحلة النجم كاملة، مرحلة مرحلة بالرسوم: نجم مثل الشمس ينتهي قزمًا أبيض، ونجم ضخم ينتهي مستعرًا أعظم ثم نجمًا نيوترونيًا أو ثقبًا أسود. تجدها في «كل أقسام أفق».",'
    '"فيها جواب السؤال الذي يحيّر الطلاب: لماذا يتمدد العملاق الأحمر ويبرد سطحه وهو أسطع من قبل؟ بأربع خطوات متحركة، وشرح جملة الكتاب المدرسي «قوة الإشعاع تتغلب على قوة الجذب» كلمة كلمة.",'
    '"ومختبر صغير تكبّر فيه النجم وتزيد سطوعه وترى حرارة سطحه تتغير، وبطاقتان للشمس ومنكب الجوزاء، وطبقات البصل داخل النجم الضخم.",'
    '"وثماني معلومات جديدة في الموسوعة عن حياة النجوم، كلها بمصادرها من ناسا ووكالة الفضاء الأوروبية، و«اسأل أفق» يجيب عنها كلها."]},'
    '\n {v:"3.7.6",date:"2026-12-19"')
open(P,'w',encoding='utf-8').write(s)

# ===== عدد المعلومات في وصف الرابط =====
B=os.path.join(D,'..','build_public.py');b=open(B,encoding='utf-8').read()
assert b.count('330 معلومة موثقة')==1
open(B,'w',encoding='utf-8').write(b.replace('330 معلومة موثقة','338 معلومة موثقة'))

# ===== قانون أفق: صيغ الأسئلة =====
Q=os.path.join(R,'ai','askq.txt');q=open(Q,encoding='utf-8').read()
new=open(os.path.join(N,'starlife_askq.txt'),encoding='utf-8').read().strip()
for c in cards: assert ('\n'+c['id']+'|') not in q,c['id']
for l in new.split('\n'): assert len(l.split('|'))>=11,l[:20]
open(Q,'w',encoding='utf-8').write(q.rstrip('\n')+'\n'+new)

# ===== النسخة الإنجليزية =====
C=os.path.join(D,'..','src','en','content.json');cj=json.load(open(C,encoding='utf-8'))
have={f['id'] for f in cj['facts']}
for c in cards:
    assert c['id'] not in have,c['id']
    t,a=d['english'][c['id']]
    cj['facts'].append({"id":c['id'],"t":t,"a":a,"ar":{"t":c['q'],"a":c['a'],"tag":c['tag']}})
open(C,'w',encoding='utf-8').write(json.dumps(cj,ensure_ascii=False,indent=1)+'\n')
U=os.path.join(D,'..','src','en','ui.py');u=open(U,encoding='utf-8').read()
A="    # the rocket and the lab are not in English yet\n"
assert u.count(A)==1
u=u.replace(A,A+"    ('  if(s.id===\"astrophysics\"||s.id===\"blackholes\")art.append(slCta()); /* 3.8 */\\n', ''),\n")
open(U,'w',encoding='utf-8').write(u)
O=os.path.join(D,'..','src','en','overrides.js');o=open(O,encoding='utf-8').read()
A='function chartFor(){return null;}\n'
assert o.count(A)==1
open(O,'w',encoding='utf-8').write(o.replace(A,A+'/* 3.8: «حياة نجم» (#starlife) is Arabic only for now, so no link to it under the facts */\nfunction slFor(){return null;}\n'))
print('patch180 ok',len(cards),'facts')
