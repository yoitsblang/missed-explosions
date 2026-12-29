import urllib.request,urllib.parse,json,re,numpy as np
def get(src,out):
    u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':src,'-out.max':9999,'-out':out,'-out.add':'_RAJ2000,_DEJ2000'}); t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=120).read().decode('utf8','replace'); L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#']; H=L[0]; return [dict(zip(H,[x.strip() for x in r])) for r in L[3:] if len(r)==len(H)]
def deg(r):
    a,d=r['_RAJ2000'],r['_DEJ2000']
    if ' ' in a: p=[float(x) for x in a.split()]; q=[float(x) for x in d.replace('+','').replace('-','').split()]; p+= [0]*(3-len(p)); q+=[0]*(3-len(q)); return 15*(p[0]+p[1]/60+p[2]/3600),(-1 if d[0]=='-' else 1)*(q[0]+q[1]/60+q[2]/3600)
    return float(a),float(d)
K=[]
for src,out,nm,sz in(('VII/20/catalog','Sh2,Diam','Sh2-','Diam'),('VII/216/rcw','RCW,MajAxis,MinAxis','RCW ','MajAxis'),('VII/9/catalog','Seq,Diam1,Diam2,Name','LBN ','Diam1'),('VII/284/snrs','SNR,MajDiam','SNR ','MajDiam')):
    try: R=get(src,out)
    except Exception as e: print(src,repr(e)[:90]); continue
    n0=len(K)
    for r in R:
        try: a,d=deg(r); s=float(re.sub(r'[^\d.]','',r.get(sz,'') or '0') or 0); K.append((nm+r[out.split(',')[0]],a,d,s/2))
        except Exception: pass
    print(src,len(R),len(K)-n0,K[-1] if K else '')
json.dump(K,open('big/big.json','w'))
