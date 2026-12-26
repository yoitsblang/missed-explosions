# one verdict per object from all checks -> judged.json {oid:{why:'' or reason, ...}}
import json,os,math,csv,sys,lists
P='F:/Clusters/nova/unrep/'; J=lambda f:json.load(open(P+f)) if os.path.exists(P+f) else {}
D=math.pi/180
def gb(a,d): return math.degrees(math.asin(math.sin(d*D)*math.sin(27.12825*D)+math.cos(d*D)*math.cos(27.12825*D)*math.cos((a-192.85948)*D)))
def MU(z,H0=70.,Om=.3):   # distance modulus, flat universe
    n=200; I=sum(1/math.sqrt(Om*(1+z*(k+.5)/n)**3+1-Om) for k in range(n))*z/n; return 5*math.log10((1+z)*299792.458/H0*I)+25
def run():
    R=J('shape.json'); G=J('good.json'); C=J('cross.json'); H=J('host.json'); GA=J('gaia.json'); OT=J('otherlists.json'); EY=J('eye.json'); O={}
    for o in G:
        r=R[o]; h=[x for x in H.get(o,[]) if x['r'] and x['r']<23.5]; n=h[0] if h else None; b=gb(r['ra'],r['dec']); v=dict(ra=r['ra'],dec=r['dec'],b=round(b,1),garr=o in lists.G,pk=min(z['pk'] for z in r['b'].values()),t0=r['t0'],n=r['n']); w=''
        x=C.get(o,[]); g=GA.get(o,[])
        gal=[q for q in h if q['ty']!='PSF' and q['s']<=max(2.5,3.0*(q['R'] or .5)+1.5)]; gal.sort(key=lambda q:q['s']/max(q['R'] or .3,.3)); v['host']=gal[0] if gal else None; v['near']=n
        if any(q[0]=='aavsovsx' and q[1]<2 for q in x): w='variable star (VSX)'
        elif any(q[0]=='milliquas' and q[1]<1.5 for q in x): w='active galaxy core (Milliquas)'
        elif gal and gal[0]['s']<.7 and gal[0]['w'] and gal[0]['w'][0]>=.7 and gal[0]['w'][1]<.15: w='infrared colour of an active core'
        elif n and n['ty']=='PSF' and n['s']<.6 and n['r']<21.5: w='point source at the place'
        elif any(q[1]<.5 and q[4]>=30 for q in g) and not (gal and gal[0]['s']<1.5) and not h: w='Gaia sees a permanent source there (no galaxy data)'
        z=r['b']; v['gr']=None
        if 'g' in z and 'r' in z: v['gr']=round(z['g']['pk']-z['r']['pk'],2)
        if gal:
            q=gal[0]; d=q['sz'] if q['sz'] and q['sz']>0.002 else q['pz'] if q['pz'] and q['pz']>0 else None
            if d: mu=MU(d); v['z']=d; v['zk']='measured' if q['sz'] and q['sz']>0.002 else 'estimated'; v['M']=round(v['pk']-mu,1)
        v['gaia']=[q for q in g if q[1]<.4 and q[3]<170 and q[4]<25]; 
        if OT.get(o): v['other']=OT[o]
        if EY.get(o,'ok')!='ok': w=w or EY[o]
        v['why']=w; O[o]=v
    json.dump(O,open(P+'judged.json','w')); return O
if __name__=='__main__':
    import collections
    O=run(); print(len(O),collections.Counter(v['why'] for v in O.values())); I=[v for v in O.values() if not v['why']]; print('left',len(I),'new vs Garretson',sum(not v['garr'] for v in I),'with galaxy',sum(bool(v['host']) for v in I),'no Legacy data',sum(v['near'] is None for v in I),'Gaia short-lived',sum(bool(v['gaia']) for v in I)); M=[v['M'] for v in I if v.get('M')]; M.sort(); print('M',[M[int(len(M)*q)] for q in(.05,.25,.5,.75,.95)] if M else '')
