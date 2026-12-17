# 3.4: يكتب ai/askm.json، طبقة القرار المتعلَّمة لـ«اسأل أفق» (patch170). الترتيب، من مجلد عمل فيه نسخة من هذه الملفات:
#   1) node dumptok.js extra.json   (كلمات بنك الصيغ وندرتها وكلمات كل سؤال كما يقطّعها pqTerms في الصفحة) -> tok.json
#   2) node dumpf.js feat.json extra.json   (أعلى 8 صيغ لكل سؤال وجواب 3.3 والبحث القديم) -> feat.json
#   3) python3 clf.py ؛ python3 comb.py feat.json featc.json ؛ python3 addf.py featc.json featd.json   (مصنِّف الكلمات وخصائصه)
#   4) python3 dom.py   (هل السؤال من موضوع الموسوعة) -> featAe.json ؛ ثم python3 train.py -> askm.json وref_dec.json
# extra.json: أسئلة tools/tests/ask.js وtrain/train_out وblind2/blind2_out من tools/tests/ask_full.json بصيغة [سؤال، رقم أو none، نوع].
# التدريب على facts وblind وtrain (وout وblind_out وtrain_out للاعتذار) فقط؛ blind2 لم يُدرَّب عليه، فهو الرقم الصادق.
# الحدود (TF وTK وDM) اختيرت حتى لا يزيد عدد الأجوبة الغلط في أي اختبار. ref_dec.json يطابق قرار الصفحة سؤالًا سؤالًا.
import json,numpy as np,pickle,warnings,math;warnings.filterwarnings('ignore')
from sklearn.linear_model import LogisticRegression
T=json.load(open('tok.json'));R=json.load(open('featAe.json'))
clf,V,ids=pickle.load(open('clf.pkl','rb'));dm,DV=pickle.load(open('dom.pkl','rb'))
cls=[ids[c] for c in clf.classes_]
TH=.5
W=clf.coef_.copy();W[np.abs(W)<TH]=0;W=np.round(W*10).astype(int);B=np.round(clf.intercept_*100).astype(int)
# term-major sparse: term -> [(class, w10)]
CT={}
for x,j in V.items():
    nz=np.nonzero(W[:,j])[0]
    if len(nz): CT[x]=[(int(c),int(W[c,j])) for c in nz]
dw=dm.coef_[0];DOM={x:round(float(dw[j]),2) for x,j in DV.items() if abs(dw[j])>=.05};DB=round(float(dm.intercept_[0]),3)
EV={e['id']:set(x for ph in e['ph'] for x in ph)|set(e['ts']) for e in T['ents']}
VV=set().union(*EV.values())
def feats(r):
    Q=T['Q'][r['q']]
    # classifier: max(s*wt) per term, l2 normalise
    d={}
    for t in Q:
        if t['wt']<=0:continue
        for x,s in t['m']:
            if x in CT: d[x]=max(d.get(x,0),s*t['wt'])
    n=math.sqrt(sum(v*v for v in d.values())) or 1
    z=B/100.0
    z=z.copy()
    for x,v in d.items():
        for c,w in CT[x]: z[c]+=w/10.0*v/n
    z=z-z.max();e=np.exp(z);p=e/e.sum()
    o=np.argsort(-p,kind='stable')[:10]
    r['cp']={cls[j]:float(p[j]) for j in o};r['cmax']=float(p[o[0]])
    Qw=[t for t in Q if t['wt']>0 and t['w'][0]!='@']
    tot=sum(t['wt'] for t in Qw) or 1
    r['unk']=sum(t['wt'] for t in Qw if not any(x in VV for x,s in t['m']))/tot
    r['nq']=len(Qw);r['um']={}
    for i in [t['id'] for t in r['top']]+list(r['cp'])[:3]:
        v=EV.get(i,set());un=[t['wt'] for t in Qw if not any(x in v for x,s in t['m'])]
        r['um'][i]=(sum(un)/tot,max(un,default=0))
    ws=set(t['w'] for t in Qw)
    r['domf']=1/(1+math.exp(-(DB+sum(DOM.get(x,0) for x in ws))))
    if 'dom' not in r: r['dom']=r['domf']
for r in R: feats(r)
CVK={'fact','blind','train','out','bout','tout'}
def E(r): return r['exp'] if isinstance(r['exp'],list) else [r['exp']]
def cands(r):
    c=list(r['top']);have={t['id'] for t in c}
    for k in list(r['cp'])[:3]:
        if k not in have: c.append({'id':k,'sim':0,'sim0':0,'cq':0,'cp':0,'tc':0,'blk':False,'miss':1})
    return c
def cfeat(r,t,i,top):
    s0=[x['sim0'] for x in top];oth0=max([x for j,x in enumerate(s0) if j!=i],default=0)
    cp=r['cp'].get(t['id'],0);cps=sorted(r['cp'].values(),reverse=True)
    cpo=cps[1] if cps and abs(cps[0]-cp)<1e-12 else (cps[0] if cps else 0)
    return [t['sim'],t['sim0'],t['cq'],t['cp'],t['tc'],min(i,8)/8,t['sim0']-oth0,
            1. if r['old']==t['id'] else 0.,1. if t['id'] in r['oh'] else 0.,1. if t['blk'] else 0.,
            1. if t['id'][0]=='G' else 0.,1. if r['got']==t['id'] else 0.,r['um'][t['id']][0],r['um'][t['id']][1]/10,r['unk'],cp,math.log(cp+1e-4),cp-cpo,1. if t.get('miss') else 0.]
S=lambda ks:[r for r in R if r['kind'] in ks]
TR={'fact','blind','train'};OUTS={'out','bout','tout'}
X=[];y=[]
for r in S(TR):
    c=cands(r)
    for i,t in enumerate(c): X.append(cfeat(r,t,i,c)); y.append(1 if t['id'] in E(r) else 0)
m1=LogisticRegression(max_iter=5000,C=1).fit(np.array(X),np.array(y))
w1=[round(float(v),4) for v in m1.coef_[0]];b1=round(float(m1.intercept_[0]),4)
def sig(z): return 1/(1+math.exp(-z))
def rank(r):
    c=cands(r)
    if not c: return []
    p=[sig(b1+sum(a*b for a,b in zip(w1,cfeat(r,t,i,c)))) for i,t in enumerate(c)]
    o=sorted(range(len(p)),key=lambda i:-p[i]);return [(c[i],p[i]) for i in o]
def afeat(r,rk,dom):
    t,p=rk[0];p2=rk[1][1] if len(rk)>1 else 0
    return [p,p-p2,r['um'][t['id']][0],r['um'][t['id']][1]/10,r['unk'],min(r['nq'],12)/12,t['sim0'],t['cq'],t['tc'],r['cmax'],r['cp'].get(t['id'],0),1. if t['blk'] else 0.,1. if r['got']==t['id'] else 0.,1. if r['got']=='none' else 0.,dom]
X2=[];y2=[]
for r in S(TR|OUTS):
    rk=rank(r)
    if rk: X2.append(afeat(r,rk,r['dom']));y2.append(1 if rk[0][0]['id'] in E(r) else 0)
m2=LogisticRegression(max_iter=5000).fit(np.array(X2),np.array(y2))
w2=[round(float(v),4) for v in m2.coef_[0]];b2=round(float(m2.intercept_[0]),4)
TF,TK,DM=.95,.85,.5
def hd(r,dom):
    rk=rank(r);cur=r['got']
    if not rk: return cur,0
    t,p=rk[0];pa=sig(b2+sum(a*b for a,b in zip(w2,afeat(r,rk,dom))))
    if cur=='none':
        return (t['id'] if pa>=TF and dom>=DM and not t['blk'] else 'none'),pa
    if t['id']!=cur and pa>=TK and dom>=DM and not t['blk'] and not (cur[0]=='K' and t['id'][0]=='G'): return t['id'],pa
    return cur,pa
KS=['fact','out','blind','bout','train','tout','blindc','cout','old']
out={}
for k in KS:
    ok=w=br=0;b0=bw=0
    for r in S({k}):
        g,pa=hd(r,r['domf']);e=E(r);out[r['q']]=[g,round(pa,4)]
        if g in e:ok+=1
        elif g!='none':w+=1
        if r['got'] in e and g not in e:br+=1
        b0+=r['got'] in e;bw+=(r['got'] not in e and r['got']!='none')
    print(k,len(S({k})),'base',b0,bw,'new',ok,w,'breaks',br)
json.dump(out,open('ref_dec.json','w'),ensure_ascii=False)
M={'v':1,'cls':cls,'b':[int(x) for x in B],'ct':{x:[a for cw in v for a in cw] for x,v in CT.items()},'dom':DOM,'db':DB,'w1':w1,'b1':b1,'w2':w2,'b2':b2,'tf':TF,'tk':TK,'dm':DM}
s=json.dumps(M,ensure_ascii=False,separators=(',',':'));open('askm.json','w').write(s);print('askm bytes',len(s.encode()))
