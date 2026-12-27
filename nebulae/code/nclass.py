# colour of a spot at 0.8"/px with stars left out: gas has no light in the red channel (i/z). cls(ra,dec,R) -> dict
import sys,math,json,numpy as np; sys.path.insert(0,'.'); import neb,hips
def cls(a,d,R,step=.8):
    h=max(60,min(R*4,110)); c,m=hips.cut(a,d,half=h,step=step,o=9); f=c.astype(np.float32); n=len(f)//2; yy,xx=np.mgrid[-n:n+1,-n:n+1]; q=np.hypot(yy,xx)*step; I=f.mean(2); far=(q>R*1.7)&(q<h)&m
    if far.sum()<300: return None
    lo=np.percentile(I[far],45); bg=np.array([np.median(f[...,j][far&(I<=lo)]) for j in range(3)]); sg=np.array([1.48*np.median(abs(f[...,j][far&(I<=lo)]-bg[j])) for j in range(3)])
    # best centre within R: maximise blue+green minus red of the floor
    inn=(q<=max(R*.85,5))&m; p=f[inn]; L=np.percentile(p.sum(1),40); v=np.median(p[p.sum(1)<=L],0)-np.array([np.median(f[...,j][far][f[far].sum(1)<=np.percentile(f[far].sum(1),40)]) for j in range(3)]); pk=float(I[(q<=6)&m].max()) if ((q<=6)&m).any() else 0
    return dict(dR=round(float(v[0]),1),dG=round(float(v[1]),1),dB=round(float(v[2]),1),s=round(float(sg.mean()),1),peak=round(pk))
if __name__=='__main__':
    import csv; K=[k for k in json.load(open('known.json')) if 5<abs(k[5])<10.2 and 14<=k[3]<=90 and k[2]<-25 and 236<k[4]<346]; print('known nebulae'); 
    for k in K: print(k[0],k[3],cls(k[1],k[2],max(7,min(k[3]/2,30))))
    U=json.load(open('t/look_27_1807.json')); lab={1:'gal',12:'gal',21:'gal',25:'gal',29:'gal',34:'gal',35:'gal',38:'gal',41:'gal',45:'gal',46:'gal',49:'gal',52:'gal',53:'gal',54:'gal',56:'gal',58:'gal',60:'gal',65:'gal',67:'gal',70:'gal?',73:'gal?',74:'DISC',2:'star',3:'star',5:'star',7:'star',11:'star',13:'star',24:'star',31:'star',47:'star',55:'star',10:'seam',26:'seam'}
    for i,l in lab.items(): z=U[i-1]; print(l,i,z['band'],z['R'],cls(z['ra'],z['dec'],z['R']))
