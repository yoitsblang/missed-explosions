# E5b: TESS as judge over the grade B stars. rules: E4_protocol.md
import json,os,sys,time,numpy as np
from ana import *
from tess import sectors,ORB,cut
from e4_fin import run
from e4_q1 import grade
o=load();g=geom(o);ix={int(i):k for k,i in enumerate(o['id'])};old={s['id'] for s in json.load(open('fin.json'))}
def stars():
    B={}
    for h in json.load(open('e4/q1.json')):
        if h['bad'] or any(q and grade(h['ev'],q,0)=='A' for q in h['K']): continue
        B[h['id']]=[(j+1,q,[h['ev'][z] for z in q['idx']]) for j,q in enumerate(h['K']) if q]
    u={};[u.setdefault(s['id'],s) for s in json.load(open('ana_all.json'))]
    for r in run([s for s in u.values() if s['id'] not in old],o,g,ix,0.):
        if r[3]<=3 and not any(q and grade(r[0]['ev'],q,0)=='A' for q in r[2]): B[r[0]['id']]=[(j+1,q,[r[0]['ev'][z] for z in q['idx']]) for j,q in enumerate(r[2]) if q]
    return B
if __name__=='__main__':
    B=stars();print(len(B),'grade B stars');W=[]
    for i,L in B.items():
        k=ix[i];sec=sorted(set(sectors(i,o['ra'][k],o['dec'][k]) or []))
        for j,q,ev in L:
            D=max(g[f'd{j}'][k],.3)
            for s in sec:
                ob=[(a,b) for z,a,b in ORB if z==s]
                if not ob: continue
                for n in range(int((ob[0][0]-q['T'])/q['P'])-1,int((ob[-1][1]-q['T'])/q['P'])+2):
                    t=q['T']+n*q['P'];h=2*np.hypot(q['eT'],n*q['eP'])+D/2+.2;c=sum(max(0,min(b,t+h)-max(a,t-h)) for a,b in ob)/(2*h)
                    if c>=.6 and h<10: W.append(dict(id=i,kind=j,s=s,n=n,t=t,h=h,c=c,L=float(D),d=[(e[1],e[2]) for e in ev],te=q['T']))
    json.dump(W,open('e5/planb.json','w'),default=float);print(len(W),'windows',len({w['id'] for w in W}),'stars; without a window:',[i for i in B if i not in {w['id'] for w in W}],flush=True)
    for z,(i,s) in enumerate(sorted({(w['id'],w['s']) for w in W})):
        f=f'e5/{i}_{s}.npz'
        if os.path.exists(f): continue
        k=ix[i]
        for a in range(3):
            try: t,F,q=cut(i,o['ra'][k],o['dec'][k],s);break
            except Exception as e: t=None;er=str(e)[:80];time.sleep(5*(a+1))
        if t is None: print(i,s,er,flush=True);continue
        ok=(q==0)&np.isfinite(t)&np.isfinite(F).all((1,2));t=t[ok];F=F[ok];b=np.floor(t*12);u,I=np.unique(b,return_inverse=True)
        if len(u)<30: np.savez_compressed(f,t=np.zeros(0),F=np.zeros((0,11,11)),n=np.zeros(0));continue
        np.savez_compressed(f,t=np.array([t[I==x].mean() for x in range(len(u))]),F=np.array([np.median(F[I==x],0) for x in range(len(u))],np.float32),n=np.bincount(I));print(i,s,flush=True);time.sleep(.5)
    print('END')
