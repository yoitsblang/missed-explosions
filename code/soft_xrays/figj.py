# J0648 picture: three g photos on the same sky grid and light scale, and the two differences -> out/j0648.jpg
import json,math,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy import ndimage as nd
import auto
ra,dec=102.14947,-48.44916; D=json.load(open('dec.json'))['064835.7-482657']; W=['c4d_190207_035611_ooi_g_v1','c4d_210202_012428_ooi_g_v1','c4d_210202_013421_ooi_g_v1','c4d_250223_043644_ooi_g_v1']; E=[]
for w in W: x=[q for q in D if q[3].startswith(w)][0]; e=auto.load(x,ra,dec); E.append(e); print(x[0],e['I'].shape)
# grid 0.2", 70" wide
N=350; ps=.2; yy,xx=np.mgrid[0:N,0:N]; R=ra-(xx-N/2)*ps/3600/math.cos(math.radians(dec)); Q=dec+(yy-N/2)*ps/3600; G=[]
for e in E:
    px,py=e['w'].pix(R.ravel(),Q.ravel()); G.append(nd.map_coordinates(np.nan_to_num(e['I']),[py,px],order=3).reshape(N,N))
# stars of the grid: brightest points of the first image; shift, seeing and scale from them
cat=json.load(open('dq/auto/064835.7-482657.json')); G0=G[0]; S=nd.gaussian_filter(G0,2); pk=np.argwhere((S==nd.maximum_filter(S,25))&(S>S.std()*2)); pk=[p for p in pk if 25<p[0]<N-25 and 25<p[1]<N-25 and math.hypot(p[0]-N/2,p[1]-N/2)>20]
def meas(I,y,x):
    c=I[y-15:y+16,x-15:x+16]; Y,X=np.mgrid[-15:16,-15:16]; cx=cy=0.; s2=9.
    for _ in range(15):
        w=np.exp(-((X-cx)**2+(Y-cy)**2)/2/s2); T=(c*w).sum()
        if T<=0: return None
        cx,cy=(c*w*X).sum()/T,(c*w*Y).sum()/T; m=(c*w*((X-cx)**2+(Y-cy)**2)).sum()/T/2; s2=min(60,max(2,1/(1/m-1/s2) if m<s2 else 2*m))
    r=np.hypot(X-cx,Y-cy); return cx,cy,s2,(c*(r<11)).sum()
M=[[meas(I,*p) for p in pk] for I in G]; ok=[i for i in range(len(pk)) if all(m[i] for m in M)]; s0=np.array([M[0][i][2] for i in ok]); st=[i for i in ok if M[0][i][2]<np.percentile(s0,30)*1.25]; print('objects',len(ok),'stars',len(st))
sg=[np.median([m[i][2] for i in st]) for m in M]; print('seeing',[round(2.355*s**.5*ps,2) for s in sg]); H=[]
for I,m,s in zip(G,M,sg):
    dx=np.median([m[i][0]-M[0][i][0] for i in st]); dy=np.median([m[i][1]-M[0][i][1] for i in st]); J=nd.shift(I,(-dy,-dx),order=3); J=nd.gaussian_filter(J,math.sqrt(max(sg)+.02-s)); H.append(J)
f=lambda J,i:J[pk[i][0]-14:pk[i][0]+15,pk[i][1]-14:pk[i][1]+15].sum(); K=[np.median([f(J,i)/f(H[0],i) for i in st]) for J in H]; H=[J/k for J,k in zip(H,K)]; a,b,c=H[0],(H[1]+H[2])/2,H[3]
z=slice(N//2-75,N//2+75); v=np.percentile(a[z,z],99.7); nn=1.48*np.median(abs((c-a)[z,z]))
F,A=plt.subplots(1,5,figsize=(15,3.75)); T=['7 February 2019\nbefore','2 February 2021\nin the months of the X-rays','23 February 2025\nafter','2021 minus 2019\nnew light at the centre','2025 minus 2019\ngone again']
for q,(p,I) in enumerate(zip(A,(a,b,c,b-a,c-a))):
    p.imshow(np.arcsinh(np.clip(I[z,z],-v*.02,None)/v*12) if q<3 else I[z,z],origin='lower',cmap='gray' if q<3 else 'gray',vmin=0 if q<3 else -6*nn,vmax=np.arcsinh(9) if q<3 else 9*nn); p.set_title(T[q],fontsize=11); p.axis('off'); m=74.5; [p.plot(*u,'-',color='#ff8c42',lw=1.6) for u in (([m-17,m-9],[m,m]),([m+9,m+17],[m,m]),([m,m],[m+9,m+17]))]
A[0].plot([8,58],[8,8],'w-',lw=2); A[0].text(33,12,'10″',color='w',ha='center',fontsize=10); plt.subplots_adjust(0.004,0.01,0.996,0.84,0.03); plt.savefig('out/j0648.jpg',dpi=110,pil_kwargs=dict(quality=90))
Y,X=np.mgrid[:N,:N]; 
for y0,x0,l in [(N/2,N/2,'core')]:
    r=np.hypot(X-x0,Y-y0); d=b-a; w=np.exp(-r**2/2/(max(sg))); print('centre of new light offset arcsec',round(((d*w*(X-x0))[r<8].sum()/(d*w)[r<8].sum())*ps*2,2),round(((d*w*(Y-y0))[r<8].sum()/(d*w)[r<8].sum())*ps*2,2)); g=((a*w*(X-x0))[r<8].sum()/(a*w)[r<8].sum())*ps*2,((a*w*(Y-y0))[r<8].sum()/(a*w)[r<8].sum())*ps*2; print('galaxy centre',g); print('flux change core',d[r<8].sum()/a[r<8].sum(),'2025',(c-a)[r<8].sum()/a[r<8].sum())
