# the list: clean hole + strict fade + not in any list within 10" + one entry per place -> sel.json
import json,math,clean,fade,strict,known,other
P='F:/Clusters/nova/holes/'
def build():
    W=clean.table(); C={}
    for o,w in W.items():
        if not(w['H'] and w['neg']>=.97 and abs(w['b'])>=10): continue
        f=fade.one(o,w['ra'],w['dec'])
        if strict.ok1(o,f): C[o]=(w,f)
    L=[(o,w['ra'],w['dec']) for o,(w,f) in C.items()]; K=known.best(L,10); Q=other.near(L,10); U=[]
    for o in sorted(C,key=lambda o:-C[o][0]['n']):
        w,f=C[o]
        if o in K or o in Q: continue
        t=next((u for u in U if abs(u['dec']-w['dec'])<.001 and math.hypot((u['ra']-w['ra'])*math.cos(math.radians(w['dec'])),u['dec']-w['dec'])*3600<2.5),None)
        if t: t['also'].append(o); continue
        U.append(dict(oid=o,ra=round(w['ra'],6),dec=round(w['dec'],6),also=[],w=w,f={k:(float(v) if hasattr(v,'dtype') else v) for k,v in f.items()}))
    json.dump(U,open(P+'sel.json','w')); json.dump([[u['oid'],u['ra'],u['dec']] for u in U],open(P+'sel_pos.json','w')); return U,{o:K.get(o) or Q.get(o) for o in C if o in K or o in Q}
if __name__=='__main__': U,K=build(); print('unlisted',len(U),'listed',len(K),'with date outside 2017-06..2018-12:',[(o,h[0]) for o,h in K.items() if not any('2017-06'<=x[4 if len(x)>5 else 3][:7]<='2018-12' for x in h)])
