import json,numpy as np,warnings;warnings.filterwarnings('ignore')
from scipy.sparse import csr_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import normalize
T=json.load(open('tok.json'));F=json.load(open('feat.json'))
ids=[e['id'] for e in T['ents']];I={x:i for i,x in enumerate(ids)}
idf=T['idf'];V={}
def vid(x):
    if x not in V:V[x]=len(V)
    return V[x]
rows=[];cols=[];vals=[];y=[];r=0
for e in T['ents']:
    exs=[ph for ph in e['ph']]+[e['ts']]
    for ph in exs:
        for x in set(ph):
            rows.append(r);cols.append(vid(x));vals.append(idf.get(x,T['unk']))
        y.append(I[e['id']]);r+=1
X=csr_matrix((vals,(rows,cols)),shape=(r,len(V)));X=normalize(X)
def qvec(q):
    d={}
    for t in T['Q'][q]:
        if t['wt']<=0:continue
        for x,s in t['m']:
            if x in V: d[V[x]]=max(d.get(V[x],0),s*t['wt'])
    c=list(d.keys());v=[d[k] for k in c]
    M=csr_matrix((v,([0]*len(c),c)),shape=(1,len(V)));return normalize(M)
import sys
C=float(sys.argv[1]) if len(sys.argv)>1 else 10
clf=LogisticRegression(C=C,max_iter=300).fit(X,np.array(y))
E=lambda r:r['exp'] if isinstance(r['exp'],list) else [r['exp']]
for kind in ['fact','blind','old']:
    L=[r for r in F if r['kind']==kind and E(r)!=['none'] and 'none' not in E(r)]
    Q=[qvec(r['q']) for r in L]
    from scipy.sparse import vstack
    P=clf.predict_proba(vstack(Q))
    top1=sum(1 for r,p in zip(L,P) if ids[clf.classes_[p.argmax()]] in E(r))
    pqtop=sum(1 for r in L if r['top'] and r['top'][0]['id'] in E(r))
    print(kind,len(L),'clf top1',top1,'pq top1',pqtop)
import pickle;pickle.dump((clf,V,ids),open('clf.pkl','wb'))
