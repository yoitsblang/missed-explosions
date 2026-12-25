# ZTF reference picture (taken while the star was exploding) beside the mean of later pictures of the same spot -> ztf/<name>.npz
import json,csv,urllib.request,time,io,math,sys,os
import numpy as np
P='F:/Clusters/nova/sn/'; os.makedirs(P+'ztf',exist_ok=True); B='https://irsa.ipac.caltech.edu/ibe/'
def op(u,t=60):
    for k in range(3):
        try: r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=t).read(); time.sleep(.7); return r
        except Exception as e: er=e; time.sleep(4)
    print('  fail',repr(er)[:80],u[-90:],flush=True)
def fits(b):
    h={}; p=0
    while 1:
        c=b[p:p+80].decode('latin1'); p+=80
        if c[:3]=='END': break
        if c[8]=='=': h[c[:8].strip()]=c[10:].split('/')[0].strip().strip("'").strip()
    p=-(-p//2880)*2880; n1,n2=int(h['NAXIS1']),int(h['NAXIS2']); bp=int(h['BITPIX']); t={-32:'>f4',-64:'>f8',16:'>i2',32:'>i4'}[bp]
    return h,np.frombuffer(b,t,n1*n2,p).reshape(n2,n1).astype(float)*float(h.get('BSCALE',1))+float(h.get('BZERO',0))
def cut(path,a,d): # 40" cutout, north up not needed: the pixel of the spot is worked out from the header
    b=op(f'{B}data/ztf/products/{path}?center={a},{d}&size=60arcsec&gzip=false')
    if not b or b[:6]!=b'SIMPLE': return None
    h,m=fits(b); D=math.pi/180; r0,d0=float(h['CRVAL1']),float(h['CRVAL2']); ra,de=a*D,d*D; r0*=D; d0*=D; q=math.sin(d0)*math.sin(de)+math.cos(d0)*math.cos(de)*math.cos(ra-r0); x=math.cos(de)*math.sin(ra-r0)/q/D; y=(math.cos(d0)*math.sin(de)-math.sin(d0)*math.cos(de)*math.cos(ra-r0))/q/D
    M=np.array([[float(h['CD1_1']),float(h['CD1_2'])],[float(h['CD2_1']),float(h['CD2_2'])]]); v=np.linalg.solve(M,[x,y]); return h,m,v[0]+float(h['CRPIX1'])-1,v[1]+float(h['CRPIX2'])-1,M
if __name__=='__main__':
    G=json.load(open(P+'ghost.json')); pos=json.load(open(P+'ztf/pos.json')); t0=time.time()
    for n in sys.argv[2:]:
        f=P+f'ztf/{n}.npz'
        if os.path.exists(f) or time.time()-t0>float(sys.argv[1]): continue
        a,d,f0=pos[n][:3]; R=list(csv.DictReader(io.StringIO(op(f'{B}search/ztf/products/ref?POS={a},{d}&ct=csv').decode()))); r=next((r for r in R if r['rfid']==f0),None)
        if not r: print(n,'no reference',f0,[z['rfid'] for z in R]); continue
        fl=r['filtercode']
        F=int(r['field']); c=int(r['ccdid']); q=int(r['qid']); fs=f'{F:06d}'
        rp=f"ref/{fs[:3]}/field{fs}/{fl}/ccd{c:02d}/q{q}/ztf_{fs}_{fl}_c{c:02d}_q{q}_refimg.fits"; A=cut(rp,a,d)
        s=op(f"{B}search/ztf/products/sci?POS={a},{d}&WHERE=field={F}+AND+ccdid={c}+AND+qid={q}+AND+filtercode='{fl}'+AND+seeing<2.7+AND+obsjd>2459400&ct=csv"); S=list(csv.DictReader(io.StringIO(s.decode()))) if s else []; S.sort(key=lambda z:-float(z['maglimit'])); I=[]
        for z in S[:9]:
            k=z['filefracday']; o=cut(f"sci/{k[:4]}/{k[4:8]}/{k[8:]}/ztf_{k}_{fs}_{fl}_c{c:02d}_o_q{q}_sciimg.fits",a,d)
            if o: I.append((o,z['obsdate'][:10],float(z['seeing'])))
        if not A or len(I)<4: print(n,'too few',bool(A),len(I),len(S)); continue
        # resample all on the reference grid (same field and chip: only a small shift/rotation)
        from scipy.ndimage import map_coordinates
        h,m,x0,y0,M=A; g=np.arange(-18,19); U,V=np.meshgrid(g,g); ref=map_coordinates(m,[y0+V,x0+U],order=3,mode='nearest'); L=[]
        zp=float(h.get('MAGZP',25)); ref=(ref-np.median(m))*10**(-.4*(zp-25))
        for (o,dt,se) in I:
            h2,m2,x2,y2,M2=o; T=np.linalg.solve(M2,M); W=np.tensordot(T,np.array([U,V]),1); k=map_coordinates(m2,[y2+W[1],x2+W[0]],order=3,mode='nearest'); L.append((k-np.median(m2))*10**(-.4*(float(h2['MAGZP'])-25)))
        new=np.median(L,0); np.savez(f,ref=ref,new=new,cd=M); print(n,'field',F,fl,'ref',r['startobsdate'][:10],r['endobsdate'][:10],'later',len(L),min(i[1] for i in I),max(i[1] for i in I),'centre ref %.1f new %.1f'%(ref[17:20,17:20].mean(),new[17:20,17:20].mean()),round(time.time()-t0),flush=True)
