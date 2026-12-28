# Euclid Q1: score every S1/S2 galaxy from the coin-flipped picture. run1.py <part> <parts> ; output r1_<part>.csv  (no direction on the sky is known here: the coin stays in secret_seed.txt)
import sys,os,io,re,hashlib,tarfile,time,numpy as np,pickle
from PIL import Image
from hand import score
P,K=int(sys.argv[1]),int(sys.argv[2]); seed=open('secret_seed.txt').read().strip()
coin=lambda s:hashlib.sha256((seed+s).encode()).digest()[0]&1
W=pickle.load(open('want.pkl','rb'))   # name -> (s1,s2,eye)
t=tarfile.open('q1/vis.tar','r:'); o=open(f'r1_{P}.csv','w'); o.write('name,H,Hm,st,ba,a,w,h\n'); n=0; T0=time.time()
try:
    for m in t:
        t.members=[]
        if not m.isfile(): continue
        b=os.path.basename(m.name)
        if b not in W or int(hashlib.md5(b.encode()).hexdigest()[:6],16)%K!=P: continue
        im=np.array(Image.open(io.BytesIO(t.extractfile(m).read())).convert('L'))
        if coin(b): im=im[:,::-1]
        s1,s2,e=W[b]; H,st,ba,a=score(im); Hm=score(im[:,::-1])[0] if s1 else np.nan
        o.write(f'{b},{H:.5f},{Hm:.5f},{st:.4f},{ba:.3f},{a:.2f},{im.shape[1]},{im.shape[0]}\n'); n+=1
        if e: Image.fromarray(im).save(f'eye/{b[:-4]}.png')
        if n%5000==0: print(P,n,round(time.time()-T0),'s',flush=True)
except Exception as ex: print(P,'stopped',repr(ex)[:200])
o.close(); print(P,'done',n,round(time.time()-T0),'s',flush=True)
