# LEFT OR RIGHT, Euclid: the coin comes off, once. Written and tested with a made-up seed before the real one is read.
# e_final.py control|fake|real <|H| limit> <e> <err e> <f> <err f> <strength limit S2>     H>0 = turns clockwise if the arms trail
import csv,sys,glob,hashlib,json,numpy as np
mode=sys.argv[1]; lim,e,se,f,sf,stl=map(float,sys.argv[2:8]); seed='made-up-7' if mode=='fake' else open('secret_seed.txt').read().strip() if mode=='real' else None
R={}
for g in glob.glob('r1_*.csv'):
    for r in csv.DictReader(open(g)): R[r['name']]=(float(r['H']),float(r['Hm']),float(r['st']))
S={r['name']:r for r in csv.DictReader(open('sample.csv'))}
bad=sum(abs(v[0]+v[1])>.02 for v in R.values() if v[1]==v[1]); N=[n for n in R if n in S and not(R[n][1]==R[n][1] and abs(R[n][0]+R[n][1])>.02)]
H=np.array([R[n][0] for n in N]); st=np.array([R[n][2] for n in N]); F=np.array([S[n]['field'] for n in N]); m=np.array([float(S[n]['mag_segmentation']) for n in N]); s1=np.array([S[n]['s1']=='True' for n in N]); s2=np.array([S[n]['s2']=='True' for n in N])
c=np.ones(len(N)) if mode=='control' else np.array([-1 if hashlib.sha256((seed+n).encode()).digest()[0]&1 else 1 for n in N]); s=np.sign(H)*c
print(mode,'measured',len(R),'of',len(S),'| dropped, mirror check above 0.02:',bad,'| limits |H|',lim,'e',e,'+-',se,'f',f,'+-',sf)
def out(t,x,lz,w=f,sw=sf):
    n=len(x)
    if n<20: return
    k=int((x>0).sum()); q=k/n; z=(q-.5)/(.5/n**.5); a=w*(1-2*e); p=.5+(q-.5)/a; sa=((sw*(1-2*e))**2+(2*w*se)**2)**.5; sp=(.25/n/a**2+((q-.5)*sa/a**2)**2)**.5; d=(.601-p)/(sp**2+.030**2)**.5; d2=(p-.399)/(sp**2+.030**2)**.5
    print(f'{t:36s} clockwise {k:6d} anticlockwise {n-k:6d} share {100*q:6.2f} +- {50/n**.5:4.2f} from 50: {z:+.2f} errors (limit {lz}) {"PREFERENCE" if abs(z)>=lz else "no preference"} | readable galaxies: true share {100*p:.2f} +- {100*sp:.2f}; below 60.1 by {d:+.1f}, above 39.9 by {d2:+.1f} errors')
for sm,g in(('S1',s1),('S2',s2&(st>stl))):
    k=g&(abs(H)>lim); L=3 if sm=='S1' else 3.5
    print(f'--- {sm}: {k.sum()} galaxies above the limit'+('' if sm=='S1' else f' ({100*(s1&k).sum()/k.sum():.0f} % of them also in S1; the correction for readable galaxies is that of S1 and only a guide here)'))
    for x in('Fornax','South','North'): out(f'{sm} {x}',s[k&(F==x)],L if x=='Fornax' else 3.5)
    out(f'{sm} all fields',s[k],3.5); out(f'{sm} two poles: north turned round',np.where(F=='North',-s,s)[k],3.5)
    qs=[0,*np.quantile(m[k],[.25,.5,.75]),99]
    for j in range(4): out(f'{sm} brightness group {j+1}, {qs[j]:.1f}-{qs[j+1]:.1f}',s[k&(m>=qs[j])&(m<qs[j+1])],3.5)
    for l in(.5,.6,.7):
        if l>lim: out(f'{sm} all, stricter |H| > {l}',s[g&(abs(H)>l)],3.5)
