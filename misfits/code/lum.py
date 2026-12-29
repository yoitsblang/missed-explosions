import json,math,numpy as np; from scipy.integrate import quad
O=json.load(open('nir.json')); D={o['_n']:o for o in json.load(open('final.json'))}; F=lambda s:float(s) if s and str(s).strip() else None
E=lambda u:(.3*(1+u)**3+.7)**-.5; dl=lambda z:299792.458/70*quad(E,0,z)[0]*(1+z)*3.0857e24
B=(('Jmag',1.235,1594),('Hmag',1.662,1024),('Kmag',2.159,666.7)); W=(('W1mag',3.353,309.5),('W2mag',4.603,171.8)); L=[]
def val(n):
    o=D[n]; r=O.get(str(n)); z=o['z']; p=[]; tm=(r.get('tm') or [None])[0]; wi=(r.get('wi') or [None])[0]
    if tm:
        for i,(k,l,f0) in enumerate(B):
            m,e=F(tm[2*i]),F(tm[2*i+1])
            if m and e: p.append((l,10**(-.4*m)*f0*1e-23))
    w4=None
    if wi:
        for i,(k,l,f0) in enumerate(W):
            m=F(wi[2*i]); 
            if m: p.append((l,10**(-.4*m)*f0*1e-23))
        if F(wi[7]): w4=10**(-.4*F(wi[6]))*8.363e3
    x=.51*(1+z); p.sort()
    if len(p)<2: return None
    lx=[math.log(a) for a,_ in p]; ly=[math.log(b) for _,b in p]; f=math.exp(np.interp(math.log(x),lx,ly)); lam=4*math.pi*dl(z)**2*f*2.998e14/x; lbol=10**(4.89+.91*math.log10(lam)); return lam,lbol,w4,tm[4] if tm else None,min(l for l,_ in p)<=x<=max(l for l,_ in p)
if __name__=='__main__':
    for n in D:
        if str(n) in O:
            v=val(n)
            if v: L.append((v[0],v[1],n,D[n]['name'],D[n]['z'],D[n]['grade'],D[n]['G'],v[3],v[2] and round(v[2],1),v[4],D[n]['right_elsewhere'],D[n]['infrared']))
    L.sort(reverse=True)
    for x in L[:22]: print('%.1e %.1e'%x[:2],*x[2:])
    print(len(L),'L5100>5e46:',sum(x[0]>5e46 for x in L if not x[10]))
