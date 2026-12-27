# E5 search for the second eclipse in the TESS light of the one-orbit candidates. rules: E4_protocol.md, part E5
import json,os,sys,numpy as np,csv
from ana import *
o=load();ix={int(i):k for k,i in enumerate(o['id'])};W=json.load(open('e5/plan.json'));e1={int(k) for k in json.load(open('one.json'))};pub={int(r['gaia_dr4']) for r in csv.DictReader(open('./calculated_eclipses/stars.csv'))}
yy,xx=np.mgrid[:11,:11];rob=lambda a:1.4826*np.median(np.abs(a-np.median(a)))
OFF=((0,0),(3,0),(-3,0),(0,3),(0,-3))
def light(t,F,off,nc=6):
    m=F.shape[1];yy,xx=np.mgrid[:m,:m];h=(m-1)/2;d=np.hypot(xx-h-off[0],yy-h-off[1]);d0=np.hypot(xx-h,yy-h);f=F[:,d<=1.6].sum(1);X=F[:,(d>2.6)&(d0>2.6)];X=X-np.median(X,0);U=np.linalg.svd(X/np.maximum(X.std(0),1e-6),full_matrices=False)[0][:,:nc];cad=np.concatenate([[0],np.where(np.diff(t)>.3)[0]+1,[len(t)]]);A=[U]
    for a,e in zip(cad[:-1],cad[1:]):
        c=np.zeros((len(t),2));c[a:e,0]=1;c[a:e,1]=(t[a:e]-t[a:e].mean()) if e-a>12 else 0;A.append(c)
    A=np.concatenate(A,1);g=np.ones(len(t),bool)
    for _ in range(6):
        c=np.linalg.lstsq(A[g],f[g],rcond=None)[0];r=f-A@c;s=rob(r[g]);g=(r>-2.5*s)&(r<4*s)
    return r,s
def boxes(t,r,L):
    """box means: centre, depth, length; both sides need 3 bins of light within a day"""
    B=[]
    for D in (.5*L,L,1.5*L):
        D=max(D,.17)
        for c in np.arange(t[0],t[-1],1/12):
            i=np.abs(t-c)<=D/2;a=(t<c-D/2)&(t>c-D/2-1);b=(t>c+D/2)&(t<c+D/2+1)
            if i.sum()<max(2,.7*D*12) or a.sum()<3 or b.sum()<3: continue
            B.append((c,D,r[i].mean()-.5*(np.median(r[a])+np.median(r[b]))))
    return np.array(B) if B else np.zeros((0,3))
def snr(t,r,L):
    B=boxes(t,r,L);S=np.zeros(len(B))
    for D in set(B[:,1]) if len(B) else (): q=B[:,1]==D;S[q]=B[q,2]/max(rob(B[q,2]),1e-6)
    return B,S
if __name__=='__main__':
    R=[];bg=[];tot=0.
    for w in W:
        f=f"e5/{w['id']}_{w['s']}.npz"
        if not os.path.exists(f): continue
        z=np.load(f)
        if len(z['t'])<60: continue
        t,F=z['t'],z['F'].astype(float);r,s=light(t,F,(0,0));B,S=snr(t,r,w['L'])
        if not len(B): continue
        i=np.abs(B[:,0]-w['t'])<w['h'];k=ix[w['id']];tm=o['gm'][k]-.45;fl=10**(.4*(20.44-tm))*.75;dz=np.median([d for _,d in w['d']]);dep=1-10**(-.4*dz);cov=len(set(np.round(B[i,0]*12)))/(2*w['h']*12)
        out=~i&(np.abs(B[:,0]-w['t'])>w['h']+w['L']);  # outside: independent stretches as long as the window
        q=B[out,0];blk=np.floor((q-w['t'])/(2*w['h']));bg+=[(float(-S[out][blk==b].min()),w['id'],float(-B[out][blk==b][S[out][blk==b].argmin(),2]/fl/dep)) for b in set(blk) if (blk==b).sum()>.5*2*w['h']*12*2]
        x=dict(id=w['id'],kind=w['kind'],s=w['s'],n=w['n'],h=w['h'],cov=cov,t=w['t'],group='a' if w['id'] in pub else 'b' if w['id'] in e1 else 'c',dep=dep,G=float(o['gm'][k]),need=dep*fl/max(np.median([rob(B[B[:,1]==D,2]) for D in set(B[:,1])]),1e-6))
        if i.any():
            j=np.where(i)[0][S[i].argmin()];x.update(snr=float(-S[j]),at=float(B[j,0]),D=float(B[j,1]),depT=float(-B[j,2]/fl));oth=[]
            for of in OFF[1:]:
                r2,_=light(t,F,of);B2,S2=snr(t,r2,w['L']);z2=np.abs(B2[:,0]-B[j,0])<.3;oth.append(round(float(-S2[z2].min()),1) if z2.any() else None)
            x['oth']=oth
        R.append(x)
    b=np.array([q[0] for q in bg]);d=np.array([q[2] for q in bg]);n=sum('snr' in x for x in R);print('windows with light',len(R),'usable',n,'background stretches',len(b),'their S/N: median %.1f 90%% %.1f 99%% %.1f'%tuple(np.percentile(b,[50,90,99])))
    # threshold: with the depth rule the rate of false hits in all windows is one
    okd=(d>.4)&(d<2.5);th=next(x for x in np.arange(3,60,.1) if ((b>x)&okd).mean()*n<=1);print('threshold %.1f'%th,'(stretches above it with a fitting depth: %d)'%((b>th)&okd).sum());json.dump(dict(R=R,th=th),open('e5/res.json','w'),default=float)
    if '-look' in sys.argv:
        for x in sorted(R,key=lambda x:-x.get('snr',0)):
            if x.get('snr',0)<th*.7: continue
            q=x['depT']/x['dep'];hit=x['snr']>th and .4<q<2.5 and all(v is None or v<x['snr']/2 for v in x['oth']);print('HIT' if hit else '   ',x['group'],x['id'],'s',x['s'],'n',x['n'],'at %.2f, calculated %.2f +- %.1f'%(x['at'],x['t'],x['h']),'S/N %.1f'%x['snr'],'depth %.3f ZTF %.3f'%(x['depT'],x['dep']),'other places',x['oth'],'G %.1f'%x['G'])
        for g in 'abc':
            Y=[x for x in R if x['group']==g];print(g,'stars',len({x['id'] for x in Y}),'windows',len(Y),'fair chance (depth of ZTF at 5 sigma, cover > 0.9):',len({x['id'] for x in Y if x['need']>5 and x['cov']>.9}))
