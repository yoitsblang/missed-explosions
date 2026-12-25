# host galaxy (smallest distance in units of its size), its distance, and how bright the supernova was: absm.host(oid), absm.sn(oid,fade row)
import json,math
P='F:/Clusters/nova/holes/'
def dm(z):   # flat, H0 70, Om 0.3
    n=400; s=sum((.5 if i in(0,n) else 1)/math.sqrt(.3*(1+z*i/n)**3+.7) for i in range(n+1))*z/n; return 5*math.log10(299792.458/70*s*(1+z)*1e5)
G=None
def host(o):
    global G
    if G is None: G=json.load(open(P+'gal.json'))
    L=[x for x in G.get(o,[]) if x[6] and x[6]<22.8 and x[1]!='PSF']; 
    if not L: return None
    N=[x for x in L if x[0]/max(x[4] or 0,.5)<=4]; h=min(N,key=lambda x:x[6]) if N else min(L,key=lambda x:x[0]/max(x[4] or 0,.5)); z=h[10] if h[10] and h[10]>.001 else None; q='spec' if z else 'phot'; z=z or h[8]
    return dict(sep=h[0],R=round(h[0]/max(h[4] or 0,.5),2),r=round(h[6],2),re=round(h[4] or 0,2),ra=h[2],dec=h[3],z=round(z,3) if z else None,ze=round(h[9],3) if q=='phot' and h[9] else 0,q=q if z else '',psf=min([x[0] for x in G[o] if x[1]=='PSF'] or [99]))
def snmag(f):   # light of the supernova alone at the start of the public data = early minus late
    if f['kind']=='gone' or f.get('mL') is None: return f['m0']
    d=10**(-.4*f['m0'])-10**(-.4*f['mL']); return round(-2.5*math.log10(d),2) if d>0 else None
if __name__=='__main__':
    import statistics as st; M=[]; bad=[]
    for u in json.load(open(P+'sel.json')):
        o,w,f=u['oid'],u['w'],u['f']; h=host(o); m=snmag(f); mh=min(x['mag'] for x in w['H']); b=min(m or 99,mh); A=round(b-dm(h['z']),1) if h and h['z'] and h['z']>.005 else None
        flag=[]
        if not h or h['R']>4: flag.append('no galaxy')
        if h and h['psf']<.7: flag.append('point at spot')
        if h and h['sep']<.6: flag.append('near core')
        if A and h['R']<=4: M.append(A)
        if flag or (A and (A<-20.6 or A>-14.5)): print(o[3:],flag,f['kind'],'ss',f['ss'],'sn',m,'master',mh,h and {k:h[k] for k in('sep','R','r','z','ze','q','psf')},'M',A)
    print(len(M),'on a galaxy with distance: median M',st.median(M),'quartiles',st.quantiles(M,n=4))
