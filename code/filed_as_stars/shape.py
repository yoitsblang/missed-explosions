# one flare and nothing else?  shape.one(id) -> dict(k='single'...) from the public ZTF light curve (March 2018 to the latest release)
import json,os,math,sys,numpy as np; sys.path.append('F:/Clusters/nova/holes'); from depth import nightly
P='F:/Clusters/nova/holes/sr/'
def rm(x): return np.array([np.median(x[max(0,i-1):i+2]) for i in range(len(x))])
def one(o,a,d,R=1.0,base=P):
    f=base+f'sl/{o}.json'
    if not os.path.exists(f): return None
    B=None; J=json.load(open(f)); al=[]
    for z,v in J.items():
        if math.hypot((v['ra']-a)*math.cos(math.radians(d)),v['dec']-d)*3600>R or len(v['lc'])<12: continue
        N=nightly(np.array(sorted(v['lc']))); t,F=N[:,0],N[:,1]
        if len(N)<10: continue
        s=rm(F); i=int(np.argmax(s)); tp=t[i]; far=(t<tp-90)|(t>tp+330); r=dict(z=z,f=v['f'],field=v['field'],n=len(N),tp=round(float(tp)),nfar=int(far.sum()),t0=round(float(t[0])),t1=round(float(t[-1])))
        near=~far
        if far.sum()>=8:
            c=float(np.median(F[far])); q=1.48*float(np.median(abs(F[far]-c))); A=float(s[i]-c); top=float(rm(F[far]).max()-c); hi=near&(F>c+.4*A); r.update(c=round(c,1),A=round(A,1),sn=round(A/max(q,1e-3),1),out=round(top/max(A,1e-3),2),nhi=int(hi.sum()),dur=round(float(np.ptp(t[hi]))) if hi.sum() else 0,mp=round(23.9-2.5*math.log10(max(A,.05)),2),mb=round(23.9-2.5*math.log10(max(c,.05)),2)); r['k']='single' if r['sn']>=5 and r['out']<=.4 and r['nhi']>=4 and 6<r['dur']<420 else 'other'
        else: r['k']='only the flare' if near.sum()>=8 and np.ptp(t)<450 else 'few'; r['mp']=round(23.9-2.5*math.log10(max(float(s[i]),.05)),2)
        al.append(r)
    if not al: return dict(k='no curve')
    rank={'single':3,'only the flare':2,'other':1,'few':0}; B=max(al,key=lambda r:(rank[r['k']],r['n'])); B['ks']=[x['k'] for x in al]; return B
if __name__=='__main__':
    import collections
    O={o['id']:o for o in json.load(open(P+'pool.json'))}; X=json.load(open(P+'gx.json')); I=[i for i in json.load(open(P+'order.json')) if os.path.exists(P+f'sl/{i}.json')]; w=lambda o:any('2018-01'<=x[4][:7]<='2019-07' for x in o['K'])
    R={i:one(i,O[i]['ra'],O[i]['dec']) for i in I}; json.dump(R,open(P+'shape.json','w'))
    for T in(2,6):
        for l,g in(('known',True),('unlisted',False)): S=[i for i in I if O[i]['T']==T and w(O[i])==g]; print('table',T,l,len(S),collections.Counter(R[i]['k'] for i in S))
    for i in [i for i in I if R[i]['k'] in('single','only the flare') and not w(O[i])][:25]: print(i,O[i]['type'],O[i]['K'],O[i]['Q'],{k:R[i].get(k) for k in('f','k','tp','mp','mb','sn','out','nhi','dur','nfar','ks')})
