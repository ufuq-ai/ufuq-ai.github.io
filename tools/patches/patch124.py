# 2.4.1 (التحديث الأسبوعي، 11 ديسمبر 2026):
#  K266: انفصال مركبتي بيبي كولومبو (MPO وميو) ليلة 9 إلى 10 ديسمبر 2026 بنجاح (وكالة الفضاء الأوروبية، صفحة التحديثات المباشرة).
#  K273: تيانوين-2 جمعت أول عينة من الكويكب كاموأوليوا في 5 ديسمبر 2026، وتعود في أبريل 2027 (شينخوا عن إدارة الفضاء الوطنية الصينية).
#  حدث الأسبوع: ذروة شهب التوأميات ليلة 13 إلى 14 ديسمبر (ناسا، مدونة Watch the Skies 8 ديسمبر 2026).
#  النمو: K323 لماذا لا نشعر بدوران الأرض، K324 لماذا نرى القمر في النهار، K325 كيف ينام رواد الفضاء
#  (tools/research/notes/growth_2026-12-11.json، والأدلة الحرفية للتحديثات في tools/research/notes/weekly_2026-12-11.json).
import os,json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes','growth_2026-12-11.json')
B=os.path.join(D,'..','build_public.py')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
# K266
o='، ثم دخلت المركبة مدار عطارد في 21 نوفمبر 2026، وأكدت وكالة الفضاء الأوروبية نجاح دخولها المدار. ومن المقرر أن تنفصل المركبتان عن بعضهما في 9 و10 ديسمبر 2026، ويبدأ العمل العلمي في أبريل 2027.'
n='، ثم دخلت المركبة مدار عطارد في 21 نوفمبر 2026. وليلة 9 إلى 10 ديسمبر 2026 انفصلت المركبتان، وأكدت وكالة الفضاء الأوروبية نجاح الانفصال. ومن المقرر أن يبدأ العمل العلمي في أبريل 2027.'
assert len(n)<=len(o),(len(n),len(o))
rep(o,n)
rep('"K266": ["https://www.euronews.com/2026/11/22/bepicolombo-space-probe-enters-mercurys-orbit-after-eight-year-journey", "يورونيوز"]',
    '"K266": ["https://www.esa.int/articles/about-us/directorates/science/bepicolombo/latest-updates-bepicolombo-s-arrival-at-mercury", "وكالة الفضاء الأوروبية"]')
i=s.index('\n["K266", ');j=s.index('\n',i+1)
assert s[i:j].endswith('"", "يورونيوز"],')
s=s[:i]+s[i:j][:-len('"يورونيوز"],')]+'"وكالة الفضاء الأوروبية"],'+s[j:]
# K273
o='وصلت المركبة إليه في صيف 2026، وأظهرت صورها أن عرضه نحو 20 مترًا فقط. ومن المخطط أن تغادره في أبريل 2027 وتعيد كبسولة العينات إلى صحراء غوبي في نوفمبر 2027، ثم تتجه إلى المذنب 311P لتصله عام 2035.'
n='وفي 5 ديسمبر 2026 لمسته المركبة وجمعت أول عينة منه، بحسب إدارة الفضاء الوطنية الصينية، وهو أصغر جرم جُمعت منه عينات في العالم. وستواصل جمع العينات حتى تغادره عائدة إلى الأرض في أبريل 2027.'
assert len(n)<=len(o),(len(n),len(o))
rep(o,n)
rep('"K273": ["https://www.astronomy.com/space-exploration/tianwen-2-arrives-at-target-asteroid-kamo%CA%BBoalewa/", "مجلة Astronomy"]',
    '"K273": ["https://www.news.cn/tech/20261205/1135a39b9142453389f28e5086a75c64/c.html", "وكالة شينخوا (عن إدارة الفضاء الوطنية الصينية)"]')
i=s.index('\n["K273", ');j=s.index('\n',i+1)
assert s[i:j].endswith('"", "مجلة Astronomy"],')
s=s[:i]+s[i:j][:-len('"مجلة Astronomy"],')]+'"وكالة شينخوا (عن إدارة الفضاء الوطنية الصينية)"],'+s[j:]
# حدث الأسبوع
i=s.index('const WEEK_EVENT={');j=s.index('};',i)+2
s=s[:i]+'const WEEK_EVENT={title:"ذروة شهب التوأميات",note:"تبلغ زخة التوأميات ذروتها ليلة 13 إلى 14 ديسمبر، والقمر هلال يغيب مبكرًا فتكون السماء مظلمة، فارصدها بعد منتصف الليل بعيدًا عن أضواء المدينة.",date:"2026-12-13",until:"2026-12-15",entry:"K63",after:"كانت ذروة التوأميات ليلة 13 إلى 14 ديسمبر، وتبقى الزخة نشطة حتى 17 ديسمبر تقريبًا."};'+s[j:]
# معلومات جديدة
cards=json.load(open(N,encoding='utf-8'))['entries']
assert all(('\n["'+c['id']+'", ') not in s for c in cards),'already applied'
for c in cards: assert len(c['a'])<=700,(c['id'],len(c['a']))
i=s.index('\n["K322", ');j=s.index('\n',i+1)
assert s[j+1:j+3]=='];',s[j+1:j+10]
s=s[:j]+''.join('\n'+json.dumps([c['id'],c['section'],c['q'],c['keywords'],c['a'],c['tag'],c['source_name']],ensure_ascii=False)+',' for c in cards)+s[j:]
k=s.index('\n/* النمو الأسبوعي 4 ديسمبر 2026 */\n');k=s.index('\n',k+1);k=s.index('\n',k+1)
s=s[:k]+'\n/* النمو الأسبوعي 11 ديسمبر 2026 */\nObject.assign(SRC,'+json.dumps({c['id']:[c['url'],c['source_name']] for c in cards},ensure_ascii=False)+');'+s[k:]
# الإصدار وسجل التحديثات
rep('<small class="ver">الإصدار 2.4 · آخر تحديث 11 ديسمبر 2026</small>','<small class="ver">الإصدار 2.4.1 · آخر تحديث 11 ديسمبر 2026</small>')
rep('دون أي بيانات شخصية. التفاصيل في «الحقوق وشروط الاستخدام» في صفحة «عن المشروع»."]},',
    'دون أي بيانات شخصية. التفاصيل في «الحقوق وشروط الاستخدام» في صفحة «عن المشروع»."],fixes:[{v:"2.4.1",date:"2026-12-11",text:"تحديث أسبوعي: انفصال مركبتي بيبي كولومبو عند عطارد، وأول عينة جمعتها تيانوين-2 من كويكب، وحدث الأسبوع، وثلاث معلومات جديدة عن سبب عدم شعورنا بدوران الأرض ورؤية القمر في النهار ونوم رواد الفضاء، وثلاثة تعليقات جديدة في «وضع المزح»."}]},')
open(P,'w',encoding='utf-8').write(s)
b=open(B,encoding='utf-8').read()
assert b.count('322 معلومة موثقة')==1
open(B,'w',encoding='utf-8').write(b.replace('322 معلومة موثقة','325 معلومة موثقة'))
print('patch124 ok',len(cards),'entries')
