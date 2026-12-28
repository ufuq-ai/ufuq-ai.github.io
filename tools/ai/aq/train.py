import sys,random,json,re,time,numpy as np,torch,torch.nn as nn,torch.nn.functional as F,collections
import data as D,aug,neg,grid
from py_norm import aqn,grams
IN=D.IN
torch.set_num_threads(int(__import__('os').environ.get('TH','4')));ENV=__import__('os').environ;HID=int(ENV.get('HID','256'));SEED=int(ENV.get('SEED','5'));random.seed(SEED);torch.manual_seed(SEED);np.random.seed(SEED)
SKIP=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
EP=int(sys.argv[3]) if len(sys.argv)>3 else 14
DIM=int(sys.argv[4]) if len(sys.argv)>4 else 96
import zlib
hash_=lambda t:zlib.crc32(t.encode())
NC=len(D.IDS);NONE=NC # آخر صنف: برا الفلك أو ما عندنا
rows=[]
def addr(L,w):
    for q,i in L:rows.append((q,[D.POS[x] for x in i] if i else [NONE],w))
BK=D.bank();addr(BK,1.);addr(grid.rows(),.35);addr(grid.rows_en(),.5)
for k in('train','facts'):addr(D.full(k),1.)
for k in('train_out','out'):addr(D.full(k),1.)
addr([(q,[]) for q in neg.OFF+neg.SPACE],1.5);addr(neg.REL,1.2);addr([(q,[]) for q in neg.synth(6000)],.35);addr(D.askcases(),1.5);addr(D.en_titles(),.6);addr(D.natural(),1.2);[addr(x,1.2) for x in D.hold1()]
if __import__('os').environ.get('ALL'):[addr(D.full(k),1.) for k in ('blind','blind2','blind_out','blind2_out')]
ENT=json.load(open(IN+'ents.json'));AL=sorted([(a,e[0]) for e in ENT for a in e[1:]],key=lambda x:-len(x[0]))
def ctxform(q):
    n=' '+aqn(q)+' '
    for a,e in AL:
        i=n.find(' '+a+' ')
        if i>=0:
            r=(n[:i]+' '+n[i+len(a)+2:]).split()
            if not r:return None
            if random.random()<.5:
                L=[j for j,w in enumerate(r) if len(w)>=3 and w not in('كم','ليش','كيف','متي','وين','مين','هل','وش')]
                if L:
                    j=random.choice(L);w=r[j];r[j]=(w[:-1]+'ت' if w[-1]=='ه' and len(w)>3 else w)+random.choice(['ه','ها','ها','ه'])
            return ' '.join(r)+' '+aqn(e)
    return None
print('rows',len(rows))
FOLD=int(__import__('os').environ.get('FOLD','-1'));foldof=np.array([hash_(aqn(r[0]))%4 for r in rows])
W=np.array([r[2] for r in rows]);W=np.where(foldof==FOLD,0,W);W/=W.sum()
cnt=collections.Counter()
for (q,_,_),fo in zip(rows,foldof):
  if fo!=FOLD:cnt.update(set(grams(aqn(q))))
t0=time.time()
MC=int(__import__('os').environ.get('MC','3'))
def batchvary(idx):
    out=[]
    for i in idx:
        q,y,_=rows[i]
        if y!=[NONE] and random.random()<.2:
            c=ctxform(q)
            if c:q=c
        v=aug.vary(q)
        if random.random()<.1:v=aug.story(v)
        v=aqn(v);out.append((v or aqn(q),y))
    return out
# المفردات: من الأصل ومن نسخ مضجوجة
for i in range(0,len(rows)):
    if i%2==0 and foldof[i]!=FOLD:cnt.update(set(grams(aqn(aug.vary(rows[i][0])))))
V=[g for g,c in cnt.items() if (c>=MC if g[0]!='~' else c>=2*MC)]
VI={g:i+1 for i,g in enumerate(V)};print('vocab',len(V),collections.Counter(g[0] if g[0] in '#~' else len(g) for g in V))
def enc(s):return [VI[g] for g in grams(s) if g in VI] or [0]
class M(nn.Module):
    def __init__(s,n,d,c):
        super().__init__();s.e=nn.Embedding(n+1,d);nn.init.normal_(s.e.weight,0,.1);s.a=nn.Embedding(n+1,1);nn.init.zeros_(s.a.weight)
        s.h=nn.Linear(d,HID);s.o=nn.Linear(HID,d);s.c=nn.Parameter(torch.randn(c,d)*.1);s.b=nn.Parameter(torch.zeros(c));s.n1=nn.LayerNorm(d);s.sc=nn.Parameter(torch.tensor(2.5));s.dp=nn.Dropout(.15)
    def vec(s,x,off):
        w=torch.exp(s.a(x).squeeze(1).clamp(-4,4));v=F.embedding_bag(x,s.e.weight,off,mode='sum',per_sample_weights=w)
        v=s.n1(v);h=s.dp(v);return F.normalize(v+s.o(s.dp(F.gelu(s.h(h)))),dim=1)
    def forward(s,x,off):return s.vec(x,off)@F.normalize(s.c,dim=1).T*torch.exp(s.sc)+s.b
def pack(L):
    x=[];off=[]
    for l in L:off.append(len(x));x+=l
    return torch.tensor(x),torch.tensor(off)
m=M(len(V),DIM,NC+1);opt=torch.optim.AdamW(m.parameters(),lr=3e-3,weight_decay=.02)
BS=384;STEPS=EP*len(rows)//BS;sch=torch.optim.lr_scheduler.OneCycleLR(opt,6e-3,total_steps=STEPS,pct_start=.15)
# ملف التطوير
S=D.seeds();random.seed(1)
dev=[(aug.vary(s['q']),s['ex']) for s in S if s['k']=='KB' for _ in range(8)]
DV={'seed':[(s['q'],s['ex']) for s in S if s['k']=='KB'],'noisy':dev,'blind':[x for x in D.full('blind')],'blind2':[x for x in D.full('blind2')]}
NG={'O':[s['q'] for s in S if s['k'] in 'OX'],'bout':[q for q,i in D.full('blind_out')+D.full('blind2_out') if not i]}
def pred(qs):
    m.eval();P=[]
    with torch.no_grad():
        for a in range(0,len(qs),512):P.append(torch.softmax(m(*pack([enc(aqn(q)) for q in qs[a:a+512]])),1))
    m.train();return torch.cat(P)
def report():
    r=[]
    for k,L in DV.items():
        p=pred([q for q,_ in L]);top=p.topk(3,1).indices.tolist();ok=sum(bool({D.IDS[t[0]] if t[0]<NC else '-'}&set(e)) for t,(q,e) in zip(top,L));o3=sum(bool({D.IDS[j] for j in t if j<NC}&set(e)) for t,(q,e) in zip(top,L));r.append(f'{k} {100*ok/len(L):.1f}/{100*o3/len(L):.1f}')
    for k,L in NG.items():
        p=pred(L);r.append(f'{k} none {100*(p.argmax(1)==NONE).float().mean():.0f}')
    print(' | '.join(r),flush=True)
def export(m,f):
    import struct
    sd={k:v.detach().numpy() for k,v in m.state_dict().items()}
    E=sd['e.weight'][1:];a=np.clip(sd['a.weight'][1:,0],-4,4);C=sd['c'];C=C/np.linalg.norm(C,axis=1,keepdims=True)
    # الوزن داخل الصف نفسه: exp(a)*E
    E=E*np.exp(a)[:,None]
    T=[('E',E),('n1w',sd['n1.weight']),('n1b',sd['n1.bias']),('hw',sd['h.weight']),('hb',sd['h.bias']),('ow',sd['o.weight']),('ob',sd['o.bias']),('C',C),('b',sd['b'])]
    out=b'';meta=[]
    for n,x in T:
        x=np.asarray(x,np.float32)
        if x.ndim==2:
            sc=np.abs(x).max(1)/127+1e-12;q=np.clip(np.round(x/sc[:,None]),-127,127).astype(np.int8)
            out+=b'\0'*(-len(out)%4);meta.append([n,'q',list(x.shape),len(out)]);out+=sc.astype(np.float32).tobytes()+q.tobytes()
        else:
            out+=b'\0'*(-len(out)%4);meta.append([n,'f',list(x.shape),len(out)]);out+=x.tobytes()
    open(f+'.bin','wb').write(out);json.dump(dict(dim=DIM,sc=float(np.exp(sd['sc'])),t=meta,ids=D.IDS,v=V),open(f+'.json','w'),ensure_ascii=False,separators=(',',':'));print('export',len(out))
if __name__=='__main__':
    lossm=0
    for st in range(STEPS):
        idx=np.random.choice(len(rows),BS,p=W);B=batchvary(idx);x,off=pack([enc(q) for q,_ in B]);lo=m(x,off);lp=F.log_softmax(lo,1)
        t=torch.zeros(BS,NC+1)
        for j,(q,y) in enumerate(B):t[j,y]=1
        # أي جواب مقبول يكفي: مجموع احتمال المقبولات
        ls=-(torch.logsumexp(lp.masked_fill(t==0,-1e9),1)).mean()-.02*lp.mean()
        opt.zero_grad();ls.backward();opt.step();sch.step();lossm=.98*lossm+.02*ls.item()
        if st%(STEPS//4)==STEPS//4-1:print(st,round(time.time()-t0),round(lossm,3));report()
    export(m,sys.argv[1].replace('.pt',''))
    if FOLD>=0:json.dump([[r[0],[D.IDS[y] for y in r[1] if y<NC]] for r,f in zip(rows,foldof) if f==FOLD],open(sys.argv[1].replace('.pt','.oof.json'),'w'),ensure_ascii=False)
    torch.save(dict(sd=m.state_dict(),V=V,dim=DIM),sys.argv[1])
