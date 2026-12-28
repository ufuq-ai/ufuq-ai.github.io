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
        for l in open(ROOT+'tools/tests/ask_hold.txt',encoding='utf-8'):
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
def rel(q,a):
    if a!='none':return a if isinstance(a,list) else [a]
    n=aqn(q)
    for r,x in RL:
        if re.search(r,n):return [NID[int(x[1:])]]
    return []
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
                out.append(dict(q=x,ex=e or [],k='KB' if e else 'X',int=li))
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
        ids=[NID[int(x[1:])] if x[0]=='N' else x for x in a[1].split(',')] if a[1]!='-' else []
        (P if ids else N).append((a[2],ids))
    return P,N
def natural():
    """أسئلة طبيعية كتبناها بأيدينا: ids|سؤال|سؤال"""
    out=[]
    for l in open(IN+'natural.txt',encoding='utf-8'):
        a=l.strip().split('|')
        if len(a)>1:out+=[(x,a[0].split(',') if a[0]!='-' else []) for x in a[1:] if x and not nearhold(x)]
    return out
