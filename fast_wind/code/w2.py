# stage A: residuals of every loaded group -> q/<start>.npz ; w2.py A [part of 2]
from w1 import *; import time
def groupA(f):
    o='q/'+os.path.basename(f)
    if os.path.exists(o): return
    z=np.load(f); a={k:z[k] for k in z.files}; Q=[];E=[];U=[];I=[];B=[]
    for k,i in enumerate(a['I']):
        r=ratio(a['sf'][k],a['sv'][k],a['df'][k],a['dv'][k]); g=flat(*r[:3],DD['Z'][i])
        if g is None: continue
        q,e,use,m,lam=g; Q.append(q);E.append(np.where(use,e,9e9));U.append(use);I.append(i); B.append(r[3])
    np.savez(o,I=np.array(I),q=np.array(Q,'f4'),e=np.array(E,'f4'),u=np.array(U),b=np.array(B,'f4')); print(o,len(I),flush=True)
if __name__=='__main__':
    os.makedirs('q',exist_ok=True); p=int(sys.argv[1]); t0=time.time()
    while time.time()-t0<6600:
        fs=sorted(glob.glob('sp/*.npz')); 
        for j,f in enumerate(fs):
            if (j%2)==p and time.time()-os.path.getmtime(f)>5: groupA(f)
        if 'done' in open('get.log').read() : break
        time.sleep(20)
    print('end')
