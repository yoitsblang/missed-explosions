# Test A: add all scans along the path of a tone that is steady at the Solar System barycentre. Usage: s1a.py chunk ...   (S1_protocol_barnard.md)
import numpy as np,json,sys,os
N=1<<20;CO=1033216;c=299792458.
M=[json.load(open(f'npy/gj{i}.json')) for i in range(6)]
RA=np.radians(269.452*1.0);DE=np.radians(4.7392)          # J2000 position; 0.1 deg is good enough for the drift
n=np.array([np.cos(DE)*np.cos(RA),np.cos(DE)*np.sin(RA),np.sin(DE)])
lat=np.radians(38.43312);lon=np.radians(-79.83983);R=6370.6e3;W=7.292115e-5
def sun(j):                                                 # geocentric Sun, au (Meeus, low precision)
    d=j-2451545.0;g=np.radians(357.529+0.98560028*d);q=280.459+0.98564736*d;L=np.radians(q+1.915*np.sin(g)+0.020*np.sin(2*g));r=1.00014-0.01671*np.cos(g)-0.00014*np.cos(2*g);e=np.radians(23.439)
    return np.array([r*np.cos(L),r*np.sin(L)*np.cos(e),r*np.sin(L)*np.sin(e)])
def vr(mjd):                                                # speed of the telescope towards the star, m/s
    j=mjd+2400000.5;h=.02;vE=-(sun(j+h)-sun(j-h))/(2*h*86400)*1.495978707e11
    g=np.radians((280.46061837+360.98564736629*(j-2451545.0))%360)+lon+np.radians((j-2451545)/36525*1.2812)*0; v=W*R*np.cos(lat)*np.array([-np.sin(g),np.cos(g),0])
    return float((vE+v)@n)
def path(i,f0,sign=1,tref=M[0]['tstart']):                  # channel shift of each of the 16 samples of scan i
    m=M[i];t=m['tstart']+(np.arange(m['nt'])+.5)*m['tsamp']/86400;v0=vr(tref);return np.array([sign*f0*1e6*(vr(x)-v0)/c/(m['foff']*1e6) for x in t])
def norm(x,c0):                                             # flatten the passband, fill the centre spikes, noise = 1 per sample
    x=x.astype('f4');nt,L=x.shape;k=np.arange(L)
    for s in range((c0//CO)*CO+CO//2-CO,c0+L+CO,CO):
        q=s-c0
        if 2<=q<L-2: x[:,q-1:q+2]=((x[:,q-2]+x[:,q+2])/2)[:,None]
    B=1024;m=x[:,:L//B*B].reshape(nt,-1,B);med=np.median(m,axis=2);cx=(np.arange(L//B)+.5)*B
    for t in range(nt):
        b=np.interp(k,cx,med[t]);x[t]=x[t]/np.where(b>0,b,1)-1
        s=1.4826*np.median(np.abs(x[t]-np.median(x[t])));x[t]=(x[t]-np.median(x[t]))/s
    return x
def stack(X,ids,f0,sign,half=0.):
    z=np.zeros(N,'f4');w=0
    for i in ids:
        for t,s in enumerate(path(i,f0,sign)):
            o=int(np.floor(s+half+.5));a=max(0,-o);b=min(N,N-o);z[a:b]+=np.minimum(X[i][t,a+o:b+o],50);w+=1
    z/=np.sqrt(w);return z/(1.4826*np.median(np.abs(z-np.median(z))))
if __name__=='__main__':
    print('drift expected at 1420 MHz, Hz/s:',[round(1420.4e6*(vr(m['tstart']+.0016)-vr(m['tstart']))/(.0016*86400)/c,4) for m in M],'shift over the hour, channels',round(path(5,1420.4)[-1],1))
    OUT=json.load(open('s1a.json')) if os.path.exists('s1a.json') else {}
    for ch in map(int,sys.argv[1:]):
        X=[norm(np.load(f'npy/gj{i}_{ch}.npy'),ch*N) for i in range(6)];f0=M[0]['fch1']+M[0]['foff']*(ch+.5)*N;r=dict(f0=f0)
        for nm,ids,sg in(('star',(0,2,4),1),('sky',(1,3,5),1),('mirror',(0,2,4),-1),('still',(0,2,4),0)):
            H=[]
            for half in(0.,.5):
                z=stack(X,ids,f0,sg,half);k=np.argsort(-z)[:4000];H+=[(int(a),half,float(z[a])) for a in k if z[a]>5.0]
                if half==0: r['h_'+nm]=np.histogram(z,np.arange(-8,20,.25))[0].tolist()
            H.sort(key=lambda h:-h[2]);K=[]
            for h in H:
                if all(abs(h[0]-g[0])>20 for g in K): K.append(h)
                if len(K)>=60: break
            for g in range(len(K)):
                a,half,s=K[g];per=[]
                for i in range(6):
                    sh=path(i,f0,sg);v=[X[i][t,min(N-1,max(0,a+int(np.floor(q+half+.5))))] for t,q in enumerate(sh)];per.append(round(float(np.sum(v)/4),1))
                K[g]=(round(M[0]['fch1']+M[0]['foff']*(ch*N+a),6),round(s,2),per)
            r[nm]=K
        OUT[str(ch)]=r;json.dump(OUT,open('s1a.json','w'))
        print(ch,round(f0,2),{k:(len(r[k]),r[k][:2]) for k in('star','sky','mirror','still')},flush=True)
