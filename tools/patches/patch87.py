# 1.9.1 (طلب خالد: «زيد النكت»): 44 تعليقًا جديدًا في «وضع المزح» على 44 معلومة أخرى، وستة أسطر جديدة لـ«أفق» (الاعتذار والاختبار).
#  يعيد بناء FUN وأسطر أفق من ملفي الملاحظات كليهما (fun_1_9.json و fun_2026-12-02.json)، بالقواعد نفسها.
import os, json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
NOTES=[os.path.join(D,'..','research','notes',n) for n in ('fun_1_9.json','fun_2026-12-02.json')]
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
rep(''' {v:"1.9",date:"2026-12-02",title:"وضع المزح",items:[''',''' {v:"1.9",date:"2026-12-02",title:"وضع المزح",fixes:[{v:"1.9.1",date:"2026-12-02",text:"نكت أكثر في «وضع المزح»: 44 تعليقًا جديدًا على معلومات أخرى، وردود جديدة لـ«أفق» في الاختبار وحين لا يجد جوابًا."}],items:[''')
rep('''<small class="ver">الإصدار 1.9 · آخر تحديث 2 ديسمبر 2026</small>''','''<small class="ver">الإصدار 1.9.1 · آخر تحديث 2 ديسمبر 2026</small>''')
open(P,'w',encoding='utf-8').write(s)
print('patch87 ok:',sum(len(v) for v in fun.values()),'comments on',len(fun),'facts;',{k:len(v) for k,v in U.items()})
