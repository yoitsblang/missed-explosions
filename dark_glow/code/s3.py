import urllib.request,time,socket
B='https://nasa-irsa-spherex.s3.us-east-1.amazonaws.com/'
def rng(k,x,y,t=100,n=5):
    for i in range(n):
        try: 
            b=urllib.request.urlopen(urllib.request.Request(B+k,headers={'Range':f'bytes={x}-{y}'}),timeout=t).read()
            if len(b)==y-x+1: return b
        except Exception as e: err=e
        time.sleep(1+2*i)
    raise err
def hdr(k,o):
    H={}; C=[]
    while 1:
        b=rng(k,o,o+2879).decode('latin1'); o+=2880
        for i in range(0,2880,80):
            c=b[i:i+80]; C.append(c.rstrip())
            if c[8:10]=='= ': v=c[10:]; v=v.split("'")[1].strip() if v.strip().startswith("'") else v.split('/')[0].strip(); H[c[:8].strip()]=v
            if c.startswith('END'): return H,C,o
def exts(k,show=0):
    o=0; E=[]
    while 1:
        try: H,C,d=hdr(k,o)
        except Exception as e: break
        n=int(H.get('NAXIS',0)); s=abs(int(H['BITPIX']))//8 if n else 0
        for i in range(n): s*=int(H[f'NAXIS{i+1}'])
        s+=int(H.get('PCOUNT',0) or 0); E.append((H.get('EXTNAME'),d,s,H,C)); o=d+-(-s//2880)*2880
        if show: print('\n'.join(x for x in C if x)); print('----',d,s)
    return E
