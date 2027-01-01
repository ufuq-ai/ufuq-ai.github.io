import os;W=os.path.dirname(os.path.abspath(__file__))+'/';IN=W+'in/';ROOT=os.path.abspath(W+'../../..')+'/'
import json,re,sys
from py_norm import aqn
import newkb
R=ROOT;ZW=re.compile('[\u200b-\u200f\u2060-\u2064\ufeff]')
KB=[(e['id'],e['c'],ZW.sub('',e['t']),ZW.sub('',e['k']),ZW.sub('',e['a'])) for e in json.load(open(IN+'kb.json'))]
NID=newkb.ID
KB+= [(NID[n],v['c'],v['t'],v['k'],v['a']) for n,v in newkb.N.items()]
IDS=[k[0] for k in KB];POS={k:i for i,k in enumerate(IDS)};T={k[0]:k[2] for k in KB}
_H=None
def nearhold(q):
    global _H
    from py_norm import grams
    if _H is None:
        _H=[]
        for l in list(open(IN+'holdout2.txt',encoding='utf-8'))+list(open(ROOT+'tools/tests/ask_hold.txt',encoding='utf-8')):
            if l[0]=='#' or '>>' in l:continue
            n=aqn(l.rstrip('\n').split('|',2)[2]);_H.append((n,{g for g in grams(n) if g[0]!='@'}))
    n=aqn(q);g={x for x in grams(n) if x[0]!='@'}
    return any(n==h or len(g&s)/max(1,len(g|s))>.62 for h,s in _H)
def bank():
    P=[]
    for l in open(R+'ai/askq.txt',encoding='utf-8'):
        a=l.rstrip('\n').split('|')
        if a[0] in NID.values():continue
        P+=[(x,[a[0]]) for x in a[1:] if x]
    for n,v in newkb.N.items():P+=[(x,[NID[n]]) for x in v['q'] if not nearhold(x)]
    P+=[(t,[i]) for i,c,t,k,a in KB if i[0]=='K']
    P+=[(x+t,[i]) for i,c,t,k,a in KB if i[0]=='G' for x in ('','ما معنى ','وش هو ','ما هو ','تعريف ')]
    for l in open(IN+'extra_clean.txt',encoding='utf-8'):
        a=l.strip().split('|');P+=[(x,a[0].split(',')) for x in a[1:]]
    return P
AF=json.load(open(R+'tools/tests/ask_full.json'))
# أسئلة كانت «ما لها جواب» وصار لها جواب بالمعلومات الجديدة
RL=[(r'دودي','N12'),(r'ساغان|ساقان','N26'),(r'ستارل','N18'),(r'اخترع التلسكوب','N24'),(r'راتب .*فضاء','N19'),(r'لون السما|السما.* زرق|السماء.* زرق|زرقه السما','N1'),(r'عبر الزمن|اله الزمن','N9'),(r'اكبر نجم','N15'),(r'متعدده|موازي','N14'),(r'هوكين','N25'),(r'غاليلي|جاليلي','N24'),(r'سياح.*الفضا|تذكر.*فضا','N20'),(r'المنطقه 51','N33'),(r'نسبيه','N11'),(r'القمر (يمشي|يتحرك|يلحق).*مع','N39'),(r'النجوم.*(بالنهار|نهار)','N37'),(r'ثقب ابيض|الثقب الابيض','N13'),(r'عدد النجوم في الكون|كم نجم في الكون','N16'),(r'اختفي القمر|اختفت الشمس','N7')]
# الجولة الثانية: نفس الفكرة للمعلومات N41 إلى N66
RL2=[(r'فوبوس|ديموس|(اقمار|قمر) (ل)?المريخ|قمر للمريخ',41),(r'اوليمبوس|(اعلي|اطول) جبل.*(مجموعه|فضا|مريخ)|الجبل.*المريخ',42),(r'تيريشكوفا|اول (امراه|رايده|بنت|انثي)(?!.*(تمشي|سعودي|عربي)).*(فضا)?',43),(r'(ليش|لون|لونه).*(نبتون|اورانوس).*(ازرق|سماوي|لون)?|لون نبتون',44),(r'القمر.*(يبتعد|يبعد عنا)',45),(r'لون الشمس|الشمس.*صفر|الشمس بيض',46),(r'زحل.*يطفو|يطفو.*زحل|كثاف\w* زحل',47),(r'^(مين|من|من هو|مين هو) كبلر$|قوانين كبلر|قانون كبلر',48),(r'ابولو (13|١٣)',49),(r'^(مين|من|من هو|مين هو) نيوتن$|اكتشف الجاذبيه|تفاح.*نيوتن',51),(r'سرع\w* الارض (حول|في مدار)|سرع\w* دوران الارض حول الشمس',52),(r'تشالنجر',53),(r'618',54),(r'^(?!.*حراره).*(\bايو\b|براكين قمر المشتري)',55),(r'شارون|(قمر|اقمار) (ل)?بلوتو',56),(r'لايكا',57),(r'فضا.*(يتحمم|يستحم|يتروش)|(يتحمم|يستحم|يتروش).*فضا',58),(r'(قمر|اقمار) (ل)?نبتون',59),(r'مقر ناسا|تاسست ناسا|(يعني|معني|هي) ناسا',60),(r'^(?!.*(متي|وين|الليله)).*الثريا',61),(r'^(?!.*(باقي|حجم|حراره|معني اسم|يغيب)).*سهيل',62),(r'يمطر زجاج',63),(r'كوكب.*من الماس|كوكب الالماس|55 كانكري',64),(r'ماده (ال)?مضاده|ضد الماده',65),(r'كم (واحد|شخص|رايد|انسان).*مش.*القمر|كم رحله (هبطت|نزلت)','K50'),(r'(يبعد|بعد) (نجم )?منكب','K313'),(r'(حجم|قطر) (نجم )?منكب','K250'),(r'حزام الجبار','K347'),(r'(سماك|سمك|عرض).*حلقات زحل','K23'),(r'سرعه (ال)?محطه|متي (تسقط|تطيح|تنتهي) محطه الفضاء','K49'),(r'ارتفاع (تلسكوب )?هابل','K145'),(r'(الشمس|شمسنا) حول المجره','K121'),(r'هالي.*(يرجع|يجي|يعود)|متي.*هالي|^(وش هو |مذنب )*هالي$','K277'),(r'يبعد (كوكب )?كبلر 90','K173'),(r'يبعد (نظام )?ترابست','K140'),(r'^(?!.*(الشمس|شهر|ياخذ)).*(يبعد|المسافه|بيننا).*المريخ','K184'),(r'للارض قمر ثاني|الارض .*قمرين','K119'),(r'(تلسكوب|نانسي).* رومان',66),(r'(زراع|يزرع|تنبت|النبات|نباتات|خس).*(فضا|المحط)|(فضا|المحط).*(زراع|يزرع|تنبت|نباتات|خس)',67),(r'(يتصل|يتواصل|يكلم|مكالم|اتصال).*(فضا|المحط)|(فضا|المحط).*(يتصل|يتواصل|يكلم|مكالم|اتصال)',68),(r'(زلزال|زلازل|هزات|يهتز).*المريخ|المريخ.*(زلزال|زلازل|هزات|يهتز)',69)]
def rel2(q):
    n=aqn(q)
    for r,x in RL2:
        if re.search(r,n) and not re.search(r'(مين|من) اول امراه تمشي',n):return [x] if isinstance(x,str) else [NID[x]]
    return []
def rel(q,a):
    if a!='none':return a if isinstance(a,list) else [a]
    n=aqn(q)
    for r,x in RL:
        if re.search(r,n):return [NID[int(x[1:])]]
    return rel2(q)
def full(k):return [(q,rel(q,a)) for q,a in AF[k]]
# البذور القديمة (591) صارت للتطوير، ومعها ربط الأسئلة الناقصة بالمعلومات الجديدة
XMAP=[1,9,12,13,6,7,8,15,19,34,35,None,32,2,17,14,None,5,36,10,16,21,22,23,4,27,11,3,24,(26,25),28,29,30,33,18,20]
def seeds():
    out=[];xi=0
    for li,l in enumerate(open(IN+'seeds.txt',encoding='utf-8').read().strip().split('\n')):
        a,*q=l.split('|');ex=a.split(',')
        if ex[0]=='X':
            m=XMAP[xi];xi+=1;kb=ex[1:]
            for j,x in enumerate(q):
                e=list(kb)
                if isinstance(m,tuple):e.append(NID[m[j]])
                elif m:e.append(NID[m])
                if x=='هل ناسا تخبي شي عنا':pass
                e=e or rel2(x);out.append(dict(q=x,ex=e,k='KB' if e else 'X',int=li))
        elif ex[0] in 'OC' and len(ex[0])==1:out+=[dict(q=x,ex=[],k=ex[0],int=li) for x in q]
        else:out+=[dict(q=x,ex=ex,k='KB',int=li) for x in q]
    assert xi==len(XMAP),(xi,len(XMAP))
    return out
if __name__=='__main__':
    print(len(KB),len(bank()),{k:len(AF[k]) for k in AF if k!='note'})
    for s in seeds():
        if s['int']>=195 and s['k']!='O':print(s['q'],[T[i][:30] for i in s['ex'] if i in ID] if (ID:=set(NID.values())) else '')
    for k in('out','train_out','blind_out','blind2_out'):
        for q,a in full(k):
            if a:print(k,q,T[a[0]][:30])

ALT={'لماذا القمر يتحرك معنا في كل مكان؟':['K419'], # ما صار له جواب بعد كتابة السؤال (معلومات 3.x و4.2)
 'كم سعر تذكرة رحلة سياحية للفضاء':['K400'],'هل الثقوب الدودية حقيقية':['K392'],'كم عدد أقمار ستارلينك اللي في السما':['K398'],'كم سعر تلسكوب للمبتدئين':['K415'],'كم راتب رائد الفضاء':['K399'],'وش اكبر نجم بالسما':['K395'],
 'ليش رواد الفضاء يلبسون بدلات':['K363'],'كيف اصير عالم فلك':['K327'],'شنو هو الثقب الدودي؟':['K392'],'كم سعر رحلة سياحية للفضاء؟':['K400'],'ليش السماء زرقاء في النهار؟':['K381'],'كيف أصور القمر بالجوال؟':['K414'],'كم حجم المريخ':['K340'],'كم حجم زحل':['K340'],'كم حجم عطارد':['K340'],
 'ايش افضل تلسكوب اشتريه للمبتدئين؟':['K415'],'كم ياخذ الوصول للقمر':['K397'],'كيف اصور صور حلوة بالجوال في الليل':['K414'],'هل الكائنات الفضائيه موجوده في مثلث برمودا':['K141','K413'],'كوكب الأرض في الفضاء.هل نحن فضائيين؟':['K141'],
 'كم عمر الشمس':['K337'],'كم عمر الشمس بالضبط':['K337'],'كم يبعد نبتون عن الشمس':['K341'],'كم يوم سنة عطارد':['K342'],'كم حرارة عطارد':['K344'],'كم ساعة اليوم في المشتري':['K343'],'وش يصير لو الشمس ماتت':['K32'],'هل الشمس نجم':['K70']}
def askcases():
    """أسئلة tools/tests/ask.js بأجوبتها"""
    out=[]
    for k,q,e in json.load(open(IN+'askcases.json')):
        e=[x for x in (e if isinstance(e,list) else [e]) if x!='none'];e=ALT.get(q,[])+[x for x in e if x not in ALT.get(q,[])];
        if not nearhold(q):out.append((q,e))
    return out

def en_titles():
    c=json.load(open(ROOT+'tools/src/en/content.json'));out=[]
    for f in c['facts']:
        if f['id'] in POS:out.append((f['t'],[f['id']]))
    by={t:i for i,cc,t,k,a in KB if i[0]=='G'}
    for t in c['terms']:
        i=by.get(t['ar']);e=t.get('en') or t.get('t')
        if i and e:
            for p in ('','what is ','what is a ','define '):out.append((p+e,[i]))
    out+=[(q,i.split(',')) for q,i in [('how many planets are there','K302'),('how many planets in the solar system','K302'),('what is a black hole','G74'),('what is black hole','G74'),('how far is the moon','K86'),('how hot is the sun','K71'),('how old is the sun','K337'),('how old is the universe','K40'),('is there life on mars','K21'),('who was the first man in space','K320'),('why is mars red','K20'),('biggest planet','K97'),('what is the biggest planet','K97'),('closest star','K74'),('hottest planet','K77')]]
    return [(q,i) for q,i in out if not nearhold(q)]

def hold1():
    """المجموعة المحجوزة الأولى: اختُبر بها النظام مرة، ثم صارت للتدريب. المحجوزة الآن holdout2.txt"""
    P,N=[],[]
    for l in open(IN+'holdout.txt',encoding='utf-8'):
        a=l.rstrip('\n').split('|',2)
        if len(a)<3 or l[0]=='#' or '>>' in l or nearhold(a[2]):continue
        ids=[NID[int(x[1:])] if x[0]=='N' else x for x in a[1].split(',')] if a[1]!='-' else rel2(a[2])
        (P if ids else N).append((a[2],ids))
    return P,N
EQ={}
for a,b in [x.split('~') for x in 'K35~G79 K41~G63 K61~G45 K75~G46 K37~G69 K132~G61 K16~G60 K247~G5 K56~G91 K252~G16 K64~G44 K62~G41 K10~G34 K12~G65 K33~G78 K234~G76 K249~G71 K221~G59 K60~G38 K170~G18 K170~G94 K186~G97 K58~G37 K15~G10 K48~G11 K114~G51 K46~G66 K195~G23 K28~G55 K339~G83 K367~G68 K124~G75 K177~G22 K168~G33 K164~G35 K134~G56 K40~G62 K307~G62 K43~G64 K248~G7 K127~G6 K6~G25 K227~G13 K402~G52 K67~G31 K359~G40 K185~G49'.split()]:EQ.setdefault(a,[]).append(b);EQ.setdefault(b,[]).append(a)
def eq(q,ids):
    n=aqn(q);w=n.split()
    if len(w)<=2 or re.search(r'وش هو|وش هي|يعني|تعريف|معني|ما هو|ما هي|^what is',n):return ids+[y for x in ids for y in EQ.get(x,[]) if y not in ids]
    return ids
def natural():
    """أسئلة طبيعية كتبناها بأيدينا: ids|سؤال|سؤال"""
    out=[]
    for l in list(open(IN+'natural.txt',encoding='utf-8'))+list(open(IN+'natural2.txt',encoding='utf-8')):
        a=l.strip().split('|')
        if len(a)>1:out+=[(x,eq(x,a[0].split(',')) if a[0]!='-' else rel2(x)) for x in a[1:] if x and not nearhold(x)]
    return out
