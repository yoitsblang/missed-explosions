# LEFT OR RIGHT, Webb: the coin comes off, once. Written and tested with a made-up seed before the real one is read.
# w_final.py fake | w_final.py real      eye answer L = arms open anticlockwise going outward = turns clockwise if the arms trail (+1)
import sys,json,re,hashlib,glob,numpy as np
from astropy.io import fits
seed={'fake':'made-up-%s'%(sys.argv[2] if len(sys.argv)>2 else ''),'real':None}[sys.argv[1]]
if seed is None: seed=open('secret_seed2.txt').read().strip()
flip=lambda s: -1 if hashlib.sha256((seed+s).encode()).digest()[0]&1 else 1
read=lambda f:{int(a):{'L':1,'R':-1}[b] for l in open(f) for a,b in re.findall(r'(\d+)([LR])',l.split(':',1)[1])}
Z={}
for f in glob.glob('jw/z/*/*zout.fits'):
    k=f.replace('\\','/').split('/')[2]; d=fits.open(f)[1].data
    for i,zp,zs in zip(d['id'],d['z_phot'],d['z_spec']): Z[f'{k}_{i}']=float(zs if zs>0 else zp)
M=json.load(open('w_map.json')); A=read('eyew_answers.txt'); P={r['name']:r for r in __import__('csv').DictReader(open('jw/gds-grizli-v7.2.csv'))}
G=[dict(n=m['name'],f=m['name'].rsplit('_',1)[0],s=A[i]*flip(m['name']),h=np.sign(float(m['H']))*flip(m['name']),z=Z.get(m['name'],-1),used=m['used']) for i,m in enumerate(M) if i in A]
n0=[(i,m) for i,m in enumerate(M) if i in A and not m['used']]; w=sum(A[i]*float(m['H'])<0 for i,m in n0); e=w/len(n0); se=(e*(1-e)/len(n0))**.5
print(f'readable {len(G)}, eye error e {e:.4f} +- {se:.4f}')
def out(t,s,lim):
    n=len(s); k=sum(x>0 for x in s); q=k/n; z=(q-.5)/(.5/n**.5); p=(q-e)/(1-2*e); sp=((q*(1-q)/n)/(1-2*e)**2+((2*p-1)*se/(1-2*e))**2)**.5; d=(.601-p)/(sp**2+.030**2)**.5
    print(f'{t:44s} clockwise {k:4d} anticlockwise {n-k:4d} share {100*q:5.1f} +- {100*(q*(1-q)/n)**.5:3.1f} %  from 50: {z:+.1f} errors (limit {lim}) {"PREFERENCE" if abs(z)>=lim else "no preference"} | true share {100*p:5.1f} +- {100*sp:3.1f}, below his 60.1 by {d:+.1f} errors'); return p,sp
print('--- P1, his own galaxies'); L=open('eyeh_names.txt').read().split('\n'); B=read('eyeh_answers.txt'); T={'sorted (Tables 1, 2)':[0]*4,'unclear (Tables 3, 4)':[0]*4}; H1=[]; extra=[]
for i,n in enumerate(L):
    n=n[:-4]; k=int(n.split('_')[1])
    if i not in B: continue
    his=-1 if k<=105 or 264<=k<=292 else 1; me=B[i]*flip(n); t=T['sorted (Tables 1, 2)' if k<264 else 'unclear (Tables 3, 4)']; t[(0 if his>0 else 2)+(me!=his)]+=1; H1.append((k,his,me))
    r=P[n]
    if float(r['m2'])<23 and float(r['r50'])>.30 and float(r['sn'])>12 and abs(float(r['H']))>.4: extra.append(me)
for t,c in T.items(): print(f'{t}: he says clockwise: I agree {c[0]}, disagree {c[1]}; he says anticlockwise: I agree {c[2]}, disagree {c[3]}')
print('disagreements (his number, his, mine):',[h for h in H1 if h[1]!=h[2]])
for t,a in(('his 263',[h for h in H1 if h[0]<264]),): out('P1 readable of '+t+', MY direction',[h[2] for h in a],3); out('P1 the same galaxies, HIS direction',[h[1] for h in a],3)
on=[int(n[4:-4]) for n in L if int(n[4:-4])<264]; print('all of his 263 on this mosaic, his direction: clockwise',sum(k>105 for k in on),'anticlockwise',sum(k<=105 for k in on))
print('--- P2, his field, own selection'); g=[x['s'] for x in G if x['f'].startswith('gds')]; out('P2a without his list',g,3); out('P2b with those of his list that fit',g+extra,3)
print('--- P3, the other fields')
F=sorted({x['f'] for x in G if not x['f'].startswith('gds')})
for f in F: out(f[:42],[x['s'] for x in G if x['f']==f],3.5)
out('P3 seven other fields together',[x['s'] for x in G if not x['f'].startswith('gds')],3.5); a=out('P3 ALL fields with his',[x['s'] for x in G]+extra,3.5); out('program instead of eye, same galaxies',[x['h'] for x in G],3.5); out('only those not seen in the first check',[x['s'] for x in G if not x['used']],3.5)
north=lambda f:not(f.startswith('gds') or 'uds' in f)
out('P3b his two-pole idea: north sign turned round',[-x['s'] if north(x['f']) else x['s'] for x in G]+extra,3.5); out('P3b the same without his field',[-x['s'] if north(x['f']) else x['s'] for x in G if not x['f'].startswith('gds')],3.5)
print('--- P4, near against far'); z=np.array([x['z'] for x in G]); s=np.array([x['s'] for x in G]); k=z>0; m=np.median(z[k]); print('with distance',k.sum(),'middle z',round(m,3)); p1=out(f'near, z below {m:.2f}',s[k&(z<=m)],3.5); p2=out(f'far, z above {m:.2f}',s[k&(z>m)],3.5); print(f'far minus near {100*(p2[0]-p1[0]):+.1f} +- {100*(p1[1]**2+p2[1]**2)**.5:.1f} points'); out('z above 1.5',s[z>1.5],3.5)
