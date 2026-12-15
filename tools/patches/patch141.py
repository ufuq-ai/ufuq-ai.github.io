# 2.9.1 (16 ديسمبر 2026)، يُطبَّق بعد patch143 (2.9)، بعد فحص الروابط الأسبوعي وبموافقة خالد («سو افضل الخيارات»).
# 1) K65 (انقراض الديناصورات): المصدر صار متحف التاريخ الطبيعي في لندن بدل بريتانيكا (لم نقدر أن نفتحها للتحقق)،
#    وصفحته تذكر الفوهة والمناخ ودور البراكين، وتقدّر قطر الكويكب بـ10 إلى 15 كم، فصار الرقم مثلها.
#    https://www.nhm.ac.uk/discover/how-an-asteroid-caused-extinction-of-dinosaurs.html
# 2) K63 (زخات الشهب): كان «نحو 100» لكل الزخات. صفحات ناسا: التوأميات نحو 150، والبرشاويات 50 إلى 100، في سماء مظلمة.
#    الرابط بقي صفحة ناسا العامة للزخات، وفيها رابط صفحة كل زخة.
# 3) بطاقة «ليالي السماء» (SKY_SHOWERS) تفتح K63 وكان فيها 120 للتوأميات، فصارت 150 مثل K63 وK280.
import os
D=os.path.dirname(os.path.abspath(__file__))
def edit(rel,pairs):
    P=os.path.join(D,'..',*rel.split('/'))
    s=open(P,encoding='utf-8').read()
    for o,n,c in pairs:
        assert s.count(o)==c,(rel,s.count(o),o[:80])
        s=s.replace(o,n)
    open(P,'w',encoding='utf-8').write(s)

DINO=('اصطدم كويكب يقارب قطره 10 كم بالأرض','اصطدم كويكب قطره نحو 10 إلى 15 كم بالأرض',1)
SHOW=('في سماء مظلمة جدًا قد يصل معدل بعضها في الذروة إلى نحو 100 شهاب في الساعة، لكن الراصد يرى عادة أقل من ذلك.',
      'في سماء مظلمة جدًا قد يصل معدل التوأميات في الذروة إلى نحو 150 شهابًا في الساعة، والبرشاويات إلى نحو 100، لكن الراصد يرى عادة أقل من ذلك.',1)

edit('src/ai-horizon.html',[DINO,SHOW,
 ('"K65": ["https://www.britannica.com/place/Chicxulub", "بريتانيكا"]',
  '"K65": ["https://www.nhm.ac.uk/discover/how-an-asteroid-caused-extinction-of-dinosaurs.html", "متحف التاريخ الطبيعي في لندن"]',1),
 ('قد ترى حتى 120 شهابًا في الساعة في سماء مظلمة تمامًا','قد ترى حتى 150 شهابًا في الساعة في سماء مظلمة تمامًا',1),
 ('الإصدار 2.9 · آخر تحديث 16 ديسمبر 2026','الإصدار 2.9.1 · آخر تحديث 16 ديسمبر 2026',1),
 ('وتميّز الكوكب الحقيقي من الإنذار الكاذب."]}','وتميّز الكوكب الحقيقي من الإنذار الكاذب."],fixes:[{v:"2.9.1",date:"2026-12-16",text:"معلومة زخات الشهب صارت أدق: التوأميات قد تصل إلى نحو 150 شهابًا في الساعة في سماء مظلمة جدًا، والبرشاويات إلى نحو 100. ومعلومة انقراض الديناصورات صار مصدرها متحف التاريخ الطبيعي في لندن، وقطر الكويكب فيها نحو 10 إلى 15 كم."}]}',1)])

edit('src/en/content.json',[DINO,SHOW,
 ('an asteroid about 10 km across hit Earth','an asteroid about 10 to 15 km across hit Earth',1),
 ('Under a very dark sky, some of them can reach about 100 meteors an hour at their peak, but observers usually see fewer than that.',
  'Under a very dark sky, the Geminids can reach about 150 meteors an hour at their peak, and the Perseids about 100, but observers usually see fewer than that.',1),
 ('  "متحف المتروبوليتان": "The Metropolitan Museum of Art",\n',
  '  "متحف التاريخ الطبيعي في لندن": "Natural History Museum, London",\n  "متحف المتروبوليتان": "The Metropolitan Museum of Art",\n',1)])

edit('README.md',[('**2.7.1 (15 ديسمبر 2026، `patch138.py`):**',
 '**2.9.1 (16 ديسمبر 2026، `patch141.py`، بعد `patch143.py`):** بعد فحص الروابط الأسبوعي وبموافقة خالد: مصدر K65 صار متحف التاريخ الطبيعي في لندن بدل بريتانيكا، وقطر الكويكب فيها 10 إلى 15 كم. ومعدل الزخات في K63 وبطاقة «ليالي السماء» صار كما في صفحات ناسا (التوأميات نحو 150، والبرشاويات حتى 100). فإن تغيّر الرقم فغيّره في K63 وK280 و`SKY_SHOWERS` معًا.\n\n**2.7.1 (15 ديسمبر 2026، `patch138.py`):**',1)])
print('ok')
