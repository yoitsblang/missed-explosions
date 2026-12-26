# look at the second round: light curve 2018-2020, colour picture, 2018 photo / later / difference   r2sheet.py -> r2_<k>.png
import json,os,math,numpy as np,matplotlib,importlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image; import absm,sys
P='F:/Clusters/nova/holes/'; R=json.load(open(P+'r2.json')); U={u['oid']:u for u in json.load(open(P+'sel.json'))}; absm.G=None
bad=lambda o:R[o]['mine'] or any('UG' in x[3] or x[0]=='milliquas' for x in R[o]['xm']) or (R[o]['wise'] and R[o]['wise'][0] and R[o]['wise'][1] and R[o]['wise'][0]-R[o]['wise'][1]>=.5 and R[o]['wise'][2]<.2)
I=[o for o in R if not bad(o)]; I.sort(key=lambda o:(absm.host(o) is None,R[o]['mh'])); json.dump(I,open(P+'r2_order.json','w')); print(len(R),len(I))
C=4; N=36
for p in range(0,len(I),N):
    if len(sys.argv)>1 and p//N not in map(int,sys.argv[1:]): continue
    S=I[p:p+N]; r=-(-len(S)//C); F,A=plt.subplots(r,5*C,figsize=(26,1.75*r),gridspec_kw=dict(width_ratios=[2.6,1,1,1,1]*C),squeeze=False); [a.axis('off') for a in A.flat]
    for j,o in enumerate(S):
        a=A[j//C,5*(j%C):5*(j%C)+5]; u=U[o]; h=absm.host(o); a[0].axis('on'); f=P+f'sl/{o}.json'; y=[]
        if os.path.exists(f):
            for z,q in json.load(open(f)).items():
                if math.hypot((q['ra']-u['ra'])*math.cos(math.radians(u['dec'])),q['dec']-u['dec'])*3600>.9 or not q['lc']: continue
                L=np.array(q['lc']); L=L[L[:,0]<59400]; a[0].plot((L[:,0]-58119)/365.25+2018,L[:,1],'.',ms=2.5,color={'zg':'#2a9d50','zr':'#d1495b','zi':'#8a6d3b'}[q['f']],alpha=.7); y+=list(L[:,1])
            for q in u['w']['H']:
                if q['start']: a[0].axvspan((q['start']-58119)/365.25+2018,(q['end']-58119)/365.25+2018,color='#4a90d9',alpha=.12)
            if y: a[0].set_ylim(np.percentile(y,99.5)+.2,np.percentile(y,.5)-.3)
        a[0].tick_params(labelsize=5.5,length=2); a[0].set_xlim(2018.1,2021.4); w=R[o]['wise']; a[0].set_title(f"{p+j} {o[3:]} {R[o]['mh']:.1f} "+(f"R{h['R']} s{h['sep']} r{h['r']} z{h['z']}" if h else 'no gal')+(f" M{R[o]['M']}" if R[o]['M'] else '')+(f" W{w[0]-w[1]:.2f}" if w and w[0] and w[1] and w[2]<.3 else '')+f" b{R[o]['b']:.0f}",fontsize=7,loc='left')
        g=P+f'pic/{o}.jpg'
        if os.path.exists(g): im=Image.open(g); k=im.size[0]; a[1].imshow(im); c=k/2; a[1].plot([c-.13*k,c-.05*k],[c,c],'y-',lw=1); a[1].plot([c,c],[c-.13*k,c-.05*k],'y-',lw=1)
        z=np.load(P+f'hd/df/{o}.npz')
        for b,k in zip(a[2:],'abd'):
            m=z[k]; q=np.nanmedian(m); s=1.48*np.nanmedian(abs(m-q)); b.imshow(m,origin='lower',cmap='gray',vmin=q-3*s,vmax=q+(12 if k=='d' else 25)*s)
    plt.tight_layout(pad=.25); plt.savefig(P+f'r2_{p//N}.png',dpi=72); plt.close(); print(p//N,len(S))
