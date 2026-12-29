import csv,json,numpy as np
L={'Lya':1215.67,'NV':1240.,'SiIV':1398.,'CIV':1549.,'CIII]':1908.7,'MgII':2799.,'[OII]':3728.,'Hb':4862.7,'[OIII]':5008.,'Ha':6564.6}
P=sorted((np.log(L[a]/L[b]),a,b) for a in L for b in L if a!=b); PV=np.array([p[0] for p in P])
def load(f,c): 
    t=[l for l in open(f,encoding='utf8') if l.strip() and l[0]!='#']; R=list(csv.DictReader(t)); return np.array([float(r['z_vi']) for r in R]),np.array([float(r[c]) for r in R]),R
def ana(zt,zw,w,nm,n=12):
    lr=np.log((1+zw)/(1+zt)); d=abs(lr[:,None]-PV); i=d.argmin(1); hit=d.min(1)<w; rng=np.random.default_rng(2); m=[]
    for k in range(100):
        q=np.log((1+rng.permutation(zw))/(1+zt)); q=q[abs(q)>.05]; m.append((abs(q[:,None]-PV).min(1)<w).mean())
    print('\n==',nm,len(lr),'on a pair %.1f%%'%(100*hit.mean()),'shuffled %.1f%% (%.1f-%.1f)'%(100*np.mean(m),100*np.min(m),100*np.max(m)))
    # a pair is only possible if the line is inside the picture
    c=[(int((hit&(i==k)).sum()),P[k][1],P[k][2],round(float(np.exp(P[k][0])),3)) for k in range(len(P))]
    for x in sorted(c,reverse=True)[:n]: print('  %4d  true %s taken for %s  (%.3f)'%x)
    return lr
if __name__=='__main__':
    zt,zw,R=load('pipe.csv','z_pipe'); a=ana(zt,zw,.006,'computer (template fit)')
    ok=np.array([r['zwarning']=='0' for r in R]); ana(zt[ok],zw[ok],.006,'computer without a warning')
    zt2,zw2,_=load('qn.csv','z_qn'); b=ana(zt2,zw2,.006,'neural network')
    C=list(csv.DictReader(open('REPO/quasar_distances/corrected_quasars.csv',encoding='utf8'))); c=ana(np.array([float(x['z_new']) for x in C]),np.array([float(x['z_published']) for x in C]),.012,'people, prism plates and old surveys')
    h=lambda v:np.histogram(v,np.arange(-1.6,1.61,.02))[0]
    for nm,v in(('pipe',a),('qn',b),('people',c)):
        H=h(v); t=np.argsort(-H)[:14]; print(nm,[(round(-1.6+.02*(k+.5),2),int(H[k])) for k in t])
    np.savez('lr.npz',pipe=a,qn=b,people=c,zt=zt,zw=zw,ok=ok)
