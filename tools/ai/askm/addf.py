import json
T=json.load(open('tok.json'));import sys;F=json.load(open(sys.argv[1]))
EV={e['id']:set(x for ph in e['ph'] for x in ph)|set(e['ts']) for e in T['ents']}
VV=set().union(*EV.values())
for r in F:
    Q=[t for t in T['Q'][r['q']] if t['wt']>0 and t['w'][0]!='@']
    tot=sum(t['wt'] for t in Q) or 1
    r['unk']=sum(t['wt'] for t in Q if not any(x in VV for x,s in t['m']))/tot
    r['nq']=len(Q)
    r['um']={}
    ids=[t['id'] for t in r['top']]+list(r['cp'])[:3]
    for i in ids:
        v=EV.get(i,set());un=[t['wt'] for t in Q if not any(x in v for x,s in t['m'])]
        r['um'][i]=(sum(un)/tot,max(un,default=0))
json.dump(F,open(sys.argv[2],'w'))
