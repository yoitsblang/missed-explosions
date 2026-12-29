import urllib.request,re,sys
U='https://desidata.s3.amazonaws.com/dr1/spectro/redux/iron/zcatalog/v1/'
def rng(f,a,b,t=120): return urllib.request.urlopen(urllib.request.Request(U+f,headers={'Range':f'bytes={a}-{b-1}','User-Agent':'research script'}),timeout=t).read()
def header(f):
    b=rng(f,0,2880*40); cards=[b[i:i+80].decode('ascii','replace') for i in range(0,len(b),80)]
    # primary ends at first END
    e=[i for i,c in enumerate(cards) if c.startswith('END ')]
    p=(e[0]//36+1)*36; H=cards[p:e[1]] if len(e)>1 else cards[p:]
    d={}
    for c in H:
        m=re.match(r'(\w+)\s*=\s*(\'[^\']*\'|[^/]*)',c)
        if m: d[m[1]]=m[2].strip().strip("'").strip()
    start=(e[1]//36+1)*36*80
    import numpy as np
    T={'K':'>i8','J':'>i4','I':'>i2','E':'>f4','D':'>f8','B':'u1','L':'S1'}; dt=[]
    for i in range(1,int(d['TFIELDS'])+1):
        n,k=re.match(r'(\d*)([A-Z])',d[f'TFORM{i}']).groups(); n=int(n or 1); nm=d[f'TTYPE{i}']
        dt.append((nm,f'S{n}') if k=='A' else (nm,T[k]) if n==1 else (nm,T[k],(n,)))
    dt=np.dtype(dt); assert dt.itemsize==int(d['NAXIS1']),(dt.itemsize,d['NAXIS1'])
    return start,int(d['NAXIS2']),dt
if __name__=='__main__':
    s,n,dt=header(sys.argv[1]); print(s,n,dt.itemsize); print(dt.names)
