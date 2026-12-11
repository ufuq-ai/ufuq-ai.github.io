# 2.4.1 (مهمة الجمعة 11 ديسمبر 2026): ثلاثة تعليقات جديدة في «وضع المزح» على K129 وK116 وK112،
#  كلها من نص معلوماتها (tools/research/notes/fun_2026-12-11.json).
import os,json
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
N=os.path.join(D,'..','research','notes','fun_2026-12-11.json')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
cs=json.load(open(N,encoding='utf-8'))['comments']
add=''
for c in cs:
    assert ('\n "'+c['id']+'":[') not in s,c['id']
    assert c['type']=='sar' and len(c['text'])<=200,(c['id'],len(c['text']))
    add+='\n "'+c['id']+'":['+json.dumps({"t":c['type'],"x":c['text']},ensure_ascii=False)+'],'
rep('\nconst FUN={','\nconst FUN={'+add)
open(P,'w',encoding='utf-8').write(s);print('patch125 ok',len(cs))
