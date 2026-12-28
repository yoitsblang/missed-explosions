# date, speed, colour of undated supernovae from public light curves of other telescopes. oscfit.py <part> <parts>
import json,os,sys,re,glob,numpy as np,sncosmo
import fit
from prep import table,better
NB={'uB':'bessellb','uV':'bessellv','uR':'bessellr','uI':'besselli','pg':'ps1::g','pr':'ps1::r','pi':'ps1::i','sg':'sdssg','sr':'sdssr','si':'sdssi','ao':'atlaso','ac':'atlasc'}; F={}
for k,v in NB.items():
    fit.BN[k]=v; b=sncosmo.get_bandpass(v); fit.B[k]=b; F[k]=1. if k[0]=='u' else fit.AB.zpbandflux(b)/fit.VE.zpbandflux(b)
def key(p):
    b=p.get('band'); ins=(p.get('instrument') or '')+(p.get('telescope') or ''); 
    if 'Catalina' in ins or 'UVOT' in ins and b not in('B','V') or 'gaia' in json.dumps(p).lower(): return None
    if b in('B','V','R','I'): return 'u'+b
    if b in('g','r','i'): return ('p' if 'GPC' in ins or 'Pan-STARRS' in ins else 's')+b
    return {'orange':'ao','cyan':'ac'}.get(b)
if __name__=='__main__':
    part,parts=int(sys.argv[1]),int(sys.argv[2]); S=better(table()); E=json.load(open('ebv.json')); O={}
    for n,f in enumerate(sorted(f for f in glob.glob('osc/*.json') if re.fullmatch(r'\d{12,}\.json',os.path.basename(f)))):
        if n%parts!=part: continue
        i=os.path.basename(f)[:-5]; s=S[i]; z=s['z']; Q={}
        for p in json.load(open(f))['ph']:
            k=key(p)
            try: t,m,e=float(p['time']),float(p['magnitude']),float(p.get('e_magnitude') or .1)
            except (ValueError,TypeError): continue
            if k and p.get('u_time','MJD')=='MJD' and 10<m<22.5: Q.setdefault((int(t),k),[]).append((t,m,max(.03,e)))
        P=[(np.mean([x[0] for x in q]),k,10**(-.4*(np.mean([x[1] for x in q])-25))*F[k]) for (d,k),q in Q.items()]; er=[np.hypot(min(x[2] for x in q),.06) for q in Q.values()]; P=[(t,k,f1,f1*.921*e) for (t,k,f1),e in zip(P,er)]
        if len(P)<5: continue
        g=P[int(np.argmax([p[2] for p in P]))][0]; r=None
        P=[p for p in P if -40<p[0]-g<90]
        for it in range(3):
            if len(P)<5: r=None; break
            r=fit.fitone(P,z,E[i],g,st0=12.,x1p=(0.,1.2),c0=.15)
            if not r: break
            K=[q for q in P if -16<(q[0]-r['t0'])/(1+z)<42]
            if len(K)==len(P): break
            P=K
        if r: O[i]=dict(t0=r['t0'],t0e=r['cov'][0][0]**.5,x1=r['x1'],x1e=r['cov'][2][2]**.5,c=r['c'],ce=r['cov'][3][3]**.5,mB=r['mB'],chi=r['chi']/len(P),n=len(P),bands=''.join(sorted({p[1] for p in P})))
    json.dump(O,open(f'oscfit_{part}.json','w')); print(part,len(O),flush=True)
