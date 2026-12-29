# version 2 = version 1 + correction for the dust of our own Milky Way (Schlegel/Schlafly map from IRSA). Everything else unchanged. v2.py k0 kn
import sys,json,re,os,glob,urllib.request,urllib.parse,time; from two_light import *; import two_light as W
k0,kn=int(sys.argv[1]),int(sys.argv[2]); LX=np.log([.70,.7545,.868,.963,1.25,1.65,2.15,3.4,4.6,5.1]); LA=np.log([1.9,1.682,1.322,1.087,.709,.449,.302,.18,.16,.155]); old=W.load
J=[]     # name in spx, name, ra, dec, zs, true zl or None, first value
D=json.load(open('tpl/t6.json'))
for p in 'AB':
    v={json.loads(l)['id']:json.loads(l) for f in glob.glob(f'spx/t6{p}_?.jsonl') for l in open(f) if 'err' not in l}
    for i,q in enumerate(D[p]):
        r=v.get('t6%s%02d'%(p,i)); 
        if r and r['gain']>=600: J.append((r['id'],q[0],q[1],q[2],q[3],q[4] if p=='A' else None,r['zl'],r['gain']))
nz=json.load(open('tpl/nozl.json'))
for r in json.load(open('spx/zl_new.json')):
    if r['gain']>=600: v=nz[r['name']]; J.append(('n_'+r['name'].replace('+','p').replace('-','m'),r['name'],v[0],v[1],1.90 if r['name']=='J0339-6121' else v[2],None,r['zl'],r['gain']))
for l in open('tpl/f1.txt'):
    if l.strip(): q=l.split(); J.append((q[0],q[0],float(q[1]),float(q[2]),float(q[3]),float(q[4]),None,None))
J.append(('o_c0906_m436','J0602-4335',90.5671,-43.5945,2.92,None,.23,1978)); J.append(('J1827','J1827+7126',276.83785,71.43412,1.357,None,.22,3071))
for n,name,ra,dec,zs,zt,z1,g1 in J[k0::kn]:
    fn=f'gral/e_{n}.txt'
    if not os.path.exists(fn):
        for k in range(4):
            try: s=urllib.request.urlopen('https://irsa.ipac.caltech.edu/cgi-bin/DUST/nph-dust?'+urllib.parse.urlencode(dict(locstr=f'{ra} {dec} equ j2000')),timeout=60).read().decode(); open(fn,'w').write(re.search(r'<meanValueSFD>\s*([\d.]+)',s)[1]); break
            except Exception as ex: time.sleep(4)
    E=float(open(fn).read())
    def ld(m): x,f,e,r,b=old(m); c=10**(.4*E*np.exp(np.interp(np.log(x),LX,LA))); return x,f*c,e*c,r,b
    W.load=ld
    try: b0,DD=W.run(n,zs,gal=False); bb,_=W.run(n,zs,ZL=np.arange(.02,min(zs-.02,1.4),.03)); t=min(bb,key=lambda t:t[0]); b2,_=W.run(n,zs,ZL=np.arange(max(.01,t[1]-.06),min(zs,t[1]+.061),.01)); bb=bb+b2
    except Exception as ex: print(json.dumps(dict(name=name,err=repr(ex)[:80])),flush=True); continue
    t=min(bb,key=lambda t:t[0]); x=DD[0]; sc=max(1,t[0]/(len(x)-15)); M={}
    for u in bb: M[round(u[1],2)]=min(M.get(round(u[1],2),1e9),u[0])
    al=[z for z in M if M[z]<t[0]+4*sc]; h=(x>1.6)&(x<2); g=t[3][0]*np.median(obs(G[t[2]],x,DD[3],t[1])[h]); q=sum(v*np.median(y[h]) for v,y in zip(t[3][1:11],DD[4]))
    print(json.dumps(dict(id=n,name=name,ra=ra,dec=dec,zs=zs,zt=zt,z1=z1,g1=g1,E=E,zl=round(t[1],3),lo=min(al),hi=max(al),tpl=t[2],gain=round((b0[0][0]-t[0])/sc),galH=round(float(g),1),qsoH=round(float(q),1),n=len(x),chi=round(t[0]/len(x),2))),flush=True)
