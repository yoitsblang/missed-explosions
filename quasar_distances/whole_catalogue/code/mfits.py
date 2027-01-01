import numpy as np,re
def table(p,ext=1):
    b=open(p,'rb').read();o=0
    for n in range(ext+1):
        H={};s=o
        while True:
            c=b[o:o+80].decode('latin1');o+=80
            if c[:3]=='END':break
            if c[8:10]=='= ':
                v=c[10:].strip();H[c[:8].strip()]=v[1:].split("'")[0].strip() if v[:1]=="'" else v.split('/')[0].strip()
        o=s+((o-s+2879)//2880)*2880;nx=int(H.get('NAXIS',0));sz=abs(int(H['BITPIX']))//8*int(np.prod([int(H[f'NAXIS{i+1}']) for i in range(nx)])) if nx else 0
        if n==ext:break
        o+=(sz+int(H.get('PCOUNT',0))+2879)//2880*2880
    T={'E':'>f4','D':'>f8','J':'>i4','K':'>i8','I':'>i2','B':'u1','L':'i1','A':'S'};dt=[]
    for i in range(int(H['TFIELDS'])):
        r,t=re.match(r'(\d*)([A-Z])',H[f'TFORM{i+1}']).groups();r=int(r or 1);dt.append((H[f'TTYPE{i+1}'],f'S{r}') if t=='A' else (H[f'TTYPE{i+1}'],T[t]) if r==1 else (H[f'TTYPE{i+1}'],T[t],(r,)))
    dt=np.dtype(dt);assert dt.itemsize==int(H['NAXIS1']),(dt.itemsize,H['NAXIS1']);return np.frombuffer(b,dt,int(H['NAXIS2']),o)
