# 4.2.1 (التحديث الأسبوعي 1 يناير 2027، بعد 4.2):
#  لا تغيير في المعلومات المؤرخة هذا الأسبوع (التفاصيل في tools/research/notes/weekly_2027-01-01.json).
#  سماء الشهر: القمر قرب المشتري والمريخ مساء 23 يناير 2027 (ناشيونال جيوغرافيك والمرصد الملكي في غرينتش).
#  حدث الأسبوع: اختبار تعبئة صاروخ أرتميس 3 بالوقود، لا يسبق 6 يناير 2027 (ناسا).
#  النمو: K447 الزراعة في الفضاء، K448 كيف يتواصل رواد الفضاء مع الأرض، K449 زلازل المريخ
#  (tools/research/notes/growth_2027-01-01.json، وصيغها في tools/ai/aq/newkb.py فيتدرب عليها المخ).
#  وضع المزح: ثلاثة تعليقات على K427 وK438 وK426 (tools/research/notes/fun_2027-01-01.json).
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
cards=json.load(open(os.path.join(N,'growth_2027-01-01.json'),encoding='utf-8'))['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))
i=s.index('\n["K446", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
rep('\nconst KB = [\n','\n/* النمو الأسبوعي 1 يناير 2027 */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');\nconst KB = [\n')
# وضع المزح
cs=json.load(open(os.path.join(N,'fun_2027-01-01.json'),encoding='utf-8'))['comments']
add=''
for c in cs:
    assert ('\n "'+c['id']+'":[') not in s and ('\n"'+c['id']+'":[') not in s,c['id']
    assert c['type']=='sar' and len(c['text'])<=200,(c['id'],len(c['text']))
    add+='\n "'+c['id']+'":['+json.dumps({"t":c['type'],"x":c['text']},ensure_ascii=False)+'],'
rep('\nconst FUN={','\nconst FUN={'+add)
# سماء الشهر: القمر قرب المشتري والمريخ 23 يناير 2027
rep('    {t:"الكسوف الكلي فوق جدة ومكة",',
    '    {t:"القمر قرب المشتري والمريخ",d:new Date(Date.UTC(2027,0,23,18,0)),note:"مساءً، بعد شروق القمر في الشرق، يظهر قريبًا من المشتري اللامع، ومعهما نجم قلب الأسد. وفي الليلة التالية يصنع القمر مع المشتري والمريخ الأحمر مثلثًا ضيقًا. يُرى بالعين.",once:true},\n    {t:"الكسوف الكلي فوق جدة ومكة",')
# حدث الأسبوع
i=s.index('const WEEK_EVENT={');j=s.index('};',i)+2
assert s.count('const WEEK_EVENT=')==1
s=s[:i]+'const WEEK_EVENT={title:"اختبار وقود صاروخ أرتميس 3",note:"تملأ ناسا صاروخ أرتميس 3 بالوقود على منصة الإطلاق، دون مركبة أوريون، لتجرّب وصلات جديدة وطريقة محدّثة لتعبئة الوقود، وموعد الاختبار لا يسبق الأربعاء 6 يناير.",date:"2027-01-06",until:"2027-01-08",entry:"K265",after:"كان موعد الاختبار لا يسبق 6 يناير، وتعلن ناسا نتيجته حين ينتهي."};'+s[j:]
# الإصدار وسجل التحديثات
rep('الإصدار 4.2 · آخر تحديث 28 ديسمبر 2026','الإصدار 4.2.1 · آخر تحديث 1 يناير 2027')
rep('{v:"4.2",date:"2026-12-28",title:"«اسأل أفق» يفهمك",items:',
    '{v:"4.2",date:"2026-12-28",title:"«اسأل أفق» يفهمك",fixes:[{v:"4.2.1",date:"2027-01-01",text:"تحديث أسبوعي: القمر قرب المشتري والمريخ مساء 23 يناير في «أحداث قادمة»، واختبار الوقود لصاروخ أرتميس 3 حدثًا للأسبوع، وثلاث معلومات جديدة عن الزراعة في الفضاء وكيف يتواصل رواد الفضاء مع الأرض وزلازل المريخ، وثلاثة تعليقات جديدة في «وضع المزح»."}],items:')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read()
assert b.count('446 معلومة موثقة')==1
open(B,'w',encoding='utf-8').write(b.replace('446 معلومة موثقة','449 معلومة موثقة'))
print('patch215 ok',len(cards),'entries',len(cs),'comments')
