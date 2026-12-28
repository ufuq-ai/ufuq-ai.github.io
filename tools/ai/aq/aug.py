import random,re
KB=["ضصثقفغعهخحجد","شسيبلاتنمكط","ئءؤرىةوزظ"]
PRE="طيب|ممكن تقول لي|يا افق|عندي سؤال|ابي اعرف|بسألك|لو سمحت|بالله|سؤال|قول لي|تعرف|طب|اخوي يسأل|ابغى اعرف|علمني|ممكن اعرف|هلا|السلام عليكم|ودي اعرف|سؤال غبي|محتار|تكفى|ياخي|اسمع|اقول|صدق|يعني|والله ابي اعرف|مره محتار|سؤال سريع|ممكن سؤال|عندي استفسار|لو تكرمت|يا رجال|وربي|طيب سؤال|ولدي يسأل|المعلم سألنا|حبيت اسأل|بس سؤال|اخبرني|نبي نعرف|تدري|عطني|ما فهمت|معليش".split('|')
POST="لو سمحت|بليز|الله يسعدك|بسرعة|بالتفصيل|باختصار|يا افق|اذا تعرف|ما ادري|شكرا|عشان المدرسة|بالضبط|ممكن تشرح|طيب|ساعدني|ضروري|تكفى|جاوبني|بالعامي|يا اخي|الحين|اشرح لي|وش السالفة|يا غالي|ابي جواب|للبحث حقي|مو فاهم|بس بسرعة|فديتك|عندي اختبار|صدق|يعني|والله|ببساطة|ياخي|من جد|علميا".split('|')
Q={"وش":["ايش","شنو","وشو","ما","ايه","اش","شو","وش هو","وشهو"],"ايش":["وش","شنو","اش","ما هو"],"ليش":["ليه","لماذا","لش","وشوله","علاش","وش سبب","لويش"],"ليه":["ليش","لماذا"],"لماذا":["ليش","ليه"],"كم":["قد ايش","كام","بكم"],"وين":["فين","اين"],"اين":["وين","فين"],"كيف":["شلون","كيفية","ازاي","وشلون"],"مين":["منو","من","مين هو"],"من":["مين"],"متى":["متي","امتى","اي وقت"],"هل":["","هو"],"فيه":["يوجد","في"],"يوجد":["فيه"],"اللي":["الي","الذي"],"الحين":["الان","دحين"],"ما":["وش","ايش"],"يصير":["يحدث","يصيرر"],"يحدث":["يصير"],"اشوف":["اطالع","ارى","اناظر"],"نشوف":["نرى","نطالع"],"الارض":["الأرض","كوكب الارض"],"نرى":["نشوف"],"كبير":["ضخم"],"اكبر":["اضخم"],"السماء":["السما"],"سماء":["سما"],"ماء":["موية","مويه","ماي"],"الماء":["الموية"],"مو":["مب","ليس"],"توجد":["فيه"],"الثقب":["ثقب"],"الشمس":["شمس"],"القمر":["قمر"]}
def near(c):
    for r in KB:
        i=r.find(c)
        if i>=0:return r[max(0,min(len(r)-1,i+random.choice([-1,1])))]
    return c
def typo(q):
    w=q.split();L=[i for i,x in enumerate(w) if len(x)>=3]
    if not L:return q
    i=random.choice(L);a=list(w[i]);k=random.randrange(len(a));t=random.random()
    if t<.25 and k<len(a)-1:a[k],a[k+1]=a[k+1],a[k]
    elif t<.5:del a[k]
    elif t<.7:a.insert(k,a[k])
    else:a[k]=near(a[k])
    w[i]=''.join(a);return ' '.join(w)
OR=[('[أإآ]','ا'),('ة(?= |$)','ه'),('ى(?= |$)','ي'),('ي(?= |$)','ى'),('ض','ظ'),('ظ','ض'),('ذ','د'),('ئ','ي'),('ه(?= |$)','ة'),('ث','ت'),('ص','س'),('س','ص'),('ط','ت'),('ق','ك'),('ج','ق'),('غ','ق'),('غ','ج'),('اء(?= |$)','ا'),('ال','ل'),('و(?= |$)','وا')]
def ortho(q):
    for _ in range(random.choice([1,2])):
        a,b=random.choice(OR);m=list(re.finditer(a,q))
        if m:
            if random.random()<.5:q=re.sub(a,b,q)
            else:
                x=random.choice(m);q=q[:x.start()]+b+q[x.end():]
    return q
def word(q):
    w=q.split();L=[i for i,x in enumerate(w) if x in Q]
    if L:
        i=random.choice(L);w[i]=random.choice(Q[w[i]])
    return ' '.join(w)
def elong(q):
    w=q.split();i=random.randrange(len(w));k=random.randrange(len(w[i]));w[i]=w[i][:k+1]+w[i][k]*random.randint(1,4)+w[i][k+1:];return ' '.join(w)
def glue(q):
    s=[i for i,c in enumerate(q) if c==' ']
    if not s:return q
    k=random.choice(s);return q[:k]+q[k+1:]
def split(q):
    w=q.split();i=random.randrange(len(w))
    if len(w[i])<5:return q
    k=random.randrange(2,len(w[i])-1);w[i]=w[i][:k]+' '+w[i][k:];return ' '.join(w)
def order(q):
    w=q.split()
    if len(w)<3:return q
    if random.random()<.6:
        k=1 if random.random()<.7 else 2
        return ' '.join(w[k:]+w[:k])
    i=random.randrange(len(w)-1);w[i],w[i+1]=w[i+1],w[i];return ' '.join(w)
STOP=set('هو هي هل اللي في على من عن هذا هذه فيه كل مع الذي التي وش ايش ما يعني ان'.split())
def drop(q):
    w=q.split()
    if len(w)<3:return q
    L=[i for i,x in enumerate(w) if x in STOP] if random.random()<.7 else list(range(len(w)))
    if L:del w[random.choice(L)]
    return ' '.join(w)
def pre(q):return random.choice(PRE)+random.choice([' ','، '])+q
def post(q):return q+random.choice([' ','، '])+random.choice(POST)
def waw(q):return 'و'+q
OPS=[(word,.35),(ortho,.4),(drop,.15),(order,.12),(typo,.4),(typo,.12),(elong,.12),(split,.03),(pre,.28),(post,.22),(glue,.1),(waw,.04)]
def vary(q,s=1.0):
    q=re.sub('[؟?!.,،؛:]+',' ',q);q=re.sub(r'\s+',' ',q).strip()
    if random.random()<.15:return q
    for f,p in OPS:
        if random.random()<p*s:
            r=f(q)
            if len(r.split())>0:q=r
    return q

ST1="امس كنا في البر وطالعت السما|كنت اتكلم مع اخوي وقال لي معلومة وما صدقته|المعلم اليوم سألنا سؤال وما عرفت اجاوب|شفت مقطع في التيك توك وشككت في الكلام|قريت مقال قبل النوم وحيرني|عندي بحث للمدرسة واحتاج معلومة صحيحة|صديقي يقول كلام غريب وابي اتاكد|جلسنا نتناقش انا وابوي|طلعنا رحلة امس والجو كان حلو|من زمان وانا افكر في هذا الشي|عندي سؤال يحيرني من زمان|بنتي الصغيرة سألتني وما عرفت ارد عليها|ولدي عمره ست سنين ويسأل كثير|شفت فلم امس وفيه مشهد غريب|سمعت في بودكاست كلام عن هذا|انا مو متخصص بس احب الموضوع|لدي سؤال حيرني كثيرا|أرغب في معرفة إجابة علمية دقيقة|كنت اشاهد وثائقي عن الفضاء|كلهم يقولون شي مختلف".split('|')
ST2="ارجو الاجابة مع ذكر المصدر|لان اخوي يقول غير كذا|وما لقيت جواب في قوقل|احس الموضوع غريب جدا|سبحان الله|ابي جواب بسيط افهمه|وهل هذا مثبت علميا|لاني محتار بين رايين|المعلم قال شي ثاني|وشكرا لكم مقدما|ولا هذا كلام افلام|اتمنى احد يشرحها لي|بصراحة ما اقتنعت باللي يقولونه|وكيف عرفوا هذا الشي|مع اني قريت كثير عنها".split('|')
def story(q):
    r=random.random()
    if r<.45:return random.choice(ST1)+random.choice([' و','، ',' ','. '])+q
    if r<.85:return q+random.choice([' ','، ','؟ '])+random.choice(ST2)
    return random.choice(ST1)+' '+q+' '+random.choice(ST2)

# قاموس أفق (in/dict.txt): كلمة من السؤال تتبدل بمرادفها قبل بقية التبديلات
import os as _os
DICT=_os.environ.get('DICT',_os.path.dirname(_os.path.abspath(__file__))+'/in/dict.txt')
if DICT:
    from py_norm import aqn as _n
    DD={}
    for _l in open(DICT,encoding='utf-8'):
        _h,_r=_l.strip().split('=');DD[_h]=[x.replace('_',' ') for x in _r.split(' ')]
    _P=re.compile('^(وال|بال|لل|ال|و|ب|ل)(?=..)');_S=re.compile('(ها|ه|ات)$')
    def _find(x):
        if x in DD:return '',x,''
        m=_P.match(x)
        if m and x[len(m[0]):] in DD:return m[0],x[len(m[0]):],''
        m=_S.search(x)
        if m and len(x)-len(m[0])>=3 and x[:-len(m[0])] in DD:return '',x[:-len(m[0])],m[0]
    # المصطلح المركّب لا تُبدل كلماته: «الثقب الأسود» لا يصير «الفتحة الداكنة»
    _K=re.compile('ثق[وب]+ (?:ال)?(?:اسود|سود\\S*|ابيض|دود\\S*)|(?:ماده|طاقه) (?:ال)?(?:مظلم\\S*|سودا\\S*)|درب التبانه|قمر (?:ال)?(?:صناعي|عملاق)|اقمار (?:ال)?(?:صناعيه|اصطناعيه)|ذكاء \\S+|(?:قزم|عملاق) (?:ال)?(?:ابيض|بني|احمر|ازرق|اصفر)|سنه (?:ال)?ضوي\\S*|شفق \\S+|علم الفلك|ليله القدر|الكوكب الاحمر|البقعه الحمرا\\S*|نجم الشمال|النجم القطبي|الانفجار (?:الكبير|العظيم)')
    def _lock(n):
        k=set()
        for m in _K.finditer(n):
            a=n[:m.start()].count(' ');k.update(range(a,a+m[0].count(' ')+1))
        return k
    def dword(q):
        n=_n(q);w=n.split();k=_lock(n);L=[(i,)+f for i,f in ((i,_find(x)) for i,x in enumerate(w)) if f and i not in k]
        random.shuffle(L)
        for i,p,y,e in L[:1 if random.random()<.65 else 2]:
            r=random.choice(DD[y])
            if ' ' in r and (p or e):continue
            w[i]=p+r+e
        return ' '.join(w)
    OPS.insert(0,(dword,float(_os.environ.get('DP','.5'))))
