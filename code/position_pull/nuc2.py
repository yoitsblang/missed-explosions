# our events close to a core: does the camera pull explain the offset? core brightness from ZTF's own corrected magnitudes
import json,os,numpy as np,collections
P='../../unrep/'; K=json.load(open('qfit.json')); L=json.load(open('pull.json')); H=json.load(open(P+'host.json')); O=[]
fx=lambda m:10**(-.4*(m-23.9))
for o,q,_,_,r,pk,t0,own,n in L:
    if not own or t0<58700: continue
    h=H[o][0]; E,N=h['e'],h['n']                     # event minus galaxy core
    if np.hypot(E,N)>2.3: continue
    f=next(P+k+'/'+o+'.json' for k in('dl','d') if os.path.exists(P+k+'/'+o+'.json')); D=json.load(open(f))['det']; c=np.cos(np.radians(np.median([x['dec'] for x in D]))); a0=np.average([x['ra'] for x in D],weights=[x['sigmapsf']**-2 for x in D]); d0=np.average([x['dec'] for x in D],weights=[x['sigmapsf']**-2 for x in D])
    R=[]; ref=collections.defaultdict(list)
    for x in D:
        if x.get('magpsf_corr') and x['magpsf_corr']<30 and x.get('corrected'):
            s=1 if x['isdiffpos'] in(1,'1','t') else -1; v=fx(x['magpsf_corr'])-s*fx(x['magpsf']); 
            if v>0: ref[x['fid']].append(v)
    for x in D:
        qq=x['rfid']%100 if x.get('rfid') else q; k=K.get(f'after{qq}'); 
        if not k or not ref.get(x['fid']): continue
        s=1 if x['isdiffpos'] in(1,'1','t') else -1; rt=s*np.median(ref[x['fid']])/fx(x['magpsf']); R.append((x['mjd'],E+(x['ra']-a0)*c*3600,N+(x['dec']-d0)*3600,rt,k['k']*rt,k['err']*rt,x['sigmapsf'],qq))
    if len(R)<4: O.append((o,q,round(E,2),round(N,2),None,r,len(D))); continue
    A=np.array(R); w=1/(A[:,6]**2+.05**2); pr=np.average(A[:,4],weights=w); pe=abs(np.average(A[:,5],weights=w)); m=np.average(A[:,1],weights=w)
    sl=np.polyfit(A[:,3],A[:,1],1,w=np.sqrt(w))[0] if np.ptp(A[:,3])>1 else None
    O.append((o,int(collections.Counter(A[:,7]).most_common(1)[0][0]),round(m,2),round(np.average(A[:,2],weights=w),2),round(pr,2),r,len(R),round(pe,2),round(np.median(A[:,3]),1),None if sl is None else round(sl,3)))
json.dump(O,open('nuc2.json','w'),default=float)
if __name__=='__main__':
    G=[x for x in O if x[4] is not None]; A=np.array([(x[2],x[3],x[4]) for x in G],float); print(len(O),len(G))
    b=abs(A[:,2])>.25; print('strong pull expected',b.sum(),'corr E',np.corrcoef(A[b,0],A[b,2])[0,1],'N',np.corrcoef(A[b,1],A[b,2])[0,1]); print('slope E on predicted',np.polyfit(A[:,2],A[:,0],1),'N',np.polyfit(A[:,2],A[:,1],1))
    for x in sorted(G,key=lambda x:-abs(x[4]))[:45]: print(x)
