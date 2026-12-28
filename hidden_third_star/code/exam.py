# what the frozen third-star model says about 2013-2026, before ASAS-SN or Gaia speeds are looked at
import sys; sys.argv=['x']; from joint2 import *
rng=np.random.default_rng(5); c=299792.458; R={}
S0=lambda t:t
def bjdmjd(y): return (y-2000)*365.25+51544.5
yrs=np.arange(2013.5,2027,1.)
for a in('111','101'):
    C=np.load(f'j2_{a}.npy'); I=rng.integers(len(C),size=600); Z=[];V=[]
    for i in I:
        T0,P,ph,A,e,w,P3,tau,ci,Om,fl=split(C[i,:11]); z=lambda t:(lambda n,r:A*(r*np.sin(n+w)+e*np.sin(w)))(*anom(np.atleast_1d(t),e,P3,tau))
        t=bjdmjd(yrs); N=(t-T0)/P; tt=T0+np.round(N)*P; Z.append(1440*(tt+z(tt)-(T00+np.round((tt-T00)/P00)*P00))); V.append(c*(z(t+20)-z(t-20))/40)
    R[a]=(np.array(Z),np.array(V))
# rivals fitted to the TESS times only
def fitp(k):
    N=np.r_[M[:,1],S[:,1]]; s=np.r_[np.zeros(len(M)),np.ones(len(S))]; X=np.stack([np.ones(len(N)),N,s]+([N*N] if k==2 else []),1); W_=1/er; q,*_=np.linalg.lstsq(X*W_[:,None],(ob-T00-N*P00)*W_,rcond=None); r=(ob-T00-N*P00-X@q)*W_; C_=np.linalg.inv((X*W_[:,None]).T@(X*W_[:,None])); return q,C_*max(1,(r@r)/(len(N)-X.shape[1])),r@r
out=['year,late_min_all_data,err,late_min_without_old_data,err,late_min_steady_pair,late_min_parabola_from_TESS,speed_km_s_all_data,err,speed_km_s_without_old_data,err']
q1,_,x1=fitp(1); q2,C2,x2=fitp(2); print('TESS misfit: straight %.0f, parabola %.0f, points %d'%(x1,x2,len(ob)))
w_=lambda v:(np.median(v,0),(np.percentile(v,84,axis=0)-np.percentile(v,16,axis=0))/2)
za,ea=w_(R['111'][0]); zb,eb=w_(R['101'][0]); g=(yrs>2014.5)&(yrs<2020.1)
va=R['111'][1]-R['111'][1][:,g].mean(1)[:,None]; vb=R['101'][1]-R['101'][1][:,g].mean(1)[:,None]; va,sa=w_(va); vb,sb=w_(vb)
for i,y in enumerate(yrs):
    N=round((bjdmjd(y)-T00)/P00); out.append('%.1f,%.1f,%.1f,%.1f,%.1f,%.1f,%.1f,%.2f,%.2f,%.2f,%.2f'%(y,za[i],ea[i],zb[i],eb[i],1440*(q1[0]+q1[1]*N),1440*(q2[0]+q2[1]*N+q2[3]*N*N),va[i],sa[i],vb[i],sb[i]))
print('\n'.join(out)); open('exam_prediction.csv','w').write('\n'.join(out)+'\n')
