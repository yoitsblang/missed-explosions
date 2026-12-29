# how many winds of 0.26-0.42c would survive the whole chain (found AND not explained away)? fakes in C IV only, in random pairs
from cand import *
rng=np.random.default_rng(int(sys.argv[1])); NN=int(sys.argv[2]); I,Q,E_,U,B=sets(); C=np.load('cal.npz')['C']; g=np.where(S[I,4]<55000,0,1); R=[]
def explained(t,k,a,q,e,u,X,SG):
    w=WD[k]; sg=np.sign(t[3])
    for x in range(1,len(LV)):
        r=t[6]/LV[x]; b=beta(r)
        if r>1.01 or b>.24: continue
        o=a+w//2+int(round((np.log(LN['CIV'])-np.log(LV[x]))/db))
        for kk in range(4):
            ww=WD[kk]; s=SG[kk][0]
            for j in range(o-ww//2-2,o-ww//2+3):
                if 0<=j<M and np.isfinite(X[kk,j]) and np.isfinite(s[j]) and X[kk,j]*sg>.03 and X[kk,j]*sg/s[j]>=3: return True
    return False
x=np.arange(M)
for n in rng.integers(0,len(I),NN):
    i=I[n]; z=DD['Z'][i]; q,e,u,m,lam=prep(i,Q[n],E_[n],U[n],C[g[n]]); b=rng.uniform(.26,.42); r=np.sqrt((1-b)/(1+b)); w=int(rng.choice([4,8,17,29])); d=float(rng.choice([.15,.2,.3,.4,.5])); sg=int(rng.choice([-1,1])); c0=(np.log(LN['CIV']*r*(1+z))-L0)/db-.5
    if LN['CIV']*r*(1+z)<3850: continue
    f=sg*(-np.log(1-d/(1+np.exp((abs(x-c0)-w/2)/.8)))); q2=np.where(u,refit(np.where(u,q+f,0.),e,m,LB-np.log(1+z)),0.); X,G,T,SG=box(q2,e,u,m,lam); hit=[t for t in single(X,G,SG,m) if abs(t[6]/(LN['CIV']*r)-1)<.012 and t[3]*sg>0]
    fo=len(hit)>0; su=False
    if fo:
        t=max(hit,key=lambda t:abs(t[5])); a=int(t[2]); ww=WD[int(t[1])]; A=np.average(q2[a:a+ww][u[a:a+ww]],weights=1/(e[a:a+ww][u[a:a+ww]]**2+.0009)); su=A*sg>=.4*abs(t[3]) and not explained(t,int(t[1]),a,q2,e,u,X,SG)
    R.append((w,d,fo,su,S[i,6],b))
np.save(f'ff_{sys.argv[1]}.npy',np.array(R,float))
