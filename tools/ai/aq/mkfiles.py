import os;W=os.path.dirname(os.path.abspath(__file__))+'/';IN=W+'in/';ROOT=os.path.abspath(W+'../../..')+'/'
# يكتب ai/askq.txt وai/aq.json وai/aq.bin من نتيجة التدريب
import json,random,data as D,newkb,aug,sys
by={}
for l in open(D.R+'ai/askq.txt',encoding='utf-8'):
    a=l.rstrip('\n').split('|')
    if a[0] in D.IDS:by.setdefault(a[0],[]).extend(x for x in a[1:] if x)
for n,v in newkb.N.items():by[D.NID[n]]=[x for x in v['q'] if not D.nearhold(x)]
for l in open(IN+'extra_clean.txt',encoding='utf-8'):
    a=l.strip().split('|')
    for i in a[0].split(','):by[i]+=[x for x in a[1:] if x not in by[i]]
for f in('natural.txt','natural2.txt'):
    for l in open(IN+f,encoding='utf-8'):
        a=l.strip().split('|')
        if a[0]=='-':continue
        i=a[0].split(',')[0];by[i]+=[x for x in a[1:] if x and x not in by[i] and not D.nearhold(x)]
open(ROOT+'ai/askq.txt','w',encoding='utf-8').write('\n'.join('|'.join([i]+by[i]) for i in D.IDS)+'\n')
# ملفات الموقع: النموذج وطبقة القرار وأسماء الأجرام والتوائم في ملفين
f=sys.argv[1] if len(sys.argv)>1 else 'full'
j=json.load(open(f+'.json'));[j.__setitem__(k,json.load(open(IN+v+'.json'))) for k,v in (('dec','dec'),('ents','ents'),('tw','tw'))]
j['dx']=open(IN+'dict.txt',encoding='utf-8').read().strip() # القاموس
json.dump(j,open(ROOT+'ai/aq.json','w'),ensure_ascii=False,separators=(',',':'));import shutil;shutil.copy(f+'.bin',ROOT+'ai/aq.bin')
