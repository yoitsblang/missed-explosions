# minimal reader for one fpacked (Rice) image HDU: rows y0..y1 of the picture as float.  fz.hdus(path) , fz.rows(path, ext, y0, y1) -> (array, header)
import numpy as np, struct
def cards(b,o):
    h={}
    while True:
        blk=b[o:o+2880]; o+=2880
        for i in range(0,2880,80):
            c=blk[i:i+80].decode('ascii','replace'); k=c[:8].strip()
            if k=='END': return h,o
            if c[8:10]=='= ':
                v=c[10:]
                if v.lstrip().startswith("'"): v=v.lstrip()[1:]; v=v[:v.index("'")].strip()
                else:
                    v=v.split('/')[0].strip()
                    v=True if v=='T' else False if v=='F' else v
                    try: v=int(v)
                    except (ValueError,TypeError):
                        try: v=float(v)
                        except (ValueError,TypeError): pass
                h.setdefault(k,v)
def hdus(p):
    b=open(p,'rb').read(); o=0; L=[]
    while o<len(b):
        h,d=cards(b,o); n=abs(h.get('BITPIX',8))//8
        for i in range(1,h.get('NAXIS',0)+1): n*=h[f'NAXIS{i}']
        if h.get('NAXIS',0)==0: n=0
        n+=h.get('PCOUNT',0); L.append((h,d)); o=d+-(-n//2880)*2880
    return b,L
def rice(buf,nx,nb=32,bp=4):
    fsb,fsm,w={4:(5,25,32),2:(4,14,16),1:(3,6,8)}[bp]; out=np.empty(nx,np.int64); last=int.from_bytes(buf[:bp],'big',signed=True); B=int.from_bytes(buf[bp:],'big'); tot=(len(buf)-bp)*8; pos=0
    bits=np.unpackbits(np.frombuffer(buf[bp:],np.uint8)); s=''.join(map(str,bits.tolist())); i=0
    while i<nx:
        m=min(nb,nx-i); fs=int(s[pos:pos+fsb],2)-1; pos+=fsb
        if fs<0: out[i:i+m]=last; i+=m; continue
        for k in range(m):
            if fs==fsm: d=int(s[pos:pos+w],2); pos+=w
            else:
                j=s.index('1',pos); d=(j-pos)<<fs; pos=j+1
                if fs: d|=int(s[pos:pos+fs],2); pos+=fs
            d=~(d>>1) if d&1 else d>>1; last+=d
            if last>2**31-1: last-=2**32
            elif last<-2**31: last+=2**32
            out[i+k]=last
        i+=m
    return out
F={'L':1,'B':1,'I':2,'J':4,'K':8,'E':4,'D':8,'P':8,'Q':16}
def rows(p,ext,y0,y1):
    b,L=hdus(p); h,d=L[ext]; nx,ny=h['ZNAXIS1'],h['ZNAXIS2']; assert h.get('ZTILE1',nx)==nx and h.get('ZTILE2',1)==1,('tiles',h.get('ZTILE1'),h.get('ZTILE2'))
    import re; off={}; o=0
    for i in range(1,h['TFIELDS']+1):
        t=h[f'TFORM{i}']; m=re.match(r'(\d*)([A-Z])',t); off[h.get(f'TTYPE{i}')]=(o,t); o+=(int(m[1]) if m[1] else 1)*F[m[2]]
    heap=d+h.get('THEAP',h['NAXIS1']*h['NAXIS2']); A=np.full((y1-y0,nx),np.nan); bp=int(h.get('ZVAL2',4)) if h.get('ZNAME2')=='BYTEPIX' else 4; nb=int(h.get('ZVAL1',32))
    for y in range(max(0,y0),min(ny,y1)):
        r=d+y*h['NAXIS1']; c,t=off['COMPRESSED_DATA']; q=t[1] if t[0]=='1' else t[0]; n,a=struct.unpack('>qq' if q=='Q' else '>ii',b[r+c:r+c+(16 if q=='Q' else 8)])
        g=lambda k,z:struct.unpack('>d',b[r+off[k][0]:r+off[k][0]+8])[0] if k in off else h.get(k,z)
        if n==0: continue
        v=rice(b[heap+a:heap+a+n],nx,nb,bp).astype(float); bl=h.get('ZBLANK',-2147483648); v[v<=-2147483640]=np.nan; A[y-y0]=v*g('ZSCALE',1)+g('ZZERO',0)
    return A,h
