"""«مخ أفق الصغير» (2.6): نسخة بايثون من النموذج الذي يعمل في المتصفح، لحساب معاني معلومات الموسوعة وقت البناء.

النموذج: paraphrase-multilingual-MiniLM-L12-v2 من sentence-transformers (رخصة Apache 2.0)، بعد تصغيره
في tools/ai/export_mini.py: أبقينا قطع الكلمات العربية والأرقام وأشهر 5000 قطعة لاتينية فقط، وحفظنا الأوزان بثمانية بتات.
الملفات في ai/ بجذر الموقع: mini.json (القطع ودرجاتها وأماكن الأوزان) وmini.bin (الأوزان) وkb.bin وkb.json (معاني المعلومات).
المتصفح يحسب معنى سؤال الزائر بالكود نفسه مكتوبًا بجافاسكربت (miniEmbed في المصدر)، ويقارنه بمعاني المعلومات المحسوبة هنا.
يحتاج numpy فقط.  python3 tools/ai/mini.py kb   يعيد حساب ai/kb.* (ويحسب المعلومات الجديدة أو المتغيرة فقط).
"""
import json, os, re, sys, hashlib, unicodedata, math
import numpy as np

ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
AI=os.path.join(ROOT,'ai')
ZW=re.compile('[​-⁤﻿]')   # البصمة المخفية ومحارف بلا عرض

def clean(s): return ZW.sub('',s or '')

class Mini:
    def __init__(self, d=AI):
        self.m=json.load(open(os.path.join(d,'mini.json'),encoding='utf-8'))
        self.buf=open(os.path.join(d,'mini.bin'),'rb').read()
        self.vocab={p:i for i,(p,s) in enumerate(self.m['vocab'])}
        self.score=[s for p,s in self.m['vocab']]
        self.maxlen=max(len(p) for p,s in self.m['vocab'])
        self.unk_score=min(self.score)-10.0
        T={}
        for t in self.m['tensors']:
            n=int(np.prod(t['shape'])); dt=np.int8 if t['dtype']=='i8' else np.float32
            a=np.frombuffer(self.buf,dtype=dt,count=n,offset=t['offset']).reshape(t['shape'])
            T[t['name']]=a
        self.T=T
        self.W={}
        for k in T:
            if k.endswith('.q'):
                b=k[:-2]; self.W[b]=T[k].astype(np.float32)*T[b+'.s'][:,None]
    # ---- قطع الكلمات (Unigram، مثل sentencepiece) ----
    def pieces(self, text):
        t=unicodedata.normalize('NFKC',clean(text))
        ids=[]
        for w in t.split():
            s='▁'+w; n=len(s)
            best=[(-1e18,-1,-1)]*(n+1); best[0]=(0.0,-1,-1)
            for i in range(n):
                if best[i][0]<=-1e17: continue
                hit=False
                for j in range(i+1,min(n,i+self.maxlen)+1):
                    pid=self.vocab.get(s[i:j])
                    if pid is not None:
                        sc=best[i][0]+self.score[pid]
                        if j-i==1: hit=True
                        if sc>best[j][0]: best[j]=(sc,i,pid)
                if not hit:
                    sc=best[i][0]+self.unk_score
                    if sc>best[i+1][0]: best[i+1]=(sc,i,3)
            out=[]; j=n
            while j>0:
                sc,i,pid=best[j]; out.append(pid); j=i
            out.reverse()
            for pid in out:
                if pid==3 and ids and ids[-1]==3: continue   # fuse_unk
                ids.append(pid)
        return ids
    def ids(self, text):
        return [0]+self.pieces(text)[:self.m['maxlen']-2]+[2]
    # ---- النموذج (BERT صغير: 12 طبقة) ----
    def embed1(self, ids):
        m=self.m; T=self.T; W=self.W; n=len(ids); H=m['heads']; dh=m['dim']//H
        def ln(x,p):
            mu=x.mean(-1,keepdims=True); v=((x-mu)**2).mean(-1,keepdims=True)
            return (x-mu)/np.sqrt(v+m['eps'])*T[p+'.g']+T[p+'.b']
        lin=lambda x,p: x@W[p].T+T[p+'.bias']
        x=W['emb.word'][ids]+T['emb.pos'][:n]+T['emb.type']
        x=ln(x,'emb.ln')
        erf=np.vectorize(math.erf)
        for l in range(m['layers']):
            a='l%d.'%l
            q=lin(x,a+'q').reshape(n,H,dh).transpose(1,0,2)
            k=lin(x,a+'k').reshape(n,H,dh).transpose(1,0,2)
            v=lin(x,a+'v').reshape(n,H,dh).transpose(1,0,2)
            s=q@k.transpose(0,2,1)/math.sqrt(dh); s=np.exp(s-s.max(-1,keepdims=True)); s/=s.sum(-1,keepdims=True)
            c=(s@v).transpose(1,0,2).reshape(n,H*dh)
            x=ln(x+lin(c,a+'o'),a+'ln1')
            h=lin(x,a+'i'); h=0.5*h*(1+erf(h/math.sqrt(2)))
            x=ln(x+lin(h,a+'f'),a+'ln2')
        e=x.mean(0)
        return e/max(np.linalg.norm(e),1e-9)
    def embed(self, text): return self.embed1(self.ids(text))

# ---- معاني معلومات الموسوعة ----
def kb_docs(src):
    """يقرأ KB_RAW وTERMS من المصدر كما تبنيهما الصفحة (KB)، ويعيد [(id, نص المعنى)]: العنوان والكلمات المفتاحية والجواب."""
    out=[]
    a=src.index('const KB_RAW = ['); b=src.index('\n];',a)
    for line in src[a:b].split('\n'):
        line=line.strip()
        if line.startswith('["K'):
            r=json.loads(line.rstrip(',')); out.append((r[0],r[2],r[3],r[4]))
    a=src.index('const TERMS = ['); b=src.index('\n];',a); i=0
    for line in src[a:b].split('\n'):
        line=line.strip()
        if line.startswith('["'):
            i+=1; r=json.loads(line.rstrip(',')); out.append(('G%d'%i,r[0],r[0]+' '+r[1],r[2]))
    return [(i,clean(t)+' '+clean(k)+' '+clean(a)) for i,t,k,a in out]

def kb_build(src, d=AI, quiet=False):
    """يكتب ai/kb.bin (متجه لكل معلومة: 384 رقمًا بثمانية بتات ومقياسه) وai/kb.json (الأرقام وبصمة كل نص).
    يعيد استخدام متجه المعلومة إن لم يتغير نصها ولا النموذج."""
    docs=kb_docs(src); mh=hashlib.sha1(open(os.path.join(d,'mini.bin'),'rb').read()).hexdigest()[:12]
    old={}
    try:
        oj=json.load(open(os.path.join(d,'kb.json'),encoding='utf-8'))
        if oj.get('model')==mh:
            ob=open(os.path.join(d,'kb.bin'),'rb').read(); dim=oj['dim']; step=dim+4
            for k,(i,h) in enumerate(zip(oj['ids'],oj['h'])):
                old[(i,h)]=ob[k*step:(k+1)*step]
    except (OSError,ValueError,KeyError): pass
    mini=None; rows=[]; hs=[]; new=0
    for i,t in docs:
        h=hashlib.sha1(t.encode('utf-8')).hexdigest()[:10]; hs.append(h)
        if (i,h) in old: rows.append(old[(i,h)]); continue
        if mini is None: mini=Mini(d)
        e=mini.embed(t); s=float(np.abs(e).max()/127) or 1.0
        q=np.clip(np.round(e/s),-127,127).astype(np.int8)
        rows.append(q.tobytes()+np.float32(s).tobytes()); new+=1
    dim=len(rows[0])-4 if rows else 384
    open(os.path.join(d,'kb.bin'),'wb').write(b''.join(rows))
    json.dump({'model':mh,'dim':dim,'ids':[i for i,t in docs],'h':hs},open(os.path.join(d,'kb.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    if not quiet: print('ai/kb: %d facts, %d new or changed'%(len(docs),new))
    return len(docs),new

if __name__=='__main__':
    if sys.argv[1:2]==['kb']:
        kb_build(open(os.path.join(ROOT,'tools','src','ai-horizon.html'),encoding='utf-8').read())
