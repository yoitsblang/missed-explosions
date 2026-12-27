# fit of the light law: how fast does each asteroid fade with distance from the Sun?  n = 2 is reflected sunlight
import csv,glob,sys,numpy as np,json
def read(fs):
    A=[]
    for f in fs:
        for r in csv.reader(open(f)):
            if r[0]=='number_mp' or '' in r[:12]: continue
            A.append([float(v) for v in r])
    return np.array(A)
def geom(A):
    ep=A[:,2]+2455197.5;ra,de=np.radians(A[:,3]),np.radians(A[:,4]);u=np.stack([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)],1)
    d=ep-2451545;e=np.radians(23.4393);S=np.zeros((len(A),3))
    for m,a,L0,n in((1/1047.35,5.2026,34.40,.0830853),(1/3497.9,9.5549,49.94,.0334442)):      # Sun's wobble around the barycentre (Jupiter, Saturn)
        L=np.radians(L0+n*d);S-=np.stack([np.cos(L),np.sin(L)*np.cos(e),np.sin(L)*np.sin(e)],1)*(m*a)
    G=A[:,8:11]-S;R=np.linalg.norm(G,axis=1);P=10**((A[:,5]-A[:,6])/5);c=-(u*G).sum(1)/R          # r^2 = R^2 + D^2 - 2 R D cos(elong); r D = P
    D=np.full(len(A),2.);
    for k in range(60):
        r=np.sqrt(R*R+D*D-2*R*D*c);f=r*D-P;df=r+D*(D-R*c)/r;D=np.clip(D-f/df,.01,200)
    r=np.sqrt(R*R+D*D-2*R*D*c);p=G+u*D[:,None];lon=np.arctan2(p[:,1]*np.cos(e)+p[:,2]*np.sin(e),p[:,0])
    v=G+0;pg=u;x=u[:,0];yy=u[:,1]*np.cos(e)+u[:,2]*np.sin(e);gl=np.arctan2(yy,x);chk=np.degrees(np.arccos(np.clip((r*r+D*D-R*R)/(2*r*D),-1,1)))
    return r,D,gl,chk
def fit(lr,ph,gl,m,terms=2):
    X=[np.ones_like(lr),ph,-2.5*lr]
    if terms: X+=[np.cos(2*gl),np.sin(2*gl)]
    if terms>1: X+=[np.cos(gl),np.sin(gl)]
    X=np.stack(X,1);w=np.ones(len(m));
    for k in range(25):
        c,*_=np.linalg.lstsq(X*w[:,None],m*w,rcond=None);res=m-X@c;s=1.4826*np.median(np.abs(res))+1e-4;z=np.abs(res)/(1.5*s);w=np.sqrt(np.where(z>1,1/z,1))
    dof=max(1,len(m)-X.shape[1]);W=w*w;C=np.linalg.inv((X*W[:,None]).T@X);s2=(W*res**2).sum()/dof
    return c,np.sqrt(np.diag(C)*s2),np.sqrt(s2)
if __name__=='__main__':
    A=read(sys.argv[1:]);r,D,gl,chk=geom(A);print(len(A),'visits; phase angle check, median difference',np.median(np.abs(chk-np.degrees(np.abs(A[:,7])))).round(3))
    ph=np.degrees(np.abs(A[:,7]));lr=np.log10(r);O=[]
    for n in np.unique(A[:,0]):
        i=np.where((A[:,0]==n)&(ph>3))[0]
        if len(i)<25: continue
        for tm in(0,1,2):
            c,e,s=fit(lr[i]-lr[i].mean(),ph[i],gl[i],A[i,6],tm)
            if tm==0: o=[int(n),len(i),r[i].min(),r[i].max()]
            o+=[2-c[2],e[2],s,c[1]]                            # reduced magnitude = H + b*phase + 2.5(n-2)log r
        O.append(o)
    O=np.array(O);
    for k,t in enumerate(('level+phase','+2 lon terms','+4 lon terms')):
        n=O[:,4+4*k];e=O[:,5+4*k];g=e<.15;print(t,'n: median',np.median(n[g]).round(3),'spread',(1.4826*np.median(np.abs(n[g]-np.median(n[g])))).round(3),'median error',np.median(e).round(3),'with error<0.15:',g.sum(),'scatter mag',np.median(O[:,6+4*k]).round(3),'phase slope',np.median(O[:,7+4*k]).round(4))
    np.save('s2_fit.npy',O)
