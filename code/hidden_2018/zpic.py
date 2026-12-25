# ZTF master picture (with the supernova in it) beside the median of later pictures, same field and chip -> zp/<oid>.npz.  zpic.py <seconds> <oid> ...
import sys,json,os,time,csv,io,numpy as np; sys.path.append('F:/Clusters/nova/sn'); from ztfpic import cut,op,B
from scipy.ndimage import map_coordinates
P='F:/Clusters/nova/holes/'; import clean
def one(o,w,n=7):
    f=P+f'zp/{o}.npz'
    if os.path.exists(f): return 'have'
    a,d=w['ra'],w['dec']; H=[h for h in w['H'] if h['field']] or [None]
    if not H[0]: return 'no field'
    h=min(H,key=lambda h:h['mag']); R=list(csv.DictReader(io.StringIO((op(f'{B}search/ztf/products/ref?POS={a},{d}&ct=csv') or b'').decode()))); r=next((r for r in R if r['rfid']==h['rf']),None) or next((r for r in R if int(r['field'])==h['field'] and r['filtercode']=={'1':'zg','2':'zr','3':'zi'}.get(h['rf'][-3:-2])),None)
    if not r: return 'no master listed'
    fl=r['filtercode']; F=int(r['field']); c=int(r['ccdid']); q=int(r['qid']); fs=f'{F:06d}'
    A=cut(f"ref/{fs[:3]}/field{fs}/{fl}/ccd{c:02d}/q{q}/ztf_{fs}_{fl}_c{c:02d}_q{q}_refimg.fits",a,d)
    s=op(f"{B}search/ztf/products/sci?POS={a},{d}&WHERE=field={F}+AND+ccdid={c}+AND+qid={q}+AND+filtercode='{fl}'+AND+seeing<2.6+AND+obsjd>2459000&ct=csv"); S=list(csv.DictReader(io.StringIO(s.decode()))) if s else []; S.sort(key=lambda z:-float(z['maglimit'])); I=[]
    for z in S[:n]:
        k=z['filefracday']; x=cut(f"sci/{k[:4]}/{k[4:8]}/{k[8:]}/ztf_{k}_{fs}_{fl}_c{c:02d}_o_q{q}_sciimg.fits",a,d)
        if x: I.append((x,z['obsdate'][:10]))
    if not A or len(I)<3: return f'too few {bool(A)} {len(I)} of {len(S)}'
    hd,m,x0,y0,M=A; g=np.arange(-20,21); U,V=np.meshgrid(g,g); zp=float(hd.get('MAGZP',25)); ref=(map_coordinates(m,[y0+V,x0+U],order=3,mode='nearest')-np.median(m))*10**(-.4*(zp-25)); L=[]
    for (y,dt) in I:
        h2,m2,x2,y2,M2=y; T=np.linalg.solve(M2,M); W=np.tensordot(T,np.array([U,V]),1); L.append((map_coordinates(m2,[y2+W[1],x2+W[0]],order=3,mode='nearest')-np.median(m2))*10**(-.4*(float(h2['MAGZP'])-25)))
    new=np.median(L,0); np.savez(f,ref=ref,new=new,cd=M,info=np.array([str(F),fl,r['startobsdate'][:10],r['endobsdate'][:10],min(i[1] for i in I),max(i[1] for i in I),str(len(I))])); return f"{F} {fl} {r['startobsdate'][:10]}..{r['endobsdate'][:10]} later {len(I)} centre {ref[18:23,18:23].mean():.1f} -> {new[18:23,18:23].mean():.1f}"
if __name__=='__main__':
    t0=time.time(); W=clean.table()
    for o in sys.argv[2:]:
        if time.time()-t0>float(sys.argv[1]): print('time up'); break
        try: print(o,one(o,W[o]),round(time.time()-t0),'s',flush=True)
        except Exception as e: print(o,repr(e)[:150],flush=True)
