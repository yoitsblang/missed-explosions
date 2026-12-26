# numbers of a candidate from its full ZTF history: brightest, half times, colour and black-body temperature at and after the peak, power, place.  props.py oid...
import sys,json,math,numpy as np; from plh import series
P='../../unrep/'; J=json.load(open(P+'judged.json')); DU=json.load(open(P+'dust.json')); D=math.pi/180
h=6.626e-27; c=2.998e10; k=1.381e-16; W=dict(g=4746e-8,r=6366e-8,i=7829e-8); AX=dict(g=3.17,r=2.27,i=1.69)
def DL(z,H0=70.,Om=.3): n=1000; return (1+z)*299792.458/H0*sum(1/math.sqrt(Om*(1+z*(j+.5)/n)**3+1-Om) for j in range(n))*z/n*3.0857e24
def bb(g,z,ax,d):   # g={f:(flux,err)} microjansky
    K=[f for f in g if f in W]; F=np.array([g[f][0]*1e-29*10**(.4*AX[f]*ax) for f in K]); E=np.array([math.hypot(g[f][1],.03*abs(g[f][0]))*1e-29*10**(.4*AX[f]*ax) for f in K]); nu=np.array([c/W[f]*(1+z) for f in K]); ch=[]
    for T in np.geomspace(4000,100000,140): m=2*h*nu**3/c**2/np.expm1(h*nu/k/T)*(1+z)*math.pi/d**2; A=(m*F/E**2).sum()/(m*m/E**2).sum(); ch.append(((((F-A*m)/E)**2).sum(),T,A))
    x,T,A=min(ch); ok=[q for q in ch if q[0]<x+1]; L=lambda t,a:4*math.pi*a*5.67e-5*t**4; return T,ok[0][1],ok[-1][1],L(T,A),min(L(t,a) for _,t,a in ok),max(L(t,a) for _,t,a in ok)
def run(o,z=None):
    v=J[o]; z=z or v.get('z') or .1; ax=DU.get(o) or 0; R,t0=series(o,10); d=DL(z); g=R['g']; w=g[(g[:,0]>t0-40)&(g[:,0]<t0+700)&(g[:,2]<.25*max(1,np.percentile(g[:,1],99)))]; s=np.array([np.average(w[max(0,i-1):i+2,1],weights=w[max(0,i-1):i+2,2]**-2.) for i in range(len(w))]); i=s.argmax(); pk=s[i]; tp=w[i,0]
    u=w[(w[:,0]<tp)&(s<pk/2)]; lo=w[(w[:,0]>tp)&(s<pk/2)]; up=tp-u[-1,0] if len(u) else None; dn=lo[0,0]-tp if len(lo) else None
    m=23.9-2.5*math.log10(pk)-3.17*ax; M=m-5*math.log10(d/3.0857e19)+2.5*math.log10(1+z); nl=4*math.pi*d*d*c/W['g']*pk*1e-29*10**(.4*3.17*ax)
    out=dict(peak_g=round(23.9-2.5*math.log10(pk),2),tp=round(tp),half_up=up and round(up),half_down=dn and round(dn),z=round(z,3),M=round(M,1),nuLnu=f'{nl:.1e}')
    for nm,a,b in(('peak',-20,20),('30-70',30,70),('70-150',70,150),('150-300',150,300),('300-600',300,600)):
        G={}
        for f,q in R.items():
            y=q[(q[:,0]>=tp+a)&(q[:,0]<tp+b)]
            if len(y): ww=y[:,2]**-2.; G[f]=((y[:,1]*ww).sum()/ww.sum(),ww.sum()**-.5)
        if 'g' in G and 'r' in G and G['g'][0]>2.5*G['g'][1] and G['r'][0]>2.5*G['r'][1]: T=bb(G,z,ax,d); gr=-2.5*math.log10(G['g'][0]/G['r'][0])-.9*ax; ge=1.0857*math.hypot(G['g'][1]/G['g'][0],G['r'][1]/G['r'][0]); out[nm]=f"g {G['g'][0]:.1f}±{G['g'][1]:.1f} r {G['r'][0]:.1f}±{G['r'][1]:.1f}"+(f" i {G['i'][0]:.1f}±{G['i'][1]:.1f}" if 'i' in G else '')+f" g-r {gr:.2f}±{ge:.2f} T {T[0]:.0f} ({T[1]:.0f}-{T[2]:.0f}) L {T[3]:.1e}"
        else: out[nm]=' '.join(f"{f} {x[0]:.1f}±{x[1]:.1f}" for f,x in G.items())
    return out
if __name__=='__main__':
    for o in sys.argv[1:]:
        try: r=run(o); print('==',o,{a:b for a,b in r.items() if a not in('peak','30-70','70-150','150-300','300-600')}); [print('   ',a,r[a]) for a in('peak','30-70','70-150','150-300','300-600')]
        except Exception as e: print(o,repr(e))
