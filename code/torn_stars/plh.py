# plh.py out.png oid...   full history of extra light from H/<oid>.npz, with the galaxy picture
import sys,json,collections,os,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
P='../../unrep/'; LF={x['oid']:x for x in json.load(open(P+'left.json'))}; J=json.load(open(P+'judged.json')); I=sys.argv[2:]; n=len(I)
def series(o,step=12):
    a=np.load(f'H/{o}.npz')['a']; t0=LF[o]['firstmjd']; R={}
    for fl in(0,1,2):
        A=[]
        for g in np.unique(a[a[:,1]==fl,0]):
            v=a[a[:,0]==g]; b=v[:,2]<t0-120
            if b.sum()<15: b=(v[:,2]<t0-120)|(v[:,2]>t0+900)
            if b.sum()<15: continue
            f=10**(-.4*(v[:,3]-23.9)); e=f*v[:,4]/1.0857; m=np.median(f[b]); s=1.48*np.median(abs(f[b]-m)); A+=[(t,x-m,max(s,y)) for t,x,y in zip(v[:,2],f,e)]
        if not A: continue
        N=collections.defaultdict(list); [N[int(t/step)].append((t,x,e)) for t,x,e in sorted(A)]
        R['gri'[fl]]=np.array([(np.mean([q[0] for q in w]),np.average([q[1] for q in w],weights=[q[2]**-2. for q in w]),max(sum(q[2]**-2. for q in w)**-.5,1e-3)) for k,w in sorted(N.items())])
    return R,t0
if __name__=='__main__':
    F,X=plt.subplots(n,2,figsize=(14,2.5*n),gridspec_kw=dict(width_ratios=[6,1]),squeeze=False)
    for o,(a,b) in zip(I,X):
        R,t0=series(o); mx=1
        for k,c in(('i','#c9a227'),('r','#d1495b'),('g','#2a9d50')):
            if k in R: v=R[k]; v=v[v[:,2]<max(4,np.percentile(v[:,2],85))]; a.errorbar((v[:,0]-58119)/365.25+2018,v[:,1],v[:,2],fmt='o',ms=2.6,lw=.7,color=c,alpha=.9); mx=max(mx,np.nanmax(v[:,1]) if k!='i' else 0)
        h=J[o]['host']; a.axhline(0,color='#888',lw=.6); a.axvline((t0-58119)/365.25+2018,color='#bbb',lw=.7,ls=':'); a.set_ylim(-.3*mx,1.15*mx); a.set_xlim(2018.1,2026); a.set_title(f"{o}  host r {h['r']:.1f} W {h['w']} off {h['s']} z {J[o].get('z') and round(J[o]['z'],2)} M {J[o].get('M')} {J[o]['why'][:24]} {'G' if J[o]['garr'] else ''}",fontsize=9,loc='left')
        f=P+f'pic/{o}.jpg'; b.axis('off')
        if os.path.exists(f): im=Image.open(f); w=im.size[0]; b.imshow(im.crop((w//4,w//4,3*w//4,3*w//4)))
    plt.tight_layout(pad=.4); plt.savefig(sys.argv[1],dpi=75)
