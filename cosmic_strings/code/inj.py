# artificial strings on real Euclid fields: doubled galaxies, found and measured with a SourceExtractor-like finder (sep)
import numpy as np,glob,sep,scipy.ndimage as nd,sys,time
KER=np.exp(-.5*(np.hypot(*np.mgrid[-2:3,-2:3])/1.0)**2); SG=.0025; t0=time.time()
def find(im,sg): return sep.extract(im,1.5,err=sg,minarea=5,filter_kernel=KER,deblend_nthresh=32,deblend_cont=.002,clean=True)
def meas(im,o):
    f,_,_=sep.sum_circle(im,o['x'],o['y'],3.2); return f
out=[]; rng=np.random.default_rng(5); hist=np.zeros((74,)); area=0
for f in sorted(glob.glob('im/*.npz')):
    A=np.load(f)['a'].astype('f8'); A=np.ascontiguousarray(np.nan_to_num(A)); sg=1.4826*np.median(abs(A-np.median(A)))
    if sg<.0015 or (A==0).mean()>.05: continue
    A-=np.median(A); o=find(A,sg); fl=meas(A,o); m=24.5-2.5*np.log10(np.clip(fl,1e-6,None)); k=(m<25.5)
    # separations of the real pairs in this field, same limits as the list
    from scipy.spatial import cKDTree
    X=np.c_[o['x'],o['y']][k]*.1; P=cKDTree(X).query_pairs(4,output_type='ndarray'); mm=m[k]; s=np.hypot(*(X[P[:,0]]-X[P[:,1]]).T); q=abs(mm[P[:,0]]-mm[P[:,1]])<.6; hist+=np.histogram(s[q],bins=np.arange(.3,4.05,.05))[0]; area+=A.size*.01/3600
    N=nd.gaussian_filter(rng.normal(size=A.shape),.6); N*=SG*np.sqrt(1-.16)/N.std(); c=nd.spline_filter(A,order=3); I=np.nonzero((m>17)&(m<24)&(o['x']>80)&(o['x']<A.shape[1]-80)&(o['y']>80)&(o['y']<A.shape[0]-80))[0]
    for i in I:
        for S in (.4,.5,.6,.8,1.,1.5,2.,3.):
            th=rng.uniform(0,np.pi); g=np.array([np.cos(th),np.sin(th)]); sp=S*10; t=rng.uniform(0,sp); cx,cy=o['x'][i],o['y'][i]; x0,y0=int(cx+g[0]*sp/2),int(cy+g[1]*sp/2); yy,xx=np.mgrid[y0-45:y0+46,x0-45:x0+46]; u=(xx-cx)*g[0]+(yy-cy)*g[1]; h=u>t; im=nd.map_coordinates(c,[yy-h*sp*g[1],xx-h*sp*g[0]],order=3,prefilter=False)*.4+N[yy,xx]; im=np.ascontiguousarray(im); q=find(im,SG)
            if not len(q): out.append((S,m[i]+1,0)+(np.nan,)*8); continue
            X=q['x']+x0-45,q['y']+y0-45; d1=np.hypot(X[0]-cx,X[1]-cy); d2=np.hypot(X[0]-cx-g[0]*sp,X[1]-cy-g[1]*sp); a,b=d1.argmin(),d2.argmin()
            if a==b or d1[a]>min(3,.4*sp) or d2[b]>min(3,.4*sp): out.append((S,m[i]+1,0)+(np.nan,)*8); continue
            F=meas(im,q[[a,b]]); 
            if F.min()<=0: out.append((S,m[i]+1,0)+(np.nan,)*8); continue
            M=24.5-2.5*np.log10(F); q=q[[a,b]]; e=1-q['b']/q['a']; p=q['theta']; de=np.hypot(e[0]*np.cos(2*p[0])-e[1]*np.cos(2*p[1]),e[0]*np.sin(2*p[0])-e[1]*np.sin(2*p[1])); dx,dy=X[0][b]-X[0][a],X[1][b]-X[1][a]; pa=(np.degrees(np.arctan2(dy,dx)-th)+90)%180-90; mu=-2.5*np.log10(q['peak'])-M
            out.append((S,m[i]+1,1,M.mean(),M[0]-M[1],np.log(q['a'][0]/q['a'][1]),de,mu[0]-mu[1],np.hypot(dx,dy)/10,pa,min(t,sp-t)/10))
    print(f,len(I),round(time.time()-t0),flush=True)
np.savez('inj.npz',o=np.array(out),hist=hist,area=area)
