# 1.10.2 (التحديث الأسبوعي، 4 ديسمبر 2026):
#  K267: يوروبا كليبر مرّت قرب الأرض في 3 ديسمبر 2026 على ارتفاع 3,228 كم (ناسا، مدونة المهمة 3 ديسمبر 2026).
#  K254: كتالوج GWTC-5.0 (26 مايو 2026): 161 إشارة جديدة من الجزء الثاني لجولة الرصد الرابعة، فصار المجموع 390 (ليغو).
#  حدث الأسبوع: انفصال مركبتي بيبي كولومبو في 9 و10 ديسمبر (وكالة الفضاء الأوروبية، تحديث 23 نوفمبر 2026).
#  النمو: K321 مدة الرحلة إلى المريخ، K322 الصوت في الفضاء (وأُجّلت معلومة سور الصين لأنها سرقت «كم طول سور الصين العظيم»)
#  (tools/research/notes/growth_2026-12-04.json، والأدلة الحرفية في tools/research/notes/weekly_2026-12-04.json).
import os,json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes','growth_2026-12-04.json')
B=os.path.join(D,'..','build_public.py')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
# K267
o='، وتمرّ قرب الأرض في 3 ديسمبر 2026 على بُعد نحو 3,200 كيلومتر.'
n='، ومرّت قرب الأرض في 3 ديسمبر 2026 على ارتفاع 3,228 كيلومترًا.'
assert len(n)<=len(o),(len(n),len(o))
rep(o,n)
rep('"K267": ["https://www.jpl.nasa.gov/news/nasas-europa-clipper-zooming-by-earth-on-way-to-jupiters-icy-moon/", "ناسا"]',
    '"K267": ["https://science.nasa.gov/blogs/europa-clipper/2026/12/03/nasas-europa-clipper-successfully-completes-earth-gravity-assist/", "ناسا"]')
# K254
o='ثم امتدت جولة الرصد الرابعة من 24 مايو 2023 حتى 18 نوفمبر 2025، فرُصدت خلالها لحظيًا نحو 250 إشارة مرشحة، وأسفر تحليل الجزء الأول منها وحده عن 128 حدثًا مهمًا، فصار عدد الرصود المؤكدة أكثر من ضعف ما سبق. وبعدها توقفت المراصد مؤقتًا للصيانة والتطوير.'
n='ثم امتدت جولة الرصد الرابعة من 24 مايو 2023 حتى 18 نوفمبر 2025. وفي 26 مايو 2026 نُشرت نتائج جزئها الثاني، وفيها 161 إشارة جديدة، فبلغ عدد الرصود المؤكدة 390. وما زال الجزء الأخير منها قيد التحليل، ومن المخطط نشره في ديسمبر 2026.'
assert len(n)<=len(o),(len(n),len(o))
rep(o,n)
rep('"K254": ["https://ligo.org/ligo-virgo-kagra-collaboration-successfully-wraps-up-its-fourth-observing-run/", "تعاون ليغو العلمي"]',
    '"K254": ["https://ligo.org/detections/o4b-catalog/", "تعاون ليغو العلمي"]')
# حدث الأسبوع
i=s.index('const WEEK_EVENT={');j=s.index('};',i)+2
s=s[:i]+'const WEEK_EVENT={title:"انفصال مركبتي بيبي كولومبو عند عطارد",note:"من المقرر أن تنفصل المركبة الأوروبية MPO عن المركبة اليابانية «ميو» في مدار عطارد يومي 9 و10 ديسمبر.",date:"2026-12-09",until:"2026-12-12",entry:"K266",after:"كان موعد انفصال المركبتين في 9 و10 ديسمبر، ومن المقرر أن يبدأ العمل العلمي للمهمة في أبريل 2027."};'+s[j:]
# معلومات جديدة
cards=json.load(open(N,encoding='utf-8'))['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))
i=s.index('\n["K320", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
k=s.index('\nObject.assign(SRC,{"K320": ');k=s.index('\n',k+1)
s=s[:k]+'\n/* النمو الأسبوعي 4 ديسمبر 2026 */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');'+s[k:]
# الإصدار وسجل التحديثات
rep('<small class="ver">الإصدار 1.10.1 · آخر تحديث 2 ديسمبر 2026</small>','<small class="ver">الإصدار 1.10.2 · آخر تحديث 4 ديسمبر 2026</small>')
rep('title:"للطلاب وللمعلمين",fixes:[{v:"1.10.1"','title:"للطلاب وللمعلمين",fixes:[{v:"1.10.2",date:"2026-12-04",text:"تحديث أسبوعي: مرور يوروبا كليبر قرب الأرض، وعدد إشارات موجات الجاذبية المؤكدة، وحدث الأسبوع، ومعلومتان جديدتان عن مدة الرحلة إلى المريخ والصوت في الفضاء، وثلاثة تعليقات جديدة في «وضع المزح»."},{v:"1.10.1"')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read()
assert b.count('320 معلومة موثقة')==1
open(B,'w',encoding='utf-8').write(b.replace('320 معلومة موثقة','322 معلومة موثقة'))
print('patch93 ok',len(cards),'entries')
