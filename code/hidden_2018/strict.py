# strict fade: threshold set by the control (ctl.py)
import fade,json,os,collections
def ok(f,S=15): return bool(f) and ((f['kind']=='fades' and f.get('ss',0)>=S and f['drop']>=.35 and f['nw']>=4) or (f['kind']=='gone' and f.get('ss',0)>=8 and f['ne']>=6))
def ok1(o,f):   # the fade must not hang on one night
    if not ok(f): return False
    q=fade.nights(o,f['z'],f.get('mL')); f.update(q); return q['ss1']>=5 and (q['ss1']>=.4*f['ss'] or q['drop1']>=1) and q['bright']>=2 and q['drop1']>=.3
if __name__=='__main__':
    import clean,known,other
    P=fade.P; X=json.load(open(P+'ctl.json')); fade.P=P+'slc/'; R={x[0]:fade.one(x[0],x[1],x[2]) for x in X}; fade.P=P
    W=clean.table(); C={o:w for o,w in W.items() if w['H'] and w['neg']>=.97 and abs(w['b'])>=10}; L=[(o,w['ra'],w['dec']) for o,w in C.items()]; K=known.best(L,10); Q=other.near(L,10); F={o:fade.one(o,w['ra'],w['dec']) for o,w in C.items()}; F={o:f for o,f in F.items() if f}
    kn=[o for o in F if any('2017-08'<=h[4][:7]<='2018-12' for h in K.get(o,[]))]; un=[o for o in F if o not in K and o not in Q]
    n=len({r['z'] for r in R.values() if r and r.get('z')}); print('clean',len(C),'with answer',len(F))
    for S in(8,10,12,15,20): print('ss',S,'control',len({r['z'] for r in R.values() if ok(r,S)}),'of',n,'| known',sum(ok(F[o],S) for o in kn),'of',len(kn),'| not in lists',sum(ok(F[o],S) for o in un),'of',len(un))

    for l,S in(('known',kn),('not in lists',un)):
        A=[o for o in S if ok(F[o])]; B=[o for o in A if ok1(o,F[o])]; print(l,'strict',len(A),'also without any one night',len(B)); print('   lost',[(o,F[o]['ss'],F[o]['ss1'],F[o]['bright'],F[o]['nn'],F[o]['drop1']) for o in A if o not in B])
