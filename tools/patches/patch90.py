# 1.9.4 (تصحيح طلبه خالد): «قليتش» عنده استوديو «قليتش» (Glitch Productions) لا الخلل. صارت تعليقات النوع glitch غمزات
#  لمحبي الاستوديو ومسلسلاته («السرك الرقمي»)، خلف ضغطة مثل غمزات «آليات القتل»، وأُضيفت غمزات جديدة لـ«آليات القتل» (fun_2026-12-02d.json).
#  وتعليقا K92 وK85 صارا ساخرين عاديين. يعيد بناء FUN من كل ملفات fun_*.json.
#  يعيد بناء FUN وأسطر أفق من كل ملفات الملاحظات tools/research/notes/fun_*.json بترتيب أسمائها، فالرقع القادمة تضيف ملفًا وتعيد التشغيل.
import os, json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
import glob
NOTES=sorted(glob.glob(os.path.join(D,"..","research","notes","fun_*.json")))
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
J=lambda v:json.dumps(v,ensure_ascii=False)
fun,U={}, {"decline":[],"quiz_ok":[],"quiz_bad":[]}
for path in NOTES:
    n=json.load(open(path,encoding='utf-8'))
    for c in n['comments']:
        f={"t":c['type'],"x":c['text']}
        if 'source' in c:f["s"]=[c['source']['url'],c['source']['name']]
        fun.setdefault(c['id'],[]).append(f)
    for k in U:U[k]+=n.get('ufuq',{}).get(k,[])+n.get('ufuq_more',{}).get(k,[])
a=s.index('const FUN={\n');b=s.index('};\n',a)+3
assert s.count('const FUN={\n')==1
s=s[:a]+'const FUN={\n'+',\n'.join(' '+J(k)+':'+J(v) for k,v in fun.items())+'};\n'+s[b:]
a=s.index('const FUN_NO=');b=s.index(';\n',a)+2
s=s[:a]+'const FUN_NO='+J(U['decline'])+',FUN_QOK='+J(U['quiz_ok'])+',FUN_QBAD='+J(U['quiz_bad'])+';\n'+s[b:]
rep('''glitch:["👾","قليتش"]''','''glitch:["🎬","غمزة لمحبي استوديو «قليتش»"]''')
rep('''  if(f.t==="wink"){const w=el("details","fun-wink")''','''  if(f.t==="wink"||f.t==="glitch"){const w=el("details","fun-wink")''')
rep(''' {v:"1.9",date:"2026-12-02",title:"وضع المزح",fixes:[{v:"1.9.3",''',''' {v:"1.9",date:"2026-12-02",title:"وضع المزح",fixes:[{v:"1.9.4",date:"2026-12-02",text:"تعليقات «قليتش» في «وضع المزح» صارت غمزات لمحبي استوديو «قليتش» ومسلسلاته، ومعها غمزات جديدة لمحبي «آليات القتل»، تُفتح بضغطة."},{v:"1.9.3",''')
rep('''<small class="ver">الإصدار 1.9.3 · آخر تحديث 2 ديسمبر 2026</small>''','''<small class="ver">الإصدار 1.9.4 · آخر تحديث 2 ديسمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
print('patch90 ok:',sum(len(v) for v in fun.values()),'comments on',len(fun),'facts;',{k:len(v) for k,v in U.items()})
