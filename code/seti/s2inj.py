# fake lamps put into the real Gaia visits, whole rule set applied: how many asteroids would really have been noticed?
import glob,numpy as np,time,sys
from s2a import read,geom,fit
O=[];t0=time.time()
for f in sorted(glob.glob('s2/*.csv'))[::6]:
    A=read([f]);r,D,gl,chk=geom(A);ph=np.degrees(np.abs(A[:,7]));lr=np.log10(r)
    for n in np.unique(A[:,0]):
        i=np.where((A[:,0]==n)&(ph>3))[0]
        if len(i)<25: continue
        q=np.argsort(A[i,2]);h=len(i)//2;row=[n]
        for F in(0,.3,.5,.7):
            r0=np.exp(np.log(r[i]).mean());m=A[i,6]-2.5*np.log10(1-F+F*(r[i]/r0)**2)
            try:
                c0,e0,_=fit(lr[i]-lr[i].mean(),ph[i],gl[i],m,0);c2,e2,_=fit(lr[i]-lr[i].mean(),ph[i],gl[i],m,1);ok=c0[2]>5*e0[2] and c0[2]>.5 and c2[2]>5*e2[2] and c2[2]>.5
                if ok:
                    for k in(q[:h],q[h:],np.where(ph[i]>10)[0]):
                        if len(k)<14: ok=False;break
                        c,e,_=fit(lr[i][k]-lr[i][k].mean(),ph[i][k],gl[i][k],m[k],0);ok&=c[2]>.5
            except np.linalg.LinAlgError: ok=False;c0=c2=e0=e2=[np.nan]*3
            row+=[ok,e0[2],e2[2],c2[2]]
        O.append(row)
    print(f,len(O),round(time.time()-t0),flush=True)
O=np.array(O,float);np.save('s2inj.npy',O);print('END')
