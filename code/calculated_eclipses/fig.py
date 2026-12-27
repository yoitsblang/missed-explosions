# figures of the public page. venv python fig.py <outdir>
import json,sys,os,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
import fitx;from fitx import *;import ana
INK,SEC,GRID,BL,OR,AQ,GR='#191919','#666666','#e6e6e6','#257de0','#f47230','#00b894','#b9b9b9'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.edgecolor':'#bdbdbd','axes.labelcolor':SEC,'xtick.color':SEC,'ytick.color':SEC,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.8,'figure.facecolor':'white'})
out=sys.argv[1];o=load();g=geom(o);ix={i:k for k,i in enumerate(o['id'])}
def offsets(L,o,g,ix,folder,quiet=.02):
    # low nights: distance from the nearest calculated date, in units of its error (error of the date and half an eclipse added up); also all good nights
    A=[];B=[];n=0
    for i in L:
        f=f'{folder}/{i}.json'
        if not os.path.exists(f): continue
        d=json.load(open(f))
        if not d: continue
        a=ana.nights(d)
        if not a: continue
        t,l,_=[x for x in ana.allpts(a)][:3]
        if len(t)<100 or l.sum()>quiet*len(t): continue
        n+=1;k=ix[i];P=o['period'][k];z=[]
        for j in(1,2):
            tc=T0+g[f't{j}'][k];m=np.round((t-tc)/P);z.append((t-tc-m*P)/np.sqrt(max(g['st'][k],.02)**2+(m*o['period_error'][k])**2+(g[f'd{j}'][k]/2+.15)**2))
        z=np.array(z);z=z[np.abs(z).argmin(0),np.arange(len(t))];A+=z[l].tolist();B+=z.tolist()
    return np.array(A),np.array(B),n
def proof():
    A,B,n=offsets(json.load(open('pick_now.json')),o,g,ix,'lc');z=np.load('orbc.npz');oc={k:z[k] for k in z.files};gc=geom(oc);ixc={i:k for k,i in enumerate(oc['id'])};pc=json.load(open('pickc.json'));Ac,Bc,nc=offsets(pc,oc,gc,ixc,'lc')
    e=np.arange(-10,10.01,.5);fig,ax=plt.subplots(2,1,figsize=(7.2,4.9),sharex=True,sharey=True,constrained_layout=True)
    for x,(a,b,m,c,t) in zip(ax,((A,B,n,BL,f'{n} orbits seen from the side'),(Ac,Bc,nc,GR,f'Control: {nc} orbits tilted 10 to 20 degrees more, which can not eclipse'))):
        h=np.histogram(a,e)[0];w=np.histogram(b,e)[0];r=1000*h/np.maximum(w,1);x.bar((e[1:]+e[:-1])/2,r,.42,color=c,zorder=3);x.set_title(t,loc='left',fontsize=10,color=INK);x.grid(axis='y',color=GRID,lw=.8,zorder=0);x.tick_params(length=0);print(t,h.tolist(),np.round(r,1).tolist())
    ax[0].annotate(f'{np.histogram(A,[-1,1])[0][0]} faint nights within\none error of the date',(1.1,ax[0].get_ylim()[1]*.75),color=SEC,fontsize=9)
    ax[1].set_xlabel('Distance of the night from the calculated date, in units of the error of the date');fig.supylabel('Faint nights per 1,000 good nights',fontsize=9,color=SEC);fig.savefig(f'{out}/proof.png',dpi=170);plt.close(fig)
def gallery(keys):
    F=json.load(open('final.json'));C1=json.load(open('tcen.json'));fig,ax=plt.subplots(4,3,figsize=(9,9.6),constrained_layout=True)
    from tess import lcurve
    for x,key in zip(ax.flat,keys):
        r=F[key];i=r['id'];X=expo(json.load(open(f'lc/{i}.json')));T,P,D=r['T'][1],r['P'][1],r['D'][1];h=lambda t:24*((t-T)-P*np.round((t-T)/P));W=max(24*D*1.6,5)
        for c in r['C'][:1]:
            z=np.load(f'tc/{i}_{int(c[4])}.npz');t,f,b=lcurve(z['t'],z['F'],z['q']);u=h(t);m=np.abs(t-c[0])<W/24;o1=np.abs(t-c[0])[m]>.55*D;f=f/np.median(f[m][o1]) if o1.sum()>5 else f;x.plot(u[m],100*f[m],'.',ms=3,color=AQ,zorder=2)
        for fi,c in((0,BL),(1,OR)):
            y=X[X[:,3]==fi];u=h(y[:,0]);m=np.abs(u)<W;x.plot(u[m],100*10**(-.4*y[m,1]),'o',ms=5,mfc=c,mec='white',mew=.7,zorder=3+fi)
        x.set_xlim(-W,W);x.grid(axis='y',color=GRID,lw=.8);x.tick_params(length=0);x.set_title(f'…{str(i)[-6:]}   every {P:.1f} days',loc='left',fontsize=9,color=INK)
    H=[plt.Line2D([],[],marker='o',ls='',color=c,ms=6,label=l) for c,l in((BL,'ZTF green'),(OR,'ZTF red'),(AQ,'TESS (one passage)'))];fig.legend(handles=H,loc='outside upper left',ncol=3,frameon=False,fontsize=9);fig.supxlabel('Hours from mid-eclipse',fontsize=9,color=SEC);fig.supylabel('Brightness, % of normal',fontsize=9,color=SEC);fig.savefig(f'{out}/eclipses.png',dpi=170);plt.close(fig)
if __name__=='__main__':
    F=json.load(open('final.json'));K=[(max(r['dep'][:2])*min(1,(r['orbZ']+min(r['nT'],2))/3),k) for k,r in F.items() if r['id']!=2272770494020883328];K=[k for _,k in sorted(K,reverse=True)[:12]]
    if 'gallery' in sys.argv or len(sys.argv)<3: gallery(K)
    if 'proof' in sys.argv or len(sys.argv)<3: proof()
