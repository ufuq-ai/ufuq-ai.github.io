# نفس توحيد الحروف اللي بيصير في الصفحة (aqN)
import re
ZW=re.compile('[\u200b-\u200f\u2060-\u2064\ufeff\u064b-\u065f\u0670\u0640]')
MAP=str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي','گ':'ك','ک':'ك','ی':'ي','ڤ':'ف','پ':'ب','چ':'ج','ژ':'ز',**{chr(0x660+i):str(i) for i in range(10)},**{chr(0x6f0+i):str(i) for i in range(10)}})
def aqn(s):
    s=ZW.sub('',re.sub('\u064bا','',s)).lower().translate(MAP)
    s=re.sub(r'[^\u0621-\u064aa-z0-9.²=]+',' ',s);s=re.sub(r'(?<!\d)\.|\.(?!\d)',' ',s)
    s=re.sub(r'([\u0621-\u064aa-z])\1{2,}',r'\1',s)
    return re.sub(r'\s+',' ',s).strip()
QT=[('متي امتي ايمتي موعد تاريخ','متي'),('كم بكم قد','كم'),('وين اين فين منين','وين'),('مين منو','مين'),('ليش ليه لماذا لش وشوله علاش سبب لويش لم','ليش'),('كيف شلون وشلون كيفيه ازاي طريقه','كيف'),('هل','هل'),('لو اذا','لو'),('فرق يفرق افرق الفرق اختلاف يختلف','فرق'),('اول','اول'),('اكبر اضخم','اكبر'),('اصغر','اصغر'),('ابعد','ابعد'),('اقرب','اقرب'),('احر اسخن','احر'),('ابرد','ابرد')]
QM={w:'@'+k for ws,k in QT for w in ws.split()}
def grams(s):
    """وحدات السؤال: الكلمة كاملة، وقطع 2-4 حروف منها، وزوج الكلمات المتجاورة"""
    out=[];W=s.split()
    for w in W:
        t='<'+w+'>';out.append('#'+w)
        for n in (2,3,4):
            for i in range(len(t)-n+1):
                g=t[i:i+n]
                if g!=t:out.append(g)
    for a,b in zip(W,W[1:]):out.append('~'+a+' '+b)
    q=[]
    for w in W:
        x=QM.get(w) or (QM.get(w[1:]) if w[0]=='و' else None)
        if x and x not in q:q.append(x)
    if not q:q=['@-']
    return out+q+q+[a+b for a in q for b in q if a<b]
