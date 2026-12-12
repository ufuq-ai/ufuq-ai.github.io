"""يصغّر نموذج paraphrase-multilingual-MiniLM-L12-v2 (sentence-transformers، رخصة Apache 2.0) لموقع أفق. تشغيل لمرة واحدة.

  python3 -I tools/ai/export_mini.py <مجلد التنزيل>
المجلد فيه model.safetensors وtokenizer.json وconfig.json من:
  https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
ويحتاج numpy وsafetensors وtokenizers (pip install safetensors tokenizers).

ما يتغير عن الأصل (رخصة Apache تطلب ذكره):
  1. القطع: من 250 ألف قطعة نُبقي العربية كلها، والأرقام وعلامات الترقيم، وأشهر 5000 قطعة لاتينية وأشهر 600 رمز تعبيري
     (أعلى درجة)، وكل قطعة يحتاجها نص في الموسوعة. فيبقى نحو 23 ألف قطعة.
  2. الأوزان بثمانية بتات (int8) مع مقياس لكل صف، بدل 32 بتًا. قسنا الفرق: تشابه المعنى بين الأصل والمصغّر 0.9999.
  3. أول 128 موضعًا فقط (الأسئلة أقصر من ذلك بكثير).
الناتج ai/mini.json وai/mini.bin. وبعده: python3 tools/ai/mini.py kb
"""
import json, os, re, sys
import numpy as np
from safetensors.numpy import load_file
from tokenizers import Tokenizer
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mini

SRCDIR=sys.argv[1]; OUT=mini.AI; MAXLEN=128; LATIN=5000
W=load_file(os.path.join(SRCDIR,'model.safetensors'))
cfg=json.load(open(os.path.join(SRCDIR,'config.json')))
tj=json.load(open(os.path.join(SRCDIR,'tokenizer.json'),encoding='utf-8'))
V=tj['model']['vocab']
AR=re.compile(r'[؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-﻿]')
ARSET=re.compile(r'^[؀-ۿݐ-ݿࢠ-ࣿﭐ-﷿ﹰ-﻿▁]+$')
SYM=re.compile(r'^[▁0-9٠-٩.,،؟?!:;()\-«»"\'%/]+$')
LAT=re.compile(r'^[▁A-Za-z0-9.,?!:;()\-"\'%/]+$')
keep=set([0,1,2,3])
for i,(p,s) in enumerate(V):
    if ARSET.match(p) or SYM.match(p): keep.add(i)
lat=sorted([(s,i) for i,(p,s) in enumerate(V) if LAT.match(p) and i not in keep],reverse=True)[:LATIN]
keep.update(i for s,i in lat)
EMO=re.compile(r'^\u2581?[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B55\uFE0F]+$')
emo=sorted([(s,i) for i,(p,s) in enumerate(V) if EMO.match(p) and i not in keep],reverse=True)[:600]
keep.update(i for s,i in emo)
tok=Tokenizer.from_file(os.path.join(SRCDIR,'tokenizer.json')); tok.no_truncation()
src=open(os.path.join(mini.ROOT,'tools','src','ai-horizon.html'),encoding='utf-8').read()
for i,t in mini.kb_docs(src):
    keep.update(tok.encode(t,add_special_tokens=False).ids)
keep.discard(250001)  # <mask>
old=sorted(keep); assert old[:4]==[0,1,2,3]
vocab=[[V[i][0],round(V[i][1],5)] for i in old]
print('pieces kept:',len(vocab))

tensors=[]; blob=bytearray()
def put(name,arr,dtype):
    global blob
    while len(blob)%4: blob.append(0)
    a=np.ascontiguousarray(arr.astype(np.int8 if dtype=='i8' else np.float32))
    tensors.append({'name':name,'dtype':dtype,'shape':list(a.shape),'offset':len(blob)}); blob+=a.tobytes()
def putq(name,w):
    w=w.astype(np.float32); s=np.abs(w).max(1)/127; s[s==0]=1
    put(name+'.q',np.clip(np.round(w/s[:,None]),-127,127),'i8'); put(name+'.s',s,'f32')
g=lambda k:W[k]
putq('emb.word',g('embeddings.word_embeddings.weight')[old])
put('emb.pos',g('embeddings.position_embeddings.weight')[:MAXLEN],'f32')
put('emb.type',g('embeddings.token_type_embeddings.weight')[0],'f32')
put('emb.ln.g',g('embeddings.LayerNorm.weight'),'f32'); put('emb.ln.b',g('embeddings.LayerNorm.bias'),'f32')
for l in range(cfg['num_hidden_layers']):
    a='encoder.layer.%d.'%l; b='l%d.'%l
    for short,full in [('q','attention.self.query'),('k','attention.self.key'),('v','attention.self.value'),('o','attention.output.dense'),('i','intermediate.dense'),('f','output.dense')]:
        putq(b+short,g(a+full+'.weight')); put(b+short+'.bias',g(a+full+'.bias'),'f32')
    put(b+'ln1.g',g(a+'attention.output.LayerNorm.weight'),'f32'); put(b+'ln1.b',g(a+'attention.output.LayerNorm.bias'),'f32')
    put(b+'ln2.g',g(a+'output.LayerNorm.weight'),'f32'); put(b+'ln2.b',g(a+'output.LayerNorm.bias'),'f32')
man={'name':'ufuq-mini','base':'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2','license':'Apache-2.0',
     'changes':'vocabulary pruned to Arabic, digits, punctuation, top %d Latin pieces, top 600 emoji and pieces used by the encyclopedia; weights int8 per row; first %d positions'%(LATIN,MAXLEN),
     'dim':cfg['hidden_size'],'layers':cfg['num_hidden_layers'],'heads':cfg['num_attention_heads'],'ffn':cfg['intermediate_size'],
     'eps':cfg['layer_norm_eps'],'maxlen':MAXLEN,'bytes':len(blob),'tensors':tensors,'vocab':vocab}
os.makedirs(OUT,exist_ok=True)
open(os.path.join(OUT,'mini.bin'),'wb').write(bytes(blob))
json.dump(man,open(os.path.join(OUT,'mini.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('mini.bin %.1f MB, mini.json %.1f KB'%(len(blob)/1e6,os.path.getsize(os.path.join(OUT,'mini.json'))/1e3))
