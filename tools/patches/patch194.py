# 3.18 (2): «اسأل أفق» للأسئلة الطويلة (بطلب خالد «سوها كلها»، 21 ديسمبر 2026).
# الأسئلة الطويلة تبدأ غالبًا بحكاية («امس طلعنا البر مع ابوي…»، «قريت تغريده…») ثم السؤال. كلمات الحكاية لا توجد في الموسوعة،
# و«التغطية» تعطي الكلمة الغائبة عن الموسوعة أثقل وزن، فيعتذر أفق مع أنه يعرف الجواب. صار searchKB (حين يعتذر عن سؤال طويل):
# 1) يعيد البحث بلا كلمات الحكاية (KSTORY: من يحكي، وأين، ومن أين سمع)، ويجيب إن نجحت قاعدة الجواب العادية نفسها؛
# 2) وإلا يجيب إذا اتفق شيئان مستقلان على المعلومة نفسها: البحث بالكلمات (درجة 3 فأكثر، ومتقدمة على التي تليها 20%)
#    وطبقة القرار (احتمال 40% فأكثر، والسؤال من موضوع الموسوعة، ولا حارس موضوع). ولا يمس الأسئلة القصيرة ولا ما كان يجيبه.
# الحدود اختيرت على مجموعة train في tools/tests/ask_full.json وحدها، وقيست بعدها على الباقي (الأرقام في tools/README.md).
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:80])
    s=s.replace(o,n)
assert 'function searchKB1(' not in s,'already applied'
rep('function searchKB(q){\n  kReady();const qt=[...new Set(ktoks(q))]; if(!qt.length) return [];',
'''/* 3.18: الأسئلة الطويلة. كلمات الحكاية (من يحكي، وأين، ومن أين سمع) لا تحدد موضوع السؤال، وغيابها عن الموسوعة يثقل «التغطية» */
const KSTORY_W=("امس البارحه اليوم كنت كنا قريت قرات قرأت شفت شاهدت سمعت لقيت لاحظت انتبهت استغربت حسيت احس احسب حسبت اظن ظنيت توقعت "+
 "ابوي امي اخوي اختي جدي جدتي خالي عمي خالتي عمتي ولدي بنتي اهلي صاحبي صديقي خويي خوياي اخوياي الشباب ربعي اصحابي زميلي واحد وحده "+
 "المعلم المعلمه الاستاذ الاستاذه الدكتور المدرس المدرسه الفصل الحصه حصة الجامعه الكليه "+
 "القروب تويتر تغريده تيك توك تيكتوك سناب يوتيوب انستا مقطع فيديو وثائقي فلم مسلسل خبر مقال بوست تعليق التعليقات "+
 "سالني سألني سالت سألت قلت قال قالت قالوا يقول يقولون تقول وقال وقالت وقلت جلسنا طلعنا رحنا نمنا سافرنا طالع طالعين "+
 "البر الاستراحه المخيم الكشته البيت السياره الطريق "+
 "ماعرفت عرفت ماعرف اجاوبه اجاوبها يجاوبني جاوبني حيرني حيرتني فهمت افهم ابي اعرف ودي ابغى ابغي نفسي اتمنى "+
 "مصر متاكد متأكد مقتنع صدقت ماصدقت اتناقش تناقشنا نتناقش نقاش زعلان مستغرب فضولي");
let KSTORY=null;
function kStory(q){if(!KSTORY)KSTORY=new Set(KSTORY_W.split(/\\s+/).flatMap(w=>ktoks(w)));
  const raw=q.split(/\\s+/),keep=raw.filter(r=>{const t=ktoks(r);return !t.length||!t.every(x=>KSTORY.has(x));});
  return keep.length<raw.length&&keep.some(r=>ktoks(r).length)?keep.join(" "):null;}
/* سؤال طويل: سبع كلمات فأكثر بعد كلمات الصياغة (KFILL)، فلا تغيّر «طيب» في أوله الجواب */
const kLong=q=>ktoks(q).filter(w=>!KFILL.has(w)).length>=7;
function searchKB(q){const r=searchKB1(q);if(kbPick(r)||!kLong(q))return r;
  /* 1) السؤال نفسه بلا الحكاية */
  const s=kStory(q),r2=s?searchKB1(s):r;if(s&&kbPick(r2)){r2.focus=s;return r2;}
  /* 2) يتفق البحث بالكلمات وطبقة القرار على معلومة واحدة */
  const a=r2[0],b=r2[1],m=r2.pm;
  if(a&&m&&!r2.pqVeto&&m.id===a.e.id&&m.pa>=.4&&!m.blk&&ASKM&&m.dom>=ASKM.dm&&a.score>=3&&a.rank>=1.2*(b?b.rank:0)&&!kbWeak(a)&&!kbOff(r2)){
    a.agree=1;r2.focus=s||q;return r2;}
  return r;}
function searchKB1(q){
  kReady();const qt=[...new Set(ktoks(q))]; if(!qt.length) return [];''')
rep('function kbPick(hits){const h=hits[0];if(h&&h.pq)return h;','function kbPick(hits){const h=hits[0];if(h&&(h.pq||h.agree))return h;')
open(P,'w',encoding='utf-8').write(s)
print('patch194 ok')
