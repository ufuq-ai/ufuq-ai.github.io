import json,numpy as np,warnings;warnings.filterwarnings('ignore')
from scipy.sparse import csr_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import KFold
T=json.load(open('tok.json'));F=json.load(open('featd.json'))
V={}
def vec(toks):
    return {V.setdefault(x,len(V)):1.0 for x in set(toks)}
def qt(q): return [t['w'] for t in T['Q'][q] if t['wt']>0 and t['w'][0]!='@']
bank=[ph for e in T['ents'] for ph in e['ph']]
bank=[[x for x in ph if x[0]!='@'] for ph in bank]
POS={'fact','blind','train'};NEG={'out','bout','tout'}
tq=[r for r in F if r['kind'] in POS|NEG]
rows=[vec(p) for p in bank]+[vec(qt(r['q'])) for r in tq]
y=[1]*len(bank)+[1 if r['kind'] in POS else 0 for r in tq]
allq={r['q'] for r in F}
for q in allq: vec(qt(q))
def M(rs):
    r=[];c=[];v=[]
    for i,d in enumerate(rs):
        for k,x in d.items(): r.append(i);c.append(k);v.append(x)
    return csr_matrix((v,(r,c)),shape=(len(rs),len(V)))
X=M(rows);y=np.array(y);nb=len(bank)
w=np.where(y==0,8.0,1.0)
dom={}
kf=KFold(5,shuffle=True,random_state=0)
idx=np.arange(nb,len(y))
for trn,tst in kf.split(idx):
    tr=np.concatenate([np.arange(nb),idx[trn]])
    m=LogisticRegression(C=2,max_iter=2000).fit(X[tr],y[tr],sample_weight=w[tr])
    p=m.predict_proba(X[idx[tst]])[:,1]
    for j,pp in zip(idx[tst],p): dom[tq[j-nb]['q']]=float(pp)
m=LogisticRegression(C=2,max_iter=2000).fit(X,y,sample_weight=w)
rest=[r for r in F if r['q'] not in dom]
p=m.predict_proba(M([vec(qt(r['q'])) for r in rest]))[:,1]
for r,pp in zip(rest,p): dom[r['q']]=float(pp)
for r in F: r['dom']=dom[r['q']]
json.dump(F,open('featAe.json','w'))
import pickle;pickle.dump((m,V),open('dom.pkl','wb'))
for k in ['fact','out','blind','bout','train','tout','blindc','cout','old']:
    L=[r['dom'] for r in F if r['kind']==k];print(k,'mean dom %.2f  <.5: %d/%d'%(np.mean(L),sum(1 for x in L if x<.5),len(L)))
for q in ['متى ينتهي الدوام','كيف أتعلم البرمجة','وش عاصمة اليابان','كم عمر المشتري','كم تبعد الشمس عنا']:
    print(q,round(dom.get(q,-1),2))
