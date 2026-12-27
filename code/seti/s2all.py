# all asteroids with numbers 1-40000, file by file (little memory): n with 3 models, halves, and phase>10
import glob,numpy as np,time,sys
from s2a import read,geom,fit
O=[];t0=time.time()
for f in sorted(glob.glob('s2/*.csv')):
    try: A=read([f])
    except Exception as e: print(f,e); continue
    if len(A)<100: continue
    r,D,gl,chk=geom(A);ph=np.degrees(np.abs(A[:,7]));lr=np.log10(r)
    for n in np.unique(A[:,0]):
        i=np.where((A[:,0]==n)&(ph>3))[0]
        if len(i)<25: continue
        o=[int(n),len(i),r[i].min(),r[i].max()]
        try:
            for tm in(0,1,2):
                c,e,s=fit(lr[i]-lr[i].mean(),ph[i],gl[i],A[i,6],tm);o+=[2-c[2],e[2],s,c[1]]
            q=np.argsort(A[i,2]);h=len(i)//2
            for k in(i[q[:h]],i[q[h:]],i[ph[i]>10]):
                if len(k)<14: o+=[np.nan,np.nan]; continue
                c,e,s=fit(lr[k]-lr[k].mean(),ph[k],gl[k],A[k,6],0);o+=[2-c[2],e[2]]
            o.append(np.median(A[i,5]))
        except np.linalg.LinAlgError: continue
        O.append(o)
    if len(O)//2000!=(len(O)-400)//2000: print(f,len(O),round(time.time()-t0),flush=True)
O=np.array(O);np.save('s2_all.npy',O);print('END',O.shape)
for k,t in enumerate(('level+phase','+2 lon','+4 lon')):
    n,e=O[:,4+4*k],O[:,5+4*k]
    for lo,hi in((0,.05),(.05,.1),(.1,.2),(.2,.5)):
        g=(e>=lo)&(e<hi)
        if g.sum()>20: d=n[g]-np.median(n[g]);print(t,f'err {lo}-{hi}: {g.sum()} median {np.median(n[g]):.3f} spread {1.4826*np.median(np.abs(d)):.3f}  >5 sigma&>.5 low {np.sum((2-n[g]>5*e[g])&(2-n[g]>.5))} high {np.sum((n[g]-2>5*e[g])&(n[g]-2>.5))}')
