# the 300 pictures for the blind eye, taken straight from the package (same secret coin as run1.py; nothing about the coin is printed)
import tarfile,io,os,hashlib,time,numpy as np
from PIL import Image
seed=open('secret_seed.txt').read().strip(); coin=lambda s:hashlib.sha256((seed+s).encode()).digest()[0]&1
L=set(open('eye_names.txt').read().split('\n')); T0=time.time(); n=k=0; t=tarfile.open('q1/vis.tar','r:')
while len(L)-n and time.time()-T0<540:
    m=t.next()
    if m is None: break
    t.members=[]; k+=1
    b=os.path.basename(m.name)
    if b not in L: continue
    im=np.array(Image.open(io.BytesIO(t.extractfile(m).read())).convert('L')); im=im[:,::-1] if coin(b) else im
    p=f'eye/{b[:-4]}.png'
    if os.path.exists(p): assert (np.array(Image.open(p))==im).all()
    else: Image.fromarray(im).save(p)
    n+=1
print('pictures',n,'of',len(L),'entries read',k,round(time.time()-T0),'s')
