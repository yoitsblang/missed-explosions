# one star that does not keep time: main and second eclipse apart, and halves. ro.py <tic>
import sys,json,numpy as np
from tc3 import *; from an1 import yr
tic=sys.argv[1]; o=[x for x in L if x['tic']==tic][0]; i=o['id']; z=M[i]; V=prep(K[i]['me'],o['ra'],o['dec']); t,d,s=V['t'],V['d'],V['s']; P,T=z['P'],z['T']; D=o['D'] if o['Dknown'] else z['D']; p2=z['phase2']; m1=o['d']; m2=float(np.median([x[5] for x in z['second']])) if z['second'] else .1
print('n',len(t),'years',round(yr(t.min()+2400000.5)),round(yr(t.max()+2400000.5)),'P',P,'+-',z['eP'],'D h',24*D,'depths',m1,m2)
def lst(ph,m,w):
    x=t-T-ph*P; n=np.round(x/P); x=x-n*P; j=np.where(abs(x)<w)[0]
    for k in j[np.argsort(t[j])]: print('   %.2f  %+5.1f h  %+.2f  %s'%(yr(t[k]+2400000.5),24*x[k],d[k],'##' if d[k]>max(.5*m,1.5*s) else ''))
print('MAIN, within 9 h'); lst(0,m1,9/24)
print('SECOND, within 9 h'); lst(p2,m2,9/24)
# shift as a constant per epoch window: scan dt (h) for plates in year ranges
def scan(ph,m,a,b):
    k=(yr(t+2400000.5)>=a)&(yr(t+2400000.5)<b); tt,dd=t[k],d[k]; H=np.arange(-14,14.1,.5); S=[]
    c0=np.minimum((dd/s)**2,CAP)
    for h in H:
        x=tt-T-ph*P-h/24; x=x-P*np.round(x/P); j=np.where(abs(x)<D/2)[0]
        c=np.minimum(((dd[j][None]-m*AF[:,None]*trap(x[j],D)[None])/s)**2,CAP).sum(1) if len(j) else np.array([0]); S.append((c0[j].sum()-c.min()) if len(j) else 0)
    S=np.array(S); q=S.argsort()[::-1][:4]; return len(tt),[(float(H[a]),round(float(S[a]),1)) for a in q],round(float(S[28]),1)
for nm,ph,m in(('main',0,m1),('second',p2,m2)):
    for a,b in((1885,1915),(1915,1935),(1935,1945),(1945,1995),(1885,1937),(1937,1995),(1885,1995)): print(nm,a,b,'n, best shift(h, score), score at 0:',scan(ph,m,a,b))
