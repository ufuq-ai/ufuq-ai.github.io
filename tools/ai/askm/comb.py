import json,numpy as np,pickle,warnings;warnings.filterwarnings('ignore')
from scipy.sparse import csr_matrix,vstack
from sklearn.preprocessing import normalize
from sklearn.linear_model import LogisticRegression
T=json.load(open('tok.json'));import sys;F=json.load(open(sys.argv[1]))
clf,V,ids=pickle.load(open('clf.pkl','rb'))
def qvec(q):
    d={}
    for t in T['Q'][q]:
        if t['wt']<=0:continue
        for x,s in t['m']:
            if x in V: d[V[x]]=max(d.get(V[x],0),s*t['wt'])
    c=list(d.keys());v=[d[k] for k in c]
    return normalize(csr_matrix((v,([0]*len(c),c)),shape=(1,len(V))))
P=clf.predict_proba(vstack([qvec(r['q']) for r in F]))
cls=[ids[c] for c in clf.classes_]
for r,p in zip(F,P):
    o=np.argsort(-p);r['cp']={cls[j]:float(p[j]) for j in o[:10]};r['cmax']=float(p[o[0]]);r['ctop']=cls[o[0]]
json.dump(F,open(sys.argv[2],'w'))
print('done')
