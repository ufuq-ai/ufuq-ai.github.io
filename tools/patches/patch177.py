# 3.7.4 (التحديث الأسبوعي، 18 ديسمبر 2026):
#  K254: نُشر الجزء الأخير من نتائج جولة الرصد الرابعة (16 ديسمبر 2026): 100 إشارة جديدة، والمجموع 490 (تعاون ليغو العلمي).
#  K271: هيرا دخلت مرحلة الدراسة التفصيلية على بُعد 13 إلى 25 كيلومترًا (وكالة الفضاء الأوروبية، 17 ديسمبر 2026).
#  سماء الشهر: حُذف حدث فوييجر 1 (18 نوفمبر) لأنه انتهى قبل أكثر من 30 يومًا.
#  النمو: K328 ماذا يأكل رواد الفضاء، K329 لماذا لا تظهر النجوم في صور القمر، K330 هل نرى محطة الفضاء الدولية
#  (tools/research/notes/growth_2026-12-18.json، والأدلة في weekly_2026-12-18.json).
#  وضع المزح: ثلاثة تعليقات على K322 وK323 وK325 (tools/research/notes/fun_2026-12-18.json).
import os,json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes')
B=os.path.join(D,'..','build_public.py')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
# K254
o='وفي 26 مايو 2026 نُشرت نتائج جزئها الثاني، وفيها 161 إشارة جديدة، فبلغ عدد الرصود المؤكدة 390. وما زال الجزء الأخير منها قيد التحليل، ومن المخطط نشره في ديسمبر 2026.'
n='وفي 26 مايو 2026 نُشر جزؤها الثاني وفيه 161 إشارة جديدة، ثم نُشر الأخير في 16 ديسمبر 2026 وفيه 100 إشارة جديدة، فبلغ عدد الرصود المؤكدة 490.'
assert len(n)<=len(o),(len(n),len(o))
rep(o,n)
rep('"K254": ["https://ligo.org/detections/o4b-catalog/", "تعاون ليغو العلمي"]',
    '"K254": ["https://ligo.org/100-new-gravitational-signals-from-ligo-virgo-and-kagra-challenge-our-understanding-of-the-universe/", "تعاون ليغو العلمي"]')
# K271
o='والتقطت أول صورها عن قرب من بُعد 60 كيلومترًا في نوفمبر 2026.'
n='وبدأت في ديسمبر 2026 دراستهما من بُعد 13 إلى 25 كيلومترًا.'
assert len(n)<=len(o),(len(n),len(o))
rep(o,n)
rep('"K271": ["https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-s-first-close-up-view-of-didymos-asteroids", "وكالة الفضاء الأوروبية"]',
    '"K271": ["https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-closes-in-on-worldlet-in-motion", "وكالة الفضاء الأوروبية"]')
# سماء الشهر
rep('\n    {t:"فوييجر 1 يبلغ يومًا ضوئيًا كاملًا عن الأرض",d:new Date(Date.UTC(2026,10,18,10,16)),note:"أول جسم من صنع الإنسان يبتعد مسافة يقطعها الضوء في يوم كامل: نحو 25.9 مليار كيلومتر.",once:true},','')
# معلومات جديدة
cards=json.load(open(os.path.join(N,'growth_2026-12-18.json'),encoding='utf-8'))['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))
i=s.index('\n["K327", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
k=s.index('\n/* النمو الأسبوعي 11 ديسمبر 2026 */\n');k=s.index('\n',k+1);k=s.index('\n',k+1)
s=s[:k]+'\n/* النمو الأسبوعي 18 ديسمبر 2026 */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');'+s[k:]
# وضع المزح
cs=json.load(open(os.path.join(N,'fun_2026-12-18.json'),encoding='utf-8'))['comments']
add=''
for c in cs:
    assert ('\n "'+c['id']+'":[') not in s and ('\n"'+c['id']+'":[') not in s,c['id']
    assert c['type']=='sar' and len(c['text'])<=200,(c['id'],len(c['text']))
    add+='\n "'+c['id']+'":['+json.dumps({"t":c['type'],"x":c['text']},ensure_ascii=False)+'],'
rep('\nconst FUN={','\nconst FUN={'+add)
# الإصدار وسجل التحديثات
rep('الإصدار 3.7.3 · آخر تحديث 17 ديسمبر 2026','الإصدار 3.7.4 · آخر تحديث 18 ديسمبر 2026')
rep('\n {v:"3.7.3",date:"2026-12-17"','\n '+'{v:"3.7.4",date:"2026-12-18",title:"تحديث أسبوعي",items:["اكتمل نشر نتائج جولة الرصد الرابعة لموجات الجاذبية فبلغت الرصود المؤكدة 490، ودخلت المركبة هيرا مرحلة الدراسة التفصيلية للكويكبين، وثلاث معلومات جديدة عن طعام رواد الفضاء وغياب النجوم عن صور القمر ورؤية محطة الفضاء الدولية من الأرض، وثلاثة تعليقات جديدة في «وضع المزح»."]},'+'\n {v:"3.7.3",date:"2026-12-17"')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read()
assert b.count('327 معلومة موثقة')==1
open(B,'w',encoding='utf-8').write(b.replace('327 معلومة موثقة','330 معلومة موثقة'))
print('patch177 ok',len(cards),'entries',len(cs),'comments')
