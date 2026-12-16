# 3.1.1 (17 ديسمبر 2026): سؤال «الفرق بين الفيزياء الفلكية وعلوم الفضاء، وأين تُدرّس؟» كان يأخذ بطاقة «كيف أصبح رائد فضاء؟».
#  الإصلاح: معلومتان جديدتان موثقتان بدل تخفيف القاعدة:
#  K326 الفرق بين الفيزياء الفلكية وعلوم الفضاء (ناسا، ورقة حقائق مديرية المهام العلمية: مجالات البحث العلمي)
#  K327 أين تُدرس علوم الفلك والفضاء في السعودية (صفحة قسم الفلك وعلوم الفضاء، كلية العلوم، جامعة الملك عبدالعزيز)
import os,json
D=os.path.dirname(os.path.abspath(__file__))
T=os.path.join(D,'..')
def edit(rel,pairs):
    p=os.path.join(T,rel);s=open(p,encoding='utf-8').read()
    for o,n in pairs:
        assert s.count(o)==1,(rel,s.count(o),o[:80]);s=s.replace(o,n)
    open(p,'w',encoding='utf-8').write(s)

U326='https://nasa.gov/wp-content/uploads/2023/09/smd-fact-sheet-1.pdf'
U327='https://kau.edu.sa/faculty/en/science/page/astronomy-and-space-department'
KAU='جامعة الملك عبدالعزيز'
F=[
 dict(id='K326',sec='astrophysics',q='ما الفرق بين الفيزياء الفلكية وعلوم الفضاء؟',
  kw='الفرق بين الفيزياء الفلكية وعلوم الفضاء فرق فيزياء فلكية علوم فضاء علم الفضاء مجال الفيزياء الفلكية مجال علوم الفضاء وش الفرق بين الفلك والفضاء فيزياء الشمس علوم الكواكب astrophysics space science heliophysics planetary science',
  a='الفيزياء الفلكية جزء من علوم الفضاء. فهي تدرس الكون نفسه بقوانين الفيزياء: من البحث عن الكواكب حول النجوم إلى نشأة الكون وتطوره وبنيته ومصيره. أما علوم الفضاء فأوسع منها، فناسا مثلًا تقسم أبحاثها العلمية إلى: الفيزياء الفلكية، وعلوم الكواكب التي تستكشف المجموعة الشمسية وأصلها، وفيزياء الشمس التي تدرس الشمس وأثرها على الأرض وطقس الفضاء، وعلوم الأرض التي ترصد كوكبنا من الفضاء، وعلوم الأحياء والفيزياء في بيئة الفضاء.',
  src='ناسا',url=U326,
  en_t='What is the difference between astrophysics and space science?',
  en_a='Astrophysics is one part of space science. It uses the laws of physics to study the universe itself, from the search for planets around other stars to the origin, evolution, structure and fate of the universe. Space science is broader. NASA, for example, divides its science research into astrophysics; planetary science, which explores the solar system and its origins; heliophysics, which studies the Sun, its effects on Earth and space weather; Earth science, which observes our planet from space; and biological and physical sciences in the space environment.'),
 dict(id='K327',sec='exploration',q='أين أدرس الفلك وعلوم الفضاء في السعودية؟',
  kw='أين أدرس الفلك وين ادرس فلك وين ادرس علوم الفضاء دراسة الفلك في السعودية جامعة تدرس الفلك الكليات التي تدرس الفلك كلية العلوم قسم الفلك وعلوم الفضاء جامعة الملك عبدالعزيز جدة بكالوريوس فيزياء فلك ماجستير دكتوراه',
  a='في كلية العلوم بجامعة الملك عبدالعزيز في جدة قسم اسمه «الفلك وعلوم الفضاء»، يمنح درجة البكالوريوس في الفيزياء والفلك، وفيه برنامجا ماجستير ودكتوراه. ويدرس فيه الطلاب الأجرام السماوية والثقوب السوداء والموجات الثقالية وأبحاث الفضاء. وتختلف شروط القبول من سنة لأخرى، فراجعها في موقع الجامعة قبل التقديم.',
  src=KAU,url=U327,
  en_t='Where can I study astronomy and space science in Saudi Arabia?',
  en_a='The Faculty of Science at King Abdulaziz University in Jeddah has an Astronomy and Space Sciences department. It awards a bachelor\'s degree in physics and astronomy, and it also has master\'s and PhD programmes. Students there study celestial bodies, black holes, gravitational waves and space research. Admission rules change from year to year, so check them on the university\'s website before you apply.'),
]
SRC='src/ai-horizon.html'
s=open(os.path.join(T,SRC),encoding='utf-8').read()
i=s.index('\n["K325", ');j=s.index('\n',i+1)
row325=s[i+1:j]
rows=''.join('\n'+json.dumps([f['id'],f['sec'],f['q'],f['kw'],f['a'],'',f['src']],ensure_ascii=False)+',' for f in F)
k=s.index('/* النمو الأسبوعي 11 ديسمبر 2026 */\n');k=s.index('\n',s.index('\n',k)+1)
srcline=s[s.index('/* النمو الأسبوعي 11 ديسمبر 2026 */\n'):k]
edit(SRC,[
 (row325, row325+rows[1:].rstrip(',')+',' if False else row325+rows),
 (srcline, srcline+'\n/* 3.1.1، 17 ديسمبر 2026 */\nObject.assign(SRC,'+json.dumps({f['id']:[f['url'],f['src']] for f in F},ensure_ascii=False)+');'),
 ('{v:"3.1",date:"2026-12-17",title:"أقرب وأنعم",items:[',
  '{v:"3.1",date:"2026-12-17",title:"أقرب وأنعم",fixes:[{v:"3.1.1",date:"2026-12-17",text:"سؤال «ما الفرق بين الفيزياء الفلكية وعلوم الفضاء؟ وأين تُدرّس؟» صار له جواب حقيقي بدل بطاقة «كيف أصبح رائد فضاء؟»: معلومتان جديدتان موثقتان، واحدة عن الفرق بين المجالين من ناسا، وواحدة عن قسم الفلك وعلوم الفضاء في جامعة الملك عبدالعزيز."}],items:['),
 ('الإصدار 3.1 · آخر تحديث 17 ديسمبر 2026','الإصدار 3.1.1 · آخر تحديث 17 ديسمبر 2026'),
])
# English edition
cp=os.path.join(T,'src','en','content.json');c=json.load(open(cp,encoding='utf-8'))
assert not any(x['id'] in ('K326','K327') for x in c['facts'])
for f in F:c['facts'].append({'id':f['id'],'t':f['en_t'],'a':f['en_a'],'ar':{'t':f['q'],'a':f['a'],'tag':''}})
if isinstance(c['sources'],dict):c['sources'].setdefault(KAU,'King Abdulaziz University')
else:raise SystemExit('sources is not a dict')
json.dump(c,open(cp,'w',encoding='utf-8'),ensure_ascii=False,indent=1);open(cp,'a',encoding='utf-8').write('\n')
edit('build_public.py',[('325 معلومة موثقة','327 معلومة موثقة')])
# test: the question now has its own answer, plus a few phrasings of the two new facts
edit('tests/ask.js',[
 ('["خارج","ما هو الفرق بين مجال الفيزياء الفلكية ومجال علوم الفضاء؟ وما هي الكليات التي تُدرّس هذه المجالات؟","none"],',
  '["صيغة","ما هو الفرق بين مجال الفيزياء الفلكية ومجال علوم الفضاء؟ وما هي الكليات التي تُدرّس هذه المجالات؟",["K326","K327"]], // 3.1.1: كان none قبل K326 وK327'),
 ('const GROUPS=[','const CHECK12=[\n ["عامية","وش الفرق بين الفيزياء الفلكية وعلوم الفضاء","K326"],\n ["صيغة","هل الفيزياء الفلكية هي نفسها علوم الفضاء؟","K326"],\n ["عامية","وين ادرس فلك بالسعودية","K327"],\n ["صيغة","ما الجامعات التي تدرّس علوم الفضاء في السعودية؟","K327"],\n ["خارج","وين ادرس طب بالسعودية","none"],\n];\nconst GROUPS=['),
 (',["check11 2.6.2",CHECK11]];',',["check11 2.6.2",CHECK11],["check12 3.1.1",CHECK12]];'),
])
print('patch164 ok')
