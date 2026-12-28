# SALT3 fits of all supernovae on Gaia light. BLIND: writes no direction, prints no direction. runfit.py <part> <parts> <mode: g|all>  -> fit_<mode>_<part>.jsonl
import sys,os,json,numpy as np
from prep import table,days,ZP,better
import fit
part,parts,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; HS=float(mode[1:] or 0); tag=mode; mode=mode[0]; E=json.load(open('ebv.json')); S=better(table()); PR=json.load(open('pri.json')); I=sorted(S); out=f'fit_{tag}_{part}.jsonl'; have={json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set(); o=open(out,'a')
for k,i in enumerate(I):
    if k%parts!=part or i in have: continue
    f=f'gep/{i}.npy'; s=S[i]; z=s['z']
    if not os.path.exists(f) or not .012<z<.12: continue
    L=np.load(f); P=days(L) if len(L) else []; pr=PR.get(i) if mode=='p' else None; ms='c' if mode=='p' else mode
    if pr and os.path.exists(f'ztf/{i}.json') and len(json.load(open(f'ztf/{i}.json')))>=5: pr=None
    d0=pr['t0']-12 if pr else s['date']
    if not P: continue
    B={}
    for b in('G','BP','RP'):                          # steady light at the place, if Gaia ever measured it without the supernova
        q=[p for p in P if p[1]==b and (p[0]<d0-100 or p[0]>d0+420)]
        if q:                                        # the steady light jumps with the direction in which Gaia sweeps over the galaxy: that jump counts as error of every visit
            f=[p[2] for p in q]; m=float(np.median(f)); sd=float(1.4826*np.median(np.abs(np.array(f)-m))) if len(f)>3 else .15*abs(m); sd=max(sd,.05*abs(m)); B[b]=(m,sd,float(1.25*sd/len(f)**.5))
    Q=[]
    for t,b,F,e,n in P:
        if mode=='g' and b!='G': continue
        if d0-25<t<d0+75: q=B.get(b,(0,0,0)); Q.append((t,b,F-q[0],float((e*e+q[1]**2+q[2]**2)**.5)))
    r=None; t0,st,xp,zz=d0+12,12.,(0.,1.),None
    if ms in('z','c') and os.path.exists(f'ztf/{i}.json'):              # date and speed from the ZTF alerts, if there are enough; brightness and colour stay Gaia's
        Z=[(m,'zg' if b==1 else 'zr',10**(-.4*(g-25))*fit.A2V['zg' if b==1 else 'zr'],max(.02,e)*.921*10**(-.4*(g-25))*fit.A2V['zg' if b==1 else 'zr']) for m,b,g,e in json.load(open(f'ztf/{i}.json')) if b in(1,2) and d0-30<m<d0+80]
        for it in range(3):
            if len(Z)<5: zz=None; break
            zz=fit.fitone(Z,z,E[i],d0+12,st0=15.,x1p=(0.,1.2),c0=.15)
            if not zz: break
            K=[q for q in Z if -15<(q[0]-zz['t0'])/(1+z)<40]
            if len(K)==len(Z): break
            Z=K
        if zz and zz['cov'][0][0]**.5<3: t0,st,xp=zz['t0'],float(np.hypot(zz['cov'][0][0]**.5,.7)),(zz['x1'],float(np.hypot(min(1.,zz['cov'][2][2]**.5),.35)))
        else: zz=None
    need=1 if ms=='c' and zz else 2; cm,c0=(zz['c'],float(np.hypot(zz['cov'][3][3]**.5,.04))) if ms=='c' and zz else (0.,.1)
    if pr and not zz: t0,st,xp,cm,c0,need=pr['t0'],pr['st'],(pr['x1'],pr['x1s']),pr['c'],pr['cs'],1
    if sum(1 for q in Q if q[1]=='G')<need: json.dump(dict(id=i,why='few nights',n=len(Q)),o); o.write('\n'); continue
    for it in range(3):                               # keep only points the model covers
        r=fit.fitone(Q,z,E[i],t0,st0=st,x1p=xp,host=HS,c0=c0,cm=cm)
        if not r: break
        K=[q for q in Q if -17<(q[0]-r['t0'])/(1+z)<48]
        if len(K)==len(Q) or sum(1 for q in K if q[1]=='G')<need: break
        Q=K
    if not r: json.dump(dict(id=i,why='no fit',n=len(Q)),o); o.write('\n'); continue
    ph=sorted((q[0]-r['t0'])/(1+z) for q in Q if q[1]=='G'); sn=max(q[2]/q[3] for q in Q if q[1]=='G')
    json.dump(dict(id=i,z=z,src=s['src'],ty=s['ty'],ebv=E[i],base='G' in B,bG=B.get('G',(0,0,0))[0],pk=max(q[2] for q in Q if q[1]=='G'),dt0=r['t0']-d0,ph=[round(x,1) for x in ph],sn=round(sn,1),mB=r['mB'],x1=r['x1'],c=r['c'],cov=r['cov'],chi=r['chi'],nd=len(Q),ztf=bool(zz) or bool(pr),dsrc='ztf' if zz else pr['src'] if pr else '',st=st,zc=(zz or {}).get('c'),zmB=(zz or {}).get('mB'),zchi=(zz or {}).get('chi'),znd=(zz or {}).get('n')),o); o.write('\n'); o.flush()
print('part',part,'done',flush=True)
