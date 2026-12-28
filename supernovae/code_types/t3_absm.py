# check 6 (after the run, before publishing): true brightness from G, the supernova's own redshift and Milky Way dust (SFD via IRSA)
import json,math,urllib.request,re,concurrent.futures as cf,collections,os
B='F:/Clusters/nova/cls/big/'; T=[t for t in json.load(open(B+'t3table.json')) if not t['not_used_because']]; C=json.load(open(B+'dust.json')) if os.path.exists(B+'dust.json') else {}
def dm(z):
    n=400; d=sum(1/(.3*(1+(i+.5)*z/n)**3+.7)**.5 for i in range(n))*z/n*4283; return 5*math.log10(d*(1+z))+25
def ebv(t):
    if t['name'] in C: return
    for k in range(3):
        try:
            s=urllib.request.urlopen(urllib.request.Request(f"https://irsa.ipac.caltech.edu/cgi-bin/DUST/nph-dust?locstr={t['ra']}+{t['dec']}+equ+j2000",headers={'User-Agent':'research script'}),timeout=30).read().decode()
            C[t['name']]=float(re.search(r'<refPixelValueSandF>\s*([\d.]+)',s).group(1)); return
        except Exception as e: err=e
    print(t['name'],repr(err)[:80])
with cf.ThreadPoolExecutor(4) as p: list(p.map(ebv,T))
json.dump(C,open(B+'dust.json','w'))
o=[]
for t in T:
    z=t['galaxy_redshift_measured'] or t['redshift_from_supernova']; e=C.get(t['name']); M=t['G']-dm(z)-2.5*(e or 0); Ms=t['G']-dm(t['redshift_from_supernova'])-2.5*(e or 0)
    o.append((round(Ms,2),round(M,2),t['name'],t['type'],t['lead'],t['G'],t['redshift_from_supernova'],t['galaxy_redshift_measured'],e,t['type_named_elsewhere']))
json.dump(o,open(B+'absm.json','w')); o.sort()
for ty in('Ia','II','Ib/c'):
    m=sorted(x[0] for x in o if x[3]==ty); print(ty,len(m),[m[int(q*(len(m)-1))] for q in(0,.02,.1,.25,.5,.75,.9,.98,1)])
print('bright'); [print(x) for x in o if x[0]<-19.8]
print('faint'); [print(x) for x in o if x[0]>(-17 if x[3]=='Ia' else -15.0)]
