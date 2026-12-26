# 4.0.1 (التحديث الأسبوعي 25 ديسمبر 2026، نزل بعد 4.0):
#  لا تغيير في المعلومات المؤرخة هذا الأسبوع (التفاصيل في tools/research/notes/weekly_2026-12-25.json).
#  سماء الشهر: البدر العملاق 22 يناير 2027 (ناسا: اكتمال البدر 12:17 بتوقيت غرينتش).
#  حدث الأسبوع: ذروة شهب الربعيات فجر 4 يناير 2027 (المنظمة الدولية للشهب: 03:25 بتوقيت غرينتش).
#  النمو: K361 كيف يدخل رواد الفضاء الحمام، K362 هل يزداد طول رواد الفضاء، K363 ماذا يحدث للإنسان في الفضاء بلا بدلة
#  (tools/research/notes/growth_2026-12-25.json).
#  وضع المزح: ثلاثة تعليقات على K324 وK328 وK330 (tools/research/notes/fun_2026-12-25.json).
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
# معلومات جديدة
cards=json.load(open(os.path.join(N,'growth_2026-12-25.json'),encoding='utf-8'))['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))
i=s.index('\n["K360", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
k=s.index('\n/* 3.1.1، 17 ديسمبر 2026 */\n');k=s.index('\n',k+1);k=s.index('\n',k+1)
assert s[k:k+12]=='\nconst KB = ',s[k:k+20]
s=s[:k]+'\n/* النمو الأسبوعي 25 ديسمبر 2026 */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');'+s[k:]
# وضع المزح
cs=json.load(open(os.path.join(N,'fun_2026-12-25.json'),encoding='utf-8'))['comments']
add=''
for c in cs:
    assert ('\n "'+c['id']+'":[') not in s and ('\n"'+c['id']+'":[') not in s,c['id']
    assert c['type']=='sar' and len(c['text'])<=200,(c['id'],len(c['text']))
    add+='\n "'+c['id']+'":['+json.dumps({"t":c['type'],"x":c['text']},ensure_ascii=False)+'],'
rep('\nconst FUN={','\nconst FUN={'+add)
# سماء الشهر: البدر العملاق 22 يناير 2027
rep('    {t:"الكسوف الكلي فوق جدة ومكة",',
    '    {t:"البدر العملاق: أقرب بدر في 2027",d:new Date(Date.UTC(2027,0,22,12,17)),note:"أقرب بدر في 2027 إلى الأرض، فيبدو أكبر وأسطع قليلًا. يكتمل عصر الجمعة 22 يناير، فانظر إليه في الشرق بعد غروب الشمس. يُرى بالعين.",once:true},\n    {t:"الكسوف الكلي فوق جدة ومكة",')
# حدث الأسبوع
i=s.index('const WEEK_EVENT={');j=s.index('};',i)+2
assert s.count('const WEEK_EVENT=')==1
s=s[:i]+'const WEEK_EVENT={title:"ذروة شهب الربعيات",note:"أول زخة شهب كبيرة في 2027، وذروتها قصيرة قبيل فجر الإثنين 4 يناير. انظر إلى السماء من مكان مظلم بعد منتصف الليل حتى الفجر، وضوء القمر لا يزعج هذه السنة. تُرى بالعين.",date:"2027-01-04",until:"2027-01-06",entry:"K279",after:"مرّت ذروة الربعيات فجر 4 يناير، وتبقى شهبها نشطة حتى 12 يناير."};'+s[j:]
# الإصدار وسجل التحديثات
rep('الإصدار 4.0 · آخر تحديث 26 ديسمبر 2026','الإصدار 4.0.1 · آخر تحديث 27 ديسمبر 2026')
rep('title:"أفق بعد الثقب الأسود",items',
    'title:"أفق بعد الثقب الأسود",fixes:[{v:"4.0.1",date:"2026-12-27",text:"تحديث أسبوعي: البدر العملاق في 22 يناير في «أحداث قادمة»، وذروة شهب الربعيات حدثًا للأسبوع، وثلاث معلومات جديدة عن حمّام رواد الفضاء وزيادة طولهم في الفضاء وما يحدث للإنسان في الفضاء بلا بدلة، وثلاثة تعليقات جديدة في «وضع المزح»."}],items')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read()
assert b.count('360 معلومة موثقة')==1
open(B,'w',encoding='utf-8').write(b.replace('360 معلومة موثقة','363 معلومة موثقة'))
print('patch208 ok',len(cards),'entries',len(cs),'comments')
