# small FITS reader: images and plain binary tables, .gz or not
import gzip,re,numpy as np
def hdus(p):
    b=(gzip.open(p) if p.endswith('.gz') else open(p,'rb')).read(); i=0; out=[]
    while i+2880<=len(b):
        H={}
        while True:
            blk=b[i:i+2880].decode('latin1'); i+=2880; end=False
            for k in range(0,2880,80):
                c=blk[k:k+80]
                if c.startswith('END '): end=True; break
                if c[8:10]=='= ':
                    v=c[10:]; m=re.match(r"\s*'((?:[^']|'')*)'",v); v=m.group(1).strip() if m else v.split('/')[0].strip()
                    if not m:
                        try: v=int(v)
                        except:
                            try: v=float(v.replace('D','E'))
                            except: pass
                    H.setdefault(c[:8].strip(),v)
            if end: break
        n=H.get('NAXIS',0); ax=[H[f'NAXIS{k}'] for k in range(1,n+1)]; sz=abs(H['BITPIX'])//8*int(np.prod(ax)) if n else 0; sz=(sz+H.get('PCOUNT',0))*H.get('GCOUNT',1) if n else 0
        D=b[i:i+sz]; i+=-(-sz//2880)*2880; d=None
        if n and H.get('XTENSION')=='BINTABLE':
            t={'L':'S1','X':'u1','B':'u1','I':'>i2','J':'>i4','K':'>i8','E':'>f4','D':'>f8','A':'S'}; f=[]
            for k in range(1,H['TFIELDS']+1):
                r,c=re.match(r'(\d*)([A-Z])',H[f'TFORM{k}']).groups(); r=int(r or 1); nm=H.get(f'TTYPE{k}',f'c{k}')
                if c=='X': f.append((nm,'u1',((r+7)//8,)))
                elif c=='A': f.append((nm,f'S{r}'))
                elif c in 'PQ': f.append((nm,'>i4' if c=='P' else '>i8',(2*r,)))
                else: f.append((nm,t[c],(r,)) if r!=1 else (nm,t[c]))
            d=np.frombuffer(D,np.dtype(f),count=ax[1])
        elif n>=2: d=np.frombuffer(D,{8:'u1',16:'>i2',32:'>i4',-32:'>f4',-64:'>f8'}[H['BITPIX']]).reshape(ax[::-1]).astype(float)*H.get('BSCALE',1)+H.get('BZERO',0)
        out.append((H,d))
    return out
